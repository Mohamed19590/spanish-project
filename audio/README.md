# audio

Recordings are **not committed to Git** (`.gitignore` excludes all audio). They travel only by the encrypted transfer in `docs/04_data_transfer_protocol.md`.

Local layout on the coordinator's machine (same as PriMock57's `audio/` folder, but one mixed file per recording):

```
audio/eg_s01_p1.wav      16 kHz, mono, 16-bit PCM WAV (delivery copy)
original/eg_s01_p1.m4a   original phone file, kept unchanged
```

Expected total: 24 files, 2-4 hours of audio.

## Synthetic audio (optional, for rehearsal only)

`python scripts/make_synthetic_audio.py` turns the synthetic transcripts into machine-voiced recordings in `audio/synthetic/` (also ignored by Git). The file names start with `syn_` (e.g. `syn_eg_s01_p1.wav`) so they can never be confused with real recordings. Use them only to rehearse the pipeline; see `transcripts/synthetic/README.md`.
