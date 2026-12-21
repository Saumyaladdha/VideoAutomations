#!/usr/bin/env python3
"""The human heart, schematic sectional view (NCERT style), drawn part by part for the lesson board.

Front view: the heart's RIGHT side is on the viewer's LEFT.
  right atrium (upper left)  ·  left atrium (upper right)
  right ventricle (lower left) · left ventricle (lower right, forms the apex, thickest wall)
  superior + inferior vena cava -> right atrium · right ventricle -> pulmonary artery (branches to both lungs)
  pulmonary veins -> left atrium · left ventricle -> aorta (arches over the pulmonary artery)
  tricuspid valve: right atrium | right ventricle · bicuspid (mitral) valve: left atrium | left ventricle
  semilunar valves: at the base of the pulmonary artery and of the aorta

usage: python3 fig_heart.py            check the drawing and write fig_heart.svg
       python3 fig_heart.py --write    also put it into lesson.json as figures.heart
Standard library only."""
import math, os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 358
FS = 18                                    # label size in viewBox units (>= 15)
# the drawing is built in its own units and placed with one scale: the player caps a pinned figure's HEIGHT, so a lower figure
# shows wider on a phone; the labels stay outside the scale at 18 units
SC, TX, TY = 0.9, 12, -6
def T(p): return (TX + SC * p[0], TY + SC * p[1])
# widths of the label words in "Caveat Brush" at 17 px (measured in Chrome, the player's label font)
WID17 = {'Superior': 50.9, 'vena cava': 59.3, 'Inferior': 47.5, 'Pulmonary': 64.9, 'artery': 38.4, 'veins': 30.5, 'Right': 33.1, 'Left': 23.8,
         'atrium': 40.1, 'ventricle': 52.6, 'Right atrium': 76.2, 'Left atrium': 67.1, 'Right ventricle': 88.8, 'Left ventricle': 79.8,
         'Tricuspid': 55.4, 'Bicuspid': 50.0, 'valve': 31.4, 'valves': 37.2, 'Semilunar': 60.5, 'Septum': 44.6, 'Aorta': 34.1,
         'Tricuspid valve': 90.7, 'Bicuspid valve': 85.1, 'Semilunar valves': 101.1, 'Pulmonary artery': 106.9, 'Pulmonary veins': 98.8,
         'Superior vena cava': 113.6, 'Inferior vena cava': 111.0}
LH = 19                                    # line height of a two-line label


# ---------------------------------------------------------------- geometry helpers
def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def pt(p): return f'{f(p[0])} {f(p[1])}'
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def norm(a): l = math.hypot(*a) or 1; return (a[0] / l, a[1] / l)


def segments(nodes, closed=True, t=1.0):
    """Catmull-Rom through the nodes, as cubic Bezier segments [(p0, c1, c2, p1)]. A node (x, y, 'c') is a corner: the curve
    leaves and enters it along the chord, so an opening edge stays straight."""
    P = [(n[0], n[1]) for n in nodes]; corner = [len(n) > 2 and n[2] == 'c' for n in nodes]; n = len(P)
    out = []
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        j = (i + 1) % n
        p0, p1 = P[i], P[j]
        pm = P[i - 1] if (closed or i > 0) else p0
        pn = P[(j + 1) % n] if (closed or j + 1 < n) else p1
        c1 = add(p0, mul(sub(p1, pm), t / 6)) if not corner[i] else add(p0, mul(sub(p1, p0), .3))
        c2 = sub(p1, mul(sub(pn, p0), t / 6)) if not corner[j] else sub(p1, mul(sub(p1, p0), .3))
        if not closed and i == 0 and not corner[i]: c1 = add(p0, mul(sub(p1, p0), .3))
        if not closed and j == n - 1 and not corner[j]: c2 = sub(p1, mul(sub(p1, p0), .3))
        out.append((p0, c1, c2, p1))
    return out


def d_of(segs, closed=True, skip=()):
    """Path data; segments whose index is in skip are left out (an opening in a wall)."""
    s, pen = [], None
    for i, (p0, c1, c2, p1) in enumerate(segs):
        if i in skip: pen = None; continue
        if pen != p0: s.append('M' + pt(p0))
        s.append('C' + pt(c1) + ' ' + pt(c2) + ' ' + pt(p1)); pen = p1
    if closed and not skip: s.append('Z')
    return ''.join(s)


def bez(p0, c1, c2, p1, u):
    a = 1 - u
    return (a ** 3 * p0[0] + 3 * a * a * u * c1[0] + 3 * a * u * u * c2[0] + u ** 3 * p1[0], a ** 3 * p0[1] + 3 * a * a * u * c1[1] + 3 * a * u * u * c2[1] + u ** 3 * p1[1])


def sample(segs, k=24):
    pts = []
    for s in segs: pts += [bez(*s, i / k) for i in range(k)]
    pts.append(segs[-1][3]); return pts


def open_d(nodes):
    return d_of(segments(nodes, closed=False), closed=False)


# ---------------------------------------------------------------- the anatomy
# the septum: a curved wall from the top of the heart down towards the apex, bulging a little into the right ventricle
def septum_at(t):
    y = 125 + 207 * t
    xc = 205 + 36 * t - 6 * math.sin(math.pi * t)
    hw = 5 + 4.5 * t
    return xc, y, hw

def sep_edge(side, t0, t1, n=8):
    """Points along the right-ventricle side (side=-1) or the left-ventricle side (+1) of the septum."""
    out = []
    for i in range(n):
        t = t0 + (t1 - t0) * i / (n - 1); xc, y, hw = septum_at(t); out.append((xc + side * hw, y))
    return out

# heart wall (outer outline), clockwise from the top of the right atrium
OUTLINE = [(118, 128), (142, 116), (166, 118), (205, 121), (240, 120), (256, 114), (282, 112), (302, 119), (311, 136), (311, 166),
           (306, 192), (314, 216), (320, 252), (318, 292), (306, 330), (287, 356), (266, 370), (245, 366), (217, 353), (189, 337),
           (164, 316), (148, 292), (141, 270), (136, 255), (126, 249), (112, 244), (103, 224), (101, 188), (105, 150)]

# openings (shared edges between two cavities)
TV_A, TV_B = (140, 241), (158, 228)          # tricuspid opening: right atrium | right ventricle
MV_A, MV_B = (258, 200), (284, 198)          # bicuspid opening: left atrium | left ventricle
PV_L, PV_R = (177, 127), (199.6, 127)        # pulmonary valve: right ventricle | pulmonary artery
AO_L, AO_R = (209.6, 127), (234, 127)        # aortic valve: left ventricle | aorta

RA = [(114, 150), (124, 133), (145, 125), (163, 128, 'c'), (164.5, 160), (162.5, 200), TV_B + ('c',), TV_A + ('c',), (124, 245), (113, 233),
      (108.5, 200), (109, 172)]
RA_OPEN = (6,)                                # segment TV_B -> TV_A
RV = [TV_A + ('c',), TV_B + ('c',), (166, 221), (172, 180), (176, 142), PV_L + ('c',), PV_R + ('c',)] \
     + sep_edge(-1, 0.04, 0.93) + [(204, 323), (180, 311), (161, 293), (150, 273), (145, 255)]
RV_OPEN = (0,)                                # segment TV_A -> TV_B
LV = [AO_L + ('c',), AO_R + ('c',), (236, 160), (237.5, 192), (244, 207), (254, 210, 'c'), MV_A + ('c',), MV_B + ('c',), (290, 208, 'c'),
      (297, 228), (300.5, 263), (296, 299), (283, 327), (263, 348)] + sep_edge(+1, 1.0, 0.04)[1:]
LV_OPEN = (6,)                                # segment MV_A -> MV_B
LA = [(246, 131), (262, 124), (286, 123), (299, 132), (302, 154), (301, 178), (296, 192), MV_B + ('c',), MV_A + ('c',), (249, 197),
      (244.5, 184), (244, 158)]
LA_OPEN = (7,)                                # segment MV_B -> MV_A

def septum_band():
    left = sep_edge(-1, 0.0, 0.95, 11); right = sep_edge(+1, 1.0, 0.0, 11)
    return [(205, 123.5)] + left[1:] + [(238, 334)] + right[:-1]

# vessels: centre lines (first point inside the chamber, second at the chamber's edge), width
SVC = dict(nodes=[(137, 136), (137, 127), (137, 100), (136, 70), (134, 46)], w=22)
IVC = dict(nodes=[(119, 233), (119, 243), (119, 280), (118, 314), (116, 338)], w=22)
PA_TRUNK = dict(nodes=[(188.3, 135), (188.3, 127), (188.3, 112), (188.5, 100)], w=23)
PA_RIGHT = [(190, 100), (176, 94), (150, 92), (120, 93), (100, 95)]       # to the right lung: passes behind the superior vena cava
PA_LEFT = [(186, 100), (204, 92), (232, 89), (262, 90)]                   # to the left lung: passes behind the aorta, under its arch
PV1 = dict(nodes=[(294, 157), (302, 157), (310, 157), (318, 156)], w=14)
PV2 = dict(nodes=[(293, 182), (300.5, 182), (310, 183), (318, 185)], w=14)
AO = dict(nodes=[(221.8, 135), (221.8, 127), (221.8, 104), (226, 72), (250, 52), (277, 60), (288, 82), (289, 98)], w=25)
ARCH_BRANCHES = [((236, 48), (232, 28)), ((251, 40), (251, 20)), ((265, 43), (270, 24))]


def tube(nodes, w, col, ends=(), skip_first=True, extra=''):
    """A vessel as a tube: the dark wall (colour col) with the light lumen inside. nodes[0] lies 8 units inside the chamber so the lumen opens
    into it; the wall starts at nodes[1] (the chamber edge). ends: indices (0 or -1) that get a cut end (an ellipse)."""
    out = []
    wall = nodes[1:] if skip_first else nodes
    out.append(f'<path class="s{col}" fill="none" stroke-width="{w}" stroke-linecap="butt" stroke-linejoin="round" d="{open_d(wall)}"/>')
    out.append(f'<path fill="none" style="stroke:var(--t{col})" stroke-width="{w - 5}" stroke-linecap="butt" stroke-linejoin="round" d="{open_d(nodes)}"/>')
    return out


def cut_end(p, q, w, col):
    """The open end of a vessel at p, coming from q: a small ellipse across the tube."""
    d = norm(sub(p, q)); ang = math.degrees(math.atan2(d[1], d[0])) + 90
    return (f'<ellipse cx="{f(p[0])}" cy="{f(p[1])}" rx="{f(w / 2 - 1.3)}" ry="{f(w * .2)}" transform="rotate({f(ang)} {f(p[0])} {f(p[1])})" '
            f'class="s{col}" stroke-width="1.5" style="fill:var(--c{col});fill-opacity:.28"/>')


def leaflet(base, tip, width, bend):
    """A valve flap: a slim curved leaf from the wall (base) to its free edge (tip)."""
    d = sub(tip, base); n = norm((-d[1], d[0])); m = add(base, mul(d, .5))
    a = add(add(m, mul(n, width / 2 + bend)), (0, 0)); b = add(m, mul(n, -width / 2 + bend))
    return f'M{pt(base)}Q{pt(a)} {pt(tip)}Q{pt(b)} {pt(base)}Z'


def cusp(wall_top, wall_bot, tip):
    """A semilunar cusp seen in section: a small pocket hanging from the artery wall, its free edge pointing up and in."""
    c = (wall_bot[0] + (tip[0] - wall_bot[0]) * .9, wall_bot[1] + 2)
    return f'M{pt(wall_top)}L{pt(wall_bot)}Q{pt(c)} {pt(tip)}Q{pt(((wall_top[0] + tip[0]) / 2, (wall_top[1] + tip[1]) / 2 + 3))} {pt(wall_top)}Z'


def arrow(p, q, col, size=7.5):
    """Arrowhead at p pointing away from q."""
    d = norm(sub(p, q)); n = (-d[1], d[0]); tip = add(p, mul(d, size * .55)); b = sub(p, mul(d, size * .65))
    l, r = add(b, mul(n, size * .55)), sub(b, mul(n, size * .55))
    return f'<path class="t{col}" d="M{pt(tip)}L{pt(l)}L{pt(r)}Z"/>'


# ---------------------------------------------------------------- labels: text, where, and the point the leader goes to
# anchor 'start' = text begins at x; 'end' = text ends at x. lines: one or two lines (y = baseline of the first line)
LABELS = [
    dict(id='lab_svc', col=1, lines=['Superior', 'vena cava'], x=8, y=24, anchor='start', to=(125, 62)),
    dict(id='lab_pa', col=1, lines=['Pulmonary', 'artery'], x=8, y=72, anchor='start', to=(95, 95)),
    dict(id='lab_ra', col=1, lines=['Right', 'atrium'], x=8, y=128, anchor='start', to=(122, 157)),
    dict(id='lab_tv', col=3, lines=['Tricuspid', 'valve'], x=8, y=174, anchor='start', to=(164, 238)),
    dict(id='lab_ivc', col=1, lines=['Inferior', 'vena cava'], x=8, y=248, anchor='start', to=(107, 293)),
    dict(id='lab_rv', col=1, lines=['Right ventricle'], x=8, y=330, anchor='start', to=(184, 298)),
    dict(id='lab_sep', col=5, lines=['Septum'], x=200, y=346, anchor='start', to=(229, 296)),
    dict(id='lab_ao', col=4, lines=['Aorta'], x=392, y=46, anchor='end', to=(301, 70)),
    dict(id='lab_slv', col=3, lines=['Semilunar', 'valves'], x=392, y=80, anchor='end', to=(231, 123)),
    dict(id='lab_la', col=4, lines=['Left atrium'], x=392, y=122, anchor='end', to=(287, 148)),
    dict(id='lab_pv', col=4, lines=['Pulmonary', 'veins'], x=392, y=148, anchor='end', to=(320, 184)),
    dict(id='lab_bv', col=3, lines=['Bicuspid', 'valve'], x=392, y=196, anchor='end', to=(287, 226)),
    dict(id='lab_lv', col=4, lines=['Left', 'ventricle'], x=392, y=254, anchor='end', to=(284, 296)),
]


def label_box(L):
    w = max(WID17[s] * FS / 17 for s in L['lines'])
    x0 = L['x'] if L['anchor'] == 'start' else L['x'] - w
    return (x0, L['y'] - FS * .78, x0 + w, L['y'] + LH * (len(L['lines']) - 1) + FS * .22)


def leader_from(L):
    """The leader starts at the side of the text nearest its target, level with the middle of the text block."""
    x0, y0, x1, y1 = label_box(L); tx, ty = T(L['to'])
    ym = (y0 + y1) / 2
    if tx >= x1: return (x1 + 3, ym)
    if tx <= x0: return (x0 - 3, ym)
    return ((x0 + x1) / 2, y0 - 3 if ty < y0 else y1 + 3)


def label_svg(L):
    c = L['col']; a = L['anchor']; s = leader_from(L); e = T(L['to'])
    out = [f'<g data-p="{L["id"]}">',
           f'<path class="s{c}" fill="none" stroke-width="1.3" stroke-linecap="round" d="M{pt(s)}L{pt(e)}"/>',
           f'<circle class="t{c}" cx="{f(e[0])}" cy="{f(e[1])}" r="2.3"/>']
    t = f'<text class="lb t{c}" style="font-size:{FS}px" x="{f(L["x"])}" y="{f(L["y"])}" text-anchor="{a}">{L["lines"][0]}'
    for ln in L['lines'][1:]: t += f'<tspan x="{f(L["x"])}" dy="{LH}">{ln}</tspan>'
    out += [t + '</text>', '</g>']
    return '\n'.join(out)


# ---------------------------------------------------------------- build the SVG
def build():
    o = []
    o.append(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
             f'aria-label="Schematic sectional view of the human heart, front view: four chambers, valves and the great blood vessels">')
    o.append('<defs><linearGradient id="heart-gW" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#F8DAD3"/><stop offset=".55" stop-color="#EFB9B1"/><stop offset="1" stop-color="#E29C95"/></linearGradient></defs>')

    o.append(f'<g transform="translate({TX} {TY}) scale({SC})">')
    # 1 the outer wall
    o.append(f'<g data-p="outline" class="dep"><path class="ln" style="fill:url(#heart-gW)" d="{d_of(segments(OUTLINE))}"/></g>')
    # 2 the septum
    band = septum_band(); sb = segments(band); n = len(band)
    ends = (0, 10, 11, n - 1)                       # the rounded bottom and the flat top blend into the wall: only the two sides are lined
    o.append(f'<g data-p="septum"><path style="fill:#E6A0A3" d="{d_of(sb)}"/>'
             f'<path class="s5" fill="none" stroke-width="1.7" stroke-linecap="round" d="{d_of(sb, skip=ends)}"/></g>')

    # 3-6 the chambers: soft fill, wall line with the valve opening left open, a transparent tap area
    def chamber(name, nodes, opened, col):
        sg = segments(nodes)
        fill_d, line_d = d_of(sg), d_of(sg, skip=opened)
        return (f'<g data-p="{name}" data-pick="{name}"><path class="f{col}" d="{fill_d}"/>'
                f'<path class="s{col}" fill="none" stroke-width="2.4" stroke-linejoin="round" d="{line_d}"/>'
                f'<path d="{fill_d}" fill="transparent" stroke="transparent" stroke-width="10"/></g>')
    o.append(chamber('ra', RA, RA_OPEN, 1))
    o.append(chamber('rv', RV, RV_OPEN, 1))
    o.append(chamber('la', LA, LA_OPEN, 4))
    o.append(chamber('lv', LV, LV_OPEN, 4))

    # vessels (the pulmonary artery first: its branches pass behind the superior vena cava and behind the aorta)
    pw, bw = PA_TRUNK['w'], 17
    walls = [f'<path class="s1" fill="none" stroke-width="{pw}" d="{open_d(PA_TRUNK["nodes"][1:])}"/>',
             f'<path class="s1" fill="none" stroke-width="{bw}" stroke-linecap="butt" d="{open_d(PA_RIGHT)}"/>',
             f'<path class="s1" fill="none" stroke-width="{bw}" stroke-linecap="butt" d="{open_d(PA_LEFT)}"/>']
    lumen = [f'<path fill="none" style="stroke:var(--t1)" stroke-width="{pw - 5}" d="{open_d(PA_TRUNK["nodes"])}"/>',
             f'<path fill="none" style="stroke:var(--t1)" stroke-width="{bw - 5}" stroke-linecap="butt" d="{open_d(PA_RIGHT)}"/>',
             f'<path fill="none" style="stroke:var(--t1)" stroke-width="{bw - 5}" stroke-linecap="butt" d="{open_d(PA_LEFT)}"/>']
    ends = [cut_end(PA_RIGHT[-1], PA_RIGHT[-2], bw, 1), cut_end(PA_LEFT[-1], PA_LEFT[-2], bw, 1)]
    o.append('<g data-p="pa">' + ''.join(walls + lumen + ends) + '</g>')
    g = tube(SVC['nodes'], SVC['w'], 1) + [cut_end(SVC['nodes'][-1], SVC['nodes'][-2], SVC['w'], 1)]
    o.append('<g data-p="svc">' + ''.join(g) + '</g>')
    g = tube(IVC['nodes'], IVC['w'], 1) + [cut_end(IVC['nodes'][-1], IVC['nodes'][-2], IVC['w'], 1)]
    o.append('<g data-p="ivc">' + ''.join(g) + '</g>')
    g = tube(PV1['nodes'], PV1['w'], 4) + tube(PV2['nodes'], PV2['w'], 4) + [cut_end(PV1['nodes'][-1], PV1['nodes'][-2], PV1['w'], 4),
                                                                             cut_end(PV2['nodes'][-1], PV2['nodes'][-2], PV2['w'], 4)]
    o.append('<g data-p="pv">' + ''.join(g) + '</g>')
    br_w = 9
    brw = [f'<path class="s4" fill="none" stroke-width="{br_w}" stroke-linecap="butt" d="M{pt(a)}L{pt(b)}"/>' for a, b in ARCH_BRANCHES]
    brl = [f'<path fill="none" style="stroke:var(--t4)" stroke-width="{br_w - 4}" stroke-linecap="butt" d="M{pt(a)}L{pt(b)}"/>' for a, b in ARCH_BRANCHES]
    bre = [cut_end(b, a, br_w, 4) for a, b in ARCH_BRANCHES]
    g = brw + tube(AO['nodes'], AO['w'], 4) + brl + bre + [cut_end(AO['nodes'][-1], AO['nodes'][-2], AO['w'], 4)]
    o.append('<g data-p="ao">' + ''.join(g) + '</g>')

    # valves (drawn after the vessels so the semilunar cusps sit inside the roots of the arteries)
    tv = [leaflet(TV_A, (157, 274), 9, 2.5), leaflet(TV_B, (181, 258), 9, -2.5)]
    o.append(f'<g data-p="tv"><path class="s3 f3" stroke-width="1.8" stroke-linejoin="round" d="{"".join(tv)}"/></g>')
    bv = [leaflet(MV_A, (259, 238), 9, 2.5), leaflet(MV_B, (285, 236), 9, -2.5)]
    o.append(f'<g data-p="bv"><path class="s3 f3" stroke-width="1.8" stroke-linejoin="round" d="{"".join(bv)}"/></g>')
    lx, rx = PA_TRUNK['nodes'][0][0] - (pw - 5) / 2, PA_TRUNK['nodes'][0][0] + (pw - 5) / 2
    ax, bx = AO['nodes'][0][0] - (AO['w'] - 5) / 2, AO['nodes'][0][0] + (AO['w'] - 5) / 2
    sl = [cusp((lx, 113), (lx, 128), (lx + 7.5, 113)), cusp((rx, 113), (rx, 128), (rx - 7.5, 113)),
          cusp((ax, 113), (ax, 128), (ax + 8, 113)), cusp((bx, 113), (bx, 128), (bx - 8, 113))]
    o.append(f'<g data-p="slv"><path class="s3 f3" stroke-width="1.6" stroke-linejoin="round" d="{"".join(sl)}"/></g>')

    # the blood flow, drawn in the direction it flows
    def flow(name, col, paths):
        g = [f'<g data-p="{name}">']
        for nodes in paths:
            g.append(f'<path class="flow{col}" d="{open_d(nodes)}"/>')
            g.append(arrow(nodes[-1], bez(*segments(nodes, closed=False)[-1], .8), col))
        return ''.join(g) + '</g>'
    o.append(flow('flow_d1', 1, [[(137, 54), (137, 100), (137, 150)], [(119, 334), (119, 290), (120, 238)]]))
    o.append(flow('flow_d2', 1, [[(141, 176), (145, 212), (151, 238), (162, 268), (174, 290)]]))
    o.append(flow('flow_d3', 1, [[(198, 306), (193, 262), (189.5, 210), (188.3, 150), (188.3, 104), (176, 95.5), (160, 93)],
                                 [(188.3, 104), (199, 95), (205, 92.5)]]))
    o.append(flow('flow_o1', 4, [[(316, 156), (302, 157), (286, 159)], [(316, 185), (302, 182), (286, 179)]]))
    o.append(flow('flow_o2', 4, [[(272, 146), (271.5, 178), (271.5, 212), (270, 252), (266, 280)]]))
    o.append(flow('flow_o3', 4, [[(256, 312), (240, 276), (228, 222), (222.5, 160), (221.8, 104), (226, 72), (250, 52.5), (277, 60.5), (287.5, 80), (288.6, 93)]]))

    o.append('</g>')
    for L in LABELS: o.append(label_svg(L))
    o.append('</svg>')
    return '\n'.join(o)


svg = build()


# ---------------------------------------------------------------- checks
def check():
    bad = []
    ok = lambda c, m: c or bad.append(m)
    # labels: size, inside the figure with 8 units of margin, never on top of each other
    boxes = {L['id']: label_box(L) for L in LABELS}
    for k, b in boxes.items():
        ok(b[0] >= 8 - .01 and b[2] <= W - 8 + .01 and b[1] >= 8 and b[3] <= H - 8, f'{k} is closer than 8 units to the edge: {tuple(round(v) for v in b)}')
    ks = list(boxes)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            a, b = boxes[ks[i]], boxes[ks[j]]
            ok(a[2] + 4 < b[0] or b[2] + 4 < a[0] or a[3] + 3 < b[1] or b[3] + 3 < a[1], f'{ks[i]} and {ks[j]} overlap')
    # labels and leaders never cross a vessel or the heart (the text), leaders never cross each other
    vessels = []
    for v in (SVC, IVC, PV1, PV2, AO, PA_TRUNK):
        vessels.append(([T(p) for p in sample(segments(v['nodes'][1:], closed=False))], SC * v['w'] / 2 + 2))
    for nodes, w in ((PA_RIGHT, 17), (PA_LEFT, 17)): vessels.append(([T(p) for p in sample(segments(nodes, closed=False))], SC * w / 2 + 2))
    for a, b in ARCH_BRANCHES: vessels.append(([T(a), T(b)], SC * 6.5))
    heart = [T(p) for p in sample(segments(OUTLINE))]
    def dist_seg(p, a, b):
        ab = sub(b, a); t = max(0, min(1, ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / ((ab[0] ** 2 + ab[1] ** 2) or 1)))
        q = add(a, mul(ab, t)); return math.hypot(p[0] - q[0], p[1] - q[1])
    def inside(p, poly):
        c = False
        for i in range(len(poly)):
            a, b = poly[i], poly[i - 1]
            if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]: c = not c
        return c
    for L in LABELS:
        x0, y0, x1, y1 = boxes[L['id']]
        corners = [(x, y) for x in (x0, (x0 + x1) / 2, x1) for y in (y0, (y0 + y1) / 2, y1)]
        ok(not any(inside(c, heart) for c in corners), f'{L["id"]}: the text lies on the heart')
        for pts, r in vessels:
            ok(not any(x0 - r + 3 <= p[0] <= x1 + r - 3 and y0 - r + 3 <= p[1] <= y1 + r - 3 for p in pts), f'{L["id"]}: the text touches a vessel')
        s, e = leader_from(L), T(L['to'])
        steps = [add(s, mul(sub(e, s), i / 40)) for i in range(41)]
        near_end = [q for q in steps if math.hypot(q[0] - e[0], q[1] - e[1]) > 9]       # the last 9 units may touch the part it points to
        for pts, r in vessels:
            hit = [q for q in near_end if any(math.hypot(q[0] - p[0], q[1] - p[1]) < r - 2 for p in pts)]
            ok(not hit, f'{L["id"]}: the leader crosses a vessel near {tuple(round(v) for v in hit[0])}' if hit else '')
        for M in LABELS:
            if M is L: continue
            x0m, y0m, x1m, y1m = boxes[M['id']]
            ok(not any(x0m - 2 <= q[0] <= x1m + 2 and y0m - 2 <= q[1] <= y1m + 2 for q in steps), f'{L["id"]}: the leader runs over the label {M["id"]}')
    def cross(a, b, c, d):
        o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0
    for i, L in enumerate(LABELS):
        for M in LABELS[i + 1:]:
            ok(not cross(leader_from(L), T(L['to']), leader_from(M), T(M['to'])), f'leaders of {L["id"]} and {M["id"]} cross')
    # anatomy: the left ventricle's wall is clearly thicker than the right ventricle's
    def wall(cav, at):
        q = T(at); return min(math.hypot(q[0] - p[0], q[1] - p[1]) for p in heart) / SC
    lv_wall = min(wall(LV, p) for p in [(297, 228), (300.5, 263), (296, 299), (283, 327)])
    rv_wall = min(wall(RV, p) for p in [(204, 323), (180, 311), (161, 293), (150, 273)])
    ok(lv_wall >= 1.6 * rv_wall, f'left ventricle wall ({lv_wall:.0f}) is not clearly thicker than the right ventricle wall ({rv_wall:.0f})')
    # the parts, their order and the tap targets
    names = [x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()]
    want = ['outline', 'septum', 'ra', 'rv', 'la', 'lv', 'pa', 'svc', 'ivc', 'pv', 'ao', 'tv', 'bv', 'slv',
            'flow_d1', 'flow_d2', 'flow_d3', 'flow_o1', 'flow_o2', 'flow_o3'] + [L['id'] for L in LABELS]
    ok(names == want, f'parts changed: {names}')
    ok(sorted(set(re.findall(r'data-pick="([^"]+)"', svg))) == ['la', 'lv', 'ra', 'rv'], 'the four chambers are not all tap targets')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href', svg, re.I), 'forbidden content in the SVG')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'Devanagari in the figure')
    bad = [b for b in dict.fromkeys(bad) if b]
    print(f'walls: left ventricle {lv_wall:.0f} units, right ventricle {rv_wall:.0f} units')
    if bad:
        print('\nCHECKS FAILED:'); [print('  ', b) for b in bad]
        return False
    print('all checks passed'); return True


if __name__ == '__main__':
    good = check()
    with open(os.path.join(HERE, 'fig_heart.svg'), 'w') as fh: fh.write(svg + '\n')
    print('wrote', os.path.join(HERE, 'fig_heart.svg'), f'({len(svg)} characters)')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['heart'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.heart written into', lp)
    sys.exit(0 if good else 1)
