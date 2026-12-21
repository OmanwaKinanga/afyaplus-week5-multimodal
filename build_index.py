"""Build a CLIP image index over the images/ folder.

Embeds every image with open_clip ViT-B-32 and stores vectors + metadata so
search.py can retrieve the closest image for a text query.

Usage: python build_index.py
Output: index/clip_index.npy + index/metadata.json
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).parent
IMG_DIR = BASE / "images"
INDEX_DIR = BASE / "index"
INDEX_DIR.mkdir(exist_ok=True)


def main():
    import open_clip
    import torch

    device = "cuda" if torch.cuda.is_available() else "cpu"
    weights = BASE / "models" / "vit_b_32.pth"  # laion2b_e16 checkpoint, downloaded once
    model, _, preprocess = open_clip.create_model_and_transforms(
        "ViT-B-32", pretrained=str(weights))
    model = model.to(device).eval()

    paths = sorted(IMG_DIR.glob("*.jpg")) + sorted(IMG_DIR.glob("*.png"))
    if not paths:
        raise SystemExit("No images found in images/ - add at least 15 clinic photos.")

    embeddings = []
    metadata = []
    with torch.no_grad():
        for p in paths:
            img = preprocess(Image.open(p).convert("RGB")).unsqueeze(0).to(device)
            feat = model.encode_image(img)
            feat = feat / feat.norm(dim=-1, keepdim=True)
            embeddings.append(feat.cpu().numpy()[0])
            metadata.append({"file": p.name, "path": str(p)})
            print(f"embedded {p.name}")

    np.save(INDEX_DIR / "clip_index.npy", np.array(embeddings))
    (INDEX_DIR / "metadata.json").write_text(json.dumps(metadata, indent=2))
    print(f"index built: {len(paths)} images -> {INDEX_DIR}")


if __name__ == "__main__":
    main()
