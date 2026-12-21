#!/usr/bin/env python3
"""Step 5b · compare. Makes sure a lesson is not a copy of the other lessons in the same chapter (or the whole library).
usage: python3 pipeline/steps/step05_validate/compare.py <lesson id or folder> [--all]
Same chapter (or every lesson with --all): strict, errors block. Other chapters: always compared for copied wording, as warnings.
Checks: same tell/ask pattern, asks at the same points, same ask-kind sequence, same opening or closing lines, the same hook,
repeated sentences (exact or near), the same "remember" points, the same figure. Writes lessons/<subject>/<id>/compare.json.
Errors (exit 1) block the pipeline; warnings go to the reviewer. Stock phrases (phir socho, shabash …) are not counted.
Also runs the library-wide variety check (variety.py: declared hook, opening, skeleton, exam form, ending and ask devices,
and ask-kind budgets such as the slider in at most 1 of 3 lessons) and rebuilds lessons/VARIETY.md."""
import os, re, sys, difflib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import LESSONS, lesson_dir, load, save, mark, all_lessons
import subjects
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'step03_plan'))   # variety.py lives with the planning step
import variety

STOCK = re.compile(r"^(phir socho|phir dekho|phir try karo|shabash|bilkul|wah|sahi pakda|dekha|haan, yahi|haan|bahut badhiya|bahut achhe|exam me aise likho|"
                   r"pehle khud try karo|theek hai, to chalo ise saath me dekhte hain|ye question tumne khud solve kiya)\W*$", re.I)
norm = lambda t: re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', (t or '').lower())).strip()

def sentences(L):
    out = []
    def add(where, say): out.extend((where, norm(s.get('hi'))) for s in (say or []) if norm(s.get('hi')) and not STOCK.match(norm(s.get('hi'))))
    add('intro', L.get('intro')); add('end', (L.get('end') or {}).get('say'))
    for sec in L.get('sections', []):
        for sc in sec.get('scenes', []):
            add(sc['id'], sc.get('say'))
            for o in (sc.get('ask') or {}).get('options', []): add(sc['id'] + ' feedback', o.get('say'))
    return out

def pattern(L): return ['A:' + str(sc['ask'].get('kind')) if sc.get('ask') else 'T' for sec in L.get('sections', []) for sc in sec.get('scenes', [])]

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; wide = '--all' in sys.argv
    d = lesson_dir(args[0]); L = load(os.path.join(d, 'lesson.json')); me = L['id']
    E, W, peers, nch = [], [], [], 0
    mine = sentences(L); pat = pattern(L); pos = [i for i, x in enumerate(pat) if x != 'T']; kinds = [x for x in pat if x != 'T']
    first = lambda X: norm(((X.get('intro') or [{}])[0]).get('hi')); last = lambda X: norm((((X.get('end') or {}).get('say') or [{}])[-1]).get('hi'))
    for other, od in all_lessons(subjects.slug(L.get('subject'))):      # a lesson is compared with its own subject's lessons
        f = os.path.join(od, 'lesson.json')
        if other == me: continue
        O = load(f) or {}
        same_ch = (O.get('chapter') == L.get('chapter') and O.get('class') == L.get('class'))
        strict = same_ch or wide
        # other chapters are always compared too, but only for copied wording (warnings): a batch must not sound like one template
        Eo = E if strict else W
        peers.append(other); nch += 1 if same_ch else 0; tag = f'vs {other}' + ('' if same_ch else ' (other chapter)')
        op = pattern(O); opos = [i for i, x in enumerate(op) if x != 'T']
        if strict:
            if op == pat: E.append(f'{tag}: exactly the same tell/ask pattern')
            elif opos == pos and len(pos) >= 2: E.append(f'{tag}: asks come at the same points (scenes {pos})')
            if [x for x in op if x != 'T'] == kinds and len(kinds) >= 3: W.append(f'{tag}: same sequence of ask kinds ({", ".join(kinds)})')
        if first(O) and first(O) == first(L): W.append(f'{tag}: same opening line')
        if last(O) and last(O) == last(L): W.append(f'{tag}: same closing line')
        if norm((O.get('hook') or {}).get('text')) and norm((O.get('hook') or {}).get('text')) == norm((L.get('hook') or {}).get('text')): W.append(f'{tag}: same hook on the question screen')
        theirs = [t for _, t in sentences(O)]; rep = []
        for where, t in mine:
            if len(t.split()) < 6: continue
            if t in theirs: rep.append((where, t, 1.0)); continue
            m = difflib.get_close_matches(t, theirs, n=1, cutoff=0.8)
            if m: rep.append((where, t, round(difflib.SequenceMatcher(None, t, m[0]).ratio(), 2)))
        share = len(rep) / max(1, len([1 for _, t in mine if len(t.split()) >= 6]))
        if share > 0.25: Eo.append(f'{tag}: {round(share * 100)}% of the longer sentences are (nearly) the same; rewrite them for this question')
        for where, t, r in rep[:8]: W.append(f'{tag}: {where} repeats "{t[:70]}" ({int(r * 100)}% same)')
        if set(map(norm, O.get('remember') or [])) & set(map(norm, L.get('remember') or [])): W.append(f'{tag}: a "remember" point is word for word the same')
        if any(v == w for v in (L.get('figures') or {}).values() for w in (O.get('figures') or {}).values()): Eo.append(f'{tag}: a figure is an exact copy; draw this question\'s own figure')
    vE, vW = variety.check(L, d); E += ['variety: ' + x for x in vE]; W += ['variety: ' + x for x in vW]; variety.ledger()
    out = {'lesson': me, 'chapter': L.get('chapter'), 'compared_with': peers, 'pattern': ' '.join(pat), 'errors': E, 'warnings': W}
    save(os.path.join(d, 'compare.json'), out)
    for e in E: print('ERROR  ', e)
    for w in W: print('warning', w)
    print(f'{"FAIL" if E else "PASS"} {me}: compared with {len(peers)} lesson(s) ({nch} in {L.get("chapter")}, strict; the rest for copied wording) · {len(E)} errors, {len(W)} warnings')
    mark(d, 'compare', 'failed' if E else 'done', f'{len(peers)} peers, {len(E)} errors, {len(W)} warnings')
    sys.exit(1 if E else 0)

if __name__ == '__main__': main()
