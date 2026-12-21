#!/usr/bin/env python3
"""Figure `lab` for c12-chem-d-block-01: the story picture, drawn part by part (the opening of the lesson).

usage: python3 fig_lab.py            checks the figure, writes fig_lab.svg (make_lesson.py reads it)

The scene is a real corner of the chemistry lab: a tiled wall with a periodic-table poster and a small shelf, a wooden bench, a wooden
test-tube rack on it. Abhishek stands behind the bench in his lab coat and pours from a glass reagent bottle into the tube in the rack.

Parts, in the order Sir tells the story:
  room     the lab itself: wall, poster, shelf, bench and the test-tube rack (there from the start: the setting, no chemistry in it)
  name     "Abhishek's test tube" (navy, top left)
  abhi     Abhishek behind the bench: head from the scene kit, lab coat over a blue shirt, a pen in the pocket
  wow      his surprise when the colour turns: raised eyebrows, an open mouth and an orange "!" (shown with the swap to orange)
  tube     the glass test tube standing in the rack
  drops    three small drops at the bottom, a leader and "a few drops :" (blue)
  q        a red "?" after that colon: what were the drops?
  bottle   his arm holding the glass bottle of potassium chromate, tilted to pour (the liquid lies level inside it), labelled K2CrO4 (gold)
  pour     the yellow stream from the bottle's mouth, over the rim, down into the tube (draws itself)
  st1      the yellow liquid rising in the tube, and the word "yellow"
  ion1     CrO4 2- under the word (gold)
  st2      the same liquid turned orange (fades in over the yellow), and the word "orange". swap: hide st1, ion1, pour
  ion2     Cr2O7 2- where ion1 was (orange), shown when Sir names the dichromate ion
  --- hidden until the H+ ask is answered ---
  hplus    a blue H+ in the place of the "?"
Colours: glass and outlines navy; drops and H+ blue (1); chromate yellow gold (7); dichromate orange (2); "?" red. Liquids keep their
real colours (#FFD60A yellow, #F77F00 orange). The word "acid" is never drawn. Standard library and the scene kit only.
"""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

W, H = 400, 176
MARGIN = 8
PID = 'c12chemdblock01-lab'
NAVY = K.NAVY
YELLOW, ORANGE, GOLD_EDGE = '#FFD60A', '#F77F00', '#D9A400'
WOOD_L, WOOD_M, WOOD_D = '#F6E2BF', '#E6C08C', '#B98755'

# the room
PX0, PY0, PX1, PY1 = 3, 3, 397, 173            # the panel
BENCH, BENCH_F = 154.0, 160.0                  # top of the bench surface, top of its front face

# the test tube (in the first hole of the rack)
CX, TW, TOP, BOT = 172.0, 32.0, 56.0, 148.0
R = TW / 2
XL, XR = CX - R, CX + R
YC = BOT - R
LIP = 3.0
LIQ_TOP = 104.0
DROPS = [(CX - 6.5, BOT - 8.5), (CX + 0.5, BOT - 5.0), (CX + 7.0, BOT - 9.0)]
DROP_R, DROP_TIP = 3.1, 6.4

# the rack: a top plate with two holes, two posts, a base
RX0, RX1 = 136.0, 252.0
HOLES = [CX, CX + 44.0]
PL0, PL1, PL2 = 88.0, 93.0, 98.0               # plate: back edge of its top face, front edge of its top face, bottom of its front edge
BS0, BS1, BS2 = 144.5, 150.0, 157.0            # base: the same three lines

# labels (left of the rack)
LX = 130.0                                     # the colour word and the ion end here
WORD_Y, ION_Y = 106.0, 128.0
NOTE_END_X, NOTE_Y = 103.0, 147.0
SYM_X = NOTE_END_X + 6
LEAD = ((SYM_X + 24, NOTE_Y - 5.0), (DROPS[0][0] - DROP_R - 2.0, DROPS[0][1] - 0.5))
SUB, SUP, SMALL = 5.0, -7.0, 15

# the chromate bottle: built upright around its centre (mouth up), then turned so its mouth points left and a little down
BANG = -102.0
BW, BH, NW, NH = 30.0, 36.0, 10.0, 9.0
TIP = (200.0, 36.0)                            # the middle of the mouth
_a = math.radians(BANG)
AX = (math.sin(_a), -math.cos(_a))             # the bottle's axis, towards the mouth
UP = (math.cos(_a), math.sin(_a))              # the bottle's local +x (here: nearly straight up)
BCX, BCY = TIP[0] - AX[0] * (BH / 2 + NH + 1.5), TIP[1] - AX[1] * (BH / 2 + NH + 1.5)
LABEL_X, LABEL_Y = 199.0, 75.0

# Abhishek, behind the bench at the right: head centre and radius; his pouring arm from shoulder to wrist
HX, HY, HR = 316.0, 64.0, 17.0
SH = HY + HR + 5                               # the collar line
ARM = ((HX - 24, SH + 14), (HX - 48, SH + 14), (247.0, 60.0))        # shoulder, bend, wrist (a quadratic curve)
SKIN = K.SKIN['medium']

f1 = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.')
pt = lambda p: f'{f1(p[0])} {f1(p[1])}'

def rot(p):
    """A point of the upright bottle (x across, y down, origin at its centre) -> the canvas."""
    return (BCX + p[0] * UP[0] - p[1] * AX[0], BCY + p[0] * UP[1] - p[1] * AX[1])

def rpath(cmds):
    """Path data from [('M', p), ('L', p), ('Q', c, p), ('C', c1, c2, p), ('Z',)] with every point turned by rot()."""
    return ''.join(c[0] + ' '.join(pt(rot(p)) for p in c[1:]) for c in cmds)

def chem(parts):
    out, cur = '', 0.0
    for txt, lvl in parts:
        want = SUB if lvl < 0 else SUP if lvl > 0 else 0.0
        dy = want - cur; cur = want
        if lvl == 0: out += f'<tspan dy="{f1(dy)}">{txt}</tspan>' if dy else txt
        else: out += f'<tspan dy="{f1(dy)}" style="font-size:{SMALL}px">{txt}</tspan>'
    return out

ION1 = [('CrO', 0), ('4', -1), ('2−', 1)]
ION2 = [('Cr', 0), ('2', -1), ('O', 0), ('7', -1), ('2−', 1)]
HPLUS = [('H', 0), ('+', 1)]
K2 = [('K', 0), ('2', -1), ('CrO', 0), ('4', -1)]


# ---------------------------------------------------------------- the room (there from the start)
def room_back():
    o = [f'<rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{PY1 - PY0}" rx="12" fill="url(#{PID}-wall)"/>']
    tiles = ''.join(f'M{x} {PY0}V{f1(BENCH)}' for x in range(29, PX1, 26)) + ''.join(f'M{PX0} {y}H{PX1}' for y in range(29, int(BENCH), 26))
    o.append(f'<path d="{tiles}" fill="none" stroke="#fff" stroke-width="1.2" opacity=".7"/>')
    # a periodic-table poster on the wall (soft, no outlines: it is far away)
    x0, y0, c = 18.0, 46.0, 4.9
    o.append(f'<rect x="15" y="41" width="94" height="43" rx="3" fill="#fff" stroke="#C5D3E2" stroke-width="1.2"/>')
    o.append('<circle cx="62" cy="41" r="2.2" fill="#C8384E"/>')
    for row in range(7):
        for colm in range(18):
            if row == 0 and 0 < colm < 17: continue
            if row in (1, 2) and 1 < colm < 12: continue
            fill = '#F5C6E0' if colm < 2 else '#F8DC8E' if colm < 12 else '#BFE5CF'
            o.append(f'<rect x="{f1(x0 + colm * c)}" y="{f1(y0 + row * c)}" width="4.1" height="4.1" rx=".8" fill="{fill}"/>')
    # a small wall shelf with three far bottles
    o.append('<rect x="356" y="70" width="36" height="4" rx="1.5" fill="#D9B387"/><path d="M360 74v7M388 74v7" stroke="#C9A377" stroke-width="2.4" stroke-linecap="round"/>')
    for bx, colr, hh in ((364, '#D7B08A', 15), (375, '#A9D8C0', 18), (386, '#B5CFEA', 13)):
        o.append(f'<rect x="{bx - 4}" y="{70 - hh}" width="8" height="{hh}" rx="2" fill="{colr}"/><rect x="{bx - 2}" y="{70 - hh - 4}" width="4" height="5" rx="1" fill="{colr}"/>'
                 f'<rect x="{bx - 2.6}" y="{70 - hh - 6}" width="5.2" height="2.6" rx="1" fill="#8FA0B8"/><rect x="{bx - 4}" y="{70 - hh * .62:.1f}" width="8" height="5" fill="#fff" opacity=".8"/>')
    return f'<g data-p="room" data-on>{"".join(o)}</g>'

def room_bench():
    """The bench (over Abhishek's coat) and the back of the rack: plate top with its holes, posts, base."""
    o = [f'<g clip-path="url(#{PID}-pan)">',
         f'<rect x="{PX0}" y="{f1(BENCH)}" width="{PX1 - PX0}" height="{f1(BENCH_F - BENCH)}" fill="#F4DDB8"/>',
         f'<rect x="{PX0}" y="{f1(BENCH_F)}" width="{PX1 - PX0}" height="{f1(PY1 - BENCH_F)}" fill="url(#{PID}-wood)"/>',
         f'<path d="M22 165h46M96 168h30M150 164h64M246 168h40M308 165h52M3 {f1(BENCH_F)}H397" fill="none" stroke="{WOOD_D}" stroke-width="1.2" stroke-linecap="round" opacity=".75"/>',
         f'<path d="M3 {f1(BENCH)}H397" stroke="{WOOD_D}" stroke-width="1.4"/>', '</g>',
         f'<ellipse cx="{f1((RX0 + RX1) / 2)}" cy="{f1(BS2 + .6)}" rx="{f1((RX1 - RX0) / 2 + 5)}" ry="2.6" fill="{NAVY}" opacity=".16"/>']
    st = f'stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"'
    for x in (RX0 + 3, RX1 - 9):                                             # the two posts
        o.append(f'<rect x="{f1(x)}" y="{f1(PL2 - 1)}" width="6" height="{f1(BS0 - PL2 + 3)}" fill="{WOOD_M}" {st}/>')
    o.append(f'<path d="M{f1(RX0 + 5)} {BS0}H{f1(RX1 - 5)}L{f1(RX1)} {BS1}H{f1(RX0)}Z" fill="{WOOD_L}" {st}/>')
    o.append(f'<rect x="{f1(RX0)}" y="{BS1}" width="{f1(RX1 - RX0)}" height="{f1(BS2 - BS1)}" rx="1.5" fill="url(#{PID}-rack)" {st}/>')
    o.append(f'<path d="M{f1(RX0 + 5)} {PL0}H{f1(RX1 - 5)}L{f1(RX1)} {PL1}H{f1(RX0)}Z" fill="{WOOD_L}" {st}/>')
    for hx in HOLES:
        o.append(f'<ellipse cx="{f1(hx)}" cy="{f1((PL0 + PL1) / 2)}" rx="{f1(R + 1.5)}" ry="1.7" fill="#8E6A42"/>')
        o.append(f'<ellipse cx="{f1(hx)}" cy="{f1((BS0 + BS1) / 2)}" rx="{f1(R - 5)}" ry="1.6" fill="#D2AB79"/>')
    return f'<g data-p="room" data-on>{"".join(o)}</g>'

def rack_front():
    """The front edge of the top plate: it passes in front of the tube."""
    return (f'<g data-p="room" data-on><rect x="{f1(RX0)}" y="{PL1}" width="{f1(RX1 - RX0)}" height="{f1(PL2 - PL1)}" rx="1.5" fill="url(#{PID}-rack)" '
            f'stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M{f1(RX0 + 12)} {f1((PL1 + PL2) / 2)}h30M{f1(RX1 - 50)} {f1((PL1 + PL2) / 2 + .6)}h34" stroke="{WOOD_D}" stroke-width="1" stroke-linecap="round" opacity=".7"/></g>')


# ---------------------------------------------------------------- Abhishek
def abhishek():
    x, y, r = HX, HY, HR; k = r / 14; sh = SH; bot = BENCH + 4
    p = K.Pen(1)
    p.rect(x - 4.4, y + r - 4, 8.8, sh - y - r + 9, 0, SKIN, NAVY, 1.8)
    coat = (f'M{f1(x - 37)} {f1(bot)}C{f1(x - 37)} {f1(sh + 24)} {f1(x - 35)} {f1(sh + 7)} {f1(x - 13)} {f1(sh + 1)}L{f1(x)} {f1(sh + 16)}L{f1(x + 13)} {f1(sh + 1)}'
            f'C{f1(x + 35)} {f1(sh + 7)} {f1(x + 37)} {f1(sh + 24)} {f1(x + 37)} {f1(bot)}Z')
    p.path(coat, f'url(#{PID}-coat)', NAVY, 2.2)
    p.path(f'M{f1(x - 13)} {f1(sh + 1)}H{f1(x + 13)}L{f1(x)} {f1(sh + 16)}Z', K.col(1), NAVY, 1.8)               # the blue shirt in the V of the coat
    for s in (-1, 1):                                                                                              # the lapels
        p.path(f'M{f1(x + s * 13)} {f1(sh + 1)}L{f1(x + s * 20)} {f1(sh + 14)}L{f1(x)} {f1(sh + 35)}L{f1(x)} {f1(sh + 16)}Z', '#fff', NAVY, 1.8)
    p.line(f'M{f1(x)} {f1(sh + 35)}V{f1(bot)}', NAVY, 1.6)
    p.circle(x + 4.5, sh + 45, 1.7, '#C8D0DC', NAVY, 1.1).circle(x + 4.5, sh + 58, 1.7, '#C8D0DC', NAVY, 1.1)       # buttons
    p.line(f'M{f1(x + 20)} {f1(sh + 28)}V{f1(sh + 38)}', K.C[4], 2.6)                                              # a pen in the pocket
    p.rect(x + 14, sh + 35, 13, 11, 1.5, '#fff', NAVY, 1.5)
    K._head(p, x, y, k, 'short', K.HAIR['black'], SKIN, 'smile', -1)
    base = f'<g data-p="abhi" class="dep">{p.out(0, 0)}</g>'
    # his surprise: a skin patch over the smile, an open mouth, raised eyebrows, and "!"
    q = lambda dx, dy: f'{f1(x + dx * k)} {f1(y + dy * k)}'
    fx = -2.2
    brows = f'M{q(fx - 7, -3.4)}Q{q(fx - 4.8, -5.6)} {q(fx - 2.8, -3.7)}M{q(fx + 2.8, -3.7)}Q{q(fx + 4.8, -5.6)} {q(fx + 7, -3.4)}'
    wow = (f'<g data-p="wow"><ellipse cx="{f1(x + fx * k)}" cy="{f1(y + 8 * k)}" rx="{f1(5.1 * k)}" ry="{f1(3.5 * k)}" fill="{SKIN}"/>'
           f'<ellipse cx="{f1(x + fx * k)}" cy="{f1(y + 8.3 * k)}" rx="{f1(2.1 * k)}" ry="{f1(2.7 * k)}" fill="{K.MOUTH}" stroke="{NAVY}" stroke-width="1.4"/>'
           f'<path d="{brows}" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linecap="round"/>'
           f'<text class="lb t2" x="{f1(x + r + 8)}" y="{f1(y - 3)}" style="font-size:26px">!</text></g>')
    return base, wow


# ---------------------------------------------------------------- the bottle in his hand
BODY = [('M', (-BW / 2, BH / 2 - 4)), ('Q', (-BW / 2, BH / 2), (-BW / 2 + 4, BH / 2)), ('L', (BW / 2 - 4, BH / 2)), ('Q', (BW / 2, BH / 2), (BW / 2, BH / 2 - 4)),
        ('L', (BW / 2, -BH / 2 + 6)), ('C', (BW / 2, -BH / 2 + 1), (NW / 2, -BH / 2 + 1.5), (NW / 2, -BH / 2 - 2.5)), ('L', (NW / 2, -BH / 2 - NH)),
        ('L', (-NW / 2, -BH / 2 - NH)), ('L', (-NW / 2, -BH / 2 - 2.5)), ('C', (-NW / 2, -BH / 2 + 1.5), (-BW / 2, -BH / 2 + 1), (-BW / 2, -BH / 2 + 6)), ('Z',)]

def bottle_box():
    pts = [rot(p) for c in BODY for p in c[1:]] + [rot((s * (NW / 2 + 1.5), -BH / 2 - NH - 1.5)) for s in (-1, 1)]
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)

def bottle():
    body = rpath(BODY)
    x0, y0, x1, y1 = bottle_box()
    level = TIP[1] - 0.5                                                      # the liquid lies level and reaches the mouth
    rim = rpath([('M', (-NW / 2 - 1.5, -BH / 2 - NH - 1.5)), ('L', (NW / 2 + 1.5, -BH / 2 - NH - 1.5)), ('L', (NW / 2 + 1.5, -BH / 2 - NH + 1.2)),
                 ('L', (-NW / 2 - 1.5, -BH / 2 - NH + 1.2)), ('Z',)])
    paper = rpath([('M', (-BW / 2, 1.0)), ('L', (BW / 2, 1.0)), ('L', (BW / 2, 13.5)), ('L', (-BW / 2, 13.5)), ('Z',)])     # the paper label, under his fingers
    lines = rpath([('M', (3, 4.2)), ('L', (11, 4.2))]) + rpath([('M', (3, 7.4)), ('L', (9, 7.4))]) + rpath([('M', (3, 10.6)), ('L', (11, 10.6))])
    shine = rpath([('M', (BW / 2 - 4, -BH / 2 + 7)), ('L', (BW / 2 - 4, -2.5))])
    sx, sy = ARM[0]; ex, ey = ARM[1]; wx, wy = ARM[2]
    arm = f'M{f1(sx)} {f1(sy)}Q{f1(ex)} {f1(ey)} {f1(wx)} {f1(wy)}'
    palm = rot((-BW / 2 - 3.5, 9.0))
    o = ['<g data-p="bottle">',
         # the arm in its white sleeve, the palm under the bottle
         f'<path d="{arm}" fill="none" stroke="{NAVY}" stroke-width="16.4" stroke-linecap="round"/><path d="{arm}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>',
         f'<path d="M{f1(sx - 6)} {f1(sy + 1.5)}Q{f1(ex + 2)} {f1(ey + 2.5)} {f1(wx + 6.5)} {f1(wy + 9)}" fill="none" stroke="#DCE4EE" stroke-width="2.6" stroke-linecap="round"/>',
         f'<circle cx="{f1(palm[0])}" cy="{f1(palm[1])}" r="7.6" fill="{SKIN}" stroke="{NAVY}" stroke-width="1.8"/>',
         # the glass bottle: the liquid inside lies level, the paper label, the shine
         f'<path d="{body}" fill="#EEF7FC" opacity=".92"/>',
         f'<rect clip-path="url(#{PID}-bot)" x="{f1(x0)}" y="{f1(level)}" width="{f1(x1 - x0)}" height="{f1(y1 - level)}" fill="{YELLOW}"/>',
         f'<path clip-path="url(#{PID}-bot)" d="M{f1(x0)} {f1(level)}H{f1(x1)}" stroke="#FFF2A8" stroke-width="1.6"/>',
         f'<path d="{paper}" fill="#fff" stroke="{NAVY}" stroke-width="1.1" stroke-linejoin="round"/><path d="{lines}" fill="none" stroke="#9AA6B8" stroke-width="1.1" stroke-linecap="round"/>',
         f'<path d="{body}" fill="none" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>',
         f'<path d="{rim}" fill="#EEF7FC" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/>',
         f'<path d="{shine}" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".9"/>']
    # his fingers, curled over the front of the bottle from below; the thumb shows over the top
    for yi in (4.6, 9.0, 13.4):
        d = f'M{pt(rot((-BW / 2 - 2.5, yi)))}L{pt(rot((0.5, yi)))}'
        o.append(f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="6.6" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{SKIN}" stroke-width="3.6" stroke-linecap="round"/>')
    d = f'M{pt(rot((BW / 2 + 2.5, 13)))}L{pt(rot((BW / 2 - 1.5, 7)))}'
    o.append(f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{SKIN}" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<text class="lb t7" x="{f1(LABEL_X)}" y="{f1(LABEL_Y)}">{chem(K2)}</text></g>')
    return ''.join(o), body, (x0, y0, x1, y1)


def drop(x, y):
    r, t = DROP_R, DROP_TIP
    return (f'<path class="ln thin s1 f1" style="fill-opacity:.8;stroke-width:1.3" '
            f'd="M{f1(x)} {f1(y - t)}C{f1(x + 1.2)} {f1(y - t + 2.6)} {f1(x + r)} {f1(y - r * .9)} {f1(x + r)} {f1(y)}'
            f'A{f1(r)} {f1(r)} 0 0 1 {f1(x - r)} {f1(y)}C{f1(x - r)} {f1(y - r * .9)} {f1(x - 1.2)} {f1(y - t + 2.6)} {f1(x)} {f1(y - t)}Z"/>'
            f'<circle cx="{f1(x - 1)}" cy="{f1(y - .6)}" r=".9" fill="#fff"/>')

def stream():
    """From the lower lip of the mouth, over the rim, then straight down to the liquid. Returns the path and the points checked."""
    s = (TIP[0] + 0.4, TIP[1] + 1.6); c1 = (CX + 21, TIP[1] + 2.4); c2 = (CX + 7.5, TOP - 12); m = (CX + 5.5, TOP + 6); e = (CX + 5, LIQ_TOP + 6)
    d = f'M{pt(s)}C{pt(c1)} {pt(c2)} {pt(m)}L{pt(e)}'
    bez = lambda u: tuple((1 - u) ** 3 * s[i] + 3 * (1 - u) ** 2 * u * c1[i] + 3 * (1 - u) * u * u * c2[i] + u ** 3 * m[i] for i in (0, 1))
    return d, [bez(i / 40) for i in range(41)], e

def build():
    inside = f'M{f1(XL)} {f1(TOP)}V{f1(YC)}A{f1(R)} {f1(R)} 0 0 0 {f1(XR)} {f1(YC)}V{f1(TOP)}Z'
    outline = (f'M{f1(XL - LIP)} {f1(TOP)}Q{f1(XL)} {f1(TOP + .5)} {f1(XL)} {f1(TOP + 6)}V{f1(YC)}A{f1(R)} {f1(R)} 0 0 0 {f1(XR)} {f1(YC)}'
               f'V{f1(TOP + 6)}Q{f1(XR)} {f1(TOP + .5)} {f1(XR + LIP)} {f1(TOP)}')
    def liq(attrs, grad, top=LIQ_TOP, light=None):
        g = f'<g {attrs}><rect x="{f1(XL)}" y="{f1(top)}" width="{f1(TW)}" height="{f1(BOT - top)}" fill="url(#{PID}-{grad})"/>'
        if light: g += f'<ellipse cx="{f1(CX)}" cy="{f1(top + .4)}" rx="{f1(R - 1)}" ry="2.4" fill="{light}"/>'
        return g + '</g>'
    abhi, wow = abhishek()
    bot, body, bbox = bottle()
    sd, spts, send = stream()
    grad = lambda i, a, b, c: (f'<linearGradient id="{PID}-{i}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{a}"/><stop offset=".42" stop-color="{b}"/>'
                               f'<stop offset="1" stop-color="{c}"/></linearGradient>')
    vgrad = lambda i, a, b: f'<linearGradient id="{PID}-{i}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    defs = (f'<defs><clipPath id="{PID}-in"><path d="{inside}"/></clipPath><clipPath id="{PID}-bot"><path d="{body}"/></clipPath>'
            f'<clipPath id="{PID}-pan"><rect x="{PX0}" y="{PY0}" width="{PX1 - PX0}" height="{PY1 - PY0}" rx="12"/></clipPath>'
            + vgrad('wall', '#EEF6FB', '#DDECF5') + vgrad('wood', '#E4BC88', '#CFA06A') + vgrad('rack', '#EBC996', '#D9AE78')
            + grad('coat', '#E6ECF4', '#FFFFFF', '#E9EEF5') + grad('yel', '#F2C200', '#FFE44D', '#EFBB00') + grad('org', '#E46C00', '#FF9A33', '#DC6500') + '</defs>')
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="In the chemistry lab, Abhishek pours yellow potassium chromate solution from a bottle into a test tube in a rack; the tube has a few drops of a liquid at the bottom">',
         defs, room_back(), abhi, wow, room_bench(),
         f'<path data-p="tube" d="{inside}" fill="#fff" opacity=".55"/>',
         f'<g clip-path="url(#{PID}-in)">',
         liq('data-p="st1" class="lq"', 'yel', light='#FFF2A8'),
         liq('data-p="st2" style="animation:none"', 'yel', LIQ_TOP + 0.6),
         liq('data-p="st2" class="fd"', 'org', light='#FFC27A'),
         '</g>',
         f'<path data-p="pour" class="dr" pathLength="1" d="{sd}" fill="none" stroke="{GOLD_EDGE}" stroke-width="5.2" stroke-linecap="round"/>'
         f'<path data-p="pour" class="dr" pathLength="1" d="{sd}" fill="none" stroke="{YELLOW}" stroke-width="3.2" stroke-linecap="round"/>',
         f'<g data-p="tube"><path d="M{f1(XL + 5)} {f1(TOP + 12)}V{f1(YC - 2)}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
         f'<path d="M{f1(XR - 4)} {f1(TOP + 16)}V{f1(YC - 8)}" fill="none" stroke="{NAVY}" stroke-width="1.2" stroke-linecap="round" opacity=".14"/>'
         f'<path class="ln" style="stroke-width:2.3" d="{outline}" fill="none"/>'
         f'<ellipse cx="{f1(CX)}" cy="{f1(TOP)}" rx="{f1(R + LIP - .3)}" ry="2.5" fill="#fff" fill-opacity=".45" stroke="{NAVY}" stroke-width="1.5"/></g>',
         rack_front(),
         '<g data-p="drops">' + ''.join(drop(x, y) for x, y in DROPS)
         + f'<path class="ln thin s1" style="stroke-width:1.3" d="M{f1(LEAD[0][0])} {f1(LEAD[0][1])}L{f1(LEAD[1][0])} {f1(LEAD[1][1])}"/>'
         + f'<text class="lb sm t1" x="{f1(NOTE_END_X)}" y="{f1(NOTE_Y)}" text-anchor="end">a few drops :</text></g>',
         f'<text data-p="q" class="lb r" x="{f1(SYM_X)}" y="{f1(NOTE_Y)}">?</text>',
         f'<text data-p="hplus" class="lb t1" x="{f1(SYM_X)}" y="{f1(NOTE_Y)}">{chem(HPLUS)}</text>',
         bot,
         f'<text data-p="name" class="lb" x="{MARGIN + 6}" y="28">Abhishek\'s test tube</text>',
         f'<text data-p="st1" class="lb t7" x="{f1(LX)}" y="{f1(WORD_Y)}" text-anchor="end">yellow</text>',
         f'<text data-p="ion1" class="lb t7" x="{f1(LX)}" y="{f1(ION_Y)}" text-anchor="end">{chem(ION1)}</text>',
         f'<text data-p="st2" class="lb t2" x="{f1(LX)}" y="{f1(WORD_Y)}" text-anchor="end">orange</text>',
         f'<text data-p="ion2" class="lb t2" x="{f1(LX)}" y="{f1(ION_Y)}" text-anchor="end">{chem(ION2)}</text>',
         '</svg>']
    return ''.join(s), spts, send, bbox

def check(svg, spts, send, bbox):
    bad = []
    ok = lambda c, m: None if c else bad.append(m)
    ok(f'viewBox="0 0 {W} {H}"' in svg and 150 <= H <= 240, 'canvas')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'no scripts or links')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'English only')
    names = {x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()}
    ok(names == {'room', 'name', 'abhi', 'wow', 'tube', 'drops', 'q', 'hplus', 'bottle', 'pour', 'st1', 'ion1', 'st2', 'ion2'}, f'parts {sorted(names)}')
    ok(set(re.findall(r'data-p="([^"]+)" data-on', svg)) == {'room'} and svg.count('data-on') == 3, 'only the room is there from the start')
    ok('acid' not in svg.lower(), 'the word "acid" is never drawn')
    # the bottle: inside the canvas; the liquid in it lies level and reaches the mouth; the mouth is above and right of the tube's rim
    ok(MARGIN <= bbox[0] and bbox[2] <= W - MARGIN and MARGIN <= bbox[1] and bbox[3] <= H - MARGIN, f'bottle inside the canvas {bbox}')
    ok(TIP[0] > XR + LIP + 4 and TIP[1] + NW / 2 < TOP - 6, 'the bottle mouth is above and right of the rim')
    ok(AX[1] > 0.1, 'the bottle is tilted below the horizontal, so it pours')
    # the stream: goes down all the way, crosses the rim above the tube's top, ends inside the tube above nothing but liquid
    ok(all(b[1] >= a[1] - 1e-6 and b[0] <= a[0] + 1e-6 for a, b in zip(spts, spts[1:])), 'the stream only falls')
    over = [p for p in spts if p[0] >= XR - 2.6]
    ok(over and max(p[1] for p in over) < TOP - 2, 'the stream passes over the rim, not through the glass')
    ok(XL + 4 < send[0] < XR - 4 and send[1] > LIQ_TOP, 'the stream ends inside the tube, in the liquid')
    # the tube stands in the rack: through the hole in the plate, its bottom on the base; the liquid shows below the plate
    ok(TOP + 20 < PL0 and PL2 < LIQ_TOP - 4 and BS0 < BOT < BS1, 'tube through the plate, bottom on the base, liquid below the plate')
    ok(RX0 + 12 < XL and XR < HOLES[1] - R - 6 and HOLES[1] + R + 12 < RX1, 'holes inside the rack')
    for x, y in DROPS:
        ok(((x - CX) ** 2 + (y - YC) ** 2) ** .5 + DROP_R <= R - 1.5 and y - DROP_TIP > LIQ_TOP, 'drop inside the tube')
    # labels (width at 0.4 em per character: the handwriting font measures 0.31 em per character in Chrome)
    est = lambda t, size: 0.4 * size * len(t)
    ok(MARGIN + 6 + est("Abhishek's test tube", 19) <= bbox[0] - 2, 'name clear of the bottle')
    ok(LX - est('Cr2O72−', 19) >= MARGIN and LX + 4 <= RX0, 'ion label fits, left of the rack')
    ok(NOTE_END_X - est('a few drops :', 15) >= MARGIN and NOTE_Y + 5 <= BENCH, 'drops note inside the left edge, above the bench')
    ok(WORD_Y + 4 <= ION_Y + SUP - 11 and ION_Y + SUB + 1 <= NOTE_Y - 12 and 84 + 4 <= WORD_Y - 15, 'left labels do not touch each other or the poster')
    ok(LABEL_X >= XR + LIP + 2 and LABEL_Y - 15 >= bbox[3] - 6 and LABEL_Y + SUB + 2 <= PL0, 'K2CrO4 between the bottle and the rack')
    ok(HX + HR + 8 + 10 <= W - MARGIN and HX - 37 > RX1 + 4, 'Abhishek right of the rack, his "!" inside the edge')
    sizes = [float(x) for x in re.findall(r'font-size:([\d.]+)px', svg)]
    ok(all(x >= 15 for x in sizes), 'smallest text 15 px')
    if bad: raise SystemExit('FIGURE CHECK FAILED:\n  ' + '\n  '.join(bad))
    print(f'bottle box ({bbox[0]:.0f}, {bbox[1]:.0f}) to ({bbox[2]:.0f}, {bbox[3]:.0f}), mouth at ({TIP[0]:.0f}, {TIP[1]:.0f}), stream ends at ({send[0]:.0f}, {send[1]:.0f}); checks passed')

if __name__ == '__main__':
    svg, spts, send, bbox = build(); check(svg, spts, send, bbox)
    open(os.path.join(HERE, 'fig_lab.svg'), 'w').write(svg + '\n')
    print('wrote fig_lab.svg', len(svg), 'characters')
