# audio/synthetic

**SYNTHETIC audio: machine-made voices, no real people, not real data.**

This is the only audio allowed in Git. Real recordings never go here or anywhere else in the repository (see `audio/README.md` and `.gitignore`). Every file in this folder starts with `syn_` so it cannot be mixed up with a real recording.

## Files

| File | Case | Pair style | Minutes | Doctor voice | Patient voice |
| --- | --- | --- | --- | --- | --- |
| `syn_eg_s01_p1.wav` | s01 Hypertension follow-up | p1: many English terms | 4.4 | Sarah | Tareq |
| `syn_eg_s04_p2.wav` | s04 Tonsillitis, penicillin allergy | p2: mixed Arabic/English | 2.4 | Karim | Mariam |
| `syn_eg_s07_p3.wav` | s07 Asthma, aspirin allergy | p3: mostly Arabic | 3.3 | Hassan | Rana |

- WAV, 16 kHz, mono, 16-bit; doctor and patient on one track, like a phone in the room.
- `syn_eg_sNN_pX_doctor.TextGrid` and `syn_eg_sNN_pX_patient.TextGrid`: the transcript of each file, re-timed to this audio (PriMock57 format). Their text is identical to `transcripts/synthetic/`.
- `manifest.csv`: duration, number of utterances and voices per file.

## How they were made

- Text: `transcripts/synthetic/` (written from the case cards, see its README).
- Voices: [VoiceTut-TTS](https://huggingface.co/mohammedaly22/VoiceTut-TTS) (Apache-2.0), an Egyptian Arabic text-to-speech model with Arabic/English code-switching, built-in speakers.
- Tool: `scripts/colab_voicetut_synthetic_audio.ipynb` on a Google Colab T4 GPU. Change `RECORDINGS` there to make others.

## Use

- **Yes:** rehearse the pipeline end to end (file names, transfer, running Berta, scoring with `scripts/evaluate_wer.py` against the `syn_*` TextGrids).
- **No:** never present these as real recordings, never send them to Madrid without the label SYNTHETIC, and never report their scores as results. Clean machine speech says nothing about how Berta handles real Egyptian consultations.
