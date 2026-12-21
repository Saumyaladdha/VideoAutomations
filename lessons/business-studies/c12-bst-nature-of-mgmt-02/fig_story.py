#!/usr/bin/env python3
"""The case as a three-panel story strip: Sana and Mihir's startup 'Quick Solutions' over two years.
Each panel is a small scene drawn with the scene kit (pipeline/tools/scene.py): a room with a wall, a window and a wooden desk,
people with faces behind their laptops, and under the desk what the case says about that moment.

  panel 1  Day 1       the two founders at their laptops in a small room; Revenue bar = Costs bar (revenue just covers the costs)
  panel 2  Slowly      the same two, happy, five stars for the software; Revenue bar longer than the Costs bar ("started making profits")
  panel 3  2 years on  a bigger office with a city window, two new people, three apps, a crowd of customers
                       (the case: hired more employees, expanded their product line, customer base increased manifold)
Under each panel a hidden label (Survival / Profit / Growth) that the lesson shows only after the student names it.
Parts are revealed in the order Sir tells the story. Each panel is a tap area (data-pick p1, p2, p3).

Parts (the names the lesson uses, unchanged): f1 f2 f3 (the rooms; f2 and f3 also carry the time arrows), sana, mihir, bars1,
duo2, bars2, team3, prod3, cust3, gl1 gl2 gl3 (the panel being taught), lab1 lab2 lab3 (the objective names).

usage: python3 fig_story.py            check the drawing and write fig_story.svg
       python3 fig_story.py --write    also put it into lesson.json as figures.story
Standard library only."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

W, H = 400, 216
PW, GAP, X0, TOP, PH = 124, 6, 8, 6, 176          # panel width, gap, first x, top, panel height
XS = [X0 + i * (PW + GAP) for i in range(3)]      # 8, 138, 268 -> right edge 392 (8 px margin)
BOT = TOP + PH                                    # 182
DESK = 81                                         # the top of the desk in every panel
NAME_Y = 101                                      # the names under the desk
CW15 = 6.6                                        # about one character of the handwriting font at 15 px
NAVY = K.NAVY

def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')

DEFS = ('<defs>'
        '<linearGradient id="story-wall1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3DC"/><stop offset="1" stop-color="#FBDDB8"/></linearGradient>'
        '<linearGradient id="story-wall2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EAF6EE"/><stop offset="1" stop-color="#C9E8D6"/></linearGradient>'
        '<linearGradient id="story-wall3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EFE9FA"/><stop offset="1" stop-color="#D6C8F0"/></linearGradient>'
        '<linearGradient id="story-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD3F7"/><stop offset="1" stop-color="#E6F5FE"/></linearGradient>'
        '<linearGradient id="story-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0CC9C"/><stop offset="1" stop-color="#C6935C"/></linearGradient>'
        '<linearGradient id="story-steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F6FA"/><stop offset="1" stop-color="#AEB8C8"/></linearGradient>'
        '<linearGradient id="story-rev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9F0DA"/><stop offset="1" stop-color="#63C395"/></linearGradient>'
        '<linearGradient id="story-cost" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBD3D9"/><stop offset="1" stop-color="#E77F90"/></linearGradient>'
        '<linearGradient id="story-gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0B0"/><stop offset="1" stop-color="#F2BE32"/></linearGradient>'
        '</defs>')


# ---------------------------------------------------------------- the pieces of a scene
def room(X, n, title, blue):
    """The room of one panel: paper below, a wall in soft colour above, the desk across; the panel's outline and its tap area."""
    o = [f'<rect x="{X}" y="{TOP}" width="{PW}" height="{PH}" rx="10" fill="#FFFEFA"/>',
         f'<path d="M{X} {DESK}V{TOP + 10}Q{X} {TOP} {X + 10} {TOP}H{X + PW - 10}Q{X + PW} {TOP} {X + PW} {TOP + 10}V{DESK}Z" fill="url(#story-wall{n})"/>']
    if n < 3:                                     # the small first room: a few bricks showing, one small window
        brick = '#EBC79C' if n == 1 else '#A9D6BC'
        o.append(f'<path d="M{X + 8} 40h9m3 0h7M{X + 11} 46h10M{X + 98} 36h10m3 0h6M{X + 102} 42h11M{X + 6} 70h8M{X + 108} 68h9" '
                 f'fill="none" stroke="{brick}" stroke-width="1.6" stroke-linecap="round"/>')
        wx, wy, ww, wh = X + 52, 36, 20, 26
        o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="2.5" fill="url(#story-sky)" stroke="{NAVY}" stroke-width="1.6"/>'
                 + (f'<circle cx="{wx + 13.5}" cy="{wy + 7.5}" r="3.6" fill="#FFD54F" stroke="#D97706" stroke-width="1"/>' if n == 2 else
                    f'<path d="M{wx + 4} {wy + 10}q1-4 5-3q3-3 6 1q3 0 2 3z" fill="#fff"/>')
                 + f'<path d="M{wx + ww / 2} {wy}v{wh}M{wx} {wy + wh / 2}h{ww}" stroke="{NAVY}" stroke-width="1.3"/>'
                 f'<rect x="{wx - 2.5}" y="{wy + wh - 1}" width="{ww + 5}" height="3" rx="1.5" fill="#fff" stroke="{NAVY}" stroke-width="1.2"/>')
    else:                                         # the new office: a wide window on the city
        wx, wy, ww, wh = X + 9, 33, PW - 18, 27
        towers = [(3, 14, 11, '#A9C6E8'), (16, 8, 13, '#8FB4DF'), (31, 17, 10, '#B9D2EE'), (43, 5, 14, '#7FA8D8'), (59, 13, 12, '#A9C6E8'),
                  (73, 9, 11, '#8FB4DF'), (86, 16, 13, '#B9D2EE')]
        city = ''.join(f'<rect x="{wx + a}" y="{wy + t}" width="{w}" height="{wh - t}" fill="{c}"/>' for a, t, w, c in towers)
        lit = ''.join(f'<rect x="{wx + a + dx}" y="{wy + t + dy}" width="2.4" height="2.6" fill="#FFF6C9"/>'
                      for a, t, w, c in towers[1::2] for dx in (2.5, 7) for dy in (3, 8))
        o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="3" fill="url(#story-sky)"/>'
                 f'<circle cx="{wx + 96}" cy="{wy + 7}" r="4" fill="#FFD54F" stroke="#D97706" stroke-width="1"/>{city}{lit}'
                 f'<path d="M{wx + ww / 3} {wy}v{wh}M{wx + 2 * ww / 3} {wy}v{wh}" stroke="{NAVY}" stroke-width="1.3"/>'
                 f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="3" fill="none" stroke="{NAVY}" stroke-width="1.6"/>')
    # the desk: a wooden top with grain, a darker front edge and a soft shadow on the paper below
    o.append(f'<rect x="{X + 1}" y="{DESK + 6.5}" width="{PW - 2}" height="4" fill="#1B2A4E" opacity=".08"/>'
             f'<rect x="{X}" y="{DESK}" width="{PW}" height="7" fill="url(#story-wood)" stroke="{NAVY}" stroke-width="1.5"/>'
             f'<path d="M{X + 10} {DESK + 2.6}h22m9 0h31m8 0h24M{X + 22} {DESK + 4.6}h30m12 0h36" fill="none" stroke="#B98755" stroke-width=".9" stroke-linecap="round" opacity=".8"/>')
    o.append(f'<text class="lb sm{" b" if blue else ""}" x="{f(X + PW / 2)}" y="{TOP + 19}" text-anchor="middle">{title}</text>')
    o.append(f'<rect class="ln thin" x="{X}" y="{TOP}" width="{PW}" height="{PH}" rx="10"/>'
             f'<rect x="{X}" y="{TOP}" width="{PW}" height="{PH}" fill="transparent"/>')
    return f'<g data-p="f{n}" data-pick="p{n}" class="dep">' + ''.join(o) + '</g>'

def laptop(cx, w=23, h=10.5):
    """a laptop seen from behind its lid, standing on the desk"""
    return (f'<rect x="{f(cx - w / 2)}" y="{f(DESK - h)}" width="{f(w)}" height="{f(h)}" rx="2" fill="url(#story-steel)" stroke="{NAVY}" stroke-width="1.5"/>'
            f'<circle cx="{f(cx)}" cy="{f(DESK - h / 2)}" r="1.7" fill="#fff" stroke="#9AA6B8" stroke-width=".8"/>'
            f'<rect x="{f(cx - w / 2 - 2)}" y="{f(DESK - 1.6)}" width="{f(w + 4)}" height="2.6" rx="1.3" fill="#9AA6B8" stroke="{NAVY}" stroke-width="1.1"/>')

def sana(cx, r, mood='smile'): return K.bust(cx, DESK, r, hair='long', top=1, mood=mood, facing='right', skin='light') + laptop(cx, r * 1.75, r * .8)
def mihir(cx, r, mood='smile'): return K.bust(cx, DESK, r, hair='short', top=2, mood=mood, facing='left', skin='tan') + laptop(cx, r * 1.75, r * .8)

def star(cx, cy, r):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; q = r if i % 2 == 0 else r * .45
        pts.append(f'{f(cx + q * math.cos(a))},{f(cy + q * math.sin(a))}')
    return f'<path d="M{"L".join(pts)}Z" fill="#FFD54F" stroke="#B8860B" stroke-width="1.2" stroke-linejoin="round"/>'

def one_bar(x, y, w, kind, cls):
    """a rounded bar with a soft shadow under it, its colour deeper towards the bottom, and a line of light along the top"""
    return (f'<rect x="{f(x + 1)}" y="{f(y + 2.5)}" width="{f(w)}" height="14" rx="5" fill="#1B2A4E" opacity=".12"/>'
            f'<rect class="ln {cls}" style="fill:url(#story-{kind})" x="{f(x)}" y="{f(y)}" width="{f(w)}" height="14" rx="5"/>'
            f'<path d="M{f(x + 5)} {f(y + 3.6)}h{f(max(2, w - 10))}" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".75"/>')

def bars(X, rev, cost, key):
    """Revenue and Costs as two horizontal bars; in panel 2 the extra revenue above the costs is gold"""
    bx = X + 61; yr, yc = 118, 146
    out = [f'<g data-p="{key}">',
           f'<text class="lb sm t3" x="{f(X + 9)}" y="{yr + 12}">Revenue</text>', one_bar(bx, yr, rev, 'rev', 's3')]
    if rev > cost:
        out.append(one_bar(bx + cost - 5, yr, rev - cost + 5, 'gold', 's7'))
        out.append(one_bar(bx, yr, cost, 'rev', 's3'))
        sx, sy = bx + rev + 1, yr - 5                                    # a small sparkle on the extra part
        out.append(f'<path d="M{f(sx)} {f(sy - 5)}q.8 4.2 5 5q-4.2.8-5 5q-.8-4.2-5-5q4.2-.8 5-5z" fill="#FFD54F" stroke="#B8860B" stroke-width="1"/>')
    out += [f'<text class="lb sm t4" x="{f(X + 9)}" y="{yc + 12}">Costs</text>', one_bar(bx, yc, cost, 'cost', 's4')]
    if rev == cost:   # a dashed line shows the two ends meet
        out.append(f'<path class="ln thin dash" d="M{f(bx + cost)} {yr - 7}V{yc + 21}"/>')
    out.append('</g>')
    return ''.join(out), bx + max(rev, cost)

def app_phone(x, y, colour, glyph):
    """a phone showing one app: the product of a software company"""
    c, soft = K.C[colour], K.T[colour]; w, h = 14, 25
    g = {'chat': f'<path d="M{f(x + 3.6)} {f(y + 9)}h6.8v4.6h-3.6l-2 2v-2h-1.2z" fill="#fff"/>',
         'chart': f'<path d="M{f(x + 4)} {f(y + 15.5)}v-3.5m3 3.5v-6.5m3 6.5v-5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',
         'cart': f'<circle cx="{f(x + 7)}" cy="{f(y + 12)}" r="3.4" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M{f(x + 7)} {f(y + 10.2)}v1.9h1.6" stroke="#fff" stroke-width="1.2" fill="none" stroke-linecap="round"/>'}[glyph]
    return (f'<rect x="{f(x + .8)}" y="{f(y + 1.6)}" width="{w}" height="{h}" rx="3.2" fill="#1B2A4E" opacity=".14"/>'
            f'<rect x="{f(x)}" y="{f(y)}" width="{w}" height="{h}" rx="3.2" fill="#2A3350" stroke="{NAVY}" stroke-width="1.3"/>'
            f'<rect x="{f(x + 1.7)}" y="{f(y + 2.6)}" width="{w - 3.4}" height="{h - 6.4}" rx="1.4" fill="{soft}"/>'
            f'<rect x="{f(x + 1.7)}" y="{f(y + 2.6)}" width="{w - 3.4}" height="3.4" rx="1.4" fill="{c}"/>'
            f'<rect x="{f(x + 3)}" y="{f(y + 7.6)}" width="8" height="9.4" rx="2" fill="{c}"/>{g}'
            f'<path d="M{f(x + 5)} {f(y + h - 2)}h4" stroke="#C8D0DC" stroke-width="1.1" stroke-linecap="round"/>')


parts, checks = [], []
# the rooms (with the panel's outline and tap area)
for i, X in enumerate(XS):
    n = i + 1; title = ['Day 1', 'Slowly', '2 years on'][i]
    parts.append(room(X, n, title, i == 0))
    checks.append((title, X + PW / 2 - len(title) * CW15 / 2, X + PW / 2 + len(title) * CW15 / 2, X, X + PW))
# panel 1: the two founders, named
X = XS[0]
parts.append(f'<g data-p="sana">{sana(X + 33, 13)}<text class="lb sm t1" x="{X + 33}" y="{NAME_Y}" text-anchor="middle">Sana</text></g>')
parts.append(f'<g data-p="mihir">{mihir(X + 91, 13)}<text class="lb sm t2" x="{X + 91}" y="{NAME_Y}" text-anchor="middle">Mihir</text></g>')
g, end1 = bars(X, 38, 38, 'bars1'); parts.append(g); checks.append(('bars1', X + 9, end1, X, X + PW))
# panel 2: the same two, happy: the software is liked (five stars) and revenue is now above the costs
X = XS[1]
stars = ''.join(star(X + 36 + k * 13, NAME_Y - 4.5, 5.4) for k in range(5))
parts.append(f'<g data-p="duo2">{sana(X + 33, 13, "happy")}{mihir(X + 91, 13, "happy")}{stars}</g>')
g, end2 = bars(X, 54, 38, 'bars2'); parts.append(g); checks.append(('bars2', X + 9, end2 + 6, X, X + PW))
# panel 3: four people (two new, in purple), three apps, a crowd of customers
X = XS[2]
team = (K.bust(X + 19, DESK, 10, hair='long', top=1, mood='happy', skin='light') + K.bust(X + 47, DESK, 10, hair='short', top=2, mood='happy', facing='left', skin='tan')
        + K.bust(X + 77, DESK, 10, hair='bun', top=5, mood='smile', skin='medium') + K.bust(X + 105, DESK, 10, hair='short', top=5, mood='smile', facing='left', hair_colour='brown', skin='light'))
parts.append(f'<g data-p="team3">{team}<text class="lb sm t5" x="{X + 91}" y="{NAME_Y}" text-anchor="middle">+ staff</text></g>')
phones = app_phone(X + 10, 114, 6, 'chat') + app_phone(X + 27, 114, 8, 'chart') + app_phone(X + 44, 114, 7, 'cart')
parts.append(f'<g data-p="prod3">{phones}<text class="lb sm t5" x="{X + 63}" y="132">products</text></g>')
back = [(X + 13, 6, 'short', 'tan'), (X + 26, 8, 'bob', 'light'), (X + 39, 3, 'short', 'medium')]
front = [(X + 19.5, 2, 'pony', 'medium'), (X + 33.5, 1, 'short', 'brown')]
crowd = (''.join(K.bust(cx, 163, 5, hair=h, top=t, skin=s) for cx, t, h, s in back)
         + ''.join(K.bust(cx, 176, 6.2, hair=h, top=t, skin=s) for cx, t, h, s in front))
parts.append(f'<g data-p="cust3">{crowd}<path class="ln s5" d="M{X + 52} 174V151m-5 6l5-6l5 6"/>'
             f'<text class="lb sm t5" x="{X + 60}" y="167">customers</text></g>')
checks += [('+ staff', X + 91 - 7 * CW15 / 2, X + 91 + 7 * CW15 / 2, X, X + PW), ('products', X + 63, X + 63 + 8 * CW15, X, X + PW),
           ('customers', X + 60, X + 60 + 9 * CW15, X, X + PW)]
# the panel being taught: a gold ring and a light wash over it (does not take taps)
for i, X in enumerate(XS):
    parts.append(f'<g data-p="gl{i + 1}" pointer-events="none"><rect x="{X}" y="{TOP}" width="{PW}" height="{PH}" rx="10" fill="#FFD54F" opacity=".2"/>'
                 f'<rect class="glow" x="{X - 1}" y="{TOP - 1}" width="{PW + 2}" height="{PH + 2}" rx="11" fill="none" stroke="#E0A800" stroke-width="3.4"/></g>')
# the objective names under the panels: hidden until the student has named each one
for i, (X, word) in enumerate(zip(XS, ['Survival', 'Profit', 'Growth'])):
    wdt = len(word) * 9.2 + 16
    parts.append(f'<g data-p="lab{i + 1}"><rect class="hi" x="{f(X + PW / 2 - wdt / 2)}" y="188" width="{f(wdt)}" height="24" rx="6"/>'
                 f'<text class="lb b" x="{f(X + PW / 2)}" y="206" text-anchor="middle">{word}</text></g>')
# time moves on: a small teal arrow badge between the panels
for i in range(2):
    xa = XS[i] + PW + GAP / 2
    parts.append(f'<g data-p="f{i + 2}"><circle cx="{f(xa)}" cy="70" r="6.6" fill="#0E8C8C" stroke="#fff" stroke-width="1.6"/>'
                 f'<path d="M{f(xa - 2)} 66.4l3.6 3.6l-3.6 3.6" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>')

svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
       f'aria-label="Story strip: Sana and Mihir start Quick Solutions; slowly revenue rises above costs; two years on, more staff, products and customers">'
       + DEFS + ''.join(parts) + '</svg>')

NEED = ['f1', 'f2', 'f3', 'sana', 'mihir', 'bars1', 'duo2', 'bars2', 'team3', 'prod3', 'cust3', 'gl1', 'gl2', 'gl3', 'lab1', 'lab2', 'lab3']

def check():
    ok = True
    for name, a, b, lo, hi in checks:
        if a < lo + 3 or b > hi - 2: print('  label outside its panel:', name, round(a), round(b), lo, hi); ok = False
    if XS[-1] + PW > W - 8: print('  panels exceed the 8 px margin'); ok = False
    have = set(x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split())
    if have != set(NEED): print('  parts differ from the lesson\'s:', sorted(have ^ set(NEED))); ok = False
    if set(re.findall(r'data-pick="([^"]+)"', svg)) != {'p1', 'p2', 'p3'}: print('  pick values differ'); ok = False
    if 'data-on' in svg: print('  nothing may be on from the start: the story builds from an empty strip'); ok = False
    if re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I): print('  forbidden content'); ok = False
    print('check:', 'OK' if ok else 'FAILED'); return ok

if __name__ == '__main__':
    good = check()
    with open(os.path.join(HERE, 'fig_story.svg'), 'w') as fh: fh.write(svg + '\n')
    print('wrote fig_story.svg', len(svg), 'characters')
    if '--write' in sys.argv and good:
        lp = os.path.join(HERE, 'lesson.json'); L = json.load(open(lp)); L.setdefault('figures', {})['story'] = svg
        json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=1); print('figures.story written into', lp)
    sys.exit(0 if good else 1)
