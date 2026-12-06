# berta

Material for running the test in Berta at IRYCIS. See `docs/07_berta_setup_for_test.md` for the full plan.

| File | Content |
| --- | --- |
| `whisperx_language.patch` | Adds an optional `WHISPERX_LANGUAGE` setting (e.g. `ar`); default keeps Berta's behaviour. Applies to commit `87fe138` of phairlab/berta-ai-scribe |
| `field_extraction_prompt.md` | Prompt that makes the note LLM return diagnoses, medications, allergies and vitals as JSON |
| `run_log_template.csv` | One row per recording per run: configuration and processing times |
