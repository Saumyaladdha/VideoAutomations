"""Accountancy: rules only this subject has (run by validate.py after the shared checks).

1. account    both sides add up to the totals, the two totals are equal, debit rows start "To", credit rows "By",
              an inner column adds up to its outer figure
2. journal    every entry: Dr. total = Cr. total, a narration that starts "Being", "A/c" after each account name, never "By"
3. amounts    every amount cell uses Indian commas (2,00,000, never 200,000 or 200000)
4. statement  a row whose cells carry "Dr." and "Cr." must balance (1,500 Dr. + 300 Dr. = 1,800 Cr.)
5. P&L Appropriation A/c   no charge in it (interest on a partner's loan, rent), each item on its own side, the period line
6. Capital A/cs            drawings on the debit side; interest on capital, salary, commission, profit on the credit side
7. marks      in a "table" answer most marks sit on the journal / account / statement, as in the teachers' bank; no Given block
8. options    amounts offered in an ask all carry the rupee sign, or none does

Standard library only."""
import re
from decimal import Decimal, InvalidOperation

MARKS = {'½': 0.5, '1½': 1.5, '2½': 2.5, '3½': 3.5, '4½': 4.5}
NUM = re.compile(r'\d[\d,]*(?:\.\d+)?')
INDIAN = re.compile(r'(?:\d{1,3}|\d{1,2}(?:,\d{2})*,\d{3})(?:\.\d+)?')
EMPTY = {'', '–', '—', '-', '−', 'nil', 'n.a.'}


def s(x):
    return '' if x is None else str(x)


def amount(x):
    """'₹ 1,76,250' → Decimal(176250); '1,500 Dr.' → 1500; '', '–', 'Nil' → 0; not an amount → None."""
    t = s(x).replace('₹', '').strip()
    if t.lower() in EMPTY:
        return Decimal(0)
    m = re.fullmatch(r'\(?\s*(\d[\d,]*(?:\.\d+)?)\s*\)?\s*(?:Dr\.?|Cr\.?)?', t)
    if not m:
        return None
    try:
        return Decimal(m.group(1).replace(',', ''))
    except InvalidOperation:
        return None


def bad_commas(x, years=False):
    """The first number in x that is not written with Indian commas, or None. With years=True a bare year (2025) is let through."""
    for m in NUM.finditer(s(x)):
        n = m.group(0).rstrip(',')
        if years and re.fullmatch(r'(19|20)\d\d', n):
            continue
        if not INDIAN.fullmatch(n):
            return n
    return None


def ind(n):
    """176250 → '1,76,250': amounts in messages are written the Indian way too."""
    n = Decimal(n); whole, _, frac = format(abs(n), 'f').partition('.')
    head, tail = whole[:-3], whole[-3:]
    while head:
        tail = head[-2:] + ',' + tail; head = head[:-2]
    return ('-' if n < 0 else '') + tail + ('.' + frac if frac.strip('0') else '')


def mval(m):
    m = s(m).strip()
    if m in MARKS:
        return MARKS[m]
    try:
        return float(m)
    except ValueError:
        return sum(MARKS.get(p.strip(), 0) for p in m.split('+'))


def items(L):
    """Every board item with a readable place name."""
    for i, sec in enumerate(L.get('sections') or []):
        if not isinstance(sec, dict):
            continue
        for sc in sec.get('scenes') or []:
            if not isinstance(sc, dict):
                continue
            for it in sc.get('board') or []:
                if isinstance(it, dict):
                    yield f"section {i + 1} scene {sc.get('id', '?')} {it.get('type', '?')}", it


def pairs(rows):
    """Account rows as (particulars, amount) pairs; a short or odd row never crashes the check."""
    out = []
    for r in rows or []:
        r = list(r) if isinstance(r, (list, tuple)) else [r]
        out.append((s(r[0]).strip() if r else '', s(r[1]).strip() if len(r) > 1 else ''))
    return out


def is_sub(p):
    return p.startswith('›') or p.startswith('  ')


def check_side(w, name, rows, word, err, warn):
    """One side of an account: the prefix of each row, Indian commas, an inner column against its outer figure. Returns the side's total."""
    total, inner, group = Decimal(0), [], None
    for i, (p, a) in enumerate(rows):
        if a and amount(a) is None:
            err(w, f'{name} row {i + 1}: "{a}" is not an amount; write figures with Indian commas (1,76,250) or leave the cell empty')
        elif a and bad_commas(a):
            err(w, f'{name} row {i + 1}: write {bad_commas(a)} with Indian commas (2,00,000, never 200,000 or 200000)')
        total += amount(a) or 0
        if p and not is_sub(p) and not re.match(word + r'\b', p):
            err(w, f'{name} row {i + 1} "{p[:28]}": every row on the {name} starts with "{word}" (start a sub-line with ›)')
        # inner column: "› Aarav 48,000" lines with an empty amount cell, the outer figure on the last of them
        if not is_sub(p):
            inner, group = [], p
            continue
        m = re.search(r'(\d[\d,]*)\s*\)?\s*$', p)
        if m and '=' not in p and not re.search(r'[−–+-]\s*\d[\d,]*\s*\)?\s*$', p):
            inner.append(Decimal(m.group(1).replace(',', '')))
        if a and len(inner) > 1 and amount(a) is not None and sum(inner) != amount(a):
            warn(w, f'{name}, under "{s(group)[:28]}": the inner figures add up to {ind(sum(inner))} but the outer column shows {a}; make them agree')
    return total


def check_capital(w, it, err, warn):
    """Partners' Capital (or Current) Accounts with a column per partner: every partner's debit column and credit column add up to
    that partner's totals, and the two totals of a partner are equal."""
    P = it.get('partners') or []; title = s(it.get('title')) or "Partners' Capital Accounts"; tot = it.get('total') or []
    if len(tot) != 2 or any(len(t or []) != len(P) for t in tot):
        err(w, f'"{title}": give "total": [[debit total of each partner], [credit total of each partner]] ({len(P)} amounts on each side)'); return
    for side, word, key, ti in (('debit', 'To', 'dr', 0), ('credit', 'By', 'cr', 1)):
        rows = it.get(key) or []
        for r in rows:
            if len(r) != len(P) + 1: err(w, f'"{title}": the {side} row "{s(r[0])[:30]}" needs the particulars and {len(P)} amounts (use "–" for an empty one)')
            elif not s(r[0]).lstrip('› ').startswith(word): warn(w, f'"{title}": a {side} row starts with "{word}": "{s(r[0])[:30]}"')
        for j, name in enumerate(P):
            col = sum((amount(r[j + 1]) or 0) for r in rows if len(r) == len(P) + 1); t = amount(tot[ti][j])
            if t is None: err(w, f'"{title}": the {side} total of {name} must be an amount such as 7,18,600')
            elif col != t: err(w, f'"{title}": {name}\'s {side} column adds up to {ind(col)}, not {tot[ti][j]}; recompute the rows or the total')
    for j, name in enumerate(P):
        a, b = amount(tot[0][j]), amount(tot[1][j])
        if a is not None and b is not None and a != b: err(w, f'"{title}": {name}\'s debit total {tot[0][j]} and credit total {tot[1][j]} differ; balance the account with "To Balance c/d" before totalling')

def check_account(w, it, err, warn):
    if it.get('partners'): return check_capital(w, it, err, warn)        # a column per partner (Partners' Capital / Current Accounts)
    title = s(it.get('title'))
    dr, cr = pairs(it.get('dr')), pairs(it.get('cr'))
    dsum = check_side(w, 'debit side', dr, 'To', err, warn)
    csum = check_side(w, 'credit side', cr, 'By', err, warn)
    tot = it.get('total')
    if not tot:
        err(w, f'"{title}": an account is closed with totals on both sides; add "total": [debit total, credit total]')
    else:
        tot = list(tot) if isinstance(tot, (list, tuple)) else [tot]
        td, tc = amount(tot[0]), amount(tot[1] if len(tot) > 1 and tot[1] is not None else tot[0])
        if td is None or tc is None:
            err(w, f'"{title}": the totals must be amounts such as 3,24,500')
        else:
            if td != tc:
                err(w, f'"{title}": the debit total {tot[0]} and the credit total differ; an account is balanced before it is totalled (add "To/By Balance c/d")')
            if dsum != td:
                err(w, f'"{title}": the debit side adds up to {ind(dsum)}, not {tot[0]}; recompute the rows or the total')
            if csum != tc:
                err(w, f'"{title}": the credit side adds up to {ind(csum)}, not its total {ind(tc)}; recompute the rows or the total')
            for t in tot:
                if bad_commas(t):
                    err(w, f'"{title}": write the total {t} with Indian commas')
    if title and not re.search(r'A/c|Accounts?\b', title):
        warn(w, f'title "{title}": name the account in full, ending "Account" or "A/c"')
    profit_row = re.compile(r'^(To|By)\s+(Net\s+)?(Profit|Loss)\b', re.I)       # "By Profit and Loss A/c (Net Profit after …)" may name anything
    D = [p for p, _ in dr if not profit_row.match(p)]
    C = [p for p, _ in cr if not profit_row.match(p)]
    find = lambda rx, rows: next((m.group(0) for m in (re.search(rx, p, re.I) for p in rows) if m), None)
    if re.search(r'Appropriation', title, re.I):
        # 5. the Profit and Loss Appropriation Account
        if not re.match(r'for the (year|period|half[- ]year|quarter|\d+ months)', s(it.get('period')), re.I):
            warn(w, 'a Profit and Loss Appropriation Account carries the line "for the year ended 31st March, 2025" under its title: give it in "period"')
        m = find(r"Interest on .*Loan|\bRent\b", D + C)
        if m:
            err(w, f'"{m}" is a charge against profit, not an appropriation: deduct it in a working note and bring the net profit after it into this account')
        if find(r'Interest on Drawings', D):
            err(w, 'interest on drawings is income of the firm: write "By Interest on Drawings" on the credit side of the Appropriation Account')
        m = find(r'Interest on Capital|Salary|Commission|Reserve', C)
        if m:
            err(w, f'"{m}" is an appropriation: write it on the debit side ("To …") of the Appropriation Account')
    elif re.search(r'Capital|Current', title, re.I):
        # 6. partners' capital and current accounts
        m = find(r'Interest on Capital|Salary|Commission', D)
        if m:
            err(w, f'"{m}" adds to the partner\'s capital: write it on the credit side ("By …") of the Capital Account')
        if find(r'Drawings', C):
            err(w, 'drawings and interest on drawings reduce the capital: write them on the debit side ("To …") of the Capital Account')
        if find(r'Interest on .*Loan', D + C):
            err(w, "interest on a partner's loan is credited to the partner's Loan A/c, not the Capital Account: take the row out")


def check_journal(w, it, err, warn):
    for n, e in enumerate(it.get('entries') or []):
        if not isinstance(e, dict):
            continue
        ew = f'{w} entry {n + 1}'
        dr = cr = Decimal(0)
        for ln in e.get('lines') or []:
            if not isinstance(ln, dict):
                continue
            t = re.sub(r'\s*\.*\s*Dr\.?$', '', s(ln.get('t'))).strip()
            for side in ('dr', 'cr'):
                v = ln.get(side)
                if v is None or s(v).strip() == '':
                    continue
                a = amount(v)
                if a is None:
                    err(ew, f'"{v}" is not an amount; write figures only, with Indian commas')
                    continue
                if bad_commas(v):
                    err(ew, f'write {bad_commas(v)} with Indian commas (2,00,000, never 200,000 or 200000)')
                if side == 'dr':
                    dr += a
                else:
                    cr += a
            if re.match(r'By\b', t):
                err(ew, f'"{t[:30]}": a journal never uses "By"; the credit line starts with "To" (the block adds it)')
            name = re.sub(r'^To\s+', '', t)
            if name and not re.search(r'A/c\b', name) and not re.search(r'(Ltd\.?|Limited|& Co\.?|Bros\.?)$', name):
                warn(ew, f'"{name[:30]}": write "A/c" after the account name (Bank A/c, Mala\'s Capital A/c); only a vendor\'s name such as "Madura Ltd." stays as it is')
        if dr != cr:
            err(ew, f'the debit lines add up to {ind(dr)} and the credit lines to {ind(cr)}; every entry must balance, so recompute the amounts')
        elif dr == 0:
            err(ew, 'the entry has no amounts; give "dr" on the debit lines and "cr" on the credit lines')
        nar = s(e.get('narration')).strip().strip('()').strip()
        if not nar:
            err(ew, 'every entry ends with its narration in brackets: add "narration": "Being …"')
        elif not nar.startswith('Being '):
            err(ew, f'the narration "{nar[:30]}…" must start with "Being" (Being interest on drawings omitted, now adjusted)')


def check_table(w, it, err, warn):
    if it.get('kind') == 'compare':
        return
    for n, r in enumerate(it.get('rows') or []):
        cells = r.get('cells') if isinstance(r, dict) else r
        if not isinstance(cells, (list, tuple)):
            continue
        dr = cr = Decimal(0)
        sided = 0
        for c in cells[1:]:
            c = s(c).strip()
            if amount(c) is None or not re.search(r'\d', c):
                continue
            if bad_commas(c):
                err(w, f'row {n + 1}: write {bad_commas(c)} with Indian commas (2,00,000, never 200,000 or 200000)')
            if re.search(r'Dr\.?$', c):
                dr += amount(c); sided += 1
            elif re.search(r'Cr\.?$', c):
                cr += amount(c); sided += 1
        # 4. a statement row that shows both sides must balance
        if sided >= 2 and dr and cr and dr != cr:
            err(w, f'row {n + 1} "{s(cells[0])[:28]}": the Dr. cells add up to {ind(dr)} and the Cr. cells to {ind(cr)}; a row of a net-effect statement must balance')


def check(L, err, warn):
    """L is the lesson (dict). err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
    if not isinstance(L, dict):
        return
    on_format = total = 0.0
    has_given = False
    for w, it in items(L):
        t = it.get('type')
        if t == 'account':
            check_account(w, it, err, warn)
        elif t == 'journal':
            check_journal(w, it, err, warn)
        elif t == 'table':
            check_table(w, it, err, warn)
        elif t == 'given':
            has_given = True
        if it.get('mark') and t != 'mark':
            v = mval(it.get('mark'))
            total += v
            if t in ('account', 'journal', 'table', 'reveal'):
                on_format += v
    # 7. where the marks sit
    if L.get('format') == 'table':
        if total and on_format < 0.5 * total:
            warn('lesson', f'only {on_format:g} of {total:g} marks sit on the journal, account or statement; in the teachers\' answers the format earns at least half (5 of 6, 2½ of 4, 2 of 3): move marks from the working notes to the "reveal" of the totals')
        if has_given:
            warn('lesson', 'an Accountancy format answer has no Given / To find block: open the copy with "Working Note 1:" or "Step 1:" as a heading')
    # 8. options of an ask
    for i, sec in enumerate(L.get('sections') or []):
        for sc in (sec.get('scenes') or []) if isinstance(sec, dict) else []:
            a = sc.get('ask') if isinstance(sc, dict) else None
            if not isinstance(a, dict):
                continue
            opts = [s(o.get('t')) for o in a.get('options') or [] if isinstance(o, dict)]
            money = [o for o in opts if amount(o) is not None and re.search(r'\d{3}', o)]
            if money and 0 < sum('₹' in o for o in money) < len(money):
                warn(f"section {i + 1} scene {sc.get('id', '?')} ask", 'some amounts among the options carry ₹ and some do not; write every one the same way (₹ 30,000), so no option stands out')
            for o in opts:
                if bad_commas(o, years=True):
                    warn(f"section {i + 1} scene {sc.get('id', '?')} ask", f'option "{o}": write {bad_commas(o, years=True)} with Indian commas (2,00,000, never 200,000 or 200000)')
