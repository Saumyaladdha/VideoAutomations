#!/usr/bin/env python3
"""Step 5 · rules version 2: the checks that came out of the teachers' review (pipeline/rules/teacher-review.md).

validate.py runs these on every lesson. A lesson that declares "rules": 2 gets them as errors; any other lesson gets the
same findings as warnings that start "rules 2:". Run alone, this file lists the gaps of every lesson:

usage: python3 pipeline/steps/step05_validate/rules2.py <lesson id or folder>     the findings of one lesson
       python3 pipeline/steps/step05_validate/rules2.py --gaps                     writes lessons/RULES2-GAPS.md for every lesson with voice
       python3 pipeline/steps/step05_validate/rules2.py --gaps --all               ... also the lessons that have no voice yet

The checks (each finding starts with its check number):
  C6  length budget     voice on the main path and the number of asks against the table for the marks; first ask within 20 s
  C11 engagement gate   no talk over 45 s between asks; praise at most 15 words / 6 s; a nudge at most 18 words / 7 s;
                        sentences of at most 16 words; at most one ask in three is choose-one; the end at most 10 s
  C3  option letters    an MCQ in the paper is answered on a card with the paper's own options ("paper": true on the ask);
                        a letter Sir speaks is a letter on screen, and he says the option's words with it
  C7  spoken steps      every number Sir says in a calculation is written on the board in that scene
  C8  exam answer       each part ends with its marked exam lines; the end card shows the model answer ("end": {"answer": true})

How time is counted: a clip that is recorded, with its words unchanged since, counts its speech (voice-meta.json, the take
without the silence added around it). Any other clip is estimated from its Hinglish words at 2.6 words a second. A limit is
broken when the estimate from the words is over it, or when the recorded time is more than 10% over it: so a lesson that
passed by its words is not failed later by a slightly slow take."""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import PIPE, LESSONS, lesson_dir, load, clips, all_lessons

# marks -> (most seconds of voice on the main path, least asks, most asks). teacher-review.md, R6
BUDGET = {1: (75, 1, 2), 2: (120, 2, 2), 3: (150, 2, 3), 4: (210, 3, 4), 5: (240, 4, 4), 6: (300, 4, 5), 8: (360, 5, 5)}
WPS = 2.6                              # words a second, for a clip that is not recorded yet
SLACK = 1.10                           # a recorded time may run this far over a limit before it counts
FIRST_ASK, STRETCH, END_S = 20, 45, 10
PRAISE_W, PRAISE_S, NUDGE_W, NUDGE_S, SENT_W = 15, 6, 18, 7, 16
CHOOSE = {'mcq', 'two', 'lightning'}   # asks answered by choosing one of a few given answers
LETTERED = {'mcq', 'two'}              # asks whose card letters its options A, B, C … by position

def budget(marks):
    """(the row of the table used, (max seconds, least asks, most asks)). Marks between two rows use the next row up."""
    m = float(marks or 0); row = next((k for k in sorted(BUDGET) if k >= m - 1e-9), max(BUDGET))
    return row, BUDGET[row]

def nwords(say): return sum(len((s.get('hi') or '').split()) for s in say or [])

def clip_times(L, d):
    """clip -> {'words', 'est' (seconds by the words), 'now' (recorded speech if the recording is current, else est), 'rec'}."""
    C = clips(L); meta = load(os.path.join(d, 'voice-meta.json'), {}) or {}; ok = {}
    try:
        sys.path.insert(0, os.path.join(PIPE, 'steps', 'step06_voice')); import voice
        ok = voice.valid_hashes(L)
    except Exception: ok = {}
    out = {}
    for k, say in C.items():
        w = nwords(say); est = w / WPS; m = meta.get(k) or {}
        rec = bool(m.get('hash')) and m.get('hash') in (ok.get(k) or ()) and os.path.exists(os.path.join(d, 'audio', k + '.mp4'))
        sp = m.get('speech') or (max(0.0, (m.get('seconds') or 0) - 0.75) if m.get('seconds') else 0)
        out[k] = {'words': w, 'est': est, 'now': sp if rec and sp else est, 'rec': bool(rec and sp)}
    return out

def over(t, lim):
    """Is a clip or a stretch over its limit? t = {'est', 'now', 'rec'}."""
    return t['est'] > lim + 1e-9 or (t['rec'] and t['now'] > lim * SLACK + 1e-9)

# ---------------------------------------------------------------- text helpers
SKIP_KEYS = {'type', 'at', 'id', 'ref', 'kind', 'size', 'color', 'style', 'target', 'fig', 'tone', 'ids', 'show', 'hide', 'device', 'v', 'say', 'ok_say', 'far_say', 'sure_say', 'hint'}
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in SKIP_KEYS: yield from strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x: yield from strings(v)

def unmark(t): return re.sub(r'\[\[[^\]|]+\|([^\]]*)\]\]', r'\1', str(t or ''))
def norm(t):
    """An option's text, for comparing the card with the paper: markup, spacing, case and punctuation do not count."""
    t = unmark(t).replace('−', '-').replace(' ', ' ').replace('’', "'").lower()
    t = re.sub(r'\\[a-z]+', '', t); t = re.sub(r'[{}_^*\s]', '', t)
    return t.strip('.;:, ')
LET = re.compile(r'^\s*\(?\s*([A-Da-d])\s*[).]\s*(.*)$', re.S)
def split_letter(t):
    """"(A) the stopping potential increases" -> ('A', 'the stopping potential increases'); no letter -> (None, text)."""
    m = LET.match(unmark(t)); return (m.group(1).upper(), m.group(2).strip()) if m else (None, unmark(t).strip())
STOP = set('the and with are not but both only for from that this than then into its has have was were will can any all per when what which who how one two'.split())
def content_words(t): return {w for w in re.findall(r'[a-z]{3,}|\d+(?:\.\d+)?', unmark(t).replace(',', '').lower()) if w not in STOP}

# ---------------------------------------------------------------- numbers Sir speaks, numbers on the board
UNITS = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
TENS = {w: (i + 2) * 10 for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())}
SCALE = {'hundred': 100, 'thousand': 1000, 'lakh': 100000, 'lakhs': 100000, 'million': 10 ** 6, 'crore': 10 ** 7, 'crores': 10 ** 7}
OPS = re.compile(r'^(plus|minus|into|times|multipl\w*|divid\w*|equals?|add|added|adding|subtract\w*|squared?|cubed?|root|power|sum|product|difference)$')
OPSYM = set('+−×÷=^')
NOT_A_QUANTITY = {'line', 'lines', 'part', 'parts', 'step', 'option', 'options', 'class', 'question', 'row', 'column', 'point', 'page', 'figure', 'fig', 'case', 'statement', 'rule',
                  'chapter', 'section', 'table', 'set', 'year', 'in', 'since', 'till', 'until', 'article', 'entry', 'note', 'paper', 'q', 'no', 'number', 'mark', 'marks', 'flag'}
def canon(v):
    """One spelling for a number: 1200000.0 -> '1200000', 5.20 -> '5.2'."""
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9: return str(int(round(v)))
        return ('%.6f' % v).rstrip('0').rstrip('.')
    return str(int(v))

def spoken_numbers(en):
    """The numbers in one English sentence, each as a set of spellings it may have on the board ("twelve lakh" -> {12, 1200000}),
    and whether the sentence is a calculation: two or more numbers, and a word or sign of working right beside a number."""
    toks = re.findall(r'\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+(?:\.\d+)?|[A-Za-z]+|[+−×÷=^]', en.replace('–', ' '))
    low = [t.lower() for t in toks]; nums = []; i = 0
    isnum = lambda j: 0 <= j < len(low) and (low[j][0].isdigit() or low[j] in UNITS or low[j] in TENS)
    isop = lambda j: 0 <= j < len(low) and (bool(OPS.match(low[j])) or low[j] in OPSYM) and any(isnum(j + k) for k in (-2, -1, 1, 2))   # "C=O" and "goes into the account" are not working
    def small(j):
        """One number below a hundred in words, from token j: (value, next token) or (None, j)."""
        if j < len(low) and low[j] in TENS:
            v = TENS[low[j]]; j += 1
            if j < len(low) and low[j] in UNITS and 0 < UNITS[low[j]] < 10: v += UNITS[low[j]]; j += 1
            return v, j
        if j < len(low) and low[j] in UNITS: return UNITS[low[j]], j + 1
        return None, j
    while i < len(low):
        t = low[i]; val = None; j = i
        if t[0].isdigit():
            raw = t.replace(',', '')
            val = float(raw) if '.' in raw else int(raw); j = i + 1
            year = '.' not in t and ',' not in t and 1700 <= val <= 2100 and (i > 0 and low[i - 1] in ('in', 'year', 'since', 'till', 'until', 'from') or (j < len(low) and low[j] in ('ad', 'bc', 'bce', 'ce')))
            if year: i = j; continue
        elif t in UNITS or t in TENS:
            if t == 'one' and not (isop(i - 1) or isop(i + 1) or isnum(i - 1) or isnum(i + 1)): i += 1; continue     # "this one", "one photon"
            val, j = small(i)
            if j < len(low) and low[j] == 'hundred':                                     # "seven hundred fifty"
                val *= 100; j += 1
                if j < len(low) and low[j] == 'and': j += 1
                more, j2 = small(j)
                if more is not None: val += more; j = j2
        if val is None: i += 1; continue
        alts = {canon(val)}
        if j < len(low) and low[j] in SCALE and low[j] != 'hundred': alts.add(canon(int(round(val * SCALE[low[j]])))); j += 1
        before = low[i - 1] if i else ''; after = low[j] if j < len(low) else ''
        if before in NOT_A_QUANTITY or after in ('mark', 'marks', 'st', 'nd', 'rd', 'th'): i = j; continue
        nums.append(alts); i = j
    calc = len(nums) >= 2 and any(isop(k) for k in range(len(low)))
    return nums, calc

def board_numbers(text):
    """Every number written in a piece of board text, in every reading: with and without the thousands commas."""
    t = unmark(text).replace('−', '-').replace(' ', ' ')
    out = set()
    for a, b in (('½', ' 0.5 1 2 '), ('¼', ' 0.25 1 4 '), ('¾', ' 0.75 3 4 '), ('⅓', ' 1 3 '), ('⅔', ' 2 3 ')): t = t.replace(a, b)
    for m in re.findall(r'\d{1,3}(?:,\d{2,3})+(?:\.\d+)?', t): out.add(canon(float(m.replace(',', '')) if '.' in m else int(m.replace(',', ''))))
    for m in re.findall(r'\d+(?:\.\d+)?', t): out.add(canon(float(m) if '.' in m else int(m)))
    for m in re.findall(r'[A-Za-z]+', t):                                                # a number written in words on the board ("twelve lakh")
        if m.lower() in UNITS: out.add(canon(UNITS[m.lower()]))
        if m.lower() in TENS: out.add(canon(TENS[m.lower()]))
    return out

def svg_text(svg): return ' '.join(re.sub(r'<[^>]+>', ' ', m) for m in re.findall(r'<text\b[^>]*>(.*?)</text>', svg or '', re.S))

# ---------------------------------------------------------------- the checks
def check(L, d):
    """Returns (findings, numbers). A finding is (check, where, message, gate): gate True = an error in a rules-2 lesson,
    False = a warning in every lesson."""
    F = []; add = lambda c, where, msg, gate=True: F.append((c, where, msg, gate))
    T = clip_times(L, d); zero = {'words': 0, 'est': 0.0, 'now': 0.0, 'rec': False}
    t_of = lambda k: T.get(k, zero)
    plus = lambda a, b: {'words': a['words'] + b['words'], 'est': a['est'] + b['est'], 'now': a['now'] + b['now'], 'rec': a['rec'] or b['rec']}
    secs = L.get('sections') or []; parts = L.get('parts') or []
    alt = {str(p.get('key')) for p in parts if p.get('alt')}                             # an OR alternative: the student does one of the two
    main = [(sec, sc) for sec in secs if str(sec.get('part')) not in alt for sc in sec.get('scenes') or []]
    marks = float(L.get('marks') or 0); row, (max_s, a_lo, a_hi) = budget(marks)
    sec_s = lambda t: f'{round(t["now"])} s' + ('' if t['rec'] and abs(t['now'] - t['est']) < 0.5 else f' ({round(t["est"])} s by its words)' if t['rec'] else ' by its words')

    # ---- C6 length, C11 stretches
    total = dict(t_of('intro')); stretch = dict(total); frm = 'intro'; first = None; stretches = []; asks = []
    for sec, sc in main:
        total = plus(total, t_of(sc['id'])); stretch = plus(stretch, t_of(sc['id']))
        if sc.get('ask'):
            asks.append((sc['id'], sc['ask'].get('kind')))
            if first is None: first = dict(total)
            stretches.append((stretch, frm, sc['id'])); ok = t_of(sc['id'] + '_ok'); total = plus(total, ok); stretch = dict(ok); frm = sc['id'] + '_ok'
    total = plus(total, t_of('end')); stretch = plus(stretch, t_of('end')); stretches.append((stretch, frm, 'end'))
    orn = ' (the OR alternative is not counted)' if alt else ''
    if over(total, max_s):
        cut = max(total['est'] - max_s, total['now'] - max_s if total['rec'] else 0)
        add('C6', 'lesson', f'the main path is {sec_s(total)} of voice for {marks:g} mark{'' if marks == 1 else 's'}; the limit is {max_s} s (R6). Cut about {math.ceil(cut)} s{orn}')
    if not a_lo <= len(asks) <= a_hi:
        # too many asks is the teachers' complaint, so it stops the lesson; fewer than the table is allowed when the missing asks would fail the outsider test (R7), so it is only reported
        add('C6', 'lesson', f'{len(asks)} asks for {marks:g} mark{'' if marks == 1 else 's'}; the table allows {a_lo if a_lo == a_hi else f"{a_lo} or {a_hi}"} (R6){orn}: ' + ', '.join(f'{s} {k}' for s, k in asks) + ('' if len(asks) > a_hi else '. Fewer is allowed only when any further ask would fail the outsider test (R7)'), len(asks) > a_hi or not asks)
    if first is None: add('C6', 'lesson', 'the lesson has no ask')
    elif over(first, FIRST_ASK): add('C6', f'scene {asks[0][0]}', f'the first ask comes after {sec_s(first)} of Sir talking; the limit is {FIRST_ASK} s (R7). Shorten the intro and the scenes before it, or move an ask forward')
    longest = max(stretches, key=lambda x: x[0]['now'])
    for st, a, b in stretches:
        if over(st, STRETCH): add('C11', f'{a} → {b}', f'Sir talks for {sec_s(st)} without an ask; the limit is {STRETCH} s (R7)')

    # ---- C11 praise, nudges, sentences, end, choose-one
    C = clips(L); long_praise, long_nudge, long_sent = [], [], []
    for k, say in C.items():
        t = t_of(k)
        if k.endswith('_ok') and (t['words'] > PRAISE_W or (t['rec'] and t['now'] > PRAISE_S * SLACK)): long_praise.append(f'{k} {t["words"]} words' + (f', {t["now"]:.1f} s' if t['rec'] else ''))
        if re.search(r'_(w\d+|far|sure)$', k) and (t['words'] > NUDGE_W or (t['rec'] and t['now'] > NUDGE_S * SLACK)): long_nudge.append(f'{k} {t["words"]} words' + (f', {t["now"]:.1f} s' if t['rec'] else ''))
        for i, s in enumerate(say or []):
            n = len((s.get('hi') or '').split())
            if n > SENT_W: long_sent.append(f'{k}[{i}] {n}')
    if long_praise: add('C11', 'praise', f'the line after a right answer is one word of praise and the reason, at most {PRAISE_W} words / {PRAISE_S} s (R8). Too long ({len(long_praise)}): ' + '; '.join(long_praise) + '. Move the working it writes into the next scene')
    if long_nudge: add('C11', 'nudges', f'a wrong-answer nudge is at most {NUDGE_W} words / {NUDGE_S} s (R8). Too long ({len(long_nudge)}): ' + '; '.join(long_nudge))
    if long_sent: add('C11', 'sentences', f'a spoken sentence has at most {SENT_W} words (R8). Too long ({len(long_sent)}), as clip[sentence] words: ' + ', '.join(long_sent))
    te = t_of('end')
    if over(te, END_S): add('C11', 'end', f'the end is {sec_s(te)} ({te["words"]} words); the limit is {END_S} s, about {round(END_S * WPS)} words: the one trap to remember (R8)')
    # the paper's own MCQ ("paper": true) is not counted: there the exam itself asks the student to choose, and R3 requires the card
    is_paper = {sc['id'] for sec, sc in main if (sc.get('ask') or {}).get('paper')}
    choose = [(s, k) for s, k in asks if k in CHOOSE and s not in is_paper]; allowed = math.ceil(len(asks) / 3) if asks else 0
    if len(choose) > allowed:
        add('C11', 'asks', f'{len(choose)} of {len(asks)} asks are choose-one ({", ".join(f"{s} {k}" for s, k in choose)}); at most {allowed} may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead')
    for sec in secs:
        for sc in sec.get('scenes') or []:
            a = sc.get('ask') or {}
            # the outsider test (R7), the part a script can see: the question put to the student is only the arithmetic Sir has set up
            if a and not a.get('paper'):
                ens = [x.get('en') or '' for x in sc.get('say') or []]; asked = (str(a.get('q') or '') + ' ' + (ens[-1] if ens else '')).lower()
                if re.search(r'\b(now |then |just )?(divide|multiply|add|subtract)\b[^.?]{0,40}\bby \d|\b(divide|multiply) by\b|\bwhat is \d+(\.\d+)? ?(plus|minus|times|into|by|divided by|[+−×÷/*-]) ?\d', asked):
                    add('C11', f'scene {sc["id"]}', 'the ask is only arithmetic Sir has already set up ("' + asked.strip()[:70] + '…"): a person who never studied the chapter can answer it (the outsider test, R7). Ask for the step that needs the chapter: the formula, where each term goes, the sign, the result of the whole calculation with real-mistake options')
            if a.get('kind') == 'estimate' and (a.get('close') == 0): add('C11', f'scene {sc["id"]}', 'an estimate that must be exactly right ("close": 0) is a guess at a plain fact: a fact cannot be reasoned out by guessing (R7). Use the figure or the question\'s words', False)

    # ---- C3 the paper's options and the letters Sir speaks
    Q = L.get('question') or {}
    def lettered(opts):
        out = [split_letter(o) for o in opts or [] if isinstance(o, str)]
        return out if out and all(l for l, _ in out) else []
    paper = {}                                                                           # scope (None = the whole question, or a part key) -> [(letter, text)]
    whole = lettered(Q.get('options'))
    if whole: paper[None] = whole
    subs = [s for s in (Q.get('subs') or []) + (Q.get('parts') or []) if isinstance(s, dict) and s.get('options')]
    for i, s in enumerate(subs):
        opts = lettered(s.get('options'))
        if not opts: continue
        head = unmark(s.get('text') or '').strip().lower()
        key = next((str(p.get('key')) for p in parts if p.get('label') and head.startswith(str(p['label']).strip().lower())), None)
        if key is None:
            all_subs = (Q.get('subs') or []) + [x for x in (Q.get('parts') or []) if isinstance(x, dict)]; idx = all_subs.index(s)
            key = str(parts[idx].get('key')) if idx < len(parts) else None
        if key is not None: paper[key] = opts
    label = lambda key: 'the question' if key is None else next((str(p.get('label') or key) for p in parts if str(p.get('key')) == key), f'part {key}')
    def scope_of(sec):
        """Whose options a section's scenes talk about: its part's, else the whole question's, else '-' (the paper gives none)."""
        k = sec.get('part')
        if k is not None and str(k) in paper: return str(k)
        return None if None in paper else '-'
    shown, listed = {}, {}                                                               # scope -> the scenes whose ask is the paper's MCQ / whose ask is any mcq
    for sec in secs:
        sc_scope = scope_of(sec); last_card = None
        for sc in sec.get('scenes') or []:
            a = sc.get('ask') or {}; w = f'scene {sc.get("id")}'
            card = [unmark(o.get('t') or '') for o in a.get('options') or []] if a.get('kind') in LETTERED else None
            if a.get('kind') == 'mcq' and sc_scope != '-': listed.setdefault(sc_scope, []).append(sc['id'])
            if a.get('paper'):
                if a.get('kind') != 'mcq': add('C3', w + ' ask', '"paper": true goes on an mcq ask only (the card that shows the paper\'s own options)')
                elif sc_scope == '-': add('C3', w + ' ask', '"paper": true, but the question (or this section\'s part) has no lettered options in "question"')
                else:
                    shown.setdefault(sc_scope, []).append(sc['id']); P = paper[sc_scope]
                    if len(card) != len(P): add('C3', w + ' ask', f'the card has {len(card)} options, {label(sc_scope)} has {len(P)} in the paper: show the paper\'s own options, all of them, in the paper\'s order (R3)')
                    else:
                        for i, (o, (lt, txt)) in enumerate(zip(card, P)):
                            ol, ot = split_letter(o)
                            if norm(ot) != norm(txt) or (ol and ol != lt):
                                add('C3', w + f' ask option {i}', f'the card\'s option {chr(65 + i)} is "{o[:48]}", the paper\'s ({lt}) is "{txt[:48]}": same words, same order (R3)'); break
            # the letters Sir speaks in this scene
            lines = [(sc['id'], sc.get('say') or [])]
            for i, o in enumerate(a.get('options') or []): lines.append((sc['id'] + ('_ok' if o.get('ok') else f'_w{i}'), o.get('say') or []))
            for k in ('ok_say', 'hint', 'far_say', 'sure_say'): lines.append((sc['id'] + {'ok_say': '_ok', 'hint': '_hint', 'far_say': '_far', 'sure_say': '_sure'}[k], a.get(k) or []))
            for i, x in enumerate((a.get('lines') or []) + (a.get('cards') or []) + (a.get('wrong') or [])):
                if isinstance(x, dict): lines.append((sc['id'] + f'_w{i}', x.get('say') or []))
            here = card if card is not None else last_card
            for clip, say in lines:
                for si, s in enumerate(say):
                    en = s.get('en') or ''
                    latin = {m.upper() for m in re.findall(r'\boptions?\s*\(?\s*([A-D])\s*\)?(?![A-Za-z])', (s.get('hi') or '') + ' . ' + en)}
                    dev = {{'ए': 'A', 'बी': 'B', 'सी': 'C', 'डी': 'D'}[m] for m in re.findall(r'ऑप्शन\s*(ए|बी|सी|डी)(?![ऀ-ॿ])', s.get('dev') or '')}
                    if latin and dev and latin != dev: add('C3', f'{clip}[{si}]', f'the written words say option {"/".join(sorted(latin))} but the voice text (dev) says option {"/".join(sorted(dev))}')
                    for X in sorted(latin | dev):
                        where = f'{clip}[{si}]'
                        if sc_scope != '-':
                            P = dict(paper[sc_scope])
                            if X not in P: add('C3', where, f'Sir says option {X}, but {label(sc_scope)} has no option {X} in the paper'); continue
                            if card is not None and not a.get('paper'):
                                cx = card[ord(X) - 65] if ord(X) - 65 < len(card) else None
                                add('C3', where, f'Sir says option {X} (the paper\'s letter: "{P[X][:40]}"), but the card in this scene letters its own options: ' + (f'its option {X} is "{cx[:40]}"' if cx else f'it has no option {X}') + '. Show the paper\'s own options on the card ("paper": true) (R3)'); continue
                            texts = P
                        else:
                            if here is None: add('C3', where, f'Sir says option {X}, but no lettered options are on screen in this section'); continue
                            texts = {chr(65 + i): t for i, t in enumerate(here)}
                            if X not in texts: add('C3', where, f'Sir says option {X}, but the card has only {len(here)} options'); continue
                        said = set().union(*(content_words(x.get('en') or '') for x in say[max(0, si - 1):si + 2]))   # this sentence and its neighbours
                        own = {w for w in content_words(texts[X]) if w[0].isalpha()}                               # an option that is only symbols or a number (h/e, φ_{0}/e, 24) has no words to check
                        if own and not (own & said):
                            other = next((Y for Y, t in texts.items() if Y != X and len(content_words(t) & said) >= 2), None)
                            add('C3', where, f'Sir says option {X} without its words' + (f' (his words fit option {other}: "{texts[other][:40]}")' if other else '') + f': name it by its words and its letter, "option {X}, {texts[X][:40]}" (R3)')
            if card is not None: last_card = card
    for key, P in paper.items():
        # a part may be answered by tapping, building or marking instead; but where it is answered on an option card, that card is the paper's
        if listed.get(key) and not shown.get(key):
            add('C3', label(key), f'{label(key)} is an MCQ in the paper ({len(P)} options, {P[0][0]} to {P[-1][0]}), and it is answered on an option card ({", ".join(listed[key])}): one of those cards must show the paper\'s own options, same letters, same order, marked "paper": true (R3)')

    # ---- C7 everything Sir works out is written
    figs = L.get('figures') or {}
    for sec in secs:
        figname = None
        for sc in sec.get('scenes') or []:
            board = sc.get('board') or []; a = sc.get('ask') or {}
            for it in board:
                if it.get('type') == 'fig': figname = it.get('fig')
            written = set()
            for txt in strings(board): written |= board_numbers(txt)
            for txt in strings({k: v for k, v in a.items() if k in ('prompt', 'options', 'lines', 'cards', 'bins', 'unit', 'answer', 'min', 'max', 'fill', 'value', 'states')}): written |= board_numbers(txt)
            for v in (a.get('answer'), ):
                if isinstance(v, (int, float)): written.add(canon(v))
            for name in [figname] + [it.get('fig') for it in board if it.get('type') == 'draw']:
                if name in figs: written |= board_numbers(svg_text(figs[name]))
            okl = a.get('ok_say') or next((o.get('say') for o in a.get('options') or [] if o.get('ok')), None) or []
            miss, quote = [], None
            for s in (sc.get('say') or []) + list(okl):
                nums, calc = spoken_numbers(s.get('en') or '')
                if not calc: continue
                gone = [sorted(al, key=len)[0] for al in nums if not (al & written)]
                if gone: miss += [g for g in gone if g not in miss]; quote = quote or (s.get('en') or '')
            if miss: add('C7', f'scene {sc.get("id")}', f'Sir works with {", ".join(miss)} aloud, but {"they are" if len(miss) > 1 else "it is"} not written on the board in this scene ("{quote[:90]}"). Write each calculation as a line or a side working (R9)')

    # ---- C8 each part ends with its exam answer; the end card shows the model answer
    def copy_of(scope_secs):
        """(the marked items with the index of their scene, the scenes in order, the number of copy lines)."""
        scenes = [sc for sec in scope_secs for sc in sec.get('scenes') or []]; marked = []; lines = 0; sheet = False
        for i, sc in enumerate(scenes):
            for it in sc.get('board') or []:
                if it.get('type') in ('write', 'point', 'reveal', 'draw', 'given', 'row'): lines += 1
                if it.get('mark') and it.get('type') != 'mark': marked.append((i, it))
                # the older layout: a separate exam sheet, written row by row (sheet + sheetrow) or by the student (slots + an order ask)
                if it.get('type') in ('sheet', 'sheetrow', 'slots'): sheet = True; marked.append((i, {'mark': 0, 'type': it['type']})); lines += len(it.get('rows') or []) if it['type'] == 'sheet' else it.get('n') or 0 if it['type'] == 'slots' else 0
            if sheet and (sc.get('ask') or {}).get('kind') == 'order': marked.append((i, {'mark': 0, 'type': 'order'}))
        return marked, scenes, lines, sheet
    def mval(m):
        V = {'¼': .25, '½': .5, '1½': 1.5, '2½': 2.5, '3½': 3.5}; m = str(m).strip()
        if m in V: return V[m]
        try: return float(m)
        except ValueError: return sum(mval(x) for x in m.split('+') if x.strip())
    scopes = [(str(p.get('key')), p) for p in parts] if parts else [(None, None)]
    for key, p in scopes:
        scope_secs = [sec for sec in secs if key is None or str(sec.get('part')) == key]; name = 'the lesson' if key is None else f'part {p.get("label") or key}'
        if not scope_secs: continue
        marked, scenes, lines, sheet = copy_of(scope_secs); pm = float((p or {}).get('marks') or (marks if key is None else 0))
        if not marked:
            add('C8', name, f'{name} has no line that carries marks: its exam answer is not on the board. Each part ends with its answer as numbered points or the numerical layout, marks beside the lines (R10)'); continue
        if key is not None and pm and not sheet and abs(sum(mval(it['mark']) for _, it in marked) - pm) > 1e-9:
            add('C8', name, f'the marks on its lines add up to {sum(mval(it["mark"]) for _, it in marked):g}, but the part carries {pm:g}')
        last = marked[-1][0]; late = [sc['id'] for sc in scenes[last + 1:] if sc.get('ask')]
        if late: add('C8', name, f'{name} does not end with its exam answer: the ask in {", ".join(late)} comes after the last marked line (scene {scenes[last]["id"]}). The marked answer line is the last thing written (R10)')
        if pm and lines > 4 * pm + 2: add('C8', name, f'{lines} lines on the copy for {pm:g} mark{'' if pm == 1 else 's'}: an exam answer is about two lines a mark (R10)', False)
        if pm and lines < pm: add('C8', name, f'only {lines} lines on the copy for {pm:g} mark{'' if pm == 1 else 's'}: write the answer the way it is written in the exam (R10)', False)
    if not (L.get('end') or {}).get('answer'):
        rt = os.path.join(PIPE, 'player', 'runtime.js'); ready = os.path.exists(rt) and bool(re.search(r'\.end\.answer|\be\.answer\b', open(rt, encoding='utf8').read()))
        add('C8', 'end', 'the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md)' + ('' if ready else '. Note: the player does not draw it yet (schema.md, "Proposed for the player")'), ready)

    nums = {'marks': marks, 'row': row, 'max_s': max_s, 'voice_s': round(total['now']), 'voice_est_s': round(total['est']), 'recorded': sum(1 for k in T if T[k]['rec']), 'clips': len(T),
            'asks': len(asks), 'asks_allowed': [a_lo, a_hi], 'first_ask_s': round(first['now']) if first else None, 'longest_talk_s': round(longest[0]['now']), 'choose_one': len(choose),
            'alt_parts': sorted(alt)}
    return F, nums

# ---------------------------------------------------------------- the gaps file
ORDER = ['C6', 'C11', 'C3', 'C7', 'C8']
TITLE = {'C6': 'C6 · length budget', 'C11': 'C11 · engagement gate', 'C3': 'C3 · option letters', 'C7': 'C7 · spoken steps', 'C8': 'C8 · exam answer'}

def gaps(include_silent):
    rows, body = [], []
    for lid, d in all_lessons():
        L = load(os.path.join(d, 'lesson.json'))
        if not L: continue
        if not include_silent and not load(os.path.join(d, 'dur.json')): continue
        F, n = check(L, d); sub = os.path.basename(os.path.dirname(d))
        gate = [f for f in F if f[3]]
        rows.append((sub, lid, n, len(gate), len(F) - len(gate)))
        body += ['', f'## {lid}', '', f'{sub} · {n["marks"]:g} marks' + (' · declares rules 2' if L.get('rules') == 2 else '') + f' · voice {n["voice_s"]} s now, limit {n["max_s"]} s · {n["asks"]} asks, allowed {n["asks_allowed"][0]} to {n["asks_allowed"][1]}'
                 + f' · first ask at {n["first_ask_s"]} s, limit {FIRST_ASK} s · longest talk {n["longest_talk_s"]} s, limit {STRETCH} s' + (f' · the OR alternative ({", ".join(n["alt_parts"])}) is not counted' if n['alt_parts'] else '')
                 + f' · {n["recorded"]} of {n["clips"]} clips timed from the recording, the rest from their words']
        if not F: body += ['', 'No findings.']
        for c in ORDER:
            fs = [f for f in F if f[0] == c]
            if not fs: continue
            body += ['', f'### {TITLE[c]}', ''] + [f'- **{w}**: {m}' + ('' if g else ' *(advice, not a gate)*') for _, w, m, g in fs]
    head = ['# Rules 2 gaps: what each lesson must change', '',
            'Written by `python3 pipeline/steps/step05_validate/rules2.py --gaps`. Do not edit by hand: fix the lesson and run it again.',
            'The rules: `pipeline/rules/teacher-review.md`. Each finding names its check (C6, C11, C3, C7, C8) and where it is.',
            'Clip names: `s04` is the scene, `s04_ok` the line after a right answer, `s04_w1` the nudge of option, line or card 1, `s04[2]` sentence 2 (counted from 0).', '',
            'Time is the speech of a recorded clip when its words are unchanged, otherwise an estimate at 2.6 words a second.', '',
            '| Subject | Lesson | Marks | Voice now (s) | Limit (s) | Asks now | Asks allowed | First ask (s) | Longest talk (s) | Findings |', '|---|---|---|---|---|---|---|---|---|---|']
    for sub, lid, n, g, w in rows:
        head.append(f'| {sub} | {lid} | {n["marks"]:g} | {n["voice_s"]} | {n["max_s"]} | {n["asks"]} | {n["asks_allowed"][0]}–{n["asks_allowed"][1]} | {n["first_ask_s"]} | {n["longest_talk_s"]} | {g}' + (f' + {w} advice' if w else '') + ' |')
    out = os.path.join(LESSONS, 'RULES2-GAPS.md')
    open(out, 'w', encoding='utf8').write('\n'.join(head + body) + '\n')
    print(f'{len(rows)} lessons → {os.path.relpath(out)}')
    return rows

def main():
    a = sys.argv[1:]
    if '--gaps' in a:
        rows = gaps('--all' in a)
        for sub, lid, n, g, w in rows: print(f'  {lid:<40} {n["marks"]:g} marks  voice {n["voice_s"]:>3} / {n["max_s"]:<3} s  asks {n["asks"]} / {n["asks_allowed"][0]}-{n["asks_allowed"][1]}  findings {g}')
        return
    pos = [x for x in a if not x.startswith('--')]
    if len(pos) != 1: sys.exit(__doc__.split('\n\n')[1])
    d = lesson_dir(pos[0]); L = load(os.path.join(d, 'lesson.json')); F, n = check(L, d)
    for c, w, m, g in F: print(f'{c:<4}{"" if g else "(advice) "}{w}: {m}')
    print(f'{L.get("id")}: {sum(1 for f in F if f[3])} findings · voice {n["voice_s"]} s of {n["max_s"]} s · {n["asks"]} asks (allowed {n["asks_allowed"][0]} to {n["asks_allowed"][1]}) · first ask at {n["first_ask_s"]} s · longest talk {n["longest_talk_s"]} s')

if __name__ == '__main__': main()
