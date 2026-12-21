"""Political Science: rules only this subject has. Run by validate.py after the shared checks.

1. A point is numbered and has a short heading that ends in a colon; an "explain / examine" point has sentences under it.
2. An MCQ, time-order or statement answer is "Answer: (B) full text of the option", never the letter alone; two statements get no Link step.
3. A year written beside a known event is NCERT's year; a year on the copy that the teachers' answer does not have is doubted.
4. The copy has as many marked points as the question asks for ("any three"), no fewer and no more.
5. A "Can ... be called / Do you agree" answer opens with the verdict (Yes / No / I agree).
6. A phrase that NCERT, the question or the teachers' answer puts in quote marks keeps its quote marks.
7. The teachers' model answer (question.json) is on the copy word for word, and the copy is not longer than CBSE's word limit allows.
8. What the board cannot or must not show: a map question, American spellings on the copy."""
import json, os, re

NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
CBSE_WORDS = {2: 60, 4: 120, 6: 180}          # CBSE sample paper: 2 marks 50-60 words, 4 marks 100-120, 6 marks 170-180
YEAR = re.compile(r'\b(1[89]\d\d|20\d\d)\b')

# an event (regex) and the only years NCERT gives for it. Checked sentence by sentence.
EVENTS = [
    (r'(socialist|russian|bolshevik|soviet) revolution', {1917}, 'the Socialist Revolution in Russia: 1917'),
    (r'gorbachev[^.;]{0,40}general secretary|general secretary[^.;]{0,60}gorbachev', {1985}, 'Gorbachev became General Secretary: 1985'),
    (r'berlin wall', {1961, 1989}, 'the Berlin Wall: built in 1961, broken in November 1989'),
    (r'(disintegrat\w+|disband\w+|dissol\w+|collapse|break-?up) of the (ussr|soviet union)|(ussr|soviet union) (was )?(disintegrated|disbanded|dissolved|collapsed|broke up)', {1991}, 'the disintegration of the USSR: December 1991'),
    (r'indo-russian strategic agreement', {2001}, 'the Indo-Russian Strategic Agreement: 2001'),
    (r'(invasion of|invaded) afghanistan', {1979, 2001}, 'the Soviet invasion of Afghanistan: 1979'),
    (r'asean (was )?(established|formed|founded|set up)|bangkok declaration', {1967}, 'ASEAN was established in 1967 (Bangkok Declaration)'),
    (r'european union (was )?(established|formed|founded|set up)|maastricht', {1992, 1993}, 'the European Union: established in 1992 (Maastricht Treaty)'),
    (r'saarc (was )?(established|formed|founded|set up)', {1985}, 'SAARC began in 1985'),
    (r'(united nations|\bun\b) (was )?(established|formed|founded|set up)', {1945}, 'the UN was founded in 1945'),
    (r'earth summit|rio summit', {1992}, 'the Earth Summit at Rio: 1992'),
    (r'bandung', {1955}, 'the Bandung Conference: 1955'),
    (r'first (nam )?summit[^.;]{0,30}(nam|non-aligned|belgrade)|belgrade', {1961}, 'the first NAM summit at Belgrade: 1961'),
    (r'tashkent', {1966}, 'the Tashkent Agreement: 1966'),
    (r'shimla agreement', {1972}, 'the Shimla Agreement: 1972'),
    (r'planning commission (was )?(set up|established|formed)', {1950}, 'the Planning Commission was set up in 1950'),
    (r'emergency (was )?(declared|imposed|proclaimed)|(declared|imposed|proclaimed) (the |an |a state of )?emergency', {1975}, 'the Emergency was declared on 25 June 1975'),
    (r'congress (party )?(split|was split)|split in the congress', {1969, 1978}, 'the Congress split: 1969'),
    (r'operation blue star', {1984}, 'Operation Blue Star: 1984'),
    (r'punjab accord|rajiv gandhi[- ]longowal', {1985}, 'the Punjab Accord: 1985'),
    (r'assam accord', {1985}, 'the Assam Accord: 1985'),
]
# phrases NCERT prints in quote marks: on the copy they keep them
QUOTED = ['the largest garage sale in history', 'garage sale', 'shock therapy', 'asean way', 'open door', 'tryst with destiny', 'garibi hatao', 'aya ram, gaya ram',
          'congress system', 'total revolution', 'common but differentiated responsibilities', 'look east', 'non-congressism', 'committed judiciary', 'mcdonaldisation']
QUOTED_SOFT = {'shock therapy', 'garage sale', 'congress system', 'look east'}      # the teachers also write these as plain terms: only checked when the question or the bank quotes them
US_SPELL = re.compile(r'\b(privati|globali|liberali|democrati|nationali|centrali|regionali|moderni|industriali|coloni)z(e|ed|es|ing|ation)\b|\b(defense|labor|program|favor(?:able)?|center)\b', re.I)


def plain(s):
    """Text as the student reads it: no [[key|…]], no bold / underline / italic marks."""
    s = re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', str(s or ''))
    return re.sub(r'\*\*|__', '', s)


def norm(s):
    """For word-for-word comparison: straight quotes, single spaces, lower case."""
    s = plain(s).replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"')
    return ' '.join(s.split()).lower()


def scenes(L):
    for sec in L.get('sections') or []:
        for sc in (sec.get('scenes') or []) if isinstance(sec, dict) else []:
            if isinstance(sc, dict): yield sc


def items(L):
    """(where, board item) for every board item, in order."""
    for sc in scenes(L):
        for i, it in enumerate(sc.get('board') or []):
            if isinstance(it, dict): yield f"{sc.get('id', '?')} board[{i}]", it


def question_text(L):
    q = L.get('question') or {}
    if not isinstance(q, dict): return str(q)
    src = q.get('source') if isinstance(q.get('source'), dict) else {}
    bits = [src.get('title'), src.get('text'), q.get('text')] + list(q.get('parts') or []) + list(q.get('options') or [])
    for s in q.get('subs') or []:
        if isinstance(s, dict): bits += [s.get('text')] + list(s.get('options') or [])
    return ' '.join(plain(b) for b in bits if b)


def item_text(it):
    """The words of a written item, as one string (number, heading, quote, body; table cells)."""
    bits = [it.get(k) for k in ('n', 'head', 'quote', 'text', 'label', 'title') if isinstance(it.get(k), str)]
    for k in ('lines',):
        bits += [v for v in (it.get(k) or []) if isinstance(v, str)]
    if it.get('type') == 'table':
        bits += [c for c in (it.get('cols') or []) if isinstance(c, str)]
        for r in it.get('rows') or []:
            cells = r.get('cells') if isinstance(r, dict) else r
            bits += [str(c) for c in cells] if isinstance(cells, (list, tuple)) else []
    return plain(' '.join(bits))


def bank(L):
    """The teachers' question and model answer (lessons/political-science/<id>/question.json), or {}."""
    try:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lessons', 'political-science', str(L.get('id') or '-'), 'question.json')
        with open(p, encoding='utf8') as f: d = json.load(f)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    L = L if isinstance(L, dict) else {}
    q = L.get('question') if isinstance(L.get('question'), dict) else {'text': str(L.get('question') or '')}
    qtext = question_text(L); ql = norm(qtext)
    fmt = L.get('format') or ''; pattern = L.get('pattern') or ''
    try: marks = float(L.get('marks') or 0)
    except (TypeError, ValueError): marks = 0
    board = list(items(L))
    struck = {it.get('ref') for _, it in board if it.get('type') == 'strike'}
    # the copy: what Sir writes as the answer. A student's wrong copy, a struck line and a red "not this" line are left out of the fact checks.
    copy = [(w, it) for w, it in board if it.get('type') in ('write', 'point', 'table', 'row', 'note') and it.get('color') != 'red' and not (it.get('id') and it.get('id') in struck)]
    points = [(w, it) for w, it in board if it.get('type') == 'point']
    # a long point is split over a point and the wrapped lines under it; its marks may sit on the last of those lines
    marked_points, cur = [], None
    for w, it in board:
        t = it.get('type')
        if t == 'point': cur = [w, it, bool(it.get('mark'))]; marked_points.append(cur)
        elif t == 'write' and cur is not None and (it.get('wrap') or it.get('indent')) and not re.match(r'\s*(\(?[a-h1-9ivx]{1,4}[.)]|thus\b|hence\b|answer\b)', plain(it.get('text') or ''), re.I):
            cur[2] = cur[2] or bool(it.get('mark'))
        elif t in ('write', 'heading', 'table', 'question'): cur = None
    marked_points = [(w, it) for w, it, mk in marked_points if mk]
    is_marked = {id(it) for _, it in marked_points}
    B = bank(L)
    model = [m for m in (B.get('model_answer') or []) if isinstance(m, dict) and m.get('line')]
    bank_text = norm(' '.join([question_text({'question': B.get('question')})] + [m['line'] for m in model])) if B else ''

    # 1. numbered points with a heading that ends in a colon
    explain = bool(re.search(r'\b(explain|examine|describe|analyse|assess|discuss|evaluate|justify|support|highlight)', ql))
    for w, it in points:
        head = plain(it.get('head') or '').strip()
        if not head: continue                                   # the shared check already asks for a heading
        if id(it) in is_marked and not str(it.get('n') or '').strip() and len(marked_points) > 1:
            warn(w, f'the point "{head[:30]}" has no number: number the points 1., 2., 3. (or (i), (ii) when the question numbers its parts so)')
        if head.endswith('.') or len(head.rstrip(':').split()) > 8:
            warn(w, f'the heading "{head[:40]}" reads like a sentence: keep it to the keyword (2 to 6 words, as the teachers write) and move the rest into "text"')
        elif not head.endswith(':') and str(it.get('n') or '').strip():
            warn(w, f'end the heading with a colon, as the teachers write it: "{head}:"')
        if explain and id(it) in is_marked and not (it.get('text') or '').strip():
            err(w, f'the question says explain / examine, but the point "{head[:30]}" is only a heading: write one sentence under it for each mark it carries')

    # 2. MCQ, time-order and statement questions: "Answer: (B) full text of the option"
    opts = [norm(o) for o in (q.get('options') or []) if isinstance(o, str)]
    if fmt in ('mcq', 'assertion-reason') and opts and board:
        lines = [(w, plain(it.get('text') or it.get('head') or '')) for w, it in board if it.get('type') in ('write', 'point')]
        ans = [(w, t) for w, t in lines if re.match(r'\s*(Answer|Ans)\b', t)]
        if not ans:
            err('lesson', 'end the copy with the answer line that carries the mark: "Answer: (B) full text of the option"')
        for w, t in ans:
            m = re.match(r'\s*answer\s*:\s*\(?([a-d])\)\s*(.*)$', norm(t))
            if not m or not m.group(2).strip(' .'):
                err(w, 'an option letter alone earns nothing if it is misread: write "Answer: (B)" and then the full text of the option, as printed'); continue
            opt = next((o for o in opts if re.match(r'\(?' + m.group(1) + r'\)', o)), None)
            if opt is None: err(w, f'the question has no option ({m.group(1).upper()})'); continue
            words = re.sub(r'^\(?[a-d]\)\s*', '', opt).rstrip('. ')
            if m.group(2).rstrip('. ') != words:
                err(w, f'the answer line must carry the option exactly as printed: "Answer: {plain(next(o for o in q["options"] if norm(o) == opt))}"')
        two = bool(re.search(r'statement[- ]?i\b', ql)) and 'assertion' not in ql
        if two:
            for w, it in copy:
                if re.search(r'correct explanation|explains? (statement|the first)|\blink\b', norm(item_text(it))):
                    warn(w, 'two statements are judged one by one: the options do not ask whether Statement II explains Statement I, so drop the Link step')

    # 3. years: NCERT's year beside a known event; a year the teachers' answer does not have
    bank_years = set(YEAR.findall(bank_text)) | set(YEAR.findall(ql))
    for w, it in copy:
        text = item_text(it)
        for sent in re.split(r'(?<=[.;!?])\s+', text):
            ys = {int(y) for y in YEAR.findall(sent)}
            if not ys: continue
            low = norm(sent)
            for rx, ok, say in EVENTS:
                m = re.search(rx, low)
                if not m or (ys & ok): continue
                if re.search(r'\b(after|since|before|until|till|following|post)\b[^,;]{0,12}$', low[:m.start()]): continue   # "after the disintegration of the USSR … 2001" dates something else
                after = YEAR.findall(low[m.end():m.end() + 30]); before = YEAR.findall(low[max(0, m.start() - 14):m.start()])
                if after or before:                                  # the year stands right beside the event
                    err(w, f'"{sent.strip()[:60]}": the year does not match NCERT ({say}). Correct the year')
                else:
                    warn(w, f'"{sent.strip()[:60]}": this line names an event but not its NCERT year ({say}). Check which year belongs to which event')
        if B and (it.get('mark') or it.get('type') == 'point'):
            for y in sorted(set(YEAR.findall(text)) - bank_years):
                warn(w, f'the year {y} is not in the question or in the teachers\' answer: check it against NCERT, or leave it out of the copy')

    # 4. as many points as the question asks for
    asked = [NUM.get(x, int(x) if x.isdigit() else 0) for x in re.findall(r'\bany\s+(one|two|three|four|five|six|[1-6])\b', ql)]
    if fmt == 'points' and marks >= 2 and board:
        n = len(marked_points)
        if asked:
            want = sum(asked)
            if n < want: err('lesson', f'the question asks for {want} point(s) but the copy has {n} marked point(s): write all {want}, each numbered, headed and with its marks')
            elif n > want: warn('lesson', f'the question says "any {want}" but the copy has {n} marked points: extra points earn nothing; keep the teachers\' {want}')
        elif n < 2:
            err('lesson', f'a {marks:g}-mark answer needs at least two numbered, headed points with their marks')
        elif n > marks:
            warn('lesson', f'{n} marked points for {marks:g} marks: no CBSE scheme splits below 1 mark a point here; merge or drop points')

    # 5. verdict first
    judge = pattern == 'opinion-or-evaluation' and re.match(r'\s*["\'“‘]?(can|could|do you|is|are|was|were|should|would|did|does|has|have|how far|to what extent)\b', ql)
    if judge and board:
        first = []                                               # the written lines up to the first one that carries marks
        for w, it in copy:
            if it.get('type') not in ('write', 'point'): continue
            first.append((w, norm((it.get('head') or '') + ' ' + (it.get('text') or '')).strip()))
            if it.get('mark'): break
        if not any(re.match(r'(answer\s*:\s*)?(yes|no|i (do not |don\'t |largely |partly |fully )?agree|to a (large|great|some|certain) extent|not entirely|partly)\b', t) for _, t in first):
            err('lesson', 'this question asks for a judgement: the first line of the copy must be the verdict ("No, Shock Therapy cannot be called …", "Yes, …", "I largely agree …"), before the first point')

    # 6. quoted phrases keep their quote marks
    quoted = {p.strip().lower() for p in re.findall(r"[‘“\"]([^‘’“”\"]{4,60})[’”\"]", qtext + ' ' + ' '.join(plain(m['line']) for m in model)) if len(p.split()) >= 2}
    must = {p for p in QUOTED if p not in QUOTED_SOFT} | {p for p in quoted if not YEAR.search(p)}
    for w, it in copy:
        raw = item_text(it); low = raw.lower()
        spans = [(m.start(), m.end()) for m in re.finditer(r"‘[^’]*’|“[^”]*”|\"[^\"]*\"|(?<!\w)'[^']*'(?!\w)", raw)]
        for p in sorted(must, key=len, reverse=True):
            m = re.search(r'(?<!\w)' + re.escape(p) + r'(?!\w)', low)
            if not m: continue
            if it.get('quote') and p in str(it.get('quote')).lower(): continue          # the point's "quote" field: the board adds the marks
            if not any(a <= m.start() and m.end() <= b for a, b in spans):
                warn(w, f'"{raw[m.start():m.end()]}" is a quoted phrase: write it in single quote marks, as NCERT and the teachers do: ‘{raw[m.start():m.end()]}’')
                break

    # 7. the teachers' answer, word for word; and the word limit
    if model and board:
        ordered = [str(ln.get('t') or '') for sc in scenes(L) if isinstance(sc.get('ask'), dict) and sc['ask'].get('kind') == 'order'
                   for ln in (sc['ask'].get('lines') or []) if isinstance(ln, dict)]          # lines the student writes into a "slots" block
        copy_text = norm(' '.join([item_text(it) for _, it in copy if it.get('type') in ('write', 'point')] + ordered))
        copy_text = re.sub(r'\s+([.,;:])', r'\1', copy_text)
        for m in model:
            line = re.sub(r'^\s*ans\.?\s*', '', norm(m['line']))
            if fmt in ('mcq', 'assertion-reason'):                    # the answer line is rule 2; of the reason, every year must reach the board
                miss = [y for y in YEAR.findall(line) if y not in copy_text]
                if miss: warn('lesson', f'the teachers\' reason gives {", ".join(miss)}: write each year on the board beside its event')
                continue
            for frag in re.split(r'(?<=[.;?!])\s+', line):
                frag = frag.strip(' .;:')
                if len(frag.split()) < 4: continue
                if frag not in copy_text:
                    warn('lesson', f'the teachers\' sentence "{frag[:70]}…" is not on the copy word for word: write it as they did (split a long point over a point and wrapped lines), or report the change in analysis.md')
        bank_words = sum(len(re.sub(r'^\s*ans\.?\s*', '', norm(m['line'])).split()) for m in model)
    else:
        bank_words = 0
    if board and fmt in ('points', 'case') and int(marks) in CBSE_WORDS:
        n = sum(len(item_text(it).split()) for _, it in copy if it.get('type') == 'point' or (it.get('type') == 'write' and (it.get('wrap') or it.get('mark'))))
        limit = max(CBSE_WORDS[int(marks)], bank_words) * 1.15
        if n > limit:
            warn('lesson', f'the copy is about {n} words for {marks:g} marks; CBSE asks for about {CBSE_WORDS[int(marks)]}' + (f' and the teachers wrote {bank_words}' if bank_words else '') + '. Cut sentences the teachers did not write')

    # 8. what the board cannot or must not show
    if re.search(r'outline map|political map|on the (given )?map\b|marked as \(?a\)?', ql):
        err('lesson', 'this is a map question and the map block is not built yet: do not make this lesson (pipeline/rules/figure-guide.md)')
    for w, it in copy:
        m = US_SPELL.search(item_text(it))
        if m: warn(w, f'"{m.group(0)}": use NCERT\'s British spelling on the copy (privatisation, globalisation, democratise, defence, programme)')
