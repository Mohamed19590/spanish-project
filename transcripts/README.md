# transcripts

Verbatim, utterance-level transcripts in Praat TextGrid format, as in PriMock57: one file per speaker, `eg_sNN_pX_doctor.TextGrid` and `eg_sNN_pX_patient.TextGrid`. Each utterance is an interval with `xmin` (start), `xmax` (end) and `text`.

Unlike PriMock57, both files use the timeline of the same mixed recording.

- The transcriber works in one two-tier file in `transcripts/raw/` and runs `scripts/split_textgrid.py`.
- Rules and tags (`<UNSURE>`, `<UNIN/>`, `<PII/>`): `docs/03_transcription_guideline.md`.
- A worked example is in `examples/eg_s00_demo_doctor.TextGrid` and `examples/eg_s00_demo_patient.TextGrid`.
- Full-length **synthetic** transcripts for all 24 planned consultations, in this exact format, are in [`synthetic/`](synthetic/README.md). They are for testing and training only, never a reference for real audio.
