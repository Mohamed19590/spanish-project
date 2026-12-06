"""Turn the SYNTHETIC transcripts into SYNTHETIC audio recordings (text-to-speech), for pipeline rehearsal only.

For each of the 24 planned consultations this writes, into --out (default audio/synthetic/, ignored by Git):
    syn_eg_sNN_pX.wav                 16 kHz mono WAV, doctor and patient on one track (like a phone in the room)
    syn_eg_sNN_pX_doctor.TextGrid     the transcript, re-timed to match the audio exactly
    syn_eg_sNN_pX_patient.TextGrid
    manifest.csv                      voices, duration and utterance count per file

Voices: Microsoft neural Egyptian Arabic voices through the free `edge-tts` package (needs internet):
    ar-EG-ShakirNeural (male) and ar-EG-SalmaNeural (female). The patient's voice follows the gender in the
    case card; the doctor gets the other voice, so the two speakers always sound different. Each pair (p1-p3)
    uses a different speed and pitch.

This audio is clean, read-aloud speech by a machine. It shows that file names, Berta, transfer and scoring work.
Its WER is NOT a result of the study and must never be reported as one. Never mix these files with real recordings.

Install once:   pip install edge-tts miniaudio
Run:            python scripts/make_synthetic_audio.py                    (all 24, about 15-30 minutes)
                python scripts/make_synthetic_audio.py --only eg_s01_p1   (one file, to listen first)
Offline check:  python scripts/make_synthetic_audio.py --engine test     (beeps instead of voices, no internet)
"""
import argparse
import array
import asyncio
import csv
import hashlib
import math
import os
import random
import sys
import wave
from glob import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utils import read_textgrid, strip_tags, write_textgrid  # noqa: E402

SAMPLE_RATE = 16000
MALE, FEMALE = 'ar-EG-ShakirNeural', 'ar-EG-SalmaNeural'
PATIENT_GENDER = {'s01': 'M', 's02': 'F', 's03': 'M', 's04': 'F', 's05': 'F', 's06': 'M', 's07': 'F', 's08': 'M'}
# (rate, pitch) per pair and speaker, so the three versions of each case do not sound identical
PROSODY = {
    'p1': {'Doctor': ('+0%', '+0Hz'), 'Patient': ('-5%', '+0Hz')},
    'p2': {'Doctor': ('+8%', '+4Hz'), 'Patient': ('+5%', '+6Hz')},
    'p3': {'Doctor': ('-4%', '-6Hz'), 'Patient': ('-8%', '-4Hz')},
}
MIN_GAP = 0.2        # seconds between two speakers when a synthetic clip is longer than the planned slot
NOISE_LEVEL = 60     # very quiet room noise (about -55 dBFS) so silences are not digital zeros; 0 to disable


def voices_for(rec_id):
    case_id, pair = rec_id.split('_')[1], rec_id.split('_')[2]
    patient = MALE if PATIENT_GENDER.get(case_id, 'M') == 'M' else FEMALE
    doctor = FEMALE if patient == MALE else MALE
    return {'Doctor': doctor, 'Patient': patient}, pair


# ------------------------------------------------------------------ speech engines
async def tts_edge(text, voice, rate, pitch):
    import edge_tts  # imported here so --engine test works without the package
    audio = bytearray()
    proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy') or None  # e.g. office networks
    async for chunk in edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, proxy=proxy).stream():
        if chunk.get('type') == 'audio':
            audio.extend(chunk['data'])
    if not audio:
        raise RuntimeError('no audio returned')
    return bytes(audio)


def decode_mp3(data):
    import miniaudio
    decoded = miniaudio.decode(data, output_format=miniaudio.SampleFormat.SIGNED16,
                               nchannels=1, sample_rate=SAMPLE_RATE)
    return array.array('h', decoded.samples)


def tts_test(text, speaker):
    """Offline stand-in: a soft tone as long as the sentence would take to say (checks the pipeline only)."""
    seconds = max(0.6, len(text.split()) / 2.6)
    freq = 220 if speaker == 'Doctor' else 330
    n = int(seconds * SAMPLE_RATE)
    return array.array('h', (int(3000 * math.sin(2 * math.pi * freq * i / SAMPLE_RATE)) for i in range(n)))


def trim(samples, threshold=300, pad=0.05):
    """Remove leading/trailing silence from a clip, keeping a short pad."""
    start = next((i for i, s in enumerate(samples) if abs(s) > threshold), 0)
    end = next((i for i in range(len(samples) - 1, -1, -1) if abs(samples[i]) > threshold), len(samples) - 1)
    p = int(pad * SAMPLE_RATE)
    return samples[max(0, start - p):min(len(samples), end + p)]


async def synthesize(job, engine, cache_dir, semaphore):
    """Return the clip for one utterance; edge-tts results are cached so a stopped run can resume."""
    text, speaker, voice, rate, pitch = job
    if engine == 'test':
        return tts_test(text, speaker)
    key = hashlib.sha1(f'{voice}|{rate}|{pitch}|{text}'.encode('utf-8')).hexdigest()
    path = os.path.join(cache_dir, key + '.mp3')
    if not os.path.exists(path):
        async with semaphore:
            for attempt in range(4):
                try:
                    data = await tts_edge(text, voice, rate, pitch)
                    break
                except Exception as exc:  # noqa: BLE001
                    if attempt == 3:
                        raise RuntimeError(f'edge-tts failed for "{text[:40]}...": {exc}') from exc
                    await asyncio.sleep(2 * (attempt + 1))
        tmp = path + '.part'
        with open(tmp, 'wb') as handle:
            handle.write(data)
        os.replace(tmp, path)
    with open(path, 'rb') as handle:
        return trim(decode_mp3(handle.read()))


# ------------------------------------------------------------------ one recording
async def build(raw_path, out_dir, engine, cache_dir, semaphore, rng_seed):
    rec_id = os.path.splitext(os.path.basename(raw_path))[0]
    voices, pair = voices_for(rec_id)
    utterances = []
    for tier in read_textgrid(raw_path):
        speaker = tier['name'].strip().capitalize()
        if speaker not in voices:
            continue
        for iv in tier['intervals']:
            if iv['text'].strip():
                utterances.append({'speaker': speaker, 'from': iv['from'], 'to': iv['to'], 'text': iv['text']})
    utterances.sort(key=lambda u: u['from'])

    jobs = []
    for u in utterances:
        rate, pitch = PROSODY[pair][u['speaker']]
        jobs.append((strip_tags(u['text']), u['speaker'], voices[u['speaker']], rate, pitch))
    clips = await asyncio.gather(*(synthesize(j, engine, cache_dir, semaphore) for j in jobs))

    # place clips on one timeline: keep the planned pauses, never let two speakers overlap
    shift, last_end, placed = 0.0, 0.0, []
    for u, clip in zip(utterances, clips):
        start = max(u['from'] + shift, last_end + MIN_GAP if placed else u['from'])
        shift = start - u['from']
        end = start + len(clip) / SAMPLE_RATE
        placed.append((u, clip, round(start, 3), round(end, 3)))
        last_end = end
    total = round(last_end + 1.5, 3)

    track = array.array('h', bytes(2 * int(total * SAMPLE_RATE)))
    if NOISE_LEVEL:
        rng = random.Random(rng_seed)
        for i in range(len(track)):
            track[i] = rng.randint(-NOISE_LEVEL, NOISE_LEVEL)
    for _, clip, start, _ in placed:
        offset = int(start * SAMPLE_RATE)
        for i, s in enumerate(clip):
            if offset + i < len(track):
                track[offset + i] = max(-32768, min(32767, track[offset + i] + s))

    name = 'syn_' + rec_id
    wav_tmp = os.path.join(out_dir, name + '.wav.part')
    with wave.open(wav_tmp, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(track.tobytes())
    os.replace(wav_tmp, os.path.join(out_dir, name + '.wav'))
    for speaker in ('Doctor', 'Patient'):
        utts = [{'from': s, 'to': e, 'text': u['text']} for u, _, s, e in placed if u['speaker'] == speaker]
        write_textgrid(os.path.join(out_dir, f'{name}_{speaker.lower()}.TextGrid'), speaker, utts, total)
    return {'file': name + '.wav', 'recording_id': rec_id, 'duration_sec': total, 'utterances': len(placed),
            'doctor_voice': voices['Doctor'], 'patient_voice': voices['Patient'], 'engine': engine}


async def main_async(args):
    os.makedirs(args.out, exist_ok=True)
    cache_dir = os.path.join(args.out, '.tts_cache')
    os.makedirs(cache_dir, exist_ok=True)
    paths = sorted(glob(os.path.join(args.raw_path, 'eg_s*_p*.TextGrid')))
    if args.only:
        paths = [p for p in paths if os.path.basename(p).startswith(args.only)]
    if not paths:
        sys.exit(f'No two-tier TextGrids found in {args.raw_path}')
    semaphore = asyncio.Semaphore(args.parallel)
    rows = []
    for path in paths:
        row = await build(path, args.out, args.engine, cache_dir, semaphore, path)
        rows.append(row)
        print(f"{row['file']}: {row['duration_sec'] / 60:.1f} min, {row['utterances']} utterances "
              f"(doctor {row['doctor_voice']}, patient {row['patient_voice']})")
    manifest = os.path.join(args.out, 'manifest.csv')
    with open(manifest, 'w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f'\n{len(rows)} SYNTHETIC recording(s) in {args.out} (manifest.csv lists them). Not real data.')


def main():
    parser = argparse.ArgumentParser(description='Make SYNTHETIC audio from the synthetic transcripts')
    parser.add_argument('--raw_path', default='transcripts/synthetic/raw')
    parser.add_argument('--out', default='audio/synthetic')
    parser.add_argument('--only', help='e.g. eg_s01_p1 to make one recording')
    parser.add_argument('--engine', choices=['edge', 'test'], default='edge',
                        help='edge = Egyptian neural voices (internet); test = offline beeps to check the pipeline')
    parser.add_argument('--parallel', type=int, default=4, help='simultaneous TTS requests')
    asyncio.run(main_async(parser.parse_args()))


if __name__ == '__main__':
    main()
