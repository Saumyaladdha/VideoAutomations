#!/usr/bin/env python3
"""Checks one agent's marking file. usage: python3 tools/check_chunk.py <chunk-id>   -> prints PASS or the problems."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); cid = sys.argv[1]
want = next(o for o in json.load(open(os.path.join(ROOT, 'chunks', 'index.json'))) if o['chunk'] == cid)['ids']
CBQ = {'yes', 'partly', 'no'}
FORM = {'mcq', 'assertion-reason', 'fill-blank', 'true-false', 'match', 'very-short', 'short', 'long', 'case-based', 'source-based', 'map', 'other'}
NATURE = {'direct-fact', 'definition-or-statement', 'standard-derivation-or-proof', 'standard-diagram', 'formula-numerical', 'multi-step-numerical', 'conceptual-reasoning',
          'compare-or-differentiate', 'graph-or-data-interpretation', 'situation-application', 'what-if-prediction', 'identify-from-case', 'misconception-check',
          'procedure-or-format', 'source-analysis', 'opinion-or-evaluation'}
SKILL = {'remember', 'understand', 'apply', 'analyse', 'evaluate', 'create'}
CTX = {'none', 'real-life', 'experiment', 'hypothetical', 'graph', 'data-table', 'figure', 'case-passage', 'source-extract', 'map', 'accounts-data'}
KEYS = ['id', 'cbq', 'why', 'form', 'nature', 'nature2', 'skill', 'context', 'topic']
p = os.path.join(ROOT, 'marked', cid + '.jsonl'); errs = []
if not os.path.exists(p): print('FAIL: no file', p); sys.exit(1)
recs = []
for n, ln in enumerate(open(p, encoding='utf8'), 1):
    if not ln.strip(): continue
    try: recs.append(json.loads(ln))
    except Exception as e: errs.append(f'line {n}: not JSON ({e})')
ids = [r.get('id') for r in recs]
for i in want:
    if i not in ids: errs.append(f'missing {i}')
for i in ids:
    if i not in want: errs.append(f'unknown id {i}')
if len(ids) != len(set(ids)): errs.append('an id is repeated')
ok_nat = lambda v: v in NATURE or (isinstance(v, str) and v.startswith('new:') and 5 < len(v) < 40)
for r in recs:
    i = r.get('id')
    if sorted(r) != sorted(KEYS): errs.append(f'{i}: keys must be exactly {KEYS}'); continue
    if r['cbq'] not in CBQ: errs.append(f'{i}: cbq')
    if r['form'] not in FORM: errs.append(f'{i}: form "{r["form"]}"')
    if not ok_nat(r['nature']): errs.append(f'{i}: nature "{r["nature"]}"')
    if r['nature2'] != '' and not ok_nat(r['nature2']): errs.append(f'{i}: nature2 "{r["nature2"]}"')
    if r['skill'] not in SKILL: errs.append(f'{i}: skill')
    if r['context'] not in CTX: errs.append(f'{i}: context "{r["context"]}"')
    if not (isinstance(r['why'], str) and 20 <= len(r['why']) <= 260): errs.append(f'{i}: why must be one specific sentence (20 to 260 characters)')
    if not (isinstance(r['topic'], str) and 3 <= len(r['topic']) <= 70): errs.append(f'{i}: topic')
    if r['cbq'] == 'yes' and r['skill'] in ('remember',): errs.append(f'{i}: cbq yes cannot have skill remember')
import collections as _c, re as _re
_w = [r.get('why', '') for r in recs if isinstance(r.get('why'), str)]
_dup = [w for w, n in _c.Counter(_w).items() if n > 1]
if sum(_w.count(w) for w in _dup) > 3: errs.append(f'{sum(_w.count(w) for w in _dup)} records share a copied reason, e.g. "{_dup[0][:90]}". Every reason must be written for its own question and name something specific in it (a quantity, object, term, person, figure). Re-read those questions and judge each one; do not generate reasons or decisions with code, rules or templates.')
_head = _c.Counter(' '.join(_re.findall(r'[a-z]+', w.lower())[:5]) for w in _w)
_h, _n = _head.most_common(1)[0] if _head else ('', 0)
if len(_w) >= 12 and _n > max(4, len(_w) * 0.12): errs.append(f'{_n} reasons start with the same words ("{_h}…"): that is a template. Write each reason for its own question.')
if errs: print('FAIL'); print('\n'.join(errs[:40])); sys.exit(1)
from collections import Counter
print('PASS', cid, len(recs), dict(Counter(r['cbq'] for r in recs)))
