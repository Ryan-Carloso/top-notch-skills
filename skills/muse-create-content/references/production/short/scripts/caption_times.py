#!/usr/bin/env python3
"""Align caption chunks to a trimmed WAV (frames relative to voiceStart).

Usage:
  python3 caption_times.py --wav voice-e.wav --chunks chunks.json [--block e]

chunks.json may be a JSON list of chunks for one block, or an object
{"e": [...]}, in which case pass --block. Each chunk can be:
  - a string with the exact caption text, or
  - an object {"caption": "texto na tela", "spoken": "texto falado",
    "afterSeg": i (opcional, pausa após o segmento i), "cutSec": s (opcional,
    corte forçado em segundos, ex.: timestamp de palavra do ASR)}.
  --chunks também aceita um story.json: nesse caso o bloco é lido de
  blocks[] com os campos chunks, spoken[], afterSeg[] e cutSec[].
Prefer the object form when the caption shows digits/abbreviations that TTS
reads out ("US$ 200 mil" -> "duzentos mil dólares"): syllable weights are
computed from the spoken text, which is what actually consumes time.

Algorithm (syllable-weighted alignment, no external deps):
  1. Detect speech segments and internal pauses (RMS threshold).
  2. Estimate each chunk's spoken syllables (vowel groups of the spoken text).
  3. Place boundaries on the pauses that best match the cumulative syllable
     share of total speech time; if there are fewer pauses than boundaries,
     interpolate inside speech (never inside silence).
Prints [[startFrame, endFrame], ...] with 2-frame gaps at chunk boundaries.
"""
import argparse
import array
import json
import math
import pathlib
import re
import sys
import wave

VOWELS = "aeiouáéíóúâêôãõà"
SYL_RE = re.compile(f"[{VOWELS}]+", re.IGNORECASE)


def syllables(text: str) -> int:
    n = len(SYL_RE.findall(text))
    return max(1, n)


def speech_segments(wav_path: str, fps: int = 30) -> list[tuple[float, float]]:
    w = wave.open(wav_path, "rb")
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    if sw != 2:
        raise SystemExit("WAV precisa ser 16-bit PCM.")
    raw = w.readframes(w.getnframes())
    w.close()
    a = array.array("h")
    a.frombytes(raw)
    if ch > 1:
        a = array.array("h", (a[i] for i in range(0, len(a), ch)))
    win = int(sr * 0.01)
    rms = []
    for i in range(0, len(a), win):
        chunk = a[i : i + win]
        rms.append(math.sqrt(sum(v * v for v in chunk) / max(1, len(chunk))))
    peak = max(rms) or 1
    thr = max(120, peak * 0.035)
    segs, on = [], None
    for idx, v in enumerate(rms):
        t = idx * win / sr
        if v > thr and on is None:
            on = t
        if v <= thr and on is not None:
            segs.append([on, t])
            on = None
    if on is not None:
        segs.append([on, len(a) / sr])
    merged = []
    for s, e in segs:
        if merged and s - merged[-1][1] < 0.11:
            merged[-1][1] = e
        else:
            merged.append([s, e])
    return [(round(s, 3), round(e, 3)) for s, e in merged]


def _speech_time_to_abs(u: float, segs: list[tuple[float, float]]) -> tuple[float, bool]:
    """Map speech-time offset u (silence removed) to (absolute time, is_pause)."""
    acc = 0.0
    for i, (s, e) in enumerate(segs):
        d = e - s
        if u <= acc + d:
            return s + (u - acc), False
        acc += d
    return segs[-1][1], False


def caption_times(segs: list[tuple[float, float]], chunks: list, fps: int = 30):
    if not chunks or not segs:
        return []
    texts = []
    for c in chunks:
        if isinstance(c, dict):
            texts.append(str(c.get("spoken") or c.get("caption") or ""))
        else:
            texts.append(str(c))
    weights = [syllables(t) for t in texts]
    total_w = sum(weights)
    total_speech = sum(e - s for s, e in segs)

    # cumulative syllable targets converted to speech-time
    targets = []
    acc = 0
    for wgt in weights[:-1]:
        acc += wgt
        targets.append(total_speech * acc / total_w)

    # pauses in speech-time: boundary after segment i
    pauses = []
    acc = 0.0
    for i, (s, e) in enumerate(segs[:-1]):
        acc += e - s
        pauses.append((acc, (e + segs[i + 1][0]) / 2.0))

    # Explicit forced cuts (seconds, e.g. word timestamps from ASR) win over
    # both syllables and pause anchors.
    cut_secs = {}
    for k, c in enumerate(chunks[:-1]):
        if isinstance(c, dict) and c.get("cutSec") is not None:
            cut_secs[k] = float(c["cutSec"])
    if cut_secs:
        prev = None
        for k in range(len(chunks) - 1):
            if k in cut_secs:
                if prev is not None and cut_secs[k] <= prev:
                    raise SystemExit(f"cutSec fora de ordem no chunk {k}")
                prev = cut_secs[k]
            elif prev is not None:
                cut_secs[k] = prev
                raise SystemExit("cutSec precisa estar definido para todos os cortes ou em ordem a partir do 1º")
        times = []
        start_f = round(segs[0][0] * fps)
        end_f = round(segs[-1][1] * fps)
        prevf = start_f
        for k in range(len(chunks) - 1):
            b = round(cut_secs[k] * fps)
            b = max(prevf + 2, min(end_f - 2, b))
            times.append([prevf, max(prevf, b - 1)])
            prevf = b + 1
        times.append([prevf, end_f])
        return times

    chosen = []
    used = set()
    # Optional forced anchor: chunk dict may carry "afterSeg": i, meaning the
    # chunk ends at the pause right after speech segment i (0-based). Use it
    # when TTS speeds differ between sentences and syllable weights are not
    # enough (verified against speech_segments()).
    anchors = {}
    for k, c in enumerate(chunks[:-1]):
        if isinstance(c, dict) and c.get("afterSeg") is not None:
            anchors[k] = int(c["afterSeg"])
    forced = {}
    for k, seg_idx in anchors.items():
        if 0 <= seg_idx < len(pauses):
            forced[k] = seg_idx
    for k, target in enumerate(targets):
        if k in forced:
            idx = forced[k]
            pt, at = pauses[idx]
            if idx in used:
                raise SystemExit(f"afterSeg repetido/fora de ordem no chunk {k}")
            used.add(idx)
            chosen.append((pt, at))
            continue
        best = None
        for idx, (pt, at) in enumerate(pauses):
            if idx in used:
                continue
            if chosen and pt <= chosen[-1][0]:
                continue
            if any(v > idx for v in forced.values() if v not in used):
                continue
            remaining = len(targets) - k - 1
            if len(pauses) - idx - 1 < remaining:
                continue
            cost = abs(pt - target)
            if best is None or cost < best[0]:
                best = (cost, idx, pt, at)
        if best is None:
            at, _ = _speech_time_to_abs(target, segs)
            chosen.append((target, at))
        else:
            _, idx, pt, at = best
            used.add(idx)
            chosen.append((pt, at))

    times = []
    start_f = round(segs[0][0] * fps)
    end_f = round(segs[-1][1] * fps)
    prev = start_f
    for _, at in chosen:
        b = round(at * fps)
        b = max(prev + 2, min(end_f - 2, b))
        times.append([prev, max(prev, b - 1)])
        prev = b + 1
    times.append([prev, end_f])
    return times


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wav", required=True)
    ap.add_argument("--chunks", required=True)
    ap.add_argument("--block")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args()
    data = json.loads(pathlib.Path(args.chunks).read_text(encoding="utf-8"))
    if isinstance(data, dict) and "blocks" in data:
        blk = next((b for b in data["blocks"] if b["id"] == args.block), None)
        if blk is None:
            raise SystemExit(f"bloco {args.block} não existe no story.")
        spoken = blk.get("spoken") or []
        after = blk.get("afterSeg") or []
        cuts = blk.get("cutSec") or []
        chunks = []
        for i, cap in enumerate(blk.get("chunks") or []):
            c = {"caption": cap}
            if i < len(spoken) and spoken[i]:
                c["spoken"] = spoken[i]
            if i < len(after) and after[i] is not None:
                c["afterSeg"] = after[i]
            if i < len(cuts) and cuts[i] is not None:
                c["cutSec"] = cuts[i]
            chunks.append(c)
    elif isinstance(data, dict):
        if args.block and args.block in data:
            chunks = data[args.block]
        else:
            raise SystemExit("--chunks é objeto; passe --block válido.")
    else:
        chunks = data
    segs = speech_segments(args.wav, args.fps)
    print(json.dumps(caption_times(segs, chunks, args.fps)))


if __name__ == "__main__":
    main()
