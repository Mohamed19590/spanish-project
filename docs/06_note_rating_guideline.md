# 06. Note rating guideline

Two doctors (R1, R2) rate every note Berta produces, blind to which system variant made it, using the modified PDQI-9 plus a list of incorrect statements and omissions. Each rater works alone; scores are compared only afterwards.

## Blinding

1. The coordinator gives each Berta note a random code (e.g. `N-07`) and shuffles the order.
2. The key linking codes to recordings and variants is kept in `human_eval_data/blinding_key.csv`, which is excluded from Git until rating ends.
3. Raters never rate notes from cases they acted in.

## For each note

1. Read the reference transcript of the recording (`transcripts/`, merged with `scripts/textgrid_to_transcript.py`). The transcript, not the case card, is the source of truth: only what was said counts.
2. Read the Berta note.
3. Score the 9 PDQI-9 items from 1 to 5 (`human_eval_data/pdqi9_modified_form.md`).
4. List **incorrect statements** (in the note but wrong or never said) and **omissions** (said and important, but missing). Start critical ones with `!` and others with `-`, as in PriMock57. Critical means it could change care: wrong drug, dose, allergy or diagnosis.
5. Optional: time how long it takes to correct the note into an acceptable one (post-edit time in seconds).
6. Write the scores in your copy of `human_eval_data/rating_sheet_template.csv`.

## Calibration

Before rating, both raters score the demo note in `examples/` and discuss any score that differs by 2 or more points.

## Workload

24 notes per rater per system variant, about 5-10 minutes per note.
