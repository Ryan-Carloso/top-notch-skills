#!/usr/bin/env python3
"""Synthesize an original, copyright-free backing track (stdlib only).

Usage: python3 make_music.py --duration 42 --out music.wav [--bpm 104]

Mood: tense, curious, driving story bed: kick, hi-hat, bass pulse,
minor arpeggio, soft pad and a whoosh before the reveal. Mix low under voice.
"""
import argparse
import math
import random
import struct
import wave

SR = 44100


def note(freq: float, dur: float, amp: float, decay: float = 3.0, wave_type: str = "sine") -> list[float]:
    n = int(SR * dur)
    out = [0.0] * n
    attack = max(1, int(SR * 0.008))
    for i in range(n):
        t = i / SR
        env = min(1.0, i / attack) * math.exp(-decay * t)
        if wave_type == "tri":
            x = 2 * abs(2 * ((freq * t) % 1.0) - 1) - 1
        elif wave_type == "soft":
            x = math.sin(2 * math.pi * freq * t) + 0.25 * math.sin(4 * math.pi * freq * t)
        else:
            x = math.sin(2 * math.pi * freq * t)
        out[i] = amp * env * x
    return out


def add(dst: list[float], src: list[float], at: float, gain: float = 1.0) -> None:
    start = int(at * SR)
    end = min(len(dst), start + len(src))
    for i in range(max(0, start), end):
        dst[i] += src[i - start] * gain


def kick(amp: float = 0.55) -> list[float]:
    n = int(SR * 0.26)
    out = [0.0] * n
    phase = 0.0
    for i in range(n):
        t = i / SR
        freq = 46 + 95 * math.exp(-26 * t)
        phase += 2 * math.pi * freq / SR
        env = min(1.0, i / 60) * math.exp(-13 * t)
        out[i] = amp * env * (math.sin(phase) + 0.18 * math.sin(2 * phase))
    return out


def hat(amp: float = 0.12, length: float = 0.045, seed: int = 1) -> list[float]:
    random.seed(seed)
    n = int(SR * length)
    out = [0.0] * n
    prev = 0.0
    for i in range(n):
        x = random.uniform(-1, 1)
        hp = x - prev
        prev = x
        out[i] = amp * hp * math.exp(-70 * i / SR)
    return out


def whoosh(dur: float = 0.9, amp: float = 0.25) -> list[float]:
    random.seed(7)
    n = int(SR * dur)
    out = [0.0] * n
    prev = 0.0
    lp = 0.0
    for i in range(n):
        t = i / n
        env = math.sin(math.pi * t) ** 2
        x = random.uniform(-1, 1)
        lp += 0.08 * (x - lp)
        out[i] = amp * env * lp * 1.8
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=float, default=42.0)
    ap.add_argument("--out", default="music.wav")
    ap.add_argument("--bpm", type=float, default=104.0)
    args = ap.parse_args()

    dur = args.duration
    beat = 60.0 / args.bpm
    bar = beat * 4
    total = int(SR * dur)
    mix = [0.0] * total

    # A minor: Am, F, C, G (midi notes)
    chords = [
        [45, 52, 57, 60],  # A2 E3 A3 C4
        [41, 48, 53, 57],  # F2 C3 F3 A3
        [48, 55, 60, 64],  # C3 G3 C4 E4
        [43, 50, 55, 59],  # G2 D3 G3 B3
    ]

    def hz(m: float) -> float:
        return 440.0 * 2 ** ((m - 69) / 12)

    # Pad: one chord per bar, soft, long
    bars = int(math.ceil(dur / bar))
    for b in range(bars):
        start = b * bar
        if start >= dur:
            break
        c = chords[b % 4]
        for m in c:
            layer = note(hz(m), min(bar, dur - start), 0.045, decay=1.6, wave_type="soft")
            add(mix, layer, start, 1.0)

    # Drums, bass, arp per beat
    k = kick()
    for b in range(int(dur / beat) + 1):
        t = b * beat
        if t >= dur:
            break
        if b % 2 == 0:
            add(mix, k, t, 0.9)
        # hat offbeats (8ths)
        for off in (0.0, 0.5):
            th = t + off * beat
            if th < dur:
                add(mix, hat(0.08 if off else 0.045, seed=b * 7 + int(off * 10) + 1), th, 1.0)
        # bass pulse on each beat + 8th
        root = chords[(b // 4) % 4][0]
        for off in (0.0, 0.5):
            tb = t + off * beat
            if tb < dur:
                add(mix, note(hz(root), 0.24, 0.20, decay=7.0, wave_type="tri"), tb, 1.0)
        # arp 16ths, two octaves up
        c = chords[(b // 4) % 4]
        for s in range(4):
            ta = t + s * beat / 4
            if ta < dur:
                m = c[(b * 4 + s) % 4] + 24
                add(mix, note(hz(m), 0.12, 0.065, decay=13.0, wave_type="sine"), ta, 1.0)

    # Transition whooshes every 8 bars + before the final third
    for t in (4 * bar, 8 * bar, dur * 0.68, dur - 2.6):
        if 0 <= t < dur - 1:
            add(mix, whoosh(0.95, 0.22), t, 1.0)

    # Gentle fade in/out
    fade_in = int(SR * 0.6)
    fade_out = int(SR * 1.2)
    for i in range(min(fade_in, total)):
        mix[i] *= i / fade_in
    for i in range(min(fade_out, total)):
        mix[total - 1 - i] *= i / fade_out

    peak = max(1e-9, max(abs(x) for x in mix))
    scale = 0.82 / peak
    pcm = b"".join(struct.pack("<h", int(max(-1.0, min(1.0, x * scale)) * 32767)) for x in mix)
    with wave.open(args.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm)
    print(f"wrote {args.out}: {dur:.2f}s, {args.bpm:.0f} BPM, peak {peak:.3f}")


if __name__ == "__main__":
    main()
