"""Build a CLIP image index over the images/ folder.

Embeds every image with CLIP (ViT-B/32) and stores vectors + metadata so
search.py can retrieve the closest image for a text query.

Usage: python build_index.py
Output: index/clip_index.npz + index/metadata.json
"""
import json
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent
IMG_DIR = BASE / "images"
INDEX_DIR = BASE / "index"
INDEX_DIR.mkdir(exist_ok=True)


def main():
    import torch
    import clip

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model, preprocess = clip.load("ViT-B/32", device=device)

    paths = sorted(IMG_DIR.glob("*.jpg")) + sorted(IMG_DIR.glob("*.png"))
    if not paths:
        raise SystemExit("No images found in images/ - add at least 15 clinic photos.")

    embeddings = []
    metadata = []
    with torch.no_grad():
        for p in paths:
            img = preprocess(Image.open(p)).unsqueeze(0).to(device)
            feat = model.encode_image(img)
            feat = feat / feat.norm(dim=-1, keepdim=True)
            embeddings.append(feat.cpu().numpy()[0])
            metadata.append({"file": p.name, "path": str(p)})
            print(f"embedded {p.name}")

    np.save(INDEX_DIR / "clip_index.npy", np.array(embeddings))
    (INDEX_DIR / "metadata.json").write_text(json.dumps(metadata, indent=2))
    print(f"index built: {len(paths)} images -> {INDEX_DIR}")


if __name__ == "__main__":
    from PIL import Image
    main()
