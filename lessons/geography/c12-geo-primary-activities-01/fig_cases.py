#!/usr/bin/env python3
"""The two cases as one picture, drawn part by part (no answer on it until the asks are done).

Left  · Case 1 · Tenzin: plains, the mountain pastures, the family's tent, its sheep, the summer path up and the winter path down.
Right · Case 2 · Peter: a permanent farm cut into four fenced parcels, cattle only, the meat packed on a ship to other countries.
Name labels ("= nomadic herding", "= ranching") are separate parts, shown only after each ask.

usage: python3 fig_cases.py     writes fig_cases.svg (make_lesson.py reads it into figures.cases)
Colours: green land (3), orange Tenzin's family and summer path (2), crimson cattle (4), gold fence (7), blue sea and ship (1).
Standard library only."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 240

def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')

def sheep(x, y, s=1.0):
    """a sheep facing left: woolly body (three puffs), dark head, two legs"""
    puffs = ''.join(f'<circle cx="{f(x + dx * s)}" cy="{f(y + dy * s)}" r="{f(r * s)}"/>' for dx, dy, r in ((0, 0, 6), (7, -1, 6.5), (13, 0, 6), (6.5, 3, 6)))
    return (f'<g fill="#fff" stroke="#1e2a4a" stroke-width="1.4">{puffs}</g>'
            f'<ellipse cx="{f(x - 6 * s)}" cy="{f(y - 2 * s)}" rx="{f(3.6 * s)}" ry="{f(3 * s)}" fill="#1e2a4a"/>'
            f'<path d="M{f(x + 2 * s)} {f(y + 7 * s)}v{f(5 * s)}M{f(x + 11 * s)} {f(y + 7 * s)}v{f(5 * s)}" stroke="#1e2a4a" stroke-width="1.8"/>')

def cow(x, y):
    """a cow facing right, body crimson-brown with a white patch"""
    return (f'<rect class="s4 f4" x="{x}" y="{y}" width="26" height="13" rx="5" stroke-width="1.8"/>'
            f'<ellipse cx="{x + 12}" cy="{y + 5}" rx="4" ry="3" fill="#fff"/>'
            f'<rect class="s4 f4" x="{x + 24}" y="{y - 5}" width="9" height="8" rx="3" stroke-width="1.8"/>'
            f'<path d="M{x + 26} {y - 5}l-2 -4M{x + 31} {y - 5}l2 -4" stroke="#1e2a4a" stroke-width="1.6"/>'
            f'<path d="M{x + 4} {y + 13}v6M{x + 21} {y + 13}v6" stroke="#1e2a4a" stroke-width="2"/>')

def person(x, y, c):
    return (f'<circle cx="{x}" cy="{y}" r="4" class="s2 f2" stroke-width="1.6"/>'
            f'<path d="M{x} {y + 4}v11M{x} {y + 7}l-5 5M{x} {y + 7}l5 5M{x} {y + 15}l-4 7M{x} {y + 15}l4 7" stroke="{c}" stroke-width="2" fill="none"/>')

GROUND = 190
parts = []
# ---------- Case 1 (x 8 .. 194)
parts.append(f'<text class="lb sm b" x="12" y="24">Case 1 · Tenzin</text>')
import math
def head(p, c, cls, size=10):
    """an arrowhead at p pointing away from c"""
    ux, uy = p[0] - c[0], p[1] - c[1]; l = math.hypot(ux, uy); ux, uy = ux / l, uy / l
    a = (p[0] - size * ux + size * .5 * uy, p[1] - size * uy - size * .5 * ux); b = (p[0] - size * ux - size * .5 * uy, p[1] - size * uy + size * .5 * ux)
    return f'<path d="M{f(p[0])} {f(p[1])} L{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])} Z" class="{cls}"/>'
PEAK = (152, 52)
parts.append(f'<g data-p="land"><path class="ln f3" d="M98 {GROUND} L{PEAK[0]} {PEAK[1]} L196 {GROUND} Z"/>'
             f'<path d="M141 74 L152 52 L163 74 L157 70 L152 77 L147 70 Z" fill="#fff" stroke="#1e2a4a" stroke-width="1.2"/>'
             f'<rect class="f3" x="8" y="{GROUND - 18}" width="100" height="18"/><path class="ln" d="M8 {GROUND}H196"/>'
             f'<text class="lb sm t3" x="12" y="{GROUND + 20}">plains</text>'
             f'<text class="lb sm t3" x="56" y="58">pastures</text><path class="ln thin s3" d="M112 62 L128 90"/></g>')
parts.append(f'<g data-p="family"><path class="ln s2 f2" d="M16 {GROUND - 2} L30 {GROUND - 28} L44 {GROUND - 2} Z"/>'
             f'<path d="M30 {GROUND - 28}V{GROUND - 2}" stroke="#1e2a4a" stroke-width="1.4"/>{person(54, GROUND - 26, "#1e2a4a")}</g>')
parts.append(f'<g data-p="sheep">{sheep(72, GROUND - 10, .9)}{sheep(92, GROUND - 12, .9)}{sheep(132, 100, .8)}</g>')
# the two paths: summer up (orange, flowing), winter down (navy dashed)
U0, U1, U2, U3 = (62, 160), (74, 120), (96, 100), (122, 94)
D0, D1, D2, D3 = (146, 118), (140, 140), (128, 158), (110, 170)
parts.append(f'<g data-p="path"><path class="flow2 dr" pathLength="1" d="M{U0[0]} {U0[1]} C {U1[0]} {U1[1]}, {U2[0]} {U2[1]}, {U3[0]} {U3[1]}" fill="none" stroke-width="3"/>'
             + head(U3, U2, 'f2 s2', 11) +
             f'<text class="lb sm t2" x="14" y="122">summer</text>'
             f'<path class="ln dash" d="M{D0[0]} {D0[1]} C {D1[0]} {D1[1]}, {D2[0]} {D2[1]}, {D3[0]} {D3[1]}" fill="none"/>'
             + head(D3, D2, '', 10).replace('class=""', 'fill="#1e2a4a"') +
             f'<text class="lb sm b" x="148" y="160">winter</text></g>')
parts.append(f'<g data-p="name1"><rect class="hi" x="8" y="{H - 20}" width="182" height="16" rx="4" opacity=".55"/>'
             f'<text class="lb sm g" x="14" y="{H - 7}">= nomadic herding</text></g>')
# divider
parts.append(f'<path class="ln thin dash" d="M200 12V{H - 8}" data-on=""/>')
# ---------- Case 2 (x 206 .. 392)
parts.append(f'<text class="lb sm b" x="210" y="24">Case 2 · Peter</text>')
gx, gy, cw, ch = 210, 40, 58, 66
fence = ''.join(f'<rect x="{gx + c * cw}" y="{gy + r * ch}" width="{cw}" height="{ch}" class="f3" stroke="none"/>' for r in range(2) for c in range(2))
lines = ''.join(f'<path class="ln s7 bold" d="M{gx} {gy + r * ch}H{gx + 2 * cw}"/>' for r in range(3)) + ''.join(f'<path class="ln s7 bold" d="M{gx + c * cw} {gy}V{gy + 2 * ch}"/>' for c in range(3))
posts = ''.join(f'<rect x="{gx + c * cw / 2 - 2}" y="{gy + r * ch / 2 - 2}" width="4" height="4" class="f7 s7"/>' for r in range(5) for c in range(5) if r % 2 == 0 or c % 2 == 0)
parts.append(f'<g data-p="fence">{fence}{lines}{posts}<text class="lb sm t7" x="{gx}" y="{gy + 2 * ch + 20}">fenced parcels</text></g>')
parts.append(f'<g data-p="cattle">{cow(gx + 10, gy + 28)}{cow(gx + cw + 12, gy + ch + 30)}{cow(gx + 14, gy + ch + 22)}</g>')
sx = 340
parts.append(f'<g data-p="export"><path class="flow1" d="M{gx + 2 * cw + 2} {gy + 100} C 340 130, 350 140, 360 150" fill="none" stroke-width="3"/>'
             f'<rect x="{sx + 8}" y="138" width="16" height="12" class="s4 f4"/><text class="lb sm t4" x="{sx - 6}" y="132">meat</text>'
             f'<path class="ln s1 f1" d="M{sx - 4} 150 H392 L384 166 H{sx + 4} Z"/>'
             f'<path class="ln s1 thin" d="M{sx - 6} 176 q6 -5 12 0 t12 0 t12 0 t12 0"/>'
             f'<text class="lb sm t1" x="{sx - 8}" y="192">to other</text><text class="lb sm t1" x="{sx - 8}" y="209">countries</text></g>')
parts.append(f'<g data-p="name2"><rect class="hi" x="206" y="{H - 20}" width="186" height="16" rx="4" opacity=".55"/>'
             f'<text class="lb sm g" x="212" y="{H - 7}">= ranching</text></g>')

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       f'aria-label="Case 1: Tenzin\'s family with its sheep moves between the plains and the mountain pastures. Case 2: Peter\'s cattle in fenced parcels, meat shipped to other countries.">'
       + ''.join(parts) + '</svg>')
open(os.path.join(HERE, 'fig_cases.svg'), 'w').write(svg)
print('fig_cases.svg', len(svg), 'chars')
