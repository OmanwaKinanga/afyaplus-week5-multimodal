# Week 5 evaluation report

## Captions (keyword check)
Score: 15/15 images had an expected word

- PASS `cafeteria.jpg` - "The image shows a simplistic drawing of a tree accompanied by the word "Cafeteria" in the corner."
- PASS `children_corner.jpg` - "The clinic image features a children's area with four colorful circles in red, blue, yellow, and green on a beige background."
- PASS `consultation_room.jpg` - "The image shows a minimalistic design of a "Consultation Room" layout with a green background and a simple rectangular section."
- PASS `entrance.jpg` - "The image shows a simple illustration of a door labeled "Entrance," with a blue frame and a lighter blue door, set against a light blue background."
- PASS `hallway.jpg` - "The image depicts a simple hallway in a clinic, featuring a brown framed area on a light beige wall, with the word "Hallway" in the top left corner."
- PASS `lab_bench.jpg` - "The image shows a stylized illustration of a laboratory flask with a blue liquid inside."
- PASS `nurse_station.jpg` - "The image features a minimalist illustration of a clinic with a blue square representing a nurse station and a brown rectangle indicating a counter or desk."
- PASS `parking.jpg` - "The image shows a simple illustration of a red car with black wheels labeled "Parking.""
- PASS `pharmacy_shelf.jpg` - "The image shows a simple diagram with seven blue and gray vertical rectangles under the label "Pharmacy.""
- PASS `reception_desk.jpg` - "The image shows a simple illustration of a reception desk labeled "Reception.""
- PASS `records_room.jpg` - "The image shows shelves labeled "Records" filled with neatly arranged beige folders."
- PASS `triage_area.jpg` - "The image shows a simple representation labeled "Triage" with five vertical pink rectangles on a light grey background."
- PASS `vaccine_fridge.jpg` - "The image shows a diagram labeled "Vaccine Fridge," depicting a two-door refrigeration unit against a light blue background."
- PASS `waiting_room.jpg` - "The image appears to be a minimalist design labeled "Waiting Room," featuring three block-like shapes on a light background."
- PASS `xray_viewer.jpg` - "This image shows a modern clinic reception area with a clean, minimalist design featuring a seating area and a reception desk."

## Transcripts (word error rate vs recorded script)
Mean WER: 0.00 (0.00 = perfect)

- `appointment_booking.wav` WER=0.00
  - ref: Hello, I would like to book an appointment for a checkup next Tuesday morning.
  - hyp: Hello, I would like to book an appointment for a checkup next Tuesday morning.
- `emergency.wav` WER=0.00
  - ref: My baby is having convulsions. What should I do?
  - hyp: My baby is having convulsions. What should I do?
- `insurance_question.wav` WER=0.00
  - ref: Can I use my SHIF cover for a dental cleaning?
  - hyp: Can I use my SHIF cover for a dental cleaning?
- `prescription_refill.wav` WER=0.00
  - ref: Please I need a refill of my blood pressure medication.
  - hyp: Please I need a refill of my blood pressure medication.

## Search (expected image in top 5)
Score: 6/7 queries hit

- "waiting room chairs" -> `waiting_room.jpg` at rank 1
- "where can I park my car" -> `parking.jpg` at rank 1
- "children play area" -> `children_corner.jpg` at rank miss
- "fridge where vaccines are kept" -> `vaccine_fridge.jpg` at rank 2
- "lab bench with flask" -> `lab_bench.jpg` at rank 1
- "shelf of medicines" -> `pharmacy_shelf.jpg` at rank 2
- "reception front desk" -> `reception_desk.jpg` at rank 1

## Summary

| Part | Score |
|---|---|
| Captions | 100% |
| Transcripts (1 - WER) | 100% |
| Search hit@5 | 86% |