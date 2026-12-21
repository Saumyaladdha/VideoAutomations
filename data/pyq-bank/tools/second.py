#!/usr/bin/env python3
"""Second look. Collects the questions the first reader marked `partly` into batches -> second/<subject>-bNN.txt and second/index.json.
usage: python3 tools/second.py <subject-slug> [...]   (only chapters whose marking is complete are batched)"""
import json, os, glob, sys, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(os.path.join(ROOT, 'second'), exist_ok=True); os.makedirs(os.path.join(ROOT, 'final'), exist_ok=True)
ip = os.path.join(ROOT, 'second', 'index.json'); index = json.load(open(ip)) if os.path.exists(ip) else []
BATCH = 40
SIT = {'real-life', 'case-passage', 'source-extract', 'experiment'}
for slug in sys.argv[1:]:
    if any(o['slug'] == slug for o in index): print(slug, 'already batched'); continue
    marks = {}
    for f in glob.glob(os.path.join(ROOT, 'marked', slug + '-*.jsonl')):
        for ln in open(f, encoding='utf8'):
            if ln.strip(): r = json.loads(ln); marks[r['id']] = r
    items = []; missing = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'parsed', slug + '-ch*.json'))):
        d = json.load(open(f, encoding='utf8'))
        for q in d['questions']:
            m = marks.get(q['id'])
            if not m: missing += 1; continue
            # second look = the first reader's "partly", plus any "no" that sits in a situation, is a case / source / A-R question, or needs more than recall
            if m['cbq'] == 'partly' or (m['cbq'] == 'no' and (m['context'] != 'none' or m['form'] in ('case-based', 'source-based', 'assertion-reason') or m['skill'] not in ('remember', 'understand'))): items.append((d, q, m))
    if missing: print(slug, 'NOT READY:', missing, 'questions are not marked yet'); continue
    sq = lambda t, n: re.sub(r'[ \t]+', ' ', re.sub(r'\n\s*\n+', '\n', t)).strip()[:n]
    for k in range(0, len(items), BATCH):
        part = items[k:k + BATCH]; bid = f"{slug}-b{k // BATCH + 1:02d}"
        body = f"SUBJECT: {part[0][0]['subject']}\nBATCH {bid}: {len(part)} borderline questions. Decide each: yes (CBQ) or no (Not CBQ).\n"
        for d, q, m in part:
            body += (f"\n########## {q['id']} | chapter {d['ch']}: {d['chapter']} | marks {q['marks']} | form {m['form']} | type {m['nature']} | first reader's mark: {m['cbq']} | skill level: {m['skill']} | set in: {m['context']}\n"
                     f"FIRST READER'S NOTE: {m['why']}\nQUESTION:\n{sq(q['question'], 1500)}\nSOLUTION (start):\n{sq(q['solution'], 700)}\n")
        open(os.path.join(ROOT, 'second', bid + '.txt'), 'w', encoding='utf8').write(body)
        index.append({'batch': bid, 'slug': slug, 'ids': [q['id'] for _, q, _ in part]})
    print(slug, len(items), 'borderline ->', (len(items) + BATCH - 1) // BATCH, 'batches')
json.dump(index, open(ip, 'w'))
