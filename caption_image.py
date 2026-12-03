"""Caption an image with BLIP-2 (local fallback) or GPT-4o (if credits).

Usage:
    python caption_image.py images/consultation_room.jpg
    python caption_image.py --engine gpt4o images/consultation_room.jpg
"""
import argparse
import base64
import os
from pathlib import Path


def caption_blip(path):
    from transformers import BlipProcessor, Blip2ForConditionalGeneration
    import torch
    from PIL import Image

    processor = BlipProcessor.from_pretrained("Salesforce/blip2-opt-2.7b")
    model = Blip2ForConditionalGeneration.from_pretrained(
        "Salesforce/blip2-opt-2.7b", torch_dtype=torch.float16
    ).to("cuda" if torch.cuda.is_available() else "cpu")
    image = Image.open(path).convert("RGB")
    inputs = processor(images=image, return_tensors="pt").to(model.device)
    out = model.generate(**inputs, max_new_tokens=50)
    return processor.decode(out[0], skip_special_tokens=True)


def caption_gpt4o(path):
    from openai import OpenAI
    client = OpenAI()
    b64 = base64.b64encode(Path(path).read_bytes()).decode()
    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe this clinic image in one sentence."},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
            ],
        }],
        max_tokens=100,
    )
    return resp.choices[0].message.content.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--engine", choices=["blip", "gpt4o"], default="blip")
    args = ap.parse_args()
    path = Path(args.image)
    if not path.exists():
        raise SystemExit(f"not found: {path}")
    caption = caption_gpt4o(path) if args.engine == "gpt4o" else caption_blip(path)
    print(f"{path.name}: {caption}")


if __name__ == "__main__":
    main()
