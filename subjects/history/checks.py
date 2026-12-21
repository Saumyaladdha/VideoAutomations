"""History: rules only this subject has. Run by validate.py after the shared checks.

1. Dates: BCE / CE, never BC / AD; an early date carries "c." (c. sixth century BCE).
2. Points: numbered (I), (II), … in order; one sentence each (the bank's longest is 32 words); no "etc.".
3. Enough points for the marks (one mark, one point; the bank writes 6 for 3 marks and 12 for 8);
   an 8-mark answer has an opening line and a closing that starts "Thus,".
4. "Do you agree" / two-view questions: the stand is written, and the turn is written in words ("However,").
5. Source-based: quoted words are word for word in the source; every part has its label, in order;
   the 1-mark parts are answered in the source's words; a clue is marked in the source.
6. The copy does not claim more than the evidence: "proves" only where the bank says so.
7. MCQ and Assertion-Reason: the answer line carries the letter and the full text of the option;
   the checks written on the board agree with that option.
8. The copy stays near CBSE's word limit (3 marks 60 to 80 words, 8 marks 300 to 350)."""
import re

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11, 'XII': 12, 'XIII': 13, 'XIV': 14, 'XV': 15}
PART = r'\(\d{1,2}\.\d\)'                                   # a source part label: (5.1)
STAND = r"\b(agree|disagree|correct|incorrect|partly|one-sided|incomplete|convincing|goes beyond|stronger|not proof|did not prove|only to a|not fully)\b|^\s*(yes|no)\b"
TURN = r"\b(however|yet|still|but|though|although|on the other hand|also not|also incorrect|second view|other view|whereas|while)\b"


def plain(s):
    """Text as the student reads it: no [[key|...]], no bold / underline / italic marks."""
    s = re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', str(s or ''))
    return re.sub(r'\*\*|__', '', s)


def norm(s):
    """For word-for-word comparison: straight quotes, single spaces, lower case."""
    s = plain(s)
    for a, b in (('‘', "'"), ('’', "'"), ('“', '"'), ('”', '"'), ('…', '...'), ('–', '-'), ('​', '')): s = s.replace(a, b)
    return ' '.join(s.split()).lower()


def unquoted(s):
    """The text without the words inside curly quotes (a claim under test may say "proves")."""
    return re.sub(r'“[^”]*”', ' ', plain(s))


def scenes(L):
    for sec in (L.get('sections') or []) if isinstance(L, dict) else []:
        for sc in (sec.get('scenes') or []) if isinstance(sec, dict) else []:
            if isinstance(sc, dict): yield sc


def items(L):
    """(where, board item) for every board item of the lesson, in order."""
    for sc in scenes(L):
        for i, it in enumerate(sc.get('board') or []):
            if isinstance(it, dict): yield f"{sc.get('id', '?')} board[{i}]", it


def question(L):
    q = L.get('question') if isinstance(L, dict) else None
    return q if isinstance(q, dict) else {'text': str(q or '')}


def question_text(L):
    q = question(L); src = q.get('source') if isinstance(q.get('source'), dict) else {}
    bits = [src.get('title'), src.get('text'), src.get('from'), q.get('text')] + list(q.get('parts') or []) + list(q.get('options') or [])
    return ' '.join(str(b) for b in bits if b)


def body(it):
    """The words of one copy item."""
    if it.get('type') == 'point': return ' '.join(str(it.get(k) or '') for k in ('head', 'text'))
    return str(it.get('text') or '')


def cells(it):
    out = []
    for r in it.get('rows') or []:
        c = r.get('cells') if isinstance(r, dict) else r
        out += [str(x) for x in c] if isinstance(c, (list, tuple)) else []
    return out


def copy_texts(L):
    """(where, text) for what is written on the board as the answer or its working."""
    for w, it in items(L):
        t = it.get('type')
        if t in ('point', 'write', 'row', 'note'):
            for k in ('head', 'text', 'quote', 'label', 'title'):
                if isinstance(it.get(k), str): yield w, it[k]
            for v in it.get('lines') or []:
                if isinstance(v, str): yield w, v
        elif t == 'table':
            for c in cells(it): yield w, c


def roman(n):
    m = re.search(r'\(([IVX]{1,5})\)\s*$', str(n or '').strip())
    return ROMAN.get(m.group(1)) if m else None


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    L = L if isinstance(L, dict) else {}
    q = question(L); qtext = plain(question_text(L)); ql = norm(qtext)
    fmt = L.get('format') or ''
    try: marks = float(L.get('marks') or 0)
    except (TypeError, ValueError): marks = 0
    board = list(items(L))
    points = [(w, it) for w, it in board if it.get('type') == 'point']
    copy = [(w, it) for w, it in board if it.get('type') == 'point' or (it.get('type') == 'write' and (it.get('wrap') or it.get('mark')))]
    asks = [sc['ask'] for sc in scenes(L) if isinstance(sc.get('ask'), dict)]

    # 1. dates: BCE / CE, and "c." before an early date
    everything = [('question', qtext)] + list(copy_texts(L))
    for a in asks:
        everything += [('ask', str(a.get('prompt') or ''))] + [('ask', str(o.get('t') or '')) for k in ('options', 'cards', 'lines') for o in (a.get(k) or []) if isinstance(o, dict)]
    seen = set()
    for w, t in everything:
        t = plain(t)
        m = re.search(r'\b(?:BC|AD)\b|\bB\.C\.|\bA\.D\.', t)
        if m and (w, m.group(0)) not in seen:
            seen.add((w, m.group(0))); err(w, f'"{m.group(0)}" on screen: NCERT writes BCE and CE, after the number (c. 600 BCE, c. first century CE)')
    for w, t in copy_texts(L):
        t = plain(t)
        for m in re.finditer(r'\b(?:\d{1,4}|[A-Za-z]+(?:-[a-z]+)? century) BCE\b', t):
            before = t[max(0, m.start() - 30):m.start()]
            if 'c. ' not in before and not re.search(r'[-–]\s?$', before):
                warn(w, f'"{m.group(0)}" has no "c.": NCERT gives early dates as approximate, so write "c. {m.group(0)}"')

    # 2. points: numbered (I), (II), ... in order; one sentence; no "etc."
    last = 0
    for w, it in points:
        n = str(it.get('n') or '').strip(); words = len(plain(body(it)).split())
        if n and re.search(PART, n): last = 0                                   # a new part of a source question starts again at (I)
        if n and not (roman(n) or re.fullmatch(PART, n) or re.fullmatch(r'[IVX]{1,4}', n)):
            warn(w, f'the point is numbered "{n}": the teachers number points (I), (II), (III) … and source parts (5.1), (5.2), (5.3)')
        r = roman(n)
        if r:
            if r != last + 1 and not (r == 1): warn(w, f'point {n} comes after point number {last}: keep (I), (II), (III) … in order with none missing')
            last = r
        if words > 40:
            warn(w, f'this point is {words} words: the teachers write one sentence per point (32 words at most). Split it into two points or cut the extra clause')
        if len(re.findall(r'[.!?](?:\s|$)', re.sub(r'\b(?:c|Dr|St|Rs|B\.B|R\.E\.M|J\.F|N\.G|R\.V|G\.D|B\.R|K|J|B|G)\.', '', plain(str(it.get('text') or ''))))) > 2:
            warn(w, 'this point holds more than two sentences: one idea, one sentence, one point')
    for w, it in copy:
        if re.search(r'\betc\b\.?|\band so on\b', unquoted(body(it)), re.I):
            err(w, 'no "etc." in a History answer: name the examples (weavers, potters, carpenters) or stop after the last one')

    # 3. enough points for the marks; the frame of an 8-mark answer
    if fmt == 'points' and marks >= 3 and board:
        counted = [(w, it) for w, it in points if roman(it.get('n')) or it.get('mark')]
        if len(counted) < marks:
            err('lesson', f'{len(counted)} points for {marks:g} marks: CBSE gives one mark for one point, and the teachers write 6 points for 3 marks and 12 for 8. Add the missing points from the model answer')
        elif (marks == 3 and len(counted) > 6) or (marks == 8 and len(counted) > 12):
            warn('lesson', f'{len(counted)} points for {marks:g} marks: more than the teachers write (6 for 3 marks, 12 for 8). Keep the strongest and stay inside the word limit')
        if marks >= 8:
            first = next((i for i, (w, it) in enumerate(copy) if it.get('type') == 'point' and roman(it.get('n'))), None)
            if first is not None and first == 0:
                warn('lesson', 'an 8-mark answer opens with two sentences that set the scene before point (I): add them as "write" lines with "wrap"')
            if not any(re.match(r'\s*Thus,', plain(body(it))) for w, it in copy):
                warn('lesson', 'an 8-mark answer closes with one or two sentences that begin "Thus," and give the conclusion: add them after the last point')

    # 4. the stand and the turn
    two_views = bool(re.search(r'both (these )?views|one says|the other says|two views|how far', ql))
    judge = two_views or bool(re.search(r'do you agree|did later events prove|does this describe|how would you respond|would you accept|evaluate|examine', ql))
    words = ' '.join(norm(body(it)) for w, it in copy)
    if judge and copy and fmt == 'points':
        if marks <= 4 and re.search(r'do you agree|did later events prove|does this describe', ql):
            w, it = copy[0]
            if not re.search(STAND, norm(body(it))):
                warn(w, 'the question asks for a judgement: the first point states the stand ("I do not agree, because …", "No, …", "I agree only partly …")')
        elif not re.search(STAND, words):
            warn('lesson', 'the question asks for a judgement but the copy never gives one: say which view is correct, partly correct or one-sided')
        if two_views and len(copy) >= 4 and not re.search(TURN, ' '.join(norm(body(it)) for w, it in copy[1:])):
            warn('lesson', 'a two-view answer writes the turn in words ("However, …", "The first view is also not correct, …"): add it where the copy moves to the other side')

    # 5. source-based questions
    src = q.get('source') if isinstance(q.get('source'), dict) else {}
    if src.get('text') and board:
        source = norm(' '.join(str(src.get(k) or '') for k in ('title', 'text'))); allq = norm(qtext)
        for w, it in points:
            if not it.get('quote'): continue
            if re.match(r'^\s*["“‘\']', str(it['quote'])): warn(w, 'the board adds the quotation marks: remove the outer quotes typed in "quote"')
            for frag in re.split(r'\s*\.\.\.\s*', norm(it['quote'])):
                frag = frag.strip(' "\'.,;')
                if len(frag.split()) >= 2 and frag not in allq:
                    err(w, f'the quoted words "{frag[:50]}" are not word for word in the source: copy them exactly from the source box and mark skipped words with "..."')
        labels = [m.group(0) for m in (re.match(r'\s*' + PART, str(p)) for p in (q.get('parts') or [])) if m]
        labels = [x.strip() for x in labels]
        found, answer = [], {}
        cur = None
        for w, it in board:
            if it.get('type') not in ('point', 'write', 'heading'): continue
            m = re.match(r'\s*(' + PART + ')', str(it.get('n') or '') + ' ' + str(it.get('text') or it.get('head') or ''))
            if m and m.group(1) in labels:
                cur = m.group(1)
                if cur not in found: found.append(cur)
            if cur and it.get('type') != 'heading': answer[cur] = answer.get(cur, '') + ' ' + body(it) + ' ' + str(it.get('quote') or '')
        miss = [x for x in labels if x not in found]
        if miss: warn('lesson', f'the copy has no label for part {", ".join(miss)}: start each part with its label, as the question numbers it')
        elif found != labels: warn('lesson', f'the parts are answered in the order {" ".join(found)}: keep the order of the question')
        stem = lambda s: {x[:5] for x in re.findall(r'[a-z]{4,}', norm(s))}
        for lab, part in zip(labels, q.get('parts') or []):
            if lab in answer and re.search(r'\(1\)\s*$', str(part)) and len(stem(answer[lab]) & stem(source)) < 2:
                warn('lesson', f'the answer to part {lab} uses none of the source\'s words: a 1-mark part is answered from the passage, so lift its phrase (in curly quotes when it is copied exactly)')
        keys = set(re.findall(r'\[\[([^\]|]+)\|', str(src.get('text') or '')))
        marked = {str(it.get('target')) for w, it in board if it.get('type') == 'mark'}
        caught = {str(o.get('v')) for a in asks if a.get('kind') == 'catch' for o in (a.get('options') or []) if isinstance(o, dict)}
        if not keys: warn('question', 'no phrase of the source can be marked: wrap each clue in [[key|words]] inside "source.text" so that Sir can underline it and the student can find it')
        elif not (keys & (marked | caught)): warn('lesson', 'nobody marks a clue in the source: underline the deciding phrase with a "mark" item, or let the student find it with a "catch" ask')

    # 6. the copy does not claim more than the evidence
    for w, it in copy:
        t = unquoted(body(it))
        for m in re.finditer(r'\bproves\b|\bproved? that\b|\bproof that\b', t, re.I):
            if not re.search(r"\b(not|n't|cannot|no|hardly|never)\b[^.]{0,25}$", t[:m.start()], re.I):
                warn(w, f'"{m.group(0)}" claims more than a source can: the teachers write "suggests", "indicates", "may" or "probably" unless the evidence is direct')

    # 7. MCQ and Assertion-Reason: the answer line, and checks that agree with it
    opts = [' '.join(plain(o).split()) for o in (q.get('options') or [])]
    if fmt in ('mcq', 'assertion-reason') and opts and board:
        ans = None
        for w, it in board:
            if not it.get('mark') or it.get('type') not in ('write', 'point'): continue
            m = re.match(r'\s*(?:Ans\.|Answer\s*:)\s*\(?([A-Da-d])[.)]\s*(.*)$', ' '.join(plain(body(it)).split()))
            if m: ans = (w, m.group(1).upper(), m.group(2)); break
        if not ans:
            err('lesson', 'end the copy with the line that carries the mark: "Ans." then the letter and the full text of the option, for example "Ans. D. (A) is false, but (R) is true."')
        else:
            w, letter, text = ans
            opt = next((o for o in opts if re.match(r'\(?' + letter + r'[.)]', o, re.I)), None)
            if opt is None: err(w, f'the question has no option {letter}')
            else:
                want = re.sub(r'^\(?[A-Da-d][.)]\s*', '', opt)
                if norm(text).rstrip('. ') != norm(want).rstrip('. '):
                    err(w, f'the answer line must carry the option exactly as printed: "Ans. {opt}"')
                if fmt == 'assertion-reason':
                    o = norm(want); truth = {}
                    if o.startswith('both'): truth = {'a': 'true', 'r': 'true'}
                    for x, v in re.findall(r'\(([ar])\) is (true|false)', o): truth[x] = v
                    for w2, it in board:
                        if w2 == w or it.get('type') not in ('point', 'row', 'write'): continue
                        head = norm(' '.join(str(it.get(k) or '') for k in ('head', 'label', 'text') if it.get('type') != 'point' or k == 'head'))
                        for x, v in re.findall(r'\(([ar])\)\s*(?:is\s+|:\s*)?(true|false)\b', head):
                            if truth.get(x) and truth[x] != v:
                                err(w2, f'the board says ({x.upper()}) is {v}, but the answer line says ({x.upper()}) is {truth[x]}: make the check and the option agree')

    # 8. the word limit of the copy
    if fmt == 'points' and copy:
        n = sum(len(plain(body(it)).split()) for w, it in copy)
        if marks == 3 and n > 110: warn('lesson', f'the copy is about {n} words for 3 marks; CBSE asks for 60 to 80. Keep one sentence per point')
        if marks == 8 and n > 400: warn('lesson', f'the copy is about {n} words for 8 marks; CBSE asks for 300 to 350. Cut what repeats')
        if marks == 8 and n < 240: warn('lesson', f'the copy is only about {n} words for 8 marks; CBSE asks for 300 to 350, and the teachers write an opening, 12 points and a closing')
