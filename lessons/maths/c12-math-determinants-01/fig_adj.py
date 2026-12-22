#!/usr/bin/env python3
"""Figure `adj` for c12-math-determinants-01: the nine cofactors of A in their own places (left grid) and the grid of
adj A (right grid), filled row by row. A column of cofactors becomes a row of adj A.

Redrawn on 21 December 2026 (ask review 1 and the figure rule): the ask is now "which is row 1 of adj A?", asked before
anything about the transpose is said or shown, so the figure has no tappable cell and no worked example before the ask.
Every highlight lies BEHIND its numbers; nothing covers anything; each value of adj A has its own empty cell waiting.

usage: python3 lessons/maths/c12-math-determinants-01/fig_adj.py            # checks the maths and the layout, writes fig_adj.svg

Everything is computed from A = [[5,3,1],[2,1,3],[1,2,4]]; no value is typed in by hand.

Parts, in the order Sir uses them:
  cof     left grid "Cofactors": brackets, title, index labels 1 2 3, the nine cofactors (there from the start)
  adj     right grid "adj A": brackets, title, index labels, nine empty cells (there from the start: the grid being built)
  hc1     highlight behind column 1 of the cofactors          } shown together on the answer:
  r1      row 1 of adj A in green, on the same highlight      } column 1 of cofactors = row 1 of adj A
  r2, r3  rows 2 and 3 of adj A (columns 2 and 3 of the cofactors)
"""
import os, re, sys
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
assert COF == [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]], COF
assert ADJ == [[-2, -10, 8], [-5, 19, -13], [3, -7, -1]], ADJ
assert DET == -22, DET
assert PROD == [[-22 if i == j else 0 for j in range(3)] for i in range(3)], PROD     # A . adj A = |A| I
assert ADJ[0] == [COF[k][0] for k in range(3)] == [-2, -10, 8]                         # row 1 of adj A = column 1 of the cofactors

# ---------------- the drawing
W, H = 400, 178
CW, CH = 50, 38                    # one cell
GY = 55                            # top of both grids
LX, RX = 36, 232                   # left edge of the left and of the right grid
TITLE_Y, COLLAB_Y = 22, 46         # baselines of the titles and of the column index labels
BR, TICK = 6, 7                    # bracket: distance outside the grid, length of its feet
C_COF, C_ADJ = 1, 2                # cofactor grid blue, adj A grid orange; row 1 of adj A in the green of a right answer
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
def val(gx, i, j, n, cls='lb'):
    return f'<text class="{cls}" x="{n1(cx(gx, j))}" y="{n1(base(i))}" text-anchor="middle">{fmt(n)}</text>'
def band(part, x, y, w, h):
    return f'<rect data-p="{part}" class="hi" x="{n1(x)}" y="{n1(y)}" width="{n1(w)}" height="{n1(h)}" rx="6"/>'

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="Two three by three grids in matrix brackets: the cofactors of A on the left, adj A on the right. '
       'Column 1 of the cofactors is row 1 of adj A">'
       # the two highlights lie under the numbers: column 1 of the cofactors, row 1 of adj A
       + band('hc1', LX + 4, GY + 3, CW - 8, 3 * CH - 6) + band('r1', RX + 3, GY + 4, 3 * CW - 6, CH - 8)
       + f'<g data-p="cof" data-on>{title(LX, "Cofactors", C_COF)}{brackets(LX, C_COF)}{cells(LX)}{index(LX)}'
       + ''.join(val(LX, i, j, COF[i][j], f'lb t{C_COF}') for i in range(3) for j in range(3)) + '</g>'
       + f'<g data-p="adj" data-on>{title(RX, "adj A", C_ADJ)}{brackets(RX, C_ADJ)}{cells(RX)}{index(RX)}</g>'
       + '<g data-p="r1">' + ''.join(val(RX, 0, j, ADJ[0][j], 'lb g') for j in range(3)) + '</g>'
       + ''.join(f'<g data-p="r{i + 1}">' + ''.join(val(RX, i, j, ADJ[i][j], f'lb t{C_ADJ}') for j in range(3)) + '</g>' for i in (1, 2))
       + '</svg>')

# ---------------- checks, made on the SVG as written
def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    root = ET.fromstring(svg.replace(' data-on>', ' data-on="">').replace(' data-on ', ' data-on="" '))
    ns = '{http://www.w3.org/2000/svg}'
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\(|<image|<defs|data-pick|[ऀ-ॿ]', svg), 'forbidden content')
    texts = [(t, ''.join(t.itertext())) for t in root.iter(ns + 'text')]
    ok(all('-' not in s for _, s in texts), 'a hyphen used as a minus sign')
    ok(all(svg.index(m.group(0)) < svg.index('data-p="cof"') for m in re.finditer(r'<rect [^>]*>', svg)), 'a highlight is drawn after the numbers, so it would lie over them')
    # the numbers each grid shows, read back from the file
    def grid(gx):
        g = [[None] * 3 for _ in range(3)]
        for t, s in texts:
            x, y = float(t.get('x')), float(t.get('y'))
            for i in range(3):
                for j in range(3):
                    if abs(x - cx(gx, j)) < 0.6 and abs(y - base(i)) < 0.6: g[i][j] = int(s.replace('−', '-'))
        return g
    ok(grid(LX) == COF, 'the left grid is not the cofactor grid'); ok(grid(RX) == ADJ, 'the right grid is not adj A')
    # room: the widest number has 8 units or more of air on each side in its cell; labels inside the picture
    ok(CW - 0.5 * 19 * 3 >= 16, 'a three-character number is too wide for its cell')
    for t, s in texts:
        x, y = float(t.get('x')), float(t.get('y')); w = 0.5 * 19 * len(s)
        ok(8 <= x - w / 2 and x + w / 2 <= W - 8 and 8 <= y - 13 and y + 4 <= H - 8, f'{s!r} at {x},{y} near the edge')
    ok(COLLAB_Y + 4 <= GY - 3 and TITLE_Y + 4 + 8 <= COLLAB_Y - 11, 'the title, the column numbers and the grid are too close')
    ok(LX + 3 * CW + BR + 8 <= RX - BR - 12 - 6, 'the two grids are too close')
    return bad

if __name__ == '__main__':
    bad = check()
    if bad:
        print('NOT written:'); [print('  -', b) for b in bad]; sys.exit(1)
    out = os.path.join(HERE, 'fig_adj.svg'); open(out, 'w', encoding='utf-8').write(svg + '\n')
    print(f'row 1 of adj A = column 1 of the cofactors = {ADJ[0]}'); print('wrote', out, f'({len(svg)} characters)')
