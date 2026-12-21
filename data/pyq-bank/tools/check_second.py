#!/usr/bin/env python3
"""Checks one second-look file. usage: python3 tools/check_second.py <batch-id>"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bid = sys.argv[1]
want = next(o for o in json.load(open(os.path.join(ROOT, 'second', 'index.json'))) if o['batch'] == bid)['ids']
p = os.path.join(ROOT, 'final', bid + '.jsonl'); errs = []
if not os.path.exists(p): print('FAIL: no file', p); sys.exit(1)
recs = []
for n, ln in enumerate(open(p, encoding='utf8'), 1):
    if ln.strip():
        try: recs.append(json.loads(ln))
        except Exception as e: errs.append(f'line {n}: not JSON ({e})')
ids = [r.get('id') for r in recs]
errs += [f'missing {i}' for i in want if i not in ids] + [f'unknown id {i}' for i in ids if i not in want]
if len(ids) != len(set(ids)): errs.append('an id is repeated')
for r in recs:
    if sorted(r) != ['cbq', 'id', 'why']: errs.append(f"{r.get('id')}: keys must be exactly id, cbq, why"); continue
    if r['cbq'] not in ('yes', 'no'): errs.append(f"{r['id']}: cbq must be yes or no")
    if not (isinstance(r['why'], str) and 20 <= len(r['why']) <= 260): errs.append(f"{r['id']}: why must be one specific sentence (20 to 260 characters)")
    elif 'partly' in r['why'].lower() or 'first reader' in r['why'].lower(): errs.append(f"{r['id']}: why must not mention partly or the first reader")
import collections as _c, re as _re
_w = [r.get('why', '') for r in recs if isinstance(r.get('why'), str)]
_dup = [w for w, n in _c.Counter(_w).items() if n > 1]
if sum(_w.count(w) for w in _dup) > 3: errs.append(f'{sum(_w.count(w) for w in _dup)} records share a copied reason, e.g. "{_dup[0][:90]}". Every reason must be written for its own question and name something specific in it (a quantity, object, term, person, figure). Re-read those questions and judge each one; do not generate reasons or decisions with code, rules or templates.')
_head = _c.Counter(' '.join(_re.findall(r'[a-z]+', w.lower())[:5]) for w in _w)
_h, _n = _head.most_common(1)[0] if _head else ('', 0)
if len(_w) >= 12 and _n > max(4, len(_w) * 0.12): errs.append(f'{_n} reasons start with the same words ("{_h}…"): that is a template. Write each reason for its own question.')
if errs: print('FAIL'); print('\n'.join(errs[:40])); sys.exit(1)
print('PASS', bid, len(recs), {'yes': sum(r['cbq'] == 'yes' for r in recs), 'no': sum(r['cbq'] == 'no' for r in recs)})
