"""Geography: rules only this subject has. validate.py runs check(L, err, warn) after the shared checks.

1. A map question is not made into a lesson: the map block is not built yet.
2. A comparison answer is a three-column table, kind "compare", with 'Basis' as the first column and one row per mark.
3. Percentages on the copy are written 'per cent' (the bank never writes % in an answer); a difference is 'percentage points'.
4. Numbers: five digits or more take commas, and Indian data takes Indian commas (3,75,340).
5. One point = one mark: a 3- or 5-mark answer has at least as many value points as marks; a point carries a whole mark.
6. Place names and terms follow the NCERT spelling list of guide.md, section 3.
7. MCQ and Assertion-Reason: the copy ends with the letter and the full text of the option ('Ans. (C) 1971 - 1981').
8. A source-based question: every sub-part (4.1, 4.2, 4.3) starts on the copy with its label.
Standard library only."""
import re

SKIP_KEYS = {'type', 'at', 'id', 'ref', 'kind', 'size', 'color', 'style', 'target', 'fig', 'tone', 'mark', 'ids', 'show', 'hide', 'wrap', 'indent', 'hold', 'eq',
             'v', 'device', 'needs', 'bin', 'say', 'ok_say', 'hint', 'far_say', 'sure_say', 'only'}

# wrong or old spelling -> what NCERT and the teachers' bank write
NAMES = {
    'Hooghly': 'Hugli (India book) or Hoogli (world book)', 'Hoogly': 'Hugli', 'Paradip': 'Paradwip', 'Paradeep': 'Paradwip', 'Bellary': 'Ballari', 'Orissa': 'Odisha',
    'Allahabad': 'Prayagraj', 'Bangalore': 'Bengaluru', 'Bombay High': 'Mumbai High', 'Calcutta': 'Kolkata', 'Madras': 'Chennai', 'Pondicherry': 'Puducherry',
    'Uttaranchal': 'Uttarakhand', 'Uttrakhand': 'Uttarakhand', 'Vizag': 'Visakhapatnam', 'Vishakapatnam': 'Visakhapatnam', 'Visakhapattanam': 'Visakhapatnam',
    'Chotanagpur': 'Chhotanagpur', 'Chota Nagpur': 'Chhotanagpur', 'Chattisgarh': 'Chhattisgarh', 'Maharastra': 'Maharashtra', 'Tamilnadu': 'Tamil Nadu',
    'Nava Sheva': 'Nhava Sheva', 'Ralegaon': 'Ralegan Siddhi', 'Bharmour': 'Bharmaur', 'Hariyali': 'Haryali', 'Arvari': 'Arvary', 'Naharkatia': 'Naharkatiya',
    'Jhariya': 'Jharia', 'Raniganj coalfield of Jharkhand': 'Raniganj (West Bengal)', 'Vladivostock': 'Vladivostok', 'St Petersburg': 'St. Petersburg',
    'Trans Siberian': 'Trans-Siberian', 'Trans Canadian': 'Trans-Canadian', 'Mediterranian': 'Mediterranean', 'Griffith-Taylor': 'Griffith Taylor',
    'neo-determinism': 'neodeterminism', 'neo determinism': 'neodeterminism', 'possiblism': 'possibilism', 'enterpot': 'entrepot', 'hinter land': 'hinterland',
    'nomadic hearding': 'nomadic herding', 'Beti Bachao Beti Padhao': "'Beti Bachao - Beti Padhao'", 'quarternary': 'quaternary', 'foot-loose': 'foot loose',
}
NAME_RX = re.compile(r'(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(NAMES, key=len, reverse=True)) + r')(?![A-Za-z])', re.I)
PCT = re.compile(r'\d\s?%')
BARE = re.compile(r'(?<![\d,.])\d{5,}(?![\d,])')                               # 25851.9, 375340
COMMA = re.compile(r'(?<![\d,.])\d{1,3}(?:,\d{2,3})+(?![\d,])')                # every number written with commas
INDIAN = re.compile(r'\d{1,2}(?:,\d{2})*,\d{3}')                               # 1,827 · 25,851 · 3,75,340 · 31,47,021
PART = re.compile(r'^\s*(?:\*\*)?(\d{1,2}\.\d|\((?:[a-h]|i{1,3}|iv|v|vi{0,2})\))')
MAPQ = re.compile(r'outline map|locate and label|on the given (?:political )?(?:outline )?map', re.I)
AR_TEXT = re.compile(r'\(([ABCD])\)\s*((?:Both|\(A\)|Assertion)\b.{0,120})', re.S)
MARK1 = {'1', 1, '1.0'}


def strings(x):
    """Every text inside a board item, an ask or the question, however it is nested."""
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in SKIP_KEYS and not (k == 'rows' and x.get('type') == 'reveal'):
                yield from strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from strings(v)


def plain(t):
    """The text without markup, in small letters: for comparing words."""
    t = re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', str(t))
    t = re.sub(r'[*_{}^\\]', '', t)
    return re.sub(r'\s+', ' ', t).strip().lower()


def ar_kind(text):
    """Which of the four standard Assertion-Reason options a sentence is: 'A', 'B', 'C', 'D' or None."""
    t = plain(text)
    if 'not the correct explanation' in t: return 'B'
    if 'correct explanation' in t: return 'A'
    if re.search(r'\(a\) is true|assertion is true', t) and 'false' in t: return 'C'
    if re.search(r'\(a\) is false|assertion is false', t) and 'true' in t: return 'D'
    return None


def rows_of(it):
    return [r.get('cells') if isinstance(r, dict) else r for r in (it.get('rows') or []) if isinstance(r, (dict, list))]


def check(L, err, warn):
    L = L if isinstance(L, dict) else {}
    fmt = L.get('format') or ''; pattern = L.get('pattern') or ''
    q = L.get('question') if isinstance(L.get('question'), dict) else {}
    try: marks = float(L.get('marks') or 0)
    except (TypeError, ValueError): marks = 0
    sections = [s for s in (L.get('sections') or []) if isinstance(s, dict)]
    qtxt = ' \n '.join(strings(q))

    # ---- collect the copy (board items except the question card and a student's sample answer) and the asks
    board = []; asks = []
    for si, sec in enumerate(sections):
        for sc in sec.get('scenes') or []:
            if not isinstance(sc, dict): continue
            sid = sc.get('id') or f'section {si + 1}'
            for it in sc.get('board') or []:
                if not isinstance(it, dict): continue
                t = it.get('type'); txt = ' \n '.join(strings(it))
                if t in ('question', 'copy', 'students', 'slots', 'mark', 'fig', 'show', 'hide', 'swap', 'pulse'): continue
                board.append((f'{sid} {t}', t, txt, it))
            a = sc.get('ask')
            if isinstance(a, dict):
                txt = ' \n '.join(strings({k: v for k, v in a.items() if k in ('prompt', 'options', 'lines', 'cards', 'bins', 'states', 'unit')}))
                asks.append((f'{sid} ask', txt))
    extra = [(k, ' \n '.join(strings(L.get(k)))) for k in ('title', 'remember', 'words')]
    if isinstance(L.get('end'), dict): extra.append(('end', ' \n '.join(strings({k: v for k, v in L['end'].items() if k in ('title', 'card')}))))

    # ---- 1. no map questions yet
    if MAPQ.search(qtxt):
        err('question', 'this is a map question and the map block is not built yet: do not make this lesson (pick another question, or wait for the outline map with pins)')

    # ---- 2. a comparison is a table: Basis · X · Y, one row per mark
    tables = [(w, it) for w, t, txt, it in board if t == 'table']
    cmp_tables = [(w, it) for w, it in tables if it.get('kind') == 'compare']
    for w, it in cmp_tables:
        cols = [plain(c) for c in (it.get('cols') or [])]
        if not cols or not cols[0].startswith('basis'):
            err(w, 'a comparison table starts with the column "Basis" (then the two things compared): the teachers always write Basis · X · Y')
        if len(cols) != 3:
            err(w, f'a comparison table has exactly three columns (Basis and the two things compared); this one has {len(cols)}')
        for r in rows_of(it):
            if not r or not plain(r[0]) or any(not plain(c) for c in r):
                err(w, 'every row of a comparison needs its basis and both sides filled: never leave one side empty'); break
    if sections and (pattern == 'compare-or-differentiate' and marks >= 3 or (fmt == 'table' and marks >= 3)):
        if not cmp_tables:
            err('lesson', 'a "compare" or "differentiate" answer of 3 or 5 marks is written as a table with "kind": "compare" and the columns Basis · X · Y, not as paragraphs')
        else:
            n = sum(len(rows_of(it)) for w, it in cmp_tables)
            opener = sum(1 for w, t, txt, it in board if t in ('write', 'point') and it.get('mark'))
            if n + opener < marks:
                err('lesson', f'{n} row(s) of comparison for {marks:g} marks: write one row per mark (five bases for 5 marks, or the identification line for 1 mark and four bases)')

    # ---- 3. per cent in words on the copy and in the asks
    for w, t, txt, it in board:
        m = PCT.search(txt)
        if m and not (t == 'table' and it.get('kind') != 'compare' and all(not PCT.search(str(c)) for r in rows_of(it) for c in (r or []))):
            err(w, f'"{m.group(0)}" on the copy: the teachers write percentages in words: "17.29 per cent" (and "6.45 percentage points" for a difference). % stays only in a table heading the question printed')
        if re.search(r'\bpercent\b', txt):
            err(w, '"percent" is two words in NCERT: write "per cent"')
        m = re.search(r'(?:increase|rise|rose|fall|fell|decline|declined|difference|gap)[^.\n]{0,40}?\bof\s+\d+(?:\.\d+)?\s+per cent\b[^.\n]{0,30}\(from\s+\d+(?:\.\d+)?\s+per cent', txt)
        if m:
            warn(w, 'the difference between two percentages is written in "percentage points" (17.29 per cent − 10.84 per cent = 6.45 percentage points), not "per cent"')
    for w, txt in asks:
        if PCT.search(txt): warn(w, 'write "per cent" in the options too, as on the copy (or give the bare number on a tile and the unit in the prompt)')

    # ---- 4. commas in numbers
    for w, t, txt, it in board + [(w, 'ask', txt, {}) for w, txt in asks] + [(w, 'x', txt, {}) for w, txt in extra]:
        m = BARE.search(txt)
        if m:
            err(w, f'"{m.group(0)}" has no commas: write it the Indian way (25,851.9 · 3,75,340 · 18,500 km)')
        for m in COMMA.finditer(txt):
            n = m.group(0)
            if not INDIAN.fullmatch(n) and n not in qtxt:
                err(w, f'"{n}" is not in Indian commas: lakh and crore are grouped as 3,75,340 and 31,47,021 (copy a figure of the question exactly as it is printed)')

    # ---- 5. one point = one mark
    points = [(w, it) for w, t, txt, it in board if t == 'point']
    if sections and marks >= 3 and fmt in ('points', 'case', 'table'):
        units = len(points) + sum(1 for w, t, txt, it in board if t in ('write', 'reveal', 'table', 'row') and it.get('mark'))
        units += sum(len(rows_of(it)) for w, it in cmp_tables if not it.get('hold') and not it.get('mark'))
        if units < marks:
            err('lesson', f'a {marks:g}-mark answer needs at least {marks:g} value points on the copy (one point = one mark; "any four" is written as five in the teachers\' answers): found {units}')
    for w, it in points:
        mk = it.get('mark')
        if mk is not None and mk not in MARK1 and str(mk).strip() != '1':
            warn(w, f'a point carries {mk} mark: in Geography one point is one mark (the marking note of the bank says "1 mark each"); put the whole mark beside the heading')
        head = str(it.get('head') or '')
        if head.rstrip().endswith((':', '.')):
            warn(w, 'the heading of a point is the keyword only: drop the colon or full stop (the board sets the heading apart from its sentences)')
        if marks >= 3 and head and not str(it.get('text') or it.get('quote') or '').strip() and fmt in ('points', 'case'):
            warn(w, 'a heading alone does not earn the mark: add the one or two textbook sentences, and in a case the sentence that ties it to the case')

    # ---- 6. NCERT names
    for w, t, txt, it in board + [(w, 'ask', txt, {}) for w, txt in asks] + [(w, 'x', txt, {}) for w, txt in extra] + ([('question', 'question', qtxt, {})] if qtxt else []):
        m = NAME_RX.search(txt)
        if m:
            right = next((v for k, v in NAMES.items() if k.lower() == m.group(1).lower()), '')
            err(w, f'"{m.group(1)}" is not the textbook spelling: write {right} (names list in subjects/geography/guide.md, section 3)')

    # ---- 7. MCQ and Assertion-Reason: the answer line is the letter with its full text
    opts = [o for o in (q.get('options') or []) if isinstance(o, str)]
    whole = ' '.join(txt.replace(' \n ', ' ') for w, t, txt, it in board)
    if sections and fmt in ('mcq', 'assertion-reason') and opts:
        copy = plain(whole)
        if not any(plain(o) and plain(o) in copy for o in opts):
            err('lesson', 'the copy must end with the letter and the full text of the option, as the teachers write it: "Ans. (C) 1971 - 1981" (a "write" line, green, with the mark; "wrap": true when it is long)')
    for m in AR_TEXT.finditer(whole):
        k = ar_kind(m.group(2))
        if k and k != m.group(1):
            err('lesson', f'option ({m.group(1)}) is written with the text of option ({k}): copy the letter and its sentence from the question')
    if sections and fmt == 'assertion-reason' and len(asks) > 3:
        warn('lesson', f'{len(asks)} asks in an Assertion-Reason question: three at most (is A true, is R true, does R explain A)')

    # ---- 8. a source-based question: every sub-part starts on the copy with its label
    parts = [p for p in (q.get('parts') or []) if isinstance(p, str)] + [str(s.get('text') or '') for s in (q.get('subs') or []) if isinstance(s, dict)]
    labels = [m.group(1) for m in (PART.match(p) for p in parts) if m]
    if sections and len(labels) > 1:
        on_copy = set()
        for w, t, txt, it in board:
            for cand in (str(it.get('n') or ''), str(it.get('text') or ''), str(it.get('head') or ''), str(it.get('label') or ''), str(it.get('title') or '')):
                m = PART.match(cand) or re.match(r'^\s*(\d{1,2}\.\d)\s*$', cand)
                if m: on_copy.add(m.group(1))
        for lb in labels:
            if lb not in on_copy:
                err('lesson', f'sub-part {lb} of the question is not labelled on the copy: start its answer with "{lb}" (a point with "n": "{lb}", or a "write" line that opens with it) and give it its mark')
