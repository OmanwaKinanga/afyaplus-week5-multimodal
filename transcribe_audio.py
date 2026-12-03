"""Transcribe an audio file with faster-whisper (local) or Whisper API.

Usage:
    python transcribe_audio.py audio/consultation.wav
    python transcribe_audio.py --engine openai audio/consultation.wav
"""
import argparse
from pathlib import Path


def transcribe_local(path):
    from faster_whisper import WhisperModel
    model = WhisperModel("base", device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(path), beam_size=5)
    text = " ".join(seg.text for seg in segments)
    return text.strip(), info.language


def transcribe_openai(path):
    from openai import OpenAI
    client = OpenAI()
    with open(path, "rb") as f:
        resp = client.audio.transcriptions.create(model="whisper-1", file=f)
    return resp.text.strip(), "en"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--engine", choices=["local", "openai"], default="local")
    args = ap.parse_args()
    path = Path(args.audio)
    if not path.exists():
        raise SystemExit(f"not found: {path}")
    if args.engine == "openai":
        text, lang = transcribe_openai(path)
    else:
        text, lang = transcribe_local(path)
    print(f"language: {lang}")
    print(f"transcript: {text}")


if __name__ == "__main__":
    main()
