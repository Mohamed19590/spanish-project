# 03. Transcription guideline

Transcribe every word exactly as spoken, in Praat TextGrid format, with Arabic in Arabic script and English in Latin script. These references are the "correct answers" for the WER metrics, so consistency matters more than speed.

## Tools

- [Praat](https://www.fon.hum.uva.nl/praat/) (free). Open the audio (`Open > Read from file`), then `Annotate > To TextGrid...` with tier names `Doctor Patient` (two interval tiers).
- Save as **text file** in `transcripts/raw/<recording_id>.TextGrid` (e.g. `transcripts/raw/eg_s03_p2.TextGrid`).
- Then run `python scripts/split_textgrid.py --raw_path transcripts/raw --output_path transcripts` to produce the PriMock57-style `_doctor` and `_patient` files.

## Segmentation

- One interval per utterance (a natural sentence or turn), on the speaker's tier. Utterances of 2-15 seconds are ideal; split longer turns at pauses.
- Overlapping speech: put each speaker's words on their own tier with overlapping times.
- Leave silences as empty intervals.

## Writing rules

| Rule | Example |
| --- | --- |
| Write Egyptian Arabic as spoken, in common Egyptian spelling; do not convert to MSA | `عايز`, `مش`, `إزيك`, `دلوقتي` |
| English words in Latin script, spelled correctly | `Concor`, `ECG`, `lipid profile`, `follow-up` |
| Arabic prefix before an English word: write the prefix in Arabic, a space, then the English word | `ال Concor`, `وال CBC`, `بال inhaler` |
| Numbers in Western digits, as said | `165 على 100`, `5 مللي`, `38.6` |
| No diacritics (tashkeel) | `السكر` not `السُّكَّر` |
| Keep fillers, repetitions and false starts | `آه`, `يعني`, `uh`, `الـ الضغط` |
| Brand names as the speaker says them | `Panadol`, `Augmentin` |

## Tags (from PriMock57, plus one)

| Tag | Use |
| --- | --- |
| `<UNSURE>text</UNSURE>` | You are not sure the words are right |
| `<UNIN/>` | Unintelligible section |
| `<PII/>` | A real name or real personal/health detail was said (replace the words with this tag and report the time to the coordinator) |

## Quality check

- Transcribe the demo in `examples/` first and compare with the provided reference.
- A second person (A2) checks 2-4 of the 24 transcripts against the audio; disagreements are discussed and the rules above are updated if needed.
- Run `python scripts/validate_dataset.py --root .` after each batch.

## Time estimate

Code-switched medical speech takes roughly 6-8 hours of work per hour of audio. The full set (2-4 hours of audio) is therefore 15-30 hours.
