#!/usr/bin/env python3
"""Which files of the review page changed since they were last uploaded, in groups small enough for one upload.

usage: python3 pipeline/tools/hub_changes.py [--dir output/all-subjects-trial] [--max-mb 55]     print the groups (JSON, one line each)
       python3 pipeline/tools/hub_changes.py --mark <group number | all>                         record a group as uploaded
The record is <dir>.uploaded.json (path -> sha1 of the file as uploaded). An upload takes at most 64 MiB, so groups stay under --max-mb."""
import hashlib, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a = sys.argv[1:]; d = os.path.join(ROOT, a[a.index('--dir') + 1] if '--dir' in a else 'output/all-subjects-trial'); mx = float(a[a.index('--max-mb') + 1]) if '--max-mb' in a else 55
rec_p = d.rstrip('/') + '.uploaded.json'; rec = json.load(open(rec_p)) if os.path.exists(rec_p) else {}
files = sorted(os.path.relpath(os.path.join(r, f), d) for r, _, fs in os.walk(d) for f in fs)
sha = {f: hashlib.sha1(open(os.path.join(d, f), 'rb').read()).hexdigest() for f in files}
todo = sorted((f for f in files if rec.get(f) != sha[f]), key=lambda f: (f != 'index.html', f.endswith('.mp4'), f))
groups, cur, size = [], [], 0
for f in todo:
    s = os.path.getsize(os.path.join(d, f)) / 1048576
    if cur and size + s > mx: groups.append(cur); cur, size = [], 0
    cur.append(f); size += s
if cur: groups.append(cur)
if '--mark' in a:
    w = a[a.index('--mark') + 1]
    for i, g in enumerate(groups, 1):
        if w == 'all' or str(i) == w:
            for f in g: rec[f] = sha[f]
    json.dump(rec, open(rec_p, 'w'), indent=0); print('recorded', w); sys.exit()
print(f'{len(todo)} changed files of {len(files)} in {len(groups)} group(s)')
for i, g in enumerate(groups, 1):
    print(f'GROUP {i} · {sum(os.path.getsize(os.path.join(d, f)) for f in g) / 1048576:.0f} MB · ' + json.dumps([{'as': f, 'path': os.path.join(d, f)} for f in g], separators=(',', ':')))
