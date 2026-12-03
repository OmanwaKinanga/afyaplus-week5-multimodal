# AfyaPlus Multimodal Assistant (Capstone 5)

CLIP image search + BLIP-2 captioning + faster-whisper transcription,
wrapped in a Gradio app with a simple router.

## Layout
- `build_index.py` - embed images/ with CLIP ViT-B/32 -> index/
- `search.py` - text query -> top-5 similar images
- `caption_image.py` - BLIP-2 caption (or GPT-4o with --engine gpt4o)
- `transcribe_audio.py` - faster-whisper transcript (or Whisper API)
- `router.py` - CLI router: `python router.py "search: waiting room"`
- `app.py` - Gradio UI with three tabs
- `images/` - put at least 15 clinic photos here (.jpg/.png)
- `audio/` - sample audio files (.wav/.mp3)

## Quick start
```bash
pip install torch torchvision pillow open-clip-torch faster-whisper gradio
# or: pip install git+https://github.com/openai/CLIP.git
python build_index.py
python router.py "search: waiting room chairs"
python caption_image.py images/consultation_room.jpg
python transcribe_audio.py audio/consultation.wav
python app.py
```

## Notes
- No GPU? CLIP and faster-whisper run on CPU, just slower.
- GPT-4o captioning and Whisper API need OPENAI_API_KEY credits.
