#!/usr/bin/env python3
"""Figure `adj` for c12-math-determinants-01: the nine cofactors of A in their own places (left grid)
and the grid of adj A being filled (right grid). Rows of cofactors become columns of adj A.

usage: python3 lessons/maths/c12-math-determinants-01/fig_adj.py            # checks the maths, writes fig_adj.svg
       python3 lessons/maths/c12-math-determinants-01/fig_adj.py --write    # ... and puts the SVG into lesson.json -> figures.adj

Everything is computed from A = [[5,3,1],[2,1,3],[1,2,4]]; no value is typed in by hand.

Parts, in the order Sir names them:
  cof            left grid "Cofactors": matrix brackets, title, index labels 1 2 3, the nine cofactors (there from the start).
                 Each value has its own extra name l11 ... l33 (data-p="cof l12") so one cell can pulse.
  adj            right grid "adj A": matrix brackets, title, index labels, nine empty cells (there from the start)
  diag           the diagonal of adj A: the three cofactors that stay in their places
  corn           the corner pair that change places: A13 goes to row 3, column 1; A31 goes to row 1, column 3
  h12            yellow highlight behind A12 in the LEFT grid (row 1, column 2)
  q              dashed outlines on the three tappable cells of adj A
  v21            A12 written in adj A at row 2, column 1, in green (only on the right answer)
  rest           the last three values of adj A

Tappable cells (data-pick), on the right grid only: c12, c21 (the right answer), c32.
The fourth empty cell, (2,3), is not offered: the player's pick card lists every option, and with four
the last one is cut off at 390 x 844 (plan.md, Needs). No empty cell holds a value until `v21` and `rest` are shown.

In the file the highlight `h12` is written before the left grid's values so that it lies BEHIND the number;
every other part is written in the order above.
"""
import json, os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
A = [[5, 3, 1], [2, 1, 3], [1, 2, 4]]

# ---------------- the maths
def minor(m, i, j):
    r = [x for k, x in enumerate(m) if k != i]
    s = [[x for k, x in enumerate(row) if k != j] for row in r]
    return s[0][0] * s[1][1] - s[0][1] * s[1][0]
COF = [[(-1) ** (i + j) * minor(A, i, j) for j in range(3)] for i in range(3)]      # COF[i][j] = A_(i+1)(j+1)
ADJ = [[COF[j][i] for j in range(3)] for i in range(3)]                              # transpose of the cofactor grid
DET = sum(A[0][j] * COF[0][j] for j in range(3))                                     # expansion along row 1
PROD = [[sum(A[i][k] * ADJ[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

DIAG = [(i, i) for i in range(3)]                    # cells of adj A filled by `diag`
CORN = [(2, 0), (0, 2)]                              # cells of adj A filled by `corn`, in the order Sir says them
EMPTY = [(i, j) for i in range(3) for j in range(3) if (i, j) not in DIAG + CORN]    # still empty before the ask
ASK = (0, 1)                                         # the cofactor asked about: A12, in the LEFT grid
ANS = (ASK[1], ASK[0])                               # where it goes in adj A: row 2, column 1
REST = [c for c in EMPTY if c != ANS]
PICKS = [(0, 1), (1, 0), (2, 1)]                     # the cells offered for the tap: no transpose, the answer, only the row moved
key = lambda c: f'{c[0] + 1}{c[1] + 1}'

assert COF == [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]], COF
assert ADJ == [[-2, -10, 8], [-5, 19, -13], [3, -7, -1]], ADJ
assert DET == -22, DET
assert PROD == [[-22 if i == j else 0 for j in range(3)] for i in range(3)], PROD     # A . adj A = |A| I
assert all(COF[i][i] == ADJ[i][i] for i in range(3)) and [ADJ[i][i] for i in range(3)] == [-2, 19, -1]
assert ADJ[2][0] == COF[0][2] == 3 and ADJ[0][2] == COF[2][0] == 8                   # the corner pair swap
assert EMPTY == [(0, 1), (1, 0), (1, 2), (2, 1)], EMPTY                               # (1,2), (2,1), (2,3), (3,2)
assert ADJ[ANS[0]][ANS[1]] == COF[ASK[0]][ASK[1]] == -5 and ANS == (1, 0)
assert [(key(c), ADJ[c[0]][c[1]]) for c in REST] == [('12', -10), ('23', -13), ('32', -7)]

# ---------------- the drawing
W, H = 400, 216                    # 30 units of room on top for the red stamp (round 1), clear of the titles
CW, CH = 44, 40                    # one cell; at a 330 px wide figure a cell is 36 px wide and 33 px high
GY = 80                            # top of both grids
LX, RX = 34, 234                   # left edge of the left and of the right grid
TITLE_Y, COLLAB_Y = 53, 73         # baselines of the titles and of the column index labels
BR, TICK = 6, 7                    # bracket: distance outside the grid, length of its feet
FS, FS_SM = 19, 15                 # font sizes of the classes lb and lb sm (player.css)

# colours (figure-guide.md, "Colour"): cofactor grid blue, adj A grid orange, its diagonal purple, the swapped corner
# pair teal; the answer A12 -> (2,1) keeps the green of a right answer. The three dashed tap outlines stay navy, so no
# colour hints at the answer cell. Cell lines and index labels stay navy.
C_COF, C_ADJ, C_DIAG, C_CORN = 1, 2, 5, 6
fmt = lambda n: ('−' + str(-n)) if n < 0 else str(n)          # real minus sign
cx = lambda gx, j: gx + CW * (j + 0.5)
cy = lambda i: GY + CH * (i + 0.5)
base = lambda i: cy(i) + 6.5                                         # baseline that centres 19 px digits in a cell
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

def brackets(gx, c):
    x0, x1, y0, y1 = gx - BR, gx + 3 * CW + BR, GY - 3, GY + 3 * CH + 3
    return (f'<path class="ln s{c}" d="M{x0 + TICK} {y0}H{x0}V{y1}H{x0 + TICK}"/>'
            f'<path class="ln s{c}" d="M{x1 - TICK} {y0}H{x1}V{y1}H{x1 - TICK}"/>')
def cells(gx):
    """faint lines between the cells, so that an empty place can be seen and named"""
    d = ''.join(f'M{gx + CW * k} {GY + 4}V{GY + 3 * CH - 4}' for k in (1, 2)) + ''.join(f'M{gx + 4} {GY + CH * k}H{gx + 3 * CW - 4}' for k in (1, 2))
    return f'<path class="ln thin" style="stroke-opacity:.16" d="{d}"/>'
def index(gx):
    cols = ''.join(f'<text class="lb sm b" x="{n1(cx(gx, j))}" y="{COLLAB_Y}" text-anchor="middle">{j + 1}</text>' for j in range(3))
    rows = ''.join(f'<text class="lb sm b" x="{gx - BR - 12}" y="{n1(cy(i) + 5)}" text-anchor="middle">{i + 1}</text>' for i in range(3))
    return cols + rows
def title(gx, s, c):
    return f'<text class="lb t{c}" x="{n1(gx + 1.5 * CW)}" y="{TITLE_Y}" text-anchor="middle">{s}</text>'
def val(gx, i, j, n, attrs, cls='lb'):
    return f'<text{" " + attrs if attrs else ""} class="{cls}" x="{n1(cx(gx, j))}" y="{n1(base(i))}" text-anchor="middle">{fmt(n)}</text>'
def box(gx, i, j, inset, extra):
    return f'<rect {extra} x="{n1(gx + CW * j + inset)}" y="{n1(GY + CH * i + inset)}" width="{n1(CW - 2 * inset)}" height="{n1(CH - 2 * inset)}" rx="6"/>'

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="Two three by three grids in matrix brackets: the cofactors of A on the left, adj A on the right">'
       # the highlight lies under the left grid's numbers
       + box(LX, ASK[0], ASK[1], 3, 'data-p="h12" class="hi"')
       # cof: the left grid
       + f'<g data-p="cof" data-on>{title(LX, "Cofactors", C_COF)}{brackets(LX, C_COF)}{cells(LX)}{index(LX)}</g>'
       + ''.join(val(LX, i, j, COF[i][j], f'data-p="cof l{i + 1}{j + 1}" data-on', f'lb t{C_COF}') for i in range(3) for j in range(3))
       # adj: the right grid, empty
       + f'<g data-p="adj" data-on>{title(RX, "adj A", C_ADJ)}{brackets(RX, C_ADJ)}{cells(RX)}{index(RX)}</g>'
       # diag, then corn
       + '<g data-p="diag">' + ''.join(val(RX, i, j, ADJ[i][j], '', f'lb t{C_DIAG}') for i, j in DIAG) + '</g>'
       + '<g data-p="corn">' + ''.join(val(RX, i, j, ADJ[i][j], '', f'lb t{C_CORN}') for i, j in CORN) + '</g>'
       # the three tappable cells: the dashed outline (part q) and a transparent area over the whole cell
       + ''.join(f'<g data-pick="c{key((i, j))}">' + box(RX, i, j, 3, 'data-p="q" class="ln dash"')
                 + f'<rect x="{RX + CW * j}" y="{GY + CH * i}" width="{CW}" height="{CH}" fill="transparent"/></g>' for i, j in PICKS)
       # v21 (green) and rest: outside the tap areas, so a wrong tap never dims a value; the green outline covers the dashed one
       + '<g data-p="v21" pointer-events="none">' + box(RX, ANS[0], ANS[1], 3, 'class="ln good"') + val(RX, ANS[0], ANS[1], ADJ[ANS[0]][ANS[1]], '', 'lb g') + '</g>'
       + '<g data-p="rest" pointer-events="none">' + ''.join(val(RX, i, j, ADJ[i][j], '', f'lb t{C_ADJ}') for i, j in REST) + '</g>'
       + '</svg>')

# ---------------- checks, made on the SVG as written
def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    root = ET.fromstring(svg.replace(' data-on>', ' data-on="">').replace(' data-on ', ' data-on="" '))   # well formed (data-on is a bare attribute, as in the other figures)
    ns = '{http://www.w3.org/2000/svg}'
    ok(root.get('viewBox') == f'0 0 {W} {H}' and 150 <= H <= 240, 'viewBox must be 400 wide and 150 to 240 high')
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\(|[ऀ-ॿ]', svg), 'script, foreignObject, on...=, a link or Devanagari in the figure')
    ok('-' not in ''.join(t.text or '' for t in root.iter(ns + 'text')), 'a hyphen is used as a minus sign')
    parent = {c: p for p in root.iter() for c in p}
    def names(el):                                                   # every part name and pick name on the element or above it
        ps, pk = [], None
        while el is not None:
            ps += (el.get('data-p') or '').split(); pk = pk or el.get('data-pick'); el = parent.get(el)
        return ps, pk
    num = lambda s: int(s.replace('−', '-'))
    grid = {'L': {}, 'R': {}}                                        # (row, column) -> (value, part names, class)
    for t in root.iter(ns + 'text'):
        x, y, cls = float(t.get('x')), float(t.get('y')), t.get('class')
        size = FS_SM if 'sm' in cls.split() else FS
        w = 0.56 * size * len(t.text)                                # generous width of the handwriting font
        ok(size >= 15, f'text {t.text!r} is smaller than 15 px')
        ok(8 <= x - w / 2 and x + w / 2 <= W - 8 and 8 <= y - 0.75 * size and y + 0.25 * size <= H - 8, f'text {t.text!r} at {x},{y} is inside the 8 px margin')
        if not re.fullmatch('[−]?\\d+', t.text) or 'sm' in cls.split(): continue
        for g, gx in (('L', LX), ('R', RX)):
            if gx <= x <= gx + 3 * CW and GY <= y <= GY + 3 * CH:
                c = (int((y - 6.5 - GY) // CH), int((x - gx) // CW))
                ok(c not in grid[g], f'two values in cell {c} of grid {g}')
                grid[g][c] = (num(t.text), names(t)[0], cls)
    # left grid = the cofactors, each in its own place, each with its own name
    ok({c: v[0] for c, v in grid['L'].items()} == {(i, j): COF[i][j] for i in range(3) for j in range(3)}, 'left grid is not the cofactor grid')
    ok(all(set(v[1]) == {'cof', f'l{key(c)}'} for c, v in grid['L'].items()), 'a left cell lacks its name l11 ... l33')
    # right grid = adj A, each value in the part that reveals it
    ok({c: v[0] for c, v in grid['R'].items()} == {(i, j): ADJ[i][j] for i in range(3) for j in range(3)}, 'right grid is not adj A when all parts are shown')
    want = {**{c: 'diag' for c in DIAG}, **{c: 'corn' for c in CORN}, ANS: 'v21', **{c: 'rest' for c in REST}}
    ok(all(grid['R'][c][1] == [want[c]] for c in want), 'a value of adj A is in the wrong part')
    ok(grid['R'][ANS][2] == 'lb g', 'the answer is not green')
    # what is there at the start: both grids, and not one value of adj A
    on = [e for e in root.iter() if e.get('data-on') is not None]
    ok({n for e in on for n in e.get('data-p').split()} == {'cof', 'adj'} | {f'l{i}{j}' for i in (1, 2, 3) for j in (1, 2, 3)}, 'only cof and adj may be there from the start')
    # tappable cells: exactly three empty cells of the right grid, each covering its whole cell, none holding a value
    picks = {e.get('data-pick'): e for e in root.iter() if e.get('data-pick')}
    ok(set(PICKS) <= set(EMPTY) and ANS in PICKS and sorted(picks) == sorted('c' + key(c) for c in PICKS) == ['c12', 'c21', 'c32'], f'tappable cells are {sorted(picks)}')
    for c in PICKS:
        e = picks['c' + key(c)]
        hit = [r for r in e.iter(ns + 'rect') if r.get('fill') == 'transparent']
        ok(len(hit) == 1 and (float(hit[0].get('x')), float(hit[0].get('y')), float(hit[0].get('width')), float(hit[0].get('height'))) == (RX + CW * c[1], GY + CH * c[0], CW, CH), f'tap area of c{key(c)} does not cover its cell')
        ok(list(e)[-1] is hit[0], f'tap area of c{key(c)} is not on top')
        ok(not list(e.iter(ns + 'text')) and e.get('data-p') is None, f'c{key(c)} holds a value or would be hidden')
        ok(len([r for r in e.iter(ns + 'rect') if r.get('data-p') == 'q']) == 1, f'c{key(c)} has no dashed outline')
    ok(CW * 330 / W >= 36 and CH * 330 / W >= 32, 'tap target too small at 330 px')
    ok(len([e for e in root.iter() if e.get('data-p') == 'q']) == 3, 'q must outline exactly the three tappable cells')
    # the highlight sits on A12 in the left grid and is written before the number (so it lies behind it)
    h = [e for e in root.iter() if e.get('data-p') == 'h12']
    ok(len(h) == 1 and LX + CW * ASK[1] <= float(h[0].get('x')) < LX + CW * (ASK[1] + 1) and GY + CH * ASK[0] <= float(h[0].get('y')) < GY + CH * (ASK[0] + 1), 'h12 is not on row 1, column 2 of the left grid')
    ok(svg.index('data-p="h12"') < svg.index('data-p="cof l12"'), 'h12 would lie over the number')
    order = []
    for e in root.iter():
        for n in (e.get('data-p') or '').split():
            if n not in order and not re.fullmatch(r'l\d\d', n): order.append(n)
    ok(order == ['h12', 'cof', 'adj', 'diag', 'corn', 'q', 'v21', 'rest'], f'parts are {order}')
    return bad

if __name__ == '__main__':
    bad = check()
    row = lambda r: '  '.join(f'{fmt(v):>4}' for v in r)
    print('cofactors          adj A')
    for i in range(3): print(f'{row(COF[i])}     {row(ADJ[i])}')
    print(f'|A| = {fmt(DET)};  A . adj A = {fmt(DET)} I: {PROD == [[DET if i == j else 0 for j in range(3)] for i in range(3)]}')
    print('empty before the ask:', ', '.join(f'({i + 1},{j + 1})' for i, j in EMPTY), '| answer cell: c' + key(ANS))
    if bad:
        print('NOT written:'); [print('  -', b) for b in bad]; sys.exit(1)
    out = os.path.join(HERE, 'fig_adj.svg')
    open(out, 'w', encoding='utf-8').write(svg + '\n')
    print(f'wrote {out} ({len(svg)} characters)')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json')
        if not os.path.exists(lp): print('no lesson.json yet: nothing put into it'); sys.exit(0)
        L = json.load(open(lp, encoding='utf-8')); L.setdefault('figures', {})['adj'] = svg
        json.dump(L, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('put into lesson.json -> figures.adj')
