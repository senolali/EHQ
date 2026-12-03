# Correction: the 300-item secondary review was not independent (3 December 2026)

## What was recorded

The release records describe the fixed 300-item PCQ/HNQ secondary review as independent and blinded:

- `data/review/secondary_human_review_300.jsonl`: every row has `"independent_of_primary": true` and `"blinded_to_primary_decision": true` (reviewer `secondary_verifier_01`).
- `data/releases/EHQ-3000.json` (and the copy bundled in the package): each PCQ/HNQ item's notes say "Independent blinded 20% secondary review completed; release gate passed", and the protocol field `reviewer_must_differ_from_primary` is `true`.
- Earlier versions of `README.md`, `docs/EHQ-3000_DATA_CARD.md` and `data/README.md` repeated this.

## What is correct

The corresponding author did both reviews:
- the primary review of all 1,500 PCQ/HNQ items;
- the later re-check of the fixed stratified 300-item sample (30 per subcategory).

The re-check was therefore a second pass by the same person. It was **not independent** of the primary review and **not blinded** to it. The protocol requirement that the secondary reviewer differ from the primary reviewer was **not met**.

The re-check accepted all 300 items. A later audit found that one of them, HNQ-HIST-148, has a contested gold answer.

## What changes

- **Frozen files stay as published.** `EHQ-3000.json` (SHA-256 `3d8e440a21cca46907a2d70378bc1a9d2fc7690cf63ad20d320d3926bb19ddfa`) and `secondary_human_review_300.jsonl` are not edited, so existing hashes and runs stay reproducible. This note supersedes their independence and blinding fields and notes.
- **Documentation corrected.** `README.md`, the data card, `data/README.md`, `docs/protocol.md` and `CHANGELOG.md` now describe the re-check correctly.
- **The next dataset release will fix the data.** It will set `independent_of_primary: false` and `blinded_to_primary_decision: false`, and add a note that the same author performed both passes.
- **Scores are unaffected.** No item content, gold answer or score depends on this correction.
