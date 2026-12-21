#!/usr/bin/env python3
"""Figure `car` for c12-phy-electric-charges-01: a real car on a wet road in a thunderstorm, side view. Its metal body is the
closed conducting shell of the question.

usage: python3 lessons/physics/c12-phy-electric-charges-01/fig_car.py            # runs the checks, writes fig_car.svg
       python3 lessons/physics/c12-phy-electric-charges-01/fig_car.py --write    # ... and puts the SVG into lesson.json → figures.car
       python3 lessons/physics/c12-phy-electric-charges-01/fig_car.py --still out.svg [part …]
                                                                                 # a still picture (no motion) with only these parts, for a look

A sketch, not to scale, and with no numbers on it. Convention as in NCERT Class 12 Physics, Figure 2.18: the charge sits
only on the outer surface of the conductor and the field in the charge-free cavity is zero.

Drawn like the scenes of the scene kit (pipeline/tools/scene.py): shapes with true outlines, light and shade, a setting behind.
Everything is in page coordinates (viewBox 400 × 214).

Parts, in the order Sir names them:
  sky     (there from the start) a stormy sky, far hills, trees and a field: the place the story happens in
  cloud   three dark storm clouds, shaded light on top and dark underneath; the big one hangs over the car
  rain    slanted streaks that keep falling, behind the car
  road    a wet asphalt road with its lines and a few splashes; "ground" on the verge below it
  car     a tall hatchback, side view: painted metal body (ONE closed outline, the shell), two side windows between the
          metal pillars, doors, lamps, wheels with rims, a shadow on the road
  safe    the cabin turns soft green: the inside is shielded (shown with "E = 0", after R is judged)
  person  Aman at the wheel, seen through the front window (a face and shoulders from the scene kit)
  bolt    a jagged lightning stroke with one branch, from inside the big cloud to the roof; a flash where it lands; "lightning"
  flow    the charge of the stroke: animated orange dashes (flow2) along the OUTSIDE of the body from the strike point, both
          ways: over the rear pillar and the tail, and over the front pillar and the bonnet, then a short dashed jump on to
          the road; label "outer surface". Orange, not red: red on the board is kept for the trap line
  e0      "E = 0" inside the cabin, green. It is the verdict on R: keep it hidden until the student has judged R.
  lift    the daily-life analogy, in its own small card on the right: the closed steel doors of a lift, and a phone inside
          (seen through a round "look inside" window) whose signal bars are crossed out; label "closed metal box"

In a side view the edge of each screen is its metal pillar, so the charge that runs down the outline runs over metal.

check() reads the numbers back from the SVG text and asserts: the outline is closed, the stroke ends on the roof, no flow
point is inside the outline, the person and "E = 0" are inside the cabin, every label is inside the margins and clear of
the other labels and of the lines, and only the sky is there from the start.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

W_VIEW, H_VIEW = 400, 214
MARGIN = 8.0
NAVY = K.NAVY
G = 177.0                                    # where the wheels stand on the road
ROAD = (162.0, 185.0)                        # the road band: far edge, near edge
PANEL = (3.0, 3.0, 397.0, 211.0)             # the picture's frame (rounded)
Y_UNDER = 155.0                              # the underside of the body
WHEELS = [(114.0, 159.0), (240.0, 159.0)]    # wheel centres
R_WHEEL, R_ARCH = G - 159.0, 22.0
X_STRIKE = 150.0                             # the stroke meets the roof here
D_OFF = 8.0                                  # the flow runs this far outside the outline
GAP_S = 13.0                                 # the flow starts this far to each side of the strike point
Y_FLOW_END = 147.0                           # the running dashes stop here on each bumper; the dashed jump goes on to the road
SEAT = (180.0, 119.5, 9.6)                   # Aman: middle of his shoulders' bottom edge, radius of his head
# labels: (x, baseline y, anchor, ink width). Widths are for the player's 19 px handwriting font, measured in the browser
# (47.6, 61.5, 90.5, 36.6 px) and rounded up; "closed metal box" is in lb sm (15 px)
LB_GROUND = (177.0, 201.0, 'middle', 50.0)
LB_BOLT = (176.0, 62.0, 'start', 64.0)
LB_FLOW = (14.0, 62.0, 'start', 94.0)
LB_E0 = (126.0, 113.0, 'middle', 40.0)
LB_LIFT = (386.0, 201.0, 'end', 98.0)
CARD = (300.0, 74.0, 392.0, 183.0)           # the card of the analogy: x0, y0, x1, y1
DOORS = (320.0, 98.0, 368.0, 167.0)          # the two steel doors of the lift
LENS = (344.0, 133.0, 21.0)                  # the round "look inside" window: centre, radius
PHONE = (336.0, 117.0, 352.0, 149.0)         # the phone inside
C_FLOW, C_FLOW_LB, C_BOLT_LB = K.C[2], '#C05621', '#96660A'      # flow2 of the palette (orange); its label; the bolt's label (amber)
ASC, DESC = 13.5, 5.0                        # ink above and below the baseline (measured 13.1 and 4.6, rounded up)

f1 = lambda x: f'{x:.1f}'
P = lambda p: f'{f1(p[0])} {f1(p[1])}'
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
rnd = lambda pts: [(round(x, 1), round(y, 1)) for (x, y) in pts]
poly = lambda pts: 'M' + 'L'.join(P(p) for p in pts)
def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1.0; return (dx / L, dy / L)


class Line:
    """A path drawn with real curves that also remembers the points along it (for the checks and for the flow)."""
    def __init__(self, x, y): self.p = [(x, y)]; self.d = [f'M{f1(x)} {f1(y)}']
    def L(self, x, y): self.p.append((x, y)); self.d.append(f'L{f1(x)} {f1(y)}'); return self
    def C(self, x1, y1, x2, y2, x, y, n=14):
        x0, y0 = self.p[-1]
        for k in range(1, n + 1):
            t = k / n; u = 1 - t
            self.p.append((u ** 3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t ** 3 * x, u ** 3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t ** 3 * y))
        self.d.append(f'C{f1(x1)} {f1(y1)} {f1(x2)} {f1(y2)} {f1(x)} {f1(y)}'); return self
    def Q(self, x1, y1, x, y, n=8):
        x0, y0 = self.p[-1]
        return self.C(x0 + 2 / 3 * (x1 - x0), y0 + 2 / 3 * (y1 - y0), x + 2 / 3 * (x1 - x), y + 2 / 3 * (y1 - y), x, y, n)
    def arch(self, c, n=18):
        """the wheel arch cut into the underside: from its right end, over the top of the wheel, to its left end"""
        dx = math.sqrt(R_ARCH ** 2 - (c[1] - Y_UNDER) ** 2); a0 = math.atan2(Y_UNDER - c[1], dx); a1 = math.atan2(Y_UNDER - c[1], -dx)
        self.L(c[0] + dx, Y_UNDER)
        self.p += [(c[0] + R_ARCH * math.cos(a0 + (a1 - a0) * k / n), c[1] + R_ARCH * math.sin(a0 + (a1 - a0) * k / n)) for k in range(1, n)] + [(c[0] - dx, Y_UNDER)]
        self.d.append(f'A{f1(R_ARCH)} {f1(R_ARCH)} 0 0 0 {f1(c[0] - dx)} {f1(Y_UNDER)}'); return self
    def path(self): return ''.join(self.d) + 'Z'
    def pts(self): return rnd(self.p + [self.p[0]])


# ---------------- the body: ONE closed outline, clockwise on the screen from the middle of the underside
BODY = (Line(177, Y_UNDER).arch(WHEELS[0])
        .L(82, Y_UNDER).Q(76, Y_UNDER, 75.5, 149).L(75, 138)                        # rear bottom corner, rear bumper
        .C(75, 131, 76.5, 125, 78.5, 119)                                           # the tail, up to the waist line
        .C(82, 106, 88, 93, 95, 87)                                                 # the rear pillar (the edge of the rear screen)
        .C(97.5, 84.5, 101, 83.5, 106, 83.2)                                        # roof, rear corner
        .C(135, 81.2, 165, 81.2, 190, 83.5, 24)                                     # the roof
        .C(196, 84.2, 199.5, 86, 203, 89.5)                                         # roof, front corner
        .C(212, 99, 221, 109, 229, 119)                                             # the front pillar (the edge of the windscreen)
        .C(232, 121.5, 236, 122, 241, 122.5)                                        # the foot of the windscreen
        .C(252, 123.5, 262, 125.5, 269, 128.5)                                      # the bonnet
        .C(276, 131.5, 280, 136, 280.5, 142).L(280.5, 148).Q(280.5, Y_UNDER, 273.5, Y_UNDER)      # nose, front bumper, front bottom corner
        .arch(WHEELS[1]).L(177, Y_UNDER))
OUT = BODY.pts()
D_BODY = BODY.path()
# the two side windows (the cabin seen from outside), between the metal pillars
WIN_R = Line(151, 88.5).L(151, 119.5).L(90, 119.5).C(92.5, 108, 97, 98, 103, 91.5).Q(105.5, 88.5, 110, 88.5).L(151, 88.5)
WIN_F = Line(157, 88.5).L(190, 88.5).Q(195, 88.5, 198.5, 92).L(221, 116).Q(223.5, 119.5, 219, 119.5).L(157, 119.5).L(157, 88.5)
D_WIN = WIN_R.path() + WIN_F.path()


def dense(pts, step=1.0):
    out = []
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / step)); out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
    return out
def seg_dist(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]; L2 = ax * ax + ay * ay
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / L2))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * ay)
edge_dist = lambda p, pg: min(seg_dist(p, a, b) for a, b in zip(pg, pg[1:]))

RING = dense(OUT, 0.8)[:-1]
I_S = min(range(len(RING)), key=lambda i: (abs(RING[i][0] - X_STRIKE) + (0 if RING[i][1] < 100 else 999)))
S = (X_STRIKE, round(RING[I_S][1], 1))       # the strike point, on the roof
BOLT = [(162.0, 36.0), (150.0, 51.0), (161.0, 56.0), (144.0, 68.5), (154.0, 72.5), S]
TWIG = [(150.0, 51.0), (140.0, 56.0), (144.0, 60.0), (135.5, 65.5)]          # one branch that dies out in the air


# ---------------- the flow: the outline moved D_OFF outwards, from beside the strike point down each end of the car
def flow(sign):
    """sign = +1 towards the front (the way the outline runs), -1 towards the back."""
    n = len(RING); walk, run, k = [], 0.0, I_S
    while True:
        p = RING[k % n]; q = RING[(k + sign) % n]
        walk.append((p, run)); run += math.dist(p, q); k += sign
        if run > 80 and q[1] >= Y_FLOW_END: walk.append((q, run)); break
    pts = []
    for j, (p, at) in enumerate(walk):
        if at < GAP_S: continue
        a = walk[max(j - 4, 0)][0]; b = walk[min(j + 4, len(walk) - 1)][0]; t = unit(a, b)
        q = add(p, (sign * t[1], -sign * t[0]), D_OFF)
        if edge_dist(q, OUT) >= D_OFF - 0.35: pts.append(q)                # an inward bend: the moved line must not loop
    sm = [pts[0]] + [(sum(p[0] for p in pts[max(i - 3, 0):i + 4]) / len(pts[max(i - 3, 0):i + 4]), sum(p[1] for p in pts[max(i - 3, 0):i + 4]) / len(pts[max(i - 3, 0):i + 4]))
                     for i in range(1, len(pts) - 1)] + [pts[-1]]
    thin, last = [sm[0]], sm[0]
    for p in sm[1:-1]:
        if math.dist(p, last) >= 2.6: thin.append(p); last = p
    end = (round(pts[-1][0], 1), Y_FLOW_END)
    path = rnd(thin + [end])
    def at_part(frac):
        """a point and the direction of travel at this part of the way along the line"""
        lens = [0.0]
        for a, b in zip(path, path[1:]): lens.append(lens[-1] + math.dist(a, b))
        want = frac * lens[-1]; i = max(k for k in range(len(lens)) if lens[k] <= want); i = min(i, len(path) - 2)
        t = (want - lens[i]) / (lens[i + 1] - lens[i]); return ((path[i][0] + (path[i + 1][0] - path[i][0]) * t, path[i][1] + (path[i + 1][1] - path[i][1]) * t), unit(path[max(i - 1, 0)], path[min(i + 2, len(path) - 1)]))
    jump = [end, (end[0], G - 9.5)]
    tip_at = ((end[0], G - 1.3 - 4.5), (0.0, 1.0))                       # the last head points down and touches the road
    return dict(path=path, heads=[at_part(.30), at_part(.66), tip_at], jump=jump)

def arrow_pts(at, d, size=9.0, half=4.2):
    tip = add(at, d, size / 2); base = add(at, d, -size / 2); nx, ny = -d[1], d[0]
    return rnd([tip, add(base, (nx, ny), half), add(base, (nx, ny), -half)])
def arrow(at, d):
    t, a, b = arrow_pts(at, d); return f'<path class="arrow" d="M{P(t)}L{P(a)}L{P(b)}Z" style="fill:{C_FLOW}"/>'

FL_F, FL_B = flow(+1), flow(-1)

def text_box(lb):
    x, y, anchor, w = lb; x0 = x if anchor == 'start' else (x - w if anchor == 'end' else x - w / 2); return (x0, y - ASC, x0 + w, y + DESC)
def halo(c): return f'paint-order:stroke;stroke:{c};stroke-width:2.8px;stroke-linejoin:round'
def text(lb, words, cls='lb', fill=None, part=None, halo_c='#F3F6FA'):
    inner = f'<tspan style="fill:{fill}">{words}</tspan>' if fill else words
    return f'<text{" data-p=" + chr(34) + part + chr(34) if part else ""} class="{cls}" x="{f1(lb[0])}" y="{f1(lb[1])}" text-anchor="{lb[2]}" style="{halo(halo_c)}">{inner}</text>'


# ---------------- colours and gradients (ids begin with the figure's name)
SKY_T, SKY_M, SKY_B = '#B4C1D5', '#D5DEEA', '#EDF1F6'
BLUE_L, BLUE_M, BLUE_D, BLUE_DD = '#9CCBF0', '#4F97D2', '#2E6FAD', '#1F5288'
def grad(i, stops, x1=0, y1=0, x2=0, y2=1, user=False):
    return (f'<linearGradient id="car-{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"' + (' gradientUnits="userSpaceOnUse"' if user else '') + '>'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else '') + '/>' for o, c, *a in stops) + '</linearGradient>')
def rgrad(i, stops, cx='.5', cy='.5', r='.5'):
    return (f'<radialGradient id="car-{i}" cx="{cx}" cy="{cy}" r="{r}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else '') + '/>' for o, c, *a in stops) + '</radialGradient>')
DEFS = (grad('gS', [(0, SKY_T), (.5, SKY_M), (.78, SKY_B)])                                                        # the sky
        + grad('gF', [(0, '#CFE2C4'), (1, '#B4D0A8')])                                                             # the field
        + grad('gC', [(0, '#C3CCDB'), (.55, '#8D99AF'), (1, '#5C6880')], 0, 4, 0, 46, True)                        # the storm clouds: light on top, dark underneath
        + grad('gA', [(0, '#949EB0'), (1, '#737E92')])                                                             # wet asphalt
        + grad('gB', [(0, BLUE_L), (.42, BLUE_M), (1, BLUE_D)], 0, 82, 0, 156, True)                               # the car's paint
        + grad('gG', [(0, '#F3FAFF'), (1, '#C2DCF0')])                                                             # glass
        + grad('gD', [(0, '#AEB9C9'), (.3, '#F2F5F8'), (.62, '#C8D0DC'), (1, '#98A4B7')], 0, 0, 1, 0)              # brushed steel (the lift doors)
        + rgrad('gT', [(0, '#48526E'), (.7, '#2A3350'), (1, '#1B2440')])                                           # a tyre
        + rgrad('gR', [(0, '#FFFFFF'), (.6, '#DDE3EB'), (1, '#A9B4C5')], '.4', '.35', '.7')                        # a wheel rim
        + rgrad('gL', [(0, '#FFFFFF', 1), (.35, '#FFE98A', .85), (1, '#FFD54F', 0)])                               # light: the flash, the lamp
        + f'<clipPath id="car-cB"><path d="{D_BODY}"/></clipPath><clipPath id="car-cW"><path d="{D_WIN}"/></clipPath>'
        + f'<clipPath id="car-cP"><rect x="{f1(PANEL[0])}" y="{f1(PANEL[1])}" width="{f1(PANEL[2] - PANEL[0])}" height="{f1(PANEL[3] - PANEL[1])}" rx="12"/></clipPath>')


# ---------------- the place: sky, far hills, trees, a field (there from the start)
def tree(x, y, h, c='#A3BFA9', c2='#93B19B'):
    r = h * .36
    return (f'<path d="M{f1(x)} {f1(y)}V{f1(y - h * .5)}" stroke="#9C9486" stroke-width="{f1(h * .09)}" stroke-linecap="round"/>'
            f'<circle cx="{f1(x)}" cy="{f1(y - h * .62)}" r="{f1(r)}" fill="{c}"/><circle cx="{f1(x - r * .55)}" cy="{f1(y - h * .45)}" r="{f1(r * .7)}" fill="{c}"/>'
            f'<circle cx="{f1(x + r * .6)}" cy="{f1(y - h * .44)}" r="{f1(r * .66)}" fill="{c2}"/>')
def sky_svg():
    x0, y0, x1, y1 = PANEL
    o = f'<rect x="{f1(x0)}" y="{f1(y0)}" width="{f1(x1 - x0)}" height="{f1(y1 - y0)}" rx="12" fill="url(#car-gS)"/>'
    o += '<g clip-path="url(#car-cP)">'
    o += '<path d="M3 150C40 128 80 124 120 138S190 150 230 134S320 118 397 140V172H3Z" fill="#C4CFDD"/>'            # far hills, hazy
    o += '<path d="M3 157C50 143 100 149 150 153S250 139 300 147S370 155 397 149V172H3Z" fill="#B3C9BA"/>'            # nearer hills
    o += tree(24, 160, 22) + tree(43, 161, 30, '#9BB9A2', '#8CAD95') + tree(63, 160, 18) + tree(338, 158, 24) + tree(360, 159, 32, '#9BB9A2', '#8CAD95') + tree(381, 158, 20)
    o += '<path d="M3 160C80 154 160 158 240 156S350 158 397 155V211H3Z" fill="url(#car-gF)"/>'                      # the field
    o += ''.join(f'<path d="M{x} {y}l-2.5 -5M{x + 3} {y}v-6.5M{x + 6} {y}l2.5 -5" fill="none" stroke="#8DB583" stroke-width="1.4" stroke-linecap="round"/>'
                 for x, y in ((20, 198), (74, 205), (118, 196), (236, 204), (262, 195)))                 # tufts of grass on the verge
    o += '</g>'
    return K.wrap(o, PANEL, 'sky', part='sky', on=True, bleed=True)


# ---------------- the storm
CLOUDS = [  # (puffs (x, y, r), flat base (x0, y0, x1, y1), how light): the big one over the car first
    ([(116.0, 30.0, 13.0), (136.0, 23.0, 16.0), (163.0, 24.0, 18.0), (191.0, 24.0, 17.0), (214.0, 29.0, 13.0), (232.0, 33.0, 10.0)], (104.0, 28.0, 242.0, 44.0), 1.0),
    ([(30.0, 21.0, 8.0), (44.0, 17.0, 11.0), (60.0, 20.0, 9.0), (72.0, 24.0, 6.0)], (22.0, 19.0, 78.0, 30.0), .8),
    ([(304.0, 23.0, 9.0), (320.0, 18.0, 12.0), (340.0, 17.0, 13.0), (359.0, 21.0, 11.0), (374.0, 25.0, 8.0)], (296.0, 21.0, 382.0, 33.0), .8)]
def cloud_bbox(c):
    puffs, b, _ = c
    return (min([x - r for x, y, r in puffs] + [b[0]]), min(y - r for x, y, r in puffs), max([x + r for x, y, r in puffs] + [b[2]]), b[3])
def cloud_svg():
    o = ''
    for puffs, b, a in CLOUDS:
        r = (b[3] - b[1]) / 2
        shapes = ''.join(f'<circle cx="{f1(x)}" cy="{f1(y)}" r="{f1(rr)}"/>' for x, y, rr in puffs)
        shapes += f'<rect x="{f1(b[0])}" y="{f1(b[1])}" width="{f1(b[2] - b[0])}" height="{f1(b[3] - b[1])}" rx="{f1(r)}"/>'
        shine = ''.join(f'<path d="M{f1(x - (rr - 3.2) * .94)} {f1(y - (rr - 3.2) * .34)}A{f1(rr - 3.2)} {f1(rr - 3.2)} 0 0 1 {f1(x + (rr - 3.2) * .17)} {f1(y - (rr - 3.2) * .98)}"/>' for x, y, rr in puffs)
        o += (f'<g opacity="{a}"><g stroke="#56627A" stroke-width="2.6" stroke-linejoin="round" fill="#56627A">{shapes}</g><g fill="url(#car-gC)">{shapes}</g>'
              f'<g fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" opacity=".5">{shine}</g>'
              f'<path d="M{f1(b[0] + 8)} {f1(b[3] - 4.5)}H{f1(b[2] - 10)}" stroke="#4E5A72" stroke-width="2.4" stroke-linecap="round" opacity=".55"/></g>')
    bx = [cloud_bbox(c) for c in CLOUDS]
    return K.wrap(o, (min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)), 'cloud', part='cloud', fx='drop', cls='dep')

RAIN = []                                      # streaks: (top point, bottom point), slanted, down to the far edge of the road
def _rain():
    x, i = 14.0, 0
    while x < 440:
        y0 = 30.0 + (i * 37 % 23); y1 = ROAD[0] + 1.0 - (i * 13 % 9); sl = .26
        a, b = (x, y0), (x - (y1 - y0) * sl, y1)
        if b[0] < 6: t = (a[0] - 6) / (a[0] - b[0]); b = (6.0, y0 + (y1 - y0) * t)
        if a[0] > 394: t = (a[0] - 394) / (a[0] - b[0]); a = (394.0, y0 + (y1 - y0) * t)
        if b[1] - a[1] > 16: RAIN.append((a, b))
        x += 19.0 if i % 2 else 25.0; i += 1
_rain()
def rain_svg():
    o = ''.join(f'<path class="sk-rain" style="animation-delay:-{(i * 7 % 10) / 16:.2f}s" stroke-dashoffset="{(i * 7) % 20}" d="M{P(a)}L{P(b)}"/>' for i, (a, b) in enumerate(RAIN))
    return K.wrap(f'<g fill="none" stroke="#5F9BD8" stroke-width="1.9" stroke-linecap="round" opacity=".8">{o}</g>', PANEL, 'rain', part='rain', bleed=True)

SPLASH = [(22, 176), (47, 169), (58, 181), (310, 173), (334, 180), (372, 171)]          # rain hitting the road, clear of the car and the flow
def road_svg():
    y0, y1 = ROAD; x0, x1 = PANEL[0], PANEL[2]
    o = f'<rect x="{f1(x0)}" y="{f1(y0)}" width="{f1(x1 - x0)}" height="{f1(y1 - y0)}" fill="url(#car-gA)"/>'
    o += f'<path d="M{f1(x0)} {f1(y0)}H{f1(x1)}M{f1(x0)} {f1(y1)}H{f1(x1)}" fill="none" stroke="#566176" stroke-width="1.6"/>'
    o += f'<path d="M{f1(x0 + 1)} {f1(y0 + 2.6)}H{f1(x1 - 1)}" stroke="#FFFFFF" stroke-width="1.1" opacity=".6"/>'                                    # far edge line
    o += f'<path d="M{f1(x0 + 6)} {f1(y0 + 7.5)}H{f1(x1 - 4)}" stroke="#FFFFFF" stroke-width="1.7" stroke-dasharray="13 10" opacity=".85"/>'             # centre line
    o += f'<path d="M{f1(x0 + 1)} {f1(y1 - 2.8)}H{f1(x1 - 1)}" stroke="#FFFFFF" stroke-width="2" opacity=".8"/>'                                      # near edge line
    o += '<path d="M26 173.5h30M296 177.5h44M352 174h30" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".22"/>'                  # the wet shine
    o += ''.join(f'<path d="M{x - 3.5} {y - 2.5}Q{x - 2} {y} {x} {y}Q{x + 2} {y} {x + 3.5} {y - 2.5}M{x} {y - 1.5}v-2.5" fill="none" stroke="#E3EEF9" stroke-width="1.2" stroke-linecap="round"/>' for x, y in SPLASH)
    return K.wrap(o + text(LB_GROUND, 'ground', halo_c='#EEF5E8'), (x0, y0, x1, y1), 'road', part='road', bleed=True)


# ---------------- the car
def wheel(c):
    x, y = c; r = R_WHEEL
    spokes = ''.join(f'M{f1(x + 3.2 * math.cos(a))} {f1(y + 3.2 * math.sin(a))}L{f1(x + 9.6 * math.cos(a))} {f1(y + 9.6 * math.sin(a))}' for a in [math.radians(-90 + 72 * k) for k in range(5)])
    return (f'<circle cx="{f1(x)}" cy="{f1(y)}" r="{f1(r)}" fill="url(#car-gT)" stroke="{NAVY}" stroke-width="2.2"/>'
            f'<circle cx="{f1(x)}" cy="{f1(y)}" r="{f1(r - 3.4)}" fill="none" stroke="#5C6786" stroke-width="1"/>'
            f'<path d="M{f1(x - 14.6)} {f1(y - 5.5)}A15.6 15.6 0 0 1 {f1(x - 4)} {f1(y - 15.1)}" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".28"/>'
            f'<circle cx="{f1(x)}" cy="{f1(y)}" r="11" fill="url(#car-gR)" stroke="{NAVY}" stroke-width="1.6"/>'
            f'<path d="{spokes}" fill="none" stroke="#7F8BA0" stroke-width="2.6" stroke-linecap="round"/>'
            f'<circle cx="{f1(x)}" cy="{f1(y)}" r="3.2" fill="#8E9AAE" stroke="{NAVY}" stroke-width="1.2"/>')
def car_svg():
    o = f'<ellipse cx="177" cy="{f1(G + 1.2)}" rx="108" ry="4.6" fill="{NAVY}" opacity=".3"/>'                                         # its shadow on the road
    o += ''.join(f'<path d="M{f1(x - 21.6)} {f1(Y_UNDER)}A{f1(R_ARCH)} {f1(R_ARCH)} 0 0 1 {f1(x + 21.6)} {f1(Y_UNDER)}Z" fill="#1E2740"/>' for x, y in WHEELS)      # the dark wheel wells
    o += f'<path d="{D_BODY}" fill="url(#car-gB)"/>'
    o += ('<g clip-path="url(#car-cB)">'
          f'<rect x="70" y="146.5" width="216" height="10" fill="{BLUE_DD}" opacity=".5"/>'                                              # the darker sill and bumpers
          '<path d="M80 126.5C130 123.6 220 124.6 270 130.5" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" opacity=".38"/>'      # light along the shoulder
          '<path d="M108 86C136 84 165 84 189 86.2" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>'               # light on the roof
          f'<rect x="73" y="121.5" width="8.6" height="12.5" rx="2" fill="{K.C[4]}" stroke="{NAVY}" stroke-width="1.4"/>'                       # tail lamp
          f'<ellipse cx="274.6" cy="135.4" rx="7" ry="4.3" transform="rotate(32 274.6 135.4)" fill="#FFE27A" stroke="{NAVY}" stroke-width="1.4"/>'      # head lamp
          '</g>')
    o += f'<path d="{D_BODY}" fill="none" stroke="{NAVY}" stroke-width="2.4" stroke-linejoin="round"/>'
    # the doors, the sill, the handles
    o += f'<path d="M154 119.5V150.5M224.5 121.5C226 132 224 142 219.5 150M97 119.5C97 128 99 133 104 138.5M136 150.5H218.5M262 146.5H280M75.5 146.5H92" fill="none" stroke="{BLUE_DD}" stroke-width="1.5" stroke-linecap="round"/>'
    o += ''.join(f'<rect x="{x}" y="124.6" width="10.5" height="3.4" rx="1.7" fill="{K.STEEL_L}" stroke="{NAVY}" stroke-width="1.1"/>' for x in (108, 158.5))
    # the cabin behind the glass: seats, the dashboard
    o += f'<path d="{D_WIN}" fill="url(#car-gG)"/>'
    o += ('<g clip-path="url(#car-cW)">'
          '<path d="M161 121C160 109 161 101 164 97.5Q167 95.5 168.6 98.5C169.6 106 169.2 113 169.2 121Z" fill="#5B6788"/><rect x="161.2" y="90.6" width="7.4" height="9" rx="3" fill="#6A7698"/>'
          '<path d="M93 121C93 111 95 104 98 101Q100.6 99.6 101.8 102C103 108 102.6 114 102.6 121Z" fill="#5B6788"/>'
          '<path d="M203.5 121C204.5 114.5 210 111.8 216 113.6L226 121Z" fill="#46506E"/>'
          '</g>')
    o += ''.join(wheel(c) for c in WHEELS)
    o += '<circle cx="281" cy="137" r="12" fill="url(#car-gL)" opacity=".8"/>'                                                           # the head lamp's glow
    return K.wrap(o, (69, 80, 293, 182.5), 'car', part='car', cls='dep')
def car_top_svg():
    """what is in front of the person: the window frames, a shine on the glass, the steering wheel, the mirror"""
    o = ('<g clip-path="url(#car-cW)"><path d="M112 88L103.5 121H109.5L118 88ZM164.5 88L156 121H159L167.5 88Z" fill="#FFFFFF" opacity=".5"/>'
         f'<ellipse cx="205.5" cy="111.5" rx="2.6" ry="7.2" transform="rotate(-24 205.5 111.5)" fill="none" stroke="{NAVY}" stroke-width="2.2"/></g>')
    o += f'<path d="{D_WIN}" fill="none" stroke="{NAVY}" stroke-width="1.9" stroke-linejoin="round"/>'
    o += f'<path d="M217.5 120.5Q216 113.6 221.5 113.4Q227.4 113.4 226.6 120.5Z" fill="{BLUE_D}" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>'
    return K.wrap(o, (88, 86, 228, 122), 'car', part='car')

G_SAFE = f'<path data-p="safe" class="f3 s3" style="fill:#A9E4C2;opacity:.82;stroke-width:1.6" d="{D_WIN}"/>'       # the cabin turns green when R is judged
G_PERSON = K.bust(*SEAT, hair='short', top=7, mood='surprised', part='person')

def bolt_svg():
    main, twig = poly(BOLT), poly(TWIG)
    o = (f'<ellipse cx="160" cy="35" rx="34" ry="11" fill="url(#car-gL)" opacity=".85"/>'                                               # the cloud lit from inside
         f'<g fill="none" stroke-linejoin="round" stroke-linecap="round">'
         f'<path d="{main}" stroke="#FFE98A" stroke-width="9" opacity=".55"/><path d="{twig}" stroke="#FFE98A" stroke-width="4.5" opacity=".45"/>'
         f'<path d="{twig}" stroke="#F5B800" stroke-width="2.2"/><path d="{main}" stroke="#F5B800" stroke-width="4.8"/>'
         f'<path d="{twig}" stroke="#FFFBE0" stroke-width=".9"/><path d="{main}" stroke="#FFFBE0" stroke-width="2.1"/></g>'
         f'<circle cx="{f1(S[0])}" cy="{f1(S[1])}" r="10" fill="url(#car-gL)"/>')                                                       # the flash where it lands
    x0, y0, x1, y1 = PANEL
    glare = K.wrap(f'<rect x="{f1(x0)}" y="{f1(y0)}" width="{f1(x1 - x0)}" height="{f1(y1 - y0)}" rx="12" fill="#FFF4B8" pointer-events="none"/>', None, part='bolt', fx='glare')
    return (K.wrap(o, (136, 24, 195, 92), 'bolt', part='bolt', fx='flash flicker', cls='glow') + glare
            + text(LB_BOLT, 'lightning', fill=C_BOLT_LB, part='bolt'))

def flow_one(fl):
    # flow2: an animated dashed line that runs along the path, from the strike point to the ground (figure-guide.md, Effects)
    return (f'<path class="flow2" d="{poly(fl["path"])}"/>'
            f'<path class="flow2 jump" d="{poly(fl["jump"])}"/>' + ''.join(arrow(at, d) for at, d in fl['heads']))
G_FLOW = '<g data-p="flow">' + flow_one(FL_B) + flow_one(FL_F) + text(LB_FLOW, 'outer surface', fill=C_FLOW_LB) + '</g>'
G_E0 = (f'<text data-p="e0" class="lb g" x="{f1(LB_E0[0])}" y="{f1(LB_E0[1])}" text-anchor="{LB_E0[2]}" style="{halo("#F4FBF7")}">'
        '<tspan class="mth" style="fill:inherit">E</tspan> = 0</text>')

def lift_svg():
    c0, c1, c2, c3 = CARD; d0, d1, d2, d3 = DOORS; lx, ly, lr = LENS; p0, p1, p2, p3 = PHONE; dm = (d0 + d2) / 2
    o = f'<rect x="{f1(c0)}" y="{f1(c1)}" width="{f1(c2 - c0)}" height="{f1(c3 - c1)}" rx="9" fill="#F5EAD7" stroke="{K.C[7]}" stroke-width="2.2"/>'            # the card: a wall
    o += f'<path d="M{f1(c0 + 1.1)} {f1(d3)}H{f1(c2 - 1.1)}V{f1(c3 - 9)}Q{f1(c2 - 1.1)} {f1(c3 - 1.1)} {f1(c2 - 9)} {f1(c3 - 1.1)}H{f1(c0 + 9)}Q{f1(c0 + 1.1)} {f1(c3 - 1.1)} {f1(c0 + 1.1)} {f1(c3 - 9)}Z" fill="#CFC0A6"/>'   # the floor
    o += f'<path d="M{f1(c0 + 1.1)} {f1(d3)}H{f1(c2 - 1.1)}" stroke="#A89878" stroke-width="1.4"/>'
    o += f'<rect x="{f1(d0 - 4)}" y="{f1(d1 - 4)}" width="{f1(d2 - d0 + 8)}" height="{f1(d3 - d1 + 4)}" fill="{K.STEEL_D}" stroke="{NAVY}" stroke-width="2"/>'      # the door frame
    o += ''.join(f'<rect x="{f1(x)}" y="{f1(d1)}" width="{f1(dm - d0)}" height="{f1(d3 - d1)}" fill="url(#car-gD)" stroke="{NAVY}" stroke-width="1.5"/>' for x in (d0, dm))      # two steel doors, shut
    o += f'<path d="M{f1(d0 + 4.5)} {f1(d1 + 5)}V{f1(d3 - 5)}M{f1(dm + 4.5)} {f1(d1 + 5)}V{f1(d3 - 5)}" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>'
    o += f'<rect x="{f1(dm - 10)}" y="{f1(d1 - 16)}" width="20" height="9" rx="2" fill="#2A3350"/><path d="M{f1(dm - 3.5)} {f1(d1 - 9)}L{f1(dm)} {f1(d1 - 14)}L{f1(dm + 3.5)} {f1(d1 - 9)}Z" fill="#7BE0A0"/>'   # the floor display
    o += (f'<rect x="{f1(d2 + 8.5)}" y="{f1((d1 + d3) / 2 - 9)}" width="7.5" height="18" rx="2" fill="{K.STEEL_L}" stroke="{NAVY}" stroke-width="1.3"/>'                       # the call buttons
          f'<circle cx="{f1(d2 + 12.2)}" cy="{f1((d1 + d3) / 2 - 4)}" r="1.9" fill="{K.SUNNY}"/><circle cx="{f1(d2 + 12.2)}" cy="{f1((d1 + d3) / 2 + 4)}" r="1.9" fill="#8E9AAE"/>')
    # the look inside: a phone with no signal
    o += f'<circle cx="{f1(lx)}" cy="{f1(ly)}" r="{f1(lr)}" fill="#FFFFFF" opacity=".9"/><circle cx="{f1(lx)}" cy="{f1(ly)}" r="{f1(lr)}" fill="none" stroke="{NAVY}" stroke-width="1.7" stroke-dasharray="4 3.2"/>'
    o += f'<rect x="{f1(p0)}" y="{f1(p1)}" width="{f1(p2 - p0)}" height="{f1(p3 - p1)}" rx="3.2" fill="#2A3350"/><rect x="{f1(p0 + 1.8)}" y="{f1(p1 + 3.4)}" width="{f1(p2 - p0 - 3.6)}" height="{f1(p3 - p1 - 8)}" rx="1.2" fill="#EAF2FB"/>'
    o += ''.join(f'<rect x="{f1(p0 + 3.2 + 2.6 * k)}" y="{f1(p1 + 19 - 2.6 * (k + 1))}" width="1.9" height="{f1(2.6 * (k + 1))}" fill="#9AA6B8"/>' for k in range(4))            # the signal bars, empty
    xa, ya, xb, yb = p0 + 2.6, p1 + 7.2, p2 - 2.6, p1 + 20.6
    o += f'<path d="M{f1(xa)} {f1(ya)}L{f1(xb)} {f1(yb)}M{f1(xa)} {f1(yb)}L{f1(xb)} {f1(ya)}" fill="none" stroke="{NAVY}" stroke-width="2" stroke-linecap="round"/>'                 # crossed out
    o += f'<circle cx="{f1((p0 + p2) / 2)}" cy="{f1(p3 - 2.4)}" r="1" fill="#8E9AAE"/>'
    return (K.wrap(o, CARD, 'lift', part='lift', fx='pop', cls='dep')
            + text(LB_LIFT, 'closed metal box', cls='lb sm', part='lift', halo_c='#EEF5E8'))


ARIA = 'A car on a wet road in a thunderstorm: lightning strikes its roof and the charge runs over the outside of its metal body to the ground'
def build(only=None, still=False):
    parts = [('sky', sky_svg()), ('rain', rain_svg()), ('cloud', cloud_svg()), ('road', road_svg()), ('car', car_svg()), ('safe', G_SAFE), ('person', G_PERSON),
             ('car', car_top_svg()), ('bolt', bolt_svg()), ('flow', G_FLOW), ('e0', G_E0), ('lift', lift_svg())]
    if only is not None: parts = [(k, v) for k, v in parts if k in only or k == 'sky']
    out = K.scene(W_VIEW, H_VIEW, [v for k, v in parts], ARIA, defs=DEFS, quiet=True)
    if still: out = out.replace('</style>', 'svg *{animation:none!important}</style>')
    return out
svg = build()


# ---------------- checks, made on the numbers as written in the SVG (1 decimal)
def inside(p, pg):
    """ray casting; pg is a closed list of points (first = last)"""
    x, y = p; c = False
    for (x0, y0), (x1, y1) in zip(pg, pg[1:]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0): c = not c
    return c
box_pts = lambda bx: dense([(bx[0], bx[1]), (bx[2], bx[1]), (bx[2], bx[3]), (bx[0], bx[3]), (bx[0], bx[1])], 2.0)
def box_gap(bx, pts):
    return min(math.hypot(max(bx[0] - x, 0, x - bx[2]), max(bx[1] - y, 0, y - bx[3])) for (x, y) in pts)

def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    pairs = lambda d: [(float(a), float(b)) for a, b in re.findall(r'(-?\d+\.?\d*) (-?\d+\.?\d*)', d)]
    # the canvas and the parts, in the order Sir names them (the car is drawn in two layers, behind and in front of the person)
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    ok(vb[:3] == [0, 0, 400] and 150 <= vb[3] <= 240, f'viewBox {vb}: must be 400 wide and 150 to 240 high')
    names = re.findall(r'data-p="([^"]+)"', svg)
    ok(names == ['sky', 'rain', 'cloud', 'road', 'car', 'safe', 'person', 'car', 'bolt', 'bolt', 'bolt', 'flow', 'e0', 'lift', 'lift'], f'parts are {names}')
    ok('data-pick' not in svg, 'no tap areas: the lesson has no pick ask on this figure')
    ok(re.findall(r'<g data-p="(\w+)" data-on', svg) == ['sky'] and svg.count('data-on') == 1, 'only the sky is there from the start: every other part starts hidden')
    ok(not re.search(r'transform="[^"]*"[^>]*data-p=|data-p="[^"]*"[^>]*transform=', svg), 'a part carries its own transform (a pulse would move it)')
    ok(not re.search(r'class="[^"]*\b(lb r|ray|arrow)\b[^"]*"(?![^>]*style=)', svg), 'a red part: ray, arrow or "lb r" without its own colour (red is the trap colour)')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'no scripts, events, foreignObject or links')
    ok(all(i.startswith('car-') for i in re.findall(r'\sid="([^"]+)"', svg)) and set(re.findall(r'url\(#([^)]+)\)', svg)) <= set(re.findall(r'\sid="([^"]+)"', svg)), 'gradient and clip ids must begin with car- and exist')
    # the words: exactly these five, and no number except the 0 of "E = 0"
    words = [re.sub(r'<[^>]+>', '', t) for t in re.findall(r'<text[^>]*>(.*?)</text>', svg)]
    ok(words == ['ground', 'lightning', 'outer surface', 'E = 0', 'closed metal box'], f'labels are {words}')
    ok(not re.search(r'\d', ''.join(words[:3] + words[4:])), 'a number on the figure')
    ok(not re.search(r'[+−–-]', ''.join(words)), 'a charge sign on the figure')
    # 1. the body is ONE closed outline that does not cross itself
    pg = OUT
    ok(svg.count(f'<path d="{D_BODY}" fill="none" stroke="{NAVY}"') == 1 and D_BODY.endswith('Z'), 'the body must be ONE closed outline path')
    ok(pg[0] == pg[-1], f'the outline is not closed: starts {pg[0]}, ends {pg[-1]}')
    ok(pairs(D_BODY)[0] == pg[0], 'the outline as written does not start where its points start')
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pg, pg[1:])) / 2
    ok(area > 0, 'outline is not clockwise on the screen')
    def cross(a, b, c, d):
        o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0
    E = list(zip(pg, pg[1:]))
    ok(not any(cross(*E[i], *E[j]) for i in range(len(E)) for j in range(i + 2, len(E))), 'the outline crosses itself')
    # wheels stand on the road, inside their arches; the road band holds them
    wheels = [(x, y, R_WHEEL) for x, y in WHEELS]
    ok(all(abs(cy + r - G) < 0.05 and ROAD[0] + 6 <= G <= ROAD[1] - 4 for cx, cy, r in wheels), 'the wheels do not stand on the road')
    ok(all(svg.count(f'<circle cx="{f1(cx)}" cy="{f1(cy)}" r="{f1(r)}" fill="url(#car-gT)"') == 1 for cx, cy, r in wheels), 'a wheel is not drawn where the checks think it is')
    ok(R_ARCH - R_WHEEL >= 3, 'a tyre touches its arch')
    # the windows (the cabin) are inside the body, with metal all round
    win_r, win_f = WIN_R.pts(), WIN_F.pts()
    for nm, w in (('rear', win_r), ('front', win_f)):
        ok(all(inside(p, pg) and edge_dist(p, pg) >= 4 for p in dense(w, 2.0)), f'the {nm} window is not inside the body with a pillar round it')
    ok(f'data-p="safe" class="f3 s3" style="fill:#A9E4C2;opacity:.82;stroke-width:1.6" d="{D_WIN}"' in svg, 'the safe tint does not follow the cabin')
    # 2. the stroke: from inside the big cloud to a point ON the roof, never into the body
    bolt = pairs(re.search(r'stroke="#F5B800" stroke-width="4.8"', svg) and re.search(r'<path d="([^"]+)" stroke="#F5B800" stroke-width="4.8"/>', svg).group(1))
    cb = cloud_bbox(CLOUDS[0]); base = CLOUDS[0][1]
    ok(cb[0] + 10 <= bolt[0][0] <= cb[2] - 10 and base[1] <= bolt[0][1] <= base[3], f'the stroke does not start inside the cloud: {bolt[0]}')
    ok(bolt[-1] == S and edge_dist(S, pg) < 0.25 and S[1] < 90, f'the stroke ends at {bolt[-1]}, not on the roof')
    ok(all(not inside(p, pg) and (edge_dist(p, pg) >= 3 or p[1] > S[1] - 3) for p in dense(bolt)[:-1]), 'the stroke enters the body')
    ok(len(bolt) >= 4 and all((b[0] - a[0]) * (c[0] - b[0]) < 0 for a, b, c in zip(bolt, bolt[1:], bolt[2:])), 'the stroke is not a zigzag')
    ok(all(not inside(p, pg) and edge_dist(p, pg) >= 8 for p in dense(TWIG)), 'the branch of the stroke comes near the car')
    # 3. the flow: every point on or outside the outline, never through the inside, and it ends on the road
    fl = re.search(r'<g data-p="flow">(.*?)</g>', svg).group(1)
    solid = [pairs(d) for d in re.findall(r'<path class="flow2" d="([^"]+)"', fl)]
    dash = [pairs(d) for d in re.findall(r'<path class="flow2 jump" d="([^"]+)"', fl)]
    heads = [pairs(d) for d in re.findall(r'<path class="arrow" d="([^"]+)"', fl)]
    ok(len(solid) == 2 and len(dash) == 2 and len(heads) == 6, 'flow: two arrows, two dashed jumps, six heads expected')
    worst = 1e9
    for name, lines in (('arrow', solid), ('jump', dash), ('head', [h + h[:1] for h in heads])):
        for ln in lines:
            for p in dense(ln):
                ok(not inside(p, pg), f'flow {name} point {p} is INSIDE the body'); worst = min(worst, edge_dist(p, pg))
                ok(all(math.dist(p, (cx, cy)) >= r + 4 for cx, cy, r in wheels), f'flow {name} point {p} touches a wheel')
    ok(worst >= 3.0, f'a flow line comes within {worst:.1f} px of the outline (strokes would touch)')
    for ln in solid:
        ok(abs(ln[0][1] - (S[1] - D_OFF)) < 0.6 and abs(abs(ln[0][0] - S[0]) - GAP_S) < 1.0, f'an arrow does not start beside the strike point: {ln[0]}')
        ok(all(abs(edge_dist(p, pg) - D_OFF) < 1.0 for p in dense(ln)), 'an arrow does not follow the outline')
        ok(all(math.dist(a, b) < 9 for a, b in zip(ln, ln[1:])), 'an arrow has a gap or a jump in it')
    ok(sorted(ln[-1][0] < 177 for ln in solid) == [False, True], 'the arrows must go both ways: to the back and to the front')
    for s_, j in zip(solid, dash):
        ok(s_[-1] == j[0] and j[0][0] == j[-1][0] and j[-1][1] > j[0][1], 'a dashed jump does not continue its arrow straight down')
    tips = [h[0] for h in heads if abs(h[0][1] - (G - 1.3)) < 0.06]
    ok(len(tips) == 2 and sorted(t[0] for t in tips) == sorted(j[0][0] for j in dash), 'the jumps do not reach the road')
    ok(all(PANEL[0] + 20 <= t[0] <= CARD[0] - 6 and ROAD[0] < t[1] < ROAD[1] for t in tips), 'a jump lands off the road')
    bp = dense(bolt) + dense(TWIG); ok(min(math.dist(p, q) for ln in solid for p in dense(ln) for q in bp) >= 6, 'an arrow touches the stroke')
    # 4. the person and "E = 0" are inside the cabin
    sx, sy, sr = SEAT; k = sr / 14
    ok(G_PERSON in svg and f'translate({K.n(sx)} {K.n(sy)})' in G_PERSON, 'the person is not drawn at the seat')
    head = [(sx + sr * 1.02 * math.cos(math.radians(a)), sy - 25 * k + sr * 1.02 * math.sin(math.radians(a))) for a in range(0, 360, 10)]
    ok(all(inside(p, win_f) for p in head), 'the head of the person is not inside the front window')
    ok(all(inside(p, pg) and edge_dist(p, pg) >= 5 for p in head + [(sx - 15.5 * k, sy), (sx + 15.5 * k, sy)]), 'the person is not well inside the body')
    e0 = re.search(r'<text data-p="e0" class="lb g" x="([\d.]+)" y="([\d.]+)" text-anchor="(\w+)"', svg)
    e_box = text_box((float(e0.group(1)), float(e0.group(2)), e0.group(3), LB_E0[3]))
    ok(all(inside(p, win_r) for p in box_pts(e_box)), '"E = 0" is not fully inside the cabin (the rear window)')
    person_box = (sx - 19 * k, sy - 43 * k, sx + 19 * k, sy)
    ok(person_box[0] - e_box[2] >= 4, '"E = 0" touches the person')
    ok(person_box[0] - e_box[2] <= 30, '"E = 0" is not near the person')
    # 5. every label inside the margins, clear of the lines, the clouds, the card and each other
    texts = re.findall(r'<text (?:data-p="\w+" )?class="[^"]+" x="([\d.]+)" y="([\d.]+)" text-anchor="(\w+)"', svg)
    boxes = [text_box((float(x), float(y), a, w)) for (x, y, a), w in zip(texts, (LB_GROUND[3], LB_BOLT[3], LB_FLOW[3], LB_E0[3], LB_LIFT[3]))]
    for wd, bx in zip(words, boxes):
        ok(bx[0] >= MARGIN and bx[2] <= W_VIEW - MARGIN, f'"{wd}" runs outside x 8 to 392: {bx}')
        ok(bx[1] >= MARGIN - 0.01 and bx[3] <= vb[3] - MARGIN + 0.01, f'"{wd}" is closer than 8 px to the top or bottom edge: {bx}')
    ink = dense(pg) + dense(bolt) + dense(TWIG) + [p for ln in solid + dash for p in dense(ln)] + [p for h in heads for p in dense(h + h[:1])]
    ink += [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for cx, cy, r in wheels for a in range(0, 360, 6)]
    ink += [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for puffs, b, _ in CLOUDS for x, y, r in puffs for a in range(0, 360, 8)]
    ink += [p for puffs, b, _ in CLOUDS for p in box_pts(b)]
    ink += box_pts((PANEL[0], ROAD[0], PANEL[2], ROAD[1])) + box_pts(CARD)
    for wd, bx in zip(words[:3] + words[4:], boxes[:3] + boxes[4:]):
        ok(box_gap(bx, ink) >= 2.0, f'"{wd}" touches a line ({box_gap(bx, ink):.1f} px)')
    for i in range(5):
        for j in range(i + 1, 5):
            a, b = boxes[i], boxes[j]; ok(a[2] + 4 < b[0] or b[2] + 4 < a[0] or a[3] + 2 < b[1] or b[3] + 2 < a[1], f'"{words[i]}" and "{words[j]}" overlap')
    # the card of the lift stands clear of the car, the flow and the clouds, inside the frame
    scene_ink = dense(pg) + [p for ln in solid + dash for p in dense(ln)] + [p for h in heads for p in h]
    card_gap = box_gap(CARD, scene_ink)
    ok(card_gap >= 6, f'the lift card comes within {card_gap:.1f} px of the car scene')
    ok(CARD[2] <= W_VIEW - MARGIN and CARD[1] >= cloud_bbox(CLOUDS[2])[3] + 6, 'the lift card runs off the canvas or into a cloud')
    ok(DOORS[0] > CARD[0] + 8 and DOORS[2] < CARD[2] - 8 and DOORS[1] > CARD[1] + 8 and DOORS[3] < CARD[3] - 4, 'the lift doors are not inside the card')
    ok(all(math.dist(c, LENS[:2]) <= LENS[2] - 1.5 for c in ((PHONE[0], PHONE[1]), (PHONE[2], PHONE[1]), (PHONE[0], PHONE[3]), (PHONE[2], PHONE[3]))), 'the phone is not inside the round window')
    ok(DOORS[0] <= LENS[0] - LENS[2] * .9 and LENS[0] + LENS[2] * .9 <= DOORS[2] and DOORS[1] < LENS[1] - LENS[2] and LENS[1] + LENS[2] < DOORS[3], 'the round window is not on the lift doors')
    # the rain stays in the sky: it ends on the far edge of the road
    ok(all(PANEL[0] <= x <= PANEL[2] and 24 <= y <= ROAD[0] + 1.01 for a, b in RAIN for x, y in (a, b)), 'rain runs out of the sky')
    print(f'outline: {len(pg)} points, closed at {pg[0]}, area {area:.0f} px²; strike point {S}; stroke from {bolt[0]}')
    print(f'flow: {sum(len(dense(l)) for l in solid + dash)} sampled points, nearest to the outline {worst:.1f} px, none inside; jumps land at x = {sorted(t[0] for t in tips)} on the road y = {G}')
    print(f'lift card {CARD}: {card_gap:.1f} px from the nearest line of the car scene')
    print(f'person inside the front window; "E = 0" box {tuple(round(v, 1) for v in e_box)} inside the rear window, {person_box[0] - e_box[2]:.1f} px from the person')
    for wd, bx in zip(words, boxes): print(f'   "{wd}": x {bx[0]:.1f} to {bx[2]:.1f}, y {bx[1]:.1f} to {bx[3]:.1f}')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in dict.fromkeys(bad)]; sys.exit(1)
    print('all checks passed')

if __name__ == '__main__':
    if '--still' in sys.argv:
        i = sys.argv.index('--still'); only = sys.argv[i + 2:] or None
        open(sys.argv[i + 1], 'w', encoding='utf8').write(build(only, still=True)); print('wrote', sys.argv[i + 1]); sys.exit(0)
    check()
    open(os.path.join(HERE, 'fig_car.svg'), 'w', encoding='utf8').write(svg)
    print('wrote fig_car.svg ·', len(svg), 'characters')
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json'); L = json.load(open(f, encoding='utf8')); L.setdefault('figures', {})['car'] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json → figures.car')
