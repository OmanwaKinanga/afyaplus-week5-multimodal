# Capstone 5 memo - multimodal assistant

## What was built
A multimodal AfyaPlus assistant that can:
- search clinic photos by text description (CLIP ViT-B-32, laion2b_e16 weights)
- caption images (GPT-4o for the submitted outputs; BLIP local as fallback)
- transcribe patient voice notes (Whisper API for the submitted outputs; faster-whisper local as fallback)
- all three wrapped in one Gradio app (`app.py`) plus a CLI router

## Why these tools
- CLIP: fast text-to-image retrieval, runs locally on CPU.
- GPT-4o / Whisper API: good captions and clean transcripts; the local engines
  (BLIP, faster-whisper) are kept in the same scripts as no-cost fallbacks.
- Gradio: one simple page so non-technical staff can use it without the CLI.

## Outputs
- `outputs/captions.json` - one caption per image (15)
- `outputs/transcripts.json` - language + text per audio file (4)
- `index/` - CLIP vectors + metadata for search

## Evaluation (`evaluate.py` -> `evaluation_report.md`)
- Captions: 15/15 mention the photo subject (keyword check).
- Transcripts: mean WER 0.00 vs the recorded scripts.
- Search: 6/7 test queries returned the expected photo in the top 5
  ("children play area" missed - the photo is abstract circles).

## Risks
- The 15 photos are simple illustrations; real clinic photos may retrieve worse.
- Whisper can struggle with heavy accents; test with real patient audio.
- Captions still need a human check before anything goes into a record.
- Cloud engines send data to OpenAI - strip patient identifiers first (Kenya DPA).
