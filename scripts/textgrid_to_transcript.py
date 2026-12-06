"""Merge doctor and patient TextGrids into one transcript per recording.

Adapted from PriMock57 scripts/textgrid_to_transcript.py
(Papadopoulos Korfiatis, Moramarco, Sarac and Savkov, ACL 2022; CC BY 4.0).

Usage:
    python scripts/textgrid_to_transcript.py --transcript_path transcripts --output_path merged [--with_times]
"""
import argparse
import os
import sys
from glob import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utils import get_utterances, strip_tags  # noqa: E402


def combined_utterances(doctor_path, patient_path):
    utterances = []
    for path, speaker in ((doctor_path, 'Doctor'), (patient_path, 'Patient')):
        if path and os.path.exists(path):
            for u in get_utterances(path):
                u['speaker'] = speaker
                utterances.append(u)
    return sorted(utterances, key=lambda u: u['from'])


def combined_transcript(doctor_path, patient_path, with_times=False):
    lines = []
    for u in combined_utterances(doctor_path, patient_path):
        text = strip_tags(u['text'])
        if not text:
            continue
        prefix = f"[{u['from']:.2f}-{u['to']:.2f}] " if with_times else ''
        lines.append(f"{prefix}{u['speaker']}: {text}")
    return lines


def main():
    parser = argparse.ArgumentParser(description='Compile joined transcripts from TextGrid files')
    parser.add_argument('--transcript_path', required=True, help='folder with *_doctor/_patient.TextGrid')
    parser.add_argument('--output_path', required=True, help='output folder for .txt transcripts')
    parser.add_argument('--with_times', action='store_true', help='prefix each line with start-end seconds')
    args = parser.parse_args()
    os.makedirs(args.output_path, exist_ok=True)
    for doctor_path in sorted(glob(os.path.join(args.transcript_path, '*_doctor.TextGrid'))):
        rec_id = os.path.basename(doctor_path)[:-len('_doctor.TextGrid')]
        patient_path = doctor_path[:-len('_doctor.TextGrid')] + '_patient.TextGrid'
        lines = combined_transcript(doctor_path, patient_path, args.with_times)
        out = os.path.join(args.output_path, rec_id + '.txt')
        with open(out, 'w', encoding='utf-8') as handle:
            handle.write('\n'.join(lines) + '\n')
        print(f'{rec_id}: {len(lines)} utterances -> {out}')


if __name__ == '__main__':
    main()
