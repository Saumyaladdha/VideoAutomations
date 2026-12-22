#!/usr/bin/env python3
"""Figure `fork` for c12-bio-molecular-basis-01: the replicating fork (after NCERT Class 12 Biology Figure 5.8), drawn as real DNA.

usage (from the project root):
  python3 lessons/biology/c12-bio-molecular-basis-01/fig_fork.py            # checks the drawing, writes fig_fork.svg
  python3 lessons/biology/c12-bio-molecular-basis-01/fig_fork.py --write    # ... and puts the SVG into lesson.json -> figures.fork
  node pipeline/tools/render_svg.js lessons/biology/c12-bio-molecular-basis-01/fig_fork.svg out.png --width 366 [--hide]
Standard library only.

Figure polish (2026-12-18): the first version was NCERT's picture with nearly all of it masked, so the board showed two bare blue
lines. This one is our own drawing of the same fork, with the same parts, the same labels in the same places and the same viewBox
(0 262 589 353), so the lesson's show / pulse items work unchanged:
  - the parental DNA at the top is a double helix (three quarters of a turn, base pairs as rungs, the far strand darker);
  - it unzips into the two template strands, drawn as shaded sugar-phosphate ribbons with their unpaired bases pointing into the fork;
  - a new strand is a crimson ribbon whose bases pair with the template's (a long purine always opposite a short pyrimidine,
    A with T and G with C: four soft base colours);
  - DNA ligase is a soft teal enzyme sitting on each break of the discontinuous strand;
  - a pale nucleoplasm panel with a few free nucleotides lies behind.
What NCERT's figure fixes is kept exactly: the left template is 5′ at the top and 3′ at its lower end, the right template 3′ at the
top and 5′ at its lower end; the left new strand is one unbroken strand that grows towards the fork; the right new strand is three
pieces, each built away from the fork. fig_fork_ncert.svg (NCERT's own picture) stays beside this script as the reference only.

Parts, in the order Sir names them:
  art    our drawing of the parental helix and the two template strands with their bases, on its panel (there from the start)
  tL     the ends of the LEFT template, blue: 5′ beside its upper end, 3′ at its lower end
  tR     the ends of the RIGHT template, blue: 3′ beside its upper end, 5′ at its lower end
  nsL    the left new strand: one unbroken crimson ribbon, drawn as a pen stroke from its lower end up towards the fork, its bases
         arriving one after another in the same order
  nsR    the right new strand: three crimson pieces with clear breaks (every base is paired; only the backbone is broken)
  tagC   "Continuous synthesis", left of the left arm
  tagD   "Discontinuous synthesis", right of the right arm
  ahL    arrowhead at the upper (fork) end of nsL
  eL     the left new strand's own ends, green: 5′ beside its lower end, 3′ beside its tip
  ahR    arrowheads at the lower end of each of the three pieces of nsR
  eR     the right new strand's own ends, green: 5′ beside the start of the first piece, 3′ beside the lower end of the last piece
  lig    a teal enzyme on each of the two breaks, "DNA ligase" and a thin pointer to each
  rOK    "Built: 5′→3′" in green, two lines under the right tag (s04)
  rR     "R says: 3′→5′" in orange (neutral until (C) is marked), two lines under the left tag (s04)
  rX     a red cross under rR, in its own free space: the claim marked wrong when the student marks (C)
Hidden until the tiles ask (s04) is answered: eL, eR, ahR. lig only in s05. Nothing that is hidden at the start shows a direction:
the right pieces fade in together (no pen stroke), and their arrowheads are a separate part.

Colour: templates blue (s1/t1), new strands crimson (s4/t4), the new strands' ends green t3 (s04 hint: "the green ends"), the two
tags purple t5, DNA ligase teal (t6), R's claim orange t2. The four base tints are soft and carry no label: they are texture.
No flow lines on the strands: moving dashes would make the continuous strand look broken, which is the very thing the student reads.
"""
import json, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
W = 589
Y0, HV = 262, 353                    # the same viewBox as the first version: 0 262 589 353
Y1 = Y0 + HV                         # 615
assert HV / W < 0.6

f1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
P = lambda p: f'{f1(p[0])} {f1(p[1])}'
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
PRIME = '′'

# ---- sizes (viewBox units; 15 px at a 400-wide figure = 22.1 units here) ----
MIN_LABEL = 15 * W / 400
FS_END, FS_TAG, FS_LIG, FS_CMP = 26, 34, 30, 29
assert min(FS_END, FS_TAG, FS_LIG, FS_CMP) >= MIN_LABEL

# ---- geometry ----
CX = 284.0                            # the axis of the parental helix (as in NCERT's picture, a little left of the middle)
AMP = 19.0                            # half the width of the double helix
DUP = 2 * AMP                         # so a daughter duplex (template + new strand) is as wide as the parental one
HTOP, PITCH = 262.0, 88.0             # the helix comes in at the top edge; one full turn is 88 units high
YC = HTOP + 0.75 * PITCH              # 328: after three quarters of a turn the strands cross for the last time and part
END_L = (57.0, 570.0)                 # the lower end of the left template, where NCERT's is
SLOT = 14.0                           # one nucleotide along a strand
S0 = 31.0                             # the first free base on an arm, this far along it from the crossing
RIB = 9.4                             # width of a backbone ribbon
BASE_W = 6.2                          # width of a base
LONG, SHORT = 17.5, 11.5              # a purine and a pyrimidine, measured from the backbone's centre line: LONG + SHORT + bond gap = DUP
BOND = DUP - LONG - SHORT - 6.0       # the hydrogen-bond gap in the middle (3 units of each base lie under its ribbon)
assert 1.5 < BOND < 5

def bez(p0, p1, p2, p3, n=260):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out

def unit(d): L = math.hypot(*d); return (d[0] / L, d[1] / L)

class Curve:
    """a sampled curve with arc length: point, tangent and normal at a distance s along it"""
    def __init__(self, pts):
        self.p = pts; self.s = [0.0]
        for a, b in zip(pts, pts[1:]): self.s.append(self.s[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        self.L = self.s[-1]
    def at(self, s):
        s = max(0.0, min(self.L, s)); i = 1
        while self.s[i] < s: i += 1
        a, b = self.p[i - 1], self.p[i]; k = (s - self.s[i - 1]) / ((self.s[i] - self.s[i - 1]) or 1)
        return (a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1])), unit((b[0] - a[0], b[1] - a[1]))
    def off(self, s, d, side):
        """the point at distance d from the curve on the fork's inner side (side = +1 for the left arm, -1 for the right)"""
        p, t = self.at(s); n = (side * t[1], -side * t[0])
        return add(p, n, d)
    def path(self, s_a, s_b, d=0.0, side=1, step=4.0):
        n = max(2, int(abs(s_b - s_a) / step) + 1)
        return [self.off(s_a + (s_b - s_a) * i / n, d, side) for i in range(n + 1)]

mirror = lambda p: (2 * CX - p[0], p[1])
# the left template leaves the last crossing along the helix's own slope there and straightens into NCERT's arm
slope_c = AMP * 2 * math.pi / PITCH                                   # |dx/dy| of a strand at a crossing (1.99)
C = (CX, YC)
t_c, t_e = unit((-slope_c, 1)), unit((-11.0, 15.0))                   # NCERT's arms run 11 across for 15 down
ARM_L = Curve(bez(C, add(C, t_c, 44), add(END_L, t_e, -120), END_L))
ARM_R = Curve([mirror(p) for p in ARM_L.p])
ARMS = {'L': (ARM_L, 1), 'R': (ARM_R, -1)}
SLOTS = [S0 + k * SLOT for k in range(int((ARM_L.L - S0 - 3) / SLOT) + 1)]      # where the bases sit along an arm
S_END = ARM_L.L

# the base sequence of each template (fixed), so that every pair is A-T or G-C
rnd = random.Random(58)
SEQ = {a: [rnd.choice('ATGC') for _ in SLOTS] for a in 'LR'}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
BASE_LEN = {'A': LONG, 'G': LONG, 'T': SHORT, 'C': SHORT}            # purines are the long ones
BASE_COL = {'A': ('#F2B93B', '#B98512'), 'T': ('#B79AE3', '#7C5BB5'), 'G': ('#63C08D', '#2E8656'), 'C': ('#5DB9DD', '#2A7FA6')}   # (fill, edge)

def base_seg(arm, k, new):
    """the line of the base in slot k of arm: the template's (from its backbone inwards) or the new strand's (from its backbone back)"""
    cv, side = ARMS[arm]; b = SEQ[arm][k]
    if not new: return b, cv.off(SLOTS[k], 0, side), cv.off(SLOTS[k], BASE_LEN[b], side)
    b = PAIR[b]; return b, cv.off(SLOTS[k], DUP, side), cv.off(SLOTS[k], DUP - BASE_LEN[b], side)

def bases(arm, ks, new, extra=''):
    """the bases of the slots ks, grouped by colour: a darker edge under a soft fill"""
    by = {}
    for k in ks:
        b, p, q = base_seg(arm, k, new); by.setdefault(b, []).append(f'M{P(p)}L{P(q)}')
    o = ''
    for b in 'ATGC':
        if b not in by: continue
        d = ''.join(by[b]); fill, edge = BASE_COL[b]
        o += f'<path d="{d}" fill="none" stroke="{edge}" stroke-width="{f1(BASE_W + 1.6)}" stroke-linecap="round"{extra}/>'
        o += f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{f1(BASE_W)}" stroke-linecap="round"{extra}/>'
    return o

def line(pts): return 'M' + 'L'.join(P(p) for p in pts)

BLUE = dict(edge='#124A7C', cls='ln s1', shine='#A9D4F5')             # the templates: the board's blue (--c1) with a darker edge and a shine
BLUE_FAR = dict(edge='#0E3A62', main='#185A93', shine=None)           # the far strand of the helix: darker, no shine
RED = dict(edge='#8C1E33', cls='ray s4', shine='#F7B3BD')             # the new strands: the board's crimson (--c4)

def ribbon(d, col, part=None, draw=False, cap='round', dep=True):
    """a backbone as a shaded tube: a dark edge, the body in the part's palette colour, a thin shine along it"""
    p = f' data-p="{part}"' if part else ''
    dr = ' dr' if draw else ''; pl = ' pathLength="1"' if draw else ''
    o = f'<path{p} class="{("dep" if dep else "") + dr}"{pl} d="{d}" fill="none" stroke="{col["edge"]}" stroke-width="{f1(RIB)}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
    if col.get('cls'): o += f'<path{p} class="{col["cls"]}{dr}"{pl} d="{d}" style="stroke-width:{f1(RIB - 2.6)};stroke-linecap:{cap}"/>'
    else: o += f'<path{p} d="{d}" fill="none" stroke="{col["main"]}" stroke-width="{f1(RIB - 2.6)}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
    if col.get('shine'): o += f'<path{p} class="{dr.strip()}"{pl} d="{d}" fill="none" stroke="{col["shine"]}" stroke-width="2" stroke-opacity=".75" stroke-linecap="{cap}" stroke-linejoin="round"/>'
    return o.replace(' class=""', '')

def text(x, y, s, size, cls='lb', anchor='middle', part=None):
    p = f' data-p="{part}"' if part else ''
    return f'<text{p} class="{cls}" x="{f1(x)}" y="{f1(y)}" text-anchor="{anchor}" style="font-size:{size}px">{s}</text>'

AH_LEN, AH_HALF = 24.0, 11.5
def arrowhead(tip, u):
    """a filled head with its point at `tip`, pointing along the unit vector u, with a darker edge like the ribbon's"""
    back = add(tip, u, -AH_LEN); n = (-u[1], u[0]); notch = add(tip, u, -AH_LEN + 4.5)
    return (f'<path class="arrow t4" style="stroke:{RED["edge"]};stroke-width:1.6;stroke-linejoin:round" '
            f'd="M{P(tip)}L{P(add(back, n, AH_HALF))}L{P(notch)}L{P(add(back, n, -AH_HALF))}Z"/>')

# ---- the parental double helix: strand A starts top left and becomes the left template, strand B top right and the right template ----
def helix():
    th = lambda y: 2 * math.pi * (y - HTOP) / PITCH
    xa = lambda y: CX - AMP * math.cos(th(y)); xb = lambda y: CX + AMP * math.cos(th(y))
    ys = lambda a, b: [a + (b - a) * i / 40 for i in range(41)]
    y_half = HTOP + PITCH / 2                                          # here the strands are at the two edges and change places front to back
    a_front, b_far = [(xa(y), y) for y in ys(HTOP, y_half)], [(xb(y), y) for y in ys(HTOP, y_half)]
    a_far, b_front = [(xa(y), y) for y in ys(y_half, YC)], [(xb(y), y) for y in ys(y_half, YC)]
    rungs = {}
    y = HTOP + 5.5
    k = 0
    while y < YC - 4:
        l, r = sorted((xa(y), xb(y)))
        l += 2.5; r -= 2.5                                             # a rung ends inside its two backbones
        if r - l > 9:                                                 # no rung where the strands cross
            b = 'ATGCGATC'[k % 8]; long_l = BASE_LEN[b] > SHORT
            m = l + (r - l) * (0.6 if long_l else 0.4)
            rungs.setdefault(b, []).append(f'M{f1(l)} {f1(y)}L{f1(m - 1.2)} {f1(y)}')
            rungs.setdefault(PAIR[b], []).append(f'M{f1(m + 1.2)} {f1(y)}L{f1(r)} {f1(y)}')
        y += 7.5; k += 1
    o = ribbon(line(b_far), BLUE_FAR, cap='butt', dep=False) + ribbon(line(a_far), BLUE_FAR, cap='butt', dep=False)
    for b in 'ATGC':
        if b in rungs:
            o += f'<path d="{"".join(rungs[b])}" fill="none" stroke="{BASE_COL[b][1]}" stroke-width="{f1(BASE_W + 1)}"/>'
            o += f'<path d="{"".join(rungs[b])}" fill="none" stroke="{BASE_COL[b][0]}" stroke-width="{f1(BASE_W - .6)}"/>'
    return o, a_front, b_front

def nucleotide(x, y, rot, b, sc=1.0):
    """a free nucleotide in the nucleoplasm: a sugar with its base and its phosphates"""
    fill, edge = BASE_COL[b]
    return (f'<g transform="translate({f1(x)} {f1(y)}) rotate({rot}) scale({sc})">'
            f'<path d="M3 0L17 0" fill="none" stroke="{edge}" stroke-width="7" stroke-linecap="round"/><path d="M3 0L17 0" fill="none" stroke="{fill}" stroke-width="5.4" stroke-linecap="round"/>'
            '<path d="M0 -6.2L5.9 -1.9L3.6 5L-3.6 5L-5.9 -1.9Z" fill="#F7E6C4" stroke="#B88A3E" stroke-width="1.4" stroke-linejoin="round"/>'
            '<circle cx="-9.5" cy="2.5" r="3.1" fill="#F6A04D" stroke="#B5651D" stroke-width="1"/><circle cx="-15" cy="5.5" r="2.6" fill="#F6A04D" stroke="#B5651D" stroke-width="1"/></g>')

# ---- the new strands ----
K_TIP = 6                              # the left new strand reaches up to this slot (its 3' end, nearest the fork)
PIECE_SLOTS = [(5, 9), (11, 15), (17, len(SLOTS) - 1)]     # the three pieces of the right new strand; slots 10 and 16 are the breaks
BREAK_SLOTS = (10, 16)
OVER = 4.5                             # a backbone runs this far past its last base
nsL_pts = ARM_L.path(S_END, SLOTS[K_TIP] - OVER, DUP, 1)    # from the lower end up towards the fork: the pen stroke goes the way the strand grows
tipL, uL = nsL_pts[-1], unit((nsL_pts[-1][0] - nsL_pts[-2][0], nsL_pts[-1][1] - nsL_pts[-2][1]))
tipL = add(tipL, uL, 6.0)              # the arrowhead's point, a little past the ribbon's end
pieces = []
for i, (ka, kb) in enumerate(PIECE_SLOTS):
    s_a = SLOTS[ka] - OVER; s_b = S_END if i == 2 else SLOTS[kb] + OVER
    pts = ARM_R.path(s_a, s_b, DUP, -1)
    u = unit((pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1]))
    pieces.append((pts, add(pts[-1], u, 6.0 if i < 2 else 2.0), u))
breaks = [ARM_R.off(SLOTS[k] + 3.0, DUP, -1) for k in BREAK_SLOTS]     # the middle of each break, between an arrowhead's point and the next piece
break_dir = [ARM_R.at(SLOTS[k])[1] for k in BREAK_SLOTS]

def build():
    o = [f'<svg viewBox="0 {Y0} {W} {HV}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Replicating fork (after NCERT Figure 5.8): the DNA helix opens into two template strands, a new strand made on each">']
    o.append('<defs>'
             '<radialGradient id="fork-bg" cx="48%" cy="46%" r="75%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#F6FAFE"/><stop offset="1" stop-color="#E3EEF9"/></radialGradient>'
             '<radialGradient id="fork-lig" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#C9F3EF"/><stop offset=".55" stop-color="#55C2BC"/><stop offset="1" stop-color="#0E8C8C"/></radialGradient>'
             '</defs>')
    # ---- art: the panel, the free nucleotides, the parental helix and the two templates with their bases ----
    a = ['<g data-p="art" data-on>']
    a.append(f'<rect x="1.5" y="{Y0 + 1.5}" width="{W - 3}" height="{HV - 3}" rx="18" fill="url(#fork-bg)" stroke="#D3E1F0" stroke-width="1.5"/>')
    a.append('<g opacity=".5">' + ''.join(nucleotide(*n) for n in [
        (60, 292, -24, 'A', .95), (150, 318, 38, 'C', .85), (200, 281, 160, 'G', .8), (30, 338, 100, 'T', .8),
        (412, 286, 20, 'T', .85), (486, 318, -40, 'G', .95), (553, 284, 200, 'A', .8), (566, 342, 75, 'C', .8), (392, 334, 130, 'A', .75)]) + '</g>')
    rung_svg, a_front, b_front = helix()
    a.append(rung_svg)
    # the left template (strand A) passes behind at the last crossing, so it is drawn first; the right one (strand B) runs over it
    for arm in 'LR': a.append(bases(arm, range(len(SLOTS)), False))
    a.append(ribbon(line(ARM_L.path(0, S_END)), BLUE))
    a.append(ribbon(line(a_front), BLUE))
    a.append(ribbon(line(b_front[:-1] + ARM_R.path(0, S_END)), BLUE))
    a.append('</g>')
    o.append(''.join(a))
    # ---- the template ends (blue). Each label is its own element, so that a pulse beats each label in place ----
    o.append(text(CX - AMP - 12, 291, '5' + PRIME, FS_END, 'lb t1', anchor='end', part='tL'))
    o.append(text(46, 582, '3' + PRIME, FS_END, 'lb t1', anchor='end', part='tL'))
    o.append(text(CX + AMP + 12, 291, '3' + PRIME, FS_END, 'lb t1', anchor='start', part='tR'))
    o.append(text(2 * CX - 46, 586, '5' + PRIME, FS_END, 'lb t1', anchor='start', part='tR'))
    # ---- the left new strand: its bases arrive from the lower end upwards while the ribbon is drawn the same way ----
    ks = list(range(K_TIP, len(SLOTS)))
    for k in ks:
        dl = 0.9 * (S_END - SLOTS[k]) / (S_END - SLOTS[K_TIP])
        o.append(f'<g data-p="nsL" class="fd" style="--dl:{dl:.2f}s">{bases("L", [k], True)}</g>')
    o.append(ribbon(line(nsL_pts), RED, part='nsL', draw=True))
    # ---- the right new strand: three pieces; every base is there, only the backbone is broken ----
    o.append('<g data-p="nsR">' + bases('R', range(PIECE_SLOTS[0][0], len(SLOTS)), True)
             + ''.join(ribbon(line(pts), RED, cap='butt' if i < 2 else 'round') for i, (pts, _, _) in enumerate(pieces)) + '</g>')
    # ---- NCERT's two tags, written large (the right one 5 units left of the first version's, clear of the panel's edge) ----
    o.append(f'<g data-p="tagC">{text(84, 384, "Continuous", FS_TAG, "lb t5")}{text(84, 420, "synthesis", FS_TAG, "lb t5")}</g>')
    o.append(f'<g data-p="tagD">{text(492, 384, "Discontinuous", FS_TAG, "lb t5")}{text(492, 420, "synthesis", FS_TAG, "lb t5")}</g>')
    # ---- the direction of growth and the strands' own ends ----
    o.append(f'<g data-p="ahL">{arrowhead(tipL, uL)}</g>')
    endL = nsL_pts[0]
    o.append(text(endL[0] + 15, 606, '5' + PRIME, FS_END, 'lb t3', 'start', part='eL'))
    ahead = add(tipL, uL, 15.0)                                         # just ahead of the arrowhead, on the strand's own line
    o.append(text(ahead[0], ahead[1] + 7, '3' + PRIME, FS_END, 'lb t3', part='eL'))
    o.append('<g data-p="ahR">' + ''.join(arrowhead(t, u) for _, t, u in pieces) + '</g>')
    startR = pieces[0][0][0]
    behind = add(startR, pieces[0][2], -19.0)                           # just before the first piece, on the strand's own line
    o.append(text(behind[0], behind[1] + 8, '5' + PRIME, FS_END, 'lb t3', part='eR'))
    endR = pieces[2][0][-1]
    o.append(text(endR[0] - 17, 606, '3' + PRIME, FS_END, 'lb t3', 'end', part='eR'))
    # ---- DNA ligase: an enzyme on each break ----
    LIG_AT = (300.0, 590.0)
    lig_from = (LIG_AT[0] + 8, LIG_AT[1] - 25)
    def pointer(to, stop=15.0):
        d = (to[0] - lig_from[0], to[1] - lig_from[1]); L = math.hypot(*d); u = (d[0] / L, d[1] / L)
        return f'M{P(lig_from)}L{P(add(to, u, -stop))}'
    blobs = ''
    for (x, y), t in zip(breaks, break_dir):
        ang = math.degrees(math.atan2(t[1], t[0]))
        blobs += (f'<g transform="translate({f1(x)} {f1(y)}) rotate({f1(ang)}) scale(.86)">'
                  '<path class="glow" d="M-15 -3C-15 -11 -7 -13.5 0 -12C8 -14 16 -10 16 -2C16 5 12 11 4 10.5C0 10 -2 12.5 -7 11.5C-13 10.5 -15 4 -15 -3Z" '
                  'fill="url(#fork-lig)" fill-opacity=".8" stroke="#0A6E6E" stroke-width="1.8" stroke-linejoin="round"/>'
                  '<path d="M-9 -6.5C-5 -9.5 2 -9.5 7 -8" fill="none" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="2" stroke-linecap="round"/></g>')
    o.append('<g data-p="lig">' + blobs
             + f'<path class="ln thin s6" style="stroke-width:2.2" d="{pointer(breaks[0])}{pointer(breaks[1])}"/>'
             + text(LIG_AT[0], LIG_AT[1], 'DNA ligase', FS_LIG, 'lb t6') + '</g>')
    # ---- the direction found (green) against the direction R claims (orange, struck out in red), under the two tags ----
    o.append(f'<g data-p="rOK">{text(510, 455, "Built:", FS_CMP, "lb t3")}{text(510, 489, "5" + PRIME + "→3" + PRIME, FS_CMP, "lb t3")}</g>')
    o.append(f'<g data-p="rR">{text(68, 455, "R says:", FS_CMP, "lb t2")}{text(68, 489, "3" + PRIME + "→5" + PRIME, FS_CMP, "lb t2")}</g>')
    # the claim marked wrong: a red cross in its own free space under the claim (nothing is drawn over the label itself)
    o.append('<path data-p="rX" class="ray dr" pathLength="1" style="stroke-width:4" d="M59 507L77 525M77 507L59 525"/>')
    o.append('</svg>')
    svg = ''.join(o)

    # ---- checks: the science and what the lesson promises about this figure ----
    # 1. the strand that starts top left (5') is the left template: three quarters of a turn brings it back to the left of the axis
    assert a_front[0][0] < CX and ARM_L.p[-1][0] < CX and abs(a_front[0][0] - (CX - AMP)) < 1e-6
    # 2. antiparallel: the left template is 5' (top) -> 3' (lower end), so its new strand is 5' at the lower end and 3' at the fork;
    #    the pen stroke of nsL runs from the lower end towards the fork (upwards), each right piece runs away from the fork (downwards)
    assert nsL_pts[0][1] > nsL_pts[-1][1] and uL[1] < 0
    assert all(pts[0][1] < pts[-1][1] and u[1] > 0 for pts, _, u in pieces)
    # 3. one unbroken strand on the left, exactly three pieces on the right, two breaks, every base of a new strand paired A-T or G-C
    assert len(pieces) == 3 and len(breaks) == 2 and svg.count('data-p="nsL" class="dep dr"') == 1
    for arm in 'LR':
        for k in range(len(SLOTS)):
            b, _, _ = base_seg(arm, k, False); c, _, _ = base_seg(arm, k, True)
            assert {b, c} in ({'A', 'T'}, {'G', 'C'}) and BASE_LEN[b] != BASE_LEN[c]
    # 4. the two new strands, and the new strands and the far template's bases, stay clear of each other inside the fork
    for p in nsL_pts[-6:] + [tipL]:
        for q in pieces[0][0]: assert math.hypot(p[0] - q[0], p[1] - q[1]) > 2.6 * RIB, 'the new strands touch near the fork'
        for k in range(len(SLOTS)):
            _, _, q = base_seg('R', k, False); assert math.hypot(p[0] - q[0], p[1] - q[1]) > 1.6 * RIB, 'the left tip touches a base of the right template'
    for q in pieces[0][0][:4]:
        for k in range(len(SLOTS)):
            _, _, p = base_seg('L', k, False); assert math.hypot(p[0] - q[0], p[1] - q[1]) > 1.6 * RIB, 'the first piece touches a base of the left template'
    # 5. everything inside the viewBox
    for x, y in ARM_L.p + ARM_R.p + nsL_pts + [p for pts, _, _ in pieces for p in pts] + [t for _, t, _ in pieces]:
        assert 8 <= x <= W - 8 and Y0 + 3 <= y <= Y1 - 6, (x, y)
    for w in ('Okazaki', 'leading', 'lagging', 'primer', 'helicase'): assert w.lower() not in svg.lower(), w
    labels = re.findall(r'<text[^>]*>([^<]+)</text>', svg)
    assert all("'" not in t and '’' not in t for t in labels) and sum(t.count(PRIME) for t in labels) == 12, labels
    assert not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|<image|href\s*=\s*["\']https?:', svg, re.I)
    assert re.findall(r'data-p="([^"]+)"[^>]*data-on', svg) == ['art']
    order = list(dict.fromkeys(re.findall(r'data-p="([^"]+)"', svg)))
    assert set(order) == {'art', 'tL', 'tR', 'nsL', 'nsR', 'tagC', 'tagD', 'ahL', 'eL', 'ahR', 'eR', 'lig', 'rOK', 'rR', 'rX'}, order
    return svg

if __name__ == '__main__':
    svg = build()
    out = os.path.join(HERE, 'fig_fork.svg'); open(out, 'w').write(svg)
    order = list(dict.fromkeys(re.findall(r'data-p="([^"]+)"', svg)))
    print('wrote', os.path.relpath(out, ROOT), f'({len(svg) // 1024} KB) · viewBox 0 {Y0} {W} {HV} · height/width {HV / W:.3f} · smallest label {min(FS_END, FS_TAG, FS_LIG, FS_CMP)} (floor {MIN_LABEL:.1f})')
    print('parts:', ' '.join(order))
    print('arm length', round(ARM_L.L, 1), '· slots', len(SLOTS), '· left tip', tuple(round(v, 1) for v in tipL), '· first piece starts', tuple(round(v, 1) for v in pieces[0][0][0]),
          '· breaks at', [tuple(round(v, 1) for v in g) for g in breaks])
    if '--write' in sys.argv:
        lp = os.path.join(HERE, 'lesson.json')
        if not os.path.exists(lp): sys.exit('no lesson.json yet: the writer adds the figure when it exists')
        L = json.load(open(lp)); L.setdefault('figures', {})['fork'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.fork written into lesson.json')
