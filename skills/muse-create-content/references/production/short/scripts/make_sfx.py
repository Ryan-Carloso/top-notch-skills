#!/usr/bin/env python3
"""Generate original, license-free sound effects for short-form videos.

Pure Python (standard library only). Writes 44.1 kHz 16-bit mono WAV files.
Usage: make_sfx.py --out public/story/sfx
"""
import argparse
import math
import pathlib
import random
import struct
import wave

SR = 44100


def write_wav(path: pathlib.Path, samples: list[float]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = max(1e-9, max(abs(s) for s in samples))
    scale = min(1.0, 0.82 / peak)
    data = b"".join(struct.pack("<h", int(max(-1, min(1, s * scale)) * 32767)) for s in samples)
    w = wave.open(str(path), "wb")
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(data)
    w.close()


def t_axis(dur: float) -> list[float]:
    return [i / SR for i in range(int(SR * dur))]


def env_ad(t: float, attack: float, decay: float) -> float:
    if t < attack:
        return t / max(attack, 1e-4)
    return math.exp(-(t - attack) / max(decay, 1e-4))


def whoosh(dur: float = 0.42, seed: int = 3) -> list[float]:
    rnd = random.Random(seed)
    out, y = [], 0.0
    for t in t_axis(dur):
        p = t / dur
        cutoff = 0.04 + 0.55 * math.sin(math.pi * p) ** 2
        y += cutoff * (rnd.uniform(-1, 1) - y)
        out.append(y * 2.2 * math.sin(math.pi * p) ** 2)
    return out


def pop(dur: float = 0.14, base: float = 420.0) -> list[float]:
    rnd = random.Random(11)
    out = []
    for t in t_axis(dur):
        p = t / dur
        freq = base * (1.0 - 0.65 * p)
        tone = math.sin(2 * math.pi * freq * t) * math.exp(-t * 38)
        click = rnd.uniform(-1, 1) * math.exp(-t * 160) * 0.55
        out.append(0.85 * tone + click)
    return out


def stamp(dur: float = 0.28) -> list[float]:
    rnd = random.Random(21)
    out, lp = [], 0.0
    for t in t_axis(dur):
        n = rnd.uniform(-1, 1)
        lp += 0.08 * (n - lp)
        thump = math.sin(2 * math.pi * (72 - 28 * t / dur) * t) * math.exp(-t * 20)
        out.append(0.9 * thump + 0.5 * lp * math.exp(-t * 55))
    return out


def coin(dur: float = 0.55, f0: float = 1480.0) -> list[float]:
    out = []
    for t in t_axis(dur):
        s = 0.0
        for mult, amp, dec in ((1.0, 0.55, 7.5), (1.5, 0.35, 10.0), (2.28, 0.22, 13.0)):
            s += amp * math.sin(2 * math.pi * f0 * mult * t) * math.exp(-t * dec)
        out.append(s)
    return out


def chaching(dur: float = 0.75) -> list[float]:
    a = coin(dur, 1480.0)
    b = coin(dur, 1860.0)
    delay = int(SR * 0.11)
    return [a[i] + (b[i - delay] * 0.9 if i >= delay else 0.0) for i in range(len(a))]


def riser(dur: float = 0.55, f_start: float = 160.0, f_end: float = 760.0, seed: int = 5) -> list[float]:
    rnd = random.Random(seed)
    out, phase, lp = [], 0.0, 0.0
    n = int(SR * dur)
    for i in range(n):
        t = i / SR
        p = t / dur
        f = f_start * (f_end / f_start) ** p
        phase += 2 * math.pi * f / SR
        lp += 0.15 * (rnd.uniform(-1, 1) - lp)
        out.append((0.55 * math.sin(phase) + 0.35 * lp) * (p ** 1.6) * (0.9 - 0.25 * p))
    return out


def impact(dur: float = 0.62, f0: float = 58.0) -> list[float]:
    rnd = random.Random(31)
    out = []
    for t in t_axis(dur):
        f = f0 * (1.0 - 0.35 * t / dur)
        body = math.sin(2 * math.pi * f * t) * math.exp(-t * 5.0)
        sub = math.sin(2 * math.pi * f * 0.5 * t) * math.exp(-t * 4.0) * 0.5
        click = rnd.uniform(-1, 1) * math.exp(-t * 130) * 0.35
        out.append(body + sub + click)
    return out


def tick(dur: float = 0.05, freq: float = 1700.0) -> list[float]:
    return [math.sin(2 * math.pi * freq * t) * math.exp(-t * 90) for t in t_axis(dur)]


def ding(dur: float = 0.9, f0: float = 880.0) -> list[float]:
    out = []
    for t in t_axis(dur):
        s = 0.55 * math.sin(2 * math.pi * f0 * t) * math.exp(-t * 5)
        s += 0.3 * math.sin(2 * math.pi * f0 * 1.5 * t) * math.exp(-t * 7)
        s += 0.15 * math.sin(2 * math.pi * f0 * 2.0 * t) * math.exp(-t * 9)
        out.append(s)
    return out


EFFECTS = {
    "whoosh": whoosh,
    "pop": pop,
    "stamp": stamp,
    "coin": coin,
    "chaching": chaching,
    "riser": riser,
    "impact": impact,
    "tick": tick,
    "ding": ding,
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="sfx")
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for name, fn in EFFECTS.items():
        samples = fn()
        path = out / f"{name}.wav"
        write_wav(path, samples)
        print(f"{name}: {len(samples) / SR:.2f}s -> {path}")


if __name__ == "__main__":
    main()
