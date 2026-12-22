#!/usr/bin/env python3
"""Figures for c12-geo-human-settlements-01 (India, trends of urbanisation 1901-1951, NCERT Table 2.1).

Three figures, one per part, the same colour for the same column everywhere:
  towns = 1 blue · urban people = 2 orange · share of total population (the level) = 3 green · decennial growth = 5 purple

  level (4.1)  the level of urbanisation in 1901 and 1951 as two bars, and the 6.45 percentage points between them
               (drawn inside the copy after the student's subtraction; no parts). fig_cols, the four column pictures, is kept
               below but no longer used: rules version 2 cut that ask.
  ba    (4.2)  1901 -> 1911 before/after: towns fell by 12, urban people rose by 0.35 per cent
               and the level of urbanisation fell (10.84 to 10.29 per cent)
               parts: hd (year heads, data-on) · tw (towns row) · twd (-12) · pp (urban population row) · ppu (+0.35 %) · lv (level row) · lvd (-0.55)
  gr    (4.3)  decennial growth 1911 to 1951 as rising bars, then the towns 1,815 -> 2,843 (the reason)
               parts: ax (axis, data-on) · g11 g21 g31 g41 g51 (bars) · tr (trend arrow) · nt (new towns note)

Every number is taken from the table in lesson.json and checked here.
usage: python3 fig_settlements.py           check and write fig_*.svg
       python3 fig_settlements.py --write   also put them into lesson.json as figures.cols / ba / gr
Standard library only."""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, 'lesson.json')))
ROWS = [[c.split('|')[-1].strip('[]') for c in r] for r in L['question']['table']['rows']]
YEAR = [int(r[0]) for r in ROWS]
TOWNS = {int(r[0]): int(r[1].replace(',', '')) for r in ROWS}
POP = {int(r[0]): float(r[2].replace(',', '')) for r in ROWS}
LVL = {int(r[0]): float(r[3]) for r in ROWS}
GRO = {int(r[0]): float(r[4]) for r in ROWS if r[4] != '-'}

# ---- the facts the figures show
assert round(LVL[1951] - LVL[1901], 2) == 6.45
assert TOWNS[1911] - TOWNS[1901] == -12
assert POP[1911] > POP[1901] and round((POP[1911] - POP[1901]) / POP[1901] * 100, 2) == 0.35
assert all(GRO[a] < GRO[b] for a, b in zip(range(1911, 1951, 10), range(1921, 1961, 10)))   # rose every decade
assert TOWNS[1911] == 1815 and TOWNS[1951] == 2843


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(name, h, label, body):
    return (f'<svg viewBox="0 0 400 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + ''.join(body) + '</svg>')


# ---- small pictures, drawn around a centre (cx, cy)
def houses(cx, cy, c=1, s=1.0):
    out = []
    for dx, hh in ((-20, 16), (0, 22), (20, 14)):
        x, w = cx + dx * s - 8 * s, 16 * s; y0 = cy + 14 * s
        out.append(f'<path class="ln s{c} f{c}" d="M{f(x)} {f(y0)}V{f(y0 - hh * s)}L{f(x + w / 2)} {f(y0 - hh * s - 9 * s)}L{f(x + w)} {f(y0 - hh * s)}V{f(y0)}Z"/>')
    out.append(f'<path class="ln" d="M{f(cx - 34 * s)} {f(cy + 14 * s)}H{f(cx + 34 * s)}"/>')
    return ''.join(out)

def people(cx, cy, c=2, s=1.0):
    out = []
    for dx, sc in ((-18, .85), (0, 1.0), (18, .85)):
        x = cx + dx * s; k = s * sc; top = cy - 12 * k
        out.append(f'<circle class="ln s{c} f{c}" cx="{f(x)}" cy="{f(top)}" r="{f(6 * k)}"/>'
                   f'<path class="ln s{c} f{c}" d="M{f(x - 8 * k)} {f(cy + 16 * k)}V{f(cy + 3 * k)}Q{f(x)} {f(cy - 6 * k)} {f(x + 8 * k)} {f(cy + 3 * k)}V{f(cy + 16 * k)}Z"/>')
    return ''.join(out)

def pie(cx, cy, r=20, c=3, share=.17):
    import math
    a = 2 * math.pi * share; x1, y1 = cx + r * math.sin(a), cy - r * math.cos(a)
    return (f'<circle class="ln" cx="{f(cx)}" cy="{f(cy)}" r="{r}" fill="#fff"/>'
            f'<path class="ln s{c} f{c}" d="M{f(cx)} {f(cy)}V{f(cy - r)}A{r} {r} 0 0 1 {f(x1)} {f(y1)}Z"/>')

def bars_up(cx, cy, c=5):
    out = []
    for i, hh in enumerate((10, 20, 32)):
        x = cx - 24 + i * 17
        out.append(f'<rect class="ln s{c} f{c}" x="{x}" y="{cy + 16 - hh}" width="12" height="{hh}"/>')
    out.append(f'<path class="ln s{c}" d="M{cx - 26} {cy + 2}L{cx + 22} {cy - 22}"/><path class="t{c}" d="M{cx + 26} {cy - 25}l-10 1l5 7z"/>')
    return ''.join(out)


# ================================================================ cols (4.1)
def fig_cols():
    H = 228; b = []
    tiles = [('T', 'cT', 1, 'Towns', 'count', houses), ('P', 'cP', 2, 'Urban', 'people', people),
             ('S', 'cS', 3, 'Share of', 'total %', None), ('G', 'cG', 5, 'Growth', 'in 10 years', None)]
    for i, (v, p, c, l1, l2, draw) in enumerate(tiles):
        x = 8 + i * 98; cx = x + 43
        pic = draw(cx, 40, c) if draw else (pie(cx, 40, 21, c, LVL[1951] / 100) if v == 'S' else bars_up(cx, 42, c))
        b.append(f'<g data-p="{p}" data-pick="{v}">'
                 f'<rect class="ln thin s{c}" x="{x}" y="8" width="86" height="114" rx="12" fill="#fff"/>{pic}'
                 f'<text class="lb sm t{c}" x="{cx}" y="92" text-anchor="middle">{l1}</text>'
                 f'<text class="lb sm t{c}" x="{cx}" y="110" text-anchor="middle">{l2}</text>'
                 f'<rect x="{x}" y="8" width="86" height="114" fill="transparent"/></g>')
    # the level in 1901 and 1951, on one scale: 0 to 20 per cent
    x0, k = 62, 14.0                                       # 1 per cent = 14 units
    for p, yr, y in (('b01', 1901, 146), ('b51', 1951, 200)):
        w = LVL[yr] * k
        b.append(f'<g data-p="{p}"><text class="lb sm" x="{x0 - 8}" y="{y + 13}" text-anchor="end">{yr}</text>'
                 f'<rect class="ln s3 f3" x="{x0}" y="{y}" width="{f(w)}" height="18" rx="3"/>'
                 f'<text class="lb sm t3" x="{f(x0 + w + 6)}" y="{y + 14}">{LVL[yr]:.2f} %</text></g>')
    xa, xb = x0 + LVL[1901] * k, x0 + LVL[1951] * k
    b.append(f'<g data-p="gap"><path class="ln dash" d="M{f(xa)} {146}V{220}"/>'
             f'<path class="ln s3 bold" d="M{f(xa)} {184}H{f(xb)}"/>'
             f'<path class="t3" d="M{f(xb)} {184}l-9 -5v10z"/>'
             f'<text class="lb sm t3" x="{f(xa - 6)}" y="{190}" text-anchor="end">+{LVL[1951] - LVL[1901]:.2f} points</text></g>')
    assert xb + 6 + 62 < 392, 'the 1951 label runs off the figure'
    return svg('cols', H, 'Four columns of the table as pictures: towns, urban people, share of total population, growth in ten years', b)



# ---- a figure drawn inside the copy ("draw") sits outside the pinned-figure styles: write the colours in as attributes too
C = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0'}
TINT = {1: '#DCEBF8', 2: '#FDEBD3', 3: '#DDF2E6', 4: '#FBE1E4', 5: '#ECE3F7'}
NAVY, RED, GREEN = '#1B2A4E', '#D7332F', '#14833F'
def inline(svg_text):
    import re
    def fix(m):
        tag, attrs = m.group(1), m.group(2)
        cm = re.search(r'class="([^"]*)"', attrs)
        if not cm: return m.group(0)
        k = cm.group(1).split(); a = {}
        if 'ln' in k: a.update({'fill': 'none', 'stroke': NAVY, 'stroke-width': '1.6' if 'thin' in k else '2.6', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'})
        if 'lb' in k: a.update({'font-family': "'Caveat Brush', Caveat, cursive", 'font-size': '15' if 'sm' in k else '19', 'fill': NAVY})
        for t in k:
            if len(t) == 2 and t[1].isdigit():
                n = int(t[1])
                if t[0] == 's': a['stroke'] = C[n]
                if t[0] == 'f': a['fill'] = TINT[n]
                if t[0] == 't': a['fill'] = C[n]
        if 'g' in k: a['fill'] = GREEN
        if 'r' in k: a['fill'] = RED
        if 'good' in k: a['stroke'] = GREEN
        if 'bad' in k: a['stroke'] = RED
        attrs = re.sub(r'\s(fill|stroke)="[^"]*"', '', attrs)
        return f'<{tag}{attrs}' + ''.join(f' {x}="{v}"' for x, v in a.items())
    return re.sub(r'<(path|text|circle|rect)((?:\s[^>]*?)?)(?=\s*/?>)', fix, svg_text)

# ================================================================ ba (4.2)
def fig_ba():
    """1901 -> 1911 in three rows of the table: towns (fell), urban population (rose), level of urbanisation (fell).
    Each row has its label on the left, the two figures, and a reserved column on the right for its change (shown later)."""
    H = 182; b = []
    X1, X2, XB = 164, 276, 352
    b.append(f'<g data-p="hd" data-on><text class="lb" x="{X1}" y="24" text-anchor="middle">1901</text>'
             f'<text class="lb" x="{X2}" y="24" text-anchor="middle">1911</text>'
             f'<path class="ln thin" d="M8 34H392"/></g>')
    def row(p, badge, y, c, l1, l2, v1, v2, good, btxt, unit=''):
        arrow = f'<path class="ln s{c}" d="M{X1 + 46} {y}H{X2 - 52}"/><path class="t{c}" d="M{X2 - 46} {y}l-9 -5v10z"/>'
        out = (f'<g data-p="{p}"><text class="lb sm t{c}" x="60" y="{y - 3}" text-anchor="middle">{l1}</text>'
               + (f'<text class="lb sm t{c}" x="60" y="{y + 14}" text-anchor="middle">{l2}</text>' if l2 else '')
               + f'<text class="lb t{c}" x="{X1}" y="{y + 6}" text-anchor="middle">{v1}</text>{arrow}'
               + f'<text class="lb t{c}" x="{X2}" y="{y + 6}" text-anchor="middle">{v2}</text></g>')
        tone = 'g' if good else 'r'
        sym = (f'<path class="ln good" d="M{XB - 26} {y + 8}V{y - 10}"/><path fill="#2e9e5b" d="M{XB - 26} {y - 16}l-6 9h12z"/>' if good
               else f'<path class="ln bad" d="M{XB - 26} {y - 12}V{y + 6}"/><path fill="#d6453d" d="M{XB - 26} {y + 12}l-6 -9h12z"/>')
        # a change with a unit word ("points") is written on two lines, so that it cannot be read as a per cent
        out += (f'<g data-p="{badge}">{sym}<text class="lb sm {tone}" x="{XB - 16}" y="{y + (0 if unit else 5)}">{btxt}</text>'
                + (f'<text class="lb sm {tone}" x="{XB - 16}" y="{y + 15}">{unit}</text>' if unit else '') + '</g>')
        assert not unit or y + 15 + 5 < H, (p, 'the unit runs off the figure')
        # nothing touches: the two figures, the arrow between them and the change on the right keep clear of each other
        assert len(v1) * 4.6 + 6 < 46 and len(v2) * 4.6 + 6 < 46, (p, 'a figure runs into its arrow')
        assert X2 + len(v2) * 4.6 + 6 < XB - 32, (p, 'the 1911 figure runs into the change')
        assert XB - 16 + max(len(btxt), len(unit)) * 6.6 < 396, (p, 'the change runs off the figure')
        return out
    b.append(row('tw', 'twd', 62, 1, 'Towns/UAs', '', f'{TOWNS[1901]:,}', f'{TOWNS[1911]:,}', False, f'−{TOWNS[1901] - TOWNS[1911]}'))
    g = round((POP[1911] - POP[1901]) / POP[1901] * 100, 2)
    b.append(row('pp', 'ppu', 110, 2, 'Urban population', '(thousand)', f'{POP[1901]:,.1f}', f'{POP[1911]:,.1f}', True, f'+{g}%'))
    d = round(LVL[1911] - LVL[1901], 2); assert d == -0.55
    b.append(row('lv', 'lvd', 158, 3, 'Level of', 'urbanisation', f'{LVL[1901]:.2f}%', f'{LVL[1911]:.2f}%', False, f'−{abs(d):.2f}', 'points'))
    return inline(svg('ba', H, '1901 to 1911: the towns fell by 12, the urban population rose by 0.35 per cent, the level of urbanisation fell from 10.84 to 10.29 per cent', b))


# ================================================================ gr (4.3)
def fig_gr():
    H = 148; b = []
    base, top = 122, 24; k = (base - top) / GRO[1951]          # 41.42 per cent fills the height
    xs = {yr: 120 + i * 64 for i, yr in enumerate(range(1911, 1961, 10))}
    b.append(f'<g data-p="ax" data-on><path class="ln" d="M90 {base}H392"/>'
             f'<text class="lb t5" x="10" y="20">Decennial</text><text class="lb t5" x="10" y="40">growth (%)</text>'
             + ''.join(f'<text class="lb sm" x="{x}" y="{base + 20}" text-anchor="middle">{yr}</text>' for yr, x in xs.items()) + '</g>')
    for yr, x in xs.items():
        hh = max(GRO[yr] * k, 2.5)
        b.append(f'<g data-p="g{str(yr)[2:]}"><rect class="ln s5 f5" x="{x - 20}" y="{f(base - hh)}" width="40" height="{f(hh)}" rx="3"/>'
                 f'<text class="lb sm t5" x="{x}" y="{f(base - hh - 7)}" text-anchor="middle">{GRO[yr]:g}</text></g>')
    import math
    (ax_, ay_), (bx_, by_) = (110, 92), (318, 16)
    for yr in (1921, 1931, 1941):                             # the arrow passes above the bar labels it crosses
        x = xs[yr]; yl = ay_ + (by_ - ay_) * (x - ax_) / (bx_ - ax_); assert yl < base - GRO[yr] * k - 7 - 16, yr
    assert ay_ < base - 2.5 - 7 - 16                           # and starts above the 1911 label
    a = math.atan2(by_ - ay_, bx_ - ax_); hx = [bx_ + 12 * math.cos(a), by_ + 12 * math.sin(a)]
    assert hx[0] + 7 < xs[1951] - 22, 'the arrow head runs into the 1951 label'
    assert ax_ > 10 + 90, 'the arrow runs into the title (left, two lines, x 10 to about 95)'
    assert by_ - 12 * abs(math.sin(a)) - 7 > 0, 'the arrow head leaves the figure'
    l1 = (bx_ + 7 * math.cos(a + 2.2), by_ + 7 * math.sin(a + 2.2)); l2 = (bx_ + 7 * math.cos(a - 2.2), by_ + 7 * math.sin(a - 2.2))
    b.append(f'<g data-p="tr"><path class="ln s5 dash bold" d="M{ax_} {ay_}L{bx_} {by_}"/>'
             f'<path class="t5" d="M{f(hx[0])} {f(hx[1])}L{f(l1[0])} {f(l1[1])}L{f(l2[0])} {f(l2[1])}Z"/></g>')
    # the reason (towns 1,815 to 2,843) in the empty corner left of the 1911 bar, under the trend line's start
    b.append(f'<g data-p="nt">'                                      # rules 2: no decorative icon, the three lines of text only
             f'<text class="lb sm t1" x="10" y="98">Towns</text>'
             f'<text class="lb sm t1" x="10" y="114">{TOWNS[1911]:,} to</text>'
             f'<text class="lb sm t1" x="10" y="130">{TOWNS[1951]:,}</text></g>')
    return svg('gr', H, 'Decennial growth of urban population rising every decade from 1911 to 1951', b)


# ================================================================ level (4.1), rules version 2
def fig_level():
    """The level of urbanisation in 1901 and 1951 as two bars on one scale, and the gap between them in percentage points.
    Drawn inside the copy (a "draw" item) after the student has done the subtraction: it is the picture of the working line."""
    H = 92; b = []
    x0, k = 50, 12.5                                       # 1 per cent = 12.5 units
    for yr, y in ((1901, 8), (1951, 62)):
        w = LVL[yr] * k
        b.append(f'<text class="lb sm" x="{x0 - 8}" y="{y + 13}" text-anchor="end">{yr}</text>'
                 f'<rect class="ln s3 f3" x="{x0}" y="{y}" width="{f(w)}" height="18" rx="3"/>'
                 f'<text class="lb sm t3" x="{f(x0 + w + 6)}" y="{y + 14}">{LVL[yr]:.2f} per cent</text>')
    xa, xb = x0 + LVL[1901] * k, x0 + LVL[1951] * k
    gap = f'+{LVL[1951] - LVL[1901]:.2f} percentage points'
    b.append(f'<path class="ln dash" d="M{f(xa)} 8V84"/>'
             f'<path class="ln s3 bold" d="M{f(xa)} 46H{f(xb)}"/>'
             f'<path class="t3" d="M{f(xb)} 46l-9 -5v10z"/>'
             f'<text class="lb sm t3" x="{f(xa - 6)}" y="51" text-anchor="end">{gap}</text>')
    assert gap == '+6.45 percentage points'
    assert xb + 6 + 14 * 6.4 < 396, 'the 1951 label runs off the figure'
    assert xa - 6 - len(gap) * 6.4 > 2, 'the gap label runs off the figure'
    return inline(svg('level', H, 'Level of urbanisation: 10.84 per cent in 1901, 17.29 per cent in 1951, a rise of 6.45 percentage points', b))


# rules version 2 (21 December 2026): the four column pictures (fig_cols, a pick ask) are no longer in the lesson; "level" keeps only its two bars.
FIGS = {'level': fig_level(), 'ba': fig_ba(), 'gr': fig_gr()}
for n, s in FIGS.items():
    open(os.path.join(HERE, f'fig_{n}.svg'), 'w').write(s)
    print(f'fig_{n}.svg  {len(s)} chars')
if '--write' in sys.argv:
    L.setdefault('figures', {}).update(FIGS)
    json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
    print('lesson.json: figures', ', '.join(FIGS))
