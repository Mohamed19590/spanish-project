# audio

Recordings are **not committed to Git** (`.gitignore` excludes all audio). They travel only by the encrypted transfer in `docs/04_data_transfer_protocol.md`.

Local layout on the coordinator's machine (same as PriMock57's `audio/` folder, but one mixed file per recording):

```
audio/eg_s01_p1.wav      16 kHz, mono, 16-bit PCM WAV (delivery copy)
original/eg_s01_p1.m4a   original phone file, kept unchanged
```

Expected total: 24 files, 2-4 hours of audio.

## Synthetic audio (optional, for rehearsal only)

`audio/synthetic/` holds 3 machine-voiced recordings made with VoiceTut-TTS (`syn_eg_s01_p1`, `syn_eg_s04_p2`, `syn_eg_s07_p3`) with matching TextGrids. They are the only audio committed to Git, because no real person is recorded; `.gitignore` allows only `audio/synthetic/syn_*` files. More can be made with `scripts/colab_voicetut_synthetic_audio.ipynb` (VoiceTut voices) or `scripts/make_synthetic_audio.py` (Microsoft voices). The `syn_` prefix keeps them apart from real recordings. Use them only to rehearse the pipeline; see `audio/synthetic/README.md`.
