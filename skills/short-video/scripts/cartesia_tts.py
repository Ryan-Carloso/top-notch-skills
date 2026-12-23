#!/usr/bin/env python3
"""Generate narration blocks with Cartesia and measure durations (any language).

Usage:
  python3 cartesia_tts.py --out audio/ --segments segments.json \
      [--key-file PATH] [--voice-id ID] [--speed 1.12] [--model sonic-3]

segments.json can be {"a": "texto", "b": "texto"} or [{"id": "a", "text": "texto"}].
Never hardcode or print the API key.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://api.cartesia.ai/tts/bytes"
DEFAULT_VOICE = "07b6f895-78b9-4921-8e10-8a21c99c2e8a"  # Rafael - Dynamic Speaker (pt-BR)


def load_key(path: str | None) -> str:
    if path:
        return pathlib.Path(path).expanduser().read_text(encoding="utf-8").strip()
    env = os.environ.get("CARTESIA_API_KEY", "").strip()
    if env:
        return env
    raise SystemExit("Defina CARTESIA_API_KEY ou passe --key-file (caminho do Vault).")


def load_segments(path: str) -> list[tuple[str, str]]:
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return [(str(k), str(v)) for k, v in data.items()]
    if isinstance(data, list):
        return [(str(x["id"]), str(x["text"])) for x in data]
    raise SystemExit("segments.json deve ser objeto {id: texto} ou lista [{id, text}].")


def probe_duration(ffprobe: str, file: pathlib.Path) -> float | None:
    if not ffprobe:
        return None
    out = subprocess.check_output(
        [ffprobe, "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(file)]
    ).decode().strip()
    return round(float(out), 3)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--segments", required=True)
    ap.add_argument("--key-file")
    ap.add_argument("--voice-id", default=DEFAULT_VOICE)
    ap.add_argument("--speed", type=float, default=1.12)
    ap.add_argument("--language", default="pt", help="Cartesia language code (pt, en, es, ...)")
    ap.add_argument("--model", default="sonic-3")
    ap.add_argument("--ffprobe", default=shutil.which("ffprobe") or "")
    args = ap.parse_args()

    key = load_key(args.key_file)
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    durations: dict[str, float | None] = {}

    for seg_id, text in load_segments(args.segments):
        body = {
            "model_id": args.model,
            "transcript": text,
            "voice": {"mode": "id", "id": args.voice_id},
            "language": args.language,
            "output_format": {"container": "mp3", "sample_rate": 44100, "bit_rate": 128000},
            "generation_config": {"speed": args.speed},
        }
        req = urllib.request.Request(
            ENDPOINT,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "X-API-Key": key,
                "Cartesia-Version": "2024-11-13",
                "Content-Type": "application/json",
            },
        )
        try:
            audio = urllib.request.urlopen(req, timeout=120).read()
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:400]
            raise SystemExit(f"Cartesia falhou em '{seg_id}': {exc.code} {detail}")
        dest = out / f"{seg_id}.mp3"
        dest.write_bytes(audio)
        durations[seg_id] = probe_duration(args.ffprobe, dest)
        print(f"{seg_id}: {len(audio)} bytes, {durations[seg_id]} s -> {dest}")

    (out / "durations.json").write_text(
        json.dumps(durations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("Durações salvas em", out / "durations.json")


if __name__ == "__main__":
    main()
