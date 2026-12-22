#!/usr/bin/env python3
"""Figure `sq` for c12-math-determinants-01, part (iii) (b) "Determine P = A^2 − 5A" (the OR alternative, added 22 December
2026 after the Maths teacher's second review: "3(b) choose krne ka koi option nahi dikh rha").

A^2 = A × A: the matrix A twice, side by side in matrix brackets, with "×" between them. Before the ask nothing else is
shown, so the figure does not say how one entry of the product is made. On the answer the row and the column that make the
entry in row 1, column 1 light up behind their numbers: row 1 of the first A and column 1 of the second A.

usage: python3 lessons/maths/c12-math-determinants-01/fig_sq.py            # checks the maths and the layout, writes fig_sq.svg

Parts:
  ga, gb   the two grids of A (there from the start)
  rw1      highlight behind row 1 of the first A        } shown together on the answer
  cl1      highlight behind column 1 of the second A    }
"""
import os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
A = [[5, 3, 1], [2, 1, 3], [1, 2, 4]]
A2 = [[sum(A[i][k] * A[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
assert A2 == [[32, 20, 18], [15, 13, 17], [13, 13, 23]]
assert sum(A[0][k] * A[k][0] for k in range(3)) == 5 * 5 + 3 * 2 + 1 * 1 == 32        # row 1 of A with column 1 of A

W, H = 400, 160
CW, CH = 40, 34                    # one cell
GY = 46                            # top of both grids
LX, RX = 44, 236                   # left edge of the first and of the second grid
TITLE_Y = 24
BR, TICK = 6, 7
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
cx = lambda gx, j: gx + CW * (j + 0.5)
base = lambda i: GY + CH * (i + 0.5) + 6.5

def brackets(gx):
    x0, x1, y0, y1 = gx - BR, gx + 3 * CW + BR, GY - 3, GY + 3 * CH + 3
    return (f'<path class="ln s1" d="M{x0 + TICK} {y0}H{x0}V{y1}H{x0 + TICK}"/>'
            f'<path class="ln s1" d="M{x1 - TICK} {y0}H{x1}V{y1}H{x1 - TICK}"/>')
def grid(part, gx):
    vals = ''.join(f'<text class="lb" x="{n1(cx(gx, j))}" y="{n1(base(i))}" text-anchor="middle">{A[i][j]}</text>' for i in range(3) for j in range(3))
    return (f'<g data-p="{part}" data-on><text class="lb t1" x="{n1(gx + 1.5 * CW)}" y="{TITLE_Y}" text-anchor="middle">A</text>'
            + brackets(gx) + vals + '</g>')
def band(part, x, y, w, h):
    return f'<rect data-p="{part}" class="hi" x="{n1(x)}" y="{n1(y)}" width="{n1(w)}" height="{n1(h)}" rx="6"/>'

MID = (LX + 3 * CW + BR + RX - BR) / 2
svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="A squared is A times A: the matrix A twice, side by side. On the answer, row 1 of the first A and column 1 '
       'of the second A are highlighted">'
       # the highlights lie under the numbers
       + band('rw1', LX + 3, GY + 4, 3 * CW - 6, CH - 8) + band('cl1', RX + 4, GY + 3, CW - 8, 3 * CH - 6)
       + grid('ga', LX)
       + f'<text class="lb b" x="{n1(MID)}" y="{n1(base(1))}" text-anchor="middle">×</text>'
       + grid('gb', RX)
       + '</svg>')

def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    root = ET.fromstring(svg.replace(' data-on>', ' data-on="">'))
    ns = '{http://www.w3.org/2000/svg}'
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\(|<image|<defs|data-pick|[ऀ-ॿ]', svg), 'forbidden content')
    ok(all(m.start() < svg.index('data-p="ga"') for m in re.finditer(r'<rect ', svg)), 'a highlight is drawn after the numbers, so it would lie over them')
    texts = [(t, ''.join(t.itertext())) for t in root.iter(ns + 'text')]
    def read(gx):
        g = [[None] * 3 for _ in range(3)]
        for t, s in texts:
            x, y = float(t.get('x')), float(t.get('y'))
            for i in range(3):
                for j in range(3):
                    if abs(x - cx(gx, j)) < 0.6 and abs(y - base(i)) < 0.6: g[i][j] = int(s)
        return g
    ok(read(LX) == A and read(RX) == A, 'a grid is not A')
    for t, s in texts:
        x, y = float(t.get('x')), float(t.get('y')); w = 0.5 * 19 * len(s)
        ok(8 <= x - w / 2 and x + w / 2 <= W - 8 and 8 <= y - 13 and y + 4 <= H - 8, f'{s!r} at {x},{y} near the edge')
    ok(LX + 3 * CW + BR + 14 <= MID - 6 and MID + 6 <= RX - BR - 14, 'the × sign is too close to a grid')
    ok(GY + 3 * CH + 3 <= H - 8, 'the grids reach the bottom edge')
    return bad

if __name__ == '__main__':
    bad = check()
    if bad:
        print('NOT written:'); [print('  -', b) for b in bad]; sys.exit(1)
    out = os.path.join(HERE, 'fig_sq.svg'); open(out, 'w', encoding='utf-8').write(svg + '\n')
    print(f'A^2 = {A2}'); print('wrote', out, f'({len(svg)} characters)')
