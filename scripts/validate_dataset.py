"""Check the dataset is complete, correctly named and parseable.

Usage:  python scripts/validate_dataset.py --root . [--check_audio] [--strict]
Prints a progress summary (transcripts, notes, fields done out of the planned recordings).
"""
import argparse
import csv
import json
import os
import re
import sys
from glob import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utils import read_textgrid  # noqa: E402

REC_ID = re.compile(r'^eg_s0[1-8]_p[1-3]$')
STATUSES = {'new', 'continued', 'restarted', 'dose_changed', 'stopped'}
NOTE_KEYS = {'recording_id', 'case_id', 'presenting_complaint', 'note', 'highlights'}
CASE_KEYS = {'case_id', 'diagnoses', 'medications', 'allergies', 'allergy_status', 'vitals',
             'investigations', 'follow_up', 'english_terms'}


def check_case_cards(root, problems):
    paths = sorted(glob(os.path.join(root, 'case_cards', 's0*_fields.json')))
    for path in paths:
        data = json.load(open(path, encoding='utf-8'))
        missing = CASE_KEYS - set(data)
        if missing:
            problems.append(f'{path}: missing keys {sorted(missing)}')
        for medication in data.get('medications', []):
            if medication.get('status') not in STATUSES:
                problems.append(f"{path}: bad medication status {medication.get('status')!r}")
            if not (medication.get('brand') or medication.get('generic')):
                problems.append(f'{path}: medication without a name')
        for dx in data.get('diagnoses', []):
            if not re.match(r'^[A-Z]\d\d(\.\d+)?$', dx.get('icd10', '')):
                problems.append(f"{path}: odd ICD-10 code {dx.get('icd10')!r}")
    return len(paths)


def check_textgrid(path, problems):
    try:
        tiers = read_textgrid(path)
    except Exception as exc:  # noqa: BLE001
        problems.append(f'{path}: cannot parse ({exc})'); return
    if not tiers:
        problems.append(f'{path}: no tiers'); return
    for tier in tiers:
        last_end = 0.0
        for iv in tier['intervals']:
            if iv['from'] < last_end - 1e-6 or iv['to'] < iv['from']:
                problems.append(f"{path}: intervals out of order near {iv['from']:.2f}s")
                break
            last_end = iv['to']
            text = iv['text']
            if text.count('<UNSURE>') != text.count('</UNSURE>'):
                problems.append(f"{path}: unbalanced <UNSURE> tag at {iv['from']:.2f}s")


def main():
    parser = argparse.ArgumentParser(description='Validate the spanish-project dataset')
    parser.add_argument('--root', default='.')
    parser.add_argument('--check_audio', action='store_true', help='also require audio/<id>.wav (local copy only)')
    parser.add_argument('--strict', action='store_true', help='exit with code 1 if any problem is found')
    args = parser.parse_args()
    root, problems = args.root, []

    n_cases = check_case_cards(root, problems)
    meta_path = os.path.join(root, 'metadata', 'metadata.csv')
    planned = [row['recording_id'] for row in csv.DictReader(open(meta_path, encoding='utf-8'))]
    for rec_id in planned:
        if not REC_ID.match(rec_id):
            problems.append(f'metadata.csv: bad recording_id {rec_id!r}')

    done = {'audio': 0, 'transcripts': 0, 'notes': 0, 'fields': 0}
    for rec_id in planned:
        if os.path.exists(os.path.join(root, 'audio', rec_id + '.wav')):
            done['audio'] += 1
        elif args.check_audio:
            problems.append(f'{rec_id}: audio missing')
        tg = [os.path.join(root, 'transcripts', f'{rec_id}_{s}.TextGrid') for s in ('doctor', 'patient')]
        if all(os.path.exists(p) for p in tg):
            done['transcripts'] += 1
            for p in tg:
                check_textgrid(p, problems)
        elif any(os.path.exists(p) for p in tg):
            problems.append(f'{rec_id}: only one of the doctor/patient TextGrids exists')
        note = os.path.join(root, 'notes', rec_id + '.json')
        if os.path.exists(note):
            done['notes'] += 1
            missing = NOTE_KEYS - set(json.load(open(note, encoding='utf-8')))
            if missing:
                problems.append(f'{note}: missing keys {sorted(missing)}')
        if os.path.exists(os.path.join(root, 'fields', rec_id + '.json')):
            done['fields'] += 1

    for folder, pattern in (('transcripts', '*.TextGrid'), ('notes', '*.json'), ('fields', '*.json')):
        for path in glob(os.path.join(root, folder, pattern)):
            stem = os.path.basename(path).split('.')[0].replace('_doctor', '').replace('_patient', '')
            if stem not in planned:
                problems.append(f'{path}: name does not match a planned recording')

    total = len(planned)
    print(f'Case cards: {n_cases}/8')
    for key, value in done.items():
        suffix = ' (audio is kept out of Git; run with --check_audio on the local copy)' if key == 'audio' else ''
        print(f'{key.capitalize():12s} {value}/{total}{suffix}')
    if problems:
        print(f'\n{len(problems)} problem(s):')
        for problem in problems:
            print('  - ' + problem)
    else:
        print('\nNo problems found.')
    if args.strict and problems:
        sys.exit(1)


if __name__ == '__main__':
    main()
