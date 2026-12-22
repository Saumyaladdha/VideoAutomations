"""Shared helpers for the lesson pipeline (every subject).

Folders (see README.md at the root):
  data/       the question banks: data/sme-cbq (the teachers' competency-based questions), data/pyq-bank (19,468 past-year questions)
  subjects/   one folder per subject: profile.json, guide.md, playbook.md, checks.py, blocks.js/.css (what is special to it)
  pipeline/   what every subject shares: scripts/ (the steps), player/ (the lesson player), rules/, steps/
  lessons/    lessons/<subject>/<lesson id>/ : the working folder of one lesson
  output/     finished videos"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # .../physics
PIPE = os.path.join(ROOT, 'pipeline')
LESSONS = os.path.join(ROOT, 'lessons')
SUBJECTS = os.path.join(ROOT, 'subjects')
DATA = os.path.join(ROOT, 'data')
STEPS = ['intake', 'analyse', 'plan', 'write', 'validate', 'voice', 'build', 'test', 'review', 'video', 'package']

def lesson_dir(arg):
    """Accept a lesson id or a path to a lesson folder. Lessons live in lessons/<subject>/<id>/."""
    if os.path.isdir(arg): return os.path.abspath(arg)
    for sub in sorted(os.listdir(LESSONS)):
        d = os.path.join(LESSONS, sub, arg)
        if os.path.isdir(d): return os.path.abspath(d)
    sys.exit(f'no such lesson: {arg} (looked in lessons/<subject>/{arg})')

def all_lessons(subject=None):
    """Every lesson that has a lesson.json: [(id, folder)], optionally of one subject folder only."""
    out = []
    for sub in sorted(os.listdir(LESSONS)):
        sd = os.path.join(LESSONS, sub)
        if not os.path.isdir(sd) or (subject and sub != subject): continue
        for x in sorted(os.listdir(sd)):
            if os.path.isfile(os.path.join(sd, x, 'lesson.json')): out.append((x, os.path.join(sd, x)))
    return out

def load(path, default=None):
    if not os.path.exists(path): return default
    with open(path, encoding='utf8') as f: return json.load(f)

def picks(slug):
    """The questions picked for lessons of one subject: data/picks/<slug>.json (the earlier bank) followed by
    data/picks/chapters/<slug>.json (the chapter-wise bank, written by pick.py --draft). None when the subject has neither."""
    P = load(os.path.join(DATA, 'picks', slug + '.json')); C = load(os.path.join(DATA, 'picks', 'chapters', slug + '.json'))
    if not P and not C: return None
    P = dict(P or C); seen = set(); out = []
    for q in ((P.get('picks') or []) if C is None or P is not C else []) + ((C or {}).get('picks') or []):
        if q.get('lesson_id') and q['lesson_id'] not in seen: seen.add(q['lesson_id']); out.append(q)
    P['picks'] = out
    return P

def save(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf8') as f: json.dump(obj, f, ensure_ascii=False, indent=1)

def join(say, key):
    """A clip's text in one language: its sentences joined by a space."""
    return ' '.join((s.get(key) or '').strip() for s in (say or []) if (s.get(key) or '').strip())

def clips(L):
    """Every voice clip of a lesson: clip id -> list of sentences ({hi, dev, en}).
    ids: intro, end, <scene id>, <scene id>_ok, <scene id>_w<option / line / card index>, <scene id>_hint, <scene id>_far, <scene id>_sure."""
    out = {}
    if L.get('intro'): out['intro'] = L['intro']
    for sec in L.get('sections', []):
        for sc in sec.get('scenes', []):
            if sc.get('say'): out[sc['id']] = sc['say']
            a = sc.get('ask')
            if not a: continue
            for i, o in enumerate(a.get('options', [])):
                if o.get('say'): out[sc['id'] + ('_ok' if o.get('ok') else f'_w{i}')] = o['say']
            if a.get('ok_say'): out[sc['id'] + '_ok'] = a['ok_say']
            if a.get('hint'): out[sc['id'] + '_hint'] = a['hint']
            for i, x in enumerate((a.get('lines') or []) + (a.get('cards') or []) + (a.get('wrong') or [])):    # examine / order lines, sort cards: the nudge for that one
                if isinstance(x, dict) and x.get('say'): out[sc['id'] + f'_w{i}'] = x['say']
            if a.get('far_say'): out[sc['id'] + '_far'] = a['far_say']               # estimate: the guess was far off
            if a.get('sure_say'): out[sc['id'] + '_sure'] = a['sure_say']            # mcq with bet: sure, and wrong
    for p in L.get('parts') or []:                                                   # a part played alone: Sir's carry-over line
        if p.get('say'): out['p_' + str(p.get('key'))] = p['say']
    if (L.get('end') or {}).get('say'): out['end'] = L['end']['say']
    return out

COMMON_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'voice-common')

def or_runs(L):
    """Every OR alternative of a lesson as its own run (rules/teacher-review.md R13, T4): [(alt key, the parts it plays)], the parts of
    the main run with the alternative in place of its partner. The test step plays each one too (test.js --from part=…), so an OR
    part's asks, figures and end are seen on a screen like the main run's."""
    parts = L.get('parts') or []
    main = [str(p['key']) for p in parts if p.get('alt') is None]
    return [(str(p['key']), ','.join(str(p['key']) if k == str(p['alt']) else k for k in main)) for p in parts if p.get('alt') is not None]

OR_SIZES = [('360x640', True), ('1280x720', False)]      # the OR runs: the small screen with wrong answers first, and the wide screen
def or_dirs(d, L):
    """The test folders of the OR runs: test/<size>-or-<key>."""
    return [os.path.join(d, 'test', f'{size}-or-{k}') for k, _ in or_runs(L) for size, _w in OR_SIZES]

def common_clips():
    """The lines every lesson shares (the answer check, the fallback nudges): clip id -> sentences. Recorded once in pipeline/voice-common."""
    L = load(os.path.join(COMMON_DIR, 'lesson.json'), {}) or {}
    return clips(L) if L else {}

def status(d):
    return load(os.path.join(d, 'status.json'), {})

def mark(d, step, state, note=''):
    """Record a step's state in the lesson's status.json: done | failed | needs-review."""
    import datetime
    st = status(d); st[step] = {'state': state, 'at': datetime.datetime.now().isoformat(timespec='seconds'), 'note': note}
    save(os.path.join(d, 'status.json'), st)

SENT_END = re.compile(r'[.!?]["\')\]]?$')

def verdict(d):
    """The review verdict of a lesson: the LAST line of review.md that starts with "Verdict:" (PASS / FIX), or None."""
    p = os.path.join(d, 'review.md')
    if not os.path.exists(p): return None
    v = re.findall(r'^\**verdict\**\s*:\s*\**\s*(pass|fix)', open(p, encoding='utf8').read(), re.I | re.M)
    return v[-1].upper() if v else None


def video_verdict(d):
    """The video review verdict: the LAST line of review.md that starts with "Video verdict:" (PASS / FIX), or None."""
    p = os.path.join(d, 'review.md')
    if not os.path.exists(p): return None
    v = re.findall(r'^\**video verdict\**\s*:\s*\**\s*(pass|fix)', open(p, encoding='utf8').read(), re.I | re.M)
    return v[-1].upper() if v else None
