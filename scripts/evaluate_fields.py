"""Precision and recall of structured fields extracted by the scribe.

Compares a reference fields JSON (case_cards/sNN_fields.json or fields/<recording>.json)
with the fields the scribe produced (same schema; see berta/field_extraction_prompt.md).

Matching rules:
  diagnoses    same ICD-10 category (first 3 characters) or >= 50% word overlap of the text
  medications  brand or generic name matches; dose (numbers) and frequency are scored on matched pairs
  allergies    substance or brand matches; "no allergies" correctly recorded is reported separately
  vitals       same key and same value (tolerance 0.05)

Single:  python scripts/evaluate_fields.py --ref fields/eg_s01_p1.json --hyp extracted/eg_s01_p1.json
Folder:  python scripts/evaluate_fields.py --ref_dir fields --hyp_dir extracted --out_csv results/fields.csv
"""
import argparse
import csv
import json
import os
import re
from glob import glob


def norm(text):
    return ' '.join(re.sub(r'[^\w\s]|_', ' ', str(text or '').lower()).split())


def words(text):
    return set(norm(text).split()) - {'of', 'and', 'with', 'the', 'a', 'an', 'due', 'to'}


def numbers(text):
    return sorted(re.findall(r'\d+(?:\.\d+)?', str(text or '')))


def names(item, keys):
    return {norm(item.get(k)) for k in keys if norm(item.get(k))}


def names_match(a, b):
    for x in a:
        for y in b:
            if x == y or (min(len(x), len(y)) >= 4 and (x in y or y in x)):
                return True
    return False


def same_diagnosis(r, h):
    rc = str(r.get('icd10') or '').upper().replace('.', '')
    hc = str(h.get('icd10') or '').upper().replace('.', '')
    if rc and hc and rc[:3] == hc[:3]:
        return True
    a, b = words(r.get('text')), words(h.get('text'))
    return bool(a and b) and len(a & b) / len(a | b) >= 0.5


def same_drug(r, h):
    return names_match(names(r, ('brand', 'generic')), names(h, ('brand', 'generic')))


def same_allergy(r, h):
    return names_match(names(r, ('substance', 'brand')), names(h, ('substance', 'brand')))


def match(ref_items, hyp_items, same):
    used, pairs = set(), []
    for i, r in enumerate(ref_items):
        for j, h in enumerate(hyp_items):
            if j not in used and same(r, h):
                used.add(j); pairs.append((r, h)); break
    tp = len(pairs)
    return pairs, tp, len(hyp_items) - tp, len(ref_items) - tp


def prf(tp, fp, fn):
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    if precision is None or recall is None:
        f1 = None
    else:
        f1 = 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)
    rnd = lambda v: None if v is None else round(v, 3)  # noqa: E731
    return {'tp': tp, 'fp': fp, 'fn': fn, 'precision': rnd(precision), 'recall': rnd(recall), 'f1': rnd(f1)}


def evaluate(ref, hyp):
    out = {}
    _, tp, fp, fn = match(ref.get('diagnoses', []), hyp.get('diagnoses', []), same_diagnosis)
    out['diagnoses'] = prf(tp, fp, fn)

    pairs, tp, fp, fn = match(ref.get('medications', []), hyp.get('medications', []), same_drug)
    out['medications'] = prf(tp, fp, fn)
    dose_ok = sum(1 for r, h in pairs if numbers(r.get('dose')) == numbers(h.get('dose')))
    freq_ok = sum(1 for r, h in pairs if words(r.get('frequency')) and
                  len(words(r.get('frequency')) & words(h.get('frequency'))) / len(words(r.get('frequency'))) >= 0.5)
    out['medications']['dose_correct'] = f'{dose_ok}/{len(pairs)}'
    out['medications']['frequency_correct'] = f'{freq_ok}/{len(pairs)}'

    ref_all, hyp_all = ref.get('allergies', []), hyp.get('allergies', [])
    _, tp, fp, fn = match(ref_all, hyp_all, same_allergy)
    out['allergies'] = prf(tp, fp, fn)
    out['allergies']['allergy_status_correct'] = (len(ref_all) == 0) == (len(hyp_all) == 0)

    rv, hv = ref.get('vitals', {}) or {}, hyp.get('vitals', {}) or {}
    correct = 0
    for key, value in rv.items():
        try:
            if key in hv and abs(float(hv[key]) - float(value)) <= 0.05:
                correct += 1
        except (TypeError, ValueError):
            pass
    out['vitals'] = prf(correct, len(hv) - correct, len(rv) - correct)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--ref'); parser.add_argument('--hyp')
    parser.add_argument('--ref_dir'); parser.add_argument('--hyp_dir'); parser.add_argument('--out_csv')
    args = parser.parse_args()
    if args.ref_dir:
        rows, totals = [], {}
        for ref_path in sorted(glob(os.path.join(args.ref_dir, 'eg_*.json'))):
            rec_id = os.path.splitext(os.path.basename(ref_path))[0]
            hyp_path = os.path.join(args.hyp_dir, rec_id + '.json')
            if not os.path.exists(hyp_path):
                print(f'{rec_id}: no extracted fields, skipped'); continue
            result = evaluate(json.load(open(ref_path, encoding='utf-8')), json.load(open(hyp_path, encoding='utf-8')))
            row = {'recording_id': rec_id}
            for cat, res in result.items():
                for key in ('tp', 'fp', 'fn'):
                    row[f'{cat}_{key}'] = res[key]
                    totals[(cat, key)] = totals.get((cat, key), 0) + res[key]
                row[f'{cat}_recall'] = res['recall']
            rows.append(row)
        if args.out_csv and rows:
            os.makedirs(os.path.dirname(args.out_csv) or '.', exist_ok=True)
            with open(args.out_csv, 'w', newline='', encoding='utf-8') as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
                writer.writeheader(); writer.writerows(rows)
        for cat in ('diagnoses', 'medications', 'allergies', 'vitals'):
            if (cat, 'tp') in totals:
                print(cat, prf(totals[(cat, 'tp')], totals[(cat, 'fp')], totals[(cat, 'fn')]))
        return
    if not (args.ref and args.hyp):
        parser.error('give --ref and --hyp, or --ref_dir and --hyp_dir')
    result = evaluate(json.load(open(args.ref, encoding='utf-8')), json.load(open(args.hyp, encoding='utf-8')))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
