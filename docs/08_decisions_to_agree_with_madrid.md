# 08. Decisions to agree with IRYCIS before recording

Twelve points must be agreed in writing before the first recording; changing them later means re-transcribing or re-recording. The "Proposed" column is the Egyptian side's suggestion.

| # | Decision | Proposed | Agreed |
| --- | --- | --- | --- |
| 1 | The 8 scenarios | The 8 cards in `case_cards/`; IRYCIS uses the same cards for Spanish | [ ] |
| 2 | Script for English terms | English words in Latin script; Arabic prefix written separately (`ال Concor`) | [ ] |
| 3 | Normalisation before WER | Rules in `scripts/arabic_normalize.py`; report CER as well as WER | [ ] |
| 4 | English-term metric | English-token error rate (all Latin-script reference tokens) plus term error rate on each card's `english_terms` | [ ] |
| 5 | Reference note | English, the doctor's usual shorthand, history / examination / impression / plan, written the same day | [ ] |
| 6 | Field schema and "spoken only" rule | `case_cards/README.md` schema; per-recording reference keeps only what was said | [ ] |
| 7 | Brand vs generic names | Equivalent for matching (`scripts/evaluate_fields.py`) | [ ] |
| 8 | Berta configuration | WhisperX large-v3; runs A (auto) and B (forced `ar`); LLM and template fixed and recorded | [ ] |
| 9 | Stronger Arabic model variant (run C) | Decide now, so raters know whether to expect 24 or 48 notes | [ ] |
| 10 | Recording format | Single central phone as test input; 16 kHz mono WAV copy delivered; originals kept | [ ] |
| 11 | Transfer and retention | Encrypted 7z + SFTP/secure share + SHA-256; retention date in the consent form | [ ] |
| 12 | Ownership, authorship, release | Joint ownership; co-authorship on any report or paper; open release only with consent option B | [ ] |

Open questions outside the table:

- Which Egyptian institution(s) will be the named partners, and is the same institution providing the clinicians for this test?
- Who at IRYCIS is the technical contact for the Berta runs?
