#!/usr/bin/env python3
"""Voices every picked lesson that is ready, then checks the speech and rebuilds its page (steps 6 and 7 for many lessons).

usage: python3 pipeline/tools/voice_ready.py [--tested] [--batch 5] [--cap 90] [--only subject …]   (--only last)
  ready = the review says "Verdict: PASS"; with --tested, also a lesson whose rules pass and whose three screen tests pass.
  A lesson that already has every clip is only checked and rebuilt if its words changed. Stops when the day's voice quota is used up.
Reads data/picks/*.json for the lessons, in subject order. Prints one line per lesson."""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, DATA, LESSONS, load, verdict, clips

ORDER = ['physics', 'chemistry', 'maths', 'biology', 'accountancy', 'business-studies', 'economics', 'history', 'geography', 'political-science']
STEP = lambda *p: os.path.join(ROOT, 'pipeline', 'steps', *p)

def tested(d):
    V = load(os.path.join(d, 'validate.json'), {}) or {}
    reps = [load(f, {}) or {} for f in glob.glob(os.path.join(d, 'test', '*', 'report.json'))]
    return not V.get('errors') and len(reps) >= 3 and all(r.get('finished') and not any(r.get(x) for x in ('errors', 'overflow', 'hidden', 'sizeChanges')) for r in reps)

def main():
    a = sys.argv[1:]; batch = a[a.index('--batch') + 1] if '--batch' in a else '5'; cap = a[a.index('--cap') + 1] if '--cap' in a else '90'
    only = [x for x in (a[a.index('--only') + 1:] if '--only' in a else []) if not x.startswith('--')] or None
    for s in ORDER:
        if only and s not in only: continue
        P = load(os.path.join(DATA, 'picks', s + '.json'))
        if not P: continue
        for q in P['picks']:
            lid = q['lesson_id']; d = os.path.join(LESSONS, s, lid); L = load(os.path.join(d, 'lesson.json'))
            if not L: print(f'{lid:<38} not written yet'); continue
            ok = verdict(d) == 'PASS' or ('--tested' in a and tested(d))
            if not ok: print(f'{lid:<38} not ready (review {verdict(d) or "pending"})'); continue
            r = subprocess.run([sys.executable, STEP('step06_voice', 'voice.py'), lid, '--batch', batch, '--cap', cap], capture_output=True, text=True)
            tail = [l for l in r.stdout.splitlines() if 'clips have audio' in l or 'NO AUDIO' in l or 'limit' in l or 'cap' in l]
            print(f'{lid:<38} voice: ' + ' | '.join(tail)[:200], flush=True)
            if 'daily' in r.stdout and ('cap' in r.stdout or 'limit' in r.stdout) and r.returncode: print('voice quota used up for today: stopping'); return
            if '(402)' in r.stdout: print('the Gemini project has no credits left: add funds at https://aistudio.google.com/billing, then run this again'); return
            c = subprocess.run([sys.executable, STEP('step06_voice', 'check_speech.py'), lid], capture_output=True, text=True)
            print(f'{"":<38} speech: ' + (c.stdout.strip().splitlines() or ['?'])[-1][:200], flush=True)
            subprocess.run([sys.executable, STEP('step07_build', 'build.py'), lid], capture_output=True, text=True)

if __name__ == '__main__': main()
