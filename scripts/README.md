# scripts

Python 3.9+, standard library only (`rapidfuzz` is optional and only speeds up CER).

| Script | What it does |
| --- | --- |
| `split_textgrid.py` | Splits the transcriber's two-tier TextGrid (`Doctor`, `Patient`) into PriMock57-style `_doctor` / `_patient` files |
| `textgrid_to_transcript.py` | Merges doctor and patient TextGrids into one transcript per recording (adapted from PriMock57) |
| `arabic_normalize.py` | The text normalisation applied before WER/CER (diacritics, alef/ya/taa marbuta, digits, punctuation) |
| `evaluate_wer.py` | WER, CER, English-token error rate and term error rate, for one recording or a whole folder |
| `evaluate_fields.py` | Precision/recall for diagnoses, medications (plus dose/frequency), allergies and vitals |
| `validate_dataset.py` | Checks naming, completeness and TextGrid validity; prints progress out of 24 |
| `make_synthetic_transcripts.py` | Writes SYNTHETIC PriMock57-style transcripts for all 24 consultations into `transcripts/synthetic/` (testing and training only) |
| `colab_voicetut_synthetic_audio.ipynb` | Google Colab notebook (free GPU): voices chosen synthetic transcripts with VoiceTut-TTS, a natural Egyptian Arabic voice model with Arabic/English code-switching (default: 3 recordings) |
| `make_synthetic_audio.py` | Turns those transcripts into SYNTHETIC recordings with Egyptian Arabic neural voices (`audio/synthetic/syn_*.wav` + re-timed TextGrids); needs `pip install edge-tts miniaudio` and internet |
| `utils.py` | Shared TextGrid reading/writing and tag handling |

Try them on the synthetic demo:

```bash
python scripts/evaluate_wer.py --ref_doctor examples/eg_s00_demo_doctor.TextGrid \
    --ref_patient examples/eg_s00_demo_patient.TextGrid \
    --hyp examples/eg_s00_demo_asr_output.txt --terms case_cards/s01_fields.json --show_errors
python scripts/evaluate_fields.py --ref examples/eg_s00_demo_fields.json --hyp examples/eg_s00_demo_extracted_fields.json
```

**English-token error rate** counts substitutions and deletions of Latin-script reference tokens. It shows how often the English part of code-switched speech is lost, e.g. when `Concor` comes out as `كونكور`. Insertions are not counted because they cannot be attributed to a reference word.
