#!/usr/bin/env python3
"""Choose questions and turn them into lesson folders.

usage:
  python3 pipeline/steps/step01_intake/pick.py --subject chemistry [--pattern situation-application] [--marks 3] [--chapter 2] [--cbq] [--n 10]
        list past-year questions of one pattern / marks / chapter from data/pyq-bank (to see what exists and to choose from)
  python3 pipeline/steps/step01_intake/pick.py --patterns chemistry
        how often each of the 16 patterns comes in the subject, and at which marks
  python3 pipeline/steps/step01_intake/pick.py --make data/picks/chemistry.json
        create lessons/<subject>/<lesson id>/question.json for every pick in the file (step 1, intake, for picked questions)

The teachers' chapter-wise bank (data/sme-cbq/chapters, 129 chapters; see its INDEX.md):
  python3 pipeline/steps/step01_intake/pick.py --bank biology [--chapter 7] [--marks 3] [--type case] [--answered] [--no-pictures] [--n 10]
        list the teachers' questions of a subject (each line starts with the question's id)
  python3 pipeline/steps/step01_intake/pick.py --show bio-ch07-q104
        one question in full: text, options, the teachers' answer, pictures
  python3 pipeline/steps/step01_intake/pick.py --draft bio-ch07-q104 [--lesson-id c12-bio-health-disease-02]
        copy that question, word for word, into data/picks/chapters/<subject>.json as a pick; the analyst then fills what the
        entry lists under "todo" (pattern, format, marks per line…), and  --make data/picks/chapters/<subject>.json  creates the lesson folder

A picks file is written by the subject's analyst from the teachers' question bank (data/sme-cbq): see pipeline/steps/step01_intake/README.md."""
import json, os, re, sys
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
        for k in ('bank_id', 'paper', 'images', 'question_is_summary', 'todo'):                      # picks drafted from data/sme-cbq/chapters carry these
            if q.get(k): rec[k] = q[k]
        os.makedirs(d, exist_ok=True); save(os.path.join(d, 'question.json'), rec); mark(d, 'intake', 'done', os.path.basename(path)); made.append(q['lesson_id'])
        print('created', os.path.relpath(d, ROOT))
    print(f'{len(made)} lesson folder(s). Next: step 2 (analyse), pipeline/steps/step02_analyse/README.md')

# ---- the teachers' chapter-wise bank (data/sme-cbq/chapters, written by pipeline/tools/import_cbq.py)
BANK = os.path.join(DATA, 'sme-cbq', 'chapters')

def bank_subject(name):
    """The subject's entry in the bank's index, by slug, name or id code ('bio')."""
    I = load(os.path.join(BANK, 'index.json')) or sys.exit('data/sme-cbq/chapters/index.json is missing: run pipeline/tools/import_cbq.py')
    n = name.strip().lower()
    for S in I['subjects']:
        if n in (S['slug'], S['code'], S['subject'].lower()) or n.replace(' ', '-') == S['slug']: return S
    sys.exit(f'no subject "{name}" in the bank; there are: ' + ', '.join(S['slug'] for S in I['subjects']))

def bank_questions(S, chapter=None):
    for c in S['chapter_list']:
        if chapter and str(c['chapter_n']) != str(chapter): continue
        for q in (load(os.path.join(BANK, S['slug'], c['data'])) or {}).get('questions', []): yield c, q

def bank_question(qid):
    m = re.match(r'^([a-z]+)-ch(\d+)-q\d+$', qid) or sys.exit(f'"{qid}" is not a bank id (like bio-ch07-q104)')
    S = bank_subject(m.group(1))
    for c, q in bank_questions(S, int(m.group(2))):
        if q['id'] == qid: return S, c, q
    sys.exit(f'{qid}: not in data/sme-cbq/chapters/{S["slug"]}')

def bank_list(a):
    S = bank_subject(opt(a, '--bank')); mk, ty, n = opt(a, '--marks'), (opt(a, '--type') or '').lower(), int(opt(a, '--n', 10)); shown = 0
    for c, q in bank_questions(S, opt(a, '--chapter')):
        if (mk and str(q.get('marks')) != str(mk)) or (ty and ty not in ((q.get('type') or '') + ' ' + (q.get('group') or '')).lower()): continue
        if ('--answered' in a and not q['has_answer']) or ('--no-pictures' in a and q['images']) or ('--pictures' in a and not q['images']): continue
        shown += 1
        if shown > n: continue
        print(f"\n{q['id']} · ch {c['chapter_n']} {c['chapter']} · {q.get('marks_text') or q.get('marks')} marks · {q.get('type', '')} · "
              f"{'answer' if q['has_answer'] else 'NO answer'}{' · picture' if q['images'] else ''}{' · summary' if q.get('question_is_summary') else ''}"
              f"{' · CHECK' if q['parse'] == 'check' else ''}\n  " + ' '.join(q['text'].split())[:400])
    print(f'\n{shown} question(s) match' + (f'; showing {n}' if shown > n else ''))

def bank_show(qid):
    S, c, q = bank_question(qid)
    print(f"{q['id']} · {S['subject']} · Chapter {c['chapter_n']}: {c['chapter']}\nmarks: {q.get('marks_text') or q.get('marks')} · type: {q.get('type', '')} · source: {q.get('source', '')}"
          f"\nfile: data/sme-cbq/chapters/{S['slug']}/{c['file']}" + (f"\npictures: {', '.join(q['images'])}" if q['images'] else ''))
    if q.get('question_is_summary'): print('NOTE: the teachers give a summary of this question; the full wording is in the paper named under "source".')
    if q['parse'] == 'check': print('CHECK: ' + '; '.join(q.get('parse_notes', [])))
    print('\nQUESTION\n' + q['text'] + '\n\n' + (q.get('answer_label') or 'ANSWER').upper() + '\n' + (q['answer'] or '(no answer in the teachers\' file)'))
    if q.get('answer_details'): print('\nANSWER DETAILS\n' + '\n'.join(q['answer_details']))

def bank_draft(a):
    """Copy bank questions into data/picks/chapters/<subject>.json, word for word, as picks the analyst completes."""
    ids = [x for x in a[a.index('--draft') + 1:] if not x.startswith('--') and x != opt(a, '--lesson-id')]
    for qid in ids:
        S, c, q = bank_question(qid); path = os.path.join(DATA, 'picks', 'chapters', S['slug'] + '.json')
        P = load(path) or {'subject': S['subject'], 'slug': S['slug'], 'class': 12, 'source': f"data/sme-cbq/chapters/{S['slug']}/ (the teachers' chapter-wise CBQ bank)",
                           'source_label': "Competency-based question · teachers' bank", 'picks': []}
        if any(p.get('bank_id') == qid for p in P['picks']): print(f'{qid}: already in {os.path.relpath(path, ROOT)}'); continue
        lid = opt(a, '--lesson-id') if len(ids) == 1 else None
        if not lid:
            words = [w for w in re.sub(r'[^a-z0-9]+', '-', c['chapter'].lower()).strip('-').split('-') if w not in ('and', 'of', 'the', 'in', 'a', 'an', 'its', 'their', 'to', 'for', 'on')]
            stem = f"c12-{S['code']}-" + '-'.join(words[:3])
            taken = set(os.listdir(os.path.join(LESSONS, S['slug']))) if os.path.isdir(os.path.join(LESSONS, S['slug'])) else set()
            taken |= {p['lesson_id'] for p in P['picks']}; k = 1
            while f'{stem}-{k:02d}' in taken: k += 1
            lid = f'{stem}-{k:02d}'
        body = q['text']
        for o in q['options']:                                                               # the options live in their own list; take those lines out of the text
            body = '\n'.join(ln for ln in body.split('\n') if o not in ' '.join(ln.split()))
        todo = ['pattern', 'format (pipeline/rules/formats.md)', 'why_picked', 'challenge', 'marks beside the model answer lines']
        if q.get('marks') is None: todo.insert(0, f'marks: the file says "{q.get("marks_text") or "nothing"}"')
        if not q['has_answer']: todo.insert(0, "model_answer: the teachers' file has no answer for this question; write it, verify it, and tell the user it is not the teachers' answer")
        if q.get('question_is_summary'): todo.insert(0, f"question.text: this is the teachers' summary; copy the full wording from the paper ({q.get('source', '')}), e.g. from data/pyq-bank")
        if q['images']: todo.append('figure_needs: describe each picture in words (what is drawn, every label and value)')
        if q['parse'] == 'check': todo.insert(0, 'check the split of this question against the chapter file: ' + '; '.join(q.get('parse_notes', [])))
        lines = [ln for ln in (q['answer'] or '').split('\n') if ln.strip()] + list(q.get('answer_details') or [])
        P['picks'].append({'lesson_id': lid, 'bank_id': qid, 'chapter_n': c['chapter_n'], 'chapter': c['chapter'], 'qno': q.get('number_in_file') or str(q['number']),
                           'marks': q.get('marks'), 'marks_text': q.get('marks_text', ''), 'type': q.get('type', ''), 'paper': q.get('source', ''),
                           'pattern': '', 'format': '', 'why_picked': '', 'challenge': '', 'question_is_summary': bool(q.get('question_is_summary')),
                           'question': {'text': body.strip('\n') if q['options'] else q['text'], 'options': q['options'], 'parts': q['parts']},
                           'model_answer': [{'line': ln} for ln in lines], 'images': [f"data/sme-cbq/chapters/{S['slug']}/{im}" for im in q['images']],
                           'figure_needs': [], 'todo': todo})
        os.makedirs(os.path.dirname(path), exist_ok=True); save(path, P)
        print(f'{qid} -> {os.path.relpath(path, ROOT)} as {lid}. To do before --make:'); [print('   -', t) for t in todo]

def main():
    a = sys.argv[1:]
    if '--make' in a: return make(opt(a, '--make'))
    if '--bank' in a: return bank_list(a)
    if '--show' in a: return bank_show(opt(a, '--show'))
    if '--draft' in a: return bank_draft(a)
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
