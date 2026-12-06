# transcripts/synthetic

**SYNTHETIC transcripts, not real data.** These 48 files are written dialogues for the 24 planned consultations (8 cases x 3 pairs), in exactly the same format as the real transcripts will be and as [PriMock57 `transcripts/`](https://github.com/babylonhealth/primock57/tree/main/transcripts):

- one Praat TextGrid per speaker: `eg_sNN_pX_doctor.TextGrid` and `eg_sNN_pX_patient.TextGrid`
- one interval per utterance with `xmin` (start), `xmax` (end) and `text`; silences are empty intervals
- tags `<UNSURE>...</UNSURE>` and `<UNIN/>` as in PriMock57
- Egyptian Arabic in Arabic script, English terms in Latin script, numbers in Western digits, no diacritics (rules in `docs/03_transcription_guideline.md`)

The two-tier files the transcriber would make are in `raw/`. The per-speaker files were made from them with `scripts/split_textgrid.py`, the same step used for real data.

## How they were made

`scripts/make_synthetic_transcripts.py` writes each consultation from the case cards (same complaint, history, vitals, examination, diagnosis, brand names, doses and safety-net advice), then estimates timings from the number of words. The three pairs speak differently, as real doctors do:

| Pair | Doctor style | Patient style | English words (share of all words) |
| --- | --- | --- | --- |
| p1 | Many English medical terms | Few fillers | about 12% |
| p2 | Mixed Arabic and English | Chatty, more fillers; 2 `<UNSURE>` tags per file | about 7% |
| p3 | Mostly Arabic | Some fillers; 1 `<UNIN/>` tag per file | about 3% |

To regenerate (same output every time):

```bash
python scripts/make_synthetic_transcripts.py --out transcripts/synthetic
```

## What they are for

1. **Testing the scripts end to end** (merge, WER/CER, English-term error rate) before real data exists.
2. **Showing the transcriber (A1) the target format** for a full consultation, not only the short demo in `examples/`.
3. **Rehearsing the Madrid pipeline**: turned into synthetic speech (next section), they let IRYCIS check that Berta runs, file names match and the scoring works, before the real audio arrives.

## Synthetic audio from these transcripts

`scripts/make_synthetic_audio.py` reads `raw/` and makes 24 machine-voiced recordings with the Microsoft neural Egyptian Arabic voices (`ar-EG-ShakirNeural`, male, and `ar-EG-SalmaNeural`, female). Doctor and patient always get different voices, and each pair uses its own speed and pitch.

```bash
pip install edge-tts miniaudio                                   # once
python scripts/make_synthetic_audio.py --only eg_s01_p1          # one file, listen to it first
python scripts/make_synthetic_audio.py                           # all 24 (about 15-30 minutes, needs internet)
```

Output in `audio/synthetic/` (ignored by Git): `syn_eg_sNN_pX.wav` (16 kHz mono, both speakers on one track), `syn_eg_sNN_pX_doctor.TextGrid` and `syn_eg_sNN_pX_patient.TextGrid` re-timed to the audio, and `manifest.csv`. A stopped run continues where it stopped. `--engine test` makes beeps instead of voices to check everything offline.

This audio is clean speech read by a machine, with English words spoken by an Arabic voice. Berta's error rate on it says nothing about real Egyptian consultations. If it is sent to Madrid, label it **SYNTHETIC** and keep it apart from the real recordings.

## What they must NOT be used for

- **Not as the reference for scoring real recordings.** Real references are typed from the real audio and go in `transcripts/` (one level up).
- **Not as scripts for the actors.** The real consultations must be natural: the patient actor only gets the patient brief, and the doctor only gets the doctor brief. Reading a script would make the test unrealistic.
- **Not as results.** Any number computed on these files only shows that the pipeline works.

`scripts/validate_dataset.py` does not count this folder: it still reports `Transcripts 0/24` until real transcripts exist.

## Files

Real consultations will be longer (about 5-10 minutes); these are 2-4.5 minutes each, 77 minutes in total.

| Recording | Minutes | Doctor utterances | Patient utterances | Words | English share |
| --- | --- | --- | --- | --- | --- |
| eg_s01_p1 | 4.4 | 31 | 22 | 428 | 9.1% |
| eg_s01_p2 | 4.3 | 31 | 22 | 416 | 3.6% |
| eg_s01_p3 | 4.2 | 31 | 22 | 414 | 1.0% |
| eg_s02_p1 | 3.7 | 28 | 17 | 362 | 12.2% |
| eg_s02_p2 | 3.9 | 28 | 17 | 367 | 8.4% |
| eg_s02_p3 | 3.7 | 28 | 17 | 359 | 3.1% |
| eg_s03_p1 | 3.0 | 23 | 13 | 258 | 11.6% |
| eg_s03_p2 | 2.9 | 23 | 13 | 259 | 6.2% |
| eg_s03_p3 | 2.9 | 23 | 13 | 250 | 2.4% |
| eg_s04_p1 | 2.3 | 19 | 10 | 241 | 12.0% |
| eg_s04_p2 | 2.3 | 19 | 10 | 233 | 5.2% |
| eg_s04_p3 | 2.2 | 19 | 10 | 227 | 2.6% |
| eg_s05_p1 | 2.8 | 20 | 11 | 238 | 13.0% |
| eg_s05_p2 | 2.8 | 20 | 11 | 240 | 6.7% |
| eg_s05_p3 | 2.8 | 20 | 11 | 233 | 1.7% |
| eg_s06_p1 | 3.2 | 27 | 12 | 273 | 13.2% |
| eg_s06_p2 | 3.2 | 27 | 12 | 271 | 8.1% |
| eg_s06_p3 | 3.2 | 27 | 12 | 266 | 4.5% |
| eg_s07_p1 | 3.4 | 24 | 12 | 267 | 15.0% |
| eg_s07_p2 | 3.2 | 24 | 12 | 268 | 9.3% |
| eg_s07_p3 | 3.2 | 24 | 12 | 263 | 4.6% |
| eg_s08_p1 | 3.1 | 21 | 11 | 240 | 10.8% |
| eg_s08_p2 | 3.1 | 21 | 11 | 233 | 5.6% |
| eg_s08_p3 | 3.1 | 21 | 11 | 237 | 1.7% |

The case content is fictional and still a draft: the participating doctor reviews the case cards, and these files should be regenerated if the cards change.
