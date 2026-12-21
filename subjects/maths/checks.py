"""Mathematics: rules that only this subject has. validate.py runs check() after the shared checks.

Rules (each message says what to do):
  1. markup that will not typeset: braces that do not balance, a signed or letter power without braces (A^−1, k^n), a plain a/b fraction
  2. an integral without its dx (or dt, dy, dθ)
  3. an indefinite integral whose answer has no "+ C"
  4. a matrix typed with brackets instead of \\mat{}, ragged rows in \\mat{} / \\det{}, a determinant that is not square
  5. vectors typed as plain i, j, k without \\hat{}
  6. 'x' or '*' used for multiply outside the copy lines (options, table cells, points)
  7. a probability outside 0 to 1, or a numeric distribution table that does not add up to 1
  8. a decimal final value where the teachers keep exact values (fractions, π, roots)
Standard library only."""
import re
from fractions import Fraction

EXACT_CHAPTERS_SKIP = ('probability', 'linear programming')      # decimals are normal there (0.26, ₹ 112.50)


def _s(x):
    return x if isinstance(x, str) else ''


def _item_texts(it):
    """(label, text) for every text a board item shows."""
    t = it.get('type')
    if t == 'write':
        yield 'write', _s(it.get('text'))
    elif t == 'point':
        for k in ('head', 'text', 'quote'):
            if it.get(k): yield 'point', _s(it.get(k))
    elif t == 'table':
        for c in it.get('cols') or []: yield 'table', _s(c)
        for r in it.get('rows') or []:
            cells = r.get('cells') if isinstance(r, dict) else r
            for c in cells or []: yield 'table', _s(c)
        for k in ('title', 'sub', 'foot'):
            if it.get(k): yield 'table', _s(it.get(k))
    elif t == 'given':
        for k in ('given', 'asked'):
            for v in it.get(k) or []: yield 'given', _s(v)
    elif t == 'note':
        if it.get('title'): yield 'note', _s(it.get('title'))
        for v in it.get('lines') or []: yield 'note', _s(v)
    elif t == 'row':
        for k in ('label', 'text'):
            if it.get(k): yield 'row', _s(it.get(k))
    elif t == 'copy':
        for v in it.get('lines') or []: yield 'copy', _s(v)
    elif t == 'students':
        for st in it.get('students') or []:
            for v in (st or {}).get('lines') or []: yield 'students', _s(v)


def _ask_texts(a):
    if a.get('prompt'): yield 'ask', _s(a.get('prompt'))
    for k in ('options', 'lines', 'cards'):
        for o in a.get(k) or []:
            if isinstance(o, dict) and o.get('t'): yield 'ask', _s(o.get('t'))


def _strip_braces(t):
    """The text with every {...} group removed (what sits outside the markup)."""
    for _ in range(8):
        n = re.sub(r'\{[^{}]*\}', '', t)
        if n == t: break
        t = n
    return t


def _grids(t):
    """Every \\mat{..} / \\det{..} in t as (kind, rows), rows = list of lists of cells; nested braces are respected."""
    out = []
    for m in re.finditer(r'\\(mat|det)\{', t):
        i = m.end(); depth = 1; cell = ''; row = []; rows = []
        while i < len(t) and depth:
            ch = t[i]
            if ch == '{': depth += 1; cell += ch
            elif ch == '}':
                depth -= 1
                if depth: cell += ch
            elif ch == ',' and depth == 1: row.append(cell.strip()); cell = ''
            elif ch == ';' and depth == 1: row.append(cell.strip()); rows.append(row); row = []; cell = ''
            else: cell += ch
            i += 1
        row.append(cell.strip()); rows.append(row)
        out.append((m.group(1), rows))
    return out


def _num(s):
    """A plain number, {a/b} or a/b as a Fraction; None when s is anything else (an expression, a symbol)."""
    s = s.strip().rstrip('.').strip().replace('−', '-').replace(' ', '')
    m = re.fullmatch(r'\{(-?\d+(?:\.\d+)?)/(\d+(?:\.\d+)?)\}', s) or re.fullmatch(r'(-?\d+(?:\.\d+)?)/(\d+(?:\.\d+)?)', s)
    try:
        if m: return Fraction(m.group(1)) / Fraction(m.group(2)) if Fraction(m.group(2)) else None
        if re.fullmatch(r'-?\d+(?:\.\d+)?', s): return Fraction(s)
    except (ValueError, ZeroDivisionError):
        return None
    return None


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    if not isinstance(L, dict): return
    chapter = _s(L.get('chapter')).lower()
    q = L.get('question') if isinstance(L.get('question'), dict) else {}
    qlist = [x for k in ('parts', 'options') for x in (q.get(k) if isinstance(q.get(k), list) else [])]
    qtext = _s(q.get('text')) + ' ' + ' '.join(_s(x) for x in qlist)
    q_has_decimal = bool(re.search(r'\d\.\d', qtext))

    def markup(where, t):
        # rule 1: markup that will not typeset
        if t.count('{') != t.count('}'):
            err(where, f'braces do not balance in "{t[:40]}": every {{ needs its }}, or the raw markup shows on the board')
        if re.search(r'\^[−-][\dA-Za-z]', t):
            err(where, f'"{t[:40]}": a signed power must sit in braces, e.g. sin^{{−1}} x, A^{{−1}}, e^{{−y}}; without them the caret shows')
        if re.search(r'\^[A-Za-zπθ]', t):
            err(where, f'"{t[:40]}": a power that is not a plain number must sit in braces, e.g. k^{{n}}, e^{{x}}, e^{{kt}}; without them the caret shows')
        bare = _strip_braces(re.sub(r'\[\[[^|\]]*\|', '', t))
        if re.search(r'(?<![\w.])\d+\s*/\s*\d+(?![\w.])', bare):
            err(where, f'"{t[:40]}": write the fraction stacked as {{a/b}} (plain a/b stays on one line in Mathematics)')
        elif re.search(r'[A-Za-zπ)]\s*/\s*[\d(√]|\d\s*/\s*[a-zπ](?![A-Za-z])', bare):
            warn(where, f'"{t[:40]}": a division typed with "/" is not stacked; write {{x/7}}, {{3π/5}}, {{5/x}}')

    def integrals(where, t):
        # rule 2: every integral sign needs its dx / dt / dy / dθ
        for seg in re.split(r'(?=∫)', t)[1:]:
            seg = re.sub(r'^∫(?:_\{[^{}]*\}\^\{[^{}]*\})?', '', seg)
            seg = re.split(r'=', seg)[0]
            if not re.search(r'(?<![A-Za-z])d\s?[a-zθ](?![A-Za-z])', seg):
                err(where, f'"{t[:40]}": the integral has no dx; write the integrand and then dx (or dt, dy, dθ)')
                break

    def grids(where, t):
        # rule 4: matrices and determinants
        if re.search(r'\[[^\[\]|]*;[^\[\]]*\]', t):
            err(where, f'"{t[:40]}": a matrix typed with [ ; ] will not be drawn as a grid; write \\mat{{a,b;c,d}} (a determinant: \\det{{a,b;c,d}})')
        for kind, rows in _grids(t):
            n = {len(r) for r in rows}
            if len(n) > 1:
                err(where, f'\\{kind}{{…}} has rows of {sorted(n)} cells: give every row the same number of cells (cells split by ",", rows by ";")')
            elif kind == 'det' and len(rows) != len(rows[0]):
                err(where, f'\\det{{…}} is {len(rows)} × {len(rows[0])}: a determinant is square; use \\mat{{…}} for a matrix')
            if any(c == '' for r in rows for c in r):
                warn(where, f'\\{kind}{{…}} has an empty cell: write 0 where the entry is zero')

    def vectors(where, t):
        # rule 5: i, j, k need their caps
        bare = re.sub(r'\\(?:hat|vec|bar)\{[^{}]*\}', 'V', t)
        if re.search(r'(?<![A-Za-z\\])\d*\s?i\s?[+−-]\s?\d*\s?j\s?[+−-]\s?\d*\s?k(?![A-Za-z])', bare):
            err(where, f'"{t[:40]}": unit vectors need their caps; write \\hat{{i}}, \\hat{{j}}, \\hat{{k}}')

    def probability(where, t):
        # rule 7a: a probability is a number from 0 to 1
        if 'probab' not in chapter: return
        vals = []
        if 'P(' in t and '=' in t: vals.append(t.rsplit('=', 1)[1])
        vals += re.findall(r'probability (?:is|=)\s*(\{[^{}]*\}|[−-]?\d+(?:\.\d+)?(?:\s?/\s?\d+)?)', t)
        for x in vals:
            v = _num(x)
            if v is not None and not 0 <= v <= 1:
                err(where, f'"{t[:40]}": a probability must lie from 0 to 1; recheck the favourable and total cases (or the Bayes denominator)')
                break

    def exact(where, t):
        # rule 8: decimals where the teachers keep exact values
        if q_has_decimal or any(k in chapter for k in EXACT_CHAPTERS_SKIP) or not re.search(r'[=≈]', t): return
        last = re.split(r'[=≈]', t)[-1]
        if re.search(r'(?<![\w.])\d+\.\d+', _strip_braces(last)) or '≈' in t:
            warn(where, f'"{t[:40]}": the teachers keep exact values ({{95/22}}, 12π, {{√{{61}}/2}}, log 2); give a decimal only if the question asks for one')

    for si, sec in enumerate(L.get('sections') or []):
        if not isinstance(sec, dict): continue
        chain = False                                   # inside the "=" chain of an indefinite integral
        for sc in sec.get('scenes') or []:
            if not isinstance(sc, dict): continue
            w0 = f'{sec.get("id", si)}/{sc.get("id", "?")}'
            for bi, it in enumerate(sc.get('board') or []):
                if not isinstance(it, dict): continue
                where = f'{w0} board[{bi}]'
                for label, t in _item_texts(it):
                    if not t: continue
                    markup(where, t); integrals(where, t); grids(where, t); vectors(where, t); probability(where, t)
                    if label != 'write' and (re.search(r'\d\s?[xX]\s?\d', t) or re.search(r'\d\s?\*\s?\d', t)):
                        warn(where, f'"{t[:40]}": use × for multiply and for the order of a matrix (8 × 4, 3 × 4), not x or *')      # rule 6
                    if label == 'write' and it.get('mark'): exact(where, t)
                # rule 3: an indefinite integral ends with + C
                if it.get('type') == 'write':
                    t = _s(it.get('text'))
                    if re.search(r'I\.\s?F|e\^\{[^{}]*∫', t) or re.search(r'∫_\{', t): chain = False; continue
                    t = re.sub(r'\(∵.*$', '', t); t = re.sub(r'…\s?\(\d+\)\s*$', '', t)      # the reason beside the step and the tag …(1) are not the answer
                    last = t.rsplit('=', 1)[-1] if '=' in t else ''
                    has_c = bool(re.search(r'[+−-]\s*C\b|\bC\s*$|log\s?\|?C', last))
                    if '∫' in t:
                        chain = True
                        if '=' in t and '∫' not in last and not has_c:
                            err(where, f'"{t[:40]}": an indefinite integral needs "+ C" on its answer')
                    elif chain and t.lstrip().startswith('='):
                        if not has_c: warn(where, f'"{t[:40]}": this line continues an indefinite integral; carry the "+ C" on every line after integrating')
                    else: chain = False
                # rule 7b: a numeric probability distribution adds up to 1
                if it.get('type') == 'table':
                    rows = [(r.get('cells') if isinstance(r, dict) else r) or [] for r in it.get('rows') or []]
                    cols = [_s(c) for c in it.get('cols') or []]
                    vals = None
                    for ci, c in enumerate(cols):
                        if re.fullmatch(r'P\s?\(\s?X[^)]*\)', c.strip()): vals = [_s(r[ci]) for r in rows if ci < len(r)]
                    for r in rows:
                        if r and re.fullmatch(r'P\s?\(\s?X[^)]*\)', _s(r[0]).strip()): vals = [_s(c) for c in r[1:]]
                    if vals:
                        nums = [_num(v) for v in vals]
                        if all(n is not None for n in nums) and sum(nums) != 1:
                            err(where, f'the probabilities in the distribution table add up to {float(sum(nums)):g}, not 1: recheck each P(X)')
            a = sc.get('ask')
            if isinstance(a, dict):
                where = f'{w0} ask'
                for label, t in _ask_texts(a):
                    markup(where, t); integrals(where, t); grids(where, t); vectors(where, t)
                    if re.search(r'\d\s?[xX]\s?\d', t) or re.search(r'\d\s?\*\s?\d', t):
                        warn(where, f'"{t[:40]}": use × for multiply and for the order of a matrix, not x or *')
    for label, t in [('question', _s(q.get('text')))] + [('question', _s(x)) for x in qlist]:
        if t: markup(label, t); integrals(label, t); grids(label, t); vectors(label, t)
