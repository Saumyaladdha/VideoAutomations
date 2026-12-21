#!/usr/bin/env python3
"""Figure `army` for c12-bio-health-disease-01 (figure polish): the story of part (b)'s last ask, drawn as a scene in the blood.
The setting is straw-coloured plasma with a few red blood cells far behind (part plasma, there from the start).
On the left a white blood cell, unnamed: a ruffled membrane, pale cytoplasm with rough ER and mitochondria, and the large round nucleus
a lymphocyte has (teal, colour 6). On the right the pathogen (crimson, colour 4): a shaded sphere with club-shaped spikes.
A stream of small Y-shaped antibodies flows from the cell to the pathogen: every Y has two long heavy chains (blue, colour 1) that lie
side by side in the stem, and a short light chain (purple, colour 5) outside each arm, the same colours as the other figures of the lesson.
Two of them hold a spike each with the tip of one arm (the antigen-binding site).
The cell's name is NOT on the figure until the student answers: it shows a "?" (part cellq), swapped for "B-lymphocyte" (part cellname).

Parts, in the order Sir names them:  plasma (on) · cell + cellq · germ (+ its label "Pathogen") · flow · army1 (Ys on the way) · army2 (two Ys bound)
Hidden until the answer:              cellname
usage: python3 lessons/biology/c12-bio-health-disease-01/fig_army.py      (checks the drawing, writes fig_army.svg)"""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 180
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
GERM, GR, SPK, KNOB = (322.0, 94.0), 30.0, 11.0, 4.3    # pathogen centre, body radius, spike length, radius of a spike head
CELL, CR = (70.0, 88.0), 45.0                            # cell centre, mean radius
NUC, NR = (65.0, 85.0), 26.0                             # the nucleus: large, a little off centre
NSPK = 10
spikes = [2 * math.pi * k / NSPK + math.pi / NSPK for k in range(NSPK)]


def closed(pts):
    """a smooth closed curve through the points (Catmull-Rom as cubic Beziers)"""
    n = len(pts); d = f'M{f(pts[0][0])} {f(pts[0][1])}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}'
    return d + 'Z'


def blob(c, r, waves, n=40, sx=1.0, sy=1.0):
    """a round body whose edge is gently uneven: waves = [(amplitude, lobes, phase)]"""
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n; rr = r + sum(a * math.sin(m * t + ph) for a, m, ph in waves)
        out.append((c[0] + sx * rr * math.cos(t), c[1] + sy * rr * math.sin(t)))
    return out


CELL_WAVES = [(1.5, 3, 0.7), (1.0, 5, 2.0), (0.8, 13, 0.3)]
CELL_MAX = CR + sum(a for a, _, _ in CELL_WAVES)


# ---------------------------------------------------------------- the antibody
ARM_TIP, LIGHT_TIP = (9.8, -10.2), (10.4, -15.2)        # local: the outer end of a heavy chain's arm and of its light chain (upper arm)
SITE = (11.6, -13.6)                                    # the cleft between the two tips: the antigen-binding site
def Y(x, y, ang, s=1.5, fade=1.0, site=None):
    """a small antibody with its arms opening along ang (degrees). Two heavy chains (blue) run side by side in the stem and part into
    the arms; a short light chain (purple) lies outside each arm. Returns the svg, the board points it covers and its two sites."""
    a = math.radians(ang)
    def T(px, py): return (x + s * (px * math.cos(a) - py * math.sin(a)), y + s * (px * math.sin(a) + py * math.cos(a)))
    pts = lambda *ps: 'M' + 'L'.join(f'{f(T(*p)[0])} {f(T(*p)[1])}' for p in ps)
    hv = [((-12.5, -1.7), (-1.2, -1.7), ARM_TIP), ((-12.5, 1.7), (-1.2, 1.7), (ARM_TIP[0], -ARM_TIP[1]))]
    lt = [((2.6, -8.4), LIGHT_TIP), ((2.6, 8.4), (LIGHT_TIP[0], -LIGHT_TIP[1]))]
    w = 2.1 * s
    def tube(ps, dark, cls, light):
        dd = pts(*ps)
        return (f'<path d="{dd}" fill="none" stroke="{dark}" stroke-width="{f(w + 1.5)}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path class="{cls}" d="{dd}" fill="none" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{dd}" fill="none" stroke="{light}" stroke-opacity=".75" stroke-width="{f(w * .32)}" stroke-linecap="round" stroke-linejoin="round"/>')
    body = ''.join(tube(p, '#5A3590', 's5', '#D9C8F2') for p in lt) + ''.join(tube(p, '#15507F', 's1', '#A9D2F2') for p in hv)
    hinge = f'<path d="{pts((-4.2, -1.7), (-4.2, 1.7))}{pts((-7.0, -1.7), (-7.0, 1.7))}" fill="none" stroke="#12305A" stroke-width="{f(.55 * s)}"/>'
    g = f'<g class="dep"{"" if fade == 1 else f" opacity={chr(34)}{fade}{chr(34)}"}>{body}{hinge}</g>'
    cover = [T(*p) for ch in hv + lt for p in ch]
    return g, cover, [T(*SITE), T(SITE[0], -SITE[1])]


# ---------------------------------------------------------------- the setting: plasma and far red blood cells
def rbc(x, y, r, rot, op):
    """a red blood cell seen at a slant: a disc with its central dimple"""
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({rot})" opacity="{op}">'
            f'<ellipse rx="{f(r)}" ry="{f(r * .62)}" style="fill:url(#army-rb)" stroke="#C2473F" stroke-opacity=".55" stroke-width="1"/>'
            f'<ellipse cx="{f(r * .06)}" cy="{f(r * .05)}" rx="{f(r * .46)}" ry="{f(r * .25)}" fill="#B93D36" fill-opacity=".42"/>'
            f'<path d="M{f(-r * .72)} {f(-r * .2)}A{f(r)} {f(r * .62)} 0 0 1 {f(r * .1)} {f(-r * .54)}" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1.3" stroke-linecap="round"/></g>')

RBCS = [(152, 26, 14, -18, .42), (238, 158, 16, 12, .40), (379, 156, 11, -30, .34), (24, 24, 10, 25, .30), (250, 20, 8, 8, .26), (148, 160, 9, -8, .24)]
defs = ('<defs>'
        '<linearGradient id="army-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFAEC"/><stop offset="1" stop-color="#FBEBCB"/></linearGradient>'
        '<radialGradient id="army-rb" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#F6A198"/><stop offset=".6" stop-color="#E9695F"/><stop offset="1" stop-color="#D24C44"/></radialGradient>'
        '<radialGradient id="army-cy" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#F4FCFB"/><stop offset=".55" stop-color="#C9ECE8"/><stop offset="1" stop-color="#8ED0CA"/></radialGradient>'
        '<radialGradient id="army-nu" cx=".38" cy=".32" r=".78"><stop offset="0" stop-color="#9FD8D3"/><stop offset=".6" stop-color="#3FA09B"/><stop offset="1" stop-color="#1D7A77"/></radialGradient>'
        '<radialGradient id="army-ge" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#FFD3D9"/><stop offset=".5" stop-color="#EC7486"/><stop offset="1" stop-color="#B92B43"/></radialGradient>'
        '<radialGradient id="army-kn" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#FFC9D0"/><stop offset="1" stop-color="#C8384E"/></radialGradient>'
        '</defs>')
plasma = (f'<g data-p="plasma" data-on><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" style="fill:url(#army-bg)" stroke="#EAD6A8" stroke-width="1"/>'
          + ''.join(rbc(*r) for r in RBCS) + '</g>')

# ---------------------------------------------------------------- the cell
cell_d = closed(blob(CELL, CR, CELL_WAVES))
inner_d = closed(blob(CELL, CR - 3.4, CELL_WAVES))
nuc_d = closed(blob(NUC, NR, [(0.9, 2, 0.4), (0.6, 4, 1.3)], sx=1.0, sy=.96))
def arc(c, r, a0, a1):
    p0 = (c[0] + r * math.cos(math.radians(a0)), c[1] + r * math.sin(math.radians(a0))); p1 = (c[0] + r * math.cos(math.radians(a1)), c[1] + r * math.sin(math.radians(a1)))
    return f'M{f(p0[0])} {f(p0[1])}A{f(r)} {f(r)} 0 0 1 {f(p1[0])} {f(p1[1])}'
# rough ER: curved sheets around the nucleus on the side the antibodies leave from, dotted with ribosomes
er = ''.join(f'<path d="{arc(NUC, NR + 4.2 + 3.6 * k, a0, a1)}" fill="none" stroke="#2E9792" stroke-width="1.5" stroke-linecap="round" stroke-opacity=".8"/>'
             f'<path d="{arc(NUC, NR + 5.6 + 3.6 * k, a0 + 2, a1 - 2)}" fill="none" stroke="#156F6C" stroke-width="1.1" stroke-dasharray=".1 3.1" stroke-linecap="round"/>'
             for k, (a0, a1) in enumerate([(-52, 58), (-34, 44), (-18, 26)]))
def mito(x, y, rot):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({rot})"><rect x="-6" y="-3" width="12" height="6" rx="3" fill="#F7C08E" stroke="#C7762F" stroke-width="1"/>'
            f'<path d="M-3.6 1.6L-2 -1.4L-.4 1.6L1.2 -1.4L2.8 1.6" fill="none" stroke="#C7762F" stroke-width=".8" stroke-linejoin="round"/></g>')
organelles = er + mito(44, 121, 28) + mito(52, 52, -34) + mito(92, 119, -38) + ''.join(
    f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".75" stroke="#3FA09B" stroke-width=".8"/>' for x, y, r in ((33, 96, 2.4), (86, 54, 2.2), (101, 62, 1.8), (107, 104, 2.1), (62, 126, 1.9)))
chromatin = ''.join(f'<path d="{closed(blob((x, y), r, [(r * .28, 3, ph), (r * .18, 5, ph * 2)], n=14))}" fill="#0E5856" fill-opacity=".38"/>'
                    for x, y, r, ph in ((50, 72, 5.2, .4), (80, 73, 4.6, 1.9), (84, 94, 5.0, 3.1), (48, 96, 4.4, 4.4), (66, 104, 3.8, 5.2), (64, 66, 3.2, 2.6)))
cell = (f'<g data-p="cell"><g class="dep"><path class="ln s6" style="fill:url(#army-cy)" d="{cell_d}"/></g>'
        f'<path d="{inner_d}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.4"/>'
        f'{organelles}'
        f'<path d="{nuc_d}" style="fill:url(#army-nu)" stroke="#146B68" stroke-width="2"/>{chromatin}'
        f'<path d="{arc(NUC, NR - 4.5, 196, 262)}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2.2" stroke-linecap="round"/></g>')
cellq = (f'<g data-p="cellq"><text class="lb" style="font-size:32px;fill:#fff;stroke:#0B4F4D;stroke-width:4;paint-order:stroke;stroke-linejoin:round" '
         f'x="{f(NUC[0])}" y="{f(NUC[1] + 11)}" text-anchor="middle">?</text></g>')
cellname = f'<g data-p="cellname"><text class="lb t6" x="{f(CELL[0])}" y="166" text-anchor="middle">B-lymphocyte</text></g>'

# ---------------------------------------------------------------- the pathogen: a shaded sphere with club-shaped spikes
def spike(t):
    c, s = math.cos(t), math.sin(t); n = (-s, c)
    at = lambda r, o: (GERM[0] + r * c + o * n[0], GERM[1] + r * s + o * n[1])
    a, b, c2, d2 = at(GR - 3, 2.2), at(GR + SPK, 1.2), at(GR + SPK, -1.2), at(GR - 3, -2.2)
    k = at(GR + SPK + 3, 0)
    return (f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}L{f(c2[0])} {f(c2[1])}L{f(d2[0])} {f(d2[1])}Z" fill="#D9566A" stroke="#A3243A" stroke-width="1" stroke-linejoin="round"/>'
            f'<circle cx="{f(k[0])}" cy="{f(k[1])}" r="{f(KNOB)}" style="fill:url(#army-kn)" stroke="#A3243A" stroke-width="1.2"/>')
knobs = [(GERM[0] + (GR + SPK + 3) * math.cos(t), GERM[1] + (GR + SPK + 3) * math.sin(t), t) for t in spikes]
# bumps on the face of the sphere: smaller and flatter towards the edge, so the body reads as round
bumps = ''
for row in range(-3, 4):
    for col in range(-3, 4):
        bx, by = (col + (row % 2) * .5) * 10.5, row * 9.2; dd = math.hypot(bx, by)
        if dd > GR - 4.5: continue
        fl = math.sqrt(1 - (dd / GR) ** 2); rr = 2.9 * (.45 + .55 * fl)
        bumps += (f'<circle cx="{f(GERM[0] + bx + .7)}" cy="{f(GERM[1] + by + .8)}" r="{f(rr)}" fill="#8F1D33" fill-opacity=".30"/>'
                  f'<circle cx="{f(GERM[0] + bx)}" cy="{f(GERM[1] + by)}" r="{f(rr)}" fill="#F7A9B4" fill-opacity=".55"/>')
germ = (f'<g data-p="germ"><g class="dep">{"".join(spike(t) for t in spikes)}'
        f'<circle class="ln s4" style="fill:url(#army-ge)" cx="{f(GERM[0])}" cy="{f(GERM[1])}" r="{f(GR)}"/></g>{bumps}'
        f'<ellipse cx="{f(GERM[0] - 11)}" cy="{f(GERM[1] - 14)}" rx="9" ry="5" transform="rotate(-32 {f(GERM[0] - 11)} {f(GERM[1] - 14)})" fill="#fff" fill-opacity=".5"/>'
        f'<text class="lb t4" x="{f(GERM[0])}" y="30" text-anchor="middle">Pathogen</text></g>')

# ---------------------------------------------------------------- the stream and the antibodies
FLOW = ((CELL[0] + CELL_MAX + 3, CELL[1] + 4), (160, 124), (200, 120), (236, GERM[1]))
flow = (f'<g data-p="flow"><path class="flow1" fill="none" stroke-width="2.4" stroke-opacity=".7" '
        f'd="M{f(FLOW[0][0])} {f(FLOW[0][1])}C{FLOW[1][0]} {FLOW[1][1]} {FLOW[2][0]} {FLOW[2][1]} {FLOW[3][0]} {f(FLOW[3][1])}"/></g>')
# on the way, pointing towards the pathogen: the near ones larger, two far ones small and faint (depth)
a1 = [Y(222, 46, 10, .85, .6), Y(170, 150, -4, .85, .6), Y(144, 116, 12, 1.5), Y(182, 62, -8, 1.35), Y(206, 132, -8, 1.6)]
army1 = '<g data-p="army1">' + ''.join(s for s, _, _ in a1) + '</g>'
# two Ys each holding a spike head in the cleft at the tip of one arm; the other arm is free
bound = []
left = sorted([k for k in knobs if k[0] < GERM[0] - 35], key=lambda k: k[1])           # the two spikes that face the cell
ARM_DEG = math.degrees(math.atan2(-SITE[1], SITE[0]))                                 # how far an arm opens from the Y's axis
for (kx, ky, t), side in zip(left, (+1, -1)):
    s = 1.5
    ang = math.degrees(t) + 180 - side * ARM_DEG          # the holding arm points along the spike, towards the body
    a = math.radians(ang); tx, ty = SITE[0] * s, side * -SITE[1] * s
    reach = KNOB + .6                                      # the cleft sits on the head's outer edge
    x = kx + reach * math.cos(t) - (tx * math.cos(a) - ty * math.sin(a)); y = ky + reach * math.sin(t) - (tx * math.sin(a) + ty * math.cos(a))
    g, cover, sites = Y(x, y, ang, s); bound.append((g, cover, sites, (kx, ky)))
army2 = '<g data-p="army2">' + ''.join(b[0] for b in bound) + '</g>'

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A round cell sends small Y-shaped proteins towards a spiky pathogen">'
       + defs + plasma + flow + cell + cellq + cellname + germ + army1 + army2 + '</svg>')


def check():
    bad = []
    ok = lambda c, m: None if c else bad.append(m)
    for g, cover, sites, knob in bound:
        d = min(math.dist(tp, knob) for tp in sites); ok(d <= KNOB + 1.5, f'a bound antibody site is {d:.1f} from the centre of its spike head (head radius {KNOB})')
        print(f'bound Y: the site at the arm tip is {d:.1f} units from the centre of the spike head (radius {KNOB})')
        for (x, y) in cover:
            ok(8 <= x <= W - 8 and 8 <= y <= H - 8, f'bound Y point {x:.0f},{y:.0f} outside')
            ok(not (GERM[0] - 44 <= x <= GERM[0] + 44 and 12 <= y <= 36), f'a bound Y at {x:.0f},{y:.0f} lies on the label "Pathogen"')
            ok(math.dist((x, y), GERM) > GR + 2, f'a bound Y at {x:.0f},{y:.0f} lies on the body of the pathogen')
    ok(len(bound) == 2, 'two antibodies must hold a spike')
    for g, cover, _ in a1:
        for (x, y) in cover:
            ok(8 <= x <= W - 8 and 8 <= y <= H - 8, f'Y point {x:.0f},{y:.0f} outside')
            ok(math.dist((x, y), GERM) > GR + SPK + 8 and math.dist((x, y), CELL) > CELL_MAX + 4, f'a Y on the way at {x:.0f},{y:.0f} touches the cell or the pathogen')
            for _, c2, _, _ in bound: ok(min(math.dist((x, y), q) for q in c2) > 9, f'a Y on the way at {x:.0f},{y:.0f} touches a bound Y')
            ok(not (CELL[0] - 50 <= x <= CELL[0] + 50 and y >= 150), f'a Y on the way at {x:.0f},{y:.0f} lies on the cell\'s name')
    ok(CELL[0] - 48 >= 8 and CELL[0] + 48 <= W - 8, '"B-lymphocyte" label too near the edge')     # about 95 units wide at 19 px
    ok(CELL[1] + CELL_MAX + 3 <= 166 - 14, 'the cell reaches its name')
    ok(math.dist(NUC, CELL) + NR + 1.5 <= CR - 8, 'the nucleus must lie inside the cytoplasm')
    ok(GERM[1] - GR - SPK - 3 - KNOB > 34, 'the pathogen spikes reach its label')
    ok(GERM[0] + GR + SPK + 3 + KNOB <= W - 8 and GERM[1] + GR + SPK + 3 + KNOB <= H - 8, 'the pathogen leaves the figure')
    start = re.sub(r'<g data-p="cellname">.*?</g>', '', svg)
    ok(not re.search(r'lymph|B-cell|antibod|plasma cell', re.sub(r'data-p="[^"]*"', '', start), re.I), 'the answer shows before it is asked')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href', svg, re.I), 'forbidden content')
    names = [x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()]
    ok(sorted(names) == sorted(['plasma', 'flow', 'cell', 'cellq', 'cellname', 'germ', 'army1', 'army2']), f'part names changed: {names}')
    ok(len(re.findall(r'data-on', svg)) == 1, 'only the plasma is there from the start')
    if bad: print('FAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all checks passed')


if __name__ == '__main__':
    check()
    open(os.path.join(HERE, 'fig_army.svg'), 'w').write(svg + '\n'); print('wrote fig_army.svg', len(svg))
