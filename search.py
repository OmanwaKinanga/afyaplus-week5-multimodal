"""Search the CLIP index with a text query.

Usage: python search.py "waiting room chairs"
Prints the top-5 most similar images with similarity scores.
"""
import json
import sys
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent
INDEX_DIR = BASE / "index"


def main():
    if len(sys.argv) < 2:
        raise SystemExit('Usage: python search.py "your query"')
    query = " ".join(sys.argv[1:])

    import torch
    import clip

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model, _ = clip.load("ViT-B/32", device=device)

    vecs = np.load(INDEX_DIR / "clip_index.npy")
    meta = json.loads((INDEX_DIR / "metadata.json").read_text())

    with torch.no_grad():
        text = clip.tokenize([query]).to(device)
        feat = model.encode_text(text)
        feat = feat / feat.norm(dim=-1, keepdim=True)
        qvec = feat.cpu().numpy()[0]

    sims = vecs @ qvec
    top = np.argsort(sims)[::-1][:5]
    for rank, idx in enumerate(top, 1):
        print(f"{rank}. {meta[idx]['file']}  (similarity {sims[idx]:.3f})")


if __name__ == "__main__":
    main()
