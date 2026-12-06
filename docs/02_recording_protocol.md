# 02. Recording protocol

One central phone records each consultation as it would sound in a real clinic. Recordings are named with the recording ID immediately after each session, and nothing personal is said on the recording.

## Equipment

- Main recorder: one smartphone or tablet with at least 2 GB free. Do-not-disturb or flight mode ON, screen lock OFF during recording.
- Recorder app: any app that saves WAV is best (e.g. a "voice recorder" app with a WAV/lossless option). M4A from the built-in recorder is acceptable; keep the original file.
- Optional: a second phone close to each speaker (about 30 cm) gives clean per-speaker reference audio. Start all phones at the same time and clap once at the start so the files can be aligned.

## Room

- A normal clinic room or office with ordinary background noise. Do not use a studio or a completely silent room; the test must reflect real clinics.
- Doctor and patient sit as in a real consultation, about 1 metre apart.
- Place the main phone on the desk between them, microphone facing up, not covered.

## Before each session

1. Both actors have signed consent (check `metadata/metadata.csv`).
2. Give the doctor ONLY the doctor brief and the patient ONLY the patient brief of the case (`case_cards/`). Allow 3 minutes to read, then put the papers away.
3. Remind both: no real names, no real personal or health details. Patient actors may invent a first name.
4. Do a 10-second sound check and play it back.

## During the consultation

- 5 to 10 minutes. Do not stop for small mistakes; real consultations have them.
- The doctor says vitals and examination findings aloud (e.g. "BP 165 على 100، والـ pulse 88").
- The doctor ends by explaining the plan to the patient, as usual.
- If something goes badly wrong (phone call, the recording stops), restart the whole case.

## Immediately after

1. Stop the recording and rename the file to the recording ID, e.g. `eg_s03_p2.wav` (or `.m4a`).
2. Fill the row in `metadata/metadata.csv`: date (YYYY-MM-DD), device, room type, duration, consent IDs.
3. The doctor writes the reference note the same day (`notes/README.md`).
4. Copy the file to the encrypted project folder. Delete it from the phone once the copy is verified.

## Convert to the delivery format

Keep the original file. Also produce a 16 kHz mono 16-bit WAV copy (the PriMock57 format) with ffmpeg:

```bash
ffmpeg -i original/eg_s03_p2.m4a -ac 1 -ar 16000 -sample_fmt s16 audio/eg_s03_p2.wav
```

## If a real name or real health detail is said

Note the time in `metadata.csv` (column `notes`). The transcriber marks it `<PII/>`, and the segment is muted in the audio before transfer:

```bash
ffmpeg -i audio/eg_s03_p2.wav -af "volume=enable='between(t,125.3,127.9)':volume=0" audio/eg_s03_p2_muted.wav
```
