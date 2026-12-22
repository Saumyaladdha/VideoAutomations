#!/usr/bin/env python3
"""Write lessons/CATALOGUE.md: every lesson made so far, one row each, grouped by subject.

usage:  python3 pipeline/tools/build_catalogue.py

For each lesson folder lessons/<subject>/<id>/ it reads question.json (chapter, marks, pattern, where the question came
from), lesson.json (title, asks, style), validate.json (voice length against the marks budget, first ask, longest talk)
and review/final-check.md (the last "Verdict:" line, written by an independent reviewer). A lesson counts as
"finished" when that verdict is PASS and the check is newer than lesson.json (the same rule as build_hub.py --finished,
without the screen-test part). Run it after a batch; README.md and docs/FULL-PROCESS.md link to the file it writes."""
import glob, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'lessons', 'CATALOGUE.md')
ORDER = ['physics', 'chemistry', 'maths', 'biology', 'accountancy', 'business-studies', 'economics', 'history', 'geography', 'political-science']


def load(p, d=None):
    try:
        with open(p, encoding='utf8') as f: return json.load(f)
    except Exception: return d


def verdict(d):
    p = os.path.join(d, 'review', 'final-check.md')
    if not os.path.exists(p): return 'not checked'
    lines = [l.strip() for l in open(p, encoding='utf8') if l.strip().startswith('Verdict:')]
    if not lines: return 'not checked'
    v = lines[-1].split(':', 1)[1].strip().split()[0]
    if os.path.getmtime(p) < os.path.getmtime(os.path.join(d, 'lesson.json')): v += ' (lesson changed since)'
    return v


def asks(L):
    out = []
    for sec in L.get('sections', []):
        for sc in sec.get('scenes', []):
            a = sc.get('ask')
            if a: out.append(a.get('kind', '?') + ('/' + a['device'] if a.get('device') else ''))
    return out


def row(d):
    q, L, V = load(d + '/question.json', {}), load(d + '/lesson.json', {}), load(d + '/validate.json', {}) or {}
    r2 = V.get('rules2') or {}
    voice = '%d:%02d of %d:%02d' % (r2['voice_s'] // 60, r2['voice_s'] % 60, r2['max_s'] // 60, r2['max_s'] % 60) if r2.get('voice_s') and r2.get('max_s') else ''
    rel = os.path.relpath(d, os.path.dirname(OUT))
    qno = str(q.get('qno') or '')
    src = q.get('bank_id') or (('earlier bank ' + (qno if qno.startswith('Q') else 'Q' + qno)) if qno else (q.get('source_text') or ''))
    return {
        'id': os.path.basename(d), 'link': rel, 'title': L.get('title', ''), 'chapter': ('%s. ' % q['chapter_n'] if q.get('chapter_n') else '') + str(q.get('chapter', '')),
        'marks': str(q.get('marks', L.get('marks', ''))), 'pattern': q.get('pattern', L.get('pattern', '')), 'source': src,
        'asks': ', '.join(asks(L)), 'voice': voice, 'first': r2.get('first_ask_s', ''), 'verdict': verdict(d),
        'style': ', '.join('%s: %s' % kv for kv in (L.get('style') or {}).items()), 'built': os.path.exists(d + '/index.html'),
    }


def main():
    by = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', '*', 'lesson.json'))):
        d = os.path.dirname(f)
        if (load(f, {}) or {}).get('rules') != 2: continue          # the lessons made before the teachers' review are listed in README.md
        by.setdefault(os.path.basename(os.path.dirname(d)), []).append(row(d))
    subjects = [s for s in ORDER if s in by] + sorted(s for s in by if s not in ORDER)
    rows = [r for s in subjects for r in by[s]]
    ok = sum(r['verdict'] == 'PASS' for r in rows)
    w = ['# Catalogue of the lessons made so far', '',
         'Made by `python3 pipeline/tools/build_catalogue.py` (run it again after a batch; do not edit by hand).', '',
         '**%d lessons under rules version 2, %d with an independent final check of PASS.** Each lesson folder holds the '
         'question (`question.json`), the analysis, the plan, the lesson (`lesson.json`), the voice (`audio/`), the page '
         '(`index.html`: open it in Chrome, or open `PLAY.html` at the top of the repository) and every review '
         '(`review/`). How they were made: `docs/FULL-PROCESS.md`. What is special to each subject: `docs/SUBJECTS.md`.' % (len(rows), ok), '',
         'Columns: **voice** is the recorded voice on the all-right path against the budget for the marks (rules v2, R6); '
         '**1st ask** is when the first ask opens (seconds); **asks** are kind/device in order; **check** is the last verdict '
         'of `review/final-check.md`.', '']
    for s in subjects:
        w += ['## ' + s.replace('-', ' ').title(), '',
              '| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |',
              '|---|---|---|---|---|---|---|---|---|---|']
        for r in by[s]:
            w.append('| [%s](%s/) | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                r['id'], r['link'], r['title'].replace('|', '/'), r['chapter'], r['marks'], r['pattern'], r['source'],
                r['asks'], r['voice'], r['first'], r['verdict']))
        w += ['', 'Style of each lesson (hook, opening, skeleton, exam write-up, ending):', '']
        w += ['- `%s`: %s' % (r['id'], r['style'] or '(not declared)') for r in by[s]]
        w.append('')
    with open(OUT, 'w', encoding='utf8') as f: f.write('\n'.join(w))
    print('wrote %s · %d lessons · %d PASS' % (os.path.relpath(OUT, ROOT), len(rows), ok))


if __name__ == '__main__':
    main()
