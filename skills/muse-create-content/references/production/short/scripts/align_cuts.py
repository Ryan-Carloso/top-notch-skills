#!/usr/bin/env python3
"""Choose cutSec boundaries at real RMS energy dips/pauses for each block.

Use when tighten_voice.py merged sentence pauses (<0.11 s) and caption_times.py
falls back to syllable interpolation, producing unrealistic chunk durations
(e.g. a 0.2 s chunk or a 1 s chunk for many syllables).

Usage:
  python3 scripts/align_cuts.py --story src/story/story.json --wav-dir public/story [--write]

For each block with >=2 chunks: estimates each chunk boundary from syllable share,
searches +/- window seconds for a valid candidate (outside speech, near a speech
boundary, or at a local RMS dip <= 0.35 * median), snaps to the frame grid and
writes cutSec[] (seconds inside the WAV, one per boundary) into the story.
Run timeline.py afterwards to recompute captionTimes; qa_short.py validates cutsec.
"""
import argparse
import array
import json
import math
import pathlib
import sys
import wave

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from caption_times import speech_segments, syllables  # noqa: E402


def load_rms(path: pathlib.Path):
    w = wave.open(str(path), "rb")
    sr = w.getframerate()
    if w.getsampwidth() != 2:
        raise SystemExit(f"WAV precisa ser 16-bit: {path}")
    raw = w.readframes(w.getnframes())
    w.close()
    pcm = array.array("h")
    pcm.frombytes(raw)
    win = max(1, int(sr * 0.01))
    rms = []
    for i in range(0, len(pcm), win):
        ch = pcm[i:i + win]
        rms.append(math.sqrt(sum(v * v for v in ch) / max(1, len(ch))))
    med = sorted(rms)[len(rms) // 2] if rms else 0
    return sr, rms, med, len(pcm) / sr


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", required=True)
    ap.add_argument("--wav-dir", required=True)
    ap.add_argument("--window", type=float, default=0.40)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--fps", type=int, default=None)
    args = ap.parse_args()

    story_path = pathlib.Path(args.story)
    story = json.loads(story_path.read_text(encoding="utf-8"))
    fps = int(args.fps or story.get("fps", 30))
    wav_dir = pathlib.Path(args.wav_dir)
    changed = 0
    for b in story.get("blocks", []):
        bid = b["id"]
        chunks = b.get("chunks") or []
        spoken = b.get("spoken") or chunks
        n = len(chunks)
        if n < 2:
            continue
        wav = wav_dir / f"voice-{bid}.wav"
        if not wav.exists():
            raise SystemExit(f"WAV ausente: {wav}")
        sr, rms, med, dur = load_rms(wav)
        segs = speech_segments(str(wav), fps)
        weights = [syllables(t) for t in spoken]
        total_w = sum(weights)
        total_speech = sum(e - s for s, e in segs)
        targets = []
        acc = 0
        for wgt in weights[:-1]:
            acc += wgt
            u = total_speech * acc / total_w
            t = 0.0
            for s, e in segs:
                d = e - s
                if u <= d or (s, e) == segs[-1]:
                    t = s + min(u, d)
                    break
                u -= d
            targets.append(t)
        cuts = []
        prev = 0.0
        for k, tgt in enumerate(targets):
            best = None
            lo = max(prev + 0.30, tgt - args.window)
            hi = min(dur - 0.25, tgt + args.window)
            if k == n - 2:
                hi = min(hi, dur - 0.35)
            steps = max(0, int((hi - lo) / 0.01) + 1)
            for j in range(steps):
                t = lo + j * 0.01
                k0 = max(0, min(len(rms) - 1, int(round(t * 100))))
                dip = min(rms[max(0, k0 - 10):min(len(rms), k0 + 11)])
                inside = any(s + 0.03 < t < e - 0.03 for s, e in segs)
                near = any(abs(t - s) <= 0.12 or abs(t - e) <= 0.12 for s, e in segs)
                at_dip = med > 0 and dip <= 0.35 * med
                valid = (not inside) or near or at_dip
                if not valid:
                    continue
                depth = dip / (med or 1)
                score = abs(t - tgt) + 0.8 * depth
                if best is None or score < best[0]:
                    best = (score, t, depth, near)
            if best is None:
                best = (0.0, tgt, 0.0, False)
            t = round(round(best[1] * fps) / fps, 4)
            cuts.append(max(t, round(prev + 0.02, 4)))
            prev = cuts[-1]
            print(f"{bid} k={k} target={tgt:.2f}s cut={cuts[-1]:.2f}s depth={best[2]:.2f} near={best[3]}")
        b["cutSec"] = cuts
        changed += 1
    print(f"{changed} bloco(s) com cutSec definido")
    if args.write:
        story_path.write_text(json.dumps(story, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {story_path} — rode timeline.py e depois o qa_short.py")


if __name__ == "__main__":
    main()
