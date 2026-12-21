"""Economics: rules only this subject has. Run by validate.py after the shared checks.

1. Aggregates carry their subscript (GDP_MP, NNP_FC) and a ratio is a stacked fraction ({ΔC/ΔY}), never typed flat.
2. A result in a "₹ crore" or "₹ lakh" question ends with ₹ and that unit; the Given block gives every value its unit.
3. A numerical working writes the formula in words before any figures go in, and opens with Given and To find.
4. A statement of amounts has a total row, and the total equals the rows above it.
5. A schedule obeys the identities: C + S = Y, APC + APS = 1, MPC + MPS = 1, APC = C ÷ Y, MPC = ΔC ÷ ΔY; a multiplier line is right.
6. "Defend or refute", "do you agree", "true or false": the verdict stands alone on the first marked line.
7. An MCQ, a case MCQ or an Assertion-Reason answer ends "Answer: (D) full text of the option"; the lines on A and R agree with that option.
8. Every sub-part has its label on the copy, in the question's order, and its marks add up to the marks printed for it."""
import re

AGG = re.compile(r'\b(GDP|GNP|NDP|NNP|GVA|NVA|GNDI|NNDI)\s?(MP|FC|mp|fc)\b')
FLAT = re.compile(r'(?:Δ\s?[A-Z]|\b[CSYI]|(?<![\d.,])1)\s*/\s*(?:Δ\s?[A-Z]\b|[CSY]\b|\(\s*1\s*[−–-]\s*MP[CS]\s*\)|MP[CS]\b|LRR\b|CRR\b|SLR\b)')
RATIO = re.compile(r'MPC|MPS|APC|APS|multiplier|\bK\b|ratio|\brate\b|index|deflator|per ?cent|growth|LRR|CRR|SLR|number of|population|years?\b', re.I)
OPS = '+−–×÷'
LABEL = r'\((?:[a-h]|[ivx]{1,4}|\d)\)'
VERDICT_Q = re.compile(r'defend or refute|refute or defend|do you agree|agree or disagree|true or false|correct or (?:incorrect|not)|is it (?:correct|true|justified|right)', re.I)
VERDICT_A = re.compile(r'\b(refuted?|defended?|agreed?|disagree|true|false|yes|no|correct|incorrect|not correct|justified|valid|invalid)\b', re.I)
MARK = {'½': 0.5, '1/2': 0.5}


def plain(s):
    """Text as the student reads it: no [[key|…]] wrapper, no bold, underline or italic marks."""
    s = re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', str(s or ''))
    return re.sub(r'\*\*|__', '', s)


def norm(s):
    s = plain(s).replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"')
    return ' '.join(s.split())


def mval(m):
    """'1½' -> 1.5, '½' -> 0.5, '2' -> 2.0, '1 + ½' -> 1.5."""
    tot = 0.0
    for part in str(m or '').split('+'):
        part = part.strip()
        if not part: continue
        if part in MARK: tot += MARK[part]; continue
        half = part.endswith('½'); part = part.rstrip('½').strip()
        try: tot += (float(part) if part else 0) + (0.5 if half else 0)
        except ValueError: pass
    return tot


def num(c):
    """A table cell or a piece of a line as a number, or None. '1,20,000' -> 120000, '(50)' and '− 50' -> -50, 'Nil' -> 0."""
    t = plain(c).replace('₹', '').replace(',', '').strip()
    if re.fullmatch(r'(?i)nil|—|–|-', t): return 0.0
    neg = bool(re.match(r'^\(?\s*[−–-]', t)) or bool(re.fullmatch(r'\(\s*[\d.]+\s*\)', t))
    m = re.fullmatch(r'\(?\s*[−–-]?\s*\)?\s*\(?(\d+(?:\.\d+)?)\)?', t)
    if not m: return None
    return -float(m.group(1)) if neg else float(m.group(1))


def scenes(L):
    for sec in L.get('sections') or []:
        for sc in (sec.get('scenes') or []) if isinstance(sec, dict) else []:
            if isinstance(sc, dict): yield sc


def items(L):
    """(where, board item) for every board item of the lesson, in order."""
    for sc in scenes(L):
        for i, it in enumerate(sc.get('board') or []):
            if isinstance(it, dict): yield f"{sc.get('id', '?')} board[{i}]", it


def cells(r):
    c = r.get('cells') if isinstance(r, dict) else r
    return list(c) if isinstance(c, (list, tuple)) else []


def question(L):
    q = L.get('question')
    return q if isinstance(q, dict) else {'text': str(q or '')}


def question_text(L):
    q = question(L); src = q.get('source') if isinstance(q.get('source'), dict) else {}
    bits = [src.get('title'), src.get('text'), q.get('text')] + list(q.get('parts') or []) + list(q.get('options') or [])
    for s in q.get('subs') or []:
        if isinstance(s, dict): bits += [s.get('text')] + list(s.get('options') or [])
    tb = q.get('table') if isinstance(q.get('table'), dict) else {}
    bits += list(tb.get('cols') or [])
    for r in tb.get('rows') or []: bits += [str(c) for c in cells(r)]
    return ' '.join(str(b) for b in bits if b)


def item_texts(it):
    """Every text a board item shows."""
    for k in ('text', 'head', 'quote', 'title', 'label', 'sub', 'foot'):
        if isinstance(it.get(k), str): yield it[k]
    for k in ('lines', 'cols', 'given', 'asked'):
        for v in it.get(k) if isinstance(it.get(k), (list, tuple)) else []:
            if isinstance(v, str): yield v
    if it.get('type') != 'reveal':
        for r in it.get('rows') or []:
            for c in cells(r):
                if isinstance(c, str): yield c


def ask_texts(a):
    if a.get('prompt'): yield str(a['prompt'])
    for k in ('options', 'cards', 'lines'):
        for o in a.get(k) if isinstance(a.get(k), (list, tuple)) else []:
            if isinstance(o, dict) and o.get('t'): yield str(o['t'])


def lead(it):
    """The words an item starts with: its number, then its heading or text."""
    return norm(' '.join(str(x) for x in (it.get('n'), it.get('head') or it.get('text')) if x))


def unit_of(L):
    """'crore' or 'lakh' when the question's amounts are in that unit, else None."""
    q = question(L); tb = q.get('table') if isinstance(q.get('table'), dict) else {}
    for t in list(tb.get('cols') or []) + [question_text(L)]:
        m = re.search(r'₹\s*(?:in\s+)?(crore|lakh)|(?:in|₹)\s*₹?\s*(crore|lakh)|₹\s*[\d,.]+\s*(crore|lakh)', norm(t), re.I)
        if m: return next(g for g in m.groups() if g).lower()
    return None


def is_formula(seg):
    """'GVA + Intermediate consumption', '(iv) − (iii)', '{1/1 − MPC}', '{Nominal GDP/Price Index} × 100': names joined by an operator, no figures."""
    s = re.sub(r'×\s*100\b', '× hundred', plain(seg)); s = re.sub(r'\b(crore|lakh)s?\b|₹', '', s)
    if re.search(r'\d{2,}|\d\.\d', s): return False
    names = re.findall(r'[A-Za-zΔ][A-Za-z_Δ]*', s)
    return len(names) >= 2 and bool(re.search('[' + re.escape(OPS) + r'/]', s))


def is_substitution(seg):
    """'700 − 150', '{840/120} × 100': figures joined by an operator."""
    s = plain(seg)
    return bool(re.search(r'\d[\d,.]*\s*\)?\s*[' + re.escape(OPS) + r'/]\s*\(?\s*₹?\s*\d', s)) and not re.search(r'[A-Za-z]{3,}', re.sub(r'\b(crore|lakh)s?\b', '', s))


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    L = L if isinstance(L, dict) else {}
    q = question(L); qtext = norm(question_text(L)); ql = qtext.lower()
    fmt = L.get('format') or ''; pattern = L.get('pattern') or ''
    try: marks = float(L.get('marks') or 0)
    except (TypeError, ValueError): marks = 0
    board = list(items(L))
    asks = [(f"{sc.get('id', '?')} ask", sc['ask']) for sc in scenes(L) if isinstance(sc.get('ask'), dict)]
    writes = [(w, it) for w, it in board if it.get('type') == 'write' and isinstance(it.get('text'), str)]
    marked = [(w, it) for w, it in board if it.get('mark') and it.get('type') != 'mark']
    numeric = fmt == 'numerical' or pattern in ('formula-numerical', 'multi-step-numerical')

    # 1. subscripts on the aggregates; ratios as stacked fractions
    shown = [('question', qtext)] + [(w, t) for w, it in board for t in item_texts(it)] + [(w, t) for w, a in asks for t in ask_texts(a)]
    for w, t in shown:
        m = AGG.search(str(t))
        if m: err(w, f'"{m.group(0)}" is typed flat: write the subscript with an underscore, {m.group(1)}_{m.group(2).upper()}, as CBSE prints it')
    for w, t in shown[1:]:
        bare = str(t)
        for _ in range(3): bare = re.sub(r'\{[^{}]*\}', ' ', bare)
        m = FLAT.search(bare)
        if m: warn(w, f'"{m.group(0)}" is a ratio typed on one line: write it as a stacked fraction with braces, for example {{ΔC/ΔY}} or {{1/1 − MPC}}')

    # 2. ₹ and the unit of the question on every result; units in the Given block
    unit = unit_of(L)
    if unit:
        for w, it in writes:
            t = plain(it['text'])
            if '=' not in t: continue
            lhs, rhs = t.split('=')[0], t.split('=')[-1].strip().rstrip('.')
            if RATIO.search(lhs) or rhs.endswith('%'): continue
            if re.fullmatch(r'₹?\s*\(?[−–-]?\s*\d[\d,]*(?:\.\d+)?\)?', rhs):
                if it.get('mark') or it.get('color') == 'green':
                    (err if it.get('mark') else warn)(w, f'"{t[-28:].strip()}" ends without its unit: write the result as "= ₹ {rhs.replace("₹", "").strip()} {unit}", the unit of the question')
            elif re.fullmatch(r'\(?[−–-]?\s*\d[\d,]*(?:\.\d+)?\)?\s*(?:crore|lakh)s?', rhs, re.I):
                warn(w, f'"{rhs}" has the unit but no rupee sign: write "₹ {rhs}"')
        for w, it in board:
            if it.get('type') != 'given': continue
            for g in it.get('given') if isinstance(it.get('given'), (list, tuple)) else []:
                g = plain(g)
                if re.search(r'\d{2,}', g) and not re.search(r'₹|%|crore|lakh', g) and not RATIO.search(g):
                    warn(w, f'"{g[:36]}" in the Given block has no unit: write the value as the question gives it, "₹ … {unit}"')

    # 3. the formula in words before the figures; Given and To find in a numerical of any format
    if numeric and board:
        seen_formula = False
        for w, it in writes:
            segs = plain(it['text']).split('=')
            if len(segs) < 2: continue
            if any(is_formula(s) for s in segs[1:]) or (len(segs) == 2 and is_formula(segs[0])): seen_formula = True
            if any(is_substitution(s) for s in segs[1:]):
                if not seen_formula:
                    (err if fmt == 'numerical' else warn)(w, 'figures go in before any formula is written: first write the formula in words on its own line (for example "GVA = Value of Output − Intermediate Consumption"), then substitute; CBSE gives ½ mark for the formula line')
                break
        if fmt != 'numerical' and marks >= 3 and not any(it.get('type') == 'given' for _, it in board):
            warn('lesson', 'a numerical working reads better with Given and To find first: add a "given" item that sorts the data the working uses (and leaves out the items it does not need)')

    # 4. a statement of amounts: a total row that adds up
    for w, it in board:
        if it.get('type') != 'table' or it.get('kind') == 'compare': continue
        cols = [plain(c) for c in it.get('cols') or []]; rows = [r for r in it.get('rows') or [] if cells(r)]
        head = ' '.join(cols) + ' ' + plain(it.get('title') or '')
        if re.search(r'\bAP[CS]\b|\bMP[CS]\b|\(Y\)', head) or len(rows) < 3: continue                 # a schedule: rule 5
        is_total = lambda r: bool(isinstance(r, dict) and r.get('total')) or bool(re.match(r'(?i)\s*(total|net |gross |national income|=)', plain(cells(r)[0])))
        if not any(is_total(r) for r in rows):
            if re.search(r'statement|calculation|estimation|value added|\bround', head, re.I):
                warn(w, 'this statement of amounts has no total row: end it with {"cells": ["Total", …], "total": true} so the answer of the table stands out')
            continue
        for j in range(1, max(len(cells(r)) for r in rows)):
            run, prev, ok = 0.0, None, True
            for r in rows:
                c = cells(r); raw = str(c[j]).strip() if j < len(c) else ''; v = num(raw) if raw else None
                if is_total(r):
                    if v is not None and ok and run and abs(run - v) > 0.5 and (prev is None or abs(prev + run - v) > 0.5):
                        err(w, f'column "{cols[j] if j < len(cols) else j}": the total row says {v:g} but the rows above add up to {run:g}: recompute, and show a deduction as "Less: …" or with a minus sign')
                    prev, run, ok = v, 0.0, True
                elif v is None: ok = ok and not raw
                else: run += -abs(v) if re.match(r'(?i)\s*(less|deduct|\(?[−–-]\)?)', plain(c[0])) else v

    # 5. schedules and the multiplier
    for w, it in board:
        if it.get('type') != 'table': continue
        key = {}
        for j, c in enumerate(it.get('cols') or []):
            h = plain(c).strip()
            m = re.search(r'\b(APC|APS|MPC|MPS)\b', h)
            if m: key[m.group(1)] = j
            elif re.search(r'\(Y\)|^(national )?income\b|^Y(?![.\w])', h, re.I): key['Y'] = j
            elif re.search(r'\(C\)|^consumption\b|^C(?![.\w])', h, re.I): key['C'] = j
            elif re.search(r'\(S\)|^savings?\b|^S(?![.\w])', h, re.I): key['S'] = j
        if len(key) < 2: continue
        last = None
        for i, r in enumerate(it.get('rows') or []):
            c = cells(r); v = {k: num(c[j]) for k, j in key.items() if j < len(c) and str(c[j]).strip()}
            g = lambda k: v.get(k)
            if None not in (g('Y'), g('C'), g('S')) and abs(g('C') + g('S') - g('Y')) > 0.5: err(w, f'row {i + 1}: C + S must equal Y, but {g("C"):g} + {g("S"):g} is not {g("Y"):g}')
            for a, b in (('APC', 'APS'), ('MPC', 'MPS')):
                if None not in (g(a), g(b)) and abs(g(a) + g(b) - 1) > 0.011: err(w, f'row {i + 1}: {a} + {b} must be 1, but {g(a):g} + {g(b):g} = {g(a) + g(b):g}')
            if None not in (g('APC'), g('C'), g('Y')) and g('Y') and abs(g('APC') - g('C') / g('Y')) > 0.006: err(w, f'row {i + 1}: APC = C ÷ Y = {g("C") / g("Y"):.2f}, not {g("APC"):g}')
            if last and None not in (g('MPC'), g('C'), g('Y'), last.get('C'), last.get('Y')) and g('Y') != last['Y'] and abs(g('MPC') - (g('C') - last['C']) / (g('Y') - last['Y'])) > 0.006:
                err(w, f'row {i + 1}: MPC = ΔC ÷ ΔY = {(g("C") - last["C"]) / (g("Y") - last["Y"]):.2f}, not {g("MPC"):g}')
            last = v
    for w, it in writes:
        t = plain(it['text'])
        m = re.search(r'MPC\s*\+\s*MPS\s*=\s*(\d+(?:\.\d+)?)', t)
        if m and abs(float(m.group(1)) - 1) > 1e-9: err(w, 'MPC + MPS is always 1: correct this line')
        m = re.search(r'\{\s*1\s*/\s*(?:1\s*[−–-]\s*)?(0?\.\d+)\s*\}\s*=\s*(\d+(?:\.\d+)?)', t)
        if m:
            d = float(m.group(1)); d = 1 - d if re.search(r'1\s*[−–-]\s*0?\.\d+\s*\}', m.group(0)) else d
            if d > 0 and abs(1 / d - float(m.group(2))) > 0.006: err(w, f'"{m.group(0)}": 1 ÷ {d:g} = {1 / d:g}, not {m.group(2)}: recompute the multiplier')

    # 8 (first half, needed by 6). the sub-parts of the question and where each starts on the copy
    part_lines = [str(p) for p in q.get('parts') or []] or [ln for ln in str(q.get('text') or '').split('\n') if re.match(r'\s*' + LABEL, plain(ln))]
    parts = []                                                             # (label, marks printed or None, text)
    for p in part_lines:
        m = re.match(r'\s*(' + LABEL + ')', plain(p))
        if not m: continue
        pm = re.search(r'[\(\[](\d(?:½)?|½)[\)\]]\s*$', plain(p).strip())
        parts.append((m.group(1).lower(), mval(pm.group(1)) if pm else None, plain(p)))
    use_parts = len(parts) >= 2 and fmt in ('points', 'case', 'table', 'numerical', 'derivation', 'diagram') and marks >= 2
    where_part = {}                                                        # label -> index in board
    if use_parts:
        want = [p[0] for p in parts]
        for i, (w, it) in enumerate(board):
            m = re.match(r'\s*(' + LABEL + ')', lead(it))
            if m and m.group(1).lower() in want and m.group(1).lower() not in where_part: where_part[m.group(1).lower()] = i

    # 6. the verdict first
    def verdict_first(first, label):
        if first is None: return
        w, it = first; t = norm(' '.join(str(x) for x in (it.get('head'), it.get('text')) if x))
        if not VERDICT_A.search(t):
            err(w, f'{label}the question asks for a verdict, so the first marked line must give it alone: "The given statement is refuted." (or defended / true / false), then the reasons')
        elif len(t) > 120:
            warn(w, f'{label}the verdict line is long: keep the verdict to one short sentence and move the reasons into the points below')
    if board and marked and fmt not in ('mcq', 'assertion-reason'):
        if use_parts and where_part:
            order = sorted(where_part.items(), key=lambda kv: kv[1])
            for k, (lab, i0) in enumerate(order):
                text = next(p[2] for p in parts if p[0] == lab)
                if not VERDICT_Q.search(text): continue
                i1 = order[k + 1][1] if k + 1 < len(order) else len(board)
                verdict_first(next(((w, it) for w, it in board[i0:i1] if it.get('mark') and it.get('type') != 'mark'), None), f'part {lab}: ')
        elif not parts and VERDICT_Q.search(qtext):
            verdict_first(marked[0], '')

    # 7. "Answer: (D) full text of the option"; the lines on A and R agree with it
    sets = [[norm(o) for o in q.get('options') or []]] + [[norm(o) for o in s.get('options') or []] for s in q.get('subs') or [] if isinstance(s, dict)]
    sets = [s for s in sets if s]
    if sets and board and (fmt in ('mcq', 'assertion-reason') or q.get('subs')):
        ans = [(w, norm(it.get('text') or it.get('head') or '')) for w, it in board if re.match(r'\s*Answer\s*:', norm(it.get('text') or it.get('head') or ''))]
        if len(ans) < len(sets):
            err('lesson', f'the copy has {len(ans)} answer line(s) for {len(sets)} set(s) of options: end each with "Answer: (D) full text of the option", carrying the mark')
        chosen = None
        for k, (w, t) in enumerate(ans):
            m = re.match(r'\s*Answer\s*:\s*\(?([A-Da-d])\)\s*(.*)$', t)
            if not m: err(w, 'write the answer as "Answer: (D) full text of the option": the letter in brackets, then the words of the option'); continue
            pool = sets[k] if len(ans) == len(sets) else [o for s in sets for o in s]
            opts = [o for o in pool if re.match(r'\(?' + m.group(1) + r'\)', o, re.I)]
            if not opts: err(w, f'the question has no option ({m.group(1)})'); continue
            body = lambda o: re.sub(r'^\(?[A-Da-d]\)\s*', '', o).rstrip('. ').lower()
            if m.group(2).rstrip('. ').lower() not in [body(o) for o in opts]:
                err(w, f'the answer line must carry the option exactly as printed: "Answer: {opts[0]}"')
            else: chosen = opts[0]
        if fmt == 'assertion-reason' and chosen:
            c = chosen.lower(); truth = None
            if 'both' in c: truth = (True, True) if re.search(r'\b(true|correct)\b', c.split('explanation')[0]) else (False, False)
            else:
                m = re.search(r'(?:assertion|statement (?:1|i))\b.*?\bis (true|false|correct|incorrect).*?(?:reason|statement (?:2|ii))\b.*?\bis (true|false|correct|incorrect)', c)
                if m: truth = (m.group(1) in ('true', 'correct'), m.group(2) in ('true', 'correct'))
            body = [(w, norm(t)) for w, it in board for t in item_texts(it) if not re.match(r'\s*Answer\s*:', norm(t)) and it.get('type') in ('write', 'point', 'row', 'note')]
            if truth:
                for name, rx, val in (('A', r'\b(?:A|Assertion(?: \(A\))?|Statement (?:1|I))\s+is\s+(not\s+)?(true|false|correct|incorrect|wrong)\b', truth[0]),
                                      ('R', r'\b(?:R|Reason(?: \(R\))?|Statement (?:2|II))\s+is\s+(not\s+)?(true|false|correct|incorrect|wrong)\b', truth[1])):
                    said = [(w, (m.group(2).lower() in ('true', 'correct')) != bool(m.group(1))) for w, t in body for m in re.finditer(rx, t)]
                    if not said: warn('lesson', f'the copy never says whether {name} is true or false: check {name} on its own and end the check with "So {name} is {"true" if val else "false"}."')
                    for w, s in said:
                        if s != val: err(w, f'this line calls {name} {"true" if s else "false"}, but the answer option says {name} is {"true" if val else "false"}: make the check and the answer agree')
                link = any(re.search(r'\bexplain|explanation\b', t, re.I) for _, t in body)
                if truth == (True, True) and re.search(r'\breason\b', ql) and not link:
                    warn('lesson', 'A and R are both true, so the answer hangs on the Link: add one line saying whether R explains A (it decides between (A) and (B))')
                if truth != (True, True) and link:
                    warn('lesson', 'A or R is false, so there is no Link step: drop the line about R explaining A')

    # 8. sub-parts: label on the copy, the question's order, marks per part
    if use_parts and board:
        want = [p[0] for p in parts]; miss = [x for x in want if x not in where_part]
        got = [k for k, _ in sorted(where_part.items(), key=lambda kv: kv[1])]
        if miss: warn('lesson', f'the copy has no label for part {", ".join(miss)}: start each part with its label, as the question numbers it')
        elif got != want: warn('lesson', f'the parts are answered in the order {" ".join(got)}: keep the order of the question ({" ".join(want)})')
        if not miss:
            order = sorted(where_part.items(), key=lambda kv: kv[1])
            for k, (lab, i0) in enumerate(order):
                pm = next(p[1] for p in parts if p[0] == lab)
                if pm is None: continue
                i1 = order[k + 1][1] if k + 1 < len(order) else len(board)
                tot = sum(mval(it.get('mark')) for _, it in board[i0:i1] if it.get('mark') and it.get('type') != 'mark')
                if abs(tot - pm) > 1e-9: err('lesson', f'part {lab} carries {pm:g} marks in the question, but its lines on the copy add up to {tot:g}: move or correct the marks')
