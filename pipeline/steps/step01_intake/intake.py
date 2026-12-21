#!/usr/bin/env python3
"""Step 1 · intake. Splits an input file of past-year questions into one lesson folder each.
usage: python3 pipeline/steps/step01_intake/intake.py data/input/<batch>.md        (or .json)   [--dry-run]
Input format (.md / .txt): questions separated by a line '---'. Each block starts with optional "key: value" lines, then the question text:
    class: 12
    chapter: Ray Optics
    source: CBSE 2019 · Delhi Set 1 · Q14          (or: source: Practice)
    marks: 3
    answer: 30°                                   (optional: the official answer, if known)
    figure: an equilateral prism with a ray …     (optional: describe the exam figure in words, or give an image path)
    A ray of light passes through an equilateral glass prism …
JSON input: a list of objects with the same keys plus "text".
Creates lessons/c<class>-<chapter-slug>-NN/question.json (+ status.json) for each question; never overwrites an existing folder."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import LESSONS, save, mark

def slug(s): return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', (s or 'physics').lower())).strip('-')[:28]

def parse_md(text):
    out = []
    for block in re.split(r'^\s*---+\s*$', text, flags=re.M):
        lines = [l.rstrip() for l in block.strip().splitlines()]
        if not any(lines): continue
        meta, body = {}, []
        for l in lines:
            m = re.match(r'^(class|chapter|source|marks|answer|figure|options|topic)\s*:\s*(.*)$', l, re.I)
            if m and not body: meta[m.group(1).lower()] = m.group(2).strip()
            else: body.append(l)
        meta['text'] = '\n'.join(body).strip(); out.append(meta)
    return out

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; dry = '--dry-run' in sys.argv
    if not args: sys.exit(__doc__)
    path = args[0]; raw = open(path, encoding='utf8').read()
    items = json.loads(raw) if path.endswith('.json') else parse_md(raw)
    made = []
    for q in items:
        if not q.get('text'): print('skipped a block with no question text'); continue
        cls = str(q.get('class') or '').strip()
        if cls not in ('9', '10', '11', '12'): print(f'skipped (class must be 9–12): {q["text"][:60]}'); continue
        base = f'c{cls}-{slug(q.get("chapter"))}'; n = 1
        while os.path.exists(os.path.join(LESSONS, f'{base}-{n:02d}')) or f'{base}-{n:02d}' in made: n += 1
        lid = f'{base}-{n:02d}'; made.append(lid)
        src = q.get('source') or 'Practice'
        rec = {'id': lid, 'class': int(cls), 'subject': 'Physics', 'chapter': q.get('chapter') or '', 'marks': q.get('marks') or '', 'source_text': src,
               'text': q['text'], 'answer': q.get('answer') or '', 'figure': q.get('figure') or '', 'options': q.get('options') or '', 'input_file': os.path.abspath(path)}
        print(('would create ' if dry else 'created ') + lid + ' · ' + q['text'][:70].replace('\n', ' '))
        if not dry:
            d = os.path.join(LESSONS, lid); os.makedirs(d); save(os.path.join(d, 'question.json'), rec); mark(d, 'intake', 'done', os.path.basename(path))
    print(f'{len(made)} question(s){" (dry run)" if dry else ""}. Next: step 2 (analyse) for each, see pipeline/steps/step02_analyse/README.md')

if __name__ == '__main__': main()
