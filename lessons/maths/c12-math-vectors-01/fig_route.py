#!/usr/bin/env python3
"""Figure `route` for c12-math-vectors-01: the drone's straight route from P to Q over a valley, the control station O (the tip
of its mast is the origin), two flags on the route for the opening bet (Riya says A, Kabir says B), and later the position
vectors drawn from O.

usage: python3 lessons/maths/c12-math-vectors-01/fig_route.py    # checks the maths and the layout, writes fig_route.svg
       python3 lessons/maths/c12-math-vectors-01/fig_route.py --state bet out.svg    # one moment of the lesson (see STATES), for a look
       (make_lesson.py reads fig_route.svg into lesson.json -> figures.route)

The real PQ is a line in space (P = (1, 2, −1), Q = (4, −1, 5), R = (3, 0, 3)). The picture is a flat scene:
no coordinate and no length is printed; only the ratio 2 : 1 along PQ is true to scale.

Parts, in the order Sir names them (all hidden at the start, except the landscape):
  sky     the landscape the story is set in: sky, sun, clouds, far hills, a field, trees (there from the start; it names nothing)
  O       the control station: a cabin with a dish and a lattice mast, the letter O beside the tip of the mast: the origin
  seg     the route from P to Q (pen stroke over a soft white trail)
  P, Q    a beacon dot and letter (P blue, Q orange)
  drone   a quadcopter hovering above P (pink), its shadow on the field
  flagA   a cloth flag at one third of PQ   } both gold; Riya says A, Kabir says B (the opening bet)
  flagB   a cloth flag at two thirds of PQ  } "which flag is R?"; R is flag B (PR : RQ = 2 : 1)
  riya    a name tag on flag A's pole: Riya's face and name   } who says which flag: hidden with the flags when the bet is
  kabir   a name tag on flag B's pole: Kabir's face and name  } answered (both smile the same way: the faces give nothing away)
  cuts    small marks at one third and two thirds
  R       beacon dot and letter (purple)
  two     teal bracket over PR with "2 parts"
  one     teal bracket over RQ with "1 part"
  arrP    blue arrow O → P with the name p (arrow over it): the position vector of P
  arrQ    orange arrow O → Q with the name q
  w2      green 2 just left of q   } shown when the examine ask is answered: 2q + 1·p
  w1      green "1·" just left of p }
  ans     purple dashed arrow O → R and, above R, the answer 3 i-cap + 3 k-cap in green on a white tag
"""
import os, re, sys, math
from fractions import Fraction as F
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K                          # the scene kit: people and trees drawn in the board's style

# ---------------- the maths
p, q = (F(1), F(2), F(-1)), (F(4), F(-1), F(5))
m, n = 2, 1
r = tuple((m * b + n * a) / (m + n) for a, b in zip(p, q))
assert r == (3, 0, 3)
assert tuple(x - y for x, y in zip(r, p)) == tuple(2 * (x - y) for x, y in zip(q, r))      # PR = 2 RQ
assert tuple((2 * a + b) / 3 for a, b in zip(p, q)) == (2, 1, 1) != r                      # flag A is the 1 : 2 point

# ---------------- the drawing
W, H, MARGIN = 400, 208, 8
Y = 100                                   # the route
XP, XQ = 58, 346
XA = XP + F(1, 3) * (XQ - XP)             # flag A, first cut
XB = XP + F(m, m + n) * (XQ - XP)         # flag B = R, second cut
assert (XA, XB) == (154, 250) and (XB - XP) == 2 * (XQ - XB) and XQ - XB < XB - XP
OX, OY = 202, 158                         # the tip of the mast: the origin O
GY = 198                                  # the ground the station stands on
DOT = 4.6
n2 = lambda v: f'{float(v):.2f}'.rstrip('0').rstrip('.')
NAVY, WHITE = K.NAVY, K.WHITE
PINK, PINK_D, GOLD = K.C[8], K.mix(K.C[8], K.NAVY, .45), K.C[7]

# approximate glyph advances of the label font (Caveat Brush) at 19 px; 15 px is 15/19 of it
ADV = {'P': 8.9, 'Q': 9.2, 'R': 9.4, 'O': 10.5, 'A': 9.6, 'B': 8.8, 'p': 8.3, 'q': 8.3, '1': 6.6, '2': 7.9, '3': 8.1,
       'ı': 4.3, 'k': 7.9, '+': 9.8, ' ': 4.0, 'a': 8.2, 'r': 6.6, 't': 6.3, 's': 6.9, 'i': 4.3, 'o': 8.0, 'n': 8.0,
       'K': 9.6, 'b': 8.4, 'y': 8.0}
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
def st(colour=NAVY, w=1.8):
    """outline attributes of a drawn thing (hex colours: the palette classes would switch a gradient fill off)"""
    return f'stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def halo(s):
    """a soft white edge round a label that lies over the hills, so it reads on any ground"""
    return s.replace('<text ', '<text paint-order="stroke" stroke="#FFFFFF" stroke-opacity=".85" stroke-width="3.4" stroke-linejoin="round" ', 1)

# ---- gradients (ids carry the figure's name)
DEFS = ('<defs>'
        '<clipPath id="route-clip"><rect x="3" y="3" width="394" height="202" rx="14"/></clipPath>'
        '<linearGradient id="route-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9E3F9"/><stop offset=".55" stop-color="#E6F3FD"/>'
        '<stop offset=".84" stop-color="#FDF4DF"/></linearGradient>'
        '<radialGradient id="route-sun"><stop offset="0" stop-color="#FFE9A3"/><stop offset=".45" stop-color="#FFE9A3" stop-opacity=".55"/>'
        '<stop offset="1" stop-color="#FFE9A3" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="route-far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9D0EA"/><stop offset="1" stop-color="#DCE9F5"/></linearGradient>'
        '<linearGradient id="route-mid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9D8B4"/><stop offset="1" stop-color="#CFEBCF"/></linearGradient>'
        '<linearGradient id="route-field" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3A6"/><stop offset="1" stop-color="#8DC97C"/></linearGradient>'
        f'<radialGradient id="route-body" cx=".36" cy=".26" r=".85"><stop offset="0" stop-color="#FBD3EC"/><stop offset=".55" stop-color="{K.MID[8]}"/>'
        f'<stop offset="1" stop-color="{PINK}"/></radialGradient>'
        '<linearGradient id="route-cloth" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F3CB55"/><stop offset=".3" stop-color="#FCEBA8"/>'
        '<stop offset=".62" stop-color="#EDBF45"/><stop offset="1" stop-color="#F8DC7E"/></linearGradient>'
        '<linearGradient id="route-wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF6E2"/><stop offset="1" stop-color="#EBD3A6"/></linearGradient>'
        '<linearGradient id="route-steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F4F6F9"/><stop offset="1" stop-color="#AEB9C9"/></linearGradient>'
        '</defs>')
STYLE = ('<style>svg .sk-bob{animation:sk-bob 1.6s ease-in-out infinite alternate}@keyframes sk-bob{from{transform:translateY(-1.6px)}to{transform:translateY(1.6px)}}'
         '@media (prefers-reduced-motion:reduce){svg .sk-bob{animation:none}}</style>')

parts = []
# ---- sky: the landscape, there from the start. Soft colours and no outlines far away; one outlined tree near the viewer
def cloud(cx, cy, w):
    return (f'<g fill="#FFFFFF" opacity=".93"><ellipse cx="{n2(cx)}" cy="{n2(cy + w * .09)}" rx="{n2(w * .5)}" ry="{n2(w * .12)}"/>'
            f'<circle cx="{n2(cx - w * .2)}" cy="{n2(cy)}" r="{n2(w * .16)}"/><circle cx="{n2(cx + w * .03)}" cy="{n2(cy - w * .07)}" r="{n2(w * .21)}"/>'
            f'<circle cx="{n2(cx + w * .25)}" cy="{n2(cy + w * .01)}" r="{n2(w * .14)}"/></g>'
            f'<ellipse cx="{n2(cx + w * .02)}" cy="{n2(cy + w * .17)}" rx="{n2(w * .36)}" ry="{n2(w * .035)}" fill="#BDD8F0" opacity=".8"/>')
def far_tree(x, y, s, c='#7DBB86'):
    return (f'<path d="M{n2(x)} {n2(y)}v{n2(-s * .5)}" fill="none" stroke="#8A7A5C" stroke-width="{n2(max(1, s * .12))}" stroke-linecap="round"/>'
            f'<ellipse cx="{n2(x)}" cy="{n2(y - s * .78)}" rx="{n2(s * .36)}" ry="{n2(s * .46)}" fill="{c}"/>'
            f'<ellipse cx="{n2(x - s * .1)}" cy="{n2(y - s * .9)}" rx="{n2(s * .16)}" ry="{n2(s * .2)}" fill="#FFFFFF" opacity=".22"/>')
def tuft(x, y): return f'M{x} {y}l-2.5 -5M{x + 2.5} {y}v-6.5M{x + 5} {y}l2.5 -5'
sky = ('<rect x="3" y="3" width="394" height="202" fill="url(#route-sky)"/>'
       '<circle cx="369" cy="29" r="25" fill="url(#route-sun)"/><circle cx="369" cy="29" r="9.5" fill="#FFD75E" stroke="#F5B93A" stroke-width="1.2"/>'
       + cloud(146, 27, 58) + cloud(318, 44, 44) + cloud(22, 84, 34)
       # far hills in a blue haze, then nearer green hills, then the field
       + '<path d="M3 152C34 128 62 124 92 141C116 154 142 150 170 139C204 126 232 124 262 138C292 152 318 150 344 136C366 125 384 130 397 140V182H3Z" fill="url(#route-far)"/>'
       + '<path d="M3 166C40 150 82 150 124 162C164 173 206 168 244 158C286 147 330 152 362 161C378 165 390 164 397 161V188H3Z" fill="url(#route-mid)"/>'
       + far_tree(24, 162, 13) + far_tree(36, 161, 10, '#8CC592') + far_tree(322, 157, 12) + far_tree(333, 158, 9, '#8CC592') + far_tree(232, 163, 8, '#8CC592')
       + '<path d="M3 177C62 170 128 174 200 172C276 170 340 168 397 175V205H3Z" fill="url(#route-field)"/>'
       + '<path d="M3 186C80 180 150 184 230 183C300 182 350 180 397 185" fill="none" stroke="#FFFFFF" stroke-opacity=".28" stroke-width="3"/>'
       + '<path d="M3 196C90 191 170 195 250 193C310 192 360 191 397 195" fill="none" stroke="#FFFFFF" stroke-opacity=".2" stroke-width="4"/>'
       + f'<path d="{tuft(96, 200)}{tuft(246, 197)}{tuft(292, 202)}{tuft(14, 201)}{tuft(326, 190)}" fill="none" stroke="#4E9F5E" stroke-width="1.5" stroke-linecap="round"/>'
       + ''.join(f'<circle cx="{x_}" cy="{y_}" r="1.5" fill="{c_}"/>' for x_, y_, c_ in ((108, 198, '#FFFFFF'), (113, 201, '#F7B5D8'), (262, 200, '#FFE58A'),
                                                                                     (268, 196, '#FFFFFF'), (305, 199, '#F7B5D8'), (28, 197, '#FFE58A'), (232, 201, '#FFFFFF')))
       + '<ellipse cx="373" cy="203" rx="17" ry="2.6" fill="#1B2A4E" opacity=".14"/>' + str(K.tree(373, 203, 40))
       + '<circle cx="345" cy="199" r="5.5" fill="#6FB56F"/><circle cx="352" cy="200" r="4.2" fill="#84C47F"/>')
parts.append(('sky', f'<g data-p="sky" data-on=""><g clip-path="url(#route-clip)">{sky}</g></g>'))

# ---- O: the control station. A cabin with a dish, and a lattice mast whose tip is the origin; the arrows start at the tip
CL, CR, CT = 160, 188, 184                 # the cabin's wall: left, right, top
def station():
    o = f'<ellipse cx="189" cy="{GY + 1}" rx="33" ry="3" fill="{NAVY}" opacity=".15"/>'
    # the cabin: wall, roof with a darker under-edge, a lit window, a door, a dish on the roof
    o += f'<rect x="{CL}" y="{CT}" width="{CR - CL}" height="{GY - CT}" fill="url(#route-wall)" {st()}/>'
    o += f'<path d="M{CL - 3.5} {CT + 1}L{(CL + CR) / 2} {CT - 9}L{CR + 3.5} {CT + 1}Z" fill="#E4826A" {st()}/>'
    o += f'<path d="M{CL - 1} {CT + .4}H{CR + 1}" fill="none" stroke="#B4533F" stroke-width="1.6" stroke-linecap="round"/>'
    o += f'<rect x="{CL + 4}" y="{CT + 3.5}" width="7.5" height="6" rx="1" fill="#FFE58A" {st(NAVY, 1.3)}/><path d="M{CL + 7.75} {CT + 3.5}v6" {st(NAVY, 1)}/>'
    o += f'<rect x="{CR - 11}" y="{CT + 4}" width="7" height="{GY - CT - 4}" rx="1" fill="{K.MID[1]}" {st(NAVY, 1.3)}/><circle cx="{CR - 5.6}" cy="{CT + 9.5}" r=".9" fill="{NAVY}"/>'
    o += (f'<path d="M166.5 {CT - 4.6}V{CT - 8.5}" {st(NAVY, 1.4)}/><ellipse cx="166" cy="{CT - 11}" rx="5.6" ry="2.5" transform="rotate(-32 166 {CT - 11})" fill="url(#route-steel)" {st(NAVY, 1.4)}/>'
          f'<path d="M166 {CT - 11}l3.4 -4.4" {st(NAVY, 1.1)}/><circle cx="169.6" cy="{CT - 15.6}" r="1.1" fill="{K.C[6]}"/>')
    # the mast: two legs that lean in, cross braces, a platform, two small drums, the antenna and its tip (the origin)
    TT = OY + 6                            # top of the lattice
    lx = lambda yy, side: OX + side * (3 + 7 * (yy - TT) / (GY - TT))
    o += f'<path d="M{n2(lx(TT, -1))} {TT}L{n2(lx(TT, 1))} {TT}L{n2(lx(GY, 1))} {GY}L{n2(lx(GY, -1))} {GY}Z" fill="url(#route-steel)" opacity=".8"/>'
    ys = [TT, TT + 8, TT + 16.5, TT + 25, GY]
    zig = ''.join(f'M{n2(lx(a, -1 if i % 2 else 1))} {n2(a)}L{n2(lx(b, 1 if i % 2 else -1))} {n2(b)}' for i, (a, b) in enumerate(zip(ys, ys[1:])))
    bars = ''.join(f'M{n2(lx(a, -1))} {n2(a)}H{n2(lx(a, 1))}' for a in ys[1:-1])
    o += f'<path d="{zig}{bars}" fill="none" stroke="{NAVY}" stroke-width="1.2" stroke-linecap="round" opacity=".85"/>'
    o += f'<path d="M{n2(lx(TT, -1))} {TT}L{n2(lx(GY, -1))} {GY}M{n2(lx(TT, 1))} {TT}L{n2(lx(GY, 1))} {GY}" fill="none" {st(NAVY, 2.2)}/>'
    o += f'<rect x="{OX - 5.5}" y="{TT - 1.6}" width="11" height="3.2" rx="1.2" fill="{K.STEEL_D}" {st(NAVY, 1.3)}/>'
    o += f'<circle cx="{OX - 6.6}" cy="{TT + 9}" r="2.7" fill="#FFFFFF" {st(NAVY, 1.2)}/><circle cx="{OX + 8}" cy="{TT + 17}" r="2.7" fill="#FFFFFF" {st(NAVY, 1.2)}/>'
    o += f'<path d="M{OX} {TT - 1.6}V{OY}" fill="none" {st(NAVY, 2)}/>'
    o += f'<path class="ln thin s6" d="M{OX - 9} {OY - 6}A11 11 0 0 1 {OX + 9} {OY - 6}M{OX - 15} {OY - 10}A18 18 0 0 1 {OX + 15} {OY - 10}"/>'
    o += f'<circle cx="{OX}" cy="{OY}" r="3.6" fill="{NAVY}"/><circle cx="{OX - 1.1}" cy="{OY - 1.2}" r="1" fill="#FFFFFF" opacity=".8"/>'
    return o
parts.append(('O', '<g data-p="O">' + station() + text('O', 'O', OX + 14, OY + 24, 'start') + text('O', 'station', CL - 8, GY - 2, 'end', 'lb sm', 15) + '</g>'))

# ---- the route: a pen stroke over a soft white trail in the air
# (two elements with the same part name: the player gives the pen stroke only to an element that is itself the part)
parts.append(('seg', f'<path data-p="seg" d="M{XP} {Y}H{XQ}" fill="none" stroke="#FFFFFF" stroke-opacity=".75" stroke-width="8" stroke-linecap="round"/>'
              f'<path data-p="seg" class="ln dr" pathLength="1" d="M{XP} {Y}H{XQ}"/>'))
def beacon(x, k):
    """a point of the route: a dot in its colour inside a soft ring of the same colour"""
    return (f'<circle class="f{k}" cx="{n2(x)}" cy="{Y}" r="9" opacity=".9"/><circle class="t{k}" cx="{n2(x)}" cy="{Y}" r="{DOT}" stroke="#FFFFFF" stroke-width="1.5"/>'
            f'<circle cx="{n2(float(x) - 1.4)}" cy="{Y - 1.5}" r="1.2" fill="#FFFFFF" opacity=".75"/>')
parts.append(('P', '<g data-p="P">' + beacon(XP, 1) + text('P', 'P', XP - 12, Y + 7, 'end', 'lb t1') + '</g>'))
parts.append(('Q', '<g data-p="Q">' + beacon(XQ, 2) + text('Q', 'Q', XQ + 12, Y + 7, 'start', 'lb t2') + '</g>'))

# ---- the drone above P: a quadcopter seen a little from the side. Two far rotors (smaller, behind), the shell with a glass canopy,
#      two near rotors, a camera on a gimbal, landing skids; its shadow lies on the field far below
DX, DY = XP, 45
def drone():
    X = lambda v: n2(DX + v); Yd = lambda v: n2(DY + v)
    o = ''
    for s_ in (-1, 1):                     # the far pair
        o += f'<path d="M{X(7 * s_)} {Yd(-5)}L{X(16 * s_)} {Yd(-10.5)}" fill="none" {st(PINK_D, 2.4)}/>'
        o += f'<ellipse cx="{X(16 * s_)}" cy="{Yd(-12.6)}" rx="9" ry="2.1" fill="#FFFFFF" fill-opacity=".7" {st(PINK_D, 1.1)}/>'
    for s_ in (-1, 1):                     # the skids
        o += f'<path d="M{X(7 * s_)} {Yd(5)}L{X(11.5 * s_)} {Yd(15)}" fill="none" {st(NAVY, 1.8)}/><path d="M{X(16.5 * s_)} {Yd(15.2)}H{X(7.5 * s_)}" fill="none" {st(NAVY, 2.4)}/>'
    for s_ in (-1, 1):                     # the near arms, outlined
        d = f'M{X(10 * s_)} {Yd(1)}L{X(26 * s_)} {Yd(-4)}'
        o += f'<path d="{d}" fill="none" {st(NAVY, 5.4)}/><path d="{d}" fill="none" {st(K.MID[8], 2.8)}/>'
    # the camera on its gimbal
    o += f'<rect x="{X(-2.2)}" y="{Yd(6)}" width="4.4" height="4" fill="{K.STEEL_D}" {st(NAVY, 1.2)}/>'
    o += f'<circle cx="{X(0)}" cy="{Yd(12.4)}" r="3.9" fill="{K.SHOE}" {st(NAVY, 1.4)}/><circle cx="{X(-.8)}" cy="{Yd(12.8)}" r="1.9" fill="#8FD0F5"/><circle cx="{X(-1.5)}" cy="{Yd(12.1)}" r=".7" fill="#FFFFFF"/>'
    # the shell, its shaded belly, the canopy and a shine
    shell = f'M{X(-15.5)} {Yd(0)}C{X(-15.5)} {Yd(-7.5)} {X(-8)} {Yd(-9.5)} {X(0)} {Yd(-9.5)}C{X(8)} {Yd(-9.5)} {X(15.5)} {Yd(-7.5)} {X(15.5)} {Yd(0)}C{X(15.5)} {Yd(5)} {X(9)} {Yd(7.2)} {X(0)} {Yd(7.2)}C{X(-9)} {Yd(7.2)} {X(-15.5)} {Yd(5)} {X(-15.5)} {Yd(0)}Z'
    o += f'<path d="{shell}" fill="url(#route-body)" {st(NAVY, 2)}/>'
    o += f'<path d="M{X(-14.2)} {Yd(2.2)}C{X(-9)} {Yd(5.2)} {X(9)} {Yd(5.2)} {X(14.2)} {Yd(2.2)}C{X(13)} {Yd(5.4)} {X(8)} {Yd(6.3)} {X(0)} {Yd(6.3)}C{X(-8)} {Yd(6.3)} {X(-13)} {Yd(5.4)} {X(-14.2)} {Yd(2.2)}Z" fill="{PINK_D}" opacity=".38"/>'
    o += f'<path d="M{X(-8)} {Yd(-8.2)}C{X(-6)} {Yd(-13.4)} {X(6)} {Yd(-13.4)} {X(8)} {Yd(-8.2)}C{X(3)} {Yd(-6.6)} {X(-3)} {Yd(-6.6)} {X(-8)} {Yd(-8.2)}Z" fill="{K.GLASS}" {st(NAVY, 1.5)}/>'
    o += f'<path d="M{X(-4.6)} {Yd(-10.2)}C{X(-3)} {Yd(-11.6)} {X(-1)} {Yd(-11.9)} {X(.6)} {Yd(-11.9)}" fill="none" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round"/>'
    o += f'<path d="M{X(-12.3)} {Yd(-2.6)}C{X(-11)} {Yd(-5.2)} {X(-8.6)} {Yd(-6)} {X(-6.4)} {Yd(-6.2)}" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round" opacity=".85"/>'
    o += f'<circle cx="{X(11)}" cy="{Yd(-1)}" r="1.4" fill="#4ADE80" stroke="{NAVY}" stroke-width=".6"/>'
    for s_ in (-1, 1):                     # the near motors and their spinning rotors
        o += f'<rect x="{X(26 * s_ - 2.8)}" y="{Yd(-9)}" width="5.6" height="7" rx="1.6" fill="{K.SLATE}" {st(NAVY, 1.3)}/>'
        o += f'<ellipse cx="{X(26 * s_)}" cy="{Yd(-10.6)}" rx="13" ry="3" fill="#FFFFFF" fill-opacity=".62" {st(PINK, 1.4)}/>'
        o += f'<path d="M{X(26 * s_ - 9)} {Yd(-10.9)}Q{X(26 * s_)} {Yd(-13)} {X(26 * s_ + 9)} {Yd(-10.9)}" fill="none" stroke="{PINK}" stroke-width="1" stroke-linecap="round" opacity=".55"/>'
        o += f'<circle cx="{X(26 * s_)}" cy="{Yd(-10.6)}" r="1.5" fill="{NAVY}"/>'
    return o
boxes.append(('drone', 'drone', DX - 40, DY - 15.5, DX + 40, DY + 18))
parts.append(('drone', f'<g data-p="drone"><ellipse cx="{DX}" cy="{GY - 6}" rx="17" ry="3" fill="{NAVY}" opacity=".13"/>'
              f'<g class="dep"><g class="sk-bob">{drone()}</g></g></g>'))

# ---- the two flags: a pole with a gold ball, a cloth that waves (light and shade in its folds), the letter on the cloth
FT, FB, FW = 54, 78, 30                    # the cloth: top, bottom, width
def flag(name, x):
    x = float(x); boxes.append((name, 'flag', x, FT - 4, x + FW, FB + 3)); X = lambda v: n2(x + v)
    cloth = f'M{X(1)} {FT}C{X(9)} {FT - 4.5} {X(19)} {FT + 4.5} {X(FW)} {FT + .5}V{FB + .5}C{X(19)} {FB + 4.5} {X(9)} {FB - 4.5} {X(1)} {FB}Z'
    fold = f'M{X(17.5)} {FT + 1.9}C{X(20)} {FT + 2.6} {X(22.5)} {FT + 2.6} {X(25)} {FT + 2}V{FB + 2}C{X(22.5)} {FB + 2.6} {X(20)} {FB + 2.6} {X(17.5)} {FB + 1.9}Z'
    return (f'<g data-p="flag{name}"><ellipse cx="{X(0)}" cy="{Y + 1}" rx="6" ry="2" fill="{NAVY}" opacity=".16"/>'
            f'<path d="M{X(0)} {Y}V{FT - 3}" fill="none" {st(NAVY, 4.4)}/><path d="M{X(0)} {Y}V{FT - 3}" fill="none" {st("#EBD3A6", 2)}/>'
            f'<g class="dep"><path d="{cloth}" fill="url(#route-cloth)" {st(GOLD, 1.8)}/><path d="{fold}" fill="{GOLD}" opacity=".16"/></g>'
            f'<circle cx="{X(0)}" cy="{FT - 5}" r="3" fill="#F5C445" {st(NAVY, 1.4)}/><circle cx="{X(-.9)}" cy="{FT - 5.9}" r=".9" fill="#FFFFFF" opacity=".85"/>'
            f'<text class="lb" x="{X(13.5)}" y="{FB - 5.5}" text-anchor="middle">{name}</text>'
            f'<rect x="{X(-16)}" y="46" width="52" height="62" fill="transparent"/></g>')
parts.append(('flagA', flag('A', XA)))
parts.append(('flagB', flag('B', XB)))
# who says which flag: a name tag tied to each pole, just under the route, with the child's face and name. Both smile the same way
TAG_T, TAG_B = 106, 134
def tag(part, name, x, **look):
    xe = float(x) - 9; w = adv(name) * 1.08; r = 8.4; bx = xe - w - 4 - r * 1.15; x0 = bx - r * 1.15 - 5      # the names are written a little wider than the table says
    boxes.append((part, 'tag', x0, TAG_T, float(x) - 3, TAG_B))
    return (f'<g data-p="{part}"><path d="M{n2(float(x) - 3.5)} {TAG_T + 9}L{n2(x)} {Y + 3}" fill="none" {st(GOLD, 1.3)}/>'
            f'<rect class="dep" x="{n2(x0)}" y="{TAG_T}" width="{n2(float(x) - 3 - x0)}" height="{TAG_B - TAG_T}" rx="{(TAG_B - TAG_T) / 2}" fill="#FFFFFF" fill-opacity=".94" {st(GOLD, 1.5)}/>'
            + str(K.bust(bx, TAG_B - 1.6, r, mood='smile', **look)) + text(part, name, xe, TAG_T + 20.5, 'end', 'lb t7') + '</g>')
parts.append(('riya', tag('riya', 'Riya', XA, hair='pony', top=8)))
parts.append(('kabir', tag('kabir', 'Kabir', XB, hair='short', top=6)))
parts.append(('cuts', f'<g data-p="cuts"><path class="ln thin" d="M{XA} {Y - 8}V{Y + 8}M{XB} {Y - 8}V{Y + 8}"/></g>'))
parts.append(('R', '<g data-p="R">' + beacon(XB, 5) + text('R', 'R', XB + 11, Y + 23, 'start', 'lb t5') + '</g>'))
BT, BB = 74, 82                            # brackets above the route, open towards it
def bracket(part, x0, x1, label):
    return (f'<g data-p="{part}"><path class="ln thin s6" d="M{x0} {BB}V{BT}H{x1}V{BB}"/>'
            + text(part, label, (x0 + x1) / 2, 66, 'middle', 'lb t6') + '</g>')
parts.append(('two', bracket('two', XP, int(XB), '2 parts')))
parts.append(('one', bracket('one', int(XB), XQ, '1 part')))
# the position vectors from O, with their names below the arrows
PL = (122, 150); QL = (284, 150)
parts.append(('arrP', f'<g data-p="arrP">{arrow(OX, OY, XP, Y, "ln s1")}' + halo(text('arrP', 'p', *PL, 'middle', 'lb t1')) + vec_over(PL[0], PL[1], 's1') + '</g>'))
parts.append(('arrQ', f'<g data-p="arrQ">{arrow(OX, OY, XQ, Y, "ln s2")}' + halo(text('arrQ', 'q', *QL, 'middle', 'lb t2')) + vec_over(QL[0], QL[1], 's2') + '</g>'))
parts.append(('w2', '<g data-p="w2">' + halo(text('w2', '2', QL[0] - adv('q') / 2 - 1, QL[1], 'end', 'lb g')) + '</g>'))
w1x = PL[0] - adv('p') / 2 - 3.4
parts.append(('w1', '<g data-p="w1">' + halo(text('w1', '1', w1x - 3.4, PL[1], 'end', 'lb g'))
              + f'<circle class="lb g" cx="{n2(w1x)}" cy="{PL[1] - 5.4}" r="1.5"/></g>'))
# ans: the arrow O → R and the value above R, on a white tag so it reads against the sky
def answer():
    run = '3ı + 3k'; x = float(XB) - adv(run) / 2; y = 40
    out = f'<rect class="dep" x="{n2(x - 8)}" y="{y - 20}" width="{n2(adv(run) + 16)}" height="27" rx="9" fill="#FFFFFF" fill-opacity=".92" stroke="{K.C[3]}" stroke-width="1.4"/>'
    for k, (c, u) in enumerate([('3', 'ı'), ('3', 'k')]):
        if k:
            x += ADV[' ']; out += text('ans', '+', x + ADV['+'] / 2, y, 'middle', 'lb g'); x += ADV['+'] + ADV[' ']
        x += ADV[c]; out += text('ans', c, x, y, 'end', 'lb g')
        xm = x + ADV[u] / 2; out += text('ans', u, xm, y, 'middle', 'lb g') + cap_over(xm, y, 'good'); x += ADV[u]
    return out
RU = math.hypot(float(XB) - OX, Y - OY)
parts.append(('ans', f'<g data-p="ans"><path d="M{OX} {OY}L{n2(float(XB) - (float(XB) - OX) / RU * 12)} {n2(Y - (Y - OY) / RU * 12)}" fill="none" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="5" stroke-linecap="round"/>'
              f'{arrow(OX, OY, float(XB), Y, "ln dash s5")}{answer()}</g>'))

ORDER = [n_ for n_, _ in parts]
# the moments of the lesson, for a look at each: python3 fig_route.py --state bet out.svg
STATES = {'start': ['sky'],
          'story': ['sky', 'drone', 'P', 'seg', 'Q', 'O'],
          'bet': ['sky', 'drone', 'P', 'seg', 'Q', 'O', 'flagA', 'flagB', 'riya', 'kabir'],
          'ratio': ['sky', 'drone', 'P', 'seg', 'Q', 'O', 'cuts', 'R', 'two', 'one'],
          'vectors': ['sky', 'drone', 'P', 'seg', 'Q', 'O', 'cuts', 'R', 'two', 'one', 'arrP', 'arrQ'],
          'weights': ['sky', 'drone', 'P', 'seg', 'Q', 'O', 'cuts', 'R', 'two', 'one', 'arrP', 'arrQ', 'w2', 'w1'],
          'answer': ['sky', 'drone', 'P', 'seg', 'Q', 'O', 'cuts', 'R', 'two', 'one', 'arrP', 'arrQ', 'w2', 'w1', 'ans']}
def picture(only=None):
    body = ''.join(s for n_, s in parts if only is None or n_ in only)
    return (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-label="A drone flies a straight route from P to Q over a valley; the control station O stands on the field, two flags mark the route, '
            'and the position vectors are drawn from O">' + DEFS + STYLE + body + '</svg>')
svg = picture()


# ---------------- checks
def check():
    bad = []; ok = lambda c, msg: None if c else bad.append(msg)
    root = ET.fromstring(svg); tagname = lambda e: e.tag.split('}')[-1]
    ok(not re.search(r'<script|foreignObject|\son\w+=|href|[ऀ-ॿ]', svg), 'forbidden content')
    ok(all(u.startswith('#route-') for u in re.findall(r'url\(([^)]*)\)', svg)), 'a url() that is not one of the figure\'s own gradients')
    ok(not re.search('[îĵ→⃗]', svg), 'a cap or arrow typed as a character')
    names = [e.get('data-p') for e in root.iter() if e.get('data-p')]
    ok([a for i, a in enumerate(names) if i == 0 or names[i - 1] != a] == ORDER, 'part order')
    ok(all(e.get('data-p') or tagname(e) in ('defs', 'style') for e in root), 'something drawn outside the parts')
    ok([e.get('data-p') for e in root.iter() if e.get('data-on') is not None] == ['sky'], 'only the landscape is there from the start')
    ok(sum(1 for e in root.iter() if 'dr' in (e.get('class') or '').split() and e.get('data-p') == 'seg' and e.get('pathLength') == '1') == 1, 'the route is a pen stroke')
    ok(not any(tagname(e) == 'text' for e in root[2].iter()), 'the landscape names nothing')
    ok(not any(e.get('data-pick') for e in root.iter()), 'the flags are not tappable: the opening is a bet, not a pick')
    sizes = [float(s_) for s_ in re.findall(r'font-size[:=]"?(\d+(?:\.\d+)?)', svg)]
    ok(all(s_ >= 15 for s_ in sizes), 'a label smaller than 15')
    for (pt, s, x0, y0, x1, y1) in boxes:
        ok(MARGIN <= x0 and x1 <= W - MARGIN and MARGIN <= y0 and y1 <= H - MARGIN, f'{s!r} ({pt}) outside the margin')
    # the arrows from O must not run through a label
    for (pt, s, x0, y0, x1, y1) in boxes:
        if pt in ('arrP', 'arrQ', 'w1', 'w2', 'R', 'O'):
            for tx, ty in ((XP, Y), (XQ, Y), (float(XB), Y)):
                xs = [at_y(tx, ty, yy) for yy in (max(min(y0, OY), Y), max(min(y1, OY), Y))]
                if y0 >= OY: continue                                    # a label below the tip of the mast: the arrows go up from the tip
                ok(max(xs) < x0 - 3 or min(xs) > x1 + 3, f'the arrow to x={n2(tx)} runs through {s!r} ({pt})')
    # labels apart from each other (the two name tags share their place with nothing that is shown with them)
    txt = [b for b in boxes if b[1] not in ('drone', 'flag', 'tag')]
    for i, a in enumerate(txt):
        for b in txt[i + 1:]:
            if a[0] == b[0] or {a[0], b[0]} in ({'arrQ', 'w2'}, {'arrP', 'w1'}): continue
            gap = max(b[2] - a[4], a[2] - b[4], b[3] - a[5], a[3] - b[5])
            ok(gap >= 2, f'{a[1]!r} ({a[0]}) and {b[1]!r} ({b[0]}) touch')
    # the name tags: clear of each other, of the flags' cloth, of the station's signal arcs and of the route
    tags = [b for b in boxes if b[1] == 'tag']
    ok(len(tags) == 2 and tags[0][4] < tags[1][2] - 4, 'the two name tags touch')
    for b in tags: ok(b[3] >= Y + 4 and b[5] <= OY - 18 - 3, f'the name tag {b[0]} touches the route or the station')
    return bad

if __name__ == '__main__':
    if '--state' in sys.argv:
        i = sys.argv.index('--state'); open(sys.argv[i + 2], 'w', encoding='utf-8').write(picture(STATES[sys.argv[i + 1]]) + '\n')
        print('wrote', sys.argv[i + 2]); sys.exit(0)
    bad = check()
    print(f'R = (2q + p)/3 = {tuple(int(x) for x in r)}; flags at x = {n2(XA)}, {n2(XB)}; parts: {" ".join(ORDER)}')
    if bad:
        print('NOT written:'); [print('  -', b) for b in bad]; sys.exit(1)
    open(os.path.join(HERE, 'fig_route.svg'), 'w', encoding='utf-8').write(svg + '\n')
    print('wrote fig_route.svg', len(svg), 'characters')
