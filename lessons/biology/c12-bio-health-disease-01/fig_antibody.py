#!/usr/bin/env python3
"""Figure `antibody` for c12-bio-health-disease-01: the question's own drawing, redrawn from the teachers' bank
(data/sme-cbq/pages/biology/p022.png). viewBox "0 0 400 240" = page pixels minus (250, 630).
Colour pass: the same geometry in the lesson's palette (figure-guide.md, "Colour"), the same colours as fig_ncert74.py:
heavy chain colour 1 (blue), light chain colour 5 (purple), antigen-binding site colour 3 (green); bars, ticks, pointers and letters navy.
The chains keep their printed widths and lengths, so long vs short still decides the ask; no colour is explained before it.

usage: python3 lessons/biology/c12-bio-health-disease-01/fig_antibody.py            # checks the drawing, writes fig_antibody.svg
       python3 lessons/biology/c12-bio-health-disease-01/fig_antibody.py --write    # ... and puts the SVG into lesson.json → figures.antibody

Every coordinate below was measured on the page image (dark runs of each pixel row), so the redrawn Y sits on the printed one:
the Y is symmetric about x = 204.5; a long chain is 7 px wide and #222222, a short chain 6.4 px wide and #666666.

Parts, in the order Sir uses them (all of the first ten are there from the first frame, data-on):
  heavyL, heavyR   the two long dark chains (arm + stem)
  lightL, lightR   the two short grey chains outside the arms
  tickL, tickR     the short thin bar at the lower end of each grey chain
  bars             the two thin cross-bars joining the stems
  pP, pQ, pR       each pointer line with its letter. P ends on the stem of the right long chain, Q on the right grey chain,
                   R in the open gap beyond the tip of the left arm: it touches neither chain (that is why R is a "region")
Hidden until the answers:
  nL               yellow outline on both short chains + the label "Light chain" under the letter Q
  nH               yellow outline on both long chains + the label "Heavy chain" to the right of the letter P
  nS               a yellow ring at the tip of the left arm + the label "Antigen-binding site" to the right of the letter R
Tap targets for the pick ask (transparent, drawn last so they are on top; none of them is a data-p part):
  data-pick="site"   a circle of radius 22 just beyond the two tips of each arm (+ the letter R and its pointer)
  data-pick="heavy"  each arm from the midline between the two chains inwards, and all around the stems (+ the letter P and its pointer)
  data-pick="light"  each arm from that midline about 30 units outwards (+ the letter Q and its pointer)
  The two chain targets end on the "tip line" through the two tips of an arm and lie over the site circle, so a tap on the body of a chain
  is never read as "site"; a tap on a letter gives the answer that letter stands for.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 240
AX = 204.5                                   # the Y's axis of symmetry on the page
NAVY = '#1B2A4E'                              # structure: bars, ticks, pointers, letters (the player's --navy)
WH, WL = 9.0, 8.0                            # widths of a long and of a short chain (printed 7 and 6.4; a little wider so the tube shading shows)
# ---- measured on the page (left half; the right half is the mirror image about AX)
H_TIP, H_BEND, H_FOOT = (129.0, 44.0), (195.5, 131.0), (195.5, 229.3)     # long chain: tip of the arm, the bend, the foot of the stem
L_TIP, L_END = (109.5, 56.0), (169.4, 115.9)                               # short chain: outer tip, lower end (cut by the tick)
TICK = ((165.0, 119.6), (176.0, 111.6))
BARS_Y, BAR_W = (141.3, 150.8), 2.5
# pointers: (far end near the letter, end on the drawing), letter centre x and baseline y
P_LINE, P_LET = ((268.5, 195.5), (216.5, 190.6)), (278.5, 200.2)
Q_LINE, Q_LET = ((322.0, 93.6), (282.5, 76.0)), (333.0, 102.6)
R_LINE, R_LET = ((82.0, 21.3), (117.0, 45.0)), (73.5, 19.8)
LETTER = 15                                   # px: the page's letters are bold sans with a cap height of 10.5 px

mir = lambda p: (2 * AX - p[0], p[1])
f1 = lambda x: f'{x:.1f}'
P = lambda p: f'{f1(p[0])} {f1(p[1])}'
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return (dx / L, dy / L)
perp = lambda d: (d[1], -d[0])               # 90° turn; for a direction going down-right this points up-right
def meet(p, d, q, e):
    den = d[0] * e[1] - d[1] * e[0]; t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den; return add(p, d, t)
def seg_dist(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]; t = max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy)))
    return math.hypot(p[0] - a[0] - t * vx, p[1] - a[1] - t * vy)
def poly_dist(p, pts): return min(seg_dist(p, pts[k], pts[k + 1]) for k in range(len(pts) - 1))
def inside(p, poly):
    x, y = p; c = False
    for k in range(len(poly)):
        (x1, y1), (x2, y2) = poly[k], poly[(k + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

HEAVY_L = [H_TIP, H_BEND, H_FOOT]; HEAVY_R = [mir(p) for p in HEAVY_L]
LIGHT_L = [L_TIP, L_END]; LIGHT_R = [mir(p) for p in LIGHT_L]
uh, ul = unit(H_TIP, H_BEND), unit(L_TIP, L_END)          # directions of the arm of a long chain and of a short chain (down, towards the stem)

# ---------- yellow outlines (class hi): the chain's centre line widened by `m` on each side, round ends
def capsule(pts, r, cls):
    """outline of a polyline (2 or 3 points) at distance r, with round ends"""
    left, right = [], []
    for k in range(len(pts) - 1):
        d = unit(pts[k], pts[k + 1]); n = perp(d)
        left.append((add(pts[k], n, r), d)); right.append((add(pts[k], n, -r), d))
    L = [left[0][0]] + [meet(left[k][0], left[k][1], left[k + 1][0], left[k + 1][1]) for k in range(len(left) - 1)] + [add(pts[-1], perp(unit(pts[-2], pts[-1])), r)]
    R = [right[0][0]] + [meet(right[k][0], right[k][1], right[k + 1][0], right[k + 1][1]) for k in range(len(right) - 1)] + [add(pts[-1], perp(unit(pts[-2], pts[-1])), -r)]
    d = 'M' + 'L'.join(P(p) for p in L) + f'A{f1(r)} {f1(r)} 0 0 1 {P(R[-1])}' + ''.join('L' + P(p) for p in reversed(R[:-1])) + f'A{f1(r)} {f1(r)} 0 0 1 {P(L[0])}Z'
    return f'<path class="{cls}" style="stroke-width:1.6;fill-opacity:.9" d="{d}"/>'
HI_H, HI_L = WH / 2 + 4.0, WL / 2 + 4.0

# ---------- labels (hidden parts)
LB_SITE = dict(x=98.0, y=21.6, anchor='start', t='Antigen-binding site')
LB_HEAVY = dict(x=298.0, y=200.4, anchor='start', t='Heavy chain')
LB_LIGHT = dict(x=392.0, y=126.0, anchor='end', t='Light chain')
LABEL_PX, LABEL_W = 19, {'Antigen-binding site': 138.7, 'Heavy chain': 81.8, 'Light chain': 73.8}     # class lb; widths measured in the browser (Caveat Brush 19 px)
label = lambda L, c: f'<text class="lb {c}" x="{f1(L["x"])}" y="{f1(L["y"])}"' + (f' text-anchor="{L["anchor"]}"' if L['anchor'] != 'start' else '') + f'>{L["t"]}</text>'

# ---------- the site ring: around the open gap beyond the two tips of the left arm, where pointer R ends
TIPH = add(H_TIP, uh, -WH / 2); TIPL = add(L_TIP, ul, -WL / 2)       # the outermost point of each chain's round end
tl = unit(TIPL, TIPH)                                                 # the "tip line" through both, from the short chain to the long one
out_n = (-tl[1], tl[0]) if (-tl[1]) < 0 else (tl[1], -tl[0])          # its normal pointing away from the arm (up and to the left)
if out_n[1] > 0: out_n = (-out_n[0], -out_n[1])
MIDTOP = ((TIPH[0] + TIPL[0]) / 2, (TIPH[1] + TIPL[1]) / 2)           # where the midline between the two chains meets the tip line
near = add(L_END, perp(ul), 1.0)                                      # the point of the long chain's centre line nearest to the short chain's lower end
near = meet(L_END, perp(ul), H_TIP, uh)
MIDBOT = ((L_END[0] + near[0]) / 2, (L_END[1] + near[1]) / 2)         # the midline's lower end
RING_C, RING_R = add(MIDTOP, out_n, 1.0), 15.5

# ---------- tap targets
SITE_C, SITE_R = add(MIDTOP, out_n, 10.0), 22.0
E = add(L_END, ul, 7.0)                                               # a little past the lower end of the short chain
A2 = add(TIPL, tl, -26.0)                                             # tip line, 26 beyond the short chain's tip
d_out = abs((A2[0] - L_TIP[0]) * perp(ul)[0] + (A2[1] - L_TIP[1]) * perp(ul)[1])
A3 = add(E, perp(ul), -d_out)
LIGHT_HIT_L = [MIDTOP, A2, A3, E, MIDBOT]
B1 = add(TIPH, tl, 24.0)                                              # tip line, 24 beyond the long chain's tip, inside the V
VN = meet(B1, uh, (AX + 1.0, 0.0), (0.0, 1.0))                        # that edge runs parallel to the arm down to the axis
STEM_X = 170.0
HEAVY_HIT_L = [MIDTOP, B1, VN, (AX + 1.0, H), (STEM_X, H), (STEM_X, meet(E, perp(ul), (STEM_X, 0.0), (0.0, 1.0))[1]), E, MIDBOT]
LIGHT_HIT_R = [mir(p) for p in LIGHT_HIT_L]; HEAVY_HIT_R = [mir(p) for p in HEAVY_HIT_L]
SITE_C_R = mir(SITE_C)
LET_BOX = 16.0                                                        # half-size of the tap square around a letter
def letter_box(let): return (let[0] - LET_BOX, max(1.0, let[1] - 5.2 - LET_BOX), let[0] + LET_BOX, min(H - 1.0, let[1] - 5.2 + LET_BOX))

def pick_at(p):
    """which answer a tap at p gives: the targets in drawing order, the last one drawn wins"""
    got = None
    def in_box(b): return b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]
    if math.dist(p, SITE_C) <= SITE_R or math.dist(p, SITE_C_R) <= SITE_R or in_box(letter_box(R_LET)) or seg_dist(p, *R_LINE) <= 7: got = 'site'
    if inside(p, HEAVY_HIT_L) or inside(p, HEAVY_HIT_R) or in_box(letter_box(P_LET)) or seg_dist(p, *P_LINE) <= 7: got = 'heavy'
    if inside(p, LIGHT_HIT_L) or inside(p, LIGHT_HIT_R) or in_box(letter_box(Q_LET)) or seg_dist(p, *Q_LINE) <= 7: got = 'light'
    return got

# ---------- the SVG
poly = lambda pts: 'M' + 'L'.join(P(p) for p in pts) + 'Z'
line = lambda a, b: f'M{P(a)}L{P(b)}'
# figure polish: each chain is a rounded tube, not a flat line: a darker edge, the chain's colour inside it, and a band of light
# along the upper-left side (the light comes from the top left in every figure of the lesson). The centre lines are the printed ones.
EDGE = {'s1': '#15507F', 's5': '#553189'}            # the darker edge of a blue and of a purple tube
LIGHT = {'s1': '#9CCBEF', 's5': '#CDB8EE'}           # the band of light on it
def up(d):
    n = perp(d); return (-n[0], -n[1]) if (n[1] > 0 or (n[1] == 0 and n[0] > 0)) else n
def shifted(pts, off):
    """the centre line moved by off towards the upper-left side of the chain"""
    segs = [(unit(pts[k], pts[k + 1])) for k in range(len(pts) - 1)]
    q = [add(pts[0], up(segs[0]), off)]
    for k in range(1, len(pts) - 1):
        q.append(meet(add(pts[k], up(segs[k - 1]), off), segs[k - 1], add(pts[k], up(segs[k]), off), segs[k]))
    q.append(add(pts[-1], up(segs[-1]), off))
    return q
def tube(pts, w, cls, cap):
    d = 'M' + 'L'.join(P(p) for p in pts); hi = 'M' + 'L'.join(P(p) for p in shifted(pts, w * .17))
    ends = f'stroke-linecap="{cap}" stroke-linejoin="round"'
    out = (f'<path d="{d}" fill="none" stroke="{EDGE[cls]}" stroke-width="{f1(w)}" {ends}/>'
           f'<path class="{cls}" d="{d}" fill="none" stroke-width="{f1(w - 2.0)}" {ends}/>')
    if cap == 'butt':                        # a short chain: round outer tip, flat lower end (it stops on the tick, as printed)
        out += (f'<circle cx="{f1(pts[0][0])}" cy="{f1(pts[0][1])}" r="{f1(w / 2)}" fill="{EDGE[cls]}"/>'
                f'<circle class="t{cls[1]}" cx="{f1(pts[0][0])}" cy="{f1(pts[0][1])}" r="{f1(w / 2 - 1.0)}"/>')
    out += (f'<path d="{hi}" fill="none" stroke="{LIGHT[cls]}" stroke-opacity=".85" stroke-width="{f1(w * .26)}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{hi}" fill="none" stroke="#ffffff" stroke-opacity=".7" stroke-width="{f1(w * .09)}" stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<g class="dep">{out}</g>'
chain_h = lambda pts: tube(pts, WH, 's1', 'round')
chain_l = lambda pts: tube(pts, WL, 's5', 'butt')
thin = lambda a, b, w: f'<path d="{line(a, b)}" fill="none" stroke="{NAVY}" stroke-width="{w}" stroke-linecap="butt"/>'
letter = lambda ch, at: (f'<text x="{f1(at[0])}" y="{f1(at[1])}" text-anchor="middle" font-family="Outfit, Arial, Helvetica, sans-serif" '
                         f'font-weight="700" font-size="{LETTER}" fill="{NAVY}">{ch}</text>')
def pointer(name, ln, ch, at): return f'<g data-p="{name}" data-on>{thin(ln[0], ln[1], "1.5")}{letter(ch, at)}</g>'
def box_rect(b): return f'<rect x="{f1(b[0])}" y="{f1(b[1])}" width="{f1(b[2] - b[0])}" height="{f1(b[3] - b[1])}" fill="transparent"/>'
wide = lambda ln: f'<path d="{line(*ln)}" fill="none" stroke="transparent" stroke-width="14"/>'

parts = []
# the yellow outlines first, so that the chains are drawn over them
parts.append(f'<g data-p="nL">{capsule(LIGHT_L, HI_L, "s5 f5")}{capsule(LIGHT_R, HI_L, "s5 f5")}{label(LB_LIGHT, "t5")}</g>')
parts.append(f'<g data-p="nH">{capsule(HEAVY_L, HI_H, "s1 f1")}{capsule(HEAVY_R, HI_H, "s1 f1")}{label(LB_HEAVY, "t1")}</g>')
# the drawing
parts.append(f'<g data-p="bars" data-on>' + ''.join(thin((AX - 6.5, y), (AX + 6.5, y), f1(BAR_W)) for y in BARS_Y) + '</g>')
parts.append(f'<g data-p="lightL" data-on>{chain_l(LIGHT_L)}</g>')
parts.append(f'<g data-p="lightR" data-on>{chain_l(LIGHT_R)}</g>')
parts.append(f'<g data-p="heavyL" data-on>{chain_h(HEAVY_L)}</g>')
parts.append(f'<g data-p="heavyR" data-on>{chain_h(HEAVY_R)}</g>')
parts.append(f'<g data-p="tickL" data-on>{thin(TICK[0], TICK[1], "1.8")}</g>')
parts.append(f'<g data-p="tickR" data-on>{thin(mir(TICK[0]), mir(TICK[1]), "1.8")}</g>')
parts.append(pointer('pP', P_LINE, 'P', P_LET))
parts.append(pointer('pQ', Q_LINE, 'Q', Q_LET))
parts.append(pointer('pR', R_LINE, 'R', R_LET))
# the site ring is drawn over the chains: a ring only (no fill), so the two tips and the end of pointer R stay as printed inside it
parts.append(f'<g data-p="nS"><circle class="s3 glow" style="fill:none;stroke-width:2.8" cx="{f1(RING_C[0])}" cy="{f1(RING_C[1])}" r="{f1(RING_R)}"/>{label(LB_SITE, "t3")}</g>')
# tap targets, on top of everything: site first, then heavy, then light (a later one covers an earlier one)
parts.append(f'<g data-pick="site"><circle cx="{f1(SITE_C[0])}" cy="{f1(SITE_C[1])}" r="{f1(SITE_R)}" fill="transparent"/>'
             f'<circle cx="{f1(SITE_C_R[0])}" cy="{f1(SITE_C_R[1])}" r="{f1(SITE_R)}" fill="transparent"/>{wide(R_LINE)}{box_rect(letter_box(R_LET))}</g>')
parts.append(f'<g data-pick="heavy"><path d="{poly(HEAVY_HIT_L)}" fill="transparent"/><path d="{poly(HEAVY_HIT_R)}" fill="transparent"/>{wide(P_LINE)}{box_rect(letter_box(P_LET))}</g>')
parts.append(f'<g data-pick="light"><path d="{poly(LIGHT_HIT_L)}" fill="transparent"/><path d="{poly(LIGHT_HIT_R)}" fill="transparent"/>{wide(Q_LINE)}{box_rect(letter_box(Q_LET))}</g>')

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="A Y-shaped molecule drawn with two long blue chains and two short purple chains; pointers P, Q and R">' + ''.join(parts) + '</svg>')

# ---------- checks
def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    # 1. the drawing is symmetric about the axis and inside the figure
    for a, b in zip(HEAVY_L + LIGHT_L, HEAVY_R + LIGHT_R): ok(abs(a[0] + b[0] - 2 * AX) < 1e-9 and a[1] == b[1], 'the right half is not the mirror image of the left half')
    for p in HEAVY_L + HEAVY_R + LIGHT_L + LIGHT_R: ok(4 <= p[0] <= W - 4 and 4 <= p[1] <= H - 4, f'point {p} is outside the figure')
    # 2. where each pointer ends
    pe, qe, re_ = P_LINE[1], Q_LINE[1], R_LINE[1]
    dP = seg_dist(pe, HEAVY_R[1], HEAVY_R[2]); ok(dP <= WH / 2 and H_BEND[1] + 20 < pe[1] < H_FOOT[1], f'pointer P does not end on the stem of the right long chain ({dP:.1f} from its centre line)')
    ok(poly_dist(pe, LIGHT_R) > 40 and poly_dist(pe, LIGHT_L) > 40, 'pointer P is too near a short chain')
    dQ = poly_dist(qe, LIGHT_R); ok(dQ <= WL / 2, f'pointer Q does not end on the right short chain ({dQ:.1f} from its centre line)')
    ok(poly_dist(qe, HEAVY_R) - WH / 2 > 8, 'pointer Q ends too near the long chain')
    gH, gL = poly_dist(re_, HEAVY_L) - WH / 2, poly_dist(re_, LIGHT_L) - WL / 2
    ok(gH >= 5 and gL >= 5, f'pointer R must touch neither chain: gap to the long chain {gH:.1f}, to the short chain {gL:.1f}')
    beyond = (re_[0] - MIDTOP[0]) * out_n[0] + (re_[1] - MIDTOP[1]) * out_n[1]
    ok(beyond > 0, 'pointer R must end beyond the tips of the left arm, in the open gap')
    ok(math.dist(re_, RING_C) < RING_R - 4, 'the site ring is not around the end of pointer R')
    print(f'pointer P ends {dP:.1f} px from the centre line of the right stem (half width {WH / 2}); pointer Q ends {dQ:.1f} px from the centre line of the right short chain (half width {WL / 2})')
    print(f'pointer R ends {beyond:.1f} px beyond the tip line of the left arm: {gH:.1f} px clear of the long chain, {gL:.1f} px clear of the short chain')
    # 3. tap targets: every point of a chain gives that chain's answer, also 6 px to either side of it; the gap beyond the tips gives "site"
    def along(pts, step=1.0):
        out = []
        for k in range(len(pts) - 1):
            n = int(math.dist(pts[k], pts[k + 1]) / step)
            for j in range(n + 1): out.append(((pts[k][0] + (pts[k + 1][0] - pts[k][0]) * j / n, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * j / n), perp(unit(pts[k], pts[k + 1]))))
        return out
    for want, chains in (('heavy', (HEAVY_L, HEAVY_R)), ('light', (LIGHT_L, LIGHT_R))):
        for pts in chains:
            for c, n in along(pts):
                for off in (-5.0, -2.5, 0.0, 2.5, 5.0):
                    q = add(c, n, off); got = pick_at(q)
                    if got != want: ok(False, f'a tap at ({q[0]:.1f}, {q[1]:.1f}) on a {want} chain is read as {got}'); break
    for c in (SITE_C, SITE_C_R, R_LINE[1], mir(R_LINE[1]), add(MIDTOP, out_n, 4.0)): ok(pick_at(c) == 'site', f'a tap at ({c[0]:.1f}, {c[1]:.1f}) beyond the tips is read as {pick_at(c)}')
    for let, want in ((P_LET, 'heavy'), (Q_LET, 'light'), (R_LET, 'site')): ok(pick_at((let[0], let[1] - 5)) == want, f'a tap on the letter at {let} is not read as {want}')
    ok(pick_at((30.0, 200.0)) is None and pick_at((370.0, 30.0)) is None, 'empty corners must not be tap targets')
    # how wide is each target where it is narrowest (in px of a 330 px wide figure)
    wl_top, wl_bot = math.dist(MIDTOP, A2), d_out + seg_dist(MIDBOT, *LIGHT_L)
    wh_top = math.dist(MIDTOP, B1); k = 330 / W
    print(f'light target: {wl_top:.0f} to {wl_bot:.0f} units wide ({wl_top * k:.0f} to {wl_bot * k:.0f} px on a 330 px figure); heavy target: {wh_top:.0f} units at the tip, {2 * (AX - STEM_X):.0f} around the stems; '
          f'site target: circle r = {SITE_R:.0f}, {SITE_R + 10:.0f} units deep beyond the tip line')
    ok(wl_bot * k >= 24 and wh_top * k >= 24, 'a chain target is narrower than 24 px on a small phone')
    # 4. labels: 19 px (at least 15), 8 px inside the figure, on no line of the drawing
    drawn = [HEAVY_L, HEAVY_R, LIGHT_L, LIGHT_R, list(P_LINE), list(Q_LINE), list(R_LINE), list(TICK), [mir(TICK[0]), mir(TICK[1])]]
    for L in (LB_SITE, LB_HEAVY, LB_LIGHT):
        w = LABEL_W[L['t']]; x0 = L['x'] - w if L['anchor'] == 'end' else L['x']; box = (x0, L['y'] - 13.4, x0 + w, L['y'] + 4.6)
        ok(box[0] >= 8 and box[2] <= W - 8 and box[1] >= 8 and box[3] <= H - 8, f'label "{L["t"]}" is closer than 8 px to the edge: {box}')
        for pts in drawn:
            for c, _ in along(pts, 0.5): ok(not (box[0] - 2 <= c[0] <= box[2] + 2 and box[1] - 2 <= c[1] <= box[3] + 2), f'label "{L["t"]}" lies on a line of the drawing')
    bad[:] = list(dict.fromkeys(bad))
    # 5. nothing that gives an answer away is visible at the start; no forbidden content
    start = re.sub(r'<g data-p="n[LHS]">.*?</g>', '', svg)
    ok(not re.search(r'chain|site|heavy|light|antigen', re.sub(r'(aria-label|data-pick|data-p)="[^"]*"', '', start), re.I), 'a name is visible before it is shown')
    ok(not re.search(r'chain|site|heavy|light|antigen|antibody', re.search(r'aria-label="([^"]*)"', svg).group(1).replace('long blue chains', '').replace('short purple chains', ''), re.I), 'the aria-label gives a name away')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href', svg, re.I), 'forbidden content in the SVG')
    names = [x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()]
    ok(sorted(names) == sorted(['nL', 'nH', 'nS', 'bars', 'lightL', 'lightR', 'heavyL', 'heavyR', 'tickL', 'tickR', 'pP', 'pQ', 'pR']), f'part names changed: {names}')
    ok(sorted(set(re.findall(r'data-pick="([^"]+)"', svg))) == ['heavy', 'light', 'site'], 'the three tap targets are not all there')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all checks passed')

if __name__ == '__main__':
    check()
    with open(os.path.join(HERE, 'fig_antibody.svg'), 'w') as f: f.write(svg + '\n')
    print('wrote', os.path.join(HERE, 'fig_antibody.svg'), f'({len(svg)} characters)')
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['antibody'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.antibody written into', lp)
