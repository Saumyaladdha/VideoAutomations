#!/usr/bin/env python3
"""Step 5 · validate. Checks lessons/<subject>/<id>/lesson.json against the schema and the lesson rules before any voice is recorded.
usage: python3 pipeline/steps/step05_validate/validate.py <lesson id or folder> [--strict]
Errors block the pipeline (exit 1). Warnings are printed and must be fixed or justified in review.md. --strict treats warnings as errors.
Writes lessons/<subject>/<id>/validate.json.

Rules version 2 (pipeline/rules/teacher-review.md, from the teachers' review): the checks C3, C6, C7, C8 and C11 live in rules2.py.
A lesson that declares "rules": 2 gets them as errors; any other lesson gets the same findings as warnings that start "rules 2:".
The list of every lesson's gaps: python3 pipeline/steps/step05_validate/rules2.py --gaps  (writes lessons/RULES2-GAPS.md)."""
import os, re, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import LESSONS, lesson_dir, load, save, clips, join, mark, all_lessons
import subjects

TYPES = {'question', 'given', 'fig', 'write', 'row', 'note', 'heading', 'sheet', 'stamp', 'mark', 'show', 'hide', 'swap', 'pulse', 'status', 'strike', 'tick', 'sheetrow',
         'copy', 'students', 'slots', 'circuit', 'prism',   # these five go with the newer asks (player/asks.js)
         'point', 'table', 'reveal', 'draw', 'timeline'}                        # blocks for every subject (player/blocks.js); a subject's own blocks are added from its blocks.js
MARKS = {'¼': .25, '½': .5, '1': 1, '1½': 1.5, '2': 2, '2½': 2.5, '3': 3, '3½': 3.5, '4': 4, '5': 5, '6': 6}

def strings(x):
    """Every text inside a board item / question part, however it is nested (table cells, journal lines, account rows…)."""
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ('type', 'at', 'id', 'ref', 'kind', 'size', 'color', 'style', 'target', 'fig', 'tone', 'mark', 'ids', 'show', 'hide', 'rows' if x.get('type') == 'reveal' else '', 'parts' if x.get('type') == 'reveal' else ''): yield from strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x: yield from strings(v)
KINDS = {'mcq', 'tiles', 'pick', 'catch', 'slider', 'two', 'examine', 'order', 'sort', 'estimate', 'circuit', 'aim', 'lightning', 'cell'}
OPT_KINDS = {'mcq', 'tiles', 'pick', 'catch', 'two'}
DEV = re.compile(r'[ऀ-ॿ]')
LATIN = re.compile(r'[A-Za-z]')
# Hindi words that have an everyday English word a Hinglish teacher would use instead (the reviewers flagged these one at a time)
SWAP = {'chhota': 'small', 'chhoti': 'small', 'chhote': 'small', 'seedha': 'straight / directly / easy', 'seedhi': 'straight / upright', 'ulta': 'inverted / flip / opposite', 'ulti': 'inverted', 'ulte': 'opposite',
        'gehra': 'deep', 'gehri': 'deep', 'aakhri': 'last', 'aakhir': 'last', 'khiskao': 'slide', 'mazedaar': 'interesting', 'jagah': 'position / place', 'guna': 'double / times', 'badhao': 'increase',
        'ghatao': 'decrease', 'badhta': 'increases', 'ghatta': 'decreases', 'mushkil': 'difficult', 'aasaan': 'easy', 'barabar': 'equal', 'satah': 'surface', 'parat': 'layer', 'sabit': 'prove', 'raasta': 'path', 'rasta': 'path'}
YEAR_HI = re.compile(r'(उन्नीस|अट्ठारह|अठारह|सत्रह|सोलह|पंद्रह|चौदह|तेरह|बारह|ग्यारह) सौ')   # a year in Hindi number words ("उन्नीस सौ इक्यानवे" for 1991)
DEV_SWAP = {'बराबर': 'इक्वल टू (equal to)', 'छोटा': 'स्मॉल', 'छोटी': 'स्मॉल', 'छोटे': 'स्मॉल', 'उल्टा': 'इनवर्टेड', 'रास्ता': 'पाथ', 'गहरा': 'डीप'}   # the voice reads dev: Hindi stand-ins there are spoken
BANNED = ['tap karo', 'tick karo', 'aaj hum padhenge', 'atak jaata', 'givens ho gaye', 'marks bachati']

def plain(t):
    """The text roughly as wide as it shows: markup removed (a matrix counts as its first row, an arrow with its top label)."""
    t = str(t)
    t = re.sub(r'\\(?:mat|det)\{([^{};]*)[^{}]*\}', lambda m: '[' + m.group(1).replace(',', ' ') + ']', t)
    t = re.sub(r'\\(?:to|eq)\{([^{}]*)\}(?:\{[^{}]*\})?', lambda m: ' →' + m.group(1)[:8] + ' ', t)
    t = re.sub(r'\\(?:vec|hat|bar|lim)\{([^{}]*)\}', r'\1', t)
    for _ in range(3): t = re.sub(r'\{([^{}/]+)/([^{}]+)\}', lambda m: max(m.group(1), m.group(2), key=len), t)
    t = re.sub(r'\*\*|__', '', t)
    return re.sub(r'[_^{}]', '', t)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; strict = '--strict' in sys.argv
    d = lesson_dir(args[0]); L = load(os.path.join(d, 'lesson.json'))
    E, W = [], []
    err = lambda where, msg: E.append(f'{where}: {msg}'); warn = lambda where, msg: W.append(f'{where}: {msg}')
    if not L: sys.exit('lesson.json is missing or not valid JSON')
    P = subjects.profile(L.get('subject')); types = TYPES | set(subjects.block_types(L.get('subject')))     # the subject's settings and its own board blocks
    never = [(re.compile(rx), what) for rx, what in (P.get('never_on_screen') or [])]
    def screen(where, text):
        """Rules for any text shown on screen: English only, and the subject's own never-write list."""
        if DEV.search(text): err(where, 'text on screen must be English (no Devanagari)')
        for rx, what in never:
            m = rx.search(text)
            if m: warn(where, f'"{m.group(0)}" on screen: {what}')

    # ---- top level
    R2 = L.get('rules') == 2                                             # written to rules version 2 (teacher-review.md): its checks are errors, and they replace the older length limits
    if 'rules' in L and L['rules'] not in (1, 2): err('lesson', '"rules" is 1 or 2 (2 = written to pipeline/rules/teacher-review.md)')
    for k in ('id', 'class', 'subject', 'chapter', 'title', 'marks', 'question', 'sections', 'intro', 'end', 'remember'):
        if k not in L: err('lesson', f'missing "{k}"')
    if L.get('id') != os.path.basename(d): err('lesson', f'id "{L.get("id")}" must equal the folder name "{os.path.basename(d)}"')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', str(L.get('id', ''))): err('lesson', 'id must be lowercase letters, digits and hyphens')
    src = L.get('source') or {}
    if src.get('year') and not src.get('board'): err('source', 'a year needs a board (never invent an exam year or source; use {"label": "Practice question"} when unknown)')
    # the source shown must come from the input (question.json), never be made up
    qj = load(os.path.join(d, 'question.json')) if os.path.exists(os.path.join(d, 'question.json')) else {}
    given = str(qj.get('source_text') or '').strip()
    label = ' '.join(str(src.get(k, '')) for k in ('label', 'board', 'year', 'paper')).strip()
    if qj and (not given or given.lower().startswith('practice')):
        if label and label.lower() not in ('practice', 'practice question'): err('source', f'the input gives no exam source, so the label must be "Practice question", not "{label}"')
    elif given and label and not any(tok in label for tok in re.findall(r'\b(?:19|20)\d\d\b', given)) and re.search(r'\b(?:19|20)\d\d\b', given):
        err('source', f'the label "{label}" must use the year given in the input ("{given}")')
    if not qj and re.search(r'cbse|pattern|sample|board', label, re.I): warn('source', f'no question.json to confirm "{label}"; if the source is unknown use "Practice question"')
    Q = L.get('question') or {}
    qtext = '\n'.join(strings({k: v for k, v in Q.items() if k != 'figure'}))        # text, source, parts, options and table cells of the question card
    segs = set(re.findall(r'\[\[([^\]|]+)\|', qtext))
    segtext = dict(re.findall(r'\[\[([^\]|]+)\|([^\]]*)\]\]', qtext))
    if not qtext.strip(): err('question', 'the question is empty')
    screen('question', qtext); screen('title', str(L.get('title') or ''))
    for r in L.get('remember') or []: screen('remember', str(r))
    if L.get('pattern') and L['pattern'] not in subjects.PATTERNS: err('lesson', f'pattern "{L["pattern"]}" is not one of the 16 (pipeline/rules/formats.md)')
    elif not L.get('pattern'): warn('lesson', 'no "pattern": name the question pattern (pipeline/rules/formats.md)')
    fmt = L.get('format') or 'numerical'
    if fmt not in P['formats']: err('lesson', f'format "{fmt}" does not exist (pipeline/rules/formats.md)')
    figs = L.get('figures') or {}
    figparts, figpicks = {}, {}
    for name, svg in figs.items():
        if 'viewBox' not in svg: err(f'figure {name}', 'the <svg> needs a viewBox')
        if re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=\s*["\']https?:', svg, re.I): err(f'figure {name}', 'no scripts, event attributes, foreignObject or outside links in a figure')
        if DEV.search(svg): err(f'figure {name}', 'figure text must be English (no Devanagari)')
        figparts[name] = set(x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()); figpicks[name] = set(re.findall(r'data-pick="([^"]+)"', svg))
    secs = L.get('sections') or []
    if not (2 if float(L.get('marks') or 0) <= 2 else 3) <= len(secs) <= 7: warn('lesson', f'{len(secs)} sections (3 to 7 expected; 2 are enough for a 1 or 2 mark question)')

    # ---- sentences
    def check_new_ask(aw, kind, a, bx, seen_all):
        """Checks for the newer ask kinds (player/asks.js). Returns the number of spoken words in their feedback."""
        words = 0; nudge = lambda w, say: (not re.search(r'phir (socho|dekho|try karo)', (say[-1].get('hi') or '').lower())) and warn(w, 'a nudge should end with "phir socho." / "phir dekho." and must not give the answer')
        if not a.get('ok_say'): err(aw, f'{kind} needs "ok_say": what Sir says when the student gets it')
        if kind == 'examine':
            cp = bx.get('copy'); lines = a.get('lines') or []
            if not cp: err(aw, 'examine needs a "copy" item (the student\'s answer) on the board of this section, before the ask')
            elif len(lines) != len(cp.get('lines') or []): err(aw, f'"lines" has {len(lines)} entries but the copy has {len(cp.get("lines") or [])} lines: one judgment per line')
            if lines and all(l.get('ok') for l in lines): err(aw, 'at least one line of the copy must be wrong, or there is nothing to find')
            for i, l in enumerate(lines):
                if 'ok' not in l: err(f'{aw} line {i}', '"ok": true or false (is this line right?)')
                if l.get('say'): words += check_say(f'{aw} line {i}', l['say']); nudge(f'{aw} line {i}', l['say'])
                elif not l.get('ok'): warn(f'{aw} line {i}', 'a wrong line should have its own "say": the nudge when the student misses it')
        elif kind == 'order':
            lines = a.get('lines') or []; sl = bx.get('slots')
            if not 3 <= len(lines) <= 5: err(aw, f'{len(lines)} lines to order (3 to 5 fit the card)')
            if not sl: err(aw, 'order needs a "slots" item (the empty exam sheet) on the board of this section, before the ask')
            elif (sl.get('n') or 4) != len(lines): err(aw, f'the slots item has {sl.get("n") or 4} rows but there are {len(lines)} lines')
            for i, l in enumerate(lines):
                if not l.get('t'): err(f'{aw} line {i}', 'missing text "t"')
                elif DEV.search(l['t']): err(f'{aw} line {i}', 'line text must be English')
                for j in l.get('needs') or []:
                    if not (isinstance(j, int) and 0 <= j < len(lines) and j != i): err(f'{aw} line {i}', f'"needs" {j} is not another line')
                if l.get('say'): words += check_say(f'{aw} line {i}', l['say']); nudge(f'{aw} line {i}', l['say'])
            if not any(l.get('say') for l in lines) and not a.get('hint'): warn(aw, 'give at least the lines students put too early a "say" (why it cannot come yet), or a "hint"')
            sh = a.get('shuffle')
            if sh is not None:
                if sorted(sh) != list(range(len(lines))): err(aw, f'"shuffle" must list each line index once (0 to {len(lines) - 1})')
                elif sh == list(range(len(lines))) or sh == list(range(len(lines)))[::-1]: err(aw, '"shuffle" shows the lines in order (or in exact reverse): the answer is given away')
        elif kind == 'sort':
            bins = a.get('bins') or ['Given', 'To find']; cards = a.get('cards') or []
            if not 2 <= len(bins) <= 3: err(aw, '2 or 3 bins')
            if not 3 <= len(cards) <= 6: err(aw, f'{len(cards)} cards (3 to 6)')
            for i, c in enumerate(cards):
                if not c.get('t'): err(f'{aw} card {i}', 'missing text "t"')
                elif DEV.search(c['t']): err(f'{aw} card {i}', 'card text must be English')
                if not (isinstance(c.get('bin'), int) and 0 <= c['bin'] < len(bins)): err(f'{aw} card {i}', f'"bin" must be 0 to {len(bins) - 1}')
                if c.get('say'): words += check_say(f'{aw} card {i}', c['say']); nudge(f'{aw} card {i}', c['say'])
            if len({c.get('bin') for c in cards}) < 2: err(aw, 'the cards must go into at least two different bins')
        elif kind == 'estimate':
            lo, hi, st, ans = a.get('min'), a.get('max'), a.get('step', 1), a.get('answer')
            if not all(isinstance(x, (int, float)) for x in (lo, hi, st, ans)) or not lo < hi or st <= 0: err(aw, 'estimate needs numbers "min" < "max", "step" > 0 and "answer"')
            elif not lo <= ans <= hi: err(aw, f'the answer {ans} is outside {lo}–{hi}')
            elif abs((ans - lo) / st - round((ans - lo) / st)) > 1e-6: err(aw, f'the answer {ans} cannot be reached in steps of {st} from {lo}')
            else:
                open_at = a['start'] if isinstance(a.get('start'), (int, float)) else lo + round((hi - lo) / 2 / st) * st
                if abs(open_at - ans) < st: err(aw, f'the slider opens at {open_at:g}, which is the answer: give a "start" away from it (for example "min")')
            if not a.get('far_say'): warn(aw, 'give "far_say": what Sir says when the guess was far off (the reason the answer is what it is)')
            else: words += check_say(aw + ' far_say', a['far_say'])
            if isinstance(ans, (int, float)):
                pat = re.compile(r'(?<![\d./])' + re.escape(f'{ans:g}') + r'(?:\.0+)?\s*' + re.escape((a.get('unit') or '').lower()))
                hit = next((where for txt, where in seen_all if pat.search(txt)), None)
                if hit: (err if not hit.startswith('board') else warn)(aw, f'the answer {ans:g} {a.get("unit") or ""} may already be visible before the guess ({hit})')
        elif kind == 'circuit':
            cz = bx.get('circuit'); goal = a.get('goal') or {}
            if not cz: err(aw, 'a circuit ask needs a "circuit" item on the board of this section, before the ask')
            elif not ('I' in goal or 'R' in goal): err(aw, '"goal": {"I": amps} or {"R": ohms}')
            else:
                import itertools
                R, V = cz.get('R') or [], cz.get('V') or 0; got = []
                for pos in itertools.product('spo', repeat=len(R)):
                    s = sum(r for r, p in zip(R, pos) if p == 's'); pr = [r for r, p in zip(R, pos) if p == 'p']; Rt = s + (1 / sum(1 / r for r in pr) if pr else 0)
                    if Rt and (abs(V / Rt - goal['I']) < .005 if 'I' in goal else abs(Rt - goal['R']) < .005): got.append(''.join(pos))
                if not got: err(aw, f'no arrangement of {R} reaches the goal {goal}')
                elif ''.join(cz.get('start') or ['s'] * len(R)) in got: err(aw, 'the circuit already meets the goal at the start')
            if not a.get('hint'): warn(aw, 'give a "hint" for a student who is stuck')
        elif kind == 'aim':
            pz = bx.get('prism'); goal = a.get('goal') or {}; rng = a.get('range') or [28, 75]
            if not pz: err(aw, 'aim needs a "prism" item on the board of this section, before the ask')
            elif 'i' not in goal: err(aw, '"goal": {"i": degrees, "tol": degrees}')
            else:
                import math
                A_, n_ = pz.get('A', 60), pz.get('n', 1.5); imin = math.degrees(math.asin(min(1, n_ * math.sin(math.radians(A_ / 2)))))
                if not rng[0] <= goal['i'] <= rng[1]: err(aw, f'goal i = {goal["i"]}° is outside the range {rng}')
                if abs(goal['i'] - imin) > goal.get('tol', 1.5): warn(aw, f'minimum deviation for A = {A_}°, n = {n_} is at i = {imin:.1f}°, not {goal["i"]}°: check the goal')
                if abs((pz.get('i') or 30) - goal['i']) <= goal.get('tol', 1.5): err(aw, 'the ray already starts at the goal')
            if not a.get('hint'): warn(aw, 'give a "hint" for a student who is stuck')
        elif kind == 'cell':
            R, K, ok = a.get('rows'), a.get('cols'), a.get('ok') or []
            if not (isinstance(R, int) and isinstance(K, int) and 1 <= R <= 5 and 1 <= K <= 5): err(aw, '"rows" and "cols": whole numbers from 1 to 5')
            elif not (len(ok) == 2 and 1 <= ok[0] <= R and 1 <= ok[1] <= K): err(aw, '"ok": [row, col] inside the grid, counted from 1')
            elif f'{ok[0]},{ok[1]}' in (a.get('fill') or {}): err(aw, 'the right cell is already filled in "fill": nothing to find')
            for i, x in enumerate(a.get('wrong') or []):
                c_ = x.get('cell') or []
                if not (len(c_) == 2 and 1 <= c_[0] <= (R or 0) and 1 <= c_[1] <= (K or 0)): err(f'{aw} wrong {i}', '"cell": [row, col] inside the grid')
                if x.get('say'): words += check_say(f'{aw} wrong {i}', x['say']); nudge(f'{aw} wrong {i}', x['say'])
            if not a.get('hint'): warn(aw, 'give a "hint" for a wrong cell that has no nudge of its own')
        elif kind == 'lightning':
            cards = a.get('cards') or []
            if not 3 <= len(cards) <= 6: err(aw, f'{len(cards)} cards (3 to 6)')
            for i, c in enumerate(cards):
                if not c.get('t'): err(f'{aw} card {i}', 'missing text "t"')
                elif DEV.search(c['t']): err(f'{aw} card {i}', 'card text must be English')
                if not isinstance(c.get('true'), bool): err(f'{aw} card {i}', '"true": true or false')
            if cards and all(c.get('true') for c in cards) or cards and not any(c.get('true') for c in cards): warn(aw, 'mix true and false statements')
        return words

    def check_say(where, say, need=True):
        if not say:
            if need: err(where, 'nothing to say')
            return 0
        words = 0
        for i, s in enumerate(say):
            w = f'{where} sentence {i}'
            for k in ('hi', 'dev', 'en'):
                t = (s.get(k) or '').strip()
                if not t: err(w, f'"{k}" is empty'); continue
                if re.search(r'[.!?।] +\S', t): err(w, f'"{k}" holds more than one sentence; give each sentence its own entry so the three languages stay in step')
            hi, dv, en = (s.get('hi') or ''), (s.get('dev') or ''), (s.get('en') or '')
            if hi and not re.search(r'[.!?]$', hi.strip()): err(w, 'hi must end with . ! or ?')
            if en and not re.search(r'[.!?]["\')]?$', en.strip()): err(w, 'en must end with . ! or ?')
            if DEV.search(hi) or DEV.search(en): err(w, 'hi and en must be in Roman script (Devanagari goes only in "dev")')
            if LATIN.search(dv): warn(w, 'dev contains Latin letters; write English words in Devanagari the way they are spoken (e.g. रेज़िस्टेंस) so the voice reads them correctly')
            if re.search(r'\d', dv): warn(w, 'dev contains digits; spell numbers as spoken (e.g. सिक्स वोल्ट)')
            low = hi.lower()
            for b in BANNED:
                if b in low: err(w, f'banned phrase "{b}" (see rules/lesson-rules.md)')
            for word in re.findall(r"[a-z']+", low):
                if word in SWAP: warn(w, f'"{word}" → say "{SWAP[word]}" (use the everyday English word in Sir\'s speech)')
            for word, eng in DEV_SWAP.items():
                if word in dv: err(w, f'dev says "{word}": the voice reads dev, so Sir would say the Hindi word. Write "{eng}"')
            # a year is said in English, as a Hinglish teacher says it (owner, 22 Dec 2026: "1991 you called in hindi is weird")
            if (YEAR_HI.search(dv) and re.search(r'\b1[1-9][0-9]{2}\b', hi)) or (re.search(r'\b20[0-9]{2}\b', hi) and 'दो हज़ार' in dv):   # only when hi has a year: 'बारह सौ' can be ₹ 1,200
                err(w, 'dev says a year in Hindi number words: the voice reads dev. Say the year in English, e.g. 1991 → नाइनटीन नाइनटी वन, 2001 → टू थाउज़ंड वन')
            words += len(hi.split())
        return words

    total_words = check_say('intro', L.get('intro')) + check_say('end', (L.get('end') or {}).get('say'))
    ids, refs, scene_ids = set(), set(), set()
    asks, flat, okpos, timed, mid = [], [], [], 0, 0
    paper_asks = set()   # scenes whose ask is the paper's own MCQ ("paper": true)
    # everything visible before an ask, across the whole lesson (board lines, slider labels/statuses, word cards)
    seen_all = [(plain(' '.join(map(str, w[1:]))).lower(), 'word card "' + str(w[0]) + '"') for w in (L.get('words') or []) if isinstance(w, (list, tuple)) and w]
    for sec in secs:
        sw = f'section {sec.get("id")}'
        if not sec.get('title'): err(sw, 'missing title')
        nfig, figname, has_q, shown_text = 0, None, False, []
        bx = {}                                                         # the newest copy / students / slots / circuit / prism item of this section
        for sc in sec.get('scenes') or []:
            w = f'scene {sc.get("id")}'
            after_ask = []                                              # lines that appear with the answer: visible only to later asks
            if not re.fullmatch(r's\d\d[a-z]?', str(sc.get('id', ''))): err(w, 'scene id must look like s01, s02, …')
            if sc.get('id') in scene_ids: err(w, 'duplicate scene id')
            scene_ids.add(sc.get('id'))
            say = sc.get('say') or []; n = len(say); a = sc.get('ask')
            sw_words = check_say(w, say); total_words += sw_words
            if sw_words > 85: warn(w, f'Sir talks for about {round(sw_words / 2.3)} s without a break; split the scene or cut words (aim for under 30 s)')
            board = sc.get('board') or []
            if n >= 2 and not a and not board: warn(w, 'Sir says several sentences and nothing is written on the board; write the key point of what he says')
            for k, it in enumerate(board):
                iw = f'{w} board[{k}]'; t = it.get('type')
                if t not in types: err(iw, f'unknown type "{t}"' + (' (this block belongs to another subject)' if t in ('journal', 'account') else '')); continue
                if t not in ('write', 'question', 'mark'):
                    for txt in strings(it): screen(iw, txt)
                at = it.get('at')
                if isinstance(at, (int, float)) and not isinstance(at, bool):
                    timed += 1; mid += 1 if abs(at - round(at)) > 1e-9 else 0
                    if at < 0 or at >= max(n, 1): err(iw, f'at {at} is outside this scene\'s {n} sentences (first sentence is 0)')
                elif at in ('ans', 'end') or (isinstance(at, str) and re.fullmatch(r'ok:\d+(\.\d+)?', at)):
                    if at != 'end' and not a: err(iw, f'at "{at}" needs an ask in the same scene')
                else: err(iw, f'bad "at": {at!r} (use a sentence number such as 1.5, "ans", "ok:1.2" or "end")')
                if it.get('id'):
                    if it['id'] in ids: err(iw, f'duplicate item id "{it["id"]}"')
                    ids.add(it['id'])
                if t in ('strike', 'tick', 'reveal') or (t == 'sheetrow' and it.get('ref')): refs.add((iw, it.get('ref')))
                if t == 'reveal' and not (it.get('rows') or it.get('parts')): err(iw, 'reveal needs "rows": the row numbers or piece names to write')
                if t == 'point':
                    if not (it.get('head') or it.get('text')): err(iw, 'a point needs "head" (its keyword heading) or "text"')
                    elif len(plain(it.get('head') or '')) > 56: warn(iw, f'point heading is {len(plain(it["head"]))} characters: keep it to the keyword (about 48)')
                    if len(plain(it.get('text') or '')) > 420: warn(iw, f'point text is {len(plain(it["text"]))} characters: split it into two points (a point holds a short paragraph, up to about 380)')
                    txt = plain(' '.join(filter(None, [it.get('head'), it.get('text'), it.get('quote')]))).lower()
                    if isinstance(at, (int, float)): shown_text.append(txt)
                    (seen_all if isinstance(at, (int, float)) else after_ask).append((txt, f'point in {w}'))
                if t == 'table':
                    cols, rows = it.get('cols') or [], [r.get('cells') if isinstance(r, dict) else r for r in it.get('rows') or []]
                    if not rows: err(iw, 'a table needs "rows"')
                    if len(cols) > 5 or any(len(r or []) > 5 for r in rows): err(iw, 'at most 5 columns fit a phone: split the table or drop a column')
                    if cols and any(len(r or []) != len(cols) for r in rows): err(iw, 'every row needs as many cells as there are columns')
                    lim = 190 if it.get('kind') == 'compare' and it.get('stack') else 64 if it.get('kind') == 'compare' else 34
                    for r in rows:
                        for c in r or []:
                            if len(plain(str(c))) > lim: warn(iw, f'cell "{plain(str(c))[:28]}…" is {len(plain(str(c)))} characters (about {lim - 4} fit)')
                if t == 'draw' and it.get('fig') not in figs: err(iw, f'figure "{it.get("fig")}" is not in "figures"')
                if t == 'fig':
                    nfig += 1; figname = it.get('fig')
                    if figname not in figs: err(iw, f'figure "{figname}" is not in "figures"')
                if t in ('show', 'hide', 'pulse', 'swap'):
                    need = (it.get('ids') or []) + (it.get('show') or []) + (it.get('hide') or [])
                    if not figname: err(iw, 'a figure part is changed before any figure is placed in this section')
                    for x in need:
                        if figname in figparts and x not in figparts[figname]: err(iw, f'part "{x}" does not exist in figure "{figname}" (no data-p="{x}")')
                if t == 'question': has_q = True
                if t in ('copy', 'students', 'slots', 'circuit', 'prism'):
                    bx[t] = it
                    for ln in (it.get('lines') or []) + [x for s in (it.get('students') or []) for x in (s.get('lines') or [])]:
                        if DEV.search(str(ln)): err(iw, 'board text must be English')
                        if len(plain(str(ln))) > 34 and t == 'students': warn(iw, f'"{plain(str(ln))[:30]}…" is long for half the board width (about 30 characters fit)')
                        if len(plain(str(ln))) > 40 and t == 'copy': warn(iw, f'"{plain(str(ln))[:30]}…" is long for one copy line (about 38 characters fit next to the mark box)')
                    if t == 'circuit' and not (it.get('V') and it.get('R')): err(iw, 'a circuit needs "V" and "R" (a list of resistances)')
                    if t == 'circuit' and len(it.get('R') or []) > 4: err(iw, 'at most 4 resistors fit')
                    if t == 'prism' and not (it.get('A') and it.get('n')): err(iw, 'a prism needs "A" (degrees) and "n"')
                    if t == 'students' and len(it.get('students') or []) != 2: err(iw, 'exactly two students')
                if t == 'mark' and it.get('target') not in segs: err(iw, f'question has no [[{it.get("target")}|…]] piece to mark')
                if t == 'mark' and not has_q: err(iw, 'a mark needs the question card in the same section')
                if t == 'mark' and it.get('style') == 'circle' and len(plain(segtext.get(it.get('target'), ''))) > 22: warn(iw, f'circling a long piece ("{segtext.get(it.get("target"))[:40]}") makes it jump to the next line; underline or highlight it instead')
                for key in ('text', 'title', 'label'):
                    v = it.get(key)
                    if isinstance(v, str):
                        if DEV.search(v): err(iw, 'board text must be English')
                        L_ = len(plain(v))
                        if t == 'write' and key == 'text':
                            # formatting: the answer must look the way a teacher writes it
                            bare = re.sub(r'\{[^{}]*\}', '', v)
                            if (P.get('screen') or {}).get('auto_fractions') is not False and re.search(r'(?<![\w.])\d+\s*/\s*\d+(?![\w.])', bare): warn(iw, f'"{plain(v)[:30]}": write a fraction as {{a/b}} so it is stacked, not a/b on one line')
                            if re.search(r'\d\s*[xX*]\s*\d', bare): warn(iw, f'"{plain(v)[:30]}": use × for multiply, not x or *')
                            if re.search(r'(?:^|[=(\s])-\d', bare) or re.search(r'\d\s-\s\d', bare): warn(iw, f'"{plain(v)[:30]}": use the minus sign −, not a hyphen')
                            if re.search(r'\d(?:cm|mm|km|kg|Hz|Ω|ohm|volt|ampere)\b', bare) or re.search(r'\d(?:m|g|s|V|A|N|J|W)\b(?![\w/])', bare): warn(iw, f'"{plain(v)[:30]}": leave a space between a number and its unit (30 cm, 6 V)')
                            if re.search(r'\^\s*2\b|\^\s*3\b', v) and '{' not in v and '^' in v and re.search(r'[a-z]\^', v) is None: pass
                            if bare.count('=') + sum(x.count('=') for x in re.findall(r'\{[^{}]*\}', v)) >= 3 and (L.get('style') or {}).get('skeleton') == 'exam-copy': warn(iw, f'"{plain(v)[:30]}": three or more "=" on one line: one operation per line')
                            if it.get('wrap'):
                                if L_ > 130: err(iw, f'wrapped line is {L_} characters; keep a sentence on the board to about 110')
                            elif L_ > 50: err(iw, f'line is {L_} characters; a board line must fit one row (max about 44). For a sentence use "wrap": true, for an answer point use a "point"')
                            elif L_ > 44: warn(iw, f'line is {L_} characters and may not fit on a small phone')
                            screen(iw, v)
                            if isinstance(at, (int, float)): shown_text.append(plain(v).lower())
                            (seen_all if isinstance(at, (int, float)) else after_ask).append((plain(v).lower(), f'board line in {w}'))
                if t == 'given' and not (it.get('given') and it.get('asked')): err(iw, 'given needs both "given" and "asked" lists')
                if t == 'sheet' and not it.get('rows'): err(iw, 'sheet needs rows [[text, marks], …]')
            if a:
                aw = f'{w} ask'; kind = a.get('kind'); asks.append((sc['id'], kind)); flat.append('A:' + str(kind))
                if a.get('paper'): paper_asks.add(sc['id'])
                if kind not in KINDS: err(aw, f'unknown kind "{kind}"')
                if kind in ((P.get('asks') or {}).get('avoid') or []): err(aw, f'a "{kind}" ask does not fit {P.get("name")} (subjects/{P.get("slug")}/profile.json → asks.avoid)')
                for txt in strings({k: v for k, v in a.items() if k in ('prompt', 'bins', 'unit')}) : screen(aw, txt)
                for o in (a.get('options') or []) + [x for x in (a.get('lines') or []) + (a.get('cards') or []) if isinstance(x, dict)]: screen(aw, str(o.get('t') or ''))
                if not a.get('prompt'): err(aw, 'missing prompt')
                elif DEV.search(a['prompt']): err(aw, 'the prompt on the card must be English')
                elif len(plain(a['prompt'])) > 70: warn(aw, 'prompt is long; keep the card to one short line')
                if n > 4: warn(aw, 'the ask must be the last sentence of a short scene: one or two set-up sentences, then the question')
                if say and not re.search(r'\?$', (say[-1].get('hi') or '').strip()): warn(aw, 'the last spoken sentence before an ask should be the question itself')
                if kind == 'slider':
                    st = a.get('states') or []
                    if len(st) < 3: err(aw, 'a slider needs at least 3 states')
                    if sum(1 for s in st if s.get('goal')) != 1: err(aw, 'exactly one slider state must be the goal')
                    if not a.get('ok_say'): err(aw, 'slider needs "ok_say" (what Sir says when the student gets there)')
                    for s in st:
                        for x in s.get('parts') or []:
                            if figname in figparts and x not in figparts[figname]: err(aw, f'slider part "{x}" is not in figure "{figname}"')
                    if not figname: err(aw, 'a slider works on a figure; place one in this section')
                elif kind in KINDS - OPT_KINDS:
                    total_words += check_new_ask(aw, kind, a, bx, seen_all)
                else:
                    if kind == 'two' and 'students' not in bx: err(aw, 'a "two" ask needs a "students" item (the two answers) on the board of this section, before the ask')
                    if a.get('bet') and kind != 'mcq': err(aw, '"bet" works on mcq asks only')
                    if a.get('sure_say'):
                        total_words += check_say(aw + ' sure_say', a['sure_say'])
                        if len(a['sure_say']) > 1: warn(aw + ' sure_say', 'keep it to one sentence: the option\'s own nudge plays right after it')
                    opts = a.get('options') or []
                    if not 2 <= len(opts) <= 4: err(aw, f'{len(opts)} options (2 to 4)')
                    oks = [i for i, o in enumerate(opts) if o.get('ok')]
                    if len(oks) != 1: err(aw, 'exactly one option must have "ok": true')
                    else: okpos.append(oks[0])
                    for i, o in enumerate(opts):
                        ow = f'{aw} option {i}'
                        if not o.get('t'): err(ow, 'missing text "t"')
                        elif DEV.search(o['t']): err(ow, 'option text must be English')
                        if not o.get('say'): err(ow, 'every option needs its own spoken line ("say"): praise + the reason for the right one, a nudge for each wrong one')
                        else:
                            total_words += check_say(ow, o['say'])
                            last = (o['say'][-1].get('hi') or '').lower()
                            if not o.get('ok') and not re.search(r'phir (socho|dekho|try karo)', last): warn(ow, 'a wrong-answer line should end with "phir socho." / "phir dekho." and must not give the answer')
                            if o.get('ok') and len(o['say']) > 4: warn(ow, 'right-answer feedback is long; one praise word + one or two sentences with the reason')
                        if kind == 'pick' and figname in figpicks and o.get('v') not in figpicks[figname]: err(ow, f'figure "{figname}" has no data-pick="{o.get("v")}"')
                        if kind == 'catch' and o.get('v') not in segs: err(ow, f'question has no [[{o.get("v")}|…]] piece')
                        if kind == 'tiles' and len(plain(o.get('t', ''))) > 9: warn(ow, 'tile text is long; tiles are for short values such as 3/2')
                    if kind == 'pick' and not figname: err(aw, 'pick needs a figure in this section')
                    if kind == 'catch' and not has_q: err(aw, 'catch needs the question card in the same section')
                    if len(oks) == 1:
                        ans = plain(opts[oks[0]].get('t', '')).lower().strip()
                        if len(ans) >= 3 and any(ans in s for s in shown_text): err(aw, f'the right answer "{opts[oks[0]]["t"]}" is already written on the board before the ask: that makes it a pointless question')
                        elif len(ans) >= 3:
                            core = ans.split('=')[-1].strip() if '=' in ans else ans   # "δ = 30°" -> "30°"; "no, r = 2 ω" -> "2 ω"
                            num = re.fullmatch(r'(\d+(?:\.\d+)?)\s*(.*)', core)
                            pat = re.compile(r'(?<![\d./])' + re.escape(num.group(1)) + r'(?:\.0+)?\s*' + re.escape(num.group(2)) if num and num.group(2) else re.escape(core))
                            hit = next((where for txt, where in seen_all if pat.search(txt)), None) if len(core) >= 2 else None
                            if hit and not hit.startswith('board'): err(aw, f'the right answer "{opts[oks[0]]["t"]}" is visible before this ask in a {hit}: word cards and slider states can be opened or seen early, so they must not contain it')
                            elif hit: warn(aw, f'the right answer "{opts[oks[0]]["t"]}" may already be visible before this ask ({hit}); make sure it does not give the answer away')
                if a.get('hint'): total_words += check_say(aw + ' hint', a['hint'])
                if a.get('ok_say'): total_words += check_say(aw + ' ok_say', a['ok_say'])
                if kind == 'slider':
                    for stt in a.get('states') or []: seen_all.append((plain(f"{stt.get('label', '')} {stt.get('status', '')}").lower(), f'slider state in {w}'))
            else: flat.append('T')
            seen_all.extend(after_ask)
        if nfig > 1: err(sw, 'at most one figure per section (it stays pinned while the lines are written under it)')
    for iw, r in refs:
        if r not in ids: err(iw, f'ref "{r}" does not match any item id')

    # ---- whole-lesson rules
    kinds = [k for _, k in asks]
    if (L.get('style') or {}).get('skeleton') != 'exam-copy' and not R2 and not 3 <= len(asks) <= 7: warn('lesson', f'{len(asks)} asks (3 to 7 expected; ask only where marks are won or lost)')
    for i in range(1, len(kinds)):
        if kinds[i] == kinds[i - 1] and kinds[i] != 'mcq': warn('lesson', f'two "{kinds[i]}" asks in a row ({asks[i - 1][0]}, {asks[i][0]}); vary the way the student answers')
    # the paper's own MCQs ("paper": true) are left out, as in the choose-one limit (rules2.py): the exam itself asks them that way,
    # and R3 keeps their card; an extra ask must never be added just to vary the kinds (R7 removes an ask that does not earn a mark)
    own = [k for s, k in asks if s not in paper_asks]
    if len(own) >= 3 and len(set(own)) == 1: err('lesson', 'every ask is the same kind; use at least two different ways to answer (the paper\'s own MCQs, "paper": true, are not counted)')
    if len(okpos) >= 3 and len(set(okpos)) == 1: err('lesson', f'the right option is always in position {okpos[0] + 1}; vary it')
    if timed and mid / timed < 0.4: warn('lesson', f'only {round(100 * mid / timed)}% of board items land mid-sentence; write things on the word Sir says them (e.g. "at": 1.6), not only at sentence starts')
    secs_est = total_words / 2.3
    exam_first = (L.get('style') or {}).get('skeleton') == 'exam-copy'
    if exam_first:
        # the main path only: what a student hears when answering right (teachers: length must follow the marks)
        main = len(' '.join(s.get('hi', '') for s in (L.get('intro') or []) + ((L.get('end') or {}).get('say') or [])).split())
        lines, given_at, first_mark_at, n, used = [], None, None, 0, set()
        F = P['formats'].get(fmt) or P['formats']['numerical']
        alt_keys = {str(p_.get('key')) for p_ in (L.get('parts') or []) if p_.get('alt')}   # an OR alternative is not on the main path: its marks replace its partner's
        for sec in secs:
            if sec.get('part') is not None and str(sec.get('part')) in alt_keys: continue
            for sc in sec.get('scenes', []):
                main += len(' '.join(s.get('hi', '') for s in sc.get('say') or []).split()); a = sc.get('ask') or {}
                okl = a.get('ok_say') or next((o.get('say') for o in a.get('options', []) if o.get('ok')), None) or []
                main += len(' '.join(s.get('hi', '') for s in okl).split())
                for it in sc.get('board') or []:
                    n += 1; used.add(it.get('type'))
                    if it.get('type') == 'given' and given_at is None: given_at = n
                    if it.get('mark') and it.get('type') != 'mark':
                        lines.append(it); first_mark_at = first_mark_at or n
                        if it.get('type') not in F['marks_on']: warn('lesson', f'marks sit on a "{it.get("type")}" item, but in a "{fmt}" answer they belong on: {", ".join(F["marks_on"])}')
                        if it.get('type') == 'write' and not it.get('wrap') and len(plain(it.get('text', ''))) > 40: warn('lesson', f'copy line "{plain(it["text"])[:30]}…" is over 40 characters: with its marks it may not fit one row')
        def mval(m):
            m = str(m).strip()
            if m in MARKS: return MARKS[m]
            try: return float(m)
            except ValueError: return sum(MARKS.get(x.strip(), 0) for x in m.split('+'))
        got = sum(mval(it['mark']) for it in lines); marks = float(L.get('marks') or 0)
        lo, hi, amin, amax = (P.get('length') or {}).get(str(int(marks)), (150, 540, 3, 7)); main_s = main / 2.3
        if R2: pass                                                      # rules 2: the table of teacher-review.md R6 decides (rules2.py, C6)
        elif main_s > hi * 1.12: err('lesson', f'the main path is about {round(main_s / 60, 1)} min of speech for {marks:g} marks; the limit is {round(hi / 60, 1)} min. Cut what the question does not ask for')
        elif not lo <= main_s <= hi: warn('lesson', f'the main path is about {round(main_s / 60, 1)} min of speech for {marks:g} marks (target {round(lo / 60, 1)} to {round(hi / 60, 1)} min)')
        if not R2 and not amin <= len(asks) <= amax: warn('lesson', f'{len(asks)} asks for {marks:g} marks (expected {amin} to {amax})')
        if F.get('given') == 'required':
            if given_at is None: err('lesson', f'a "{fmt}" answer starts its copy with a "given" item (Given and To find)')
            elif first_mark_at and given_at > first_mark_at: err('lesson', 'Given and To find must come before the first line of working')
        elif F.get('given') == 'never' and given_at is not None: warn('lesson', f'a "{fmt}" answer has no Given / To find block in the exam: drop it')
        for need in F.get('needs') or []:
            if not (set(need.split('|')) & used): err('lesson', f'a "{fmt}" answer needs a {" or ".join(need.split("|"))} block on the board')
        if not lines: err('lesson', 'nothing on the copy carries marks: give the mark-earning lines, points or table rows a "mark" ("½", "1", …)')
        elif abs(got - marks) > 1e-9: err('lesson', f'the marks on the copy add up to {got:g}, but the question carries {marks:g}')
    elif not R2 and not 150 <= secs_est <= 540: warn('lesson', f'about {round(secs_est / 60, 1)} minutes of speech (3 to 8 minutes expected)')
    if not exam_first and not any(it.get('type') in ('sheet', 'slots') for sec in secs for sc in sec.get('scenes', []) for it in sc.get('board', [])): warn('lesson', 'no exam-writing sheet ("type": "sheet", or "slots" with an order ask) near the end')
    if not 2 <= len(L.get('remember') or []) <= 3: warn('lesson', '"remember" should hold 2 or 3 short points')
    if flat and flat[0] != 'T': warn('lesson', 'the lesson should open with Sir talking, not with an ask')

    # ---- no two lessons may ask at the same points in the same ways
    sig = ' '.join(flat); pos = [i for i, x in enumerate(flat) if x != 'T']
    for other, od in all_lessons(subjects.slug(L.get('subject'))):
        if other == L.get('id'): continue
        O = load(os.path.join(od, 'lesson.json')) or {}
        if (O.get('chapter'), O.get('class')) != (L.get('chapter'), L.get('class')): continue      # the rule is per chapter
        of = [('A:' + str(sc['ask'].get('kind'))) if sc.get('ask') else 'T' for sec in O.get('sections', []) for sc in sec.get('scenes', [])]
        if not of: continue
        if ' '.join(of) == sig: err('variety', f'this lesson has exactly the same tell/ask pattern as "{other}"; lessons must not ask at the same points in the same ways')
        elif [i for i, x in enumerate(of) if x != 'T'] == pos and len(pos) >= 2: err('variety', f'the asks come at exactly the same points as in "{other}" (scenes {pos}); move, add or drop an ask so the lessons do not feel templated')
        elif [x for x in of if x != 'T'] == [x for x in flat if x != 'T'] and len(pos) >= 3: warn('variety', f'same sequence of ask kinds as "{other}" ({", ".join(kinds)}); prefer a different mix')

    # ---- visual first, hands busy (pipeline/rules/visual-first.md)
    if secs and not any(it.get('type') in ('fig', 'draw') for sc in secs[0].get('scenes', []) for it in sc.get('board', [])) and not any(it.get('type') in ('fig', 'draw') for sc in (secs[1].get('scenes', []) if len(secs) > 1 else [])[:1] for it in sc.get('board', [])):
        warn('lesson', 'no picture in the opening: show the situation as a figure within the first 10 seconds (pipeline/rules/visual-first.md)')
    for sec in secs:
        for sc in sec.get('scenes', []):
            # the longest stretch of talk with nothing new on the board (a frozen picture in the video)
            sents = [len((s.get('hi') or '').split()) / 2.3 for s in sc.get('say') or []]
            if sents:
                starts = [sum(sents[:i]) for i in range(len(sents))]; total = sum(sents)
                tms = sorted({0.0, total} | {starts[min(int(it['at']), len(sents) - 1)] + (it['at'] - int(it['at'])) * sents[min(int(it['at']), len(sents) - 1)]
                            for it in sc.get('board') or [] if isinstance(it.get('at'), (int, float)) and not isinstance(it.get('at'), bool)})
                gap = max((b - a for a, b in zip(tms, tms[1:])), default=0)
                if gap > 10 and len(tms) > 2: warn(f'scene {sc.get("id")}', f'about {round(gap)} s of talk with nothing new on the board: write, draw, mark or glow something in it (a frozen picture in the video)')
            nb = len([it for it in sc.get('board') or [] if isinstance(it.get('at'), (int, float))]); wds = sum(len((s.get('hi') or '').split()) for s in sc.get('say') or [])
            if wds / 2.3 > 20 and nb == 0 and not sc.get('ask'): warn(f'scene {sc.get("id")}', f'about {round(wds / 2.3)} s of talk with nothing new on the board: show something or let the student do something (visual-first.md)')

    # ---- parts of a long question: each part can be played alone (pipeline/rules/formats.md, "Questions with parts")
    parts = L.get('parts') or []
    if parts:
        keys = [str(p.get('key')) for p in parts]
        if len(set(keys)) != len(keys): err('parts', 'part keys repeat')
        seen_part, order = False, []
        for sec in secs:
            k = sec.get('part')
            if k is None:
                if seen_part: err(f'section {sec.get("id")}', 'a section without "part" after the parts began: only the shared opening (read, Given) may have no part')
                continue
            seen_part = True
            if str(k) not in keys: err(f'section {sec.get("id")}', f'part "{k}" is not in "parts"')
            if order and order[-1] != str(k) and str(k) in order: err(f'section {sec.get("id")}', f'the sections of part "{k}" must come together')
            order.append(str(k))
        for i, p in enumerate(parts):
            pw = f'part {p.get("key")}'; key = str(p.get('key'))
            if key not in order: err(pw, 'no section belongs to this part')
            if not p.get('label'): warn(pw, 'give a "label" as the question prints it, e.g. "(b)"')
            for t in p.get('carry') or []:
                screen(pw + ' carry', str(t))
                if len(plain(str(t))) > 44: warn(pw, f'carry line "{plain(str(t))[:30]}…" is over 44 characters')
            if p.get('carry') and not p.get('say'): warn(pw, 'a part with "carry" needs "say": Sir\'s one sentence when the part is played alone ("Part (a) se humein F mila…")')
            if p.get('say'): total_words += check_say(pw + ' say', p['say'])
            if p.get('alt') and p['alt'] not in keys: err(pw, f'"alt" names part "{p["alt"]}", which does not exist')
            # length by the part's own marks: a part played alone must not be longer than its marks allow
            if p.get('marks') and exam_first:
                words = sum(len(' '.join(s_.get('hi', '') for s_ in (sc.get('say') or []) + list((sc.get('ask') or {}).get('ok_say') or [])).split()) for sec in secs if str(sec.get('part')) == key for sc in sec.get('scenes', []))
                hi_ = ((P.get('length') or {}).get(str(int(float(p['marks'])))) or (0, 600, 0, 9))[1]
                if words / 2.3 > hi_ * 1.12: warn(pw, f'part {p.get("label")} alone is about {round(words / 2.3 / 60, 1)} min of speech for {p["marks"]} marks (limit {round(hi_ / 60, 1)} min)')
        if sum(float(p.get('marks') or 0) for p in parts if not p.get('alt')) not in (0, float(L.get('marks') or 0)): warn('parts', 'the marks of the parts (not counting OR alternatives) do not add up to the question\'s marks')
        first = [sec for sec in secs if sec.get('part') is not None]
        for p in parts:
            secs_p = [sec for sec in secs if str(sec.get('part')) == str(p.get('key'))]
            if not secs_p or not secs_p[0].get('scenes'): continue
            hi0 = (secs_p[0]['scenes'][0].get('say') or [{}])[0].get('hi', '').strip().lower()
            if p is not parts[0] and re.match(r'^(ab|to|isi|usi|phir|aur)\b', hi0) and not p.get('say'): warn(f'part {p.get("key")}', f'its first sentence ("{hi0[:40]}") leans on the part before; played alone it must stand on its own, or give the part a "say"')
    else:
        Q_ = L.get('question') or {}
        nq = max(0 if Q_.get('options') else len(Q_.get('parts') or []), len(Q_.get('subs') or []))   # an MCQ's listed items (events to order, statements) are not sub-questions
        if nq >= 2: err('parts', f'the question has {nq} parts: give the lesson "parts" and each section its "part", so a student can solve only the part they need (schema.md, pipeline/rules/formats.md "Questions with parts")')

    # ---- how "I solved it → Check your copy" marks the copy (the teachers' second review, 22 Dec 2026; rules/teacher-review.md R13)
    if L.get('rules') == 2:
        MCQA = re.compile(r'^\s*(?:[Aa]ns(?:wer)?\.?|[Cc]orrect [Oo]ption)\s*[:.]?\s*\(?([A-D])[).]')   # the same test as the player's copySteps
        def mval(m):
            t = {'¼': .25, '½': .5, '1½': 1.5, '2½': 2.5, '3½': 3.5}; m = str(m).strip()
            if m in t: return t[m]
            try: return float(m)
            except ValueError: return sum(t.get(x.strip(), 0) or float(x.strip() or 0) for x in m.split('+'))
        Q_ = L.get('question') or {}
        qp = [x if isinstance(x, str) else (x.get('text') or '') for x in list(Q_.get('parts') or []) + list(Q_.get('subs') or []) if isinstance(x, (str, dict))]
        # T4: every OR alternative is a part of its own, so the student can choose it and the check can check it
        if any(re.match(r'^\s*OR\b', t) for t in qp) and not any(p.get('alt') for p in parts):
            err('parts', 'the question has an OR: teach each alternative as its own part ("alt": "<key of the part it replaces>"), so the student can choose it in the parts menu and the copy check checks the one they wrote (teacher-review.md R13, T4)')
        # T5: the whole question, never one sub-part on its own
        if qp and re.match(r'^\s*\((ii|iii|iv|v|b|c|d|e)\)', qp[0]):
            err('question', f'the question starts at "{qp[0][:14]}": show the whole case as the bank gives it, every part (R13, T5)')
        by_part, sheet_parts = {}, set()
        for sec in secs:
            k = None if sec.get('part') is None else str(sec.get('part'))
            for sc in sec.get('scenes', []):
                for it in sc.get('board') or []:
                    if it.get('type') == 'sheet' and any(len(r) > 1 and r[1] not in (None, '') for r in it.get('rows') or []): sheet_parts.add(k)
                    if not it.get('mark') or it.get('type') == 'mark':
                        if it.get('type') == 'write': by_part.setdefault(k, []).append((it, 0))
                        continue
                    w, txt, m = f'scene {sc.get("id")} board', str(it.get('text') or ''), mval(it['mark'])
                    mcq = it.get('check') == 'mcq' or (it.get('type') == 'write' and MCQA.match(txt) and it.get('check') != 'line')
                    if mcq and m != 1: err(w, f'an MCQ answer carries {it["mark"]} marks: an MCQ or assertion–reason answer is all or nothing, 1 mark (R13, T1)')
                    if mcq and it.get('half'): err(w, '"half" on an MCQ answer: an MCQ is all or nothing (R13, T1)')
                    if isinstance(it.get('half'), str) and it.get('type') == 'write' and '=' in txt: err(w, '"half" on a formula or working line: a formula written halfway earns 0 (R13, T2)')
                    if it.get('type') == 'write' and m > 1: err(w, f'one written line carries {it["mark"]} marks: spread them over the working (formula, substitution, each step, answer), at most 1 a line (R13, T3)')
                    by_part.setdefault(k, []).append((it, m))
        pm = {str(p.get('key')): mval(p['marks']) for p in parts if p.get('marks') not in (None, '')}
        for k, items in by_part.items():
            got = sum(m for _, m in items)
            # T3: marks on the working, not only on its first and last line. A working line is a written line with "=" that is not a
            # bracketed side note "( … )" or a heading ending in ":". Three or more of them in a row, unmarked, leading to a marked written line (the answer) fail:
            # the formula, the substitution and the main step must carry their share.
            # Maths, Physics and Chemistry give step marks (an error); Accountancy and Economics mark the amounts and entries (a warning).
            # An MCQ answer is all or nothing: the working before it carries no marks of its own.
            step_marks = P.get('slug') in ('maths', 'physics', 'chemistry') or str(L.get('subject') or '').lower() in ('maths', 'mathematics', 'physics', 'chemistry')
            run = 0
            for it, m in items:
                t = str(it.get('text') or '').strip()
                if m:
                    if it.get('type') == 'write' and run >= 3 and not MCQA.match(t) and it.get('check') != 'mcq':
                        (err if step_marks else warn)(f'part {k}' if k else 'lesson', f'{run} working lines before "{plain(t)[:28]}" carry no marks: give the formula, the substitution and the main step their share (R13, T3: "marks on the whole calculation, not only the first and last step")')
                    run = 0
                elif it.get('type') == 'write' and '=' in t and not t.startswith('(') and not t.endswith(':'): run += 1   # a heading ("Field at the centre (x = 0):") is not working
            if k is not None and k in pm and k not in sheet_parts and got and abs(got - pm[k]) > 1e-9:
                err(f'part {k}', f'its marked lines add up to {got:g}, but the part has {pm[k]:g} marks (R13: the copy check counts these lines)')

    # ---- the subject's own rules (subjects/<slug>/checks.py)
    try:
        fn = subjects.checks(L.get('subject'))
        if fn: fn(L, lambda where, msg: E.append(f'{where}: {msg}'), lambda where, msg: W.append(f'{where}: {msg}'))
    except Exception as e: W.append(f'subject checks: checks.py failed ({e!r}); fix subjects/{P.get("slug")}/checks.py')

    # ---- rules version 2: what the teachers' review asks for (teacher-review.md; the checks themselves are in rules2.py)
    N2 = {}
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rules2
        F2, N2 = rules2.check(L, d)
        for c, where, msg, gate in F2:
            if R2 and gate: E.append(f'{where}: {c} {msg}')
            else: W.append(f'rules 2: {where}: {c} {msg}')
    except Exception as e: (E if R2 else W).append(f'rules 2: the checks could not run ({e!r}); fix pipeline/steps/step05_validate/rules2.py')

    out = {'lesson': L.get('id'), 'rules': 2 if R2 else 1, 'rules2': N2, 'errors': E, 'warnings': W, 'asks': asks, 'pattern': sig, 'speech_minutes': round(secs_est / 60, 1), 'clips': len(clips(L))}
    save(os.path.join(d, 'validate.json'), out)
    for e in E: print('ERROR  ', e)
    for w in W: print('warning', w)
    bad = bool(E) or (strict and bool(W))
    print(f'{"FAIL" if bad else "PASS"} {L.get("id")}: {len(E)} errors, {len(W)} warnings · pattern: {sig} · about {out["speech_minutes"]} min of speech · {out["clips"]} voice clips')
    mark(d, 'validate', 'failed' if bad else 'done', f'{len(E)} errors, {len(W)} warnings')
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
