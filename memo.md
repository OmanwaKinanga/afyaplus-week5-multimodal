# Capstone 5 memo - multimodal assistant

## What was built
A multimodal AfyaPlus assistant that can:
- search clinic photos by text description (CLIP ViT-B/32)
- caption images (BLIP-2 locally, GPT-4o if credits available)
- transcribe patient voice notes (faster-whisper locally, Whisper API optional)

## Why these tools
- CLIP: fast, runs locally, good text-image retrieval.
- BLIP-2: strong local captioner; GPT-4o is the cloud upgrade path.
- faster-whisper: accurate, runs on CPU, no API cost.

## Gradio app
Three tabs (search / caption / transcript) so non-technical staff can
use it without the CLI.

## Risks
- Index quality depends on the 15+ images provided.
- Whisper struggles with heavy accents; test with real clinic audio.
- BLIP-2 captions can be generic on medical images - always review.
