#!/usr/bin/env python3
"""Figures for the visual rework of c12-chem-solutions-01 (visual-first.md).

  bench  the opening picture: the three vessels of the question, drawn part by part as Sir tells the story
         v1 (i) ethanoic acid in benzene, teal 6 · v2 (ii) K2SO4 in 2 L of water, blue 1, formula purple 5
         temp  thermometer of (ii) with 25 °C, crimson 4 · v3 (iii) sulphur in benzene, gold 7 · drop  thermometer of (iii), down 0.512 K
  ions   part (ii): the 2 L beaker (blue 1) at 25 °C / 298 K (crimson 4)
         bk beaker + liquid · vol "2 L" mark (data-pick vol) · salt one K2SO4 (purple 5) · tC / tK the thermometer label before
         and after the kelvin step (data-pick temp) · ions 2 K+ (orange 2) + 1 SO4 2- (green 3) (data-pick ions) · lbl "3 particles, i = 3"
  s8     part (iii): the beaker of sulphur in benzene (gold 7) and a zoom on one S_x molecule
         bk3 beaker · drop thermometer, down 0.512 K · zoom the dashed zoom on one molecule · q "S_x : 256 g mol^{−1}" (before the s10 ask)
         ring, atoms the S8 crown, 8 atoms of 32 · lbl "8 × 32 = 256 : S_8" (green 3), both only after the s10 ask

Drawn as real things (figure polish): glass vessels with a rim, a shine and graduations, liquids with a lit surface, glass
thermometers with a mercury column, a wooden bench against a tiled lab wall (part `lab`, there from the start), a K2SO4 crystal,
ions and sulphur atoms as shaded balls, the zoom as a lens. Gradients live in each figure's <defs>, ids prefixed with its name.

usage: python3 fig_visual.py           check and write fig_bench.svg, fig_ions.svg, fig_s8.svg
       python3 fig_visual.py --write   also put them into lesson.json → figures
Standard library only. Labels are >= 15 px; every coordinate is inside the 8 px margin (checked)."""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W = 400
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
CW = {19: 8.6, 17: 7.7, 15: 6.8}     # rough Caveat letter width per font size (for the margin check)
boxes = []                           # (x0, x1, y0, y1) of every label, for the margin check


def chem(s, size=19):
    """K_2SO_4, SO_4^{2−}, K^+ → text with tspans: subscripts 15 px 5 down, superscripts 15 px 8 up; baseline restored."""
    out, i, n = [], 0, 0
    toks = re.findall(r'_\{[^}]*\}|_.|\^\{[^}]*\}|\^.|[^_^]+', s)
    for t in toks:
        if t[0] in '_^':
            body = t[2:-1] if t[1] == '{' else t[1:]
            dy = 5 if t[0] == '_' else -8
            out.append(f'<tspan dy="{dy}" style="font-size:15px">{body}</tspan><tspan dy="{-dy}">​</tspan>')
        else:
            out.append(t)
    return ''.join(out)


def plain_len(s):
    return len(re.sub(r'[_^{}]', '', s))


def text(s, x, y, cls='lb', anchor='middle', size=19, extra=''):
    w = plain_len(s) * CW[size]
    x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
    boxes.append((x0, x0 + w, y - size * 0.8, y + size * 0.3, s))
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}"{extra}>{chem(s, size)}</text>'


# ---------------------------------------------------------------- colours (mirror pipeline/player/blocks.css) and small helpers
NAVY, WHITE = '#1B2A4E', '#FFFFFF'
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0', 6: '#0E8C8C', 7: '#B8860B', 8: '#C2459A'}
T = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 4: '#FBE1E4', 5: '#ECE3F7', 6: '#D8F1F0', 7: '#FBF0CF', 8: '#F8DFEF'}
WOOD, WOOD_L, WOOD_D = '#E3B982', '#F1D3A6', '#B98755'
SULPHUR = [(0, '#FFF9D6'), (.5, '#FBE27A'), (1, '#EDBE2F')]          # sulphur is yellow: its grains, its atoms, its solution


def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; B = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))


def lin(i, stops, x1=0, y1=0, x2=0, y2=1):
    return (f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>')


def rad(i, stops, cx=.36, cy=.3, r=.8):
    return (f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>')


def defs(pre, liquids=(), balls=()):
    """the gradients of one figure: a liquid per palette colour, a shaded ball per colour, glass, mercury, wood, wall"""
    d = [lin(f'{pre}-liq{n}', [(0, '#FCF3CC'), (1, '#F1D77E')] if n == 7 else [(0, mix(T[n], C[n], .10)), (1, mix(T[n], C[n], .42))]) for n in liquids]
    d += [rad(f'{pre}-ball{n}', SULPHUR if n == 7 else [(0, WHITE), (.45, T[n]), (1, mix(T[n], C[n], .45))]) for n in balls]
    d += [rad(f'{pre}-hg', [(0, '#F7A3AE'), (.5, C[4]), (1, mix(C[4], NAVY, .35))]),
          lin(f'{pre}-wood', [(0, WOOD_L), (1, WOOD)]),
          lin(f'{pre}-wall', [(0, '#F3F8FC'), (1, '#E4EEF7')]),
          lin(f'{pre}-glass', [(0, '#FFFFFF'), (.5, '#F2F8FC'), (1, '#DCEAF4')], 0, 0, 1, 0)]
    return '<defs>' + ''.join(d) + '</defs>'


def lab(pre, H, yb, x0=4, x1=396, thin=False):
    return ''      # 21 Dec 2026 (teachers): no setting; every shape in a figure carries information from the question


def lab_old(pre, H, yb, x0=4, x1=396, thin=False):
    """the setting, there from the start: a tiled lab wall and a wooden bench whose top the vessels stand on (their base at yb)"""
    wt, ya, yf, yk = (4, yb - 8, yb + 4, yb + 8) if thin else (4, yb - 9, yb + 6, yb + 12)                    # wall top; bench: back edge, front edge, bottom of its front face
    o = [f'<rect x="{x0}" y="{wt}" width="{x1 - x0}" height="{ya - wt + 4}" rx="10" fill="url(#{pre}-wall)"/>']
    tiles = ''.join(f'M{x} {wt + 2}V{ya}' for x in range(x0 + 44, x1 - 10, 44)) + ''.join(f'M{x0 + 2} {y}H{x1 - 2}' for y in range(wt + 36, ya - 8, 36))
    o.append(f'<path d="{tiles}" fill="none" stroke="#FFFFFF" stroke-width="1.6" opacity=".9"/>')
    o.append(f'<path d="M{x0 + 10} {ya}H{x1 - 10}L{x1} {yf}H{x0}Z" fill="url(#{pre}-wood)"/>')                      # the bench top, seen a little from above
    grain = ''.join(f'M{x0 + 30 + 74 * k} {ya + 4 + (k % 2) * 4}q22 -2.5 46 0' for k in range(5))
    o.append(f'<path d="{grain}" fill="none" stroke="{WOOD_D}" stroke-width="1" opacity=".55" stroke-linecap="round"/>')
    o.append(f'<path d="M{x0 + 10} {ya}H{x1 - 10}" fill="none" stroke="{WHITE}" stroke-width="1.4" opacity=".8"/>')
    o.append(f'<path d="M{x0} {yf}H{x1}V{yk - 2}Q{x1} {yk} {x1 - 2} {yk}H{x0 + 2}Q{x0} {yk} {x0} {yk - 2}Z" fill="{WOOD_D}"/>')   # its front face
    o.append(f'<path d="M{x0} {yf}H{x1}" fill="none" stroke="{mix(WOOD_D, NAVY, .35)}" stroke-width="1.2"/>')
    return '<g data-p="lab" data-on="">' + ''.join(o) + '</g>'


def beaker(pre, x0, x1, yt, yb, lvl, n, marks=True):
    """a glass beaker standing on the bench: flared rim, liquid of palette colour n up to lvl with a lit surface, shine, graduations"""
    cx, rx = (x0 + x1) / 2, (x1 - x0) / 2
    o = [f'<path d="M{x0} {yt + 4}V{yb - 9}Q{x0} {yb} {x0 + 9} {yb}H{x1 - 9}Q{x1} {yb} {x1} {yb - 9}V{yt + 4}Z" fill="url(#{pre}-glass)" opacity=".7"/>',
         f'<path d="M{x0 + 2} {lvl}V{yb - 9}Q{x0 + 2} {yb - 2} {x0 + 9} {yb - 2}H{x1 - 9}Q{x1 - 2} {yb - 2} {x1 - 2} {yb - 9}V{lvl}Z" fill="url(#{pre}-liq{n})"/>',
         f'<ellipse cx="{f(cx)}" cy="{lvl}" rx="{f(rx - 2)}" ry="3.2" fill="{mix(T[n], WHITE, .45)}" stroke="{mix(C[n], WHITE, .45)}" stroke-width="1.1"/>']
    if marks:
        ys = [yt + 14 + 13 * k for k in range(int((yb - yt - 30) // 13) + 1)]
        o.append(f'<path d="' + ''.join(f'M{x1 - 3} {y}h{-9 if k % 2 == 0 else -5}' for k, y in enumerate(ys))
                 + f'" fill="none" stroke="{mix(C[n], NAVY, .3)}" stroke-width="1.1" opacity=".6" stroke-linecap="round"/>')
    o.append(f'<path d="M{x0 + 7} {yt + 13}V{yb - 20}" fill="none" stroke="{WHITE}" stroke-width="4" stroke-linecap="round" opacity=".85"/>')
    o.append(f'<path d="M{x0 + 13} {yt + 19}V{yt + 34}" fill="none" stroke="{WHITE}" stroke-width="2" stroke-linecap="round" opacity=".8"/>')
    o.append(f'<ellipse class="ln thin" cx="{f(cx)}" cy="{yt + 1}" rx="{f(rx + 3.5)}" ry="2.8" style="fill:{WHITE};fill-opacity:.6"/>')   # the open mouth
    o.append(f'<path class="ln" style="stroke-width:2.2" d="M{x0 - 5} {yt - 1}Q{x0} {yt} {x0} {yt + 6}V{yb - 9}Q{x0} {yb} {x0 + 9} {yb}H{x1 - 9}'
             f'Q{x1} {yb} {x1} {yb - 9}V{yt + 6}Q{x1} {yt} {x1 + 4} {yt}"/>')
    return ''.join(o)


def flask(pre, cx, yt, ys, yb, hn, hb, lvl, n):
    """a conical flask: neck (half-width hn) from yt to the shoulder ys, cone to the base (half-width hb) at yb; liquid n up to lvl"""
    yc = yb - 4                                                         # where the cone meets the rounded base
    hw = lambda y: hn + (hb - hn) * (y - ys) / (yc - ys)
    o = [f'<ellipse cx="{f(cx + 2)}" cy="{f(yb + 1)}" rx="{f(hb + 6)}" ry="4.2" fill="{NAVY}" opacity=".16"/>',
         f'<path d="M{f(cx - hn)} {yt}V{ys}L{f(cx - hb)} {yc}Q{f(cx - hb - 2)} {yb} {f(cx - hb + 4)} {yb}H{f(cx + hb - 4)}Q{f(cx + hb + 2)} {yb} {f(cx + hb)} {yc}L{f(cx + hn)} {ys}V{yt}Z" '
         f'fill="url(#{pre}-glass)" opacity=".7"/>',
         f'<path d="M{f(cx - hw(lvl) + 2)} {lvl}L{f(cx - hb + 2)} {yc}Q{f(cx - hb)} {yb - 2} {f(cx - hb + 5)} {yb - 2}H{f(cx + hb - 5)}Q{f(cx + hb)} {yb - 2} {f(cx + hb - 2)} {yc}L{f(cx + hw(lvl) - 2)} {lvl}Z" '
         f'fill="url(#{pre}-liq{n})"/>',
         f'<ellipse cx="{f(cx)}" cy="{lvl}" rx="{f(hw(lvl) - 2)}" ry="3" fill="{mix(T[n], WHITE, .45)}" stroke="{mix(C[n], WHITE, .45)}" stroke-width="1.1"/>']
    # the shine along the left slope, and one on the neck
    a, b = (cx - hw(ys + 14) + 6, ys + 14), (cx - hw(yc - 14) + 7, yc - 14)
    o.append(f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" fill="none" stroke="{WHITE}" stroke-width="4" stroke-linecap="round" opacity=".85"/>')
    o.append(f'<path d="M{f(cx - hn + 4)} {yt + 8}V{ys - 4}" fill="none" stroke="{WHITE}" stroke-width="2.4" stroke-linecap="round" opacity=".9"/>')
    o.append(f'<path d="' + ''.join(f'M{f(cx + hw(y) - 4)} {y}h{-8 if k % 2 == 0 else -5}' for k, y in enumerate(range(ys + 16, yc - 6, 12)))
             + f'" fill="none" stroke="{mix(C[n], NAVY, .3)}" stroke-width="1.1" opacity=".6" stroke-linecap="round"/>')
    o.append(f'<path class="ln" style="stroke-width:2.2" d="M{f(cx - hn)} {yt + 2}V{ys}L{f(cx - hb)} {yc}Q{f(cx - hb - 2)} {yb} {f(cx - hb + 4)} {yb}H{f(cx + hb - 4)}'
             f'Q{f(cx + hb + 2)} {yb} {f(cx + hb)} {yc}L{f(cx + hn)} {ys}V{yt + 2}"/>')
    o.append(f'<rect class="ln" style="stroke-width:2;fill:#F4F9FC" x="{f(cx - hn - 3)}" y="{yt - 3}" width="{f(2 * hn + 6)}" height="6" rx="3"/>')   # the lip
    return ''.join(o)


def grains(pre, pts, n, r=3.5):
    """small shaded grains of solute in the liquid"""
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{pre}-ball{n})" stroke="{C[n]}" stroke-width="1.5"/>' for x, y in pts)


def thermo(pre, x, y0, y1, top):
    """a glass thermometer: stem from y0 down to its bulb at y1, the mercury column up to `top`, a scale on the stem"""
    yj = y1 - 6.1                                                       # where the 3.5-wide stem meets the bulb of radius 7
    o = [f'<path class="ln" style="stroke-width:1.6;fill:#FDFEFF" d="M{f(x - 3.5)} {f(y0 + 3.5)}A3.5 3.5 0 0 1 {f(x + 3.5)} {f(y0 + 3.5)}V{f(yj)}'
         f'A7 7 0 1 1 {f(x - 3.5)} {f(yj)}Z"/>',
         f'<circle cx="{f(x)}" cy="{f(y1)}" r="5.2" fill="url(#{pre}-hg)"/>',
         f'<path d="M{f(x)} {f(y1 - 4)}V{f(top)}" fill="none" stroke="{C[4]}" stroke-width="2.6" stroke-linecap="round"/>',
         f'<path d="' + ''.join(f'M{f(x + 3.5)} {y}h{-3.4 if k % 2 == 0 else -2.2}' for k, y in enumerate(range(int(y0 + 10), int(y1 - 14), 7)))
         + f'" fill="none" stroke="{NAVY}" stroke-width=".9" opacity=".75"/>',
         f'<circle cx="{f(x - 2)}" cy="{f(y1 - 2.2)}" r="1.5" fill="{WHITE}" opacity=".85"/>']
    return ''.join(o)


def down_arrow(x, y0, y1):
    return f'<path class="ln s4" style="stroke-width:3" d="M{x} {y0}V{y1 - 1}M{x - 6} {y1 - 8}L{x} {y1}L{x + 6} {y1 - 8}"/>'


def bench():
    H = 200; boxes.clear(); pre = 'bench'
    # (i) conical flask on the bench, teal liquid
    v1 = ('<g data-p="v1">' + flask(pre, 70, 36, 64, 140, 8, 46, 100, 6) + grains(pre, [(52, 120), (70, 128), (88, 116)], 6, 3.6)
          + text('(i) ethanoic acid', 70, 170, 'lb sm t6', size=15) + text('in benzene', 70, 188, 'lb sm t6', size=15) + '</g>')
    # (ii) beaker of water, blue; the salt purple (a few crystals at the bottom)
    crystals = ''.join(f'<path d="M{x} {y}l4 -4.5l5 1.5l1 4l-4 3.5l-5 -1Z" fill="{mix(T[5], WHITE, .3)}" stroke="{C[5]}" stroke-width="1.2" stroke-linejoin="round"/>'
                       for x, y in [(160, 133), (172, 135), (214, 134)])
    v2 = ('<g data-p="v2">' + beaker(pre, 150, 250, 38, 140, 66, 1, marks=False) + crystals
          + f'<path class="ln s1 thin" d="M152 66H164"/>' + text('2 litres', 166, 90, 'lb t1', anchor='start')
          + text('K_2SO_4', 192, 122, 'lb t5') + text('(ii) K_2SO_4', 200, 170, 'lb sm t5', size=15) + text('in water', 200, 188, 'lb sm t1', size=15) + '</g>')
    temp = f'<g data-p="temp">{thermo(pre, 234, 30, 124, 58)}' + text('25 °C', 234, 22, 'lb t4') + '</g>'
    # (iii) beaker of benzene with sulphur, gold
    v3 = ('<g data-p="v3">' + beaker(pre, 290, 370, 38, 140, 80, 7, marks=False) + grains(pre, [(304, 122), (318, 106), (326, 128), (310, 133)], 7)
          + text('(iii) sulphur', 330, 170, 'lb sm t7', size=15) + text('in benzene', 330, 188, 'lb sm t7', size=15) + '</g>')
    drop = (f'<g data-p="drop">{thermo(pre, 352, 30, 124, 92)}' + down_arrow(336, 10, 29) + text('0.512 K', 326, 22, 'lb t4', anchor='end') + '</g>')
    svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three vessels on a lab bench: ethanoic acid in benzene, '
           f'K2SO4 in 2 L of water at 25 degrees Celsius, and sulphur in benzene whose freezing point drops by 0.512 K">'
           + defs(pre, liquids=(1, 6, 7), balls=(6, 7)) + lab(pre, H, 140) + f'{v1}{v2}{temp}{v3}{drop}</svg>')
    return svg, H, ['v1', 'v2', 'temp', 'v3', 'drop']


def ions():
    H = 190; boxes.clear(); pre = 'ions'
    bk = '<g data-p="bk">' + beaker(pre, 30, 210, 28, 160, 58, 1, marks=False) + '</g>'
    vol = (f'<g data-p="vol" data-pick="vol"><path class="ln s1" d="M32 58H48"/>' + text('2 litres', 42, 50, 'lb t1', anchor='start')
           + '<rect x="32" y="28" width="86" height="36" fill="transparent"/></g>')
    # one K2SO4: a cut crystal, purple, with a lit top face
    X0, X1, Y0, Y1, cy = 78, 162, 98, 136, 117
    outer = [(X0, cy), (X0 + 13, Y0), (X1 - 13, Y0), (X1, cy), (X1 - 13, Y1), (X0 + 13, Y1)]
    inner = [(X0 + 9, cy), (X0 + 18, Y0 + 6), (X1 - 18, Y0 + 6), (X1 - 9, cy), (X1 - 18, Y1 - 6), (X0 + 18, Y1 - 6)]
    P = lambda pts: 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'
    salt = ('<g data-p="salt">'
            f'<path class="dep" d="{P(outer)}" fill="url(#{pre}-cry)"/>'
            f'<path d="{P([outer[1], outer[2], inner[2], inner[1]])}" fill="{WHITE}" opacity=".7"/>'
            f'<path d="{P([outer[4], outer[5], inner[5], inner[4]])}" fill="{C[5]}" opacity=".22"/>'
            f'<path d="{P(inner)}" fill="{mix(T[5], WHITE, .55)}"/>'
            f'<path class="ln thin s5" style="stroke-width:1.2" d="{P(inner)}' + ''.join(f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}' for a, b in zip(outer, inner)) + '"/>'
            f'<path class="ln s5" style="stroke-width:2.2" d="{P(outer)}"/>'
            + text('K_2SO_4', 120, 123, 'lb t5') + '</g>')
    ball = lambda x, y, r, n: (f'<ellipse cx="{x + 1.5}" cy="{y + r - 1}" rx="{f(r * .8)}" ry="3" fill="{NAVY}" opacity=".12"/>'
                               f'<circle class="ln s{n}" style="stroke-width:2.2;fill:url(#{pre}-ball{n})" cx="{x}" cy="{y}" r="{r}"/>'
                               f'<path d="M{f(x - r * .55)} {f(y - r * .35)}Q{f(x - r * .45)} {f(y - r * .68)} {f(x - r * .1)} {f(y - r * .72)}" fill="none" stroke="{WHITE}" '
                               f'stroke-width="{f(max(2, r * .14))}" stroke-linecap="round"/>')
    K = lambda x, y: ball(x, y, 17, 2) + text('K^+', x - 3, y + 6, 'lb t2')
    ion = (f'<g data-p="ions" data-pick="ions">' + K(70, 88) + K(150, 88)
           + ball(110, 126, 28, 3) + text('SO_4^{2−}', 106, 132, 'lb t3')
           + '<rect x="50" y="68" width="122" height="88" fill="transparent"/></g>')
    th = f'<g data-p="th">{thermo(pre, 190, 16, 144, 44)}</g>'
    tC = f'<g data-p="tC" data-pick="temp">' + text('25 °C', 222, 44, 'lb t4', anchor='start') + '<rect x="176" y="14" width="96" height="44" fill="transparent"/></g>'
    tK = f'<g data-p="tK" data-pick="temp">' + text('298 K', 222, 44, 'lb t4', anchor='start') + '<rect x="176" y="14" width="96" height="44" fill="transparent"/></g>'
    lbl = f'<g data-p="lbl">' + text('3 particles', 232, 112, 'lb t3', anchor='start') + text('i = 3', 232, 144, 'lb t3', anchor='start') + '</g>'
    cry = lin(f'{pre}-cry', [(0, mix(T[5], WHITE, .2)), (1, mix(T[5], C[5], .4))])
    svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A beaker of 2 L of K2SO4 solution on a lab bench; '
           f'one K2SO4 gives two K+ ions and one sulphate ion">' + defs(pre, liquids=(1,), balls=(2, 3)).replace('</defs>', cry + '</defs>')
           + lab(pre, H, 160) + f'{bk}{vol}{salt}{ion}{th}{tC}{tK}{lbl}</svg>')
    return svg, H, ['bk', 'vol', 'salt', 'ions', 'th', 'tC', 'tK', 'lbl']


CROWN = dict(cx=235, cy=86, R=62, k=0.65, up=4, r=11)


def crown_pts():
    c = CROWN
    return [(c['cx'] + c['R'] * math.cos(math.radians(45 * j)),
             c['cy'] + c['k'] * c['R'] * math.sin(math.radians(45 * j)) + (c['up'] if j % 2 else -c['up'])) for j in range(8)]


def s8():
    """part (iii): the beaker of sulphur in benzene (gold, as in the opening) and a lens on one S_x molecule: 8 atoms of 32, the crown ring"""
    H = 186; boxes.clear(); P = crown_pts(); pre = 's8'; cx, cy = CROWN['cx'], CROWN['cy']
    dots = [(56, 100), (52, 127), (67, 133), (84, 126), (76, 106)]
    bk = '<g data-p="bk3">' + beaker(pre, 18, 96, 38, 140, 74, 7, marks=False) + grains(pre, dots, 7) + '</g>'
    drop = (f'<g data-p="drop">{thermo(pre, 34, 30, 124, 92)}' + down_arrow(58, 10, 29) + text('0.512 K', 68, 22, 'lb t4', anchor='start') + '</g>')
    zx, zy = dots[-1]
    zoom = (f'<g data-p="zoom"><path d="M{zx + 7} {zy - 6}L150 52L150 122L{zx + 7} {zy + 6}Z" fill="#F3D56A" opacity=".22"/>'
            f'<path class="ln thin dash s7" d="M{zx + 7} {zy - 6}L150 52M{zx + 7} {zy + 6}L150 122"/>'
            f'<circle class="ln s7" style="stroke-width:2.2;fill:#FFFFFF;fill-opacity:.35" cx="{zx}" cy="{zy}" r="9"/>'
            f'<ellipse class="dep" cx="{cx}" cy="{cy}" rx="88" ry="64" fill="url(#{pre}-lens)"/>'
            f'<ellipse class="ln s7" style="stroke-width:3" cx="{cx}" cy="{cy}" rx="88" ry="64"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="84" ry="60" fill="none" stroke="{WHITE}" stroke-width="2" opacity=".9"/>'
            f'<path d="M{cx - 70} {cy - 22}Q{cx - 58} {cy - 46} {cx - 34} {cy - 53}" fill="none" stroke="{WHITE}" stroke-width="3.4" stroke-linecap="round" opacity=".95"/></g>')
    q = '<g data-p="q">' + text('S_x : 256 g mol^{−1}', cx, cy + 7, 'lb t7') + '</g>'
    order = sorted(range(8), key=lambda j: P[j][1])                     # the far (upper) atoms first, so the near ones sit in front
    bond = lambda a, b: (f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" fill="none" stroke="{mix(C[7], NAVY, .15)}" stroke-width="6.4" stroke-linecap="round"/>'
                         f'<path d="M{f(a[0])} {f(a[1] - 1)}L{f(b[0])} {f(b[1] - 1)}" fill="none" stroke="#F3D56A" stroke-width="2.6" stroke-linecap="round"/>')
    ring = '<g data-p="ring">' + ''.join(bond(P[j], P[(j + 1) % 8]) for j in order) + '</g>'
    atom = lambda x, y: (f'<ellipse cx="{f(x + 1.5)}" cy="{f(y + 10)}" rx="9" ry="2.6" fill="{NAVY}" opacity=".13"/>'
                         f'<circle class="ln s7" style="stroke-width:2;fill:url(#{pre}-S)" cx="{f(x)}" cy="{f(y)}" r="{CROWN["r"]}"/>'
                         f'<path d="M{f(x - 6.4)} {f(y - 3.6)}Q{f(x - 5)} {f(y - 7.4)} {f(x - 1)} {f(y - 8)}" fill="none" stroke="{WHITE}" stroke-width="1.8" stroke-linecap="round"/>'
                         + text('S', x, y + 5.5, 'lb sm', size=15))
    atoms = '<g data-p="atoms">' + ''.join(atom(*P[j]) for j in order) + '</g>'
    lbl = '<g data-p="lbl">' + text('8 × 32 = 256 : S_8', cx, 174, 'lb t3') + '</g>'
    extra = (rad(f'{pre}-lens', [(0, '#FFFFFF'), (.7, '#FFFBEA'), (1, '#FBF0CF')], .5, .45, .62)
             + rad(f'{pre}-S', SULPHUR))
    svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Sulphur in benzene on a lab bench; one sulphur molecule '
           f'under a lens: a ring of eight atoms of 32 each, 256 in all">' + defs(pre, liquids=(7,), balls=(7,)).replace('</defs>', extra + '</defs>')
           + lab(pre, H, 140, thin=True) + f'{bk}{drop}{zoom}{q}{ring}{atoms}{lbl}</svg>')
    return svg, H, ['bk3', 'drop', 'zoom', 'q', 'ring', 'atoms', 'lbl']


def check(name, svg, H, parts):
    bad = []; ok = lambda c, m: None if c else bad.append(f'{name}: {m}')
    ok(150 <= H <= 240, 'height 150..240')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'no scripts or links')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'English only')
    names = re.findall(r'data-p="([^"]+)"', svg); ok(names == parts, f'parts {names}')
    for x0, x1, y0, y1, s in boxes:
        ok(x0 >= 8 and x1 <= W - 8 and y0 >= 6 and y1 <= H - 6, f'label "{s}" inside the margin ({x0:.0f}..{x1:.0f}, {y0:.0f}..{y1:.0f})')
    for m in re.finditer(r'font-size:(\d+)px', svg): ok(int(m.group(1)) >= 15, 'text >= 15 px')
    return bad


if __name__ == '__main__':
    out, bad = {}, []
    for name, fn in (('bench', bench), ('ions', ions), ('s8', s8)):
        svg, H, parts = fn(); bad += check(name, svg, H, parts); out[name] = svg
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w').write(svg + '\n')
    # chemistry: K2SO4 → 2 K+ + SO4 2− is 3 particles; S8: 8 × 32 = 256 = the lesson's M2
    ok = lambda c, m: None if c else bad.append(m)
    ok(out['ions'].count('fill:url(#ions-ball2)') == 2 and out['ions'].count('fill:url(#ions-ball3)') == 1, '2 K+ and 1 sulphate')
    ok(len(crown_pts()) * 32 == round(5.12 * 25.6 * 1000 / (0.512 * 1000)), '8 × 32 = M2 = 256')
    P = crown_pts(); ok(min(math.dist(P[j], P[(j + 1) % 8]) for j in range(8)) > 2 * CROWN['r'] + 4, 'S atoms do not overlap')
    if bad: print('\n'.join('FAIL: ' + b for b in bad)); sys.exit(1)
    print('checks pass; wrote fig_bench.svg, fig_ions.svg, fig_s8.svg')
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p))
        L['figures'].update(out); json.dump(L, open(p, 'w'), ensure_ascii=False, indent=1); open(p, 'a').write('\n')
        print('figures bench, ions, s8 written into lesson.json')
