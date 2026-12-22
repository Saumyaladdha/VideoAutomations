#!/usr/bin/env python3
"""Runs the code steps of the pipeline for one or more lessons, in order, and stops a lesson at its first failure.
usage: python3 pipeline/./run.py <id> [<id> …] [--from STEP] [--to STEP] [--no-video] [--force]
Steps (code): validate → compare → voice → build → test → [review gate] → video → videocheck → [video review gate] → package
Steps 1–4 (intake, analyse, plan, write), 9 (review) and the video review of step 10 are done by Claude with the step guides in pipeline/steps/ and the agents in .claude/agents/.
The review gate: video only runs when lessons/<subject>/<id>/review.md says "Verdict: PASS".
The video review gate: package only runs when review.md also says "Video verdict: PASS" (the video-reviewer agent, after videocheck).
Prints, for every lesson, where it stopped and the next thing to do."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, lesson_dir, mark, verdict, video_verdict, load, or_runs, OR_SIZES
HERE = os.path.dirname(os.path.abspath(__file__))
# test runs under caffeinate (macOS): a test stalls if the Mac sleeps
ORDER = ['validate', 'compare', 'voice', 'build', 'test', 'review', 'video', 'videocheck', 'videoreview', 'package']
S = lambda step, f: os.path.join(HERE, 'steps', step, f)      # every step's script lives in its own numbered folder
CMD = {'validate': [sys.executable, S('step05_validate', 'validate.py')], 'compare': [sys.executable, S('step05_validate', 'compare.py')], 'voice': [sys.executable, S('step06_voice', 'voice.py')],
       'build': [sys.executable, S('step07_build', 'build.py')], 'test': (['caffeinate', '-i'] if __import__('shutil').which('caffeinate') else []) + ['node', S('step08_test', 'test.js')],
       'video': ['node', S('step10_video', 'record.js')], 'videocheck': [sys.executable, S('step10_video', 'videocheck.py')], 'package': [sys.executable, S('step11_package', 'package.py')]}
NEXT = {'validate': 'fix lesson.json (see validate.json) and rerun', 'compare': 'rewrite the repeated parts (see compare.json); the lesson must not copy others in the chapter',
        'voice': 'see the voice output (quota? key? a bad sentence?)', 'build': 'see the build error', 'test': 'open lessons/<subject>/<id>/test/*/sheet*.png and report.json, fix, rebuild, retest',
        'review': 'run step 9 (pipeline/steps/step09_review/README.md): the reviewer agents write review.md', 'video': 'see the record output',
        'videocheck': 'read lessons/<subject>/<id>/video/videocheck.md: fix the errors, record again', 'videoreview': 'run the video review (pipeline/steps/step10_video/README.md): the video-reviewer agent, then "Video verdict:" in review.md',
        'package': 'see the package output'}

def run(step, d):
    if step == 'review':
        ok = verdict(d) == 'PASS'
        mark(d, 'review', 'done' if ok else 'needs-review', '' if ok else 'review.md missing or not PASS'); return bool(ok)
    if step == 'videoreview':
        ok = video_verdict(d) == 'PASS'
        mark(d, 'videoreview', 'done' if ok else 'needs-review', '' if ok else 'no "Video verdict: PASS" in review.md'); return bool(ok)
    if step == 'test':
        for extra in ([], ['--wrong', '--size', '360x640'], ['--size', '1280x720']):
            r = subprocess.run(CMD['test'] + [d] + extra, cwd=HERE)
            if r.returncode != 0: mark(d, 'test', 'failed', ' '.join(extra) or 'default'); return False
        L = load(os.path.join(d, 'lesson.json'), {}) or {}
        for key, plan in or_runs(L):                       # every OR alternative played on a screen too (R13, T4): its asks, figures and end
            for size, wrong in OR_SIZES:
                r = subprocess.run(CMD['test'] + [d, '--from', 'part=' + plan, '--size', size] + (['--wrong'] if wrong else []) + ['--out', os.path.join(d, 'test', f'{size}-or-{key}')], cwd=HERE)
                if r.returncode != 0: mark(d, 'test', 'failed', f'OR run {key} {size}'); return False
        r = subprocess.run(['node', S('step08_test', 'copycheck.js'), d], cwd=HERE)        # "I solved it → Check your copy": how it marks (rules/teacher-review.md R13)
        if r.returncode != 0: mark(d, 'test', 'failed', 'copy check'); return False
        n = len(or_runs(L)); mark(d, 'test', 'done', '3 sizes, wrong answers once, ' + (f'{n} OR run(s) at 2 sizes, ' if n else '') + 'copy check'); return True
    return subprocess.run(CMD[step] + [d], cwd=HERE).returncode == 0

def main():
    a = sys.argv[1:]; opt = lambda n, dflt: a[a.index(n) + 1] if n in a else dflt
    ids = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] not in ('--from', '--to'))]
    lo, hi = ORDER.index(opt('--from', 'validate')), ORDER.index(opt('--to', 'package'))
    steps = [s for s in ORDER[lo:hi + 1] if not ('--no-video' in a and s in ('video', 'videocheck', 'videoreview', 'package'))]
    summary = []
    for lid in ids:
        d = lesson_dir(lid); print(f'\n=== {os.path.basename(d)}')
        if not os.path.exists(os.path.join(d, 'lesson.json')): summary.append((lid, 'write', 'no lesson.json yet: do steps 2–4 first')); continue
        stopped = None
        for s in steps:
            print(f'--- {s}')
            if not run(s, d): stopped = s; break
        if stopped: nxt = NEXT[stopped]
        elif steps and steps[-1] != 'package':
            after = ORDER[ORDER.index(steps[-1]) + 1]
            nxt = f'steps up to {steps[-1]} done; next: ' + {'review': 'step 9 review (pipeline/steps/step09_review/README.md)', 'videoreview': 'the video review (pipeline/steps/step10_video/README.md)'}.get(after, f'run.py <id> --from {after}')
        else: nxt = 'finished: see output/CATALOG.md'
        summary.append((lid, stopped or 'done', nxt.replace('<id>', os.path.basename(d))))
    print('\n=== summary')
    for lid, where, nxt in summary: print(f'{lid:40s} {"✓ done" if where == "done" else "✗ stopped at " + where:24s} {nxt}')
    sys.exit(0 if all(w == 'done' for _, w, _ in summary) else 1)

if __name__ == '__main__': main()
