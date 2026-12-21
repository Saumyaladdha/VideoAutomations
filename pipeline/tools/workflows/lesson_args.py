#!/usr/bin/env python3
"""Prints the args for pipeline/tools/workflows/make-lessons.js for one subject: its picked lessons, each with a different hook, ending
and special interaction assigned (so lessons planned at the same moment do not all reach for the same prop).
usage: python3 pipeline/tools/workflows/lesson_args.py <subject slug>"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))
from common import DATA, load
ORDER = ['physics', 'chemistry', 'maths', 'biology', 'accountancy', 'business-studies', 'economics', 'history', 'geography', 'political-science']
HOOK = ['real-life', 'trap', 'common-mistake', 'predict', 'surprise', 'two-students', 'examiner', 'speed']
END = ['exam-tip', 'recap-trap', 'real-life-link', 'what-if-challenge', 'next-topic-link']
SPECIAL = ['catch', 'order', 'sort', 'examine', 'two', 'lightning', 'bet', 'pick', 'estimate', 'tiles']
s = sys.argv[1]; P = load(os.path.join(DATA, 'picks', s + '.json')); si = ORDER.index(s); out = []
pref = lambda n: (SPECIAL[n % 10], SPECIAL[(n + 5) % 10])
for li, q in enumerate(P['picks']):
    n = si * 3 + li; a, b = pref(n); others = [x for j in range(len(P['picks'])) if j != li for x in pref(si * 3 + j)]
    out.append({'id': q['lesson_id'], 'marks': q['marks'], 'variety':
        f'- hook (style.hook): "{HOOK[n % 8]}"\n- ending (style.ending): "{END[n % 5]}"\n- special interaction: prefer "{a}", else "{b}", whichever truly fits THIS question; the other two lessons of this subject were given {", ".join(others)} as first choices, so leave those to them unless nothing else fits. '
        'No slider unless the idea is about something that moves or changes continuously. Besides the special one, use plain mcq or tiles.'})
print(json.dumps({'slug': s, 'name': P['subject'], 'lessons': out}, ensure_ascii=False))
