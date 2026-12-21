"""Evaluate the three parts of the assistant.

- captions: does each caption mention the thing the photo is of? (keyword check)
- transcripts: word error rate (WER) vs the text that was recorded
- search: is the expected photo in the top 5 for a text query? (hit@5)

Reads outputs/captions.json and outputs/transcripts.json (run make_outputs.py
first). Writes evaluation_report.md.

Usage: python evaluate.py
"""
import json
import sys
from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "outputs"

# what each photo is of - any one of these words in the caption counts as correct
CAPTION_KEYWORDS = {
    "cafeteria.jpg": ["cafeteria", "food", "canteen"],
    "children_corner.jpg": ["children", "kids", "play"],
    "consultation_room.jpg": ["consultation", "room"],
    "entrance.jpg": ["entrance", "door"],
    "hallway.jpg": ["hallway", "corridor", "wall"],
    "lab_bench.jpg": ["lab", "flask", "laboratory"],
    "nurse_station.jpg": ["nurse", "station", "counter", "desk", "clinic"],
    "parking.jpg": ["car", "parking"],
    "pharmacy_shelf.jpg": ["pharmacy", "shelf", "medicine"],
    "reception_desk.jpg": ["reception", "desk"],
    "records_room.jpg": ["records", "folder", "shelv", "file"],
    "triage_area.jpg": ["triage"],
    "vaccine_fridge.jpg": ["vaccine", "fridge", "refriger"],
    "waiting_room.jpg": ["waiting"],
    "xray_viewer.jpg": ["clinic", "x-ray", "xray", "screen", "reception"],
}

# the exact text each audio file was recorded from
REFERENCES = {
    "appointment_booking.wav": "Hello, I would like to book an appointment for a checkup next Tuesday morning.",
    "emergency.wav": "My baby is having convulsions. What should I do?",
    "insurance_question.wav": "Can I use my SHIF cover for a dental cleaning?",
    "prescription_refill.wav": "Please I need a refill of my blood pressure medication.",
}

SEARCH_QUERIES = {
    "waiting room chairs": "waiting_room.jpg",
    "where can I park my car": "parking.jpg",
    "children play area": "children_corner.jpg",
    "fridge where vaccines are kept": "vaccine_fridge.jpg",
    "lab bench with flask": "lab_bench.jpg",
    "shelf of medicines": "pharmacy_shelf.jpg",
    "reception front desk": "reception_desk.jpg",
}


def eval_captions(caps):
    rows = []
    for fname, keywords in CAPTION_KEYWORDS.items():
        cap = caps.get(fname, "")
        hit = any(k in cap.lower() for k in keywords)
        rows.append((fname, cap, hit))
    return rows


def eval_transcripts(trans):
    import jiwer
    rows = []
    for fname, ref in REFERENCES.items():
        hyp = trans.get(fname, {}).get("text", "")
        wer = jiwer.wer(ref, hyp)
        rows.append((fname, ref, hyp, wer))
    return rows


def eval_search():
    import subprocess
    rows = []
    for query, expected in SEARCH_QUERIES.items():
        r = subprocess.run([sys.executable, str(BASE / "search.py"), query],
                           capture_output=True, text=True, env={**__import__("os").environ})
        files = [ln.split(". ", 1)[1].split("  ")[0] for ln in r.stdout.strip().splitlines()
                 if ln[:2].rstrip(".").isdigit()]
        try:
            rank = files.index(expected) + 1
        except ValueError:
            rank = None
        rows.append((query, expected, rank, r.stdout.strip()))
    return rows


def main():
    caps = json.loads((OUT / "captions.json").read_text())
    trans = json.loads((OUT / "transcripts.json").read_text())

    cap_rows = eval_captions(caps)
    tr_rows = eval_transcripts(trans)
    se_rows = eval_search()

    cap_score = sum(h for _, _, h in cap_rows) / len(cap_rows)
    mean_wer = sum(w for *_, w in tr_rows) / len(tr_rows)
    search_score = sum(r is not None and r <= 5 for _, _, r, _ in se_rows) / len(se_rows)

    lines = ["# Week 5 evaluation report", ""]
    lines += ["## Captions (keyword check)",
              f"Score: {sum(h for _, _, h in cap_rows)}/{len(cap_rows)} images had an expected word", ""]
    for fname, cap, hit in cap_rows:
        lines.append(f"- {'PASS' if hit else 'FAIL'} `{fname}` - \"{cap}\"")
    lines += ["", "## Transcripts (word error rate vs recorded script)",
              f"Mean WER: {mean_wer:.2f} (0.00 = perfect)", ""]
    for fname, ref, hyp, wer in tr_rows:
        lines.append(f"- `{fname}` WER={wer:.2f}")
        lines.append(f"  - ref: {ref}")
        lines.append(f"  - hyp: {hyp}")
    lines += ["", "## Search (expected image in top 5)",
              f"Score: {sum(r is not None and r <= 5 for _, _, r, _ in se_rows)}/{len(se_rows)} queries hit", ""]
    for query, expected, rank, _ in se_rows:
        lines.append(f"- \"{query}\" -> `{expected}` at rank {rank or 'miss'}")
    lines += ["", "## Summary", "",
              f"| Part | Score |", "|---|---|",
              f"| Captions | {cap_score:.0%} |",
              f"| Transcripts (1 - WER) | {1 - mean_wer:.0%} |",
              f"| Search hit@5 | {search_score:.0%} |"]

    report = "\n".join(lines)
    (BASE / "evaluation_report.md").write_text(report)
    print(report)


if __name__ == "__main__":
    main()
