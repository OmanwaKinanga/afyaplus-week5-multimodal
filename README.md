# AfyaPlus Multimodal Assistant (Capstone 5)

CLIP image search + image captioning + whisper transcription,
wrapped in one Gradio app with a simple router.

## Layout
- `build_index.py` - embed images/ with CLIP ViT-B-32 -> index/
- `search.py` - text query -> top-5 similar images
- `caption_image.py` - image caption (BLIP local, or GPT-4o with --engine gpt4o)
- `transcribe_audio.py` - transcript (faster-whisper local, or Whisper API with --engine openai)
- `router.py` - CLI router: `python router.py "search: waiting room"`
- `make_outputs.py` - captions + transcripts for the whole folders -> outputs/*.json
- `evaluate.py` - caption keyword check, WER for transcripts, search hit@5 -> evaluation_report.md
- `app.py` - Gradio UI with three tabs (search / caption / transcript)
- `images/` - 15 clinic photos (.jpg)
- `audio/` - 4 sample voice notes (.wav)
- `models/vit_b_32.pth` - CLIP weights, downloaded once (not committed)
- `outputs/` - generated captions.json + transcripts.json

## Quick start
```bash
pip install torch torchvision pillow open-clip-torch faster-whisper gradio openai jiwer python-dotenv
# download the CLIP weights once (about 580 MB):
curl -L -o models/vit_b_32.pth https://github.com/mlfoundations/open_clip/releases/download/v0.2-weights/vit_b_32-laion2b_e16-af8dbd0c.pth
python build_index.py
python router.py "search: waiting room chairs"
python caption_image.py images/consultation_room.jpg
python transcribe_audio.py audio/appointment_booking.wav
python make_outputs.py        # needs OPENAI_API_KEY in .env for the cloud engines
python evaluate.py
python app.py                 # http://localhost:7860
```

## Results
- 15/15 captions matched the photo subject (keyword check)
- transcripts WER 0.00 on the 4 voice notes
- search hit@5: 6/7 queries returned the expected photo

See `evaluation_report.md` for the full table.

## Notes
- No GPU? CLIP and faster-whisper run on CPU, just slower.
- GPT-4o captioning and Whisper API need OPENAI_API_KEY credits.
