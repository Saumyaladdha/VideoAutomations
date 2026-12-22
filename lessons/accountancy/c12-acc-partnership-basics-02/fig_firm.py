#!/usr/bin/env python3
"""SUPERSEDED (21 Dec 2026, rules version 2): the lesson now uses fig_case.py (plain bars, no firm picture). Kept only as a record; fig_firm.svg and fig_loss.svg are not used by lesson.json.

Figures for c12-acc-partnership-basics-02 (Abha and Babita's clay toy firm), drawn part by part.

  firm  the opening picture: the two partners with their capital as bars, the deed (10% p.a.) and the profit box (the opening ask: whose claim stands, Abha's or Babita's)
  due   part (i): interest due ₹ 1,50,000 against the profit ₹ 90,000, then two ways to share the ₹ 90,000 (Rohan's 2 : 1, the dues' 1 : 2)
  flow  part (ii): the order of appropriation: profit -> 1st interest on capital -> 2nd the rest shared 2 : 1
  big   part (iii): profit ₹ 2,40,000 -> full interest ₹ 1,50,000 -> remaining ₹ 90,000 shared 2 : 1
  loss  part (iv): a loss of ₹ 30,000: the deed says 10%, but no profit, so no interest

Colours kept through the lesson: Abha blue (1), Babita orange (2), profit green (3), the deed / interest purple (5),
the remaining profit gold (7); red only for the shortfall, the limit and the loss.
Every bar is to scale; the numbers are checked below.

usage: python3 fig_firm.py           check and write fig_<name>.svg
       python3 fig_firm.py --write   also put them into lesson.json as figures.<name>
Standard library only."""
import os, sys, json
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))     # the scene kit: people in the board's style
import scene as K
R = '₹ '                          # the rupee sign never parts from its amount

# ---------------------------------------------------------------- the numbers (all from the case)
capA, capB, rate, profit = 500000, 1000000, Fr(10, 100), 90000
dueA, dueB = capA * rate, capB * rate
assert (dueA, dueB) == (50000, 100000)
due = dueA + dueB; assert due == 150000 and profit < due
allowA, allowB = profit * Fr(dueA, due), profit * Fr(dueB, due)
assert (allowA, allowB) == (30000, 60000)                       # part (i): (D) ₹ 30,000
left2 = profit - allowA - allowB; assert left2 == 0             # part (ii): (C) Nil
big = 240000; rem = big - due; assert rem == 90000
remA, remB = rem * Fr(2, 3), rem * Fr(1, 3); assert (remA, remB) == (60000, 30000)   # part (iii): (B) ₹ 30,000


def inr(n):
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts + [tail]) if parts else tail
assert inr(1000000) == '10,00,000' and inr(90000) == '90,000'


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(name, h, label, body):
    return (f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + ''.join(body) + '</svg>')
def text(x, y, s, cls='lb sm', anchor='middle'):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{s}</text>'
def part(name, inner, on=False, extra=''):
    return f'<g data-p="{name}"{" data-on" if on else ""}{extra}>' + ''.join(inner) + '</g>'


# ---------------------------------------------------------------- real things, drawn in the board's style (navy outlines, light and shade)
NAVY, C, T, MID, GOLD = K.NAVY, K.C, K.T, K.MID, K.GOLD
CLAY_L, CLAY, CLAY_D = '#EBA677', '#CF7B4E', '#A9562F'              # terracotta: lit side, body, shaded side
BOX_L, BOX, BOX_D, BOX_IN = '#63C298', '#2F9A6B', '#1F7550', '#174E38'   # the cash box: profit is green through the lesson
PAPER_L, PAPER_D, ROLL_D = '#FFFBEA', '#F6E7BD', '#CDB074'
WALL_L, WALL_D, WOOD_L, WOOD_D = '#FCFAF4', '#F1ECDF', '#EBC797', '#B98755'


def lin(i, stops, horiz=False):
    """A linear gradient (top to bottom, or left to right)."""
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="{1 if horiz else 0}" y2="{0 if horiz else 1}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>')
def defs(fid):
    """The gradients of one figure; ids carry the figure's name, so two figures on one page never share an id."""
    return ('<defs>' + lin(f'{fid}-wall', [(0, WALL_L), (1, WALL_D)]) + lin(f'{fid}-wood', [(0, WOOD_L), (1, WOOD_D)])
            + lin(f'{fid}-box', [(0, BOX_L), (.55, BOX), (1, BOX_D)]) + lin(f'{fid}-lid', [(0, '#8AD6B3'), (1, BOX)])
            + lin(f'{fid}-paper', [(0, PAPER_L), (1, PAPER_D)]) + lin(f'{fid}-roll', [(0, '#E6D096'), (.35, '#FFF7DC'), (1, ROLL_D)])
            + lin(f'{fid}-clay', [(0, CLAY_L), (.55, CLAY), (1, CLAY_D)], True) + lin(f'{fid}-gold', [(0, '#FFE58A'), (1, '#E9A93A')])
            + ''.join(lin(f'{fid}-n{n}', [(0, T[n]), (1, K.mix(C[n], '#FFFFFF', .6))]) for n in (1, 2)) + '</defs>')


def shadow(cx, y, rx, ry=3.6, op=.14):
    """A soft shadow on the ground."""
    return f'<ellipse cx="{f(cx)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{NAVY}" opacity="{op}"/>'


def room(fid, y, w=400, floor=7):
    """The workshop: a plastered wall down to y and a wooden floor board under it."""
    return [f'<rect x="4" y="4" width="{w - 8}" height="{f(y - 4)}" rx="12" fill="url(#{fid}-wall)" stroke="#E3DCCB" stroke-width="1.2"/>',
            f'<path d="M4 {f(y - 26)}H{w - 4}" stroke="#E9E2D2" stroke-width="1.2" fill="none"/>',
            f'<rect x="4" y="{f(y)}" width="{w - 8}" height="{floor}" rx="2.5" fill="url(#{fid}-wood)" stroke="{NAVY}" stroke-width="1.6"/>',
            ''.join(f'<path d="M{x} {f(y + 1.5)}v{floor - 3}" stroke="{WOOD_D}" stroke-width="1" opacity=".7"/>' for x in range(58, w - 20, 62))]


def coin(cx, cy, rx=8, t=2.6):
    """A coin lying flat: its edge and its lit face."""
    ry = rx * .38
    return (f'<path d="M{f(cx - rx)} {f(cy)}v{t}a{f(rx)} {f(ry)} 0 0 0 {f(2 * rx)} 0v-{t}Z" fill="#D99A2B" stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{GOLD}" stroke="{NAVY}" stroke-width="1.4"/>'
            f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx * .62)}" ry="{f(ry * .58)}" fill="#FFE58A" stroke="#D99A2B" stroke-width=".9"/>')


def note(cx, by, ang, w=24, h=17):
    """A rupee note standing in the box, its lower end hidden behind the front of the box."""
    return (f'<g transform="rotate({ang} {f(cx)} {f(by)})"><rect x="{f(cx - w / 2)}" y="{f(by - h)}" width="{w}" height="{h + 8}" rx="2" fill="#E3F4EA" stroke="{NAVY}" stroke-width="1.4"/>'
            f'<rect x="{f(cx - w / 2 + 3)}" y="{f(by - h + 3)}" width="{w - 6}" height="{h}" rx="1" fill="none" stroke="{BOX}" stroke-width=".9"/>'
            f'<circle cx="{f(cx)}" cy="{f(by - h / 2 + 1.5)}" r="3.8" fill="#BDE5CF" stroke="{BOX}" stroke-width=".9"/></g>')


def cashbox(fid, cx, base, w=94, bh=40, lid=27, full=True):
    """The firm's cash box, green enamel with a brass lock, the lid open: full of notes and coins, or empty."""
    x0, x1, yt, d = cx - w / 2, cx + w / 2, base - bh, 9          # yt: the front's top edge; d: how deep the opening looks from above
    yb = yt - d
    o = [shadow(cx, base + 1.5, w * .56, 4)]
    o.append(f'<path d="M{f(x0 + 5)} {f(yb)}L{f(x0 + 1)} {f(yb - lid + 5)}Q{f(x0 + 1)} {f(yb - lid)} {f(x0 + 6)} {f(yb - lid)}H{f(x1 - 6)}Q{f(x1 - 1)} {f(yb - lid)} {f(x1 - 1)} {f(yb - lid + 5)}'
             f'L{f(x1 - 5)} {f(yb)}Z" fill="url(#{fid}-lid)" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>')
    o.append(f'<path d="M{f(x0 + 10)} {f(yb - 4)}L{f(x0 + 7.5)} {f(yb - lid + 6)}H{f(x1 - 7.5)}L{f(x1 - 10)} {f(yb - 4)}Z" fill="none" stroke="{BOX_D}" stroke-width="1.3" stroke-linejoin="round" opacity=".75"/>')
    o.append(f'<path d="M{f(x0 + 5)} {f(yb)}H{f(x1 - 5)}L{f(x1)} {f(yt + 2)}H{f(x0)}Z" fill="{BOX_IN}" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>')
    if full:
        o += [note(cx - 26, yt + 1, -17), note(cx - 15, yt + 1, -3), note(cx - 3, yt + 1, 11)]
        o += [coin(cx + 16, yt - 2.5, 8.5), coin(cx + 31, yt - 2, 8), coin(cx + 23, yt - 7, 8.5), coin(cx + 11, yt - 8, 7.5), coin(cx + 26, yt - 12, 7.5)]
    o.append(f'<rect x="{f(x0)}" y="{f(yt)}" width="{w}" height="{bh}" rx="5" fill="url(#{fid}-box)" stroke="{NAVY}" stroke-width="2.2"/>')
    o.append(f'<path d="M{f(x0 + 1.5)} {f(yt + 8)}H{f(x1 - 1.5)}" stroke="{BOX_D}" stroke-width="1.5" opacity=".8"/>')
    o.append(f'<path d="M{f(x0 + 7)} {f(yt + 13)}V{f(base - 8)}" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round" opacity=".4"/>')
    o.append(f'<path d="M{f(x0 + 4)} {f(base - 5)}H{f(x1 - 4)}" stroke="{BOX_IN}" stroke-width="2" stroke-linecap="round" opacity=".35"/>')
    o.append(f'<rect x="{f(cx - 7.5)}" y="{f(yt + 3)}" width="15" height="15" rx="3.5" fill="url(#{fid}-gold)" stroke="{NAVY}" stroke-width="1.6"/>'
             f'<circle cx="{f(cx)}" cy="{f(yt + 9)}" r="2" fill="{NAVY}"/><path d="M{f(cx)} {f(yt + 9)}v5" stroke="{NAVY}" stroke-width="1.8" stroke-linecap="round"/>')
    o += [f'<circle cx="{f(x)}" cy="{f(yt + 4.2)}" r="1.5" fill="#FFE58A" stroke="{NAVY}" stroke-width=".8"/>' for x in (x0 + 7, x1 - 7)]
    return o


def scroll(fid, x, y, w=124, h=84, seal=True):
    """The partnership deed: a parchment scroll with rolled ends, a purple ribbon and seal (the deed is purple through the lesson)."""
    edge = K.mix(C[5], NAVY, .45)
    o = [f'<rect x="{f(x + 3)}" y="{f(y + 8)}" width="{w - 2}" height="{h - 10}" rx="3" fill="{NAVY}" opacity=".10"/>',
         f'<path d="M{f(x + 5)} {f(y + 6)}H{f(x + w - 5)}Q{f(x + w - 3)} {f(y + h / 2)} {f(x + w - 5)} {f(y + h - 6)}H{f(x + 5)}Q{f(x + 7)} {f(y + h / 2)} {f(x + 5)} {f(y + 6)}Z" '
         f'fill="url(#{fid}-paper)" stroke="{edge}" stroke-width="2" stroke-linejoin="round"/>',
         f'<path d="M{f(x + 7)} {f(y + 14.5)}H{f(x + w - 7)}" stroke="{ROLL_D}" stroke-width="3" opacity=".35"/>']
    for yy in (y, y + h - 11):
        o.append(f'<rect x="{f(x)}" y="{f(yy)}" width="{w}" height="11" rx="5.5" fill="url(#{fid}-roll)" stroke="{edge}" stroke-width="2"/>')
        for xx in (x - 2.5, x + w - 2.5):
            o.append(f'<rect x="{f(xx)}" y="{f(yy + .5)}" width="5" height="10" rx="2.4" fill="{MID[5]}" stroke="{edge}" stroke-width="1.6"/>')
    if seal:
        sx, sy = x + w - 19, y + h - 5
        o.append(f'<path d="M{f(sx - 5)} {f(sy + 3)}l-3 13l5 -3l3 4l2 -13zM{f(sx + 5)} {f(sy + 3)}l3 13l-5 -3l-3 4l-2 -13z" fill="{C[5]}" stroke="{edge}" stroke-width="1.3" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="7.6" fill="{MID[5]}" stroke="{edge}" stroke-width="1.8"/><circle cx="{f(sx)}" cy="{f(sy)}" r="4.4" fill="none" stroke="#FFFFFF" stroke-width="1.2" opacity=".75"/>')
    return o


def deed(fid, x, y, w=124, h=84):
    """The deed with its clause written on it."""
    return scroll(fid, x, y, w, h) + [text(x + w / 2, y + 30, 'Deed', 'lb t5'), text(x + w / 2, y + 49, 'Interest on capital', 'lb sm t5'),
                                      text(x + w / 2, y + 67, '@ 10% p.a.', 'lb sm t5')]


def bundles(fid, x0, x1, G, count, n, hh=12.0, d=7.0):
    """A partner's capital as bundles of notes, one bundle = ₹ 1,00,000, stacked on the floor: the height is to scale."""
    edge, side = K.mix(C[n], NAVY, .35), K.mix(C[n], '#FFFFFF', .38)
    jig = (0, 1.4, -1, .6, -1.4, 1, 0, -1.2, 1.2, -.4)
    o = [shadow((x0 + x1) / 2 + 3, G + 1.5, (x1 - x0) * .66, 3.6)]
    for i in range(count):
        a, b, yb, yt = x0 + jig[i % 10], x1 + jig[i % 10], G - i * hh, G - (i + 1) * hh
        o.append(f'<path d="M{f(b)} {f(yb)}V{f(yt)}l{d} -4V{f(yb - 4)}Z" fill="{side}" stroke="{edge}" stroke-width="1.3" stroke-linejoin="round"/>')
        o.append(f'<rect x="{f(a)}" y="{f(yt)}" width="{f(b - a)}" height="{f(hh)}" rx="1.2" fill="url(#{fid}-n{n})" stroke="{edge}" stroke-width="1.5"/>')
        o.append(f'<path d="M{f(a + 3)} {f(yt + hh / 3)}H{f(b - 3)}M{f(a + 3)} {f(yt + 2 * hh / 3)}H{f(b - 3)}" stroke="{edge}" stroke-width=".8" opacity=".45"/>')
        m = (a + b) / 2
        o.append(f'<rect x="{f(m - 5.5)}" y="{f(yt)}" width="11" height="{f(hh)}" fill="#FFFFFF" stroke="{edge}" stroke-width="1.2"/>'
                 f'<path d="M{f(m)} {f(yt + 2.4)}V{f(yt + hh - 2.4)}" stroke="{C[n]}" stroke-width="2.6" stroke-linecap="round"/>')
    a, b, yt = x0 + jig[(count - 1) % 10], x1 + jig[(count - 1) % 10], G - count * hh
    o.append(f'<path d="M{f(a)} {f(yt)}l{d} -4H{f(b + d)}L{f(b)} {f(yt)}Z" fill="{T[n]}" stroke="{edge}" stroke-width="1.4" stroke-linejoin="round"/>')
    m = (a + b) / 2
    o.append(f'<path d="M{f(m - 5.5)} {f(yt)}l{d} -4h11l-{d} 4Z" fill="#FFFFFF" stroke="{edge}" stroke-width="1.1" stroke-linejoin="round"/>')
    return o


def clay_pot(fid, cx, b):
    return [f'<path d="M{f(cx - 6.5)} {f(b - 27)}H{f(cx + 6.5)}L{f(cx + 4.5)} {f(b - 22)}C{f(cx + 15)} {f(b - 19)} {f(cx + 15)} {f(b - 2)} {f(cx + 6)} {f(b)}H{f(cx - 6)}'
            f'C{f(cx - 15)} {f(b - 2)} {f(cx - 15)} {f(b - 19)} {f(cx - 4.5)} {f(b - 22)}Z" fill="url(#{fid}-clay)" stroke="{NAVY}" stroke-width="1.7" stroke-linejoin="round"/>',
            f'<path d="M{f(cx - 11)} {f(b - 12)}l3.6 -3.4l3.7 3.4l3.7 -3.4l3.7 3.4l3.7 -3.4l3.6 3.4" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<path d="M{f(cx - 10.5)} {f(b - 7)}Q{f(cx)} {f(b - 4.5)} {f(cx + 10.5)} {f(b - 7)}" fill="none" stroke="{C[6]}" stroke-width="2" stroke-linecap="round"/>',
            f'<path d="M{f(cx - 7.5)} {f(b - 17)}q-2.5 5 -1 9" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" opacity=".5"/>']


def clay_horse(fid, cx, b):
    """A terracotta toy horse (long neck, upright ears), facing right."""
    g, s = f'fill="url(#{fid}-clay)" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"', []
    for x in (cx - 10.5, cx - 5, cx + 3, cx + 8.5): s.append(f'<rect x="{f(x)}" y="{f(b - 11)}" width="4.4" height="11" rx="1.4" {g}/>')
    s.append(f'<path d="M{f(cx - 12)} {f(b - 17)}q-5 1 -4 8" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linecap="round"/>')
    s.append(f'<path d="M{f(cx + 3.5)} {f(b - 19)}L{f(cx + 7)} {f(b - 35)}l1.2 -5.5l2.6 4.3l2 -4.6l1.2 5.6l6 5.4q.8 3 -2.4 3.4l-5.6 -2.2L{f(cx + 13)} {f(b - 14)}Z" {g}/>')
    s.append(f'<rect x="{f(cx - 13)}" y="{f(b - 21)}" width="27" height="12.5" rx="6" {g}/>')
    s.append(f'<path d="M{f(cx - 4.5)} {f(b - 21)}h9v7q-4.5 2.6 -9 0Z" fill="{MID[1]}" stroke="{NAVY}" stroke-width="1.3" stroke-linejoin="round"/>')
    s.append(f'<circle cx="{f(cx + 14.2)}" cy="{f(b - 33.6)}" r="1" fill="{NAVY}"/><path d="M{f(cx + 7.5)} {f(b - 29)}l4.5 1.6M{f(cx + 6.6)} {f(b - 25)}l5 1.7" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round"/>')
    return s


def clay_doll(fid, cx, b):
    return [f'<path d="M{f(cx - 9.5)} {f(b)}Q{f(cx - 11)} {f(b - 15)} {f(cx - 5)} {f(b - 19)}H{f(cx + 5)}Q{f(cx + 11)} {f(b - 15)} {f(cx + 9.5)} {f(b)}Z" fill="{MID[8]}" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>',
            f'<path d="M{f(cx - 9.8)} {f(b - 6)}Q{f(cx)} {f(b - 3)} {f(cx + 9.8)} {f(b - 6)}" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round"/>',
            ''.join(f'<circle cx="{f(cx + dx)}" cy="{f(b - 12)}" r="1.2" fill="#FFFFFF"/>' for dx in (-4.5, 0, 4.5)),
            f'<circle cx="{f(cx)}" cy="{f(b - 24.5)}" r="6.6" fill="url(#{fid}-clay)" stroke="{NAVY}" stroke-width="1.6"/>',
            f'<path d="M{f(cx - 6.4)} {f(b - 25.5)}a6.6 6.6 0 0 1 12.8 0q-6.4 -4.5 -12.8 0Z" fill="{K.HAIR["black"]}" stroke="{NAVY}" stroke-width="1.2" stroke-linejoin="round"/>',
            f'<circle cx="{f(cx - 2.2)}" cy="{f(b - 23.2)}" r=".9" fill="{NAVY}"/><circle cx="{f(cx + 2.2)}" cy="{f(b - 23.2)}" r=".9" fill="{NAVY}"/>']


def gullak(fid, cx, b, r, n):
    """A clay money pot (gullak) with a coin slot and a painted band in the partner's colour: closed, so nobody sees what is inside."""
    import math
    rx, ry = r, r * .9; cy = b - ry
    P = lambda a, sx: (cx + sx * rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
    (ax, ay), (bx, by) = P(2, 1), P(30, 1); (cx1, cy1), (dx, dy) = P(2, -1), P(30, -1)
    sag = r * .5
    band = (f'M{f(cx1)} {f(cy1)}Q{f(cx)} {f(ay + sag)} {f(ax)} {f(ay)}A{f(rx)} {f(ry)} 0 0 1 {f(bx)} {f(by)}Q{f(cx)} {f(by + sag)} {f(dx)} {f(dy)}A{f(rx)} {f(ry)} 0 0 1 {f(cx1)} {f(cy1)}Z')
    return [shadow(cx, b + 1, r * .9, 3),
            f'<circle cx="{f(cx)}" cy="{f(cy - ry - r * .12)}" r="{f(r * .2)}" fill="url(#{fid}-clay)" stroke="{NAVY}" stroke-width="1.6"/>',
            f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#{fid}-clay)" stroke="{NAVY}" stroke-width="2"/>',
            f'<path d="{band}" fill="{MID[n]}" stroke="{NAVY}" stroke-width="1.3" stroke-linejoin="round"/>',
            f'<path d="M{f(cx - r * .3)} {f(cy - ry * .55)}Q{f(cx)} {f(cy - ry * .47)} {f(cx + r * .3)} {f(cy - ry * .55)}" fill="none" stroke="{NAVY}" stroke-width="2.6" stroke-linecap="round"/>',
            f'<path d="M{f(cx - r * .66)} {f(cy - ry * .42)}q{f(-r * .16)} {f(r * .22)} {f(-r * .1)} {f(r * .44)}" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" opacity=".55"/>']


def partner(who, x, y, h, **kw):
    """Abha (blue kurta, hair in a bun) and Babita (orange kurta, long hair): the same two people in every figure."""
    look = dict(hair='bun', top=1, long_dress=True, skin='medium') if who == 'abha' else dict(hair='long', top=2, long_dress=True, skin='tan', hair_colour='dark')
    look.update(kw); return [shadow(x, y + 1.5, h * .2, 3.2), str(K.person(x, y, h, **look))]


def bar(x0, x1, y, h, n, label='', dash=False, lcls=None):
    cls = f'ln s{n} f{n}' + (' dash' if dash else '')
    out = [f'<rect class="{cls}" x="{f(x0)}" y="{f(y)}" width="{f(x1 - x0)}" height="{h}"/>']
    if label: out.append(text((x0 + x1) / 2, y + h / 2 + 5.5, label, lcls or f'lb sm t{n}'))
    return out


# ---------------------------------------------------------------- firm: the opening picture
def fig_firm():
    H, G = 240, 204                                 # ground line
    k = 120 / capB                                  # bar height per rupee: ₹ 10,00,000 -> 120
    hA, hB = capA * k, capB * k; assert hB == 2 * hA
    b = []
    b.append(part('sign', [f'<path class="ln s7 f7" d="M16 14h18l-2 6q8 6 3 16h-20q-5 -10 3 -16z"/>', text(42, 32, 'Clay toy firm', 'lb', 'start'),
                           f'<path class="ln thin" d="M8 {G}H248"/>'], on=True))
    b.append(part('abha', person(42, G - 66, 1, 'Abha', G + 22)))
    b.append(part('capA', bar(70, 104, G - hA, hA, 1) + [text(87, G - hA - 8, R + inr(capA), 'lb sm t1'), text(87, G + 19, 'capital', 'lb sm t1')]))
    b.append(part('babita', person(150, G - 66, 2, 'Babita', G + 22)))
    b.append(part('capB', bar(180, 214, G - hB, hB, 2) + [text(197, G - hB - 8, R + inr(capB), 'lb sm t2'), text(197, G + 19, 'capital', 'lb sm t2')]))
    b.append(part('deed', deed(266, 12)))
    b.append(part('profit', chest(272, 122)))
    b.append(part('glowB', [f'<rect class="glow" x="176" y="{f(G - hB - 4)}" width="42" height="{f(hB + 4)}" fill="none"/>']))
    return svg('firm', H, "Abha and Babita's clay toy firm: capital ₹ 5,00,000 and ₹ 10,00,000, deed 10% p.a., profit ₹ 90,000", b)


# ---------------------------------------------------------------- due: part (i)
def fig_due():
    H, x0, k = 184, 20, 300 / due                   # ₹ 1,50,000 -> 300 px
    X = lambda v: x0 + v * k
    b = []
    b.append(part('dueT', [text(x0, 17, f'Interest due {R}{inr(due)}', 'lb sm t5', 'start')]))
    b.append(part('dueA', bar(X(0), X(dueA), 23, 26, 1, 'Abha')))
    # s04 pick (predict-then-see): where must the interest allowed stop? p90 = the right end of the profit bar (the answer),
    # p150 = the right end of the due bar. Transparent tap areas, inside parts already shown when the ask opens.
    tap = lambda x, y, w, h, v: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="transparent" data-pick="{v}"/>'
    b.append(part('dueB', bar(X(dueA), X(due), 23, 26, 2, 'Babita') + [tap(X(due) - 20, 18, 40, 34, 'p150')]))
    b.append(part('prof', [text(x0, 70, f'Profit {R}{inr(profit)}', 'lb sm t3', 'start')] + bar(X(0), X(profit), 76, 26, 3)
                  + [tap(X(profit) - 20, 70, 40, 36, 'p90')]))
    b.append(part('short', [f'<rect class="ln dash bad" x="{f(X(profit))}" y="76" width="{f(X(due) - X(profit))}" height="26" fill="none"/>',
                            text((X(profit) + X(due)) / 2, 94.5, f'short {R}{inr(due - profit)}', 'lb sm r')]))
    b.append(part('limit', [f'<path class="ray dash" d="M{f(X(profit))} 54V180"/>', text(X(profit) + 6, 68, 'the limit', 'lb sm r', 'start')]))
    # part (i): two ways to share the ₹ 90,000, chosen in the ask (with a bet): Rohan's (profit ratio 2 : 1) and the ratio of the dues (1 : 2)
    rows = [('rohan', 116, 'Rohan: 2 : 1', Fr(2, 3)), ('dues', 152, 'Split 1 : 2', Fr(1, 3))]
    for v, y, lab, fa in rows:
        a = profit * fa
        b.append(part(v, bar(X(0), X(a), y, 26, 1, inr(a)) + bar(X(a), X(profit), y, 26, 2, inr(profit - a))
                      + [text(X(profit) + 10, y + 19, lab, 'lb sm', 'start')]))
    assert profit * Fr(1, 3) == allowA
    b.append(part('cross', [f'<path class="ray" d="M366 120L384 138M384 120L366 138"/>']))
    b.append(part('tick', [f'<path class="ln good" d="M364 166l7 8l14 -16"/>']))
    return svg('due', H, 'Interest due ₹ 1,50,000 against a profit of ₹ 90,000; two ways to share the ₹ 90,000', b)


# ---------------------------------------------------------------- flow: part (ii)
def fig_flow():
    H, y, h = 134, 14, 66
    boxes = [(8, 3, ['Profit', R + inr(profit)]), (142, 5, ['1st: interest', 'on capital']), (276, 7, ['2nd: the rest', 'shared 2 : 1'])]
    b = []
    for i, (x, n, (l1, l2)) in enumerate(boxes):
        inner = [f'<rect class="ln s{n} f{n}" x="{x}" y="{y}" width="116" height="{h}" rx="10"/>',
                 text(x + 58, y + 28, l1, f'lb t{n}'), text(x + 58, y + 52, l2, f'lb sm t{n}')]
        if i: inner = [f'<path class="ln" d="M{x - 22} {y + h / 2}h16"/><path class="ln" d="M{x - 11} {y + h / 2 - 6}l6 6l-6 6"/>'] + inner
        b.append(part(f'box{i + 1}', inner))
    b.append(part('intAmt', [text(200, 108, f'all {R}{inr(allowA + allowB)}', 'lb t5')]))
    b.append(part('leftNil', [text(334, 108, 'Left: Nil', 'lb g'), f'<path class="ln good" d="M300 118H368"/>']))
    assert allowA + allowB == profit and left2 == 0
    return svg('flow', H, 'Order: profit, then interest on capital, then the rest shared 2 : 1', b)


# ---------------------------------------------------------------- big: part (iii)
def fig_big():
    H, x0, k = 134, 20, 300 / big                   # ₹ 2,40,000 -> 300 px
    X = lambda v: x0 + v * k
    b = []
    b.append(part('pT', [text(x0, 17, f'Profit {R}{inr(big)}', 'lb sm t3', 'start')] + bar(X(0), X(big), 23, 26, 3)))
    b.append(part('iT', [text(x0, 70, f'Full interest {R}{inr(due)} first', 'lb sm t5', 'start')] + bar(X(0), X(dueA), 76, 26, 1, 'Abha') + bar(X(dueA), X(due), 76, 26, 2, 'Babita')))
    b.append(part('rem', bar(X(due), X(big), 76, 26, 7, 'Remaining', dash=True)))
    b.append(part('remAmt', [text((X(due) + X(big)) / 2, 70, R + inr(rem), 'lb sm t7')]))
    # the remaining profit shared 2 : 1, drawn over the remaining piece, the amounts under it
    Z = lambda v: X(due) + v * k
    b.append(part('split', bar(Z(0), Z(remA), 76, 26, 1) + bar(Z(remA), Z(rem), 76, 26, 2)
                  + [f'<path class="ln thin" d="M{f(Z(0))} 106V112H{f(Z(rem))}V106"/>',
                     f'<text class="lb sm" x="{f(Z(rem))}" y="128" text-anchor="end">Remaining 2 : 1 → <tspan class="t1">Abha {inr(remA)}</tspan>, <tspan class="t2">Babita {inr(remB)}</tspan></text>']))
    assert abs((Z(remA) - Z(0)) - 2 * (Z(rem) - Z(remA))) < 1e-9                  # 2 : 1 to scale
    return svg('big', H, 'Profit ₹ 2,40,000: full interest ₹ 1,50,000 first, the remaining ₹ 90,000 shared 2 : 1', b)


# ---------------------------------------------------------------- loss: part (iv)
def fig_loss():
    H = 176
    b = []
    b.append(part('deed', deed(8, 22)))
    b.append(part('box', chest(150, 30, 104, 84, ('Profit', 'none'))))
    b.append(part('lossL', [text(202, 140, f'Loss {R}{inr(30000)}', 'lb r')]))
    b.append(part('abha', person(352, 26, 1, 'Abha', 118)))
    b.append(part('arrow', [f'<path class="ln dash" d="M262 76H318"/><path class="ln" d="M311 70l7 6l-7 6"/>', text(292, 62, 'interest?', 'lb sm t5')]))
    b.append(part('cross', [f'<path class="ray" d="M280 64L304 88M304 64L280 88"/>']))
    b.append(part('nil', [text(292, 112, 'Nil', 'lb g')]))
    return svg('loss', H, 'A loss of ₹ 30,000: the deed says 10% p.a., but there is no profit, so no interest on capital', b)


FIGS = {'firm': fig_firm, 'due': fig_due, 'flow': fig_flow, 'big': fig_big, 'loss': fig_loss}

if __name__ == '__main__':
    out = {}
    for name, fn in FIGS.items():
        s = fn(); out[name] = s
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w').write(s)
        print(f'fig_{name}.svg', len(s), 'chars')
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p))
        L.setdefault('figures', {}).update(out)
        open(p, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('written into lesson.json:', ', '.join(out))
