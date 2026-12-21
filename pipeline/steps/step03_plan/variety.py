#!/usr/bin/env python3
"""Variety: keeps lessons from feeling like one template. The rules are in pipeline/rules/variety.md.

usage: python3 pipeline/steps/step03_plan/variety.py            rebuild the ledger lessons/VARIETY.md (+ lessons/variety.json):
                                                       what every lesson uses, and what is least used (planners read it first)
       python3 pipeline/steps/step03_plan/variety.py <id>       check one lesson against all the others (compare.py runs this too)

Every lesson.json declares its choices: "style": {"hook", "opening", "skeleton", "exam", "ending"} and a "device" on every ask.
Errors (the lesson must change): a choice missing or not on the menu; in the SAME chapter, the same hook, opening, skeleton,
exam form or ending as another lesson (in a chapter of 6+ lessons: as one of the chapter's last 3), or the same special ask kind (pick / catch / slider) as the chapter's previous lesson;
a special ask kind in far more lessons than its budget.
Warnings (the planner must have a reason): the same choice as one of the last two lessons made; a choice or special ask
kind over its budget across the library; a device that does not suit its ask kind; the same praise opener twice in a lesson
or in most lessons; more than one bare "X = ?" prompt; the same first and last part titles as recent lessons."""
import json, os, re, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, LESSONS, lesson_dir, load, save, all_lessons
import subjects

MENU = {
  'hook': {'trap': 'one step or word decides the marks', 'common-mistake': 'most students write X: see why it is wrong', 'predict': 'guess the answer first',
           'real-life': 'a real scene the question explains', 'surprise': 'a result that sounds wrong but is right', 'two-students': 'two answers disagree: who is right?',
           'examiner': 'how the examiner splits the marks', 'speed': 'it can be done in three lines'},
  'opening': {'given-first': 'Given and To find first (the exam-first path, fixed)', 'read-and-mark': 'read the question, mark the givens', 'draw-first': 'sketch the set-up before any number', 'predict-first': 'the student guesses in the first scenes',
              'work-backwards': 'start from what is asked', 'recall-first': 'a quick recall ask of the idea', 'wrong-answer-first': 'a typical wrong solution, find the error',
              'real-scene-first': 'start from the real-life picture'},
  'skeleton': {'exam-copy': 'the board is the exam copy: given, formula, working, answer (fixed)', 'explain-then-solve': 'read, the idea, solve, write', 'predict-test': 'predict, test it, explain, solve, write', 'mistake-fix': 'a wrong answer, find the error, solve right, write',
               'backwards': 'what is asked, what we need, find it, write', 'explore-rule': 'play with the figure, spot the rule, apply it, write',
               'two-ways': 'solve one way, check another way, write', 'build-up': 'the simplest case, add one thing, the real question, write'},
  'exam': {'copy-on-board': 'marks appear on the same copy as it is written (fixed)', 'sir-dictates': 'Sir writes the exam lines with ticks', 'marks-table': 'the marks split, the student picks the missing step', 'fill-the-gap': 'the student completes a line (tiles)',
           'spot-missing-step': 'a sample answer misses a step: which one? (mcq)', 'student-orders': 'the student puts the lines in order (the "order" ask)'},
  'ending': {'recap-trap': 'remember the trap', 'real-life-link': 'where you see this around you', 'what-if-challenge': 'a variant to try yourself',
             'next-topic-link': 'where this idea comes again', 'exam-tip': 'how to present it for full marks'},
}
DEVICES = {   # device -> the ask kinds that suit it
  'next-step': ['mcq', 'tiles'], 'choose-formula': ['mcq', 'tiles'], 'compute': ['tiles', 'mcq'],
  'spot-the-slip': ['mcq', 'catch', 'examine'], 'trap-word': ['catch'], 'given-or-asked': ['catch', 'mcq', 'sort'], 'where-on-figure': ['pick'],
  'predict-then-see': ['mcq', 'pick', 'slider', 'estimate'], 'explore-by-moving': ['slider', 'aim'], 'estimate-first': ['estimate', 'slider', 'mcq', 'tiles'],
  'what-if': ['mcq', 'tiles', 'slider', 'pick', 'circuit'], 'why': ['mcq'], 'units-or-sign': ['mcq', 'tiles'], 'compare-answers': ['two', 'mcq'],
  'be-the-examiner': ['examine'], 'where-in-grid': ['cell', 'pick'], 'order-the-copy': ['order'], 'build-it': ['circuit'], 'confidence-bet': ['mcq'], 'quick-recall': ['lightning'],
}
FIXED = {('opening', 'given-first'), ('skeleton', 'exam-copy'), ('exam', 'copy-on-board')}   # exam-first lessons share these by design: never counted as a repeat
STAPLE_DEVICES = {'next-step', 'choose-formula', 'compute'}      # every numerical needs these: they may repeat
STAPLE_KINDS = {'mcq', 'tiles'}
KIND_BUDGET = {'slider': 1 / 3, 'pick': 1 / 2, 'catch': 1 / 2, 'examine': 1 / 3, 'order': 1 / 3, 'sort': 1 / 3, 'estimate': 1 / 3, 'circuit': 1 / 3,
               'aim': 1 / 3, 'two': 1 / 3, 'lightning': 1 / 3, 'bet': 1 / 3, 'cell': 1 / 3}   # share of lessons that may use the kind ('bet' = an mcq with bet: true)
STYLE_BUDGET = {'hook': 1 / 3, 'opening': 1 / 2, 'skeleton': 1 / 2, 'exam': 1 / 2, 'ending': 1 / 2}
DEVICE_BUDGET = 1 / 2

def plain(s): return re.sub(r'[{}]', '', str(s or '')).strip()
def opener(say):
    t = ((say or [{}])[0].get('hi') or '').strip(); m = re.match(r'^([^!?.]{1,22}[!])', t)
    return m[1] if m else ' '.join(t.split()[:2])

def profile(L, d):
    asks = [(sc['id'], sc['ask']) for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')]
    scenes = [sc for sec in L.get('sections', []) for sc in sec.get('scenes', [])]
    praise = []
    for sid, a in asks:
        ok = [o for o in a.get('options', []) if o.get('ok')]
        if ok and ok[0].get('say'): praise.append((sid, opener(ok[0]['say'])))
        elif a.get('ok_say'): praise.append((sid, opener(a['ok_say'])))
    q = os.path.join(d, 'question.json')
    return {'id': L['id'], 'class': L.get('class'), 'chapter': L.get('chapter'), 'topic': (L.get('topic') or '').strip().lower(), 'title': L.get('title'), 'style': L.get('style') or {},
            'asks': [(sid, a.get('kind'), a.get('device')) for sid, a in asks], 'kinds': sorted({a.get('kind') for _, a in asks} | ({'bet'} if any(a.get('bet') for _, a in asks) else set())),
            'first_ask': next((i + 1 for i, sc in enumerate(scenes) if sc.get('ask')), None), 'scenes': len(scenes),
            'parts': [s.get('title') for s in L.get('sections', [])], 'praise': praise,
            'bare_prompts': [sid for sid, a in asks if re.fullmatch(r'.{1,12}=\s*\?', plain(a.get('prompt')))],
            'made': os.path.getmtime(q) if os.path.exists(q) else os.path.getmtime(os.path.join(d, 'lesson.json'))}

def library(subject=None):
    """Every lesson's profile, oldest first; with `subject`, only that subject's lessons."""
    out = []
    for x, d in all_lessons(subjects.slug(subject) if subject else None):
        L = load(os.path.join(d, 'lesson.json'))
        if L and L.get('id'): p = profile(L, d); p['subject'] = subjects.slug(L.get('subject')); out.append(p)
    return sorted(out, key=lambda p: p['made'])

def check(L, d):
    """(errors, warnings) for one lesson against the library."""
    me = profile(L, d); E, W = [], []; lib = library(L.get('subject')); others = [p for p in lib if p['id'] != me['id']]
    st = me['style']
    for k, menu in MENU.items():
        v = st.get(k)
        if not v: E.append(f'style.{k} is missing (choose from pipeline/rules/variety.md)')
        elif v not in menu: E.append(f'style.{k} "{v}" is not on the menu: {", ".join(menu)}')
    for sid, kind, dev in me['asks']:
        if not dev: E.append(f'{sid}: the ask has no "device" (choose from pipeline/rules/variety.md)')
        elif dev not in DEVICES: E.append(f'{sid}: device "{dev}" is not on the menu')
        elif kind not in DEVICES[dev]: W.append(f'{sid}: device "{dev}" does not usually suit a {kind} ask (suits {", ".join(DEVICES[dev])})')
    same_ch = [p for p in others if p['chapter'] == me['chapter'] and p['class'] == me['class']]
    before = [p for p in others if p['made'] < me['made']]; recent = before[-2:]
    # a small chapter: different from every other lesson; a big one (5+ others): from the chapter's last 3, a warning for the rest
    near = same_ch if len(same_ch) <= 4 else [p for p in same_ch if p['made'] < me['made']][-3:]
    for p in same_ch:
        for k in MENU:
            if st.get(k) and (k, st[k]) not in FIXED and p['style'].get(k) == st.get(k): (E if p in near else W).append(f'same chapter as {p["id"]}: the same {k} ("{st[k]}")')
        sig = {dv for _, _, dv in me['asks'] if dv and dv not in STAPLE_DEVICES}; theirs = {dv for _, _, dv in p['asks'] if dv and dv not in STAPLE_DEVICES}
        if sig and sig == theirs: E.append(f'same chapter as {p["id"]}: the same special devices ({", ".join(sorted(sig))})')
        elif sig & theirs: W.append(f'same chapter as {p["id"]}: shares the device(s) {", ".join(sorted(sig & theirs))}')
    # the same topic (many past-year questions share one): never the same hook or the same special interaction
    for p in [p for p in same_ch if me['topic'] and p.get('topic') == me['topic']]:
        if st.get('hook') and p['style'].get('hook') == st['hook']: E.append(f'same topic as {p["id"]} ("{me["topic"]}"): the same hook ("{st["hook"]}")')
        both = (set(me['kinds']) & set(p['kinds'])) - STAPLE_KINDS
        if both: E.append(f'same topic as {p["id"]} ("{me["topic"]}"): both use {", ".join(sorted(both))}; give this lesson a different special interaction')
    prev_ch = [p for p in same_ch if p['made'] < me['made']][-1:]
    for p in prev_ch:
        for kd in set(me['kinds']) & set(p['kinds']) - STAPLE_KINDS:
            E.append(f'the chapter\'s previous lesson {p["id"]} also has a {kd} ask: use it in every other lesson at most')
    sig_k = set(me['kinds']) - STAPLE_KINDS
    if not sig_k: W.append('no signature interaction: every lesson should have at least one of pick, catch, slider, examine, order, sort, estimate, circuit, aim, two, lightning or a bet, where it really teaches')
    for p in recent:
        if sig_k and sig_k == set(p['kinds']) - STAPLE_KINDS: W.append(f'the same signature interactions ({", ".join(sorted(sig_k))}) as the recent lesson {p["id"]}: give this question its own')
    for p in recent:
        if p in same_ch: continue
        same = [k for k in MENU if st.get(k) and (k, st[k]) not in FIXED and p['style'].get(k) == st.get(k)]
        if same: W.append(f'same {", ".join(same)} as the recent lesson {p["id"]}')
        if st.get('skeleton') != 'exam-copy' and me['parts'][:1] == p['parts'][:1] and me['parts'][-1:] == p['parts'][-1:]:
            W.append(f'the same first and last part titles ("{me["parts"][0]}" … "{me["parts"][-1]}") as {p["id"]}: name the parts for this question')
    group = others + [me]; n = len(group)
    if n >= 3:
        for kd, b in KIND_BUDGET.items():
            share = sum(kd in p['kinds'] for p in group) / n
            if kd in me['kinds'] and share > b:
                (E if n >= 4 and share > b * 1.5 else W).append(f'{kd} asks are in {sum(kd in p["kinds"] for p in group)} of {n} lessons (budget: 1 in {round(1 / b)}): use it only where moving or tapping really teaches')
        for k, b in STYLE_BUDGET.items():
            v = st.get(k); c = sum(p['style'].get(k) == v for p in group)
            if v and (k, v) not in FIXED and c / n > b: W.append(f'{k} "{v}" is used by {c} of {n} lessons (budget: 1 in {round(1 / b)})')
        for dv in {dv for _, _, dv in me['asks'] if dv and dv not in STAPLE_DEVICES}:
            c = sum(any(x == dv for _, _, x in p['asks']) for p in group)
            if c / n > DEVICE_BUDGET: W.append(f'device "{dv}" is in {c} of {n} lessons: choose another way to make this point')
        ops = collections.Counter(o for p in others for o in {o for _, o in p['praise']})
        for o in {o for _, o in me['praise']}:
            if ops[o] + 1 > n / 2: W.append(f'praise opener "{o}" is in {ops[o] + 1} of {n} lessons: vary it')
    dup = [o for o, c in collections.Counter(o for _, o in me['praise']).items() if c > 1]
    for o in dup: W.append(f'praise opener "{o}" is used {sum(1 for _, x in me["praise"] if x == o)} times in this lesson ({", ".join(s for s, x in me["praise"] if x == o)}): vary it')
    if len(me['bare_prompts']) > 1: W.append(f'{len(me["bare_prompts"])} bare "X = ?" prompts ({", ".join(me["bare_prompts"])}): ask what is being decided ("Which law gives I?", "So R is…")')
    return E, W

def ledger():
    lib = library(); n = len(lib); C = {k: collections.Counter(p['style'].get(k) for p in lib) for k in MENU}
    dv = collections.Counter(x for p in lib for x in {x for _, _, x in p['asks'] if x}); kd = collections.Counter(k for p in lib for k in p['kinds'])
    pr = collections.Counter(o for p in lib for _, o in p['praise'])
    md = ['# Variety ledger', '', f'What every lesson uses, so the next one can be different. {n} lessons. Rebuilt by `python3 pipeline/steps/step03_plan/variety.py` (run.py and compare.py do it too). Rules: `pipeline/rules/variety.md`.', '',
          '## Use next (least used first)', '']
    for k, menu in MENU.items():
        order = sorted(menu, key=lambda v: (C[k][v], list(menu).index(v)))
        md.append(f'- **{k}:** ' + ', '.join(f'{v} ({C[k][v]})' for v in order))
    md.append('- **devices (not staples):** ' + ', '.join(f'{v} ({dv[v]})' for v in sorted([v for v in DEVICES if v not in STAPLE_DEVICES], key=lambda v: (dv[v], v))))
    md.append('- **signature ask kinds (least used first):** ' + ', '.join(f'{k} {kd[k]} of {n}' for k in sorted(KIND_BUDGET, key=lambda k: (kd[k], list(KIND_BUDGET).index(k)))) + ' · budget: slider, examine, order, sort, estimate, circuit, aim, two, lightning, bet 1 in 3 lessons; pick, catch 1 in 2')
    md += ['', '## Every lesson', '', '| Lesson | Chapter | Hook | Opening | Skeleton | Exam | Ending | Asks (kind: device) | Parts |', '|---|---|---|---|---|---|---|---|---|']
    for p in lib:
        s = p['style']
        md.append(f'| `{p["id"]}` | {p["class"]} · {p["chapter"]} | {s.get("hook", "—")} | {s.get("opening", "—")} | {s.get("skeleton", "—")} | {s.get("exam", "—")} | {s.get("ending", "—")} | '
                  + ', '.join(f'{k}: {x or "?"}' for _, k, x in p['asks']) + f' | {" → ".join(p["parts"])} |')
    md += ['', '## Phrases used most', '', '- **Praise openers:** ' + ', '.join(f'"{o}" ×{c}' for o, c in pr.most_common(8))]
    open(os.path.join(LESSONS, 'VARIETY.md'), 'w', encoding='utf8').write('\n'.join(md) + '\n')
    save(os.path.join(LESSONS, 'variety.json'), {'lessons': lib, 'counts': {k: dict(C[k]) for k in MENU} | {'devices': dict(dv), 'kinds': dict(kd), 'praise': dict(pr)}})
    return n

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args: print(f'ledger: {ledger()} lessons → lessons/VARIETY.md'); return
    d = lesson_dir(args[0]); E, W = check(load(os.path.join(d, 'lesson.json')), d); ledger()
    for e in E: print('ERROR  ', e)
    for w in W: print('warning', w)
    print(f'{"FAIL" if E else "PASS"} variety {os.path.basename(d)}: {len(E)} errors, {len(W)} warnings')
    sys.exit(1 if E else 0)

if __name__ == '__main__': main()
