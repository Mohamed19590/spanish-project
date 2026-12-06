"""Text normalisation before WER/CER on Egyptian Arabic with English code-switching.

Rules (to be agreed with IRYCIS before scoring; see docs/08_decisions_to_agree_with_madrid.md):
 1. Remove transcription tags (<UNSURE>, </UNSURE>, <UNIN/>, <PII/>).
 2. Unicode NFKC (maps Arabic presentation forms to base letters).
 3. Remove Arabic diacritics (tashkeel), Quranic marks, superscript alef and tatweel.
 4. Unify alef forms (U+0623/0625/0622/0671 -> U+0627), alef maqsura (U+0649 -> U+064A),
    taa marbuta (U+0629 -> U+0647).
 5. Arabic-Indic and Persian digits -> Western digits; keep a decimal point between digits.
 6. Lower-case Latin letters.
 7. Replace all other punctuation with spaces and collapse whitespace.

Usage:  python scripts/arabic_normalize.py "النص هنا مع English words"
"""
import argparse
import re
import unicodedata

TAGS = re.compile(r'</?UNSURE>|<UNIN\s*/>|<PII\s*/>', re.IGNORECASE)
DIACRITICS = re.compile('[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
ALEF = re.compile('[\u0623\u0625\u0622\u0671]')
DIGITS = str.maketrans('\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669'
                       '\u06F0\u06F1\u06F2\u06F3\u06F4\u06F5\u06F6\u06F7\u06F8\u06F9',
                       '01234567890123456789')
DECIMAL = re.compile('(?<=\\d)[.\u066B](?=\\d)')
NON_WORD = re.compile(r'[^\w\s]|_')
LATIN = re.compile('[a-z]')
PLACEHOLDER = 'qqdecqq'


def normalize(text):
    text = TAGS.sub(' ', text)
    text = unicodedata.normalize('NFKC', text)
    text = DIACRITICS.sub('', text)
    text = ALEF.sub('\u0627', text)
    text = text.replace('\u0649', '\u064A').replace('\u0629', '\u0647')
    text = text.translate(DIGITS).lower()
    text = DECIMAL.sub(PLACEHOLDER, text)
    text = NON_WORD.sub(' ', text).replace(PLACEHOLDER, '.')
    return ' '.join(text.split())


def tokens(text):
    return normalize(text).split()


def is_latin(token):
    """True for tokens written in Latin script (the English part of code-switched speech)."""
    return bool(LATIN.search(token))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Show the normalised form of a text.')
    parser.add_argument('text', nargs='?', help='text to normalise')
    parser.add_argument('--file', help='normalise a whole UTF-8 text file instead')
    args = parser.parse_args()
    source = open(args.file, encoding='utf-8').read() if args.file else (args.text or '')
    print(normalize(source))
