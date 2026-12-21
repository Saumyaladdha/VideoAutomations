"""Biology: rules only this subject has. validate.py runs check(L, err, warn) after the shared checks.

1. A scientific name on screen is in *italics* (*E. coli*, *Salmonella typhi*).
2. A star that the player will not turn into italics (it would show on screen as "*").
3. A DNA or RNA sequence carries its ends: 5′– GAATTC –3′.
4. A cross (Aa × Aa) is followed by its result: a ratio, a probability or "all Tt".
5. A picture taken from NCERT has parts drawn on top of it; a diagram answer shows its labels one by one.
6. Assertion–reason: the answer line gives the letter with its full text, and the two agree; three asks at most.
7. MCQ: the answer line gives the letter with the full text of that option.
8. A question with sub-parts: every part, (a), (b), (c), starts on the copy with its label.
Standard library only."""
import re

SKIP_KEYS = {'type', 'at', 'id', 'ref', 'kind', 'size', 'color', 'style', 'target', 'fig', 'tone', 'mark', 'ids', 'show', 'hide', 'wrap', 'indent', 'hold', 'eq',
             'v', 'parts', 'device', 'needs', 'bin', 'say', 'ok_say', 'hint', 'far_say', 'sure_say'}

# genus names and binomials of Class 12 NCERT that are always printed in italics
GENUS = ('Escherichia', 'Salmonella', 'Streptococc(?:us|i)', 'Staphylococc(?:us|i)', 'Haemophilus', 'Plasmodium', 'Entamoeba', 'Ascaris', 'Wuchereria', 'Microsporum',
         'Trichophyton', 'Epidermophyton', 'Mycobacterium', 'Toxoplasma', 'Anopheles', 'Aedes', 'Culex', 'Gambusia', 'Agrobacterium', 'Thermus', 'Meloidogyne',
         'Drosophila', 'Pisum', 'Penicillium', 'Saccharomyces', 'Aspergillus', 'Propionibacterium', 'Trichoderma', 'Monascus', 'Lactobacillus', 'Rhizobium',
         'Azotobacter', 'Azospirillum', 'Anabaena', 'Nostoc', 'Oscillatoria', 'Glomus', 'Methanobacterium', 'Clostridium', 'Acetobacter', 'Viola', 'Commelina',
         'Vallisneria', 'Hydrilla', 'Zostera', 'Ophrys', 'Yucca', 'Amorphophallus', 'Parthenium', 'Lantana', 'Eichhornia', 'Clarias', 'Cuscuta', 'Calotropis',
         'Balanus', 'Chthamalus', 'Bougainvillea', 'Cucurbita', 'Papaver', 'Erythroxylum', 'Atropa', 'Datura', 'Rauwolfia', 'Phoenix dactylifera', 'Lupinus',
         'Bacillus thuringiensis', 'Homo (?:sapiens|erectus|habilis)', 'Cannabis sativa', 'Australopithecus', 'Ramapithecus', 'Dryopithecus', 'Oxalis', 'Solanum')
SPECIES = ('coli', 'typhi', 'pneumoniae', 'influenzae', 'vivax', 'falciparum', 'malariae', 'histolytica', 'bancrofti', 'malayi', 'thuringiensis', 'tumefaciens',
           'aquaticus', 'incognita', 'melanogaster', 'sativum', 'notatum', 'cerevisiae', 'niger', 'sharmanii', 'polysporum', 'purpureus', 'sapiens', 'erectus', 'habilis')
NAME = re.compile(r'(?<![A-Za-z])(?:(?:' + '|'.join(GENUS) + r')|[A-Z]\.\s?(?:' + '|'.join(SPECIES) + r'))(?![A-Za-z])')
ITALIC = re.compile(r'(^|[\s(“"])\*([A-Za-z][^*]{0,60})\*')              # exactly what the player turns into italics (player/kit.js)
SEQ = re.compile(r'(?<![A-Za-z])[ACGTU]{5,}(?![A-Za-z])|(?:(?<![A-Za-z])[ACGTU]{3}(?![A-Za-z])[\s–-]+){2,}[ACGTU]{3}(?![A-Za-z])')
ALLELE = r'(?:[A-Za-z](?:\^\{[A-Za-z+−-]{1,2}\})?)'
CROSS = re.compile(r'(?<![A-Za-z}])(' + ALLELE + r'{2,6})\s*×\s*(' + ALLELE + r'{2,6})(?![A-Za-z^])')
RESULT = re.compile(r'\d[^.;:\n]{0,12}:\s*\d|%|\d\s*/\s*\d|\{\s*\d+\s*/\s*\d+\s*\}|\b[Aa]ll\b|[¼½¾]')
AR_LINE = re.compile(r'\(([ABCD])\)\s*((?:Both|Assertion)\b.{0,170})', re.S)
PART = re.compile(r'^\s*\(([a-h]|i{1,3}|iv|v|vi)\)')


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
    """The text without markup: for comparing words."""
    t = re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', str(t))
    t = re.sub(r'[*_{}^\\]', '', t)
    return re.sub(r'\s+', ' ', t).strip().lower()


def ar_kind(text):
    """Which of the four standard options a sentence is: 'A', 'B', 'C', 'D' or None."""
    t = plain(text)
    cut = re.search(r'^.{30,}?\.(?:\s|$)', t)                       # judge the option's own sentence, not what follows it
    t = cut.group(0) if cut else t
    if 'not the correct explanation' in t: return 'B'
    if 'correct explanation' in t: return 'A'
    if re.search(r'\(a\) is true|^a(ssertion)? is true|assertion is true', t) and 'false' in t: return 'C'
    if re.search(r'\(a\) is false|^a(ssertion)? is false|assertion is false', t) and 'true' in t: return 'D'
    return None


def check(L, err, warn):
    L = L if isinstance(L, dict) else {}
    fmt = L.get('format') or ''
    q = L.get('question') if isinstance(L.get('question'), dict) else {}
    figures = L.get('figures') if isinstance(L.get('figures'), dict) else {}

    # ---- collect what is on screen: (where, item type, joined text)
    screen = []                      # every text a student sees
    board = []                       # the copy only: board items except the question card and a student's sample answer
    asks = 0; shows = 0; used_figs = set()
    for si, sec in enumerate(L.get('sections') or []):
        if not isinstance(sec, dict): continue
        for sc in sec.get('scenes') or []:
            if not isinstance(sc, dict): continue
            sid = sc.get('id') or f'section {si + 1}'
            for it in sc.get('board') or []:
                if not isinstance(it, dict): continue
                t = it.get('type'); txt = ' \n '.join(strings(it)); w = f'{sid} {t}'
                if t == 'fig' and it.get('fig'): used_figs.add(it['fig'])
                if t in ('show', 'swap', 'reveal', 'pulse'): shows += 1
                if not txt: continue
                screen.append((w, t, txt))
                if t not in ('question', 'copy', 'students', 'slots'): board.append((w, t, txt, it))
            a = sc.get('ask')
            if isinstance(a, dict):
                asks += 1
                txt = ' \n '.join(strings({k: v for k, v in a.items() if k in ('prompt', 'options', 'lines', 'cards', 'bins', 'states', 'unit')}))
                if txt: screen.append((f'{sid} ask', 'ask', txt))
    qtxt = ' \n '.join(strings(q))
    if qtxt: screen.append(('question', 'question', qtxt))
    for k in ('title', 'remember', 'words'):
        t = ' \n '.join(strings(L.get(k)))
        if t: screen.append((k, k, t))
    if isinstance(L.get('end'), dict):
        t = ' \n '.join(strings({k: v for k, v in L['end'].items() if k in ('title', 'card')}))
        if t: screen.append(('end', 'end', t))

    # ---- 1. scientific names in italics · 2. stars that will not become italics
    for w, t, txt in screen:
        if t in ('copy', 'students'): continue                     # a student's sample answer may hold the mistake on purpose
        rest = ITALIC.sub(lambda m: m.group(1) + ' ', txt.replace('**', ''))
        m = NAME.search(rest)
        if m: err(w, f'scientific name "{m.group(0)}" is not in italics: write *{m.group(0)}* (genus with a capital, species small)')
        if '*' in rest: warn(w, 'a * is left over and will show on screen: put a space or "(" before the opening star, close it, and keep the italic words under 60 characters')

    # ---- 3. a base sequence carries its 5′ and 3′ ends
    for w, t, txt in screen:
        m = SEQ.search(txt)
        if m and m.group(0) not in ('TATAA', 'TATAAA', 'CCAAT') and not ('5′' in txt and '3′' in txt):
            err(w, f'the sequence "{m.group(0)[:24]}" has no ends: write it as 5′– {m.group(0)[:12]}… –3′ (the complementary strand as 3′– … –5′), codons in threes')

    # ---- 4. a cross ends in a ratio, a probability or "all …"
    crosses = []
    for w, t, txt, it in board:
        for m in CROSS.finditer(txt):
            a, b = (set(re.sub(r'\^\{[^}]*\}', '', x).lower()) for x in m.groups())
            if a & b: crosses.append((w, m.group(0)))                # both sides use the same gene letter: Aa × aa, I^{A}i × I^{B}i, XX × XY
    if crosses:
        after = ' \n '.join(CROSS.sub(' ', txt) for w, t, txt, it in board)
        if not RESULT.search(after):
            err(crosses[0][0], f'the cross "{crosses[0][1]}" is written but not its result: add the gametes and the ratio (Aa × Aa → 1 AA : 2 Aa : 1 aa), or the probability asked')

    # ---- 5. NCERT pictures need parts on top; a diagram answer shows its labels one by one
    for name, svg in figures.items():
        if not isinstance(svg, str) or '<image' not in svg: continue
        parts = [p for p in re.findall(r'data-p="([^"]+)"', svg) if p.strip() != 'art']
        if len(parts) < 2:
            err(f'figure {name}', 'a picture from NCERT needs your own parts on top of it (data-p highlights, pointers, labels) so that Sir can show each part as he names it: add at least two')
        if not re.search(r'<text\b', svg):
            warn(f'figure {name}', 'the labels printed inside an NCERT picture are too small on a phone: cover the ones you teach with a white <rect> and write them again as <text class="lb"> parts')
    if fmt == 'diagram' and (L.get('sections') or []):
        if not used_figs: err('lesson', 'a diagram answer needs its figure on the board (a "fig" item)')
        elif shows < 2: warn('lesson', 'a diagram answer shows its labels one by one as Sir names them: add "show" items for the label parts of the figure')

    # ---- 6. assertion–reason: letter and full text agree; three asks at most
    found = False
    whole = ' '.join(txt.replace(' \n ', ' ') for w, t, txt, it in board)        # the option may run over two board lines
    for m in AR_LINE.finditer(whole):
        k = ar_kind(m.group(2))
        if not k: continue
        found = True
        if k != m.group(1):
            err('lesson', f'option ({m.group(1)}) is written with the text of option ({k}): copy the letter and its full sentence from the question')
    if fmt == 'assertion-reason' and (L.get('sections') or []):
        if not found:
            err('lesson', 'the copy must end with the answer as the teachers write it: "Correct option: (C) Assertion (A) is true, but Reason (R) is false." (letter + full text, a "write" with "wrap": true)')
        if asks > 3: warn('lesson', f'{asks} asks in an assertion–reason question: three at most (is A true, is R true, does R explain A)')

    # ---- 7. MCQ: the answer line carries the full text of the option
    opts = [o for o in (q.get('options') or []) if isinstance(o, str)]
    if fmt == 'mcq' and opts and (L.get('sections') or []):
        copy = ' \n '.join(plain(txt) for w, t, txt, it in board)
        if not any(plain(o) and plain(o) in copy for o in opts):
            err('lesson', 'the copy must end with the letter and the full text of the option, as the teachers write it: "Correct option: (B) Pea and groundnut"')

    # ---- 8. a question with sub-parts: every part starts on the copy with its label
    parts = [p for p in (q.get('parts') or []) if isinstance(p, str)] or [ln for ln in str(q.get('text') or '').split('\n')]
    labels = [m.group(1) for m in (PART.match(p) for p in parts) if m]
    if len(labels) > 1 and (L.get('sections') or []):
        on_copy = set()
        for w, t, txt, it in board:
            for cand in (str(it.get('n') or ''), str(it.get('text') or ''), str(it.get('head') or ''), str(it.get('label') or ''), str(it.get('title') or '')):
                m = PART.match(cand) or re.match(r'^\s*\(?([a-h])\)\s*$', cand) or (t == 'heading' and re.search(r'\(([a-h])\)', cand))
                if m: on_copy.add(m.group(1))
        for lb in labels:
            if lb not in on_copy:
                err('lesson', f'part ({lb}) of the question is not labelled on the copy: start its first line or point with "({lb})" and give the part its marks')
