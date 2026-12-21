#!/usr/bin/env python3
"""Figure `story` for c12-geo-world-population-01: Country Z as a picture, drawn part by part while Sir tells the case.

usage: python3 lessons/geography/c12-geo-world-population-01/fig_story.py     # checks, writes fig_story.svg (make_lesson.py reads it)

Parts, in the order Sir names them (each keeps its colour for the whole lesson):
  ground   the ground line                                          (data-on)
  city     three tall buildings with windows, "Urbanised"   teal   (colour 6)
  school   a school with a roof and an open book, "Literate"  purple (colour 5)
  family   two parents and one child, "Small family"          orange (colour 2)
  steady   a small population card with a level arrow, "Almost stable"   green (colour 3)
Nothing on it about births, deaths or the curve: the picture tells the case, the curve answers it.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 180
TOP = 30            # nothing is drawn above y = 34: the view starts at 30, so the picture is 150 high
GY = 140.0            # ground
LY = 166.0            # label baseline
f1 = lambda v: f'{v:.1f}'
parts = []

parts.append(f'<path data-p="ground" data-on class="ln thin" d="M8 {f1(GY)}H392"/>')

# city: three buildings, windows in rows
def building(x, top, w):
    s = f'<rect class="ln s6 f6" x="{f1(x)}" y="{f1(top)}" width="{f1(w)}" height="{f1(GY - top)}" rx="2"/>'
    cols = max(2, int((w - 6) // 9))
    gap = (w - cols * 5) / (cols + 1)
    y = top + 7
    while y + 6 < GY - 6:
        for c in range(cols):
            s += f'<rect x="{f1(x + gap + c * (5 + gap))}" y="{f1(y)}" width="5" height="6" fill="#ffffff"/>'
        y += 12
    return s
city = building(14, 62, 26) + building(44, 38, 30) + building(78, 76, 22)
parts.append(f'<g data-p="city" class="dep">{city}<text class="lb sm t6" x="57" y="{f1(LY)}" text-anchor="middle">Urbanised</text></g>')

# school: body, roof, door, open book on the wall
sx0, sx1 = 120.0, 188.0
school = (f'<path class="ln s5 f5" d="M{f1(sx0 - 8)} 78L{f1((sx0 + sx1) / 2)} 50L{f1(sx1 + 8)} 78Z"/>'
          f'<rect class="ln s5 f5" x="{f1(sx0)}" y="78" width="{f1(sx1 - sx0)}" height="{f1(GY - 78)}"/>'
          f'<rect class="ln s5" x="{f1((sx0 + sx1) / 2 - 8)}" y="{f1(GY - 26)}" width="16" height="26" fill="#ffffff"/>'
          # open book: two pages meeting at the spine
          f'<path class="ln s5" d="M{f1((sx0 + sx1) / 2)} 90Q{f1((sx0 + sx1) / 2 - 10)} 85 {f1((sx0 + sx1) / 2 - 20)} 88V103'
          f'Q{f1((sx0 + sx1) / 2 - 10)} 100 {f1((sx0 + sx1) / 2)} 105Q{f1((sx0 + sx1) / 2 + 10)} 100 {f1((sx0 + sx1) / 2 + 20)} 103V88'
          f'Q{f1((sx0 + sx1) / 2 + 10)} 85 {f1((sx0 + sx1) / 2)} 90V105" fill="#ffffff"/>')
parts.append(f'<g data-p="school" class="dep">{school}<text class="lb sm t5" x="{f1((sx0 + sx1) / 2)}" y="{f1(LY)}" text-anchor="middle">Literate</text></g>')

# family: two parents, one child
def person(x, head_r, top):
    hy = top + head_r
    body_top = hy + head_r + 3
    hw = head_r * 1.25
    return (f'<circle class="ln s2 f2" cx="{f1(x)}" cy="{f1(hy)}" r="{f1(head_r)}"/>'
            f'<path class="ln s2 f2" d="M{f1(x - hw)} {f1(GY)}V{f1(body_top + hw)}Q{f1(x - hw)} {f1(body_top)} {f1(x)} {f1(body_top)}'
            f'Q{f1(x + hw)} {f1(body_top)} {f1(x + hw)} {f1(body_top + hw)}V{f1(GY)}Z"/>')
fam = person(216, 10, 76) + person(246, 10, 80) + person(272, 7, 106)
parts.append(f'<g data-p="family" class="dep">{fam}<text class="lb sm t2" x="244" y="{f1(LY)}" text-anchor="middle">Small family</text></g>')

# steady: a card with three small heads and a level arrow under them
cx0, cx1, cy0, cy1 = 306.0, 380.0, 70.0, 132.0
heads = ''.join(f'<circle class="s3 f3" cx="{f1(x)}" cy="88" r="5" style="stroke-width:2"/>' for x in (327, 343, 359))
steady = (f'<rect class="ln s3 f3" x="{f1(cx0)}" y="{f1(cy0)}" width="{f1(cx1 - cx0)}" height="{f1(cy1 - cy0)}" rx="8"/>'
          + heads +
          f'<path class="ln s3 bold" d="M318 112H364"/><path class="ln s3 f3" d="M360 106L370 112L360 118Z" style="fill:currentColor"/>')
parts.append(f'<g data-p="steady">{steady}<text class="lb sm t3" x="343" y="{f1(LY)}" text-anchor="middle">Almost stable</text></g>')

svg = (f'<svg viewBox="0 {TOP} {W} {H - TOP}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="Country Z: a city, a school, a small family and a population that stays almost the same">'
       + ''.join(parts) + '</svg>')

def check():
    bad = []
    ok = lambda c, m: None if c else bad.append(m)
    ok(not re.search(r'<script|\son\w+=|foreignObject|href', svg), 'script or outside link')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'Devanagari on the figure')
    names = re.findall(r'data-p="([^"]+)"', svg)
    ok(names == ['ground', 'city', 'school', 'family', 'steady'], f'parts: {names}')
    texts = re.findall(r'>([^<>]+)</text>', svg)
    ok(not re.search(r'\b(birth|death|rate|stage)\b|\d', ' '.join(texts), re.I), 'the picture must not answer the question')
    # labels inside the canvas (about 7.5 px a character at 15 px handwriting)
    for m in re.finditer(r'<text class="lb sm[^"]*" x="([\d.]+)" y="([\d.]+)" text-anchor="middle">([^<]+)<', svg):
        x, y, t = float(m.group(1)), float(m.group(2)), m.group(3)
        half = len(t) * 7.5 / 2
        ok(x - half >= 8 and x + half <= W - 8 and y <= H - 8, f'label "{t}" leaves the canvas')
    print('parts:', ' '.join(names)); print('labels:', ', '.join(texts))
    if bad: print('FAILED:\n  ' + '\n  '.join(bad)); sys.exit(1)
    print('all checks pass')

check()
open(os.path.join(HERE, 'fig_story.svg'), 'w').write(svg + '\n')
print('wrote fig_story.svg', len(svg), 'bytes')
