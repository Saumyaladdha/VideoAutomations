#!/usr/bin/env python3
"""Figures `three`, `expand` and `minor` for c12-math-determinants-01 (fig_adj.py makes `adj`).

Redrawn on 21 December 2026 for the figure rule of the teachers' review: plain diagrams only. The shop scene (shelf, pen,
bag, instrument box, price tags, printed receipts) is gone; every shape now carries something from the question, and
nothing covers anything: a deleted row and column are a pale band BEHIND the numbers (no line is drawn through a number),
every label has its own free place, and what comes later (the signs, a working line) has a place that is empty before.

usage: python3 lessons/maths/c12-math-determinants-01/fig_scene.py            # checks, writes fig_<name>.svg

Every number comes from the bills in the question; nothing is typed in twice.

three   the three bills side by side, as the question gives them (sections `read` and `part1`):
          gau vik ank   one bill each: the name, the three counts, the amount paid
          tx ty tz      the top row: 1 pen = ₹ x, 1 bag = ₹ y, 1 box = ₹ z
        The bills stand side by side (each bill reads downward) so that the matrix A cannot be read off the picture:
        in A each bill is a ROW.
expand  |A| along row 1 (section `part2`): grid (|A| = and the nine numbers, there from the start), sg1 (signs + − +),
        for j = 1, 2, 3: h1j (the 4 numbers left, highlighted) + x1j (row 1 and column j as a pale band behind the
        numbers, and the minor written on the right with its working)
minor   cofactors (section `cof`): grid of A (there), sr1 sr2 sr3 (the rows of the sign pattern, each with its own three
        cells; sr1 carries the title), h/x for every cell as in `expand`. The working of each cofactor is a written
        line on the board ("A21 = −(3×4−1×2) = −(12−2) = −10"), not a label on the figure.
"""
import os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
BILLS = [('Gautam', (5, 3, 1), 160), ('Vikram', (2, 1, 3), 190), ('Ankur', (1, 2, 4), 250)]
A = [list(b[1]) for b in BILLS]
B = [b[2] for b in BILLS]
ITEMS = [('pen', 'pens', 1), ('bag', 'bags', 2), ('box', 'boxes', 5)]      # name, plural, colour
PEOPLE_C = [6, 7, 8]                                                    # teal, gold, pink
LET = 'xyz'
FS = 19
assert A == [[5, 3, 1], [2, 1, 3], [1, 2, 4]] and B == [160, 190, 250]

def minor(m, i, j):
    r = [x for k, x in enumerate(m) if k != i]
    s = [[x for k, x in enumerate(row) if k != j] for row in r]
    return s
def det2(s): return s[0][0] * s[1][1] - s[0][1] * s[1][0]
assert sum((-1) ** j * A[0][j] * det2(minor(A, 0, j)) for j in range(3)) == -22
COF = [[(-1) ** (i + j) * det2(minor(A, i, j)) for j in range(3)] for i in range(3)]
assert COF == [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]          # the teachers' model answer
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def T(x, y, s, cls='lb', anchor='middle', extra=''):
    return f'<text class="{cls}" x="{n1(x)}" y="{n1(y)}" text-anchor="{anchor}"{extra}>{s}</text>'
TOP = 14   # empty band above each drawing: the player's "Earlier boards" chip sits over the top centre of the board
def svg_open(h, label): return f'<svg viewBox="0 {-TOP} 400 {h + TOP}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'

# ------------------------------------------------------------------ three: the bills side by side
def three():
    H = 180; o = [svg_open(H, 'The three bills side by side. Gautam: 5 pens, 3 bags, 1 box, paid 160 rupees. Vikram: 2 pens, 1 bag, '
                              '3 boxes, paid 190 rupees. Ankur: 1 pen, 2 bags, 4 boxes, paid 250 rupees. One pen costs x, one bag y, one box z')]
    CX = [72, 200, 328]; TOP, BOT, HALF = 38, 171, 56
    for part, (name, counts, tot), pc, cx in zip(('gau', 'vik', 'ank'), BILLS, PEOPLE_C, CX):
        rows = ''.join(T(cx, 85 + 25 * k, f'{c} {it if c == 1 else pl}', f'lb t{ic}') for k, (c, (it, pl, ic)) in enumerate(zip(counts, ITEMS)))
        o.append(f'<g data-p="{part}"><path class="ln thin" d="M{cx - HALF + 6} {TOP}H{cx + HALF - 6}Q{cx + HALF} {TOP} {cx + HALF} {TOP + 6}V{BOT - 6}'
                 f'Q{cx + HALF} {BOT} {cx + HALF - 6} {BOT}H{cx - HALF + 6}Q{cx - HALF} {BOT} {cx - HALF} {BOT - 6}V{TOP + 6}Q{cx - HALF} {TOP} {cx - HALF + 6} {TOP}Z"/>'
                 + T(cx, 60, name, f'lb t{pc}') + rows + T(cx, 160, f'paid ₹ {tot}') + '</g>')
    for part, l, (it, pl, ic), cx in zip(('tx', 'ty', 'tz'), LET, ITEMS, CX):
        o.append(f'<g data-p="{part}">' + T(cx, 24, f'1 {it} = ₹ {l}', f'lb t{ic}') + '</g>')
    o.append('</svg>')
    return ''.join(o), H

# ------------------------------------------------------------------ a determinant grid; a deleted row and column are bands behind it
def grid(gx, gy, cw, ch, before=''):
    """the values of A between determinant bars; returns svg and centre helpers"""
    cx = lambda j: gx + cw * (j + .5); cy = lambda i: gy + ch * (i + .5)
    bars = f'<path class="ln" d="M{gx - 6} {gy - 2}V{gy + 3 * ch + 2}M{gx + 3 * cw + 6} {gy - 2}V{gy + 3 * ch + 2}"/>'
    vals = ''.join(T(cx(j), cy(i) + 6.5, A[i][j]) for i in range(3) for j in range(3))
    return f'<g data-p="grid" data-on>{before}{bars}{vals}</g>', cx, cy

def cross(gx, gy, cw, ch, i, j):
    """(the four cells left, highlighted; the deleted row and column as pale bands). Both lie BEHIND the numbers."""
    hi = ''.join(f'<rect class="hi" x="{gx + cw * c + 4}" y="{gy + ch * r + 4}" width="{cw - 8}" height="{ch - 8}" rx="5"/>'
                 for r in range(3) for c in range(3) if r != i and c != j)
    band = (f'<rect class="f4" x="{gx}" y="{gy + ch * i + 5}" width="{3 * cw}" height="{ch - 10}" rx="5"/>'
            f'<rect class="f4" x="{gx + cw * j + 7}" y="{gy}" width="{cw - 14}" height="{3 * ch}" rx="5"/>')
    return hi, band

def expand():
    H = 168; GX, GY, CW, CH = 84, 44, 46, 36
    o = [svg_open(H, 'The determinant of A expanded along row 1: signs plus, minus, plus; for each element its row and column are shaded '
                     'and the four numbers left make its minor, written on the right')]
    his, xs = [], []
    for j in range(3):
        hi, band = cross(GX, GY, CW, CH, 0, j)
        m = minor(A, 0, j)
        rx, ry = 278, 50                                     # the minor, written on the right
        right = (f'<path class="ln" d="M{rx} {ry}V{ry + 64}M{rx + 76} {ry}V{ry + 64}"/>'
                 + ''.join(T(rx + 20 + 36 * c, ry + 24 + 30 * r, m[r][c]) for r in range(2) for c in range(2))
                 + T(rx + 38, ry + 96, f'= {m[0][0]}×{m[1][1]} − {m[0][1]}×{m[1][0]}', 'lb t4'))
        his.append(f'<g data-p="h1{j + 1}">{hi}</g>'); xs.append(f'<g data-p="x1{j + 1}">{band}{right}</g>')
    g, cx, cy = grid(GX, GY, CW, CH, T(GX - 18, GY + 1.5 * CH + 6.5, '|A| =', 'lb b', 'end'))
    o += xs + his + [g]
    o.append('<g data-p="sg1">' + ''.join(T(cx(j), GY - 12, s, f'lb {c}') for j, (s, c) in enumerate([('+', 't3'), ('−', 't4'), ('+', 't3')])) + '</g>')
    o.append('</svg>')
    return ''.join(o), H

SIGN = lambda i, j: '+' if (i + j) % 2 == 0 else '−'
def minorfig():
    H = 164; SX, GX, GY, CW, CH = 40, 236, 44, 44, 36
    o = [svg_open(H, 'Left: the sign pattern of the cofactors, row by row. Right: A with one row and one column shaded; the four numbers left make the minor')]
    sx = lambda j: SX + CW * (j + .5)
    his, xs = [], []
    for i in (0, 1, 2):
        for j in range(3):
            hi, band = cross(GX, GY, CW, CH, i, j)
            his.append(f'<g data-p="h{i + 1}{j + 1}">{hi}</g>'); xs.append(f'<g data-p="x{i + 1}{j + 1}">{band}</g>')
    g, cx, cy = grid(GX, GY, CW, CH, T(GX + 1.5 * CW, 26, 'A', 'lb b'))
    # each row of the sign pattern comes with its own three cells, so no cell is ever drawn empty
    for i in range(3):
        y0 = GY + CH * i
        frame = (f'<path class="ln thin" style="stroke-opacity:.25" d="M{SX} {y0}H{SX + 3 * CW}V{y0 + CH}H{SX}Z'
                 + ''.join(f'M{SX + CW * k} {y0}V{y0 + CH}' for k in (1, 2)) + '"/>')
        o.append(f'<g data-p="sr{i + 1}">' + (T(SX + 1.5 * CW, 26, 'Signs', 'lb b') if i == 0 else '') + frame
                 + ''.join(T(sx(j), y0 + CH * .5 + 7, SIGN(i, j), 'lb ' + ('t3' if SIGN(i, j) == '+' else 't4')) for j in range(3)) + '</g>')
    o += xs + his + [g]
    o.append('</svg>')
    return ''.join(o), H

FIGS = {'three': three, 'expand': expand, 'minor': minorfig}

def check(name, svg, H):
    bad = []; ok = lambda c, m: None if c else bad.append(m)
    root = ET.fromstring(svg.replace(' data-on>', ' data-on="">'))
    ns = '{http://www.w3.org/2000/svg}'
    ok(150 <= H <= 240, 'height out of 150..240')
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\(|<image|<defs|Gradient|[ऀ-ॿ]', svg), 'forbidden content, or a picture instead of a plain diagram')
    if name != 'three':                                                # every band and highlight lies behind the numbers of its grid
        order = svg.index('data-p="grid"')
        ok(all(m.start() < order for m in re.finditer(r'<rect ', svg)), f'{name}: a band or a highlight is drawn after the numbers, so it would lie over them')
    rows = []
    for t in root.iter(ns + 'text'):
        s = ''.join(t.itertext()); x, y = float(t.get('x')), float(t.get('y'))
        ok('-' not in s, f'hyphen as minus in {s!r}')
        w = 0.5 * FS * len(s); a = t.get('text-anchor')
        x0 = x - w / 2 if a == 'middle' else (x - w if a == 'end' else x)
        ok(8 <= x0 and x0 + w <= 392 and y - 14 >= 8 - 4 and y + 5 <= H - 8 + 1, f'{name}: text {s!r} at {x},{y} near the edge')
        rows.append((s, x0, y - 0.68 * FS, x0 + w, y + 0.2 * FS))
    if name == 'three':                                                # every label 8 units or more from the next (6 px on a 360 px phone)
        for i, a in enumerate(rows):
            for b in rows[i + 1:]:
                gap = max(b[1] - a[3], a[1] - b[3], b[2] - a[4], a[2] - b[4])
                ok(gap >= 8, f'three: {a[0]!r} and {b[0]!r} are only {gap:.1f} apart')
    return bad

def check_numbers(figs):
    """the bills on the figure say exactly the question's numbers"""
    bad = []
    for k, (name, counts, tot) in enumerate(BILLS):
        if name not in figs['three'] or f'paid ₹ {tot}<' not in figs['three']: bad.append(f'three: {name} or {tot} missing')
        for c, (it, pl, ic) in zip(counts, ITEMS):
            if figs['three'].count(f'>{c} {it if c == 1 else pl}<') < 1: bad.append(f'three: {c} {pl} missing')
    for j in range(3):
        m = minor(A, 0, j)
        if f'>= {m[0][0]}×{m[1][1]} − {m[0][1]}×{m[1][0]}<' not in figs['expand']: bad.append(f'minor {j} wrong')
    assert [m for m in [det2(minor(A, 0, j)) for j in range(3)]] == [-2, 5, 3]
    return bad

if __name__ == '__main__':
    out, bad = {}, []
    for n, f in FIGS.items():
        s, H = f(); out[n] = s; bad += check(n, s, H)
    bad += check_numbers(out)
    if bad:
        print('NOT written:'); [print('  -', b) for b in bad]; sys.exit(1)
    for n, s in out.items(): open(os.path.join(HERE, f'fig_{n}.svg'), 'w', encoding='utf-8').write(s + '\n')
    print('wrote', ', '.join(f'fig_{n}.svg' for n in out))
