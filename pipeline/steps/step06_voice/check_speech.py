#!/usr/bin/env python3
"""Step 6 · voice, second half: does every recorded clip say its own words, the way a teacher would say them?
Transcribes the clips of a lesson (10 per request, at most 60 requests a day; env STT_CAP raises it) and checks each clip:

  words          the whole clip against the script, by sound (a clip under --min similarity fails)
  C2 the cut     the clip lost its last or first words, or starts or ends with words of another clip. This happens when
                 several clips are recorded in one take and the take is cut one sentence late: Sir's question then plays
                 inside the praise that follows it. Teachers heard this as "audio cut", "jumped ahead" and "word fumble"
  C5 silence     a silence of 1.5 s or more inside a clip (the lesson looks stuck)
  C5 pace        under 1.8 or over 3.6 words a second

usage: python3 pipeline/steps/step06_voice/check_speech.py <lesson id or folder> [--min 0.8] [--redo]
  --min X    the least similarity of the words (default 0.8)
  --redo     transcribe every clip again, even the ones already checked
Each failure is an error: exit code 1, and the exact command that records the failing clips again, one per request.
The results are kept in lessons/<subject>/<id>/video/check/speech.json (words) and clipcheck.json (cut, silence, pace)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'step10_video'))   # the transcription lives with the video check
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import lesson_dir, load, mark
import clipcheck

def main():
    a = sys.argv[1:]; lim = float(a[a.index('--min') + 1]) if '--min' in a else 0.8
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] != '--min')]
    if len(pos) != 1: sys.exit(__doc__.split('\n\n')[1])
    d = lesson_dir(pos[0]); L = load(os.path.join(d, 'lesson.json'))
    A, note = clipcheck.audit(d, L, redo='--redo' in a)
    from common import clips
    old = sorted(k for k in A if A[k].get('stale')); A = {k: v for k, v in A.items() if not v.get('stale')}
    missing = sorted(k for k in clips(L) if k not in A and k not in old and not os.path.exists(os.path.join(d, 'audio', k + '.mp4')))
    res = load(os.path.join(d, 'video', 'check', 'speech.json'), {}) or {}
    words = sorted(k for k, r in res.items() if k in A and r.get('heard') is not None and r.get('score', 1) < lim)
    unchecked = sorted(k for k in A if not A[k]['checked'])
    cut = sorted(k for k in A if A[k]['cut']); other = sorted(k for k in A if A[k]['errors'] and not A[k]['cut'])
    for k in words:
        print(f'  ERROR {k:<10} words: similarity {res[k]["score"]:.2f}\n{"":19}expected: {res[k]["expected"][:100]}\n{"":19}heard:    {str(res[k]["heard"])[:100]}')
    for k in cut + other:
        for e in A[k]['errors']: print(f'  ERROR {k:<10} {e}')
    bad = sorted(set(words) | set(cut) | set(other)); good = len(A) - len(bad) - len([k for k in unchecked if k not in bad])
    print(f'{L["id"]}: {good} of {len(A)} clips pass' + (f' · {len(bad)} fail ({len(cut)} cut at the wrong place, {len(other)} silence or pace, {len([k for k in words if k not in cut and k not in other])} other words): {",".join(bad)}' if bad else '')
          + (f' · not transcribed: {len(unchecked)} ({note})' if unchecked else ''))
    if old or missing: print(f'  no voice for the words as they are now: {len(old)} clips recorded from an older script, {len(missing)} not recorded ({",".join((old + missing)[:12])}{"…" if len(old + missing) > 12 else ""}). Record them: python3 pipeline/steps/step06_voice/voice.py {L["id"]} --verify')
    if bad: print(f'  record them again, one clip per request, and check them: python3 pipeline/steps/step06_voice/voice.py {L["id"]} --only {",".join(bad)} --force --batch 1 --verify')
    mark(d, 'speech', 'failed' if bad else ('needs-review' if unchecked or old or missing else 'done'), f'{len(bad)} wrong ({len(cut)} cut), {len(unchecked)} unchecked, {len(old) + len(missing)} without a current recording')
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
