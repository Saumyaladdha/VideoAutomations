#!/usr/bin/env python3
"""The two figures of c12-math-integrals-01, built part by part (data-p names are what lesson.json shows).

Redrawn on 21 December 2026 for the figure rule of the teachers' review: plain diagrams only. The wooden scale, the glossy
pins, the mirror, the tray with blocks, the cork board, the pinned notes and the rubber stamps are gone. Every shape now
carries something from the question, nothing covers anything, and every label has its own free place, 8 units or more
from the next (6 px on a 360 px phone). What comes later (the ticks "true", the answer) has a place that is empty before.

  mirror   the number line from a = 2 to b = 8 (the limits of the integral); a point x and the point 10 − x that the
           Reason's property sends it to, with the arrow from one to the other and the dashed middle line at 5
             nl   the line with a tick and a number at 2, 3, …, 8
             x    the point x (blue) at 3
             ab   under the line: a = 2, a + b = 10, b = 8
             mid  the dashed line at 5, the middle of 2 and 8
             mx   the point 10 − x (orange) at 7 and the dashed arrow from x to it
  verdict  the judgment of the two statements, in words
             ca   Assertion (A): I = 3          ta   its tick: true
             cr   Reason (R): x → a+b−x         tr   its tick: true
             link the arrow from R to A with the word "explains"
             ans  Answer : (A)

Every coordinate is computed here. usage: python3 fig_integrals.py          checks the layout, writes fig_*.svg next to this file
                                          (make_lesson.py imports FIGS)"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
W, MARGIN, GAP = 400, 8, 8
def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')

# approximate advances of the label font (Caveat Brush) at 19 px
NARROW = {' ': 4.0, 'i': 4.3, 'l': 4.3, '1': 6.6, 't': 6.3, 'r': 6.6, 's': 6.9, '(': 5.5, ')': 5.5, ':': 4.5, '−': 8.6, '+': 9.8, '=': 9.8,
          '→': 12.5, '✓': 12.0, 'A': 9.6, 'R': 9.4, 'I': 5.2, 'm': 11.5, 'w': 11.0}
def adv(s, fs=19): return sum(NARROW.get(c, 8.2) for c in s) * fs / 19

def figure(h, label, parts):
    return f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + ''.join(parts) + '</svg>'

class Fig:
    def __init__(self, name, h): self.name, self.h, self.boxes, self.parts = name, h, [], []
    def T(self, part, x, y, s, cls='lb', anchor='middle', fs=19):
        w = adv(s, fs); x0 = x - w / 2 if anchor == 'middle' else (x - w if anchor == 'end' else x)
        self.boxes.append((part, s, x0, y - 0.68 * fs, x0 + w, y + 0.2 * fs))
        return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'
    def add(self, part, inner): self.parts.append(f'<g data-p="{part}">{inner}</g>')
    def check(self, together=()):
        bad = []
        for (pt, s, x0, y0, x1, y1) in self.boxes:
            if not (MARGIN <= x0 and x1 <= W - MARGIN and MARGIN <= y0 and y1 <= self.h - MARGIN): bad.append(f'{self.name}: {s!r} outside the margin')
        for i, a in enumerate(self.boxes):
            for b in self.boxes[i + 1:]:
                if (a[1], b[1]) in together or (b[1], a[1]) in together: continue
                gap = max(b[2] - a[4], a[2] - b[4], b[3] - a[5], a[3] - b[5])
                if gap < GAP: bad.append(f'{self.name}: {a[1]!r} and {b[1]!r} are only {gap:.1f} apart')
        return bad

# ---------------------------------------------------------------- mirror (Test the claim)
A, B = 2, 8
X0, X1 = 44, 356
def X(v): return X0 + (v - A) * (X1 - X0) / (B - A)
XS = 3                                       # the sample point drawn on the line
assert A + B == 10 and A + B - XS == 7 and A + B - (A + B - XS) == XS and (A + B) / 2 == 5

def mirror():
    g = Fig('mirror', 128); y = 66                      # y = the number line
    ticks = ''.join(f'<path class="ln thin" d="M{f(X(v))} {y - 5}V{y + 5}"/>' + g.T('nl', X(v), y + 24, str(v)) for v in range(A, B + 1))
    g.add('nl', f'<path class="ln" d="M{X0 - 14} {y}H{X1 + 14}"/>' + ticks)
    x0, mx, m = X(XS), X(A + B - XS), X((A + B) / 2)
    g.add('x', f'<circle class="t1" cx="{f(x0)}" cy="{y}" r="5"/>' + g.T('x', x0, y - 13, 'x', 'lb t1 mth'))
    g.add('ab', g.T('ab', X(A), y + 50, 'a = 2', 'lb b') + g.T('ab', m, y + 50, 'a + b = 10', 'lb t7') + g.T('ab', X(B), y + 50, 'b = 8', 'lb b'))
    g.add('mid', f'<path class="ln dash s7" d="M{f(m)} 10V{y - 7}"/>')
    ya = y - 32; tip = (mx - 3, ya)                     # the arrow runs above the two names
    g.add('mx', f'<circle class="t2" cx="{f(mx)}" cy="{y}" r="5"/>' + g.T('mx', mx, y - 13, '10 − x', 'lb t2')
          + f'<path class="ln thin s2 dash" d="M{f(x0 + 3)} {ya}Q{f(m)} {ya - 34} {f(tip[0])} {f(tip[1])}"/>'
          + f'<path class="ln thin s2" d="M{f(tip[0] - 10)} {f(tip[1] - 1.5)}L{f(tip[0])} {f(tip[1])}L{f(tip[0] - 4.5)} {f(tip[1] - 9.5)}"/>')
    g.bad = g.check()
    # the arrow and the middle line stay clear of every label
    for (pt, s, bx0, by0, bx1, by1) in g.boxes:
        if by0 < ya + 3: g.bad.append(f'mirror: the arrow touches {s!r}')
    return figure(g.h, 'The number line from 2 to 8, the limits of the integral. A point x and the point 10 minus x, with an arrow from x to 10 minus x '
                       'across the middle of the line at 5', g.parts), g

# ---------------------------------------------------------------- verdict (The letter)
def verdict():
    g = Fig('verdict', 104); xa, xr, xm = 96, 304, 200
    g.add('ca', g.T('ca', xa, 24, 'Assertion (A)', 'lb sm t6', fs=15) + g.T('ca', xa, 52, 'I = 3', 'lb t6'))
    g.add('ta', g.T('ta', xa, 86, '✓ true', 'lb g'))
    g.add('cr', g.T('cr', xr, 24, 'Reason (R)', 'lb sm t7', fs=15) + g.T('cr', xr, 52, 'x → a+b−x', 'lb t7'))
    g.add('tr', g.T('tr', xr, 86, '✓ true', 'lb g'))
    ax0, ax1, ay = 244, 138, 54                          # the arrow from R to A, under the word "explains"
    g.add('link', f'<path class="ln thin s8" d="M{ax0} {ay}H{ax1}"/><path class="ln thin s8" d="M{ax1 + 9} {ay - 5}L{ax1} {ay}L{ax1 + 9} {ay + 5}"/>'
          + g.T('link', xm, 40, 'explains', 'lb sm t8', fs=15))
    g.add('ans', g.T('ans', xm, 86, 'Answer : (A)', 'lb t8'))
    g.bad = g.check()
    for (pt, s, bx0, by0, bx1, by1) in g.boxes:                                  # the arrow runs through no label
        if by0 - 3 < ay < by1 + 3 and not (bx1 <= ax1 - GAP or bx0 >= ax0 + GAP): g.bad.append(f'verdict: the arrow touches {s!r}')
    return figure(g.h, 'The judgment: Assertion (A), I = 3, true; Reason (R), x becomes a+b−x, true; the Reason explains the Assertion; Answer (A)', g.parts), g

(_m, _gm), (_v, _gv) = mirror(), verdict()
BAD = _gm.bad + _gv.bad
for _s in (_m, _v):
    if re.search(r'<script|foreignObject|\son\w+=|href|url\(|<rect|<image|<defs|[ऀ-ॿ]', _s): BAD.append('forbidden content, or a shape that is not a line, a dot or a label')
assert not BAD, BAD
FIGS = {'mirror': _m, 'verdict': _v}

if __name__ == '__main__':
    for k, v in FIGS.items():
        p = os.path.join(HERE, f'fig_{k}.svg'); open(p, 'w', encoding='utf-8').write(v + '\n'); print('wrote', p, len(v), 'characters')
