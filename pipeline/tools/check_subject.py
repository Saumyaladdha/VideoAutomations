#!/usr/bin/env python3
"""Checks one subject folder (subjects/<slug>/) and its picks file (data/picks/<slug>.json) against pipeline/rules/subjects.md.
usage: python3 pipeline/tools/check_subject.py <slug> [--no-picks]      exit 0 = fine"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, DATA, SUBJECTS, load
import subjects

def main():
    s = subjects.slug(sys.argv[1]); d = os.path.join(SUBJECTS, s); E = []
    # profile.json
    try: P = json.load(open(os.path.join(d, 'profile.json'), encoding='utf8'))
    except Exception as e: P = {}; E.append(f'profile.json: missing or not valid JSON ({e})')
    for k in ('name', 'code', 'teacher', 'patterns', 'chapters'):
        if k not in P: E.append(f'profile.json: missing "{k}"')
    for k in P:
        if k not in ('name', 'code', 'class', 'teacher', 'screen', 'formats', 'length', 'asks', 'never_on_screen', 'patterns', 'chapters'): E.append(f'profile.json: unknown key "{k}" (see pipeline/rules/subjects.md)')
    for n, v in (P.get('patterns') or {}).items():
        if n not in subjects.PATTERNS: E.append(f'profile.json: pattern "{n}" is not one of the 16')
        elif (v or {}).get('format') not in subjects.FORMATS: E.append(f'profile.json: pattern "{n}" needs a "format" from {", ".join(subjects.FORMATS)}')
    for f in (P.get('formats') or {}):
        if f not in subjects.FORMATS: E.append(f'profile.json: format "{f}" does not exist')
    for m, v in (P.get('length') or {}).items():
        if not (isinstance(v, list) and len(v) == 4 and v[0] < v[1] and v[2] <= v[3]): E.append(f'profile.json: length["{m}"] must be [least s, most s, least asks, most asks]')
    for x in P.get('never_on_screen') or []:
        try: re.compile(x[0]); assert len(x) == 2
        except Exception: E.append(f'profile.json: never_on_screen entry {x!r} must be [regex, what to write instead]')
    # guide.md
    gp = os.path.join(d, 'guide.md'); g = open(gp, encoding='utf8').read() if os.path.exists(gp) else ''
    if not g: E.append('guide.md is missing')
    for h in ('Who Sir is', 'full-marks answer', 'Screen rules', 'Pattern by pattern', 'Chapter by chapter', 'Figures', 'Reviewer'):
        if not re.search(r'^##\s.*' + re.escape(h), g, re.I | re.M): E.append(f'guide.md: no section "## … {h} …"')
    if g and len(g.split()) < 1200: E.append(f'guide.md is thin ({len(g.split())} words): it must carry the nuances pattern by pattern and chapter by chapter')
    if re.search(r'[ऀ-ॿ]', g): pass
    # checks.py
    try:
        fn = subjects.checks(s)
        if os.path.exists(os.path.join(d, 'checks.py')) and not fn: E.append('checks.py: no check(L, err, warn) function')
        elif fn: fn({'subject': P.get('name'), 'sections': [], 'question': {'text': ''}, 'marks': 1}, lambda *a: None, lambda *a: None)
    except Exception as e: E.append(f'checks.py fails on an empty lesson: {e!r}')
    # picks
    if '--no-picks' not in sys.argv:
        pp = os.path.join(DATA, 'picks', s + '.json')
        try: K = json.load(open(pp, encoding='utf8'))
        except Exception as e: K = {}; E.append(f'data/picks/{s}.json: missing or not valid JSON ({e})')
        picks = K.get('picks') or []
        if K and len(picks) != 3: E.append(f'picks: {len(picks)} picks (exactly 3)')
        for k in ('subject', 'slug', 'source'):
            if K and not K.get(k): E.append(f'picks: missing "{k}"')
        for i, q in enumerate(picks):
            w = f'picks[{i}]'
            for k in ('lesson_id', 'chapter', 'marks', 'type', 'pattern', 'format', 'why_picked', 'question', 'model_answer'):
                if not q.get(k): E.append(f'{w}: missing "{k}"')
            if not re.fullmatch(r'c\d+-[a-z]+-[a-z0-9-]+-\d\d', str(q.get('lesson_id', ''))): E.append(f'{w}: lesson_id must look like c12-{P.get("code", "xxx")}-chapter-slug-01')
            if q.get('pattern') not in subjects.PATTERNS: E.append(f'{w}: pattern "{q.get("pattern")}" is not one of the 16')
            if q.get('format') not in subjects.FORMATS: E.append(f'{w}: format "{q.get("format")}" does not exist')
            if not isinstance(q.get('question'), dict) or not (q['question'].get('text') or q['question'].get('source')): E.append(f'{w}: question must be an object with "text" (and options / parts / table / source as printed)')
            ma = q.get('model_answer') or []
            if not (isinstance(ma, list) and all(isinstance(x, dict) and 'line' in x for x in ma)): E.append(f'{w}: model_answer must be a list of {{"line": …, "mark": …?}} in the teachers\' order')
            if re.search(r'[ऀ-ॿ]', json.dumps(q, ensure_ascii=False)): E.append(f'{w}: Devanagari in the record')
        if len({q.get('marks') for q in picks}) < min(3, len(picks)): E.append('picks: the three questions must carry three different marks')
        if len({q.get('lesson_id') for q in picks}) < len(picks): E.append('picks: lesson ids repeat')
        nch = len((K.get('bank_chapters') or [])) or 99
        if len({q.get('chapter') for q in picks}) < min(3, nch, len(picks)): E.append('picks: choose three different chapters (the bank has enough)')
    for e in E: print('ERROR  ', e)
    print(('FAIL ' if E else 'PASS ') + s + f': {len(E)} problem(s)')
    sys.exit(1 if E else 0)

if __name__ == '__main__': main()
