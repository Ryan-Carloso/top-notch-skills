#!/usr/bin/env python3
"""Clone a presenter's voice from a video/audio clip with Cartesia Instant Voice Clone.

Usage:
  python3 cartesia_clone_voice.py --media host.mp4 --out voice-clone.json \
      --name "Apresentador" --language pt [--key-file PATH] [--ffmpeg PATH]

Extracts up to 60 s of mono 44.1 kHz WAV, uploads it to
POST https://api.cartesia.ai/voices/clone and saves the returned voice id.
Never hardcode or print the API key.
"""
import argparse
import json
import os
import pathlib
import secrets
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

ENDPOINT = "https://api.cartesia.ai/voices/clone"
API_VERSION = "2026-08-14"


def load_key(path: str | None) -> str:
    if path:
        return pathlib.Path(path).expanduser().read_text(encoding="utf-8").strip()
    env = os.environ.get("CARTESIA_API_KEY", "").strip()
    if env:
        return env
    raise SystemExit("Defina CARTESIA_API_KEY ou passe --key-file (caminho do Vault).")


def extract_wav(ffmpeg: str, media: pathlib.Path, wav: pathlib.Path, max_seconds: int, start: float) -> None:
    cmd = [ffmpeg, "-v", "error", "-y"]
    if start > 0:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(media), "-t", str(max_seconds), "-vn", "-ac", "1", "-ar", "44100",
            "-c:a", "pcm_s16le", str(wav)]
    subprocess.run(cmd, check=True)


def multipart(fields: dict[str, str], file_field: str, filename: str, data: bytes, content_type: str) -> tuple[bytes, str]:
    boundary = "----OpenBot" + secrets.token_hex(12)
    out = bytearray()
    for name, value in fields.items():
        out += f"--{boundary}\r\n".encode()
        out += f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode()
        out += str(value).encode("utf-8") + b"\r\n"
    out += f"--{boundary}\r\n".encode()
    out += f'Content-Disposition: form-data; name="{file_field}"; filename="{filename}"\r\n'.encode()
    out += f"Content-Type: {content_type}\r\n\r\n".encode()
    out += data + b"\r\n"
    out += f"--{boundary}--\r\n".encode()
    return bytes(out), boundary


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--media", required=True, help="Video or audio file (mp4/mov/mp3/wav)")
    ap.add_argument("--out", required=True, help="JSON file to store the cloned voice info")
    ap.add_argument("--name", default="Apresentador")
    ap.add_argument("--language", default="pt")
    ap.add_argument("--description", default="Voz do apresentador")
    ap.add_argument("--access", default="private", choices=["private", "public"])
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--max-seconds", type=int, default=60)
    ap.add_argument("--key-file")
    ap.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or "")
    args = ap.parse_args()

    if not args.ffmpeg:
        raise SystemExit("ffmpeg não encontrado; passe --ffmpeg /caminho/ffmpeg.")
    media = pathlib.Path(args.media).expanduser().resolve()
    if not media.exists():
        raise SystemExit(f"Arquivo não encontrado: {media}")

    key = load_key(args.key_file)
    with tempfile.TemporaryDirectory() as tmp:
        wav = pathlib.Path(tmp) / "host-voice.wav"
        extract_wav(args.ffmpeg, media, wav, args.max_seconds, args.start)
        clip = wav.read_bytes()
        if len(clip) > 16 * 1024 * 1024:
            raise SystemExit("Clipe passou de 16 MB; reduza --max-seconds.")

    fields = {
        "name": args.name,
        "language": args.language,
        "description": args.description,
        "access": args.access,
    }
    body, boundary = multipart(fields, "clip", "host-voice.wav", clip, "audio/wav")
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={
            "Authorization": f"Bearer {key}",
            "Cartesia-Version": API_VERSION,
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Content-Length": str(len(body)),
        },
        method="POST",
    )
    try:
        resp = json.loads(urllib.request.urlopen(req, timeout=120).read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:600]
        raise SystemExit(f"Cartesia recusou o clone: {exc.code} {detail}")

    keep = {k: resp.get(k) for k in ("id", "name", "language", "access", "visibility", "description", "created_at") if k in resp}
    if not keep.get("id"):
        raise SystemExit(f"Resposta sem id de voz: {resp}")
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(keep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"voz clonada: {keep['id']} | {keep.get('name')} | {keep.get('language')} -> {out}")


if __name__ == "__main__":
    main()
