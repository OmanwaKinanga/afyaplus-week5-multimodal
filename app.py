"""Gradio app tying the multimodal tools together.

Tabs:
  1. Image search    - CLIP index search
  2. Image caption   - BLIP-2 caption
  3. Audio transcript - faster-whisper transcript

Run: python app.py
"""
import subprocess
import sys
from pathlib import Path

import gradio as gr

BASE = Path(__file__).parent


def do_search(query):
    r = subprocess.run([sys.executable, str(BASE / "search.py"), query],
                       capture_output=True, text=True)
    return r.stdout or r.stderr


def do_caption(image_path):
    if not image_path:
        return "Please upload an image."
    r = subprocess.run([sys.executable, str(BASE / "caption_image.py"), image_path],
                       capture_output=True, text=True)
    return r.stdout or r.stderr


def do_transcribe(audio_path):
    if not audio_path:
        return "Please upload an audio file."
    r = subprocess.run([sys.executable, str(BASE / "transcribe_audio.py"), audio_path],
                       capture_output=True, text=True)
    return r.stdout or r.stderr


with gradio.Blocks(title="AfyaPlus Multimodal Assistant") as demo:
    gr.Markdown("# AfyaPlus Multimodal Assistant")
    with gr.Tab("Image search"):
        q = gr.Textbox(label="Describe what you are looking for")
        out = gr.Textbox(label="Top matches", lines=8)
        q.submit(do_search, q, out)
    with gr.Tab("Image caption"):
        img = gr.Image(type="filepath", label="Upload image")
        cap = gr.Textbox(label="Caption", lines=4)
        img.change(do_caption, img, cap)
    with gr.Tab("Audio transcript"):
        aud = gr.Audio(type="filepath", label="Upload audio")
        txt = gr.Textbox(label="Transcript", lines=6)
        aud.change(do_transcribe, aud, txt)

if __name__ == "__main__":
    demo.launch()
