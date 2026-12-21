#!/usr/bin/env python3
"""Cuts parsed/<subject>-chNN.json into chunks an agent can read in one go -> chunks/<chunk-id>.txt, and lists them in chunks/index.json.
usage: python3 tools/chunk.py"""
import json, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAXQ, MAXC = 55, 85000
os.makedirs(os.path.join(ROOT, 'chunks'), exist_ok=True); os.makedirs(os.path.join(ROOT, 'marked'), exist_ok=True)
idx = json.load(open(os.path.join(ROOT, 'index.json'))); out = []
for it in idx:
    p = os.path.join(ROOT, 'parsed', f"{it['slug']}-ch{it['ch']:02d}.json")
    if not os.path.exists(p): continue
    d = json.load(open(p, encoding='utf8')); cur = []; size = 0; parts = []
    for q in d['questions']:
        blk = (f"\n########## {q['id']} | section {q['section']}: {q['section_name']} | marks {q['marks']} | {q['year'] or ''} {q['set']}\n"
               f"QUESTION:\n{q['question']}\n\nTEACHER'S SOLUTION:\n{q['solution'][:6000]}\n")
        if cur and (len(cur) >= MAXQ or size + len(blk) > MAXC): parts.append(cur); cur = []; size = 0
        cur.append((q['id'], blk)); size += len(blk)
    if cur: parts.append(cur)
    for k, part in enumerate(parts, 1):
        cid = f"{it['slug']}-ch{it['ch']:02d}-p{k}"
        open(os.path.join(ROOT, 'chunks', cid + '.txt'), 'w', encoding='utf8').write(
            f"SUBJECT: {it['subject']}\nCHAPTER {it['ch']}: {it['chapter']}\nCHUNK {cid}: {len(part)} questions, ids {part[0][0]} to {part[-1][0]}\n" + ''.join(b for _, b in part))
        out.append({'chunk': cid, 'subject': it['subject'], 'slug': it['slug'], 'ch': it['ch'], 'chapter': it['chapter'], 'ids': [i for i, _ in part]})
json.dump(out, open(os.path.join(ROOT, 'chunks', 'index.json'), 'w'), ensure_ascii=False)
from collections import Counter
c = Counter(o['subject'] for o in out); print(len(out), 'chunks', sum(len(o['ids']) for o in out), 'questions', dict(c))
