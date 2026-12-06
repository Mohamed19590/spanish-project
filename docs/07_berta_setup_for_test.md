# 07. Running the test in Berta (for IRYCIS)

Berta's default speech service is English-only, so the baseline run must use WhisperX. This page lists the settings found in the public code (commit `87fe138`, checked 6 Dec 2026), the runs we propose, and what to save for scoring.

## Settings that matter (from `web-api/app/config/__init__.py`)

| Setting | Berta default | Proposed for the test | Why |
| --- | --- | --- | --- |
| `TRANSCRIPTION_SERVICE` | `Parakeet MLX` (`parakeet-tdt-0.6b-v2`, English-only, Apple MLX) | `WhisperX` | Parakeet cannot transcribe Arabic |
| WhisperX model | `large-v3` (hard-coded in `services/whisperx.py`) | keep | Multilingual, includes Arabic |
| `WHISPERX_DEVICE` | `cpu` | `cuda` if a GPU is available | CPU is much slower; record the hardware either way |
| Language | auto-detected (no `language` argument is passed) | Run A: auto; Run B: forced `ar` | Auto-detection may misfire on code-switched speech |
| `GENERATIVE_AI_SERVICE` | `Ollama` | as IRYCIS prefers (open-weight, local) | Keep audio and text on IRYCIS servers |
| `DEFAULT_NOTE_GENERATION_MODEL` | `llama3.1:8b` | to be agreed; record the exact model and version | Note quality depends on it |
| `DEFAULT_NOTE_DEFINITION` | `Full Visit` | keep fixed for all runs | Same template for every recording |

## Forcing the language (patch)

Berta passes no language to WhisperX. [`berta/whisperx_language.patch`](../berta/whisperx_language.patch) adds an optional `WHISPERX_LANGUAGE` setting (default `None`, so the original behaviour is unchanged). It applies cleanly to commit `87fe138`:

```bash
git apply whisperx_language.patch
export WHISPERX_LANGUAGE=ar     # Run B only
```

## Proposed runs

| Run | Speech | Language | Purpose |
| --- | --- | --- | --- |
| A | WhisperX large-v3 | auto (as released) | True "Berta as released" baseline |
| B | WhisperX large-v3 | forced `ar` (patch) | Effect of language detection |
| C (optional) | Stronger Arabic model, e.g. Whisper fine-tuned on code-switched Egyptian Arabic-English | `ar` | The "stronger Arabic speech model" variant in the pre-proposal |

The same 8 Spanish recordings run through A (language `es` is detected automatically).

## What to save per recording and run

| Output | File | Used by |
| --- | --- | --- |
| Transcript produced by Berta | `berta_runs/<run>/transcripts/<recording_id>.txt` | `scripts/evaluate_wer.py` |
| Note produced by Berta | `berta_runs/<run>/notes/<recording_id>.txt` | Raters (blinded) |
| Extracted structured fields | `berta_runs/<run>/extracted/<recording_id>.json` | `scripts/evaluate_fields.py` |
| Processing time (seconds), transcription and note separately | `berta/run_log_template.csv` | Speed KPI |

Structured fields are not a built-in Berta output. [`berta/field_extraction_prompt.md`](../berta/field_extraction_prompt.md) is a prompt that can be added as a custom note type, so the same LLM returns them as JSON.

## Scoring commands

```bash
python scripts/evaluate_wer.py --ref_dir transcripts --hyp_dir berta_runs/A/transcripts \
    --cases_dir case_cards --out_csv results/A_wer.csv
python scripts/evaluate_fields.py --ref_dir fields --hyp_dir berta_runs/A/extracted --out_csv results/A_fields.csv
```
