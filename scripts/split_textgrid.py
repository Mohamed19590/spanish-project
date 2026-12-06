"""Split a two-tier Praat TextGrid (tiers "Doctor" and "Patient") into PriMock57-style files.

The transcriber works in ONE TextGrid per recording with two tiers, saved in transcripts/raw/.
This script writes transcripts/<id>_doctor.TextGrid and transcripts/<id>_patient.TextGrid.

Usage:
    python scripts/split_textgrid.py --raw_path transcripts/raw --output_path transcripts
"""
import argparse
import os
import sys
from glob import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utils import read_textgrid, write_textgrid  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description='Split two-tier TextGrids into doctor/patient files')
    parser.add_argument('--raw_path', required=True)
    parser.add_argument('--output_path', required=True)
    args = parser.parse_args()
    os.makedirs(args.output_path, exist_ok=True)
    for path in sorted(glob(os.path.join(args.raw_path, '*.TextGrid'))):
        rec_id = os.path.splitext(os.path.basename(path))[0]
        tiers = {t['name'].strip().lower(): t for t in read_textgrid(path)}
        xmax = max((t['xmax'] for t in tiers.values()), default=0.0)
        for speaker in ('doctor', 'patient'):
            tier = tiers.get(speaker)
            if tier is None:
                print(f'WARNING {rec_id}: no tier named "{speaker.capitalize()}"')
                continue
            utterances = [iv for iv in tier['intervals'] if iv['text'].strip()]
            out = os.path.join(args.output_path, f'{rec_id}_{speaker}.TextGrid')
            write_textgrid(out, speaker.capitalize(), utterances, xmax)
            print(f'{rec_id}: {speaker} -> {out} ({len(utterances)} utterances)')


if __name__ == '__main__':
    main()
