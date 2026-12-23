#!/usr/bin/env python3
"""Tighten a Cartesia voice clip: trim lead/tail and cap long internal pauses.

Usage:
  python3 tighten_voice.py --in voice.mp3 --out voice.wav \
      [--ffmpeg PATH] [--max-gap 0.26] [--lead 0.05] [--tail 0.05]

Decodes to 44.1 kHz mono WAV, removes excess silence (Cartesia often leaves
0.2-0.35 s at the start and 0.45-0.8 s pauses between sentences), applies
short fades at cut points and writes a new 16-bit WAV. Prints JSON with the
final duration and speech segment boundaries. No API key needed.
"""
import argparse
import array
import json
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import wave


def tighten(src: str, dst: str, max_gap: float = 0.26, lead: float = 0.05, tail: float = 0.05, fade: float = 0.008) -> dict:
    w = wave.open(src, "rb")
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    if sw != 2:
        raise SystemExit("WAV precisa ser 16-bit.")
    raw = w.readframes(w.getnframes())
    w.close()
    a = array.array("h")
    a.frombytes(raw)
    if ch > 1:
        a = array.array("h", (a[i] for i in range(0, len(a), ch)))
    n = len(a)
    win = int(sr * 0.01)
    rms = []
    for i in range(0, n, win):
        chunk = a[i:i + win]
        rms.append(math.sqrt(sum(v * v for v in chunk) / max(1, len(chunk))))
    peak = max(rms) or 1
    thr = max(120, peak * 0.035)
    segs = []
    on = None
    for idx, v in enumerate(rms):
        t = idx * win / sr
        if v > thr and on is None:
            on = t
        if v <= thr and on is not None:
            segs.append([on, t])
            on = None
    if on is not None:
        segs.append([on, n / sr])
    merged = []
    for s, e in segs:
        if merged and s - merged[-1][1] < 0.11:
            merged[-1][1] = e
        else:
            merged.append([s, e])

    ranges = []
    visible_start = max(0.0, merged[0][0] - lead)
    for i, (s, e) in enumerate(merged):
        seg_from = visible_start if i == 0 else (s if s - merged[i - 1][1] <= max_gap else s - max_gap / 2)
        if i + 1 < len(merged):
            next_s = merged[i + 1][0]
            seg_to = e if next_s - e <= max_gap else e + max_gap / 2
        else:
            seg_to = min(n / sr, e + tail)
        ranges.append((seg_from, seg_to))

    fade_n = max(1, int(sr * fade))
    out = array.array("h")
    for k, (s, e) in enumerate(ranges):
        i0 = max(0, int(round(s * sr)))
        i1 = min(n, int(round(e * sr)))
        chunk = array.array("h", a[i0:i1])
        if k > 0:
            f = min(fade_n, len(chunk))
            for j in range(f):
                chunk[j] = int(chunk[j] * (j / f))
        if k < len(ranges) - 1:
            f = min(fade_n, len(chunk))
            for j in range(f):
                chunk[len(chunk) - 1 - j] = int(chunk[len(chunk) - 1 - j] * (j / f))
        out.extend(chunk)

    w2 = wave.open(dst, "wb")
    w2.setnchannels(1)
    w2.setsampwidth(2)
    w2.setframerate(sr)
    w2.writeframes(out.tobytes())
    w2.close()
    dur = len(out) / sr
    return {"dur": round(dur, 3), "frames_30fps": math.ceil(dur * 30) + 2,
            "segments": [[round(s, 2), round(e, 2)] for s, e in
                         zip([r[0] for r in ranges], [r[1] for r in ranges])]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True, help="MP3/WAV de entrada")
    ap.add_argument("--out", required=True, help="WAV 44.1 kHz mono de saída")
    ap.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or "")
    ap.add_argument("--max-gap", type=float, default=0.26)
    ap.add_argument("--lead", type=float, default=0.05)
    ap.add_argument("--tail", type=float, default=0.05)
    args = ap.parse_args()
    if not args.ffmpeg:
        raise SystemExit("ffmpeg não encontrado; passe --ffmpeg.")
    inp = pathlib.Path(args.inp)
    out = pathlib.Path(args.out)
    if not inp.exists():
        raise SystemExit(f"Não achei: {inp}")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        raw = pathlib.Path(tmp) / "raw.wav"
        subprocess.run([args.ffmpeg, "-v", "error", "-y", "-i", str(inp), "-ac", "1",
                        "-ar", "44100", "-c:a", "pcm_s16le", str(raw)], check=True)
        info = tighten(str(raw), str(out), args.max_gap, args.lead, args.tail)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
