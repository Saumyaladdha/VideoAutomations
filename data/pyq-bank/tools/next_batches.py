#!/usr/bin/env python3
"""Finds subjects whose first pass is complete and checked but not yet batched for the second look, batches them,
and prints the new batch ids split into groups. usage: python3 tools/next_batches.py [groups=3]"""
import json, os, subprocess, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = int(sys.argv[1]) if len(sys.argv) > 1 else 3
idx = json.load(open(os.path.join(ROOT, 'chunks', 'index.json'))); ip = os.path.join(ROOT, 'second', 'index.json')
batched = {o['slug'] for o in json.load(open(ip))} if os.path.exists(ip) else set()
by = collections.defaultdict(list)
for o in idx: by[o['slug']].append(o['chunk'])
ready = []
for slug, chunks in by.items():
    if slug in batched: continue
    bad = [c for c in chunks if not subprocess.run(['python3', os.path.join(ROOT, 'tools', 'check_chunk.py'), c], capture_output=True, text=True).stdout.startswith('PASS')]
    print(slug, 'ready' if not bad else f'waiting for {len(bad)} chunks: {bad[:6]}')
    if not bad: ready.append(slug)
if ready:
    subprocess.run(['python3', os.path.join(ROOT, 'tools', 'second.py')] + ready)
    new = [o['batch'] for o in json.load(open(ip)) if o['slug'] in ready]
    print(len(new), 'new batches')
    for g in range(G): print('GROUP', json.dumps(new[g::G]))
