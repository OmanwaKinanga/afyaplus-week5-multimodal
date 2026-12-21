"""Generate captions for every image and transcripts for every audio file.

Uses the cloud engines (gpt-4o captions, whisper-1 transcripts) since they were
available; the local engines still work as fallbacks in the CLI scripts.
Output: outputs/captions.json and outputs/transcripts.json

Usage: python make_outputs.py
"""
import json
from pathlib import Path

from dotenv import load_dotenv

from caption_image import caption_gpt4o
from transcribe_audio import transcribe_openai

BASE = Path(__file__).parent
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)
load_dotenv(BASE / ".env")


def caption_all():
    captions = {}
    for p in sorted((BASE / "images").glob("*.jpg")) + sorted((BASE / "images").glob("*.png")):
        captions[p.name] = caption_gpt4o(p)
        print(f"{p.name}: {captions[p.name]}")
    (OUT / "captions.json").write_text(json.dumps(captions, indent=2))
    print(f"-> {OUT / 'captions.json'}")


def transcribe_all():
    transcripts = {}
    for p in sorted((BASE / "audio").glob("*.wav")) + sorted((BASE / "audio").glob("*.mp3")):
        text, lang = transcribe_openai(p)
        transcripts[p.name] = {"language": lang, "text": text}
        print(f"{p.name} [{lang}]: {text}")
    (OUT / "transcripts.json").write_text(json.dumps(transcripts, indent=2))
    print(f"-> {OUT / 'transcripts.json'}")


if __name__ == "__main__":
    caption_all()
    transcribe_all()
