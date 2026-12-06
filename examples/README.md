# examples (SYNTHETIC)

Everything in this folder is invented to demonstrate the file formats and scripts. It is not a real recording and contains no real person's data. The demo follows case `s01` (hypertension).

| File | What it shows |
| --- | --- |
| `eg_s00_demo_doctor.TextGrid`, `eg_s00_demo_patient.TextGrid` | Reference transcript format (PriMock57 style) |
| `eg_s00_demo_asr_output.txt` | An imagined ASR output with typical errors: English terms written in Arabic script (`Concor` -> `الكونكور`) |
| `eg_s00_demo_note.json` | Reference note format |
| `eg_s00_demo_fields.json` | Verified reference fields: case s01 minus what was not said |
| `eg_s00_demo_extracted_fields.json` | Imagined scribe extraction with one missed diagnosis and one wrong dose |

Run the scripts on them as shown in `scripts/README.md`.
