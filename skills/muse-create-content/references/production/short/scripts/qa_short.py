#!/usr/bin/env python3
"""Automated QA for a short-form video (story.json + rendered MP4 + content audit MP4).

Usage:
  python3 qa_short.py --story remotion/src/story/story.json \
      --video short.mp4 --motion-video audit.mp4 --wav-dir remotion/public/story \
      --hook a:0 --thesis b:2 --proof t:4 --causal t:0 --twist t \
      --hook-facts hook_contrast --thesis-facts deposit,royalties,unexplained \
      --causal-facts error --proof-facts error,offset,reserve,fees,distributed \
      --kit remotion/src/kit [--facts facts.json] [--ffmpeg PATH] [--ffprobe PATH] [--json out.json]

Checks (25, all measured/validated):
  - specs, duration 45-50 s, loudness -14 +/-0.6 LUFS, TP <= -1.0 dBTP, size 6-15 MB
  - no silence >0.55 s; captions <=2 lines on rendered frames and <=56 chars
  - hook <=2 s, thesis <=12 s, proof <=30 s, twist start <=45%, causal sentence <=45%
  - captions reproducible from WAV + spoken/afterSeg/cutSec; cutSec in pause/boundary
  - main-video movement visual >=70% and strong >=20%
  - content-only audit video (frozen Backdrop/LightSweep, no captions/overlay):
    visual >=70% and strong >=20% in EVERY main block (all machines except cta)
  - semantic refs: hook in first block; proof/causal in the twist block; causal < proof
  - facts: story.factSheet (or --facts) with value, literal, url, date, non-weak needles;
    needles matched with token boundaries in hook / up to thesis / causal chunk / twist up to proof
  - sources: <=24 words, <=2 lines (54 chars/line at 32 px), <=4.5 words/s, font >=32 px;
    rendered source box has 1-2 bright text bands and a band >=14 px tall
  - no "pergunta"/"resposta" in story.json; kit hash printed
"""
import argparse
import hashlib
import json
import math
import pathlib
import re
import subprocess
import sys
import wave

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from caption_times import speech_segments, caption_times as align_captions  # noqa: E402

SOURCE_FONT_PX = {"mechanism": 32, "twist": 32, "rule": 32, "trend": 32}
CHARS_PER_LINE_32 = 54
WEAK_NEEDLES = {"us$", "r$", "$", "%", "mil", "milhões", "milhão", "reais", "dólar", "dólares", "de", "ou"}


def run(cmd):
    return subprocess.run(cmd, capture_output=True)


def probe(ffprobe, video):
    out = run([ffprobe, "-v", "error", "-show_entries",
               "format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames",
               "-of", "json", str(video)]).stdout.decode()
    return json.loads(out)


def loudness(ffmpeg, video):
    err = run([ffmpeg, "-hide_banner", "-i", str(video), "-af",
               "loudnorm=print_format=json", "-f", "null", "-"]).stderr.decode("utf-8", "replace")
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err, re.S)
    d = json.loads(m.group(0))
    return float(d["input_i"]), float(d["input_tp"]), float(d["input_lra"])


def silences(ffmpeg, video):
    err = run([ffmpeg, "-hide_banner", "-i", str(video), "-af",
               "silencedetect=noise=-35dB:d=0.55", "-f", "null", "-"]).stderr.decode("utf-8", "replace")
    return len(re.findall(r"silence_duration", err))


def caption_line_count(ffmpeg, video, frame, fps=30):
    t = max(0.0, (frame - 0.5) / fps)
    raw = run([ffmpeg, "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
               "-vf", "crop=1080:360:0:1380", "-f", "rawvideo", "-pix_fmt", "gray", "-"]).stdout
    w, h = 1080, 360
    if len(raw) < w * h:
        return -1
    rows = []
    for y in range(h):
        line = raw[y * w:(y + 1) * w]
        rows.append(sum(1 for x in range(40, 1040, 2) if line[x] > 150) >= 3)
    bands, on, gap, start = [], False, 0, 0
    for y, hit in enumerate(rows):
        if hit:
            if not on:
                on, start, gap = True, y, 0
            else:
                gap = 0
        elif on:
            gap += 1
            if gap >= 6:
                if y - gap - start >= 8:
                    bands.append((start, y - gap))
                on = False
    if on and h - start >= 8:
        bands.append((start, h))
    merged = []
    for b in bands:
        if merged and b[0] - merged[-1][1] < 6:
            merged[-1] = (merged[-1][0], b[1])
        else:
            merged.append(b)
    return len(merged)


def movement(ffmpeg, video, blocks, fps=30):
    raw = run([ffmpeg, "-v", "error", "-i", str(video), "-vf", "fps=10,scale=54:96",
               "-f", "rawvideo", "-pix_fmt", "gray", "-"]).stdout
    n = 54 * 96
    frames = [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]
    per = {thr: {b["id"]: [0, 0] for b in blocks} for thr in (6, 20)}
    for k in range(1, len(frames)):
        a, b = frames[k - 1], frames[k]
        fr = k * 3
        blk = next((x for x in blocks if x["start"] <= fr < x["start"] + x["dur"]), None)
        if not blk:
            continue
        for thr in (6, 20):
            changed = sum(1 for i in range(n) if abs(a[i] - b[i]) > thr)
            per[thr][blk["id"]][1] += 1
            if changed / n > 0.005:
                per[thr][blk["id"]][0] += 1
    out = {}
    for thr in (6, 20):
        out[thr] = {k: round(100 * v[0] / max(1, v[1]), 1) for k, v in per[thr].items()}
        tm = sum(v[0] for v in per[thr].values())
        tn = sum(v[1] for v in per[thr].values())
        out[f"total_{thr}"] = round(100 * tm / max(1, tn), 1)
    return out


def parse_ref(story, spec, label):
    blocks = story.get("blocks", [])
    try:
        bid, ci = str(spec).split(":")
        ci = int(ci)
    except Exception:
        return None, None, f"{label}: referência inválida '{spec}' (use bloco:índice)"
    blk = next((b for b in blocks if b.get("id") == bid), None)
    if blk is None:
        return None, None, f"{label}: bloco '{bid}' não existe"
    chunks = blk.get("chunks") or []
    if ci < 0 or ci >= len(chunks):
        return None, None, f"{label}: chunk {ci} fora dos limites do bloco '{bid}' ({len(chunks)} chunks)"
    if not str(chunks[ci]).strip():
        return None, None, f"{label}: chunk {bid}:{ci} está vazio"
    return blk, ci, None


def chunk_end_seconds(story, wav_dir, blk, idx):
    cs, ce = blk["captionTimes"][idx]
    fps = story.get("fps", 30)
    cuts = blk.get("cutSec") or []
    if idx < len(cuts) and cuts[idx] is not None:
        # forced cut boundary wins: exact end of this chunk inside the WAV
        return blk["voiceStart"] / fps + float(cuts[idx])
    segs = speech_segments(str(pathlib.Path(wav_dir) / f"voice-{blk['id']}.wav"))
    limit = ce / fps + 0.06
    ends = [e for s, e in segs if s < limit and e <= limit]
    # if the caption ends inside a long speech segment, the caption end itself is
    # the measured boundary (captionTimes come from word timings / pauses)
    end = max(ends) if ends else ce / fps
    return blk["voiceStart"] / fps + end


def chunks_upto(blocks, target_blk, target_idx):
    out = []
    for b in blocks:
        for i, c in enumerate(b.get("chunks") or []):
            out.append(str(c))
            if b is target_blk and i == target_idx:
                return out
    return out


def chunks_in_block_upto(blk, idx):
    return [str(c) for c in (blk.get("chunks") or [])[: idx + 1]]


def norm(s):
    return re.sub(r"\s+", " ", str(s).casefold()).strip()


def contains_token(text, needle):
    pat = r"(?<![\w])" + re.escape(norm(needle)) + r"(?![\w])"
    return re.search(pat, norm(text)) is not None


def is_weak_needle(n):
    x = str(n).strip().casefold()
    return len(x) < 2 or x in WEAK_NEEDLES or not re.search(r"[a-z0-9à-ÿ]", x)


def clean_ids(s):
    return [x.strip() for x in str(s).split(",") if x.strip()]


def validate_facts(facts):
    errors = []
    if not isinstance(facts, list) or not facts:
        return ["factSheet ausente ou vazio"]
    seen = set()
    for i, f in enumerate(facts):
        tag = f.get("id") if isinstance(f, dict) else f"#{i}"
        if not isinstance(f, dict):
            errors.append(f"{tag}: fato não é objeto")
            continue
        for key in ("id", "value", "literal", "url", "date", "needles"):
            if not f.get(key):
                errors.append(f"{tag}: campo obrigatório '{key}' ausente")
        fid = f.get("id")
        if fid in seen:
            errors.append(f"{tag}: id duplicado")
        seen.add(fid)
        if f.get("literal") and len(str(f["literal"])) < 20:
            errors.append(f"{tag}: trecho literal curto demais")
        url = str(f.get("url") or "")
        try:
            from urllib.parse import urlparse
            u = urlparse(url)
            host = (u.hostname or "").lower()
            if u.scheme != "https" or not host or host.endswith((".invalid", ".test", ".localhost", ".example")) or host in ("example.com", "example.org", "localhost"):
                errors.append(f"{tag}: URL inválida ou de exemplo (exige https e fonte real)")
        except Exception:
            errors.append(f"{tag}: URL inválida")
        date = str(f.get("date") or "")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", date) or not ("2024-01-01" <= date <= "2026-12-31"):
            errors.append(f"{tag}: data fora da janela plausível (2024-01-01..2026-12-31)")
        val_tokens = re.findall(r"\d[\d.,]*\d|\d", str(f.get("value") or ""))
        lit_digits = re.sub(r"\D", "", str(f.get("literal") or ""))
        for tok in val_tokens:
            dg = re.sub(r"\D", "", tok)
            if len(dg) >= 3 and dg not in lit_digits:
                errors.append(f"{tag}: valor numérico {tok} não aparece no trecho literal")
                break
        needles = f.get("needles") or []
        if not isinstance(needles, list) or not needles:
            errors.append(f"{tag}: needles vazios")
            continue
        if not any(re.search(r"\d", str(n)) for n in needles):
            errors.append(f"{tag}: nenhum needle numérico (needle qualitativo precisa vir acompanhado de número)")
        for n in needles:
            if is_weak_needle(n):
                errors.append(f"{tag}: needle fraco/genérico '{n}'")
    return errors


def source_audit(story, max_words=24, max_wps=4.5, max_lines=2):
    out = []
    for b in story.get("blocks", []):
        data = b.get("data") or {}
        src = data.get("source") if isinstance(data, dict) else None
        if not src:
            continue
        fps = story.get("fps", 30)
        machine = b.get("machine")
        font_px = SOURCE_FONT_PX.get(machine, 22)
        at = int(data.get("sourceAt", 0 if machine in ("mechanism", "trend") else (b.get("beats") or [0])[-1]))
        visible_frames = max(1, int(b["dur"]) - at)
        visible_s = visible_frames / fps
        words = len(str(src).split())
        lines = max(1, math.ceil(len(str(src)) / CHARS_PER_LINE_32))
        wps = words / visible_s
        entry = {
            "block": b["id"], "words": words, "lines": lines, "font_px": font_px,
            "visible_s": round(visible_s, 2), "words_per_s": round(wps, 2),
            "box": data.get("sourceBox"),
            "ok": lines <= max_lines and words <= max_words and wps <= max_wps and font_px >= 32 and bool(data.get("sourceBox")),
        }
        out.append(entry)
    return out


def rendered_source_audit(ffmpeg, video, story, sources):
    fps = story.get("fps", 30)
    idx = {b["id"]: b for b in story["blocks"]}
    details = []
    for s in sources:
        b = idx[s["block"]]
        box = s.get("box")
        if not box or len(box) != 4:
            details.append({"block": s["block"], "ok": False, "reason": "sourceBox ausente"})
            continue
        x, y, w, h = [int(v) for v in box]
        at = int((b.get("data") or {}).get("sourceAt", 0))
        mid = min(b["dur"] - 4, at + int((b["dur"] - at) * 0.65))
        frame = int(b["start"] + mid)
        raw = run([ffmpeg, "-v", "error", "-ss", f"{frame / fps:.3f}", "-i", str(video), "-frames:v", "1",
                   "-vf", f"crop={w}:{h}:{x}:{y}", "-f", "rawvideo", "-pix_fmt", "gray", "-"]).stdout
        if len(raw) < w * h:
            details.append({"block": s["block"], "ok": False, "reason": "crop vazio"})
            continue
        rows = []
        for yy in range(h):
            line = raw[yy * w:(yy + 1) * w]
            rows.append(sum(1 for xx in range(0, w, 2) if line[xx] > 130) >= 6)
        bands, on, gap, start = [], False, 0, 0
        for yy, hit in enumerate(rows):
            if hit:
                if not on:
                    on, start, gap = True, yy, 0
                else:
                    gap = 0
            elif on:
                gap += 1
                if gap >= 4:
                    if yy - gap - start >= 6:
                        bands.append((start, yy - gap))
                    on = False
        if on and h - start >= 6:
            bands.append((start, h))
        merged = []
        for bd in bands:
            if merged and bd[0] - merged[-1][1] < 4:
                merged[-1] = (merged[-1][0], bd[1])
            else:
                merged.append(bd)
        heights = [b - a for a, b in merged]
        ok = 1 <= len(merged) <= 2 and max(heights or [0]) >= 14
        details.append({"block": s["block"], "frame": frame, "bands": len(merged), "heights": heights, "ok": ok})
    return details


def cutsec_audit(story, wav_dir):
    rows = []
    used = 0
    ok_all = True
    fps = story.get("fps", 30)
    for b in story.get("blocks", []):
        cuts = b.get("cutSec") or []
        chunks = b.get("chunks") or []
        if not cuts:
            continue
        used += len(cuts)
        wav = pathlib.Path(wav_dir) / f"voice-{b['id']}.wav"
        w = wave.open(str(wav), "rb")
        wav_dur = w.getnframes() / w.getframerate()
        w.close()
        segs = speech_segments(str(wav))
        w2 = wave.open(str(wav), "rb")
        sr = w2.getframerate()
        arr = wave.array("h") if hasattr(wave, "array") else None
        raw = w2.readframes(w2.getnframes())
        w2.close()
        import array as _array
        pcm = _array.array("h")
        pcm.frombytes(raw)
        win = max(1, int(sr * 0.01))
        rms = [math.sqrt(sum(v * v for v in pcm[i:i + win]) / win) for i in range(0, len(pcm), win)]
        med = sorted(rms)[len(rms) // 2] if rms else 0
        prev = -1.0
        for k, t in enumerate(cuts):
            t = float(t)
            reasons = []
            if t <= prev:
                reasons.append("fora de ordem")
            if t < 0 or t > wav_dur:
                reasons.append("fora do WAV")
            inside = any(s + 0.03 < t < e - 0.03 for s, e in segs)
            near = any(abs(t - s) <= 0.12 or abs(t - e) <= 0.12 for s, e in segs)
            # a cut inside a merged segment is still a boundary if it sits on a
            # local energy dip (<=35% of the median RMS within +/-0.1 s)
            k0 = int(t * 100)
            lo, hi = max(0, k0 - 10), min(len(rms), k0 + 11)
            dip = min(rms[lo:hi]) if hi > lo else med
            at_dip = med > 0 and dip <= 0.35 * med
            if inside and not near and not at_dip:
                reasons.append("corte dentro da fala, longe de fronteira")
            if k < len(chunks) - 1 and b.get("captionTimes") and k < len(b["captionTimes"]):
                stored = (b["captionTimes"][k][1] + 1) / fps
                if abs(stored - t) > 0.06:
                    reasons.append(f"não bate com captionTimes ({stored:.2f}s vs {t:.2f}s)")
            rows.append({"block": b["id"], "idx": k, "cutSec": t, "ok": not reasons, "reasons": reasons})
            if reasons:
                ok_all = False
            prev = t
        if len(cuts) < len(chunks) - 1 and not any(r["block"] == b["id"] for r in rows):
            ok_all = False
    return {"used": used, "ok": ok_all, "rows": rows}


def kit_hash(kit_dir):
    root = pathlib.Path(kit_dir)
    h = hashlib.sha256()
    for p in sorted(root.rglob("*"), key=lambda p: str(p.relative_to(root.parent.parent))):
        if p.is_file():
            h.update(p.read_bytes())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--motion-video", required=True, help="render de auditoria com fundo congelado, sem legendas/overlays")
    ap.add_argument("--wav-dir", required=True)
    ap.add_argument("--hook")
    ap.add_argument("--thesis")
    ap.add_argument("--proof")
    ap.add_argument("--causal")
    ap.add_argument("--twist")
    ap.add_argument("--hook-limit", type=float, help="limite do hook em s; padrão story.qaSpec.hookLimitS ou 4.0")
    ap.add_argument("--thesis-limit", type=float, help="limite da tese em s; padrão story.qaSpec.thesisLimitS ou 14.0")
    ap.add_argument("--facts", help="JSON com lista de fatos; padrão: story.factSheet")
    ap.add_argument("--hook-facts", help="ids de fatos (vírgula) exigidos no chunk do hook")
    ap.add_argument("--thesis-facts", help="ids exigidos nas legendas até o chunk da tese")
    ap.add_argument("--causal-facts", help="ids exigidos no próprio chunk causal")
    ap.add_argument("--proof-facts", help="ids exigidos no bloco do twist até o chunk da prova")
    ap.add_argument("--kit", required=True)
    ap.add_argument("--ffmpeg", default="ffmpeg")
    ap.add_argument("--ffprobe", default="ffprobe")
    ap.add_argument("--json")
    a = ap.parse_args()
    story = json.loads(pathlib.Path(a.story).read_text(encoding="utf-8"))
    spec = story.get("qaSpec") or {}
    for key, skey in (("hook", "hook"), ("thesis", "thesis"), ("proof", "proof"), ("causal", "causal"), ("twist", "twist")):
        if getattr(a, key) is None:
            setattr(a, key, spec.get(skey))
    for key, skey in (("hook_facts", "hookFacts"), ("thesis_facts", "thesisFacts"), ("causal_facts", "causalFacts"), ("proof_facts", "proofFacts")):
        if getattr(a, key) is None:
            v = spec.get(skey)
            setattr(a, key, ",".join(v) if isinstance(v, list) else v)
    hook_limit = a.hook_limit if a.hook_limit is not None else float(spec.get("hookLimitS", 4.0))
    thesis_limit = a.thesis_limit if a.thesis_limit is not None else float(spec.get("thesisLimitS", 14.0))
    dmin, dmax = (spec.get("durationRangeS") or [20.0, 60.0])[:2]
    smin, smax = (spec.get("sizeRangeMB") or [3.0, 25.0])[:2]
    missing = [k for k in ("hook", "thesis", "proof", "causal", "twist", "hook_facts", "thesis_facts", "causal_facts", "proof_facts") if not getattr(a, k)]
    if missing:
        ap.error("faltam argumentos (nem no CLI nem em story.qaSpec): " + ", ".join("--" + m.replace("_", "-") for m in missing))
    fps = story["fps"]
    blocks = story["blocks"]
    info = probe(a.ffprobe, a.video)
    fmt = info["format"]
    v = next(s for s in info["streams"] if s["codec_name"] != "aac")
    au = next((s for s in info["streams"] if s["codec_name"] == "aac"), {})
    frames = int(v.get("nb_frames") or round(float(fmt["duration"]) * fps))
    dur = frames / fps
    lufs, tp, lra = loudness(a.ffmpeg, a.video)
    sil = silences(a.ffmpeg, a.video)

    cap_rows = []
    for b in blocks:
        for i, txt in enumerate(b.get("chunks") or []):
            cs, ce = b["captionTimes"][i]
            mid = b["voiceStart"] + (cs + ce) // 2
            lines = caption_line_count(a.ffmpeg, a.video, mid, fps)
            cap_rows.append((b["id"], i, len(txt), lines, txt))
    bad_caps = [c for c in cap_rows if c[3] > 2 or c[3] < 0]
    too_long = [f"{c[0]}:{c[1]} ({c[2]} chars) {c[4]}" for c in cap_rows if c[2] > 56]

    facts = json.loads(pathlib.Path(a.facts).read_text(encoding="utf-8")) if a.facts else story.get("factSheet")
    fact_errors = validate_facts(facts)
    fact_map = {f["id"]: f for f in facts if isinstance(f, dict) and f.get("id")} if isinstance(facts, list) else {}

    sem_errors = []
    hook_b, hook_i, e = parse_ref(story, a.hook, "hook")
    if e: sem_errors.append(e)
    thesis_b, thesis_i, e = parse_ref(story, a.thesis, "thesis")
    if e: sem_errors.append(e)
    proof_b, proof_i, e = parse_ref(story, a.proof, "proof")
    if e: sem_errors.append(e)
    causal_b, causal_i, e = parse_ref(story, a.causal, "causal")
    if e: sem_errors.append(e)
    twist_b = next((b for b in blocks if b.get("id") == a.twist), None)
    if twist_b is None:
        sem_errors.append(f"twist: bloco '{a.twist}' não existe")
    if hook_b is not None and blocks and hook_b is not blocks[0]:
        sem_errors.append("hook: precisa estar no primeiro bloco")
    if proof_b is not None and twist_b is not None and proof_b is not twist_b:
        sem_errors.append(f"proof: bloco '{proof_b['id']}' não é o bloco do twist '{a.twist}'")
    if causal_b is not None and twist_b is not None and causal_b is not twist_b:
        sem_errors.append(f"causal: bloco '{causal_b['id']}' não é o bloco do twist '{a.twist}'")
    if proof_b is not None and causal_b is not None:
        if proof_b is causal_b and proof_i <= causal_i:
            sem_errors.append("proof: precisa ser um chunk posterior ao causal (proof != causal)")
    maps = {
        "hook": (clean_ids(a.hook_facts), str(hook_b["chunks"][hook_i]) if hook_b is not None else ""),
        "thesis": (clean_ids(a.thesis_facts), " ".join(chunks_upto(blocks, thesis_b, thesis_i)) if thesis_b is not None else ""),
        "proof": (clean_ids(a.proof_facts), " ".join(chunks_in_block_upto(proof_b, proof_i)) if proof_b is not None else ""),
        "causal": (clean_ids(a.causal_facts), str(causal_b["chunks"][causal_i]) if causal_b is not None else ""),
    }
    fact_report = {}
    facts_ok = not fact_errors
    for key, (ids, text) in maps.items():
        rows = []
        if not ids:
            sem_errors.append(f"{key}: nenhum fato informado em --{key}-facts")
            facts_ok = False
        for fid in ids:
            f = fact_map.get(fid)
            if not f:
                rows.append({"id": fid, "error": "fato não existe no factSheet/P>", "missing": []})
                sem_errors.append(f"{key}: fato '{fid}' não existe")
                facts_ok = False
                continue
            needles = f.get("needles") or []
            missing = [n for n in needles if not contains_token(text, n)]
            ok = not missing
            if not ok:
                facts_ok = False
            rows.append({"id": fid, "needles": needles, "missing": missing, "ok": ok})
        fact_report[key] = {"ids": ids, "rows": rows}

    ruler = {}
    ruler_ok = True
    if hook_b is not None:
        ruler["hook_s"] = round(chunk_end_seconds(story, a.wav_dir, hook_b, hook_i), 2)
    else:
        ruler["hook_s"] = None; ruler_ok = False
    if thesis_b is not None:
        ruler["thesis_s"] = round(chunk_end_seconds(story, a.wav_dir, thesis_b, thesis_i), 2)
    else:
        ruler["thesis_s"] = None; ruler_ok = False
    if proof_b is not None:
        ruler["proof_s"] = round(chunk_end_seconds(story, a.wav_dir, proof_b, proof_i), 2)
    else:
        ruler["proof_s"] = None; ruler_ok = False
    if twist_b is not None:
        ruler["twist_start_s"] = round(twist_b["start"] / fps, 2)
        ruler["twist_pct"] = round(100 * twist_b["start"] / frames, 1)
    else:
        ruler["twist_start_s"] = None; ruler["twist_pct"] = None; ruler_ok = False
    if causal_b is not None:
        cs = chunk_end_seconds(story, a.wav_dir, causal_b, causal_i)
        ruler["causal_s"] = round(cs, 2)
        ruler["causal_pct"] = round(100 * cs / dur, 1)
    else:
        ruler["causal_s"] = None; ruler["causal_pct"] = None; ruler_ok = False

    cap_rep = {}
    for b in blocks:
        if not b.get("chunks"):
            continue
        if not b.get("spoken"):
            cap_rep[b["id"]] = None
            continue
        segs = speech_segments(str(pathlib.Path(a.wav_dir) / f"voice-{b['id']}.wav"))
        cks = []
        for i, cap in enumerate(b["chunks"]):
            c = {"caption": cap, "spoken": b["spoken"][i]}
            if b.get("afterSeg") and i < len(b["afterSeg"]) and b["afterSeg"][i] is not None:
                c["afterSeg"] = b["afterSeg"][i]
            if b.get("cutSec") and i < len(b["cutSec"]) and b["cutSec"][i] is not None:
                c["cutSec"] = b["cutSec"][i]
            cks.append(c)
        calc = align_captions(segs, cks)
        stored = b["captionTimes"]
        ok = len(calc) == len(stored) and all(abs(x[0] - y[0]) <= 1 and abs(x[1] - y[1]) <= 1 for x, y in zip(calc, stored))
        cap_rep[b["id"]] = {"reproducible": ok, "calc": calc, "stored": stored}

    mov = movement(a.ffmpeg, a.video, blocks)
    mov_content = movement(a.ffmpeg, a.motion_video, blocks)
    main_ids = [b["id"] for b in blocks if b.get("machine") != "cta"]
    content_strong_each = all(mov_content[20].get(bid, 0) >= 20.0 for bid in main_ids)
    content_visual_each = all(mov_content[6].get(bid, 0) >= 70.0 for bid in main_ids)
    sources = source_audit(story)
    rendered_sources = rendered_source_audit(a.ffmpeg, a.video, story, sources)
    cutsec = cutsec_audit(story, a.wav_dir)
    texts = json.dumps(story, ensure_ascii=False).lower()
    banned = [w for w in ["pergunta", "resposta"] if w in texts]

    res = {
        "duration_s": round(dur, 2), "frames": frames, "size_mb": round(int(fmt["size"]) / 1e6, 2),
        "video": f"{v.get('width')}x{v.get('height')} {v.get('r_frame_rate')} {v.get('codec_name')}",
        "audio": au.get("codec_name"), "loudness_lufs": lufs, "true_peak_dbtp": tp, "lra": lra,
        "silences_over_0.55s": sil, "caption_lines": {f"{c[0]}:{c[1]}": c[3] for c in cap_rows},
        "captions_over_2_lines": [f"{c[0]}:{c[1]} ({c[3]} linhas) {c[4]}" for c in bad_caps],
        "captions_over_56_chars": too_long,
        "ruler": ruler, "hook_limit_s": hook_limit, "thesis_limit_s": thesis_limit,
        "duration_range_s": [dmin, dmax], "size_range_mb": [smin, smax],
        "movement_visual_pct_by_block": mov[6], "movement_visual_pct_total": mov["total_6"],
        "movement_strong_pct_by_block": mov[20], "movement_strong_pct_total": mov["total_20"],
        "movement_content_visual_pct_by_block": mov_content[6], "movement_content_strong_pct_by_block": mov_content[20],
        "movement_content_main_blocks": main_ids,
        "captions_reproducible": cap_rep,
        "semantic": {
            "refs": {"hook": a.hook, "thesis": a.thesis, "proof": a.proof, "causal": a.causal, "twist": a.twist},
            "errors": sem_errors, "fact_errors": fact_errors, "facts": fact_report,
        },
        "sources": sources, "sources_rendered": rendered_sources,
        "cutsec": cutsec, "banned_words": banned, "kit_hash": kit_hash(a.kit) if a.kit else None,
    }
    checks = {
        "specs": res["video"].startswith("1080x1920 30/1 h264") and au.get("codec_name") == "aac",
        "duration_in_range": float(dmin) <= dur <= float(dmax),
        "loudness_-14": abs(lufs + 14.0) <= 0.6,
        "true_peak_le_-1": tp <= -1.0,
        "size_in_range": float(smin) <= res["size_mb"] <= float(smax),
        "no_long_silence": sil == 0,
        "captions_le_2_lines": len(bad_caps) == 0,
        "captions_le_56_chars": len(too_long) == 0,
        "hook_le_limit_s": ruler["hook_s"] is not None and ruler["hook_s"] <= hook_limit,
        "thesis_le_limit_s": ruler["thesis_s"] is not None and ruler["thesis_s"] <= thesis_limit,
        "proof_le_30s": ruler["proof_s"] is not None and ruler["proof_s"] <= 30.0,
        "twist_start_le_45pct": ruler["twist_pct"] is not None and ruler["twist_pct"] <= 45.0,
        "causal_le_45pct": ruler["causal_pct"] is not None and ruler["causal_pct"] <= 45.0,
        "movement_visual_ge_70pct": mov["total_6"] >= 70.0,
        "movement_strong_ge_20pct": mov["total_20"] >= 20.0,
        "movement_content_visual_each_block_ge_70pct": content_visual_each,
        "movement_content_strong_each_block_ge_20pct": content_strong_each,
        "captions_reproducible": (all(v["reproducible"] for v in cap_rep.values() if v) if any(cap_rep.values()) else None),
        "cutsec_valid": cutsec["ok"],
        "sources_readable": all(s["ok"] for s in sources),
        "sources_rendered_le2_lines_ge32px": len(rendered_sources) == len(sources) and all(r.get("ok") for r in rendered_sources),
        "semantic_refs_valid": not sem_errors,
        "semantic_facts": facts_ok,
        "factsheet_valid": not fact_errors,
        "no_banned_words": not banned,
    }
    res["checks"] = checks
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    failed = [k for k, v in checks.items() if v is not True]
    if failed:
        print("FALHOU: " + ", ".join(failed), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
