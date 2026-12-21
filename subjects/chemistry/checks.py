"""Chemistry: rules only this subject has. validate.py runs check(L, err, warn) after the shared checks.

Eight rules over every text that is shown on screen (question card, board items, ask cards, end card):
  1 subscripts     a formula typed flat (H2SO4, (CH3)2CH, [Co(NH3)6]Cl3)
  2 charges        a charge that is not a superscript (Cu2+, SO42−, e−), or one that will not render (Cu^2+(aq))
  3 markup         sub / superscripts the player cannot show without braces (κ_1, E°_cell, Δ_rG, [A]^x, 10^−2)
  4 units          flat or slash units (mol−1, g/mol, cm3)
  5 equations      ASCII arrows, "=" used as the reaction arrow, conditions in brackets after the equation, a "reaction" answer with no equation
  6 cell notation  capital state symbols, a missing salt bridge ||, no states or concentrations
  7 names          complexes: ammine, -ido ligands, no space before the oxidation state; hybridisation and configurations with powers
  8 numericals     the temperature never shown in kelvin, no "∴" answer line, a ∴ line without its unit, °K
Standard library only. Spoken lines (say, hint, …) are not checked: only what is written on screen."""
import re

ELEMENTS = set('''H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe
Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr'''.split())
SPOKEN = {'say', 'ok_say', 'hint', 'far_say', 'sure_say', 'intro', 'hi', 'dev', 'en'}                    # Sir's voice: not on screen
NOT_TEXT = {'type', 'at', 'id', 'ref', 'kind', 'size', 'color', 'style', 'target', 'fig', 'figure', 'tone', 'mark', 'ids', 'show', 'hide', 'v', 'device', 'figures',
            'needs', 'parts', 'start', 'goal', 'answer', 'min', 'max', 'step', 'close', 'xp', 'seconds', 'ok', 'true', 'bet', 'hold', 'wrap', 'indent', 'eq', 'shuffle'}
ARROW = re.compile(r'→|⟶|⇌|\\(?:to|eq)\{')
CONDITION = re.compile(r'\((?:[^()]*\b(?:heat|warm|Δ|conc\.|dil\.|alc\.|aq\.|dry ether|pyridine|sunlight|hν|catalyst|anhyd\.|\d{3}(?:[–-]\d{3})? K|\d+ °C|H\^\{?\+\}?|OH\^\{?[−-]\}?)[^()]*)\)\s*$')
KNOWN_SUB = {'sp', 'eq', 'aq', 'mix', 'obs', 'max', 'min', 'tot', 'ext', 'cat', 'exp', 'cal', 'vap', 'fus', 'sub', 'hyd', 'sol', 'in', 'out', 'av', 'rms'}
METAL = r'(?:cobalt|cobaltate|iron|ferrate|nickel|nickelate|copper|cuprate|platinum|platinate|palladium|palladate|chromium|chromate|manganese|manganate|silver|argentate|zinc|zincate|titanium|vanadium|aluminate|mercury|mercurate|gold|aurate)'


def _strings(x, keep=()):
    """Every on-screen string inside x, however it is nested (table cells, point heads, options, cards). keep: keys of NOT_TEXT to read anyway."""
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k in SPOKEN or (k in NOT_TEXT and k not in keep): continue
            if k == 'rows' and x.get('type') == 'reveal': continue
            yield from _strings(v, keep)
    elif isinstance(x, (list, tuple)):
        for v in x: yield from _strings(v, keep)


def _question(L):
    """The strings of the question card: text, parts, options, table, source (its "parts" are sub-questions, not figure parts)."""
    q = L.get('question')
    return _strings(q if isinstance(q, (dict, list)) else {'text': q or ''}, keep=('parts',))


def _screen_texts(L):
    """(where, text, item) for all that is written on screen. item is the board item (or None)."""
    for t in _question(L): yield 'question', t, None
    for k in ('title', 'hook', 'remember', 'words'):
        for t in _strings({k: L.get(k)}): yield k, t, None
    end = L.get('end') or {}
    for t in _strings({k: end.get(k) for k in ('title', 'card')}): yield 'end', t, None
    for sec in L.get('sections') or []:
        for sc in (sec or {}).get('scenes') or []:
            sid = (sc or {}).get('id', '?')
            for n, it in enumerate((sc or {}).get('board') or []):
                if not isinstance(it, dict): continue
                for t in _strings(it): yield f'{sid} board[{n}] {it.get("type")}', t, it
            ask = (sc or {}).get('ask')
            if isinstance(ask, dict):
                for t in _strings(ask): yield f'{sid} ask', t, None


def _clean(t):
    """The text without the question-card markup [[key|words]] and without bold / underline marks."""
    t = re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', str(t))
    return re.sub(r'\*\*|__', '', t)


def _flat_formulas(t):
    """Formulas typed without subscripts: yields (piece, kind), kind = 'formula', 'maybe' (C2: carbon 2?) or 'bracket' (a number after a bracket).
    Tokens must all be element symbols, so Q4, E2 and T1 are not formulas."""
    for m in re.finditer(r'(?<![A-Za-z_^{\\])((?:[A-Z][a-z]?\d*)+)(?![A-Za-z_])', t):
        w = m.group(1); toks = re.findall(r'([A-Z][a-z]?)(\d*)', w)
        if not any(d for _, d in toks) or any(s not in ELEMENTS for s, _ in toks) or w in ('SN1', 'SN2'): continue
        if t[m.end():m.end() + 1] in ('+', '−') and len(toks) == 1: continue            # Fe3+ : the charge rule reports it
        if len(toks) == 1 and toks[0][0] == 'C' and len(toks[0][1]) == 1: yield w, 'maybe'   # C2 may be "carbon 2" (write C-2) or a formula
        else: yield w, 'formula'
    for m in re.finditer(r'[\])](\d+)', t):                                               # (CH_3)2 , [Co(NH_3)_6]3 , [A]2
        before = t[:m.start() + 1]; op = before.rfind('(' if t[m.start()] == ')' else '[')
        inside = before[op + 1:-1] if op >= 0 else ''
        if re.search(r'[A-Z]', inside) or inside in ('en', 'ox', 'py', 'gly', 'dien', 'acac', 'edta', 'bipy', 'phen'): yield t[max(0, op):m.end()], 'bracket'


def _formula_count(s):
    """How many chemical formulas (written with markup or flat) a piece of a line holds."""
    n = 0
    for m in re.finditer(r'(?<![A-Za-z])(?:\d+)?((?:[A-Z][a-z]?(?:_\{?\d+\}?|\d+)?|\((?:[A-Z][a-z]?(?:_\{?\d+\}?|\d+)?)+\)(?:_\{?\d+\}?)?)+)(?![a-z])', s):
        toks = re.findall(r'[A-Z][a-z]?', m.group(1))
        if toks and all(x in ELEMENTS for x in toks) and (len(toks) > 1 or re.search(r'\d', m.group(1))): n += 1
    return n


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    if not isinstance(L, dict): return
    fmt = L.get('format') or ''; seen = set(); board_all = []; arrows = 0

    def once(fn, where, msg):
        if (where, msg) not in seen: seen.add((where, msg)); fn(where, msg)

    for where, raw, it in _screen_texts(L):
        t = _clean(raw)
        if not t.strip(): continue
        on_board = it is not None
        if on_board: board_all.append(t)
        if ARROW.search(t): arrows += on_board

        # 1 · subscripts
        for w, kind in _flat_formulas(t):
            fixed = re.sub(r'(?<=[A-Za-z)\]])(\d+)', r'_\1', w)
            if kind == 'formula': once(err, where, f'"{w}" is typed flat: write the subscripts with _ ({fixed})')
            elif kind == 'bracket': once(err, where, f'"{w[-12:]}": the number after the bracket is typed flat: a subscript is _ ((CH_3)_2, [Co(NH_3)_6]Cl_3, [R]_0), a power or charge is ^ ([A]^2, [NiCl_4]^{{2−}})')
            else: once(warn, where, f'"{w}": if this is a formula write {fixed}; if it is carbon number {w[1:]} write C-{w[1:]}')

        # 2 · charges
        for m in re.finditer(r'[A-Za-z0-9\])][+−](?=$|[\s,.;:)\]|/])', t):
            once(err, where, f'"{t[max(0, m.start() - 5):m.end()].strip()}": a charge is a superscript: write ^{{…}} (Cu^{{2+}}, SO_4^{{2−}}, e^{{−}}, H^{{+}})')
        for m in re.finditer(r'\^(\d*[+−-])(?=[A-Za-z(\[])', t):
            once(err, where, f'"^{m.group(1)}" before "{t[m.end():m.end() + 1]}" will not show as a charge: put it in braces, ^{{{m.group(1).replace("-", "−")}}}')

        # 3 · markup the player cannot show without braces
        for m in re.finditer(r'_(?![{_])([A-Za-z0-9½]+)', t):
            prev, run = t[m.start() - 1:m.start()], m.group(1)
            if prev in ('_', '', ' '): continue
            if run[0].isdigit():
                if not re.match(r'[A-Za-z)\]]', prev): once(err, where, f'"{prev}_{run}" will not show as a subscript: after a Greek letter or a sign use braces ({prev}_{{{run}}})')
                elif re.fullmatch(r'\d[a-z]', run): once(err, where, f'"{prev}_{run}": only the digit becomes the subscript: write {prev}_{{{run}}} (t_{{2g}})')
                continue
            letters = re.match(r'[A-Za-z][A-Za-z0-9]*', run)
            if not letters: once(err, where, f'"_{run}" will not show as a subscript: write _{{{run}}}'); continue
            s = letters.group(0)
            if not re.match(r'[A-Za-zθλμρωΩΔ)\]]', prev): once(err, where, f'"{prev}_{s}" will not show as a subscript: after a Greek letter or ° use braces ({prev}_{{{s}}}), as in Λ_{{m}}, κ_{{1}}, E°_{{cell}}')
            elif len(s) >= 4: once(err, where, f'"_{s}" will not show as a subscript: four or more characters need braces (E_{{cell}}, Δ_{{mix}}H)')
            elif len(s) >= 2 and s.lower() not in KNOWN_SUB: once(warn, where, f'"_{s}": all of "{s}" becomes the subscript. If only "{s[0]}" is meant write _{{{s[0]}}}{s[1:]} (Δ_{{r}}G°, K_{{f}}w_2)')
        for m in re.finditer(r'\^(?!\{)(.{0,3})', t):
            rest = m.group(1)
            if re.match(r'\d*[+−-](?![\w(\[])', rest) or re.match(r'\d*[+−-]$', rest): continue           # a charge the player shows
            if re.match(r'\d*[+−-]', rest) and not re.match(r'[−-]\d', rest): continue                    # reported by rule 2
            if re.match(r'−\d', rest): once(err, where, f'"^{rest.strip()}" will not show as a power: a negative power needs braces (10^{{−2}}, mol^{{−1}})')
            elif re.match(r'-\d', rest): once(warn, where, f'"^{rest.strip()}": write the power with braces and the minus sign: ^{{−{rest[1]}}}')
            elif re.match(r'\d', rest): continue
            else: once(err, where, f'"^{rest.strip()}" will not show as a power: a letter or a longer power needs braces ([A]^{{x}}, 2^{{y}}, e^{{−Ea/RT}})')

        # 4 · units
        for m in re.finditer(r'(?:×\s?10|\b(?:mol|kg|cm|dm|L|K|s|g|min|atm|bar|J|kJ))[-−]\d', t):
            once(err, where, f'"{m.group(0)}": a negative power is a superscript: write {re.sub(r"[-−](?=[0-9])", "^{−", m.group(0))}}} (10^{{−2}}, mol^{{−1}}, K^{{−1}})')
        for m in re.finditer(r'\b(?:cm|dm|m)([23])\b', t):
            once(err, where, f'"{m.group(0)}": write {m.group(0)[:-1]}^{m.group(1)}')
        for m in re.finditer(r'\b(?:g|mg|kg|mol|kJ|J|S|L|mL)\s?/\s?(?:mol|L|mL|kg|K|cm|s|min|g)\b', t):
            once(warn, where, f'"{m.group(0)}": the teachers write units in index form, with no slash (g mol^{{−1}}, mol L^{{−1}}, J K^{{−1}} mol^{{−1}})')

        # 5 · equations
        if re.search(r'-{1,2}>|=>|<-{1,2}>?|<=>', t): once(err, where, 'typed arrow: write → (with conditions: \\to{reagent}{condition}); an equilibrium is \\eq{}{}')
        if on_board and it.get('type') in ('write', 'point', 'row', 'note'):
            if not ARROW.search(t) and t.count('=') == 1 and ' + ' in t and '×' not in t and '÷' not in t:
                left, right = t.split('=')
                if ' + ' in left and _formula_count(left) >= 2 and _formula_count(right) >= 1 and not re.search(r'\d\.\d', t):
                    once(err, where, f'"{t[:34]}…": an equation needs an arrow, not "=": reactants → products')
            tail = re.search(r'\(([^()]*)\)\s*$', t)
            if re.search(r'→|⟶', t) and (CONDITION.search(t) or (tail and _formula_count(tail.group(1)) >= 1 and not re.search(r'→|⟶', tail.group(1)) and len(tail.group(1)) <= 24 and t.rstrip()[:-len(tail.group(0).strip())].rstrip()[-1:] not in ('=', '+'))):
                once(warn, where, 'the condition sits in brackets after the equation: write it on the arrow, \\to{conc. H_2SO_4}{413 K} (reagent above, temperature below)')

        # 6 · cell notation and state symbols
        if re.search(r'[\w})\]+−]\((?:S|L|G|AQ|Aq)\)', t): once(err, where, 'state symbols are small letters, with no space before them: Zn(s), H_2O(l), O_2(g), Cu^{2+}(aq)')
        bars = len(re.findall(r'(?<!\|)\|(?!\|)', t))
        if '||' in t or '‖' in t or bars >= 2:
            if bars >= 2 and '||' not in t and '‖' not in t and re.search(r'[A-Z][a-z]?(?:\^|\(s\)|\d)', t): once(warn, where, 'cell notation: the salt bridge is a double line ||, between the two half-cells (anode on the left)')
            elif ('||' in t or '‖' in t) and not re.search(r'\((?:s|aq|g|l)\)|\d\s?M\)', t): once(warn, where, 'cell notation: write the states or concentrations, as in Mg(s) | Mg^{2+}(1.0 M) || Cu^{2+}(1.0 M) | Cu(s)')

        # 7 · names, hybridisation, configurations
        m = re.search(METAL + r' \((?:0|I{1,3}|IV|VI{0,2})\)', t, re.I)
        if m: once(err, where, f'"{m.group(0)}": no space before the oxidation state: {m.group(0).replace(" (", "(")}')
        if re.search(r'(?:di|tri|tetra|penta|hexa)amine[a-z]+\(', t, re.I): once(err, where, 'in a complex NH_3 is "ammine" (double m): hexaamminecobalt(III) chloride')
        m = re.search(r'(chloro|bromo|cyano|hydroxo)(?!ido)[a-z]*\((?:0|I{1,3}|IV|VI?)\)', t, re.I)
        if m: once(err, where, f'"{m.group(0)}": anionic ligands end in -ido (chlorido, bromido, cyanido, hydroxido), as in tetrachloridopalladate(II)')
        m = re.search(r'\b(?:d2sp3|sp3d2|sp3d|dsp2|sp[23])\b|\b[1-7][spdf]\d{1,2}\b|\bt2g\b|\beg\d\b', t)
        if m: once(err, where, f'"{m.group(0)}": write the powers and subscripts: d^2sp^3, sp^3, 3d^5, t_{{2g}}^5 e_g^0')
        if re.search(r'\bSN[12]\b', t): once(warn, where, 'write S_{N}1 / S_{N}2: N is a subscript')

        # 8 · numericals (per text)
        if re.search(r'°\s?K\b', t): once(err, where, 'kelvin has no degree sign: 298 K')
        if on_board and it.get('type') == 'write' and t.lstrip().startswith('∴') and fmt == 'numerical':
            if re.search(r'=\s*[+−-]?\d[\d.,]*(?:\s*×\s*10\^\{[−-]?\d+\})?\s*$', t) and not re.search(r'\b(?:order|molecularity|x|y|n|i|α|log|pH|number|factor|ratio|times|valency|ions?|electrons?)\b', t, re.I):
                once(warn, where, 'the ∴ answer line ends in a bare number: add the unit (S cm^2 mol^{−1}, atm, K, kJ mol^{−1}); the last mark needs it')

    # ---- whole-lesson rules
    if not (L.get('sections') or []): return
    board = '\n'.join(board_all)
    if fmt == 'reaction' and not arrows:
        err('lesson', 'a "reaction" answer shows no equation on the board: write each step on its own line with → or \\to{reagent}{condition}')
    if fmt == 'numerical':
        if not re.search(r'(?m)^\s*∴', board): warn('lesson', 'no "∴" line on the copy: the teachers close every numerical part with "∴ answer with unit"')
        q = ' '.join(_question(L))
        if re.search(r'\d\s?°C', q) and re.search(r'\bR\s?=|0\.082|8\.314|osmotic|rate constant|activation energy|Nernst|\bK_?H\b', q) and not re.search(r'\d{3}(?:\.\d+)?\s?K\b', board):
            warn('lesson', 'the question gives the temperature in °C but the copy never shows kelvin: write the conversion in the Given (T = 25 °C = 298 K)')
