"""Route a user query to the right modality: image search, image caption,
or audio transcription.

Usage:
    python router.py "search: waiting room chairs"
    python router.py "caption: images/consultation_room.jpg"
    python router.py "transcribe: audio/consultation.wav"
"""
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).parent


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python router.py '<action>: <arg>'")
    cmd = sys.argv[1]
    if ":" not in cmd:
        raise SystemExit("Use '<action>: <arg>' e.g. 'search: waiting room'")
    action, arg = cmd.split(":", 1)
    action, arg = action.strip().lower(), arg.strip()

    if action == "search":
        subprocess.run([sys.executable, str(BASE / "search.py"), arg], check=True)
    elif action == "caption":
        subprocess.run([sys.executable, str(BASE / "caption_image.py"), arg], check=True)
    elif action == "transcribe":
        subprocess.run([sys.executable, str(BASE / "transcribe_audio.py"), arg], check=True)
    else:
        raise SystemExit(f"unknown action '{action}' - use search, caption or transcribe")


if __name__ == "__main__":
    main()
