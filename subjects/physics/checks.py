"""Physics: rules only this subject has. validate.py runs check(L, err, warn) after the shared checks.

1. Given block: every value carries its unit (pure numbers such as n, K, N, μ_r are left alone).
2. Ray optics: u, v and f are written with their sign (+ or −), as NCERT's sign convention needs.
3. A marked result line does not end in a bare number: it carries its unit.
4. MCQ, case and assertion-reason copies: "Answer: (B)" is followed by the option's own words; the answer line exists.
5. Assertion-reason: the card prints the four options; the copy has Check A, Check R and Link before the answer.
6. Marked answer lines write compound units in index form (m s^{−1}, N C^{−1}), the way the teachers' answers do.
7. sin, cos and tan of a number carry the degree sign (sin 45°).
Standard library only."""
import re

DIMLESS = {'n', 'N', 'K', 'Z', 'A', 'm', 'M', 'μ_r', 'μ_{r}', 'χ', 'η', 'ε_r', 'ε_{r}', 'Q', 'e'}      # pure numbers, or letters that are often pure numbers (n, m, A, N)
UNIT_SLASH = re.compile(r'(?<![\w{])(?:m/s|N/C|V/m|A/m|C/m\^?\{?2\}?|N/m|rad/s|A/s|W/m\^?\{?2\}?|J/s)(?![\w}])')
BARE_END = re.compile(r'[=≈]\s*[+−-]?\s*\d[\d.,]*(?:\s*×\s*10\^(?:\{[^{}]*\}|[-−]?\d+))?\s*$')
TRIG_NUM = re.compile(r'\b(?:sin|cos|tan)\s*\(?\s*(\d+(?:\.\d+)?)(?!\s*°|[\d.])')
ANSWER = re.compile(r'Answer\s*:?\**\s*:?\s*\(?([A-Da-d])\)')
ANSWER_ONLY = re.compile(r'Answer\s*:?\**\s*:?\s*\(?[A-Da-d]\)\s*\**\s*\.?\s*$')
SIGNED = re.compile(r'(?<![\w}])([uvf](?:_\{?[12]\}?)?)\s*=\s*(\d)')


def _clean(t):
    return re.sub(r'\*\*|__', '', str(t or '')).strip()


def _items(L):
    """Yield (where, item) for every board item of the lesson."""
    for sec in (L.get('sections') or []):
        for sc in (sec.get('scenes') or []):
            for k, it in enumerate(sc.get('board') or []):
                if isinstance(it, dict):
                    yield f"{sc.get('id', '?')} board[{k}]", it


def _texts(it):
    """The words of one board item that the student copies."""
    t = it.get('type')
    if t == 'write': return [str(it.get('text') or '')]
    if t == 'point': return [str(it.get('head') or ''), str(it.get('text') or '')]
    if t == 'row': return [str(it.get('label') or ''), str(it.get('text') or '')]
    return []


def _has_unit(rhs):
    """True when something other than a number is left on the right of the last '=' (a unit, °, %, or words)."""
    r = re.sub(r'×\s*10\^(?:\{[^{}]*\}|[-−]?\d+)', '', rhs)          # the power of ten is part of the number
    r = re.sub(r'[\d.,+−\-×/{}()\s√π^]', '', r)
    return bool(r)


def _symbol(piece):
    """The quantity on the left of the first '=': its last word ("so m = −2" gives m)."""
    lhs = _clean(piece.split('=')[0]).strip(' ,;:(')
    if re.search(r'\b(?:cos|sin|tan)\b', lhs): return 'cos'
    return lhs.split()[-1] if lhs.split() else ''


def _pure(sym):
    """True for a pure number or a ratio: n, n_1, N_p, μ_r, {r_2/r_1}, cos φ."""
    base = re.sub(r'_(?:\{[^{}]*\}|\w+)$', '', sym)
    return sym in DIMLESS or base in DIMLESS or sym.startswith('{') or sym == 'cos'


def check(L, err, warn):
    fmt = L.get('format') or 'numerical'
    chapter = str(L.get('chapter') or '')
    ray = bool(re.search(r'ray optics', chapter, re.I))
    Q = L.get('question') or {}
    marked, answers, heads = [], [], []

    for where, it in _items(L):
        t = it.get('type')

        # 1 and 2: the Given block
        if t == 'given':
            for g in (it.get('given') or []):
                for piece in re.split(r',\s+|;\s+', str(g)):
                    if '=' not in piece: continue
                    rhs = piece.rsplit('=', 1)[1]
                    if not re.search(r'\d', rhs): continue
                    sym = _symbol(piece)
                    zero = re.fullmatch(r'\s*0(?:\.0+)?\s*', rhs) is not None
                    if not zero and not _has_unit(rhs) and not _pure(sym):
                        err(where, f'Given "{piece.strip()}" has no unit: write the value with its unit (and convert to SI here, e.g. r = 30 cm = 0.3 m)')
                    if ray and not re.search(r'Hz|m s|m/s', piece):
                        m = SIGNED.search(piece)
                        if m: err(where, f'Given "{piece.strip()}": write the sign on {m.group(1)} (u = −30 cm, v = +60 cm, f = +20 cm for a convex lens); the sign convention is where marks are lost')

        for txt in _texts(it):
            c = _clean(txt)
            if not c: continue
            # 2: signs in the working of a ray optics answer
            if ray and t == 'write' and not re.search(r'Hz|m s|m/s', c):
                m = SIGNED.search(c)
                if m: warn(where, f'"{c[:34]}": {m.group(1)} is written without a sign; in ray optics write + or − on u, v and f')
            # 7: the degree sign
            m = TRIG_NUM.search(c)
            if m: err(where, f'"{c[:34]}": write the degree sign on the angle ({m.group(1)}°)')
            # 4: answers of MCQ type
            if ANSWER.search(c):
                answers.append((where, c))
                if ANSWER_ONLY.search(c):
                    err(where, f'"{c[-30:]}": after the letter write the option itself, as the examiner wants: Answer: (B) and then the full text of option (B)')
            heads.append(c)

        if t == 'write' and it.get('mark'):
            marked.append((where, _clean(it.get('text'))))

    # 3 and 6: the marked lines of the copy
    for i, (where, c) in enumerate(marked):
        if UNIT_SLASH.search(c):
            warn(where, f'"{c[:34]}": in an answer line write the unit in index form (m s^{{−1}}, N C^{{−1}}, V m^{{−1}}), as the teachers\' model answers do')
        if BARE_END.search(c) and ':' not in c and 'ratio' not in c.lower():
            sym = _symbol(c)
            if _pure(sym): continue
            msg = f'"{c[:34]}" ends in a bare number: write the unit after the result (1.6 N, 5.2 × 10^{{14}} Hz)'
            if fmt == 'numerical' and i == len(marked) - 1: err(where, 'the final answer line ' + msg)
            else: warn(where, 'the marked line ' + msg)

    # 4 and 5: the answer line and the three checks
    if fmt in ('mcq', 'assertion-reason') and (L.get('sections') or []) and not answers:
        err('lesson', f'a "{fmt}" copy ends with the answer line: write "Answer: (B) …" with the option\'s full text and give it the mark')
    if fmt == 'case':
        parts = [p for p in (Q.get('parts') or []) if re.search(r'\(A\)', str(p))]
        if parts and (L.get('sections') or []) and len(answers) < len(parts):
            warn('lesson', f'the case has {len(parts)} sub-parts with options but the copy has {len(answers)} "Answer: (…)" line(s): end every sub-part with its own answer line')
    if fmt == 'assertion-reason' and (L.get('sections') or []):
        if len(Q.get('options') or []) != 4:
            err('question', 'print the four standard Assertion–Reason options on the question card ("options": four strings), so that "Answer: (A)" means something')
        pos = []
        for label in ('Check A', 'Check R', 'Link'):
            hit = [i for i, h in enumerate(heads) if h.startswith(label)]
            if not hit: err('lesson', f'the copy has no "{label}" line: an Assertion–Reason answer is written as Check A, Check R, Link, Answer')
            else: pos.append(hit[0])
        if len(pos) == 3 and pos != sorted(pos):
            err('lesson', 'write the three checks in the order Check A, Check R, Link')
