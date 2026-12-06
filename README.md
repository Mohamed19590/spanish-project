# Spanish Project: Egyptian Arabic AI-Scribe Feasibility Test

This repository holds the Egyptian side's materials for the pre-proposal feasibility test with IRYCIS (Hospital Ramón y Cajal, Madrid). About 24 role-played outpatient consultations in Egyptian Arabic, with English medical terms, will be recorded in Egypt. IRYCIS will run them through the open-source scribe **Berta**, without fine-tuning. Transcription errors, note quality and structured-field accuracy will be measured against the human references kept here.

No real patients are involved. Every case is fictional, and every speaker is a consenting colleague.

The layout follows [PriMock57](https://github.com/babylonhealth/primock57) (Babylon Health, ACL 2022), so the same tooling and evaluation ideas carry over.

## Status

| Item | Status |
| --- | --- |
| Requirements for the Egyptian side | Drafted, see [REQUIREMENTS.md](REQUIREMENTS.md) |
| 8 case cards + reference fields | Drafted, to be reviewed by a participating doctor |
| Consent form and approval request | Templates, to be reviewed by ethics/legal |
| Protocols (recording, transcription, transfer, rating) | Drafted |
| Scripts (transcript merge, WER/CER, field accuracy, validator) | Working, tested on the synthetic demo in `examples/` |
| Recordings | Not started |

## Repository layout

```
spanish-project/
├── REQUIREMENTS.md            # the 7 Egyptian-side requirements, with owners and acceptance checks
├── case_cards/                # 8 fictional cases: patient brief + doctor brief (.md) and reference fields (.json)
├── audio/                     # recordings, NOT committed to Git (see audio/README.md)
├── transcripts/               # verbatim TextGrid transcripts, one file per speaker (PriMock57 style)
│   └── synthetic/             # SYNTHETIC full-length transcripts for all 24 consultations (for testing only)
├── notes/                     # reference clinical notes written by the doctor who played each case (JSON)
├── fields/                    # verified reference structured fields per recording (JSON)
├── consultation_checklists/   # recording-day checklist
├── human_eval_data/           # modified PDQI-9 form and rating-sheet template
├── metadata/                  # metadata.csv (24 planned recordings) and team_roster.csv
├── consent/                   # bilingual consent form template (signed forms never committed)
├── docs/                      # protocols, approval request, Berta setup, open decisions
├── berta/                     # suggested patch to force the WhisperX language, field-extraction prompt
├── examples/                  # SYNTHETIC demo files showing every format (not real data)
└── scripts/                   # Python tools (standard library only)
```

## Naming convention

One ID per recording, used across every folder:

```
eg_s{case}_p{pair}        e.g. eg_s03_p2 = Egypt, case 03 (gastroenteritis), pair 2
```

| Item | File |
| --- | --- |
| Audio (single central phone) | `audio/eg_s03_p2.wav` |
| Doctor transcript | `transcripts/eg_s03_p2_doctor.TextGrid` |
| Patient transcript | `transcripts/eg_s03_p2_patient.TextGrid` |
| Reference note | `notes/eg_s03_p2.json` |
| Verified reference fields | `fields/eg_s03_p2.json` |
| Case card | `case_cards/s03_gastroenteritis.md` and `case_cards/s03_fields.json` |

Both TextGrid files use the timeline of the same mixed audio file. This differs from PriMock57, which recorded doctor and patient on separate channels. The file pairing is kept, so the PriMock57-style merge script still works.

## The 8 cases

| ID | Case | Allergy to capture |
| --- | --- | --- |
| s01 | Hypertension follow-up, uncontrolled, stopped medication | None known |
| s02 | Type 2 diabetes follow-up, poor control, neuropathy | Septrin (co-trimoxazole) |
| s03 | Acute gastroenteritis after street food | Flagyl (metronidazole) |
| s04 | Acute tonsillitis | Penicillin (Augmentin) |
| s05 | Acute uncomplicated cystitis | None known |
| s06 | Dyspepsia, H. pylori positive, NSAID use | None known |
| s07 | Asthma, mild exacerbation | Aspirin |
| s08 | Acute mechanical low back pain | None known |

## Quick start for the scripts

Python 3.9+ is required. The scripts use only the standard library.

```bash
# merge doctor + patient TextGrids into one transcript (like PriMock57)
python scripts/textgrid_to_transcript.py --transcript_path examples --output_path /tmp/merged

# WER / CER of an ASR output against the reference (with Arabic normalisation)
python scripts/evaluate_wer.py --ref_doctor examples/eg_s00_demo_doctor.TextGrid \
    --ref_patient examples/eg_s00_demo_patient.TextGrid --hyp examples/eg_s00_demo_asr_output.txt \
    --terms case_cards/s01_fields.json

# precision / recall of extracted structured fields
python scripts/evaluate_fields.py --ref examples/eg_s00_demo_fields.json --hyp examples/eg_s00_demo_extracted_fields.json

# check the dataset is complete and correctly named
python scripts/validate_dataset.py --root .
```

On the synthetic demo, overall WER is 11.9% but the English-token error rate is 66.7%: most English medical words come out in Arabic script (`Concor` -> `الكونكور`, `follow-up` -> `فولو اب`). This is the gap the test is designed to measure.

## Start here

1. [REQUIREMENTS.md](REQUIREMENTS.md): the 7 things the Egyptian side must deliver, with owners and checks.
2. [docs/08_decisions_to_agree_with_madrid.md](docs/08_decisions_to_agree_with_madrid.md): settle these with IRYCIS before recording.
3. [docs/07_berta_setup_for_test.md](docs/07_berta_setup_for_test.md): how IRYCIS should configure Berta (WhisperX, not the English-only default).

## Privacy rules

- Audio never goes into Git. It travels only by the encrypted transfer in [docs/04_data_transfer_protocol.md](docs/04_data_transfer_protocol.md).
- Signed consent forms stay on paper or on an institutional drive in Egypt. Only consent IDs appear in `metadata/`.
- If a speaker accidentally says a real name or real health detail, the transcript marks it `<PII/>` and the audio segment is muted before transfer.

## Attribution

The folder structure, the TextGrid conventions (`<UNSURE>`, `<UNIN/>`) and `scripts/textgrid_to_transcript.py` are adapted from PriMock57 (Papadopoulos Korfiatis, Moramarco, Sarac and Savkov, ACL 2022), released under CC BY 4.0.
