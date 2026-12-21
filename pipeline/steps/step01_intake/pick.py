#!/usr/bin/env python3
"""Choose questions and turn them into lesson folders.

usage:
  python3 pipeline/steps/step01_intake/pick.py --subject chemistry [--pattern situation-application] [--marks 3] [--chapter 2] [--cbq] [--n 10]
        list past-year questions of one pattern / marks / chapter from data/pyq-bank (to see what exists and to choose from)
  python3 pipeline/steps/step01_intake/pick.py --patterns chemistry
        how often each of the 16 patterns comes in the subject, and at which marks
  python3 pipeline/steps/step01_intake/pick.py --make data/picks/chemistry.json
        create lessons/<subject>/<lesson id>/question.json for every pick in the file (step 1, intake, for picked questions)

A picks file is written by the subject's analyst from the teachers' question bank (data/sme-cbq): see pipeline/steps/step01_intake/README.md."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, DATA, LESSONS, load, save, mark
import subjects

def opt(a, n, d=None): return a[a.index(n) + 1] if n in a else d

def make(path):
    P = load(path); slug = P['slug']; made = []
    for q in P['picks']:
        d = os.path.join(LESSONS, slug, q['lesson_id'])
        rec = {'id': q['lesson_id'], 'class': P.get('class', 12), 'subject': P['subject'], 'chapter': q['chapter'], 'chapter_n': q.get('chapter_n'), 'marks': q['marks'],
               'source_text': P.get('source_label') or "Competency-based question · teachers' bank", 'bank': P.get('source'), 'qno': q.get('qno'), 'pages': q.get('pages'),
               'type': q.get('type'), 'pattern': q.get('pattern'), 'format': q.get('format'), 'why_picked': q.get('why_picked'), 'challenge': q.get('challenge'),
               'question': q['question'], 'text': q['question'].get('text', ''), 'model_answer': q['model_answer'], 'answer_tables': q.get('answer_tables') or [],
               'figure_needs': q.get('figure_needs') or [], 'input_file': os.path.relpath(os.path.abspath(path), ROOT)}
        os.makedirs(d, exist_ok=True); save(os.path.join(d, 'question.json'), rec); mark(d, 'intake', 'done', os.path.basename(path)); made.append(q['lesson_id'])
        print('created', os.path.relpath(d, ROOT))
    print(f'{len(made)} lesson folder(s). Next: step 2 (analyse), pipeline/steps/step02_analyse/README.md')

def main():
    a = sys.argv[1:]
    if '--make' in a: return make(opt(a, '--make'))
    if '--patterns' in a:
        s = subjects.slug(opt(a, '--patterns')); P = load(os.path.join(DATA, 'pyq-bank', 'patterns.json'))[s]
        print(f"{s}: {P['questions']} past-year questions")
        for n, v in P['patterns'].items(): print(f"  {n:<30} {v['group']:<16} {v['count']:>5}  {v['share']:>5}%  CBQ {v['cbq']:>4}  marks {v['marks']}")
        return
    s = subjects.slug(opt(a, '--subject') or sys.exit(__doc__)); pat, mk, ch, n = opt(a, '--pattern'), opt(a, '--marks'), opt(a, '--chapter'), int(opt(a, '--n', 10))
    D = load(os.path.join(DATA, 'pyq-bank', 'out', 'data', s + '.json')); shown = 0
    for c in D['chapters']:
        if ch and str(c['ch']) != str(ch): continue
        for q in c['questions']:
            if (pat and q.get('nature') != pat) or (mk and str(q.get('marks')) != str(mk)) or ('--cbq' in a and q.get('cbq') != 'yes'): continue
            shown += 1
            if shown > n: continue
            print(f"\n{q['id']} · ch {c['ch']} {c['chapter']} · {q.get('marks')} marks · {q.get('nature')} · {q.get('form')} · CBQ {q.get('cbq')} · {q.get('year')} {q.get('set')}\n  " + ' '.join(q['question'].split())[:420])
    print(f'\n{shown} question(s) match' + (f'; showing {n}' if shown > n else ''))

if __name__ == '__main__': main()
