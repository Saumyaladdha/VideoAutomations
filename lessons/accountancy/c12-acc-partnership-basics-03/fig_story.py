#!/usr/bin/env python3
"""PARTLY SUPERSEDED (21 Dec 2026, rules version 2): `firm`, `charge` and `ladder` now come from fig_plain.py (no people, house or money bag; nothing drawn over anything). Do not run this file with --write: it would put the old drawings back. `timeline` and `split` in lesson.json are plain versions of the ones below.

Figures for c12-acc-partnership-basics-03 (visual rework, pipeline/rules/visual-first.md).

  firm      the situation, drawn part by part in the opening (pinned in section "read"): the firm GreenLeaf Organics and
            the three partners, then Aarav's loan of Rs 1,00,000 (the opening guess is asked on these parts only); the
            capital bars (6 : 4 : 2 lakh, to scale) and the profit of Rs 3,23,000 appear after the guess.
            data-pick loan / cap / profit is ready for a pick ask (not used: lesson 02, the chapter's previous lesson, has the pick).
  (charge and split are `draw`s in the copy: their styles are written inline, see inline())
  charge    the hidden charge (a `draw` in the copy after Working Note 1): Rs 3,23,000 splits into Rs 3,000 loan interest
            (Aarav's Loan A/c) and Rs 3,20,000 (the Appropriation A/c).
  timeline  the year 1st April 2024 to 31st March 2025 (pinned in section "interest"): capital all 12 months; Aarav's 12
            withdrawals at the month ends, out 11 ... 0 months (average 5½); Kabir's Rs 40,000 from 1st October, 6 months.
  split     the divisible profit Rs 1,76,500 shared 2 : 2 : 1 (a `draw` after Working Note 4), widths to scale.
  ladder    the profit ladder (pinned in section "share", Working Note 4), every bar to the same scale: Rs 3,23,000 given,
            the Rs 3,000 charge (gold, as in `charge`), Rs 3,20,000 after loan interest, Rs 1,92,500 after the other
            appropriations: the three profits a student could take for Kabir's 5%. The tag that says which one the Profit
            and Loss A/c shows (part `pl`) stays hidden until the answer. The fourth row is the next state (s09):
            Rs 3,20,000 + Rs 4,500 cut into interest on capital, salary, commission and what is left, Rs 1,76,500.
            data-pick given / ok / after is ready for a pick ask (not used, for the same reason as in `firm`).

Colours (figure-guide.md): Aarav 1 blue, Kabir 2 orange, Zoya 5 purple, profit / firm 3 green, loan 7 gold, capital (its time, its interest) 6 teal.
Every number is computed here and checked against the teachers' answer.

usage: python3 fig_story.py            check and write fig_*.svg next to this file
       python3 fig_story.py --write    also put the five figures into lesson.json -> figures
Standard library only."""
import json, os, sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K                            # people, places and things in the board's style
P = [('Aarav', 1, 600000), ('Kabir', 2, 400000), ('Zoya', 5, 200000)]


def inr(n):
    """Indian grouping: 323000 -> 3,23,000."""
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    out = []
    while len(head) > 2: out.insert(0, head[-2:]); head = head[:-2]
    if head: out.insert(0, head)
    return ','.join(out + [tail]) if out else tail


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


def arrow(x0, y0, x1, y1, cls, head=9, dash=False):
    """A straight arrow with a filled head at (x1, y1)."""
    import math
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    bx, by = x1 - ux * head, y1 - uy * head; px, py = -uy * head * .5, ux * head * .5
    d = ' dash' if dash else ''
    return (f'<path class="ln {cls}{d}" d="M{f(x0)} {f(y0)}L{f(bx)} {f(by)}"/>'
            f'<path class="{cls.replace("s", "f", 1)} {cls}" stroke-width="1.5" d="M{f(x1)} {f(y1)}L{f(bx + px)} {f(by + py)}L{f(bx - px)} {f(by - py)}Z"/>')


# ------------------------------------------------------------------ the numbers (teachers' answer)
LOAN, NP_BEFORE = 100000, 323000
LOAN_INT = LOAN * Fr(6, 100) * Fr(6, 12)
NP = NP_BEFORE - LOAN_INT
OUT = list(range(11, -1, -1))                      # months each end-of-month withdrawal stays out: April end 11 ... March end 0
AVG = Fr(sum(OUT), len(OUT))
IOC = sum(c * Fr(8, 100) for _, _, c in P)
IOD = 120000 * Fr(6, 100) * AVG / 12 + 40000 * Fr(6, 100) * Fr(6, 12)
SAL, COM = 3000 * 12, NP * Fr(5, 100)
DIV = NP + IOD - IOC - SAL - COM
SHARE = [DIV * r / 5 for r in (2, 2, 1)]
AFTER = NP + IOD - IOC - SAL                       # the wrong base for the commission: after the other appropriations
# the opening guess, checked in s14: Zoya's share if no interest were allowed on the loan
DIV_NO = NP_BEFORE + IOD - IOC - SAL - NP_BEFORE * Fr(5, 100)
ZOYA_NO = DIV_NO / 5
assert LOAN_INT == 3000 and NP == 320000 and AVG == Fr(11, 2) and IOC == 96000 and IOD == 4500
assert SAL == 36000 and COM == 16000 and AFTER == 192500
assert DIV == 176500 and SHARE == [70600, 70600, 35300]
assert DIV + IOC + SAL + COM == NP + IOD == 324500   # the fourth row of the ladder is the Appropriation A/c itself
assert DIV_NO == 179350 and ZOYA_NO == 35870 and ZOYA_NO - SHARE[2] == 570


# ------------------------------------------------------------------ the drawing kit of this lesson (on top of pipeline/tools/scene.py)
# The three partners look the same in every figure: Aarav blue, Kabir orange (glasses), Zoya purple (long hair).
LOOK = {'Aarav': dict(hair='short', top=1, hair_colour='black', skin='medium'),
        'Kabir': dict(hair='short', top=2, hair_colour='brown', skin='tan', glasses=True),
        'Zoya': dict(hair='long', top=5, hair_colour='black', skin='light')}
NAVY, WHITE, PAPER = K.NAVY, K.WHITE, K.PAPER


def grad(gid, c, kind='radial'):
    """One gradient per body (figure-guide.md, Effects): light where the light falls, the flat colour in the shade."""
    lt, md = K.mix(K.C[c], WHITE, .82), K.mix(K.C[c], WHITE, .4)
    if kind == 'radial':
        return f'<radialGradient id="{gid}" cx=".34" cy=".3" r=".85"><stop offset="0" stop-color="{lt}"/><stop offset="1" stop-color="{md}"/></radialGradient>'
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lt}"/><stop offset="1" stop-color="{md}"/></linearGradient>'


def bag(x, y, h, c, gid):
    """A cloth money bag, h tall, standing at (x, y): a round body lit from the top left, folds under the tied neck, a shadow on the ground."""
    p = K.Pen(h / 100); dk = K.mix(K.C[c], NAVY, .25)
    p.ellipse(2, -1, 38, 5.5, NAVY, None, extra='opacity=".15"')
    p.path('M-13,-74C-40,-56 -46,-8 -28,-2Q0,3 28,-2C46,-8 40,-56 13,-74Z', f'url(#{gid})', NAVY, 2.2)
    p.path('M20,-66C40,-48 42,-12 27,-3Q14,0 0,0C22,-6 34,-34 20,-66Z', dk, None, extra='opacity=".2"')
    p.line('M-7,-69Q-11,-58 -19,-51M1,-69V-57M9,-69Q12,-60 18,-54', dk, 1.5)
    p.path('M-13,-74L-19,-93Q-10,-88 -5,-95Q0,-88 5,-95Q10,-88 19,-93L13,-74Z', K.mix(K.C[c], WHITE, .5), NAVY, 2.2)
    p.rect(-15.5, -79, 31, 8, 4, K.WOOD_D, NAVY, 1.9)
    p.line('M-29,-36Q-27,-53 -17,-62', WHITE, 3.2, extra='opacity=".8"')
    p.rupee(0, -33, 34, NAVY, 2.4)
    return p.out(x, y)


def bundles(x, y, n, c, w=28, t=6.5):
    """n bundles of notes stacked at (x, y), the middle of the bottom edge: one bundle for every Rs 1,00,000, so the heights are to scale."""
    md, lt, side = K.MID[c], K.T[c], K.mix(K.C[c], WHITE, .22)
    dx, dy, xl = 5, 3.2, x - w / 2
    st = f'stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"'
    o = f'<ellipse cx="{f(x + 4)}" cy="{f(y + .5)}" rx="{f(w / 2 + 7)}" ry="3.4" fill="{NAVY}" opacity=".14"/>'
    for i in range(n):
        yt = y - (i + 1) * t
        o += (f'<path d="M{f(xl + w)} {f(yt)}l{dx} {-dy}v{t}l{-dx} {dy}Z" fill="{side}" {st}/>'
              f'<rect x="{f(xl)}" y="{f(yt)}" width="{w}" height="{t}" rx="1" fill="{md}" {st}/>'
              f'<rect x="{f(x - 4)}" y="{f(yt)}" width="8" height="{t}" fill="{PAPER}" stroke="{NAVY}" stroke-width="1"/>')
    yt = y - n * t
    o += (f'<path d="M{f(xl)} {f(yt)}l{dx} {-dy}h{w}l{-dx} {dy}Z" fill="{lt}" {st}/>'
          f'<path d="M{f(x - 4)} {f(yt)}l{dx} {-dy}h8l{-dx} {dy}Z" fill="{PAPER}" stroke="{NAVY}" stroke-width="1" stroke-linejoin="round"/>')
    return o


def coin(cx, cy, r, c, gid):
    """A coin seen from the front: a rim, an inner ring, a shine, a small shadow under it."""
    return (f'<ellipse cx="{f(cx + .6)}" cy="{f(cy + r + 1.4)}" rx="{f(r * .85)}" ry="1.5" fill="{NAVY}" opacity=".16"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#{gid})" stroke="{K.C[c]}" stroke-width="2"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * .58)}" fill="none" stroke="{K.mix(K.C[c], WHITE, .2)}" stroke-width="1.1"/>'
            f'<path d="M{f(cx - r * .62)} {f(cy - r * .1)}A{f(r * .64)} {f(r * .64)} 0 0 1 {f(cx - r * .1)} {f(cy - r * .62)}" fill="none" stroke="#fff" stroke-width="1.3" stroke-linecap="round" opacity=".95"/>')


def rupee(cx, cy, h, colour=NAVY, sw=1.5):
    p = K.Pen(1); p.rupee(cx, cy, h, colour, sw); return ''.join(p.o)


def sway(x0, y0, x1, y1, c, curve=0.0, head=8, width=2.6):
    return str(K.arrow(x0, y0, x1, y1, colour=c, curve=curve, head=head, width=width))


# ------------------------------------------------------------------ firm: the situation
def fig_firm():
    W, H = 400, 236
    GY, HZ = 184, 106                              # where the partners stand · the far edge of the lawn
    CX, BY = 200, 112                              # the shop: middle of its front, its foot
    g3, m3 = K.C[3], K.MID[3]
    defs = ('<clipPath id="firm-clip"><rect x="3" y="3" width="394" height="189" rx="14"/></clipPath>'
            '<linearGradient id="firm-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9E5FA"/><stop offset="1" stop-color="#F2F9FF"/></linearGradient>'
            '<linearGradient id="firm-lawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6F4DB"/><stop offset="1" stop-color="#C4E4BE"/></linearGradient>'
            '<linearGradient id="firm-wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF9EA"/><stop offset="1" stop-color="#F3E6C8"/></linearGradient>'
            + grad('firm-gold', 7, 'linear') + grad('firm-bag', 3))
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GreenLeaf Organics, a shop on a lawn: three partners and their capital, Aarav\'s loan and the profit">'
         f'<defs>{defs}</defs><style>{K.FX_CSS}</style>']
    # ---- the setting (new part, there from the start): sky, sun, clouds, far hills, the lawn, the walk to the shop door, a tree
    cloud = lambda x, y, k=1: (f'<path d="M{f(x - 18 * k)} {f(y + 6 * k)}a{7 * k} {7 * k} 0 0 1 {3 * k} {-13 * k}a{10 * k} {10 * k} 0 0 1 {19 * k} {-3 * k}'
                               f'a{8 * k} {8 * k} 0 0 1 {12 * k} {9 * k}a{5.5 * k} {5.5 * k} 0 0 1 {-2 * k} {7 * k}Z" fill="#fff" opacity=".96"/>')
    tuft = lambda x, y: f'<path d="M{x} {y}l-2.5 -5.5M{x + 2.5} {y}v-7M{x + 5} {y}l2.5 -5.5" fill="none" stroke="#8CC79A" stroke-width="1.4" stroke-linecap="round"/>'
    o.append('<g data-p="bg" data-on=""><g clip-path="url(#firm-clip)">'
             f'<rect x="3" y="3" width="394" height="{HZ}" fill="url(#firm-sky)"/>'
             '<circle cx="374" cy="27" r="19" fill="#FFE9A6" opacity=".55"/><circle cx="374" cy="27" r="11.5" fill="#FFD54F" stroke="#F0B429" stroke-width="1.6"/>'
             + cloud(300, 26) + cloud(158, 16, .62) + cloud(238, 12, .5) +
             f'<path d="M3 {HZ + 2}V90Q44 72 92 89T176 91Q236 70 300 89T397 82V{HZ + 2}Z" fill="#D6ECDD"/>'
             f'<path d="M3 {HZ + 2}V99Q62 89 130 100T262 99Q332 88 397 98V{HZ + 2}Z" fill="#C2E2CB"/>'
             f'<rect x="3" y="{HZ}" width="394" height="{192 - HZ}" fill="url(#firm-lawn)"/>'
             f'<path d="M{CX + 13} {BY}C{CX + 11} 140 {CX - 4} 166 {CX - 26} 192H{CX + 64}C{CX + 50} 166 {CX + 40} 140 {CX + 37} {BY}Z" fill="#F8EFDC" stroke="#E4D5B3" stroke-width="1.2"/>'
             + ''.join(tuft(x, y) for x, y in ((22, 150), (118, 128), (136, 172), (268, 150), (378, 146), (286, 182), (14, 186)))
             + '</g>' + str(K.tree(27, 113, 40)) + '</g>')
    # ---- the firm: GreenLeaf Organics, an organic food shop (sign with a leaf, striped awning, a window of produce, a crate by the door)
    s = [f'<ellipse cx="{CX}" cy="{BY + 1}" rx="56" ry="5" fill="{NAVY}" opacity=".13"/>',
         f'<rect x="{CX - 44}" y="{BY - 54}" width="88" height="54" rx="2" fill="url(#firm-wall)" stroke="{NAVY}" stroke-width="2.2"/>',
         f'<rect x="{CX - 44}" y="{BY - 6}" width="88" height="6" fill="#E3D2AE" stroke="{NAVY}" stroke-width="1.6"/>',
         # the window, with produce on show
         f'<rect x="{CX - 37}" y="{BY - 38}" width="42" height="25" rx="2" fill="{K.GLASS}" stroke="{NAVY}" stroke-width="1.9"/>',
         f'<path d="M{CX - 32} {BY - 19}l9 -13M{CX - 25} {BY - 19}l6 -9" stroke="#fff" stroke-width="2" stroke-linecap="round" fill="none"/>',
         ''.join(f'<circle cx="{CX + x}" cy="{BY - 17.5}" r="3.6" fill="{c}" stroke="{NAVY}" stroke-width="1.1"/>' for x, c in ((-13, '#F6A04D'), (-6, '#E2574C'), (1, '#8CC56B'))),
         f'<rect x="{CX - 40}" y="{BY - 14}" width="48" height="4" rx="1.5" fill="{K.WOOD}" stroke="{NAVY}" stroke-width="1.5"/>',
         # the door
         f'<rect x="{CX + 14}" y="{BY - 40}" width="22" height="40" rx="2" fill="{m3}" stroke="{NAVY}" stroke-width="2"/>',
         f'<rect x="{CX + 18}" y="{BY - 35}" width="14" height="13" rx="1.5" fill="{K.GLASS}" stroke="{NAVY}" stroke-width="1.4"/>',
         f'<circle cx="{CX + 18.5}" cy="{BY - 15}" r="1.5" fill="{NAVY}"/>']
    for i in range(6):                             # the awning: six stripes with a scalloped edge
        x0 = CX - 51 + i * 17
        s.append(f'<path d="M{x0} {BY - 67}H{x0 + 17}V{BY - 56}Q{x0 + 17} {BY - 49.5} {x0 + 8.5} {BY - 49.5}T{x0} {BY - 56}Z" fill="{m3 if i % 2 == 0 else WHITE}" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/>')
    s += [f'<path d="M{CX - 30} {BY - 67}v-3M{CX + 30} {BY - 67}v-3" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>',
          f'<rect x="{CX - 51}" y="{BY - 94}" width="102" height="25" rx="6" fill="#fff" stroke="{g3}" stroke-width="2.4"/>',
          f'<path d="M{CX - 38} {BY - 90.5}c-7 5 -6 13 0 17c6 -4 7 -12 0 -17Z" fill="{m3}" stroke="{g3}" stroke-width="1.6" stroke-linejoin="round"/><path d="M{CX - 38} {BY - 87}v12" stroke="{g3}" stroke-width="1.2" stroke-linecap="round"/>',
          f'<text class="lb t3" x="{CX + 8}" y="{BY - 75}" text-anchor="middle">GreenLeaf</text>',
          # a crate of produce under the window, a plant in a pot beside the door
          ''.join(f'<circle cx="{CX + x}" cy="{BY + y}" r="3.4" fill="{c}" stroke="{NAVY}" stroke-width="1.1"/>' for x, y, c in ((-33, -9, '#8CC56B'), (-27, -10.5, '#F6A04D'), (-21, -9, '#E2574C'))),
          f'<path d="M{CX - 38} {BY - 7}H{CX - 16}L{CX - 17.5} {BY + 3}H{CX - 36.5}Z" fill="{K.WOOD}" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/><path d="M{CX - 37} {BY - 2}H{CX - 17}" stroke="{K.WOOD_D}" stroke-width="1.2"/>',
          f'<path d="M{CX + 50} {BY - 6}c-6 -6 -6 -13 -1 -17c1 6 3 10 1 17c1 -7 5 -11 9 -12c0 6 -4 10 -9 12Z" fill="{m3}" stroke="{g3}" stroke-width="1.3" stroke-linejoin="round"/>',
          f'<path d="M{CX + 45} {BY - 6}H{CX + 56}L{CX + 54.5} {BY + 2}H{CX + 46.5}Z" fill="#D98E5F" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>']
    o.append('<g data-p="firm" data-on="" class="dep">' + ''.join(s) + '</g>')
    # ---- the profit: a full green bag beside the shop, and a board on two posts that says how much
    o.append('<g data-p="profit"><g class="sk-pop">' + bag(285, BY + 2, 47, 3, 'firm-bag')
             + f'<path d="M323 104V119M379 104V119" stroke="{NAVY}" stroke-width="5.4" stroke-linecap="round"/><path d="M323 104V119M379 104V119" stroke="{K.WOOD}" stroke-width="2.6" stroke-linecap="round"/>'
             f'<rect x="309" y="64" width="84" height="43" rx="6" fill="{PAPER}" stroke="{NAVY}" stroke-width="2"/><rect x="312.5" y="67.5" width="77" height="36" rx="3.5" fill="none" stroke="{m3}" stroke-width="1.4"/>'
             f'<text class="lb sm t3" x="351" y="82" text-anchor="middle">Profit</text><text class="lb sm t3" x="351" y="99" text-anchor="middle">₹ {inr(NP_BEFORE)}</text></g>'
             '<rect x="262" y="60" width="134" height="62" fill="transparent" data-pick="profit"/></g>')
    # ---- Aarav's loan: a gold cheque on its way into the firm
    x, y, w, h = 9, 9, 120, 42
    o.append(f'<g data-p="loan"><g class="sk-drop"><path d="M52 118C44 98 46 76 54 57" fill="none" stroke="{K.C[7]}" stroke-width="1.8" stroke-dasharray="5 5" stroke-linecap="round"/>'
             + sway(131, 34, 150, 55, 7, -.12)
             + f'<g transform="rotate(-3 {x + w / 2} {y + h / 2})"><rect x="{x + 3.5}" y="{y + 3.5}" width="{w}" height="{h}" rx="4" fill="#E9DDB5" stroke="{NAVY}" stroke-width="1.5"/>'
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{PAPER}" stroke="{NAVY}" stroke-width="2"/>'
             f'<path d="M{x + 4} {y}H{x + 23}V{y + h}H{x + 4}Q{x} {y + h} {x} {y + h - 4}V{y + 4}Q{x} {y} {x + 4} {y}Z" fill="url(#firm-gold)" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>'
             f'<circle cx="{x + 11.8}" cy="{y + h / 2}" r="7.6" fill="{PAPER}" stroke="{K.C[7]}" stroke-width="1.5"/>' + rupee(x + 11.8, y + h / 2, 9.5, NAVY, 1.4)
             + f'<path d="M{x + 30} {y + 23}H{x + w - 8}" stroke="#E3D5A6" stroke-width="1.2" stroke-dasharray="2 3"/>'
             f'<text class="lb sm t7" x="{x + 72}" y="{y + 18}" text-anchor="middle">Loan · 1st Oct</text>'
             f'<text class="lb sm t7" x="{x + 72}" y="{y + 37}" text-anchor="middle">₹ {inr(LOAN)}</text></g></g>'
             '<rect x="4" y="4" width="150" height="62" fill="transparent" data-pick="loan"/></g>')
    # ---- the partners (a person with a face, and the name under the picture) and their capital (bundles of notes: one for every
    # Rs 1,00,000, so 6 : 4 : 2 is to scale; an arrow of capital into the shop; the amount)
    T_ = 6.5
    firm_in = {'Aarav': (CX - 47, BY - 14, -.1), 'Kabir': (CX + 25, BY + 5, 0), 'Zoya': (CX + 61, BY - 4, .1)}
    for i, (name, c, cap) in enumerate(P):
        cx = 68 + 132 * i; n = cap // 100000
        px, bx = (cx + 18, cx - 19) if name == 'Zoya' else (cx - 18, cx + 17)       # Zoya's notes on her left, so the arrow clears her head
        who = K.person(px, GY, 62, facing='left' if name == 'Zoya' else 'right', long_dress=name == 'Zoya', collar=name != 'Zoya', **LOOK[name])
        o.append(f'<g data-p="p{name[0]}"><g class="sk-pop"><ellipse cx="{px}" cy="{GY + .5}" rx="14" ry="3.4" fill="{NAVY}" opacity=".15"/>{who}</g>'
                 f'<text class="lb t{c}" x="{cx}" y="210" text-anchor="middle">{name}</text></g>')
        tx, ty, cv = firm_in[name]; top = GY - n * T_ - 3.2
        o.append(f'<g data-p="c{name[0]}"><g class="sk-rise">' + bundles(bx, GY, n, c, t=T_) + '</g>'
                 + sway(bx + 2.5, top - 4, tx, ty, c, cv)
                 + f'<text class="lb sm t{c}" x="{cx}" y="228" text-anchor="middle">₹ {inr(cap)}</text>'
                 f'<rect x="{cx - 52}" y="{f(top - 6)}" width="104" height="{f(232 - top + 6)}" fill="transparent" data-pick="cap"/></g>')
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ charge: the hidden charge comes out first
def account_page(x, y, w, h, c, title, amount):
    """A page of the ledger for one account: a bound edge, a folded corner, the title over the T of the account, and the amount
    on the credit (right) side, where both of these amounts are entered (By Interest on loan · By Profit and Loss A/c)."""
    C_, M_, T_ = K.C[c], K.MID[c], K.T[c]
    xc = x + 10 + (w - 10) / 2; xr = (xc + x + w - 8) / 2
    return ('<g class="dep">'
            f'<path d="M{x + 5} {y}H{x + w - 13}L{x + w} {y + 13}V{y + h - 5}Q{x + w} {y + h} {x + w - 5} {y + h}H{x + 5}Q{x} {y + h} {x} {y + h - 5}V{y + 5}Q{x} {y} {x + 5} {y}Z" fill="{T_}" stroke="{C_}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M{x + w - 13} {y}V{y + 9}Q{x + w - 13} {y + 13} {x + w - 9} {y + 13}H{x + w}Z" fill="{K.mix(T_, C_, .28)}" stroke="{C_}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M{x + 5} {y}H{x + 11}V{y + h}H{x + 5}Q{x} {y + h} {x} {y + h - 5}V{y + 5}Q{x} {y} {x + 5} {y}Z" fill="{M_}" stroke="{C_}" stroke-width="2.4" stroke-linejoin="round"/>'
            + ''.join(f'<path d="M{x + 3} {f(y + h * k)}H{x + 8.5}" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>' for k in (.22, .5, .78))
            + f'<path d="M{x + 20} {y + 24}H{x + w - 9}M{f(xc)} {y + 24}V{y + h - 5}" fill="none" stroke="{C_}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<text class="lb sm t{c}" x="{f(xc)}" y="{y + 18}" text-anchor="middle">{title}</text>'
            f'<text class="lb sm t{c}" x="{f(xr)}" y="{y + h - 7}" text-anchor="middle">{amount}</text></g>')


def fig_charge():
    W, H = 400, 132
    defs = grad('charge-bag', 3) + grad('charge-coin', 7)
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rs 3,23,000 splits: Rs 3,000 loan interest to Aarav\'s Loan A/c, Rs 3,20,000 to the Appropriation A/c"><defs>{defs}</defs>']
    note = lambda x, y, a: (f'<g transform="rotate({a} {x} {y})"><rect x="{x - 10}" y="{y - 5.5}" width="20" height="11" rx="2" fill="{K.T[3]}" stroke="{K.C[3]}" stroke-width="1.5"/>'
                            f'<circle cx="{x}" cy="{y}" r="2.6" fill="{K.MID[3]}"/></g>')
    # the two ways out of the bag: a thin gold one (the charge) and a thick green one (what is left)
    o.append(f'<path d="M80 44C106 34 140 30 176 30" fill="none" stroke="{K.C[7]}" stroke-width="2.6" stroke-linecap="round"/>' + sway(170, 30, 213, 30, 7, 0, 9)
             + coin(124, 35.4, 6.4, 7, 'charge-coin')
             + '<text class="lb sm t7" x="162" y="21" text-anchor="middle">charge</text>')
    o.append(f'<path d="M84 62C108 80 140 90 176 90" fill="none" stroke="{K.C[3]}" stroke-width="4" stroke-linecap="round"/>' + sway(170, 90, 213, 90, 3, 0, 10, 4)
             + note(112, 77.5, 28) + note(146, 87.5, 10))
    o.append(bag(54, 88, 70, 3, 'charge-bag') + f'<text class="lb sm t3" x="54" y="111" text-anchor="middle">₹ {inr(NP_BEFORE)}</text>')
    o.append(account_page(218, 6, 174, 48, 7, 'Aarav\'s Loan A/c', f'₹ {inr(LOAN_INT)}'))
    o.append(account_page(218, 66, 174, 48, 3, 'Appropriation A/c', f'₹ {inr(NP)}'))
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ timeline: the year, month by month
def fig_timeline():
    W, H = 400, 176
    x0, x1 = 66, 382; w = (x1 - x0) / 12
    X = lambda m: x0 + m * w                       # m months after 1st April
    defs = grad('timeline-cap', 6, 'linear') + grad('timeline-cA', 1) + grad('timeline-cK', 2) + grad('timeline-bK', 2, 'linear')
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The year from 1st April to 31st March: capital, Aarav\'s monthly drawings, Kabir\'s drawing from 1st October"><defs>{defs}</defs>']
    # the year as twelve pages of a wall calendar, April to March
    o.append('<g data-p="axis" data-on="">')
    for m, ch in enumerate('AMJJASONDJFM'):
        xa = X(m) + 1.3; wa = w - 2.6
        o.append(f'<rect x="{f(xa + 1)}" y="45.5" width="{f(wa)}" height="20.5" rx="3" fill="{NAVY}" opacity=".12"/>'
                 f'<rect x="{f(xa)}" y="44" width="{f(wa)}" height="20.5" rx="3" fill="{PAPER}" stroke="#8795AE" stroke-width="1.2"/>'
                 f'<path d="M{f(xa)} 49.5V47Q{f(xa)} 44 {f(xa + 3)} 44H{f(xa + wa - 3)}Q{f(xa + wa)} 44 {f(xa + wa)} 47V49.5Z" fill="#C4D2E8" stroke="#8795AE" stroke-width="1.2" stroke-linejoin="round"/>'
                 f'<path d="M{f(xa + wa * .3)} 42.3V46M{f(xa + wa * .7)} 42.3V46" stroke="{NAVY}" stroke-width="1.5" stroke-linecap="round"/>'
                 f'<text class="lb sm" x="{f(X(m) + w / 2)}" y="62.5" text-anchor="middle">{ch}</text>')
    o.append(f'<path class="ln" d="M{x0} 70H{x1}"/>' + ''.join(f'<path class="ln thin" d="M{f(X(m))} 66.5V74"/>' for m in range(13)))
    o.append(f'<text class="lb sm" x="8" y="62">Month</text></g>')
    # capital: in the firm all 12 months
    o.append(f'<g data-p="cap"><rect x="{x0}" y="25" width="{x1 - x0}" height="14" rx="7" fill="url(#timeline-cap)" stroke="{K.C[6]}" stroke-width="2.4"/>'
             f'<path d="M{x0 + 9} 29.2H{x1 - 9}" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".75"/>'
             f'<text class="lb sm t6" x="8" y="37">Capital</text><text class="lb sm t6" x="{f((x0 + x1) / 2)}" y="19" text-anchor="middle">1st April to 31st March: 12 months</text></g>')
    # Aarav: a coin leaves at each month end
    o.append(f'<g data-p="aarav"><text class="lb sm t1" x="8" y="99">Aarav</text>' + str(K.bust(53, 105, 8.4, **LOOK['Aarav']))
             + ''.join(coin(X(m), 94, 7, 1, 'timeline-cA') for m in range(1, 13)) + '</g>')
    o.append(f'<g data-p="first"><circle class="ln s1 bold glow" cx="{f(X(1))}" cy="94" r="10.2" fill="none"/></g>')
    o.append(f'<g data-p="last"><circle class="ln s1 bold glow" cx="{f(X(12))}" cy="94" r="10.2" fill="none"/></g>')
    o.append(f'<g data-p="out"><text class="lb sm t1" x="{f(X(1))}" y="121" text-anchor="middle">{OUT[0]}</text>'
             f'<text class="lb sm t1" x="{f(X(12) - 4)}" y="121" text-anchor="middle">{OUT[-1]}</text></g>'
             f'<g data-p="avg"><text class="lb sm t1" x="{f((X(1) + X(12)) / 2)}" y="121" text-anchor="middle">average = 5½ months</text></g>')
    # Kabir: one drawing on 1st October, out 6 months
    o.append(f'<g data-p="kabir"><text class="lb sm t2" x="8" y="152">Kabir</text>' + str(K.bust(53, 158, 8.4, **LOOK['Kabir']))
             + f'<rect x="{f(X(6) + 9)}" y="141" width="{f(X(12) - X(6) - 9)}" height="12" rx="6" fill="url(#timeline-bK)" stroke="{K.C[2]}" stroke-width="2.4"/>'
             f'<path d="M{f(X(6) + 17)} 144.6H{f(X(12) - 8)}" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>'
             + coin(X(6), 147, 7, 2, 'timeline-cK') + '</g>')
    o.append(f'<g data-p="six"><text class="lb sm t2" x="{f((X(6) + X(12)) / 2)}" y="172" text-anchor="middle">1st Oct to 31st Mar: 6 months</text></g>')
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ split: 2 : 2 : 1
def fig_split():
    W, H = 400, 108
    x0, x1 = 16, 384; tot = x1 - x0
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Divisible profit Rs 1,76,500 shared 2 : 2 : 1: two bags for Aarav, two for Kabir, one for Zoya"><defs>{grad("split-bag", 3)}</defs>']
    o.append(f'<text class="lb sm" x="200" y="17" text-anchor="middle">Divisible profit ₹ {inr(DIV)} in 2 : 2 : 1</text>')
    x = x0
    for (name, c, _), s, k in zip(P, SHARE, (2, 2, 1)):
        wd = tot * s / DIV                         # the width of each partner's tray is to scale; each bag is one part, Rs 35,300
        assert s == k * DIV / 5
        o.append(f'<rect x="{f(x + 1.5)}" y="25" width="{f(wd - 3)}" height="42" rx="7" fill="{K.T[c]}" stroke="{K.C[c]}" stroke-width="2.4"/>'
                 f'<path d="M{f(x + 6)} 61.5H{f(x + wd - 6)}" stroke="{K.mix(K.C[c], WHITE, .55)}" stroke-width="5" stroke-linecap="round"/>')
        o.append(str(K.bust(x + 19, 62, 9.8, **LOOK[name])))
        a, b = x + 36, x + wd - 5
        for j in range(k): o.append(bag(a + (b - a) * (2 * j + 1) / (2 * k), 62.5, 33, 3, 'split-bag'))
        o.append(f'<text class="lb t{c}" x="{f(x + wd / 2)}" y="85" text-anchor="middle">{name}</text>'
                 f'<text class="lb sm t{c}" x="{f(x + wd / 2)}" y="102" text-anchor="middle">₹ {inr(s)}</text>')
        x += wd
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ ladder: which profit does Kabir's 5% stand on?
def fig_ladder():
    # wide and short (400 x 206): a small phone caps a pinned figure's height, and a taller one is shown narrower with labels too small to read
    W, H, BH = 400, 206, 22
    x0 = 14; k = Fr(340, NP_BEFORE)                # one scale for every bar: Rs 3,23,000 = 340 px
    X = lambda v: float(x0 + v * k)
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three profits to scale: Rs 3,23,000 given, Rs 3,20,000 after loan interest, Rs 1,92,500 after the other appropriations; then Rs 3,24,500 cut into interest on capital, salary, commission and the divisible profit">']
    def bar(part, pick, y, v, tag, outside=False):
        tx = X(v) + 8 if outside else x0 + 100     # a short bar carries its tag after its end, so the edge never crosses the words
        return (f'<g data-p="{part}"><rect class="ln s3 f3" x="{x0}" y="{y}" width="{f(X(v) - x0)}" height="{BH}" rx="3"/>'
                f'<text class="lb t3" x="{x0 + 8}" y="{y + 17}">₹ {inr(v)}</text><text class="lb sm" x="{f(tx)}" y="{y + 16}">{"" if outside else "· "}{tag}</text>'
                f'<rect x="{x0 - 6}" y="{y - 3}" width="{W - 2 * (x0 - 6)}" height="{BH + 6}" fill="transparent" data-pick="{pick}"/></g>')
    Y1, Y2, Y3, Y4 = 4, 47, 89, 134
    o.append(bar('r1', 'given', Y1, NP_BEFORE, 'given in the question'))
    o.append(bar('r2', 'ok', Y2, NP, 'after loan interest'))
    o.append(f'<g data-p="pl"><rect class="ln s3 bold glow" x="{x0 - 3}" y="{Y2 - 3}" width="{f(X(NP) - x0 + 2)}" height="{BH + 6}" rx="5" fill="none"/>'
             f'<text class="lb sm t3" x="{x0 + 8}" y="{Y2 + BH + 15}">↑ the Profit and Loss A/c shows this one</text></g>')
    # the charge: Rs 3,000 to scale is a sliver at the end of the second bar, in the gold of the `charge` figure
    xs = (X(NP) + X(NP_BEFORE)) / 2
    o.append(f'<g data-p="chg"><rect class="ln s7 f7" x="{f(X(NP))}" y="{Y2}" width="{f(X(NP_BEFORE) - X(NP))}" height="{BH}"/>'
             f'<path class="ln thin s7" d="M{f(xs)} {Y1 + BH + 4}V{Y2 - 4}"/>'
             f'<text class="lb sm t7" x="{f(xs - 8)}" y="{Y2 - 6}" text-anchor="end">− ₹ {inr(LOAN_INT)} loan interest (a charge)</text></g>')
    o.append(bar('r3', 'after', Y3, AFTER, 'after other appropriations', outside=True))
    # the next state: Rs 3,20,000 + Rs 4,500, cut from the right; what is left is the divisible profit
    y = Y4; top = NP + IOD
    o.append(f'<g data-p="base4"><rect class="ln thin" x="{x0}" y="{y}" width="{f(X(top) - x0)}" height="{BH}" rx="3"/></g>')
    o.append(f'<g data-p="iod"><text class="lb sm" x="392" y="{y - 6}" text-anchor="end">₹ {inr(NP)} + ₹ {inr(IOD)} interest on drawings</text></g>')
    a, b, c = DIV, DIV + IOC, DIV + IOC + SAL
    o.append(f'<g data-p="sIoc"><rect class="ln s6 f6" x="{f(X(a))}" y="{y}" width="{f(X(b) - X(a))}" height="{BH}"/>'
             f'<text class="lb sm t6" x="{f(X(b) - 4)}" y="{y + BH + 16}" text-anchor="end">− {inr(IOC)} interest on capital</text></g>')
    o.append(f'<g data-p="sSal"><rect class="ln s5 f5" x="{f(X(b))}" y="{y}" width="{f(X(c) - X(b))}" height="{BH}"/>'
             f'<path class="ln thin s5" d="M{f((X(b) + X(c)) / 2)} {y + BH}V{y + BH + 22}"/>'
             f'<text class="lb sm t5" x="{f(X(c) - 4)}" y="{y + BH + 31}" text-anchor="end">− {inr(SAL)} Zoya\'s salary</text></g>')
    o.append(f'<g data-p="sCom"><rect class="ln s2 f2" x="{f(X(c))}" y="{y}" width="{f(X(top) - X(c))}" height="{BH}"/>'
             f'<path class="ln thin s2" d="M{f((X(c) + X(top)) / 2)} {y + BH}V{y + BH + 37}"/>'
             f'<text class="lb sm t2" x="392" y="{y + BH + 46}" text-anchor="end">− {inr(COM)} Kabir\'s commission</text></g>')
    o.append(f'<g data-p="sDiv"><rect class="ln s3 f3 bold" x="{x0}" y="{y}" width="{f(X(a) - x0)}" height="{BH}" rx="3"/>'
             f'<text class="lb sm t3" x="{f((x0 + X(a)) / 2)}" y="{y + 16}" text-anchor="middle">left: ₹ {inr(DIV)}</text></g>')
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ a `draw` sits in the copy, outside the pinned figure box, where the
# player's figure classes (ln, lb, sN, fN, tN ...) do not reach: write the same styles inline so it looks like the pinned figures
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0', 6: '#0E8C8C', 7: '#B8860B', 8: '#C2459A'}
TINT = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 4: '#FBE1E4', 5: '#ECE3F7', 6: '#D8F1F0', 7: '#FBF0CF', 8: '#F8DFEF'}
def inline(svg):
    import re
    def style(m):
        cl = m.group(1).split(); st = []
        if 'ln' in cl: st.append('fill:none;stroke:#1B2A4E;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round')
        if 'lb' in cl: st.append('font:400 19px var(--chalkf);fill:#1B2A4E')
        if 'sm' in cl: st.append('font-size:15px')
        if 'thin' in cl: st.append('stroke-width:1.6')
        if 'dash' in cl: st.append('stroke-dasharray:5 5;stroke-width:1.6;stroke-opacity:.7')
        for c in cl:
            if re.fullmatch(r'[sft][1-8]', c):
                n = int(c[1]); st.append({'s': f'stroke:{C[n]}', 'f': f'fill:{TINT[n]}', 't': f'fill:{C[n]}'}[c[0]])
        if 'bold' in cl: st.append('stroke-width:4')
        if 'dep' in cl: st.append('filter:drop-shadow(0 2px 2.5px rgba(27,42,78,.22))')
        return f'class="{m.group(1)}"' + (f' style="{";".join(st)}"' if st else '')
    return re.sub(r'class="([^"]*)"', style, svg)

FIGS = {'firm': fig_firm, 'charge': lambda: inline(fig_charge()), 'timeline': fig_timeline, 'split': lambda: inline(fig_split()), 'ladder': fig_ladder}

if __name__ == '__main__':
    out = {}
    for name, fn in FIGS.items():
        svg = fn(); out[name] = svg
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w').write(svg)
        print(f'fig_{name}.svg', len(svg), 'chars')
    if '--write' in sys.argv:
        path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path))
        L.setdefault('figures', {}).update(out)
        open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('figures written into lesson.json:', ', '.join(out))
