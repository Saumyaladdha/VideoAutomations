#!/usr/bin/env python3
"""Figure `curve` for c12-geo-world-population-01: the question's own demographic transition diagram (teachers' bank, Ch 2 Q1).

usage: python3 lessons/geography/c12-geo-world-population-01/fig_curve.py            # checks, prints the rates, writes fig_curve.svg
       python3 lessons/geography/c12-geo-world-population-01/fig_curve.py --write    # ... and puts the SVG into lesson.json → figures.curve

Curves over t = 0 to 1 (guide.md section 6):
  birth rate = 15.5 + 19.5 / (1 + e^(18(t − 0.57)))     solid blue
  death rate = 15   + 20   / (1 + e^(17(t − 0.32)))     dashed red
  a ripple of ± 0.7 where t < 0.15 or t > 0.85, opposite in the two lines so they cross each other.
  The ripple is a sine with a zero at P (t = 0.10) and at S (t = 0.94), so the printed rates there are the bare curves.

Parts, in the order Sir names them:
  ax                 the two axes with arrows, "CBR/CDR" along the vertical one, ticks 35 and 15 only, "Time"      (data-on)
  birth              the solid blue line + "Birth rate" (blue) above its level part between Q and R           (data-on)
  death              the dashed red line + "Death rate" (red) under the curve between Q and R                 (data-on)
  colP colQ colR colS  grey dotted column + bold letter + a transparent 44-unit tap rect; data-pick P, Q, R, S (data-on)
  ringS              green ring where the two lines meet on column S                       hidden until the pick (s03 ok:0.5)
  bands              three pale bands (edges t = 0.15, 0.85) with "Stage I/II/III" on top   hidden until the pick (s03 ok:1.2)
  gapQ               orange bracket between the two lines on column Q + "gap"   hidden until s03
  gapR               small red bracket between the two lines on column R                   hidden until s04 (with L4)
Never on it: country examples, "Natural Increase" shading, a fourth band, any number but 35 and 15.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- the curves
def ripple(t):
    if t < 0.15:
        return 0.7 * math.sin(2 * math.pi * t / 0.10)            # zeros at 0, 0.05, 0.10 (P), 0.15
    if t > 0.85:
        return 0.7 * math.sin(math.pi * (t - 0.85) / 0.045)      # zeros at 0.85, 0.895, 0.94 (S), 0.985
    return 0.0
base_b = lambda t: 15.5 + 19.5 / (1 + math.exp(18 * (t - 0.57)))
base_d = lambda t: 15 + 20 / (1 + math.exp(17 * (t - 0.32)))
birth = lambda t: base_b(t) + ripple(t)
death = lambda t: base_d(t) - ripple(t)
POS = {'P': 0.10, 'Q': 0.33, 'R': 0.66, 'S': 0.94}
WANT = {'P': (35.0, 34.5), 'Q': (34.7, 24.2), 'R': (18.7, 15.1), 'S': (15.5, 15.0)}

# ---------------- the drawing (viewBox units)
W, H = 340, 210
XL, XR = 52.0, 330.0                   # t = 0 and t = 1
Y35, Y15 = 60.0, 150.0                 # rate 35 and rate 15
AX_X, AX_Y = 48.0, 186.0               # vertical axis at x, time axis at y
COL_TOP = 45.0                         # dotted columns run from the time axis up to here
LET_Y = 40.0                           # baseline of P, Q, R, S (6 px clear of the stage names above, rules 2: labels never touch)
STG_Y = 13.0                           # baseline of the stage names
TAP_W = 44.0
X = lambda t: XL + (XR - XL) * t
Y = lambda r: Y15 - (r - 15) * (Y15 - Y35) / 20
f1 = lambda v: f'{v:.1f}'
BLUE, RED, GREEN, GREY, NAVY = '#1A56C4', '#D7332F', '#14833F', '#8A94A6', '#1B2A4E'

N = 280
TS = [k / N for k in range(N + 1)]
def path(fn):
    return 'M' + 'L'.join(f'{f1(X(t))} {f1(Y(fn(t)))}' for t in TS)

def head(x, y, dx, dy):
    return f'M{f1(x - 9 * dx - 4.5 * dy)} {f1(y - 9 * dy - 4.5 * dx)}L{f1(x)} {f1(y)}L{f1(x - 9 * dx + 4.5 * dy)} {f1(y - 9 * dy + 4.5 * dx)}'

parts = []
# bands first: they sit behind everything
edges = [0.0, 0.15, 0.85, 1.0]
fills = ['#E3EEFB', '#FCEFD9', '#E2F3E7']
names = ['Stage I', 'Stage II', 'Stage III']
b = '<g data-p="bands">'
for k in range(3):
    x0, x1 = X(edges[k]), X(edges[k + 1])
    b += f'<rect x="{f1(x0)}" y="2" width="{f1(x1 - x0)}" height="{f1(AX_Y - 2)}" fill="{fills[k]}"/>'
for k in range(3):
    cx = (X(edges[k]) + X(edges[k + 1])) / 2
    anchor, tx = ('end', XR + 4) if k == 2 else ('middle', cx)          # "Stage III" is wider than its band: it ends at the frame, never past it
    b += f'<text class="lb sm" x="{f1(tx)}" y="{f1(STG_Y)}" text-anchor="{anchor}" style="font-weight:700">{names[k]}</text>'
b += '</g>'
parts.append(b)

# axes
parts.append('<g data-p="ax" data-on>'
             f'<path class="ln" style="stroke-width:2.2" d="M{f1(AX_X)} {f1(AX_Y)}H{f1(XR + 6)}{head(XR + 6, AX_Y, 1, 0)}"/>'
             f'<path class="ln" style="stroke-width:2.2" d="M{f1(AX_X)} {f1(AX_Y)}V{f1(COL_TOP - 6)}{head(AX_X, COL_TOP - 6, 0, -1)}"/>'
             f'<path class="ln" style="stroke-width:2" d="M{f1(AX_X - 5)} {f1(Y35)}H{f1(AX_X)}M{f1(AX_X - 5)} {f1(Y15)}H{f1(AX_X)}"/>'
             f'<text class="lb sm" x="{f1(AX_X - 8)}" y="{f1(Y35 + 5)}" text-anchor="end">35</text>'
             f'<text class="lb sm" x="{f1(AX_X - 8)}" y="{f1(Y15 + 5)}" text-anchor="end">15</text>'
             f'<text class="lb" x="0" y="0" text-anchor="middle" transform="translate(19 {f1((Y35 + Y15) / 2)}) rotate(-90)">CBR/CDR</text>'
             f'<text class="lb" x="{f1(XR + 4)}" y="{f1(H - 4)}" text-anchor="end">Time</text>'
             '</g>')

# the two lines with their labels
parts.append('<g data-p="birth" data-on pointer-events="none">'
             f'<path d="{path(birth)}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<text class="lb sm b" x="{f1(X(0.39))}" y="{f1(Y35 - 8)}">Birth rate</text></g>')
parts.append('<g data-p="death" data-on pointer-events="none">'
             f'<path d="{path(death)}" fill="none" stroke="{RED}" stroke-width="2.8" stroke-dasharray="8 5" stroke-linejoin="round"/>'
             f'<text class="lb sm r" x="{f1(X(0.39))}" y="{f1(Y15 + 22)}">Death rate</text></g>')

# the four positions (above the lines so the tap rect catches every tap)
for L, t in POS.items():
    x = X(t)
    parts.append(f'<g data-p="col{L}" data-pick="{L}" data-on>'
                 f'<path d="M{f1(x)} {f1(AX_Y)}V{f1(COL_TOP)}" fill="none" stroke="{GREY}" stroke-width="1.8" stroke-dasharray="0.1 5" stroke-linecap="round"/>'
                 f'<text class="lb" x="{f1(x)}" y="{f1(LET_Y)}" text-anchor="middle" style="font-weight:700;font-size:19px">{L}</text>'
                 f'<rect x="{f1(x - TAP_W / 2)}" y="20" width="{f1(TAP_W)}" height="{f1(AX_Y - 20 + 4)}" fill="transparent"/></g>')

# ring on S
xs = X(POS['S']); ys = Y((birth(POS['S']) + death(POS['S'])) / 2)
parts.append(f'<circle data-p="ringS" cx="{f1(xs)}" cy="{f1(ys)}" r="11" fill="none" stroke="{GREEN}" stroke-width="2.8" pointer-events="none"/>')

# bracket at Q: the growth is the gap between the lines (wide here)
ORANGE = '#E07B00'
xq = X(POS['Q']); qb = Y(birth(POS['Q'])); qd = Y(death(POS['Q'])); qx = xq + 9
parts.append(f'<g data-p="gapQ" pointer-events="none"><path d="M{f1(qx - 5)} {f1(qb + 3)}H{f1(qx)}V{f1(qd - 3)}H{f1(qx - 5)}" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<text class="lb sm" x="{f1(qx + 5)}" y="{f1((qb + qd) / 2 + 5)}" style="fill:{ORANGE};font-weight:700">gap</text></g>')

# bracket at R
xr = X(POS['R']); yb = Y(birth(POS['R'])); yd = Y(death(POS['R']))
bx = xr + 9
parts.append(f'<path data-p="gapR" d="M{f1(bx - 5)} {f1(yb + 2.5)}H{f1(bx)}V{f1(yd - 2.5)}H{f1(bx - 5)}" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" pointer-events="none"/>')

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="Demographic transition diagram: birth rate and death rate against time, with four positions P, Q, R and S">'
       + ''.join(parts) + '</svg>')

# ---------------- checks
def check():
    bad = []
    ok = lambda c, m: None if c else bad.append(m)
    print('position   t     birth  death   gap')
    for L, t in POS.items():
        br, dr = birth(t), death(t)
        print(f'   {L}     {t:.2f}   {br:5.1f}  {dr:5.1f}  {br - dr:5.1f}')
        ok((round(br, 1), round(dr, 1)) == WANT[L], f'{L}: {br:.1f}/{dr:.1f}, wanted {WANT[L]}')
    # the gap at R in px, less the two half strokes
    clear = (Y(death(POS['R'])) - Y(birth(POS['R']))) - 1.5 - 1.4
    print(f'gap at R: {birth(POS["R"]) - death(POS["R"]):.1f} per 1000 = {clear:.1f} units of clear board between the strokes')
    ok(clear > 10, 'the lines (nearly) touch at R')
    # who falls first: first t where the bare curve is 1 below its top
    tb = next(t for t in [k / 1000 for k in range(1001)] if base_b(t) < 34.0)
    td = next(t for t in [k / 1000 for k in range(1001)] if base_d(t) < 34.0)
    print(f'death rate starts falling at t = {td:.2f}, birth rate at t = {tb:.2f}')
    ok(td < tb, 'the death rate falls after the birth rate')
    # ripples cross at the start
    diffs = [birth(t) - death(t) for t in TS if t < 0.15]
    ok(min(diffs) < 0 < max(diffs), 'the two lines do not cross at the start')
    # tap rects
    rects = sorted((float(m.group(1)), float(m.group(1)) + float(m.group(2))) for m in re.finditer(r'<rect x="([\d.]+)" y="20" width="([\d.]+)"', svg))
    ok(len(rects) == 4 and all(rects[k][1] <= rects[k + 1][0] for k in range(3)), 'tap rects overlap')
    ok(all(r[1] - r[0] >= 36 * W / 360 for r in rects) and rects[0][0] >= 0 and rects[-1][1] <= W, 'tap rect too narrow or off the figure')
    print('tap rects:', ', '.join(f'{a:.1f}-{b:.1f}' for a, b in rects))
    # what is written on it
    texts = re.findall(r'>([^<>]+)</text>', svg)
    nums = [t for t in texts if re.search(r'\d', t)]
    ok(sorted(nums) == ['15', '35'], f'numbers on the figure: {nums}')
    ok(texts.count('Stage I') + texts.count('Stage II') + texts.count('Stage III') == 3 and not any('IV' in t for t in texts), 'not exactly three stages')
    ok(not re.search(r'Natural|Increase|India|Japan|Bangladesh|Sweden|Afghan|expanding|stationary|declining|Early|Late', ' '.join(texts), re.I), 'a forbidden word is on it')
    ok(not re.search(r'<script|\son\w+=|foreignObject|href', svg), 'script or outside link')
    order = re.findall(r'data-p="([^"]+)"', svg)
    print('data-p in the file:', ' '.join(order))
    if bad:
        print('FAILED:\n  ' + '\n  '.join(bad)); sys.exit(1)
    print('all checks pass')

check()
open(os.path.join(HERE, 'fig_curve.svg'), 'w').write(svg + '\n')
print('wrote fig_curve.svg', len(svg), 'bytes')
if '--write' in sys.argv:
    lp = os.path.join(HERE, 'lesson.json')
    d = json.load(open(lp)); d.setdefault('figures', {})['curve'] = svg
    json.dump(d, open(lp, 'w'), ensure_ascii=False, indent=1); print('put into lesson.json → figures.curve')
