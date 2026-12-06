"""Word and character error rates for Egyptian Arabic with English code-switching.

Metrics reported per recording:
  wer                       (S + D + I) / reference words, after scripts/arabic_normalize.py
  cer                       character edit distance / reference characters (spaces removed)
  english_token_error_rate  share of Latin-script reference tokens that were substituted or deleted
                            (catches English terms transliterated into Arabic script, e.g. Concor -> كونكور)
  term_error_rate           the same, restricted to the case's english_terms list (if --terms / --cases_dir given)

Single recording:
    python scripts/evaluate_wer.py --ref_doctor transcripts/eg_s01_p1_doctor.TextGrid \
        --ref_patient transcripts/eg_s01_p1_patient.TextGrid --hyp berta_output/eg_s01_p1.txt \
        --terms case_cards/s01_fields.json [--show_errors]

Whole folder (micro-averaged totals at the end):
    python scripts/evaluate_wer.py --ref_dir transcripts --hyp_dir berta_output \
        --cases_dir case_cards --out_csv results/wer.csv
"""
import argparse
import csv
import json
import os
import sys
from glob import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arabic_normalize import is_latin, tokens  # noqa: E402
from utils import clean_hypothesis_line, get_utterances, strip_tags  # noqa: E402


def align(ref, hyp):
    """Levenshtein alignment of token lists. Returns [(op, ref_token, hyp_token)], op in C/S/D/I."""
    n, m = len(ref), len(hyp)
    cost = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        cost[i][0] = i
    for j in range(1, m + 1):
        cost[0][j] = j
    for i in range(1, n + 1):
        row, prev, r = cost[i], cost[i - 1], ref[i - 1]
        for j in range(1, m + 1):
            if r == hyp[j - 1]:
                row[j] = prev[j - 1]
            else:
                row[j] = 1 + min(prev[j - 1], prev[j], row[j - 1])
    ops, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and ref[i - 1] == hyp[j - 1] and cost[i][j] == cost[i - 1][j - 1]:
            ops.append(('C', ref[i - 1], hyp[j - 1])); i -= 1; j -= 1
        elif i > 0 and j > 0 and cost[i][j] == cost[i - 1][j - 1] + 1:
            ops.append(('S', ref[i - 1], hyp[j - 1])); i -= 1; j -= 1
        elif i > 0 and cost[i][j] == cost[i - 1][j] + 1:
            ops.append(('D', ref[i - 1], None)); i -= 1
        else:
            ops.append(('I', None, hyp[j - 1])); j -= 1
    return ops[::-1]


def edit_distance(a, b):
    try:
        from rapidfuzz.distance import Levenshtein  # optional, much faster
        return Levenshtein.distance(a, b)
    except ImportError:
        pass
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def load_terms(path):
    if not path or not os.path.exists(path):
        return set()
    if path.endswith('.json'):
        with open(path, encoding='utf-8') as handle:
            terms = json.load(handle).get('english_terms', [])
    else:
        with open(path, encoding='utf-8') as handle:
            terms = [line.strip() for line in handle if line.strip()]
    return {tok for term in terms for tok in tokens(term)}


def reference_text(doctor_path, patient_path):
    utterances = []
    for path in (doctor_path, patient_path):
        if path and os.path.exists(path):
            utterances += get_utterances(path)
    utterances.sort(key=lambda u: u['from'])
    return ' '.join(strip_tags(u['text']) for u in utterances)


def hypothesis_text(path):
    with open(path, encoding='utf-8') as handle:
        return ' '.join(clean_hypothesis_line(line) for line in handle if line.strip())


def rate(numerator, denominator):
    return round(numerator / denominator, 4) if denominator else None


def score(ref_text, hyp_text, term_tokens=frozenset()):
    ref, hyp = tokens(ref_text), tokens(hyp_text)
    ops = align(ref, hyp)
    count = {op: sum(1 for o in ops if o[0] == op) for op in 'CSDI'}
    ref_chars, hyp_chars = ''.join(ref), ''.join(hyp)
    latin = [o for o in ops if o[1] is not None and is_latin(o[1])]
    terms = [o for o in ops if o[1] is not None and o[1] in term_tokens]
    return {
        'ref_words': len(ref), 'hyp_words': len(hyp),
        'correct': count['C'], 'substitutions': count['S'], 'deletions': count['D'], 'insertions': count['I'],
        'wer': rate(count['S'] + count['D'] + count['I'], len(ref)),
        'cer': rate(edit_distance(ref_chars, hyp_chars), len(ref_chars)),
        'english_ref_tokens': len(latin),
        'english_token_error_rate': rate(sum(1 for o in latin if o[0] in 'SD'), len(latin)),
        'term_ref_tokens': len(terms),
        'term_error_rate': rate(sum(1 for o in terms if o[0] in 'SD'), len(terms)),
        'english_errors': [f"{o[1]} -> {o[2] or '(deleted)'}" for o in latin if o[0] in 'SD'],
    }


def case_terms(cases_dir, rec_id):
    parts = rec_id.split('_')
    case_id = parts[1] if len(parts) > 1 else ''
    return load_terms(os.path.join(cases_dir, f'{case_id}_fields.json')) if cases_dir else set()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--ref_doctor'); parser.add_argument('--ref_patient')
    parser.add_argument('--hyp', help='ASR/scribe transcript, plain text')
    parser.add_argument('--terms', help='case fields JSON (english_terms) or a .txt list')
    parser.add_argument('--ref_dir'); parser.add_argument('--hyp_dir'); parser.add_argument('--cases_dir')
    parser.add_argument('--out_csv'); parser.add_argument('--show_errors', action='store_true')
    args = parser.parse_args()

    if args.ref_dir:
        rows, totals = [], {'ref_words': 0, 'errors': 0, 'eng': 0, 'eng_err': 0}
        for doctor_path in sorted(glob(os.path.join(args.ref_dir, '*_doctor.TextGrid'))):
            rec_id = os.path.basename(doctor_path)[:-len('_doctor.TextGrid')]
            hyp_path = os.path.join(args.hyp_dir, rec_id + '.txt')
            if not os.path.exists(hyp_path):
                print(f'{rec_id}: no hypothesis file, skipped'); continue
            patient_path = doctor_path[:-len('_doctor.TextGrid')] + '_patient.TextGrid'
            result = score(reference_text(doctor_path, patient_path), hypothesis_text(hyp_path),
                           case_terms(args.cases_dir, rec_id))
            result.pop('english_errors')
            rows.append({'recording_id': rec_id, **result})
            totals['ref_words'] += result['ref_words']
            totals['errors'] += result['substitutions'] + result['deletions'] + result['insertions']
            totals['eng'] += result['english_ref_tokens']
            totals['eng_err'] += round((result['english_token_error_rate'] or 0) * result['english_ref_tokens'])
            print(f"{rec_id}: WER {result['wer']}  CER {result['cer']}  English-token ER {result['english_token_error_rate']}")
        if args.out_csv and rows:
            os.makedirs(os.path.dirname(args.out_csv) or '.', exist_ok=True)
            with open(args.out_csv, 'w', newline='', encoding='utf-8') as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
                writer.writeheader(); writer.writerows(rows)
        print(f"TOTAL ({len(rows)} recordings): WER {rate(totals['errors'], totals['ref_words'])}  "
              f"English-token ER {rate(totals['eng_err'], totals['eng'])}")
        return

    if not (args.hyp and (args.ref_doctor or args.ref_patient)):
        parser.error('give --ref_doctor/--ref_patient and --hyp, or --ref_dir and --hyp_dir')
    result = score(reference_text(args.ref_doctor, args.ref_patient), hypothesis_text(args.hyp),
                   load_terms(args.terms))
    errors = result.pop('english_errors')
    print(json.dumps(result, indent=2))
    if args.show_errors:
        print('English-token errors (reference -> hypothesis):')
        for line in errors:
            print('  ' + line)


if __name__ == '__main__':
    main()
