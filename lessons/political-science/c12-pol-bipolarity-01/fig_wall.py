#!/usr/bin/env python3
"""Figures for c12-pol-bipolarity-01 (visual rework): the student is the curator of a museum exhibition on the end of the USSR.

  wall   (section 1, pinned): an empty museum wall with four numbered hooks, and a crate holding the four photos (i) to (iv)
         in the question's order. The student first decides Gorbachev's photo or the Wall's (pick on c-i / c-iii), then hangs
         all four (order ask): the crate photos swap onto the hooks, oldest first, and each year is written under its photo
         as Sir says it. The years come from the teachers' answer line: 1917, 1985, November 1989, December 1991.
  hung   (section 2, small): the finished wall, all on, for matching the option; h-i and h-iii pulse (the middle pair).

Parts of `wall` (data-p), in the order Sir uses them:
  on from the start   panel, rail, hooks (dashed empty places numbered 1 to 4)
  hidden until shown  crate; c-i, c-ii, c-iii, c-iv (the photos in the crate; c-i and c-iii are tap targets "gorb", "wall");
                      arc (Gorbachev's reforms -> control loosens -> the Wall falls), after the pick;
                      w-ii, w-i, w-iii, w-iv (the photos on hooks 1 to 4, with their numbers), when the order is right;
                      y-ii, y-i, y-iii, y-iv (the years under them), as Sir says each year.
Icons are drawn simply (a flag over a crowd, a leader at a podium, a broken brick wall, a globe in pieces): no portraits.

usage: python3 fig_wall.py            check and write fig_wall.svg, fig_hung.svg
       python3 fig_wall.py --write    also put them into lesson.json as figures.wall and figures.hung
look:  node pipeline/tools/render_svg.js lessons/political-science/c12-pol-bipolarity-01/fig_wall.svg out.png [--hide]
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W = 400
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

# the events: key, roman number, colour, year lines (teachers' answer line), right place on the wall (hook 1 = oldest)
EV = {'i': ('(i)', 1, ['1985'], 2), 'ii': ('(ii)', 4, ['1917'], 1), 'iii': ('(iii)', 2, ['November', '1989'], 3),
      'iv': ('(iv)', 5, ['December', '1991'], 4)}
ORDER = sorted(EV, key=lambda k: EV[k][3])               # ii, i, iii, iv
assert ORDER == ['ii', 'i', 'iii', 'iv']
YEARS = {'ii': 1917, 'i': 1985, 'iii': 1989, 'iv': 1991}
assert [YEARS[k] for k in ORDER] == sorted(YEARS.values())   # the hooks are in time order
HOOKX = [50 + 100 * j for j in range(4)]                  # hook j+1 centre
FW, FH, FY = 80, 62, 24                                   # a hung photo: width, height, top
CW, CH, CY = 72, 56, 142                                  # a photo in the crate
LAB, YR = 20, 18                                          # label sizes (>= 15 at phone width; the fig shows at ~0.85)


def icon(kind, cx, cy, s):
    """The picture inside a photo, centred at (cx, cy), drawn in a 60 x 44 box times s."""
    P = lambda x, y: f'{f(cx + s * x)} {f(cy + s * y)}'
    c = EV[kind][1]; o = []
    if kind == 'ii':      # a flag over a crowd
        o.append(f'<path class="ln thin" d="M{P(-20, 21)}L{P(-20, -21)}"/>')
        o.append(f'<path class="ln thin s{c} f{c}" style="fill-opacity:.9" d="M{P(-20, -21)}C{P(-8, -27)} {P(4, -14)} {P(20, -20)}L{P(20, -4)}C{P(4, 2)} {P(-8, -11)} {P(-20, -5)}Z"/>')
        o.append(f'<circle class="ln thin s{c}" style="fill:#fff" cx="{f(cx - s * 6)}" cy="{f(cy - s * 13)}" r="{f(s * 3.5)}"/>')
        for x, y in ((-8, 10), (3, 7), (14, 11)):
            o.append(f'<circle class="ln thin s{c} f{c}" cx="{f(cx + s * x)}" cy="{f(cy + s * y)}" r="{f(s * 4.2)}"/>')
            o.append(f'<path class="ln thin s{c} f{c}" d="M{P(x - 7, y + 13)}Q{P(x, y + 2)} {P(x + 7, y + 13)}Z"/>')
    elif kind == 'i':     # a leader at a podium
        o.append(f'<circle class="ln thin s{c} f{c}" cx="{f(cx)}" cy="{f(cy - s * 12)}" r="{f(s * 7.5)}"/>')
        o.append(f'<path class="ln thin s{c} f{c}" d="M{P(-15, 6)}Q{P(0, -10)} {P(15, 6)}Z"/>')
        o.append(f'<path class="ln thin s{c}" style="fill:#fff" d="M{P(-17, 4)}H{f(cx + s * 17)}L{P(13, 21)}H{f(cx - s * 13)}Z"/>')
        star = ' '.join(P(5.5 * math.cos(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else .45),
                           12 + 5.5 * math.sin(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else .45)) for k in range(10))
        o.append(f'<path class="ln thin s{c} f{c}" d="M{star}Z"/>')
    elif kind == 'iii':   # a brick wall with a broken gap
        bw, bh = 12, 8.5
        for r in range(4):
            y = -18 + r * bh; off = 0 if r % 2 == 0 else bw / 2
            for k in range(6):
                x = -30 + off + k * bw - (bw / 2 if r % 2 else 0)
                x0, x1 = max(x, -30), min(x + bw, 30)
                mid = (x0 + x1) / 2
                if abs(mid - (2 if r % 2 else -2)) < 9 - r * 1.5: continue        # the gap people broke
                if x1 - x0 < 4: continue
                o.append(f'<rect class="ln thin s{c} f{c}" x="{f(cx + s * x0)}" y="{f(cy + s * y)}" width="{f(s * (x1 - x0) - 1.2)}" height="{f(s * bh - 1.2)}"/>')
        for x, y, a in ((-6, 19, -20), (7, 18, 25)):                                  # two fallen bricks
            o.append(f'<rect class="ln thin s{c} f{c}" x="{f(cx + s * x - s * 5)}" y="{f(cy + s * y - s * 3.5)}" width="{f(s * 10)}" height="{f(s * 7)}" transform="rotate({a} {f(cx + s * x)} {f(cy + s * y)})"/>')
    elif kind == 'iv':    # a round state in pieces
        cuts = [0, 70, 130, 200, 255, 310, 360]
        for a0, a1 in zip(cuts, cuts[1:]):
            m = math.radians((a0 + a1) / 2); dx, dy = 4 * math.cos(m), 4 * math.sin(m); r = 17
            pts = [P(dx, dy)] + [P(dx + r * math.cos(math.radians(a)), dy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 10)]
            if (a1 - a0) % 10: pts.append(P(dx + r * math.cos(math.radians(a1)), dy + r * math.sin(math.radians(a1))))
            o.append(f'<path class="ln thin s{c} f{c}" d="M{"L".join(pts)}Z"/>')
    return ''.join(o)


def arrowhead(dx, dy, L=12, Wd=6):
    """relative path of a closed arrowhead whose tip is the current point, pointing along (dx, dy)"""
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    a = (-L * ux - Wd * uy, -L * uy + Wd * ux); b = (-L * ux + Wd * uy, -L * uy - Wd * ux)
    return f'l{f(a[0])} {f(a[1])}l{f(b[0] - a[0])} {f(b[1] - a[1])}z'


def photo(kind, cx, top, w, h, s):
    x0 = cx - w / 2
    return (f'<rect class="ln dep" style="fill:#FFFDF7" x="{f(x0)}" y="{f(top)}" width="{w}" height="{h}" rx="3"/>'
            f'<rect class="ln thin s{EV[kind][1]}" style="fill:none" x="{f(x0 + 5)}" y="{f(top + 5)}" width="{w - 10}" height="{h - 10}"/>'
            + icon(kind, cx, top + h / 2, s))


def wall(H, crate):
    o = [f'<rect data-p="panel" data-on x="2" y="2" width="396" height="{H - 4 if not crate else 150}" rx="8" style="fill:#F6F1E6"/>',
         f'<g data-p="rail" data-on><path class="ln" d="M14 12H386"/>'
         + ''.join(f'<circle class="ln thin" style="fill:#fff" cx="{x}" cy="14" r="3.5"/>' for x in HOOKX) + '</g>']
    return o


def build_wall():
    H = 240
    o = wall(H, True)
    # empty places on the wall, numbered
    o.append('<g data-p="hooks" data-on>' + ''.join(
        f'<rect class="ln thin dash" style="fill:none" x="{x - FW / 2}" y="{FY}" width="{FW}" height="{FH}" rx="3"/>'
        f'<text class="lb" style="font-size:24px;fill:#9AA7BD" x="{x}" y="{FY + FH / 2 + 8}" text-anchor="middle">{j + 1}</text>'
        for j, x in enumerate(HOOKX)) + '</g>')
    # the crate and its photos, in the question's order
    crx = {k: HOOKX[j] for j, k in enumerate(['i', 'ii', 'iii', 'iv'])}
    pick = {'i': 'gorb', 'iii': 'wall'}
    for k in ['i', 'ii', 'iii', 'iv']:
        x = crx[k]; tap = f' data-pick="{pick[k]}"' if k in pick else ''
        hit = f'<rect x="{x - 48}" y="{CY - 6}" width="96" height="{240 - CY + 4}" fill="transparent"/>' if k in pick else ''
        o.append(f'<g data-p="c-{k}"{tap}>{hit}{photo(k, x, CY, CW, CH, 0.85)}</g>')
    o.append('<g data-p="crate"><rect class="ln dep" style="fill:#E7D2AE" x="8" y="200" width="384" height="36" rx="4"/>'
             + ''.join(f'<text class="lb t{EV[k][1]}" style="font-size:{LAB}px;font-weight:700" x="{crx[k]}" y="{225}" text-anchor="middle">{EV[k][0]}</text>' for k in crx)
             + '</g>')
    # after the pick: reforms -> control loosens -> the Wall falls (from photo (i) to photo (iii), over the crate)
    x0, x1, yb, yp = crx['i'] + 10, crx['iii'] - 10, CY - 4, 104
    o.append(f'<g data-p="arc"><path class="ln s6 bold dr" pathLength="1" style="fill:none" d="M{x0} {yb}C{x0 + 20} {yp} {x1 - 20} {yp} {x1} {yb}"/>'
             f'<path class="ln s6 f6" d="M{x1} {yb}{arrowhead(20, yb - yp)}"/>'
             f'<text class="lb t6" style="font-size:{YR}px" x="{(x0 + x1) / 2}" y="{yp + 4}" text-anchor="middle">control loosens</text></g>')
    # the photos on the wall, oldest first, then their years
    for j, k in enumerate(ORDER):
        x = HOOKX[j]
        o.append(f'<g data-p="w-{k}">{photo(k, x, FY, FW, FH, 1)}'
                 f'<text class="lb t{EV[k][1]}" style="font-size:{LAB}px;font-weight:700" x="{x}" y="{FY + FH + 20}" text-anchor="middle">{EV[k][0]}</text></g>')
    for j, k in enumerate(ORDER):
        x = HOOKX[j]
        o.append(f'<g data-p="y-{k}">' + ''.join(
            f'<text class="lb t{EV[k][1]}" style="font-size:{YR}px" x="{x}" y="{FY + FH + 42 + 19 * n}" text-anchor="middle">{t}</text>'
            for n, t in enumerate(EV[k][2])) + '</g>')
    return H, o


def build_hung():
    H = 168
    o = wall(H, False)
    for j, k in enumerate(ORDER):
        x = HOOKX[j]
        o.append(f'<g data-p="h-{k}" data-on>{photo(k, x, FY, FW, FH, 1)}'
                 f'<text class="lb t{EV[k][1]}" style="font-size:{LAB + 2}px;font-weight:700" x="{x}" y="{FY + FH + 22}" text-anchor="middle">{EV[k][0]}</text>'
                 + ''.join(f'<text class="lb t{EV[k][1]}" style="font-size:{YR}px" x="{x}" y="{FY + FH + 44 + 19 * n}" text-anchor="middle">{t}</text>'
                           for n, t in enumerate(EV[k][2])) + '</g>')
    return H, o


def svg(H, parts, label):
    return f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">' + ''.join(parts) + '</svg>'


def check(H, s):
    import re
    for m in re.finditer(r'<text[^>]*x="([\d.]+)" y="([\d.]+)"', s):
        x, y = float(m.group(1)), float(m.group(2))
        assert 8 <= x <= W - 8 and 8 <= y <= H - 6, (x, y)
    assert 'script' not in s and 'foreignObject' not in s


if __name__ == '__main__':
    Hw, pw = build_wall(); Hh, ph = build_hung()
    sw = svg(Hw, pw, 'A museum wall with four numbered hooks and a crate holding four photos of Soviet events')
    sh = svg(Hh, ph, 'The finished museum wall: the four photos hung oldest first, with their years')
    check(Hw, sw); check(Hh, sh)
    open(os.path.join(HERE, 'fig_wall.svg'), 'w').write(sw)
    open(os.path.join(HERE, 'fig_hung.svg'), 'w').write(sh)
    print('order on the wall:', ', '.join(EV[k][0] for k in ORDER), '·', ' → '.join(' '.join(EV[k][2]) for k in ORDER))
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p))
        L.setdefault('figures', {})['wall'] = sw; L['figures']['hung'] = sh
        open(p, 'w').write(json.dumps(L, ensure_ascii=False, indent=1))
        print('written into lesson.json: figures.wall, figures.hung')
