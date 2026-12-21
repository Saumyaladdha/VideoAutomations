#!/usr/bin/env python3
"""Import a teachers' question bank: one record per question, with the teacher's solution and its step marks.
usage: python3 pipeline/steps/step01_intake/import_bank.py <bank text or markdown export> --subject Physics --class 12 [--out input/bank/<name>.json]

Reads a bank laid out the way the subject teachers write them:
    ## Chapter 9: Ray Optics and Optical Instruments
    ### Q3. Short answer (2 marks)
    <question text, sub-parts, options>
    **Solution:**
    <the model answer; step marks appear as [½], [1] beside the lines>
Works out by itself: chapter, question number, type, marks, the options of an MCQ, the final "Answer: (C)", the step marks and
whether they add up to the question's marks. Anything it cannot work out is listed under "needs_a_person".
Writes the records as JSON (for the pipeline) and prints a summary. It never changes the bank."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT
MARK = {'½': .5, '1': 1, '1½': 1.5, '2': 2, '2½': 2.5, '3': 3}
KIND = {'mcq': 'step solve or reason', 'assertion': 'three checks (A, R, link)', 'short': 'step solve', 'case': 'four sub-questions on one passage', 'long': 'theory + derivation + numerical'}

def main():
    a = sys.argv[1:]; src = a[0]; opt = lambda n, d: a[a.index(n) + 1] if n in a else d
    subject, klass = opt('--subject', ''), opt('--class', '')
    t = open(src, encoding='utf8').read(); recs, chapter, need = [], '', []
    parts = re.split(r'^(#{1,3} .*)$', t, flags=re.M)
    for i in range(1, len(parts), 2):
        head, body = parts[i].strip('# *').strip(), parts[i + 1]
        m = re.match(r'Chapter\s+(\d+)\s*:\s*(.+)', head)
        if m: chapter = m.group(2).strip(' *'); chno = int(m.group(1)); continue
        m = re.match(r'Q(\d+)\.\s*([^(]+)\((\d+)\s*marks?\)', head)
        if not m: continue
        qno, typ, marks = int(m.group(1)), m.group(2).strip(), int(m.group(3))
        q, _, sol = body.partition('**Solution:**')
        steps = [MARK[x] for x in re.findall(r'\\*\[\s*(1½|2½|½|1|2|3)\s*\\*\]', sol) if x in MARK]
        ans = re.search(r'\*\*Answer:\s*\(?([A-D])\)?', sol)
        rec = {'id_hint': f'c{klass}-ch{chno:02d}-q{qno:02d}', 'class': klass, 'subject': subject, 'chapter': chapter, 'qno': qno, 'type': typ, 'marks': marks,
               'kind_of_answer': next((v for k, v in KIND.items() if k in typ.lower()), 'step solve'),
               'question': re.sub(r'\n{3,}', '\n\n', q).strip(), 'options': re.findall(r'^\(([A-D])\)\s*(.+?)\s*$', q, flags=re.M),
               'teacher_solution': re.sub(r'\n{3,}', '\n\n', sol).strip(), 'final_option': ans.group(1) if ans else None,
               'step_marks': steps, 'step_marks_total': sum(steps), 'has_given': '**Given' in sol, 'has_formula': 'Formula used' in sol}
        if not sol.strip(): need.append(f'{rec["id_hint"]}: no solution')
        elif abs(sum(steps) - marks) > 1e-9: need.append(f'{rec["id_hint"]} ({typ}, {marks} marks): step marks in the solution add up to {sum(steps):g}')
        if 'mcq' in typ.lower() and not ans: need.append(f'{rec["id_hint"]}: MCQ with no "Answer: (X)" line')
        recs.append(rec)
    out = opt('--out', os.path.join(ROOT, 'input', 'bank', (subject or 'bank').lower().replace(' ', '-') + '.json')); os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({'source': os.path.basename(src), 'subject': subject, 'class': klass, 'questions': recs, 'needs_a_person': need,
               'note': 'Formulas may be flattened in a text export (q/8ε₀ can read "q80"). Re-read them from the original document before a lesson is built.'},
              open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    by = {}
    for r in recs: by.setdefault((r['type'], r['marks']), []).append(r)
    print(f'{len(recs)} questions in {len({r["chapter"] for r in recs})} chapters → {os.path.relpath(out, ROOT)}')
    for (ty, mk), rs in sorted(by.items(), key=lambda x: x[0][1]): print(f'  {ty:18s} {mk} marks: {len(rs):3d} · with Given: {sum(r["has_given"] for r in rs)} · step marks add up: {sum(abs(r["step_marks_total"] - mk) < 1e-9 for r in rs)}')
    print(f'needs a person: {len(need)}'); [print('  -', x) for x in need[:12]]

if __name__ == '__main__': main()
