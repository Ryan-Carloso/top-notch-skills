#!/usr/bin/env python3
"""Compute story.json timing (start/dur/voiceStart/captionTimes) from voice WAVs.

Usage:
  python3 scripts/timeline.py --story src/story/story.json --wav-dir public/story [--tail-frames 8] [--write]

Expects one WAV per block at <wav-dir>/voice-<block-id>.wav (16-bit mono WAV from
tighten_voice.py) and each block to already contain chunks[] and spoken[] (plus
optional afterSeg[]/cutSec[]). Sets:
  start (cumulative), dur = ceil(wav_dur*fps) + tail-frames, voiceStart (0 unless
  already set), audio = "story/voice-<id>.wav", captionTimes (reproducible by
  caption_times.py / qa_short.py) and story.durationInFrames.
Without --write only prints the summary.
"""
import argparse
import json
import math
import pathlib
import sys
import wave

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from caption_times import speech_segments, caption_times as align_captions  # noqa: E402


def wav_duration(path: pathlib.Path) -> float:
    w = wave.open(str(path), "rb")
    dur = w.getnframes() / w.getframerate()
    w.close()
    return dur


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", required=True)
    ap.add_argument("--wav-dir", required=True)
    ap.add_argument("--tail-frames", type=int, default=8)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    story_path = pathlib.Path(args.story)
    story = json.loads(story_path.read_text(encoding="utf-8"))
    fps = int(story.get("fps", 30))
    wav_dir = pathlib.Path(args.wav_dir)
    cur = 0
    rows = []
    for b in story.get("blocks", []):
        bid = b["id"]
        wav = wav_dir / f"voice-{bid}.wav"
        if not wav.exists():
            raise SystemExit(f"WAV ausente: {wav}")
        wav_s = wav_duration(wav)
        chunks = b.get("chunks") or []
        spoken = b.get("spoken") or []
        if len(spoken) != len(chunks):
            raise SystemExit(f"bloco {bid}: chunks ({len(chunks)}) != spoken ({len(spoken)})")
        b["voiceStart"] = cur
        b["start"] = cur
        b["dur"] = math.ceil(wav_s * fps) + args.tail_frames
        b["audio"] = f"story/voice-{bid}.wav"
        cks = []
        for i, cap in enumerate(chunks):
            c = {"caption": cap, "spoken": spoken[i]}
            if b.get("afterSeg") and i < len(b["afterSeg"]) and b["afterSeg"][i] is not None:
                c["afterSeg"] = b["afterSeg"][i]
            if b.get("cutSec") and i < len(b["cutSec"]) and b["cutSec"][i] is not None:
                c["cutSec"] = b["cutSec"][i]
            cks.append(c)
        segs = speech_segments(str(wav), fps)
        b["captionTimes"] = align_captions(segs, cks, fps)
        rows.append((bid, b["start"], b["dur"], round(wav_s, 2), len(chunks)))
        cur += b["dur"]
    story["durationInFrames"] = cur
    for bid, start, dur, wav_s, n in rows:
        print(f"{bid}: start={start} dur={dur} ({dur / fps:.2f}s) wav={wav_s}s chunks={n}")
    print(f"total: {cur} frames ({cur / fps:.2f}s) @ {fps}fps")
    if args.write:
        story_path.write_text(json.dumps(story, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {story_path}")


if __name__ == "__main__":
    main()
