"""Shared helpers for the spanish-project scripts.

TextGrid reading/writing uses the Praat long ("ooTextFile") format, as in PriMock57.
Tag conventions <UNSURE>...</UNSURE> and <UNIN/> come from PriMock57 (CC BY 4.0);
<PII/> is added here for accidental personal information.
"""
import re

TAG_PATTERN = re.compile(r'</?UNSURE>|<UNIN\s*/>|<PII\s*/>', re.IGNORECASE)
SPEAKER_LABEL = re.compile(
    r'^\s*(doctor|patient|speaker\s*_?\d+|spk\s*_?\d+|dr|pt)\s*[:\uFF1A]\s*', re.IGNORECASE)
TIMESTAMP = re.compile(r'^\s*\[[^\]]*\]\s*')


def _quoted(line):
    start, end = line.find('"'), line.rfind('"')
    if start == -1 or end <= start:
        return ''
    return line[start + 1:end].replace('""', '"')


def read_textgrid(path):
    """Return a list of tiers: {'name', 'xmin', 'xmax', 'intervals': [{'from', 'to', 'text'}]}."""
    tiers, tier, interval = [], None, None
    with open(path, encoding='utf-8-sig') as handle:
        for raw in handle:
            line = raw.strip()
            if line.startswith('item [') and not line.startswith('item []'):
                tier = {'name': '', 'xmin': 0.0, 'xmax': 0.0, 'intervals': []}
                tiers.append(tier)
                interval = None
            elif tier is None:
                continue
            elif line.startswith('name =') and interval is None:
                tier['name'] = _quoted(line)
            elif line.startswith('intervals ['):
                interval = {'from': 0.0, 'to': 0.0, 'text': ''}
                tier['intervals'].append(interval)
            elif line.startswith('xmin ='):
                value = float(line.split('=', 1)[1])
                if interval is None:
                    tier['xmin'] = value
                else:
                    interval['from'] = value
            elif line.startswith('xmax ='):
                value = float(line.split('=', 1)[1])
                if interval is None:
                    tier['xmax'] = value
                else:
                    interval['to'] = value
            elif line.startswith('text =') and interval is not None:
                interval['text'] = _quoted(line)
    return tiers


def get_utterances(path, tier_name=None):
    """Non-empty intervals of a TextGrid (optionally one tier), sorted by start time."""
    utterances = []
    for tier in read_textgrid(path):
        if tier_name and tier['name'].lower() != tier_name.lower():
            continue
        utterances += [dict(iv) for iv in tier['intervals'] if iv['text'].strip()]
    return sorted(utterances, key=lambda u: u['from'])


def strip_tags(text):
    """Remove transcription tags, keeping the words inside <UNSURE>...</UNSURE>."""
    return ' '.join(TAG_PATTERN.sub(' ', text).split())


def clean_hypothesis_line(line):
    """Remove timestamps and speaker labels that ASR or scribe tools add to each line."""
    line = TIMESTAMP.sub('', line)
    return SPEAKER_LABEL.sub('', line).strip()


def write_textgrid(path, tier_name, utterances, xmax):
    """Write one interval tier; gaps between utterances become empty intervals."""
    intervals, cursor = [], 0.0
    for u in sorted(utterances, key=lambda x: x['from']):
        if u['from'] > cursor:
            intervals.append((cursor, u['from'], ''))
        intervals.append((u['from'], u['to'], u['text']))
        cursor = u['to']
    if cursor < xmax:
        intervals.append((cursor, xmax, ''))
    lines = ['File type = "ooTextFile"', 'Object class = "TextGrid"', '',
             'xmin = 0 ', f'xmax = {xmax} ', 'tiers? <exists> ', 'size = 1 ', 'item []: ',
             '    item [1]:', '        class = "IntervalTier" ', f'        name = "{tier_name}" ',
             '        xmin = 0 ', f'        xmax = {xmax} ', f'        intervals: size = {len(intervals)} ']
    for i, (start, end, text) in enumerate(intervals, 1):
        safe = text.replace('"', '""')
        lines += [f'        intervals [{i}]:', f'            xmin = {start} ',
                  f'            xmax = {end} ', f'            text = "{safe}" ']
    with open(path, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write('\n'.join(lines) + '\n')
