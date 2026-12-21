#!/usr/bin/env python3
"""Step 6 · voice, second half: does every recorded clip say its own words?
Transcribes the clips of a lesson (10 per request, at most 60 requests a day) and compares each with the script by sound.
This matters most after voice.py recorded several clips in one take and cut it: a wrong cut puts a sentence in the wrong clip.

usage: python3 pipeline/steps/step06_voice/check_speech.py <lesson id or folder> [--min 0.8]
Prints the clips that score under the limit and how to record them again. Exit code 1 if any clip is under the limit.
The result is kept in lessons/<subject>/<id>/video/check/speech.json (the video check reuses it)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'step10_video'))   # the transcription lives with the video check
from common import lesson_dir, load, mark
import videocheck

def main():
    a = sys.argv[1:]; lim = float(a[a.index('--min') + 1]) if '--min' in a else 0.8
    d = lesson_dir(a[0]); L = load(os.path.join(d, 'lesson.json'))
    res, note = videocheck.speech_check(d, L, False)
    bad = sorted(k for k, r in res.items() if r.get('heard') is not None and r.get('score', 1) < lim); unchecked = [k for k, r in res.items() if r.get('heard') is None]
    for k in bad: print(f'  {k:<10} {res[k]["score"]:.2f}  expected: {res[k]["expected"][:90]}\n{"":15}heard:    {str(res[k]["heard"])[:90]}')
    print(f'{L["id"]}: {len(res) - len(bad) - len(unchecked)} of {len(res)} clips say their words' + (f' · {len(bad)} do not: {",".join(bad)}' if bad else '') + (f' · not checked: {len(unchecked)} ({note})' if unchecked else ''))
    if bad: print(f'  record them again one by one: python3 pipeline/steps/step06_voice/voice.py {L["id"]} --only {",".join(bad)} --force --batch 1')
    mark(d, 'speech', 'failed' if bad else ('needs-review' if unchecked else 'done'), f'{len(bad)} wrong, {len(unchecked)} unchecked')
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
