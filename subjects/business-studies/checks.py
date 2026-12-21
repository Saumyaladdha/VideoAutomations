"""Business Studies: rules only this subject has. Run by validate.py after the shared checks.

1. A point heading is the keyword alone; an "explain" answer has a sentence under every heading.
2. An "identify" answer names the concept alone, first, before any explanation.
3. A quoted line is word for word in the case; a "quoting lines" answer quotes in every point and lets the student find a line.
4. Rupee amounts: ₹, a space, Indian commas (₹ 12,00,000).
5. No more points than the marks or the "any three" of the question allow.
6. An MCQ or statement answer ends with "Answer: (C) full text of the option".
7. Every sub-part of the question has its label on the copy, in the question's order.
8. The copy stays inside CBSE's word limit for the marks."""
import re

WORD_LIMIT = {1: 60, 3: 75, 4: 150, 6: 200}          # CBSE: 3 marks 50-75 words, 4 marks about 150, 6 marks about 200 (quotes not counted here)
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8}
MARK = {'½': 0.5, '1': 1, '1½': 1.5, '2': 2, '2½': 2.5, '3': 3}


def plain(s):
    """Text as the student reads it: no [[key|…]], no bold / underline / italic marks."""
    s = re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', str(s or ''))
    return re.sub(r'\*\*|__|(?<!\w)\*(?=\S)|(?<=\S)\*(?!\w)', '', s)


def norm(s):
    """For word-for-word comparison: straight quotes, single spaces."""
    s = plain(s).replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"').replace('…', '...')
    return ' '.join(s.split())


def indian(digits):
    """'1200000' -> '12,00,000'."""
    d = digits.lstrip('0') or '0'
    if len(d) <= 3: return d
    head, tail = d[:-3], d[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts + [tail])


def scenes(L):
    for sec in L.get('sections') or []:
        for sc in (sec.get('scenes') or []) if isinstance(sec, dict) else []:
            if isinstance(sc, dict): yield sc


def items(L):
    """(where, board item) for every board item of the lesson, in order."""
    for sc in scenes(L):
        for i, it in enumerate(sc.get('board') or []):
            if isinstance(it, dict): yield f"{sc.get('id', '?')} board[{i}]", it


def question_text(L):
    q = L.get('question') or {}
    if not isinstance(q, dict): return str(q)
    src = q.get('source') or {}
    bits = [src.get('title'), src.get('text'), q.get('text')] + list(q.get('parts') or []) + list(q.get('options') or [])
    for r in (q.get('table') or {}).get('rows') or []:
        cells = r.get('cells') if isinstance(r, dict) else r
        bits += [str(c) for c in cells] if isinstance(cells, (list, tuple)) else []
    return ' '.join(str(b) for b in bits if b)


def screen_texts(L):
    """(where, text) for everything written on screen."""
    q = L.get('question') or {}
    yield 'question', question_text(L)
    yield 'title', str(L.get('title') or '')
    for k in ('hook', 'end'):
        for kk in ('title', 'text', 'card'):
            v = L.get(k).get(kk) if isinstance(L.get(k), dict) else None
            if v: yield k, str(v)
    for r in L.get('remember') or []: yield 'remember', str(r)
    for w, it in items(L):
        for k in ('text', 'head', 'quote', 'title', 'label', 'sub', 'foot', 'who'):
            if isinstance(it.get(k), str): yield w, it[k]
        for k in ('lines', 'cols', 'given', 'asked'):
            for v in it.get(k) if isinstance(it.get(k), (list, tuple)) else []:
                if isinstance(v, str): yield w, v
        for r in (it.get('rows') or []) if it.get('type') != 'reveal' else []:
            cells = r.get('cells') if isinstance(r, dict) else r
            for c in cells if isinstance(cells, (list, tuple)) else []:
                if isinstance(c, str): yield w, c
    for sc in scenes(L):
        a = sc.get('ask') if isinstance(sc.get('ask'), dict) else {}; w = f"{sc.get('id', '?')} ask"
        if a.get('prompt'): yield w, str(a['prompt'])
        for k in ('options', 'cards', 'lines'):
            for o in a.get(k) if isinstance(a.get(k), (list, tuple)) else []:
                if isinstance(o, dict) and o.get('t'): yield w, str(o['t'])
        for b in a.get('bins') if isinstance(a.get('bins'), (list, tuple)) else []: yield w, str(b)


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    L = L or {}
    q = L.get('question') if isinstance(L.get('question'), dict) else {'text': str(L.get('question') or '')}
    qtext = norm(question_text(L)); ql = qtext.lower()
    fmt = L.get('format') or ''; pattern = L.get('pattern') or ''
    try: marks = float(L.get('marks') or 0)
    except (TypeError, ValueError): marks = 0
    board = list(items(L))
    points = [(w, it) for w, it in board if it.get('type') == 'point']
    marked = [(w, it) for w, it in board if it.get('mark') and it.get('type') != 'mark']
    explain = bool(re.search(r'\b(explain|describe|discuss)', ql))
    quoting = bool(re.search(r'\bquot(e|ing)\b[^.?]{0,40}\blines?\b|\blines? from the (above )?(case|para)', ql))

    # 1. headings: the keyword alone; "explain" needs a sentence under it
    for w, it in points:
        head = plain(it.get('head') or '').strip()
        if not head: continue                                   # the shared check already asks for a heading
        if head.endswith('.') or len(head.split()) > 8:
            warn(w, f'the heading "{head[:40]}" reads like a sentence: keep the heading to the NCERT keyword (up to 8 words, no full stop) and move the rest into "text"')
        if explain and it.get('mark') and it.get('n') and not (it.get('text') or '').strip():
            warn(w, f'the question says "explain" but the point "{head[:30]}" is only a heading: add one or two sentences under it (a heading alone earns ½)')

    # 2. identify: the concept alone, first
    if fmt in ('case', 'points') and (pattern == 'identify-from-case' or re.search(r'\b(identify|name)\b', ql)) and marked:
        w, it = marked[0]
        if it.get('type') == 'point':
            head = plain(it.get('head') or '')
            if len(head.split()) > 8 or re.search(r'\b(because|since|as it|so that|therefore)\b', head, re.I):
                err(w, 'an "identify" answer opens with the concept alone: write only its name in the heading (for example "Top level management") and give the reason in "text"')
        elif it.get('type') == 'write':
            t = plain(it.get('text') or '')
            if len(t) > 110 or re.search(r'\b(because|since|so that|therefore)\b', t, re.I):
                err(w, 'an "identify" answer opens with the concept alone: name it in one short line with its mark, then explain in the points below')

    # 3. quotes: word for word from the case; "quoting lines" needs a quote in every point and a catch ask
    case = norm(question_text(L))
    for w, it in points:
        if not it.get('quote'): continue
        if re.match(r'^\s*["“‘\']', str(it['quote'])) and re.search(r'["”’\']\s*$', str(it['quote'])):
            warn(w, 'the board adds the quotation marks: remove the outer quotes typed in "quote"')
        for frag in re.split(r'\s*\.\.\.\s*', norm(it['quote'])):
            frag = frag.strip(' "\'')
            if len(frag.split()) < 2: continue
            if frag.rstrip('.,;') not in case:
                err(w, f'the quoted words "{frag[:50]}" are not word for word in the case: copy them exactly from the question card, and mark skipped words with "..."')
    if quoting:
        for w, it in points:
            if it.get('mark') and not it.get('quote'):
                err(w, f'the question says "quoting lines": the point "{plain(it.get("head") or "")[:30]}" needs the line of the case in "quote" (CBSE gives ½ for the quoted line)')
        kinds = [sc['ask'].get('kind') for sc in scenes(L) if isinstance(sc.get('ask'), dict)]
        if points and 'catch' not in kinds:
            warn('lesson', 'a "quoting lines" question should let the student find at least one line in the case: add a "catch" ask on the question card')

    # 4. rupee amounts: ₹, a space, Indian commas
    for w, t in screen_texts(L):
        t = plain(t)
        for m in re.finditer(r'\b\d{1,3}(?:,\d{2,3})+\b', t):
            want = indian(m.group(0).replace(',', ''))
            if m.group(0) != want: err(w, f'"{m.group(0)}" is not in Indian commas: write {want}')
        for m in re.finditer(r'₹\s?(\d{4,})\b', t):
            err(w, f'"{m.group(0)}" needs commas: write ₹ {indian(m.group(1))}')

    # 5. no more points than the marks or "any three" allow
    if marks >= 2:
        mp = [(w, it) for w, it in points if it.get('mark')]
        if len(mp) > 2 * marks:
            err('lesson', f'{len(mp)} marked points for {marks:g} marks: no point earns less than ½; merge or drop points')
        elif len(mp) > marks:
            warn('lesson', f'{len(mp)} marked points for {marks:g} marks: Business Studies gives 1 mark or more per point; write only what the question asks for')
        parts = [norm(p).lower() for p in (q.get('parts') or [])]
        rx = r'\b(?:any|following)\s+(two|three|four|five|six|seven|eight|[2-8])\b'
        asked = [NUM.get(x, int(x) if x.isdigit() else 0) for x in re.findall(rx, ql)]
        if asked and 'explain the following' not in ql:
            other = len([p for p in parts if not re.search(rx, p)]) if parts else (1 if re.search(r'\b(identify|name)\b', ql) else 0)
            if len(mp) > sum(asked) + other:
                warn('lesson', f'the question asks for {" and ".join(str(a) for a in asked)} point(s) but the copy has {len(mp)} marked points: extra points earn nothing and cost time; keep the best ones')

    # 6. MCQ and statement questions: "Answer: (C) full text of the option", with the mark
    opts = [norm(o) for o in (q.get('options') or [])]
    if fmt in ('mcq', 'assertion-reason') and opts and board:
        ans = [(w, plain(it.get('text') or it.get('head') or '')) for w, it in marked if re.match(r'\s*Answer\s*:', plain(it.get('text') or it.get('head') or ''))]
        if not ans:
            err('lesson', 'end the copy with the answer line that carries the mark: "Answer: (C) full text of the option"')
        for w, t in ans:
            m = re.match(r'\s*Answer\s*:\s*\(?([A-Da-d])\)\s*(.*)$', norm(t))
            if not m: err(w, 'write the answer as "Answer: (C) full text of the option": the letter in brackets, then the words of the option'); continue
            opt = next((o for o in opts if re.match(r'\(?' + m.group(1) + r'\)', o, re.I)), None)
            if opt is None: err(w, f'the question has no option ({m.group(1)})'); continue
            words = re.sub(r'^\(?[A-Da-d]\)\s*', '', opt).rstrip('. ')
            if m.group(2).rstrip('. ').lower() != words.lower():
                err(w, f'the answer line must carry the option exactly as printed: "Answer: {opt}"')
            elif not re.match(r'\(?' + re.escape(m.group(1)) + r'\)', opt):
                warn(w, f'copy the option letter as the paper prints it: "{opt[:3]}"')

    # 7. every sub-part has its label on the copy, in order
    labels = [m.group(1) for m in (re.match(r'\s*(\((?:[a-h]|[ivx]{1,4}|\d)\))', str(p), re.I) for p in (q.get('parts') or [])) if m]
    if labels and board:
        seen = []
        for w, it in board:
            first = norm(str(it.get('n') or '') + ' ' + str(it.get('text') or it.get('head') or ''))
            m = re.match(r'\s*(\((?:[a-h]|[ivx]{1,4}|\d)\))', first, re.I)
            if m and m.group(1).lower() in [x.lower() for x in labels] and m.group(1).lower() not in seen: seen.append(m.group(1).lower())
        want = [x.lower() for x in labels]
        miss = [x for x in want if x not in seen]
        if miss: warn('lesson', f'the copy has no label for part {", ".join(miss)}: start each part with its label, as the question numbers it')
        elif seen != want: warn('lesson', f'the parts are answered in the order {" ".join(seen)}: keep the order of the question ({" ".join(want)})')

    # 8. word limit of the copy (quotes are not counted)
    limit = WORD_LIMIT.get(int(marks)) if marks == int(marks) else None
    if limit and board:
        n = 0
        for w, it in board:
            if it.get('type') == 'point': n += len(plain((it.get('head') or '') + ' ' + (it.get('text') or '')).split())
            elif it.get('type') == 'write' and (it.get('mark') or it.get('wrap')): n += len(plain(it.get('text') or '').split())
        if n > limit * 1.3:
            warn('lesson', f'the copy is about {n} words for {marks:g} marks; CBSE expects about {limit}. Cut sentences that repeat the heading or the case')
