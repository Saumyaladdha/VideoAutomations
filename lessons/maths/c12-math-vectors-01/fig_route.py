#!/usr/bin/env python3
"""Figure `route` for c12-math-vectors-01: a plain diagram of the question and nothing else.
The route PQ, the origin O (the control station), the point R that divides PQ internally in 2 : 1, the two ratio brackets,
the position vectors from O, and at the end the answer.

Redrawn on 21 December 2026 for the figure rule of the teachers' review: no scenery (the landscape, the drone, the station
house, the mast and the trees are gone), every shape carries something the question says, and nothing covers anything:
each label has its own free place, 8 units or more from every other label (6 px at a 360 px phone), and the answer has a
place of its own (right of O, under the arrow to Q) that stays empty until it is written.

usage: python3 lessons/maths/c12-math-vectors-01/fig_route.py    # checks the maths and the layout, writes fig_route.svg and fig_ext.svg
       python3 lessons/maths/c12-math-vectors-01/fig_route.py --state ratio out.svg    # one moment of the lesson (see STATES)
       (make_lesson.py reads fig_route.svg into lesson.json -> figures.route, fig_ext.svg -> figures.ext)

22 December 2026 (the whole 4-mark case, teachers' second review): two parts for the new sub-parts, `pq` (part (i): the arrow head
of the route at Q and the name PQ with its arrow, above the route) and `M` (part (ii): the mid-point, a dot and its letter under
the route). Each part of the lesson pins the figure with its own parts (STATES), so labels that are never shown together may share a
place: the overlap checks look only at parts that appear together in some state. A second figure `ext` (part (iii) (b)) is made
by the same script in the same style: P, Q and the route, the route produced beyond Q (dashed) to S, with QS = 1 part above and
PS = 2 parts below (S divides PQ externally in 2 : 1, so Q is the mid-point of PS).

The real PQ is a line in space (P = (1, 2, −1), Q = (4, −1, 5), R = (3, 0, 3)). The diagram is flat: no coordinate and no
length is printed; only the ratio 2 : 1 along PQ is true to scale.

Parts, in the order Sir names them (all hidden at the start):
  P, Q    the ends of the route: a dot and its letter (P blue, Q orange)
  seg     the route from P to Q (a pen stroke)
  O       the origin: a dot and the letter O (the control station of the question)
  cuts    small marks at one third and two thirds of PQ
  R       the dividing point: a dot and its letter (purple)
  two     teal bracket over PR with "2 parts"
  one     teal bracket over RQ with "1 part"
  arrP    blue arrow O → P with the name p (arrow over it): the position vector of P
  arrQ    orange arrow O → Q with the name q
  w2      green 2 just left of q   } shown when the examine ask is answered: 2q + 1·p
  w1      green "1·" just left of p }
  ans     purple dashed arrow O → R with the name r, and right of O, under the arrow to Q, the answer r = 3 i-cap + 3 k-cap in green
  pq      part (i): the head of the route at Q and the name PQ with an arrow over it, above the middle of the route
  M       part (ii): the mid-point of PQ, a teal dot and the letter M under it (straight above O)
Figure `ext` (part (iii) (b)): P, seg, Q, ext (the route produced beyond Q, dashed), S (purple dot and letter), qs (bracket over QS,
"1 part"), ps (bracket under PS, "2 parts").
"""
import os, re, sys, math
from fractions import Fraction as F
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- the maths
p, q = (F(1), F(2), F(-1)), (F(4), F(-1), F(5))
m, n = 2, 1
r = tuple((m * b + n * a) / (m + n) for a, b in zip(p, q))
assert r == (3, 0, 3)
assert tuple(x - y for x, y in zip(r, p)) == tuple(2 * (x - y) for x, y in zip(q, r))      # PR = 2 RQ
mid = tuple((a + b) / 2 for a, b in zip(p, q))                                              # (ii) M = (p + q)/2
s_ = tuple((m * b - n * a) / (m - n) for a, b in zip(p, q))                                 # (iii) (b) S = (2q − p)/(2 − 1)
assert mid == (F(5, 2), F(1, 2), 2) and s_ == (7, -4, 11)
assert tuple(x - y for x, y in zip(s_, p)) == tuple(2 * (x - y) for x, y in zip(s_, q))     # PS = 2 QS, S beyond Q
assert tuple((a + b) / 2 for a, b in zip(p, s_)) == q                                       # Q is the mid-point of PS

# ---------------- the drawing
W, H, MARGIN = 400, 150, 8          # 150 (was 182): O sits 32 higher, so at 360x640 Aman's three lines and their ✓ / ✗ fit between the figure and the card
TOP = 14                                  # empty band above the drawing: the player's "Earlier boards" chip sits over the top centre of the board
GAP = 8                                   # between any two labels (6 px on a 360 px phone, where the figure is drawn at about 0.78)
Y = 60                                    # the route
XP, XQ = 58, 346
XA = XP + F(1, 3) * (XQ - XP)             # first cut
XB = XP + F(m, m + n) * (XQ - XP)         # second cut = R
assert (XA, XB) == (154, 250) and (XB - XP) == 2 * (XQ - XB)
OX, OY = 202, 112                         # the origin O
DOT = 4.6
n2 = lambda v: f'{float(v):.2f}'.rstrip('0').rstrip('.')

# approximate glyph advances of the label font (Caveat Brush) at 19 px
ADV = {'P': 8.9, 'Q': 9.2, 'R': 9.4, 'O': 10.5, 'p': 8.3, 'q': 8.3, 'r': 6.6, '1': 6.6, '2': 7.9, '3': 8.1,
       'ı': 4.3, 'k': 7.9, '+': 9.8, '=': 9.8, ' ': 4.0, 'a': 8.2, 't': 6.3, 's': 6.9, 'M': 11.4, 'S': 8.2}
def adv(s, fs=19): return sum(ADV[c] for c in s) * fs / 19

boxes = []
def text(part, s, x, y, anchor='middle', cls='lb', fs=19):
    w = adv(s, fs); x0 = x - w / 2 if anchor == 'middle' else (x - w if anchor == 'end' else x)
    boxes.append((part, s, x0, y - 0.68 * fs, x0 + w, y + 0.2 * fs))
    return f'<text class="{cls}" x="{n2(x)}" y="{n2(y)}" text-anchor="{anchor}">{s}</text>'
def vec_over(x, y, cls):
    """the small arrow over a vector's letter centred at x"""
    ya = y - 13; return f'<path class="ln thin {cls}" d="M{n2(x - 4.6)} {n2(ya)}H{n2(x + 4.6)}M{n2(x + 2.1)} {n2(ya - 2.5)}L{n2(x + 4.6)} {n2(ya)}L{n2(x + 2.1)} {n2(ya + 2.5)}"/>'
def cap_over(x, y, cls):
    yf = y - 14.4; return f'<path class="ln thin {cls}" d="M{n2(x - 3.1)} {n2(yf)}L{n2(x)} {n2(yf - 3.3)}L{n2(x + 3.1)} {n2(yf)}"/>'
def arrow(x0, y0, x1, y1, cls, stop=9):
    """a straight arrow from (x0, y0) that stops `stop` px short of (x1, y1), with an open head"""
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    ex, ey = x1 - ux * stop, y1 - uy * stop; hx, hy = ex - ux * 9, ey - uy * 9; nx, ny = -uy * 5, ux * 5
    return (f'<path class="{cls}" d="M{n2(x0)} {n2(y0)}L{n2(ex)} {n2(ey)}"/>'
            f'<path class="{cls}" d="M{n2(hx + nx)} {n2(hy + ny)}L{n2(ex)} {n2(ey)}L{n2(hx - nx)} {n2(hy - ny)}"/>')
def at_y(x1, y1, yy):
    """x of the line from O to (x1, y1) at height yy"""
    return OX + (x1 - OX) * (OY - yy) / (OY - y1)
def at_y_inv(x):
    """y of the arrow from O to Q at x"""
    return OY + (Y - OY) * (x - OX) / (XQ - OX)
def dot(x, y, k):
    return f'<circle class="t{k}" cx="{n2(x)}" cy="{n2(y)}" r="{DOT}"/>'

parts = []
parts.append(('P', '<g data-p="P">' + dot(XP, Y, 1) + text('P', 'P', XP - 12, Y + 7, 'end', 'lb t1') + '</g>'))
parts.append(('seg', f'<path data-p="seg" class="ln dr" pathLength="1" d="M{XP} {Y}H{XQ}"/>'))
parts.append(('Q', '<g data-p="Q">' + dot(XQ, Y, 2) + text('Q', 'Q', XQ + 12, Y + 7, 'start', 'lb t2') + '</g>'))
# pq: the route as the vector PQ (part (i)): an open head just before Q, and the name PQ with a long arrow over both letters
PQL = (202, 50)
def pq_part():
    hx = XQ - DOT - 3
    head = f'<path class="ln" d="M{n2(hx - 9)} {Y - 5}L{n2(hx)} {Y}L{n2(hx - 9)} {Y + 5}"/>'
    w = adv('PQ'); ya = PQL[1] - 15
    over = (f'<path class="ln thin" d="M{n2(PQL[0] - w / 2 - 1)} {ya}H{n2(PQL[0] + w / 2 + 1)}'
            f'M{n2(PQL[0] + w / 2 - 1.5)} {ya - 2.5}L{n2(PQL[0] + w / 2 + 1)} {ya}L{n2(PQL[0] + w / 2 - 1.5)} {ya + 2.5}"/>')
    return '<g data-p="pq">' + head + text('pq', 'PQ', *PQL, 'middle', 'lb') + over + '</g>'
parts.append(('pq', pq_part()))
parts.append(('O', '<g data-p="O">' + f'<circle class="lb" cx="{OX}" cy="{OY}" r="{DOT}"/>' + text('O', 'O', OX, OY + 24, 'middle', 'lb') + '</g>'))
XM = (XP + XQ) / 2
assert XM == OX                           # the mid-point sits straight above O
parts.append(('M', '<g data-p="M">' + dot(XM, Y, 6) + text('M', 'M', XM, Y + 22, 'middle', 'lb t6') + '</g>'))
parts.append(('cuts', f'<g data-p="cuts"><path class="ln thin" d="M{XA} {Y - 7}V{Y + 7}M{XB} {Y - 7}V{Y + 7}"/></g>'))
parts.append(('R', '<g data-p="R">' + dot(XB, Y, 5) + text('R', 'R', float(XB) + 12, Y + 18, 'start', 'lb t5') + '</g>'))
BT, BB = 38, 46                            # brackets above the route, open towards it
def bracket(part, x0, x1, label):
    return (f'<g data-p="{part}"><path class="ln thin s6" d="M{x0 + 2} {BB}V{BT}H{x1 - 2}V{BB}"/>'
            + text(part, label, (x0 + x1) / 2, 30, 'middle', 'lb t6') + '</g>')
parts.append(('two', bracket('two', XP, int(XB), '2 parts')))
parts.append(('one', bracket('one', int(XB), XQ, '1 part')))
# the position vectors from O, with their names below the arrows
PL = (100, 103); QL = (304, 103)          # low enough that the small arrow over p and q keeps 10 units from its line
parts.append(('arrP', f'<g data-p="arrP">{arrow(OX, OY, XP, Y, "ln s1")}' + text('arrP', 'p', *PL, 'middle', 'lb t1') + vec_over(PL[0], PL[1], 's1') + '</g>'))
parts.append(('arrQ', f'<g data-p="arrQ">{arrow(OX, OY, XQ, Y, "ln s2")}' + text('arrQ', 'q', *QL, 'middle', 'lb t2') + vec_over(QL[0], QL[1], 's2') + '</g>'))
parts.append(('w2', '<g data-p="w2">' + text('w2', '2', QL[0] - adv('q') / 2 - 1, QL[1], 'end', 'lb g') + '</g>'))
w1x = PL[0] - adv('p') / 2 - 3.4
parts.append(('w1', '<g data-p="w1">' + text('w1', '1', w1x - 3.4, PL[1], 'end', 'lb g')
              + f'<circle class="lb g" cx="{n2(w1x)}" cy="{PL[1] - 5.4}" r="1.5"/></g>'))
# ans: the dashed arrow O → R with its name r, and the value in its own place, right of O under the arrow to Q (empty until now)
AX, AY = 322, 134
RL = (205, 88)
def answer():
    run = 'r = 3ı + 3k'; x = AX - adv(run) / 2; y = AY
    out = text('ans', 'r', x + ADV['r'] / 2, y, 'middle', 'lb g') + vec_over(x + ADV['r'] / 2, y, 'good'); x += ADV['r'] + ADV[' ']
    out += text('ans', '=', x + ADV['='] / 2, y, 'middle', 'lb g'); x += ADV['='] + ADV[' ']
    for k, (c, u) in enumerate([('3', 'ı'), ('3', 'k')]):
        if k:
            x += ADV[' ']; out += text('ans', '+', x + ADV['+'] / 2, y, 'middle', 'lb g'); x += ADV['+'] + ADV[' ']
        x += ADV[c]; out += text('ans', c, x, y, 'end', 'lb g')
        xm = x + ADV[u] / 2; out += text('ans', u, xm, y, 'middle', 'lb g') + cap_over(xm, y, 'good'); x += ADV[u]
    return out
parts.append(('ans', f'<g data-p="ans">{arrow(OX, OY, float(XB), Y, "ln dash s5")}'
              + text('ans', 'r', *RL, 'middle', 'lb t5') + vec_over(RL[0], RL[1], 's5') + answer() + '</g>'))

ORDER = [n_ for n_, _ in parts]
BASE = ['P', 'seg', 'Q', 'O']
STATES = {'story': BASE,
          'given': BASE + ['arrP', 'arrQ'],                       # the question read: P, Q and their position vectors from O
          'pq': BASE + ['arrP', 'arrQ', 'pq'],                    # part (i)
          'mid': BASE + ['arrP', 'arrQ', 'M'],                    # part (ii)
          'ratio': BASE + ['cuts', 'R', 'two', 'one'],
          'vectors': BASE + ['cuts', 'R', 'two', 'one', 'arrP', 'arrQ'],
          'weights': BASE + ['cuts', 'R', 'two', 'one', 'arrP', 'arrQ', 'w2', 'w1'],
          'answer': BASE + ['cuts', 'R', 'two', 'one', 'arrP', 'arrQ', 'w2', 'w1', 'ans']}
def picture(only=None):
    body = ''.join(s for n_, s in parts if only is None or n_ in only)
    return (f'<svg viewBox="0 {-TOP} {W} {H + TOP}" xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-label="The route from P to Q, the point R that divides it in the ratio 2 : 1, and the position vectors drawn from the origin O">'
            + body + '</svg>')
svg = picture()


# which parts are ever on the figure together: labels of parts never shown together may share a place
def together(a, b):
    return a == b or any(a in st and b in st for st in STATES.values())


# ---------------- checks
def check():
    bad = []; ok = lambda c, msg: None if c else bad.append(msg)
    root = ET.fromstring(svg); tagname = lambda e: e.tag.split('}')[-1]
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\(|[ऀ-ॿ]', svg), 'forbidden content')
    ok(not re.search('[îĵ→⃗]', svg), 'a cap or arrow typed as a character')
    ok(not re.search(r'<(rect|ellipse|image|linearGradient|radialGradient|defs|style)\b', svg), 'a shape that is not a line, a dot or a label')
    names = [e.get('data-p') for e in root.iter() if e.get('data-p')]
    ok(names == ORDER, 'part order')
    ok(all(e.get('data-p') for e in root), 'something drawn outside the parts')
    ok(not any(e.get('data-on') is not None for e in root.iter()), 'nothing is there before Sir names it')
    ok(sum(1 for e in root.iter() if 'dr' in (e.get('class') or '').split() and e.get('data-p') == 'seg' and e.get('pathLength') == '1') == 1, 'the route is a pen stroke')
    ok(all(set(st) <= set(ORDER) for st in STATES.values()), 'a state names a part that does not exist')
    for (pt, s, x0, y0, x1, y1) in boxes:
        ok(MARGIN <= x0 and x1 <= W - MARGIN and MARGIN <= y0 and y1 <= H - MARGIN, f'{s!r} ({pt}) outside the margin')
    # no line runs through a label: the three arrows from O, the route, the brackets
    for (pt, s, x0, y0, x1, y1) in boxes:
        for tx, ty in ((XP, Y), (XQ, Y), (float(XB), Y)):
            if y0 >= OY or y1 <= Y: continue                              # below O or above the route: the arrows do not go there
            xs = [at_y(tx, ty, yy) for yy in (max(min(y0, OY), Y), max(min(y1, OY), Y))]
            ok(max(xs) < x0 - 4 or min(xs) > x1 + 4, f'the arrow to x={n2(tx)} runs through or touches {s!r} ({pt})')
        ok(y1 <= Y - 4 or y0 >= Y + 4 or x1 <= XP - 4 or x0 >= XQ + 4, f'the route runs through {s!r} ({pt})')
        if together(pt, 'two'):
            ok(y1 <= BT - 3 or y0 >= BB + 3, f'a bracket runs through {s!r} ({pt})')
    # labels apart from each other (letters of one run, and a weight beside its own vector, belong together)
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if a[0] == b[0] and a[0] == 'ans' and a[3] == b[3]: continue
            if {a[0], b[0]} in ({'arrQ', 'w2'}, {'arrP', 'w1'}): continue
            if not together(a[0], b[0]): continue
            gap = max(b[2] - a[4], a[2] - b[4], b[3] - a[5], a[3] - b[5])
            ok(gap >= GAP, f'{a[1]!r} ({a[0]}) and {b[1]!r} ({b[0]}) are only {gap:.1f} apart')
    # the answer's place is empty before the answer comes: nothing but the answer within GAP of it
    run = [b for b in boxes if b[0] == 'ans' and b[3] > OY]
    ax0, ay0, ax1, ay1 = min(b[2] for b in run), min(b[3] for b in run) - 6, max(b[4] for b in run), max(b[5] for b in run)
    ok(len(run) == 7 and ax0 > at_y(XQ, Y, OY) + GAP and ay0 > at_y_inv(ax0) + GAP, 'the answer touches the arrow to Q')
    ok(all(b in run or b[4] <= ax0 - GAP or b[2] >= ax1 + GAP or b[5] <= ay0 - GAP or b[3] >= ay1 + GAP for b in boxes), 'the place of the answer is not kept free')
    return bad


# ---------------- figure `ext` (part (iii) (b)): S divides PQ externally in 2 : 1
route_boxes = boxes
boxes = []                                # text() now records the labels of `ext`
EH = 112                                  # height of `ext` (no O and no position vectors: only where S lies)
EP, EQ, ES = 40, 200, 360                 # P, Q, S on the route; PS : QS = 320 : 160 = 2 : 1, Q the mid-point of PS
assert (ES - EP) == 2 * (ES - EQ) and (EP + ES) / 2 == EQ
EBT, EBB = 38, 46                         # bracket over QS (open towards the route)
LBT, LBB = 82, 74                         # bracket under PS (open towards the route)
eparts = []
eparts.append(('P', '<g data-p="P">' + dot(EP, Y, 1) + text('P', 'P', EP - 12, Y + 7, 'end', 'lb t1') + '</g>'))
eparts.append(('seg', f'<path data-p="seg" class="ln dr" pathLength="1" d="M{EP} {Y}H{EQ}"/>'))
eparts.append(('Q', '<g data-p="Q">' + dot(EQ, Y, 2) + text('Q', 'Q', EQ - 9, Y - 8, 'end', 'lb t2') + '</g>'))
eparts.append(('ext', f'<path data-p="ext" class="ln dash" d="M{EQ + DOT + 2} {Y}H{ES - DOT - 2}"/>'))
eparts.append(('S', '<g data-p="S">' + dot(ES, Y, 5) + text('S', 'S', ES + 12, Y + 7, 'start', 'lb t5') + '</g>'))
eparts.append(('qs', f'<g data-p="qs"><path class="ln thin s6" d="M{EQ + 2} {EBB}V{EBT}H{ES - 2}V{EBB}"/>'
               + text('qs', '1 part', (EQ + ES) / 2, 30, 'middle', 'lb t6') + '</g>'))
eparts.append(('ps', f'<g data-p="ps"><path class="ln thin s6" d="M{EP + 2} {LBB}V{LBT}H{ES - 2}V{LBB}"/>'
               + text('ps', '2 parts', (EP + ES) / 2, 100, 'middle', 'lb t6') + '</g>'))
ext_boxes = boxes
EORDER = [n_ for n_, _ in eparts]
svg_ext = (f'<svg viewBox="0 {-TOP} {W} {EH + TOP}" xmlns="http://www.w3.org/2000/svg" role="img" '
           'aria-label="The route from P to Q produced beyond Q to S, with QS one part and PS two parts: S divides PQ externally in the ratio 2 : 1">'
           + ''.join(s for _, s in eparts) + '</svg>')

def check_ext():
    bad = []; ok = lambda c, msg: None if c else bad.append(msg)
    root = ET.fromstring(svg_ext)
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|url\(|[ऀ-ॿ]', svg_ext), 'ext: forbidden content')
    ok([e.get('data-p') for e in root.iter() if e.get('data-p')] == EORDER, 'ext: part order')
    ok(all(e.get('data-p') for e in root), 'ext: something drawn outside the parts')
    for (pt, s, x0, y0, x1, y1) in ext_boxes:
        ok(MARGIN <= x0 and x1 <= W - MARGIN and MARGIN <= y0 and y1 <= EH - MARGIN, f'ext: {s!r} ({pt}) outside the margin')
        ok(y1 <= Y - 4 or y0 >= Y + 4 or x1 <= EP - 4 or x0 >= ES + 4, f'ext: the route runs through {s!r} ({pt})')
        # the bracket over QS (y 38 to 46, x from Q to S) and the one under PS (y 74 to 82, x from P to S)
        ok(y1 <= EBT - 3 or y0 >= EBB + 3 or x1 <= EQ - 4 or x0 >= ES + 4, f'ext: the bracket over QS runs through {s!r} ({pt})')
        ok(y1 <= LBB - 3 or y0 >= LBT + 3 or x1 <= EP - 4 or x0 >= ES + 4, f'ext: the bracket under PS runs through {s!r} ({pt})')
    for i, a in enumerate(ext_boxes):
        for b in ext_boxes[i + 1:]:
            gap = max(b[2] - a[4], a[2] - b[4], b[3] - a[5], a[3] - b[5])
            ok(gap >= GAP, f'ext: {a[1]!r} ({a[0]}) and {b[1]!r} ({b[0]}) are only {gap:.1f} apart')
    return bad

if __name__ == '__main__':
    if '--state' in sys.argv:
        i = sys.argv.index('--state'); open(sys.argv[i + 2], 'w', encoding='utf-8').write(picture(STATES[sys.argv[i + 1]]) + '\n')
        print('wrote', sys.argv[i + 2]); sys.exit(0)
    boxes = route_boxes
    bad = check() + check_ext()
    print(f'R = (2q + p)/3 = {tuple(int(x) for x in r)}; M = (p + q)/2 = {tuple(str(x) for x in mid)}; S = (2q − p)/1 = {tuple(int(x) for x in s_)}')
    print(f'route: cuts at x = {n2(XA)}, {n2(XB)}; parts: {" ".join(ORDER)} · ext: parts {" ".join(EORDER)}')
    if bad:
        print('NOT written:'); [print('  -', b) for b in bad]; sys.exit(1)
    open(os.path.join(HERE, 'fig_route.svg'), 'w', encoding='utf-8').write(svg + '\n')
    open(os.path.join(HERE, 'fig_ext.svg'), 'w', encoding='utf-8').write(svg_ext + '\n')
    print('wrote fig_route.svg', len(svg), 'characters; fig_ext.svg', len(svg_ext), 'characters')
