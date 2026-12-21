#!/usr/bin/env python3
"""Where every lesson stands: which files exist, the validator's result, the review verdict, voice.
usage: python3 pipeline/tools/status.py [subject …]"""
import glob, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import LESSONS, load, verdict

def main():
    want = sys.argv[1:]
    for sub in sorted(os.listdir(LESSONS)):
        sd = os.path.join(LESSONS, sub)
        if not os.path.isdir(sd) or (want and sub not in want): continue
        for lid in sorted(os.listdir(sd)):
            d = os.path.join(sd, lid)
            if not os.path.exists(os.path.join(d, 'question.json')): continue
            has = lambda f: os.path.exists(os.path.join(d, f)); V = load(os.path.join(d, 'validate.json'), {}) or {}; L = load(os.path.join(d, 'lesson.json'), {}) or {}
            tests = [os.path.basename(os.path.dirname(p)) + ('✓' if (load(p, {}) or {}).get('finished') and not any((load(p, {}) or {}).get(k) for k in ('errors', 'overflow', 'hidden', 'sizeChanges', 'figure')) else '✗') for p in sorted(glob.glob(os.path.join(d, 'test', '*', 'report.json')))]
            rev = sorted(os.path.basename(p)[6:-3] for p in glob.glob(os.path.join(d, 'review', 'round-*.md'))); aud = len(glob.glob(os.path.join(d, 'audio', '*.mp4')))
            steps = ''.join(c if has(f) else '·' for c, f in (('A', 'analysis.md'), ('P', 'plan.md'), ('L', 'lesson.json'), ('B', 'index.html')))
            print(f'{sub:<18} {lid:<38} {steps}  ' + (f'validate {len(V.get("errors", []))}E {len(V.get("warnings", []))}W · {V.get("clips", "?")} clips  ' if V else ' ' * 30)
                  + f'{" ".join(tests):<40} ' + (f'reviews: {",".join(rev)}  ' if rev else '') + (f'Verdict {verdict(d)}  ' if verdict(d) else '') + (f'voice {aud}' if aud else ''))

if __name__ == '__main__': main()
