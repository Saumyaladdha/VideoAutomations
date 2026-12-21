#!/usr/bin/env python3
"""Figure `pedigree` for c12-bio-inheritance-01: the thalassemia family of the teachers' bank, Biology page 12 (Q5).

usage: python3 lessons/biology/c12-bio-inheritance-01/fig_pedigree.py            # checks the figure, writes fig_pedigree.svg
       python3 lessons/biology/c12-bio-inheritance-01/fig_pedigree.py --write    # ... and puts the SVG into lesson.json -> figures.pedigree
look:  node pipeline/tools/render_svg.js lessons/biology/c12-bio-inheritance-01/fig_pedigree.svg out.png [--hide]

The family, exactly as printed (symbols as in NCERT Class 12 Biology, Figure 4.13: square male, circle female, filled = affected):
  I    1 unaffected male  ===  2 unaffected female
  II   1 unaffected male, 2 AFFECTED female, 3 unaffected male (children of I-1 x I-2);  3  ===  4 unaffected female (married in)
  III  1 AFFECTED male, 2 unaffected female (children of II-3 x II-4)

Parts (data-p), in the order Sir uses them:
  on from the start   bands (figure polish: a soft tint behind each generation), lines, gen (I, II, III), legend, and the eight people, each with its number:
                      I-1  I-2  II-1  II-2  II-3  II-4  III-1  III-2
  hidden until shown  g-II-2 ("aa")                 s03, on "so II-2 is aa"
                      g-I-1, g-I-2 ("Aa")           s04, when ask 1 is answered
                      ring-II-2, ring-I-1           s05, when ask 2 (the tap) is answered; hidden again at the start of s06
                      g-II-3, g-II-4 ("Aa"), g-III-1 ("aa"), g-III-2 ("AA or Aa")   s06, when the sort is answered
                      g-II-1 ("AA or Aa")           s08, when ask 4 is answered
  visual review fix 1: III-2 now has a genotype part, the sort's third bin ("AA or Aa"); it sits under her number,
  so the figure is 22 units taller.
Tap targets (data-pick): only the four parents I-1, I-2, II-3, II-4 (a 52 x 52 transparent rectangle each).
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 272
S = 13.0                 # half of a symbol: symbols are 26 units across
SW = 2.6                 # stroke of class "ln" (player.css)
EDGE = 8.0               # every label stays this far inside the viewBox
GAP = 6.0                # every hidden label stays this far from every line, symbol, number and other label
HIT = 52.0               # side of a tap rectangle
RING = 19.0              # half-size of a highlight ring (6 units clear of the symbol)

# rows: the page's three generations, 74 and 75 apart so that a genotype fits between a number and the next row
# round 1 (screen review fix 4): person numbers and legend 15 -> 21, genotypes 19 -> 26, numerals 19 -> 22, so they read on a phone
# at fig size "s"; the rows moved apart to make room, and II-3 x II-4 hang their sibship bar below the genotype labels of row II.
NUM_FS, GEN_FS, LEG_FS, GN_FS = 21, 26, 21, 22
ROW = {'I': 30.0, 'II': 106.0, 'III': 200.0}
BAR_DY = {'I-1': 44.0, 'II-3': 70.0}   # sibship bar below its parents' row (by father)
NUM_DY = 37.5            # baseline of the number under a symbol
GEN_DY = 61.5            # baseline of a genotype written under a number
NUMERAL_X = 14.0

# people: id -> (generation, number, sex, affected, x). x from the page image (scaled 0.9); III-1 and III-2 set wider apart.
PEOPLE = [
    ('I-1', 'I', 1, 'M', False, 152.0), ('I-2', 'I', 2, 'F', False, 250.0),
    ('II-1', 'II', 1, 'M', False, 79.0), ('II-2', 'II', 2, 'F', True, 177.0), ('II-3', 'II', 3, 'M', False, 274.0), ('II-4', 'II', 4, 'F', False, 372.0),
    ('III-1', 'III', 1, 'M', True, 290.0), ('III-2', 'III', 2, 'F', False, 356.0),
]
POS = {p[0]: (p[5], ROW[p[1]]) for p in PEOPLE}
SEX = {p[0]: p[3] for p in PEOPLE}
AFFECTED = {p[0] for p in PEOPLE if p[4]}
FAMILIES = [('I-1', 'I-2', ['II-1', 'II-2', 'II-3']), ('II-3', 'II-4', ['III-1', 'III-2'])]   # father, mother, children
PICKS = ['I-1', 'I-2', 'II-3', 'II-4']
# what the lesson derives (teachers' model answer): affected = aa; the four parents of an affected child = Aa; II-1 = AA or Aa
GENOTYPE = {'II-2': 'aa', 'III-1': 'aa', 'I-1': 'Aa', 'I-2': 'Aa', 'II-3': 'Aa', 'II-4': 'Aa', 'II-1': 'AA or Aa', 'III-2': 'AA or Aa'}
RINGS = ['II-2', 'I-1']
ORDER_HIDDEN = ['g-II-2', 'g-I-1', 'g-I-2', 'ring-II-2', 'ring-I-1', 'g-II-3', 'g-II-4', 'g-III-1', 'g-III-2', 'g-II-1']

# ink of each string in the player's handwriting font (Caveat Brush), measured in Chrome with canvas measureText:
# (advance width, ink left of the start, ink right of the start, ink above the baseline, ink below the baseline) at the size given
INK = {
    ('I', 19): (7.22, 0.05, 7.56, 12.14, 1.19), ('II', 19): (14.44, 0.05, 14.85, 12.76, 1.21), ('III', 19): (21.66, 0.05, 21.84, 12.83, 1.21),   # bold
    ('1', 15): (5.22, -0.16, 4.68, 9.69, 0.14), ('2', 15): (6.24, -0.30, 5.91, 9.91, 0.20), ('3', 15): (6.39, -0.22, 5.84, 9.63, 0.23), ('4', 15): (6.90, 0.33, 7.86, 9.72, 0.29),
    ('aa', 19): (16.72, -0.84, 16.42, 8.34, 0.99), ('Aa', 19): (17.06, -0.44, 17.08, 11.84, 1.05), ('AA or Aa', 19): (56.60, -0.44, 56.62, 12.52, 1.05),
    ('Affected', 15): (45.21, -0.34, 44.77, 10.80, 0.87), ('Unaffected', 15): (58.03, -0.73, 57.27, 10.80, 1.17),
}
# the larger sizes: a font's ink scales with its size
for (_t, _s), _v in list(INK.items()):
    _new = {15: (NUM_FS,) if _t in '1234' else (LEG_FS,), 19: (GN_FS,) if _t in ('I', 'II', 'III') else (GEN_FS,)}[_s][0]
    INK[(_t, _new)] = tuple(round(x * _new / _s, 2) for x in _v)
for _k in [k for k in INK if k[1] in (15, 19)]: del INK[_k]
def ink(txt, size, x, y, anchor='start'):
    w, l, r, a, d = INK[(txt, size)]; x0 = x if anchor == 'start' else (x - w / 2 if anchor == 'middle' else x - w)
    return ('box', x0 - l, y - a, x0 + r, y + d)

f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
box = lambda x0, y0, x1, y1: ('box', min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
def seg(x0, y0, x1, y1, sw=SW):            # an axis-parallel stroke with round ends, as the area it inks
    return box(min(x0, x1) - sw / 2, min(y0, y1) - sw / 2, max(x0, x1) + sw / 2, max(y0, y1) + sw / 2)
def dist(a, b):
    """gap between two inked shapes: ('box', x0, y0, x1, y1) or ('circ', cx, cy, r)"""
    if a[0] == 'circ' and b[0] == 'circ': return math.hypot(a[1] - b[1], a[2] - b[2]) - a[3] - b[3]
    if a[0] == 'circ': a, b = b, a
    if b[0] == 'circ':
        dx = max(a[1] - b[1], 0, b[1] - a[3]); dy = max(a[2] - b[2], 0, b[2] - a[4]); return math.hypot(dx, dy) - b[3]
    dx = max(a[1] - b[3], 0, b[1] - a[3]); dy = max(a[2] - b[4], 0, b[2] - a[4]); return math.hypot(dx, dy)

# ---------------- geometry
shapes = {}                                  # name -> list of inked shapes (for the checks)
def symbol_shape(pid):
    x, y = POS[pid]; return ('circ', x, y, S + SW / 2) if SEX[pid] == 'F' else box(x - S - SW / 2, y - S - SW / 2, x + S + SW / 2, y + S + SW / 2)

# lines: mating line between the inner edges of the two symbols, a drop from its middle to the sibship bar, a short drop to each child
line_d, line_shapes, MID = [], [], {}
for (fa, mo, kids) in FAMILIES:
    (xf, yf), (xm, ym) = POS[fa], POS[mo]; assert yf == ym and xf < xm
    mid = (xf + xm) / 2; bar = yf + BAR_DY[fa]; xs = [POS[k][0] for k in kids]; top = POS[kids[0]][1] - S
    MID[(fa, mo)] = (mid, bar)
    line_d.append(f'M{f(xf + S)} {f(yf)}H{f(xm - S)}'); line_shapes.append(seg(xf + S, yf, xm - S, yf))
    line_d.append(f'M{f(mid)} {f(yf)}V{f(bar)}'); line_shapes.append(seg(mid, yf, mid, bar))
    line_d.append(f'M{f(xs[0])} {f(top)}V{f(bar)}H{f(xs[-1])}V{f(top)}'); line_shapes += [seg(xs[0], bar, xs[-1], bar), seg(xs[0], bar, xs[0], top), seg(xs[-1], bar, xs[-1], top)]
    for xk in xs[1:-1]:
        line_d.append(f'M{f(xk)} {f(bar)}V{f(top)}'); line_shapes.append(seg(xk, bar, xk, top))
shapes['lines'] = line_shapes
lines_svg = f'<path data-p="lines" data-on class="ln" d="{"".join(line_d)}"/>'

# people: tap rectangle (parents only), symbol, number
# colour pass: affected = crimson (palette 4) with a rounded gradient; every unaffected person = blue (palette 1), all alike,
# so colour tells only what the printed symbols already tell (filled or open), never who is a carrier.
FILL = ' style="fill:url(#pedigree-gA)"'
OPEN = ' style="fill:url(#pedigree-gU)"'
DEFS = ('<defs>'
        '<radialGradient id="pedigree-gA" cx="0.34" cy="0.3" r="0.9">'
        '<stop offset="0" stop-color="#F59AA6"/><stop offset="0.55" stop-color="#D2495E"/><stop offset="1" stop-color="#A32238"/></radialGradient>'
        '<radialGradient id="pedigree-gU" cx="0.34" cy="0.3" r="0.9">'
        '<stop offset="0" stop-color="#FFFFFF"/><stop offset="0.55" stop-color="#EAF3FC"/><stop offset="1" stop-color="#BBD7F2"/></radialGradient>'
        '</defs>')
# figure polish: a soft band behind each generation (grandparents, parents, children), so the three rows read as three levels of
# one family tree. Decoration only: on from the start, behind everything, no words; the printed symbols are untouched.
BANDS = [(6.0, 72.0, '#F1F6FC'), (82.0, 172.0, '#FDF6E6'), (181.0, 266.0, '#EFF8F1')]    # (top, bottom, tint) of rows I, II, III
bands_svg = '<g data-p="bands" data-on>' + ''.join(
    f'<rect x="4" y="{f(y0)}" width="{W - 8}" height="{f(y1 - y0)}" rx="12" style="fill:{c}"/>' for (y0, y1, c) in BANDS) + '</g>'
people_svg, hit = [], {}
for (pid, gen, n, sex, aff, x) in PEOPLE:
    y = ROW[gen]; inner = ''
    if pid in PICKS:
        hit[pid] = (x - HIT / 2, y - HIT / 2, x + HIT / 2, y + HIT / 2)
        inner += f'<rect x="{f(x - HIT / 2)}" y="{f(y - HIT / 2)}" width="{f(HIT)}" height="{f(HIT)}" fill="transparent"/>'
    fill, col = (FILL, 's4') if aff else (OPEN, 's1')
    inner += (f'<circle class="ln {col} dep"{fill} cx="{f(x)}" cy="{f(y)}" r="{f(S)}"/>' if sex == 'F'
              else f'<rect class="ln {col} dep"{fill} x="{f(x - S)}" y="{f(y - S)}" width="{f(2 * S)}" height="{f(2 * S)}"/>')
    inner += f'<text class="lb sm" style="font-size:{NUM_FS}px" x="{f(x)}" y="{f(y + NUM_DY)}" text-anchor="middle">{n}</text>'
    pick = f' data-pick="{pid}"' if pid in PICKS else ''
    people_svg.append(f'<g data-p="{pid}" data-on{pick}>{inner}</g>')
    shapes[pid] = [symbol_shape(pid), ink(str(n), NUM_FS, x, y + NUM_DY, 'middle')]

# generation numerals at the left, level with each row
gen_svg = '<g data-p="gen" data-on>' + ''.join(
    f'<text class="lb" style="font-weight:700;font-size:{GN_FS}px" x="{f(NUMERAL_X)}" y="{f(y + 7)}">{g}</text>' for g, y in ROW.items()) + '</g>'
shapes['gen'] = [ink(g, GN_FS, NUMERAL_X, y + 7) for g, y in ROW.items()]

# legend, last, at the bottom left: filled square "Affected", open square "Unaffected"
LEG_Y, SQ = 240.0, 15.0
LEG = [(14.0, True, 'Affected'), (112.0, False, 'Unaffected')]
legend_svg = '<g data-p="legend" data-on>'; shapes['legend'] = []
for (lx, filled, word) in LEG:
    legend_svg += (f'<rect class="ln thin {"s4" if filled else "s1"}"{FILL if filled else OPEN} x="{f(lx)}" y="{f(LEG_Y - SQ + 1)}" width="{f(SQ)}" height="{f(SQ)}"/>'
                   f'<text class="lb sm" style="font-size:{LEG_FS}px" x="{f(lx + SQ + 7)}" y="{f(LEG_Y)}">{word}</text>')
    shapes['legend'] += [box(lx - 0.8, LEG_Y - SQ + 0.2, lx + SQ + 0.8, LEG_Y + 1.8), ink(word, LEG_FS, lx + SQ + 7, LEG_Y)]
legend_svg += '</g>'

# highlight rings (green, drawn like a pen stroke): a circle round a circle, a rounded square round a square, both 6 units clear
ring_svg = {}
for pid in RINGS:
    x, y = POS[pid]
    if SEX[pid] == 'F':
        ring_svg[pid] = f'<circle data-p="ring-{pid}" class="ln good dr glow" pathLength="1" cx="{f(x)}" cy="{f(y)}" r="{f(RING)}"/>'
        shapes[f'ring-{pid}'] = [('circ', x, y, RING + SW / 2)]
    else:
        ring_svg[pid] = f'<rect data-p="ring-{pid}" class="ln good dr glow" pathLength="1" x="{f(x - RING)}" y="{f(y - RING)}" width="{f(2 * RING)}" height="{f(2 * RING)}" rx="8"/>'
        shapes[f'ring-{pid}'] = [box(x - RING - SW / 2, y - RING - SW / 2, x + RING + SW / 2, y + RING + SW / 2)]

# genotype labels: under the number where there is room; beside the symbol where a sibship bar or the legend is in the way
SIDE = RING + SW / 2 + GAP + 0.7            # beside a symbol: clear of the symbol and of its ring
G_AT = {                                    # (x, baseline, anchor)
    'II-2': (POS['II-2'][0], ROW['II'] + GEN_DY, 'middle'),
    'III-1': (POS['III-1'][0] - S - SW / 2 - GAP - 0.7, ROW['III'] + 8, 'end'),
    'I-1': (POS['I-1'][0] - SIDE, ROW['I'] + 8, 'end'),
    'I-2': (POS['I-2'][0] + SIDE, ROW['I'] + 8, 'start'),
    'II-3': (POS['II-3'][0], ROW['II'] + GEN_DY, 'middle'),   # the sibship bar of II-3 x II-4 runs below these two
    'II-4': (POS['II-4'][0], ROW['II'] + GEN_DY, 'middle'),
    'II-1': (POS['II-1'][0], ROW['II'] + GEN_DY, 'middle'),
    'III-2': (W - EDGE - 1, ROW['III'] + GEN_DY, 'end'),     # under her number, kept inside the right edge
}
gen_label_svg = {}
GCOL = {'aa': 't4', 'Aa': 't2', 'AA or Aa': 't1'}   # aa crimson like the affected symbols, carrier Aa orange, AA or Aa blue like the unaffected
for pid, (gx, gy, anchor) in G_AT.items():
    a = '' if anchor == 'start' else f' text-anchor="{anchor}"'
    gen_label_svg[pid] = f'<text data-p="g-{pid}" class="lb {GCOL[GENOTYPE[pid]]}" style="font-size:{GEN_FS}px" x="{f(gx)}" y="{f(gy)}"{a}>{GENOTYPE[pid]}</text>'
    shapes[f'g-{pid}'] = [ink(GENOTYPE[pid], GEN_FS, float(f(gx)), float(f(gy)), anchor)]

hidden_svg = {**{f'g-{k}': v for k, v in gen_label_svg.items()}, **{f'ring-{k}': v for k, v in ring_svg.items()}}
svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Pedigree of a family with thalassemia">'
       + DEFS + bands_svg + lines_svg + ''.join(people_svg) + gen_svg + legend_svg + ''.join(hidden_svg[k] for k in ORDER_HIDDEN) + '</svg>')

# ---------------- checks
def check():
    import re
    bad = []; ok = lambda cond, msg: None if cond else bad.append(msg)
    # 1. the family as printed on the bank's page
    printed = {'I-1': ('M', 0), 'I-2': ('F', 0), 'II-1': ('M', 0), 'II-2': ('F', 1), 'II-3': ('M', 0), 'II-4': ('F', 0), 'III-1': ('M', 1), 'III-2': ('F', 0)}
    drawn = {}
    for m in re.finditer(r'<g data-p="([IV]+-\d)" data-on[^>]*>(.*?)</g>', svg):
        g = m.group(2); sym = re.search(r'<(circle|rect) class="ln s[14] dep" style="fill:url\(#pedigree-g([AU])\)"', g)
        drawn[m.group(1)] = ('F' if sym.group(1) == 'circle' else 'M', 1 if sym.group(2) == 'A' else 0)
        ok(re.search(r'>(\d)</text>', g).group(1) == m.group(1).split('-')[1], f'{m.group(1)}: wrong number under the symbol')
    ok(drawn == printed, f'people differ from the page: {drawn}')
    ok(sorted(k for k, v in drawn.items() if v[1]) == ['II-2', 'III-1'], 'filled symbols must be II-2 and III-1 only')
    xs = lambda gen: [POS[p[0]][0] for p in PEOPLE if p[1] == gen]
    ok(all(xs(g) == sorted(xs(g)) for g in ROW), 'people of a generation are not in the printed order (left to right)')
    for (fa, mo, kids) in FAMILIES:
        mid, bar = MID[(fa, mo)]; kx = [POS[k][0] for k in kids]
        ok(kx[0] <= mid <= kx[-1], f'{fa} x {mo}: the drop at x = {mid} misses the sibship bar {kx[0]}..{kx[-1]}')
        ok(POS[fa][1] + S + SW < bar < POS[kids[0]][1] - S - SW, f'{fa} x {mo}: the sibship bar is not between the two rows')
    ok('II-4' not in FAMILIES[0][2], 'II-4 is married in: she must not hang from the sibship bar of I-1 x I-2')
    # 2. parts
    parts = re.findall(r'data-p="([^"]+)"', svg); on = re.findall(r'data-p="([^"]+)" data-on', svg)
    ok(len(parts) == len(set(parts)), 'a part name is used twice')
    ok(on == ['bands', 'lines'] + [p[0] for p in PEOPLE] + ['gen', 'legend'], f'parts on from the start: {on}')
    for (y0, y1, _c) in BANDS: ok(0 <= y0 < y1 <= H, 'a generation band leaves the viewBox')
    ok(all(BANDS[i][0] < ROW[g] - S and ROW[g] + S < BANDS[i][1] for i, g in enumerate(ROW)), 'a symbol is not inside the band of its generation')
    ok([p for p in parts if p not in on] == ORDER_HIDDEN, 'hidden parts are not in the order Sir uses them')
    ok(re.findall(r'data-pick="([^"]+)"', svg) == PICKS, 'tap targets must be the four parents only')
    for k, t in GENOTYPE.items():
        ok(re.search(rf'<text data-p="g-{k}" class="lb {GCOL[t]}"[^>]*>{t}</text>', svg), f'g-{k} should read {t}')
    ok(all(GENOTYPE[k] == 'aa' for k in AFFECTED) and all(GENOTYPE[k] != 'aa' for k in GENOTYPE if k not in AFFECTED), 'aa only for the affected')
    for (fa, mo, kids) in FAMILIES:
        if any(k in AFFECTED for k in kids): ok(GENOTYPE[fa] == GENOTYPE[mo] == 'Aa', f'{fa} and {mo} have an affected child: both Aa')
    # 3. tap rectangles: at least 32 px on a 330 px phone, not overlapping, inside the viewBox, each holding its own symbol only
    ok(HIT * 330 / W >= 32, 'tap rectangle under 32 px')
    hk = list(hit)
    for i, a in enumerate(hk):
        ok(hit[a][0] >= 0 and hit[a][1] >= 0 and hit[a][2] <= W and hit[a][3] <= H, f'tap rectangle of {a} leaves the viewBox')
        for b in hk[i + 1:]:
            ok(dist(('box',) + hit[a], ('box',) + hit[b]) > 0, f'tap rectangles of {a} and {b} overlap')
        for (pid, *_ ) in PEOPLE:
            if pid != a: ok(dist(('box',) + hit[a], symbol_shape(pid)) > 0, f'tap rectangle of {a} reaches the symbol of {pid}')
    # 4. labels inside the edge; smallest text 15
    for name, shp in shapes.items():
        for s in shp:
            b = s[1:] if s[0] == 'box' else (s[1] - s[3], s[2] - s[3], s[1] + s[3], s[2] + s[3])
            is_text = name.startswith('g-') or name in ('gen', 'legend') or (name in POS and s[0] == 'box' and s is shp[1])
            m = EDGE if is_text else 4
            ok(b[0] >= m - 0.05 and b[1] >= m - 0.05 and b[2] <= W - m + 0.05 and b[3] <= H - m + 0.05, f'{name} is less than {m} units inside the edge: {[round(v, 1) for v in b]}')
    ok(all(k[1] >= 15 for k in INK), 'text under 15 units')
    # 5. clearances. Every hidden genotype label: GAP from every line, symbol, number, numeral, legend, ring and other label.
    print('clearance of each hidden part (nearest other thing, units):')
    for name in ORDER_HIDDEN:
        best = (1e9, None)
        for other, shp in shapes.items():
            if other == name: continue
            if name.startswith('ring-') and other == 'lines': continue                      # a ring crosses the lines of its own symbol
            if name.startswith('ring-') and other == name[5:]: shp = shp[1:]               # ... and surrounds that symbol: only its number counts
            d = min(dist(a, b) for a in shapes[name] for b in shp)
            if d < best[0]: best = (d, other)
        need = GAP if name.startswith('g-') else 3.0
        print(f'  {name:10s} {best[0]:5.1f} from {best[1]}')
        ok(best[0] >= need - 0.05, f'{name} is only {best[0]:.1f} from {best[1]} (needs {need})')
    for pid in RINGS:
        ok(RING - S - SW >= 3, f'ring-{pid} too tight on its symbol')
    # 6. things that are on from the start do not touch each other (numbers, symbols, lines, numerals, legend)
    names = [n for n in shapes if not n.startswith(('g-', 'ring-'))]
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for sa in shapes[a]:
                for sb in shapes[b]:
                    d = dist(sa, sb)
                    if 'lines' in (a, b) and (sa if a in POS else sb) is shapes.get(a if a in POS else b, [None])[0]: continue   # a line ends on the symbol it joins
                    ok(d >= 3.0, f'{a} and {b} are only {d:.1f} apart')
    for pid in POS:
        ok(dist(*shapes[pid]) >= 3.0, f'{pid}: the number touches its symbol')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print(f'all checks passed: {len(PEOPLE)} people, filled = {sorted(AFFECTED)}, taps = {PICKS}')

if __name__ == '__main__':
    check()
    out = os.path.join(HERE, 'fig_pedigree.svg')
    open(out, 'w', encoding='utf-8').write(svg + '\n'); print('wrote', out, f'({len(svg)} characters)')
    print('parts on:', ' '.join(['bands', 'lines'] + [p[0] for p in PEOPLE] + ['gen', 'legend'])); print('parts hidden:', ' '.join(ORDER_HIDDEN))
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json')
        if not os.path.exists(lp): sys.exit('no lesson.json yet: nothing written into it')
        L = json.load(open(lp, encoding='utf-8')); L.setdefault('figures', {})['pedigree'] = svg
        json.dump(L, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('figures.pedigree written into', lp)
