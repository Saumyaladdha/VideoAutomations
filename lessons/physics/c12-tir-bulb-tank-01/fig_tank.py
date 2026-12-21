#!/usr/bin/env python3
"""Figure `tank` for c12-tir-bulb-tank-01: a bulb at the bottom centre of a water tank (h = 0.80 m, n = 1.33), side view.

usage: python3 lessons/c12-tir-bulb-tank-01/fig_tank.py            # checks the physics, writes fig_tank.svg
       python3 lessons/c12-tir-bulb-tank-01/fig_tank.py --write    # ... and puts the SVG into lesson.json → figures.tank

Scale: 105 px = 1 m, so the depth h = 0.80 m is 84 px and the radius r = h tan i_c = 0.912 m is 95.8 px.

Parts, in the order Sir names them:
  tank            the tank walls and bottom (there from the start)
  water           the water (rises), its surface line
  lbw             the labels "air" and "water, n = 1.33"
  bulb            the bulb, a small dome on the bottom at the centre; every ray starts at its centre B
  fan             short stubs: rays leave the bulb in every direction
  st0 … st2       a ray at i = 15°, 30°, 42°: the normal where it meets the surface, the ray in water, the refracted ray in air
  st3 + trs       the grazing ray at the critical angle i_c = asin(1/1.33) = 48.75°: trs is the ray in water (later the slanted
                  side of the triangle, data-pick="ray"); st3 is its normal and the part that runs along the surface
  st4 (= tir)     a ray at i = 60° > i_c: totally reflected back into the water
  lbic            the arc and the label i_c between the grazing ray and its normal
  sym             the grazing ray on the other side (rays go in every direction)
  disc            the bright circle on the surface, seen from the side (a flat ellipse of half-width r)
  trh, trr        the other two sides of the right triangle: the depth (data-pick="h") and the radius along the surface (data-pick="r")
  trc             the right-angle mark where they meet
  arcB            the arc and the label i_c at the bulb (alternate angle: the normal is parallel to the depth line)
  lbr, lbh        the labels r and h (shown only after the student has picked the side)
The Snell maths refracts each ray at the surface; check() measures the angles back from the numbers written in the SVG.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
N, H_M = 1.33, 0.80
SCALE = 105.0                               # px per metre
W_VIEW, H_VIEW = 400, 172
XL, XR, YTOP = 12.0, 388.0, 26.0            # tank walls, top of the walls
YS = 60.0                                   # water surface
HPX = H_M * SCALE                           # 84 px
YB = YS + HPX                               # tank bottom
B = ((XL + XR) / 2, YB)                     # the bulb: bottom centre
O = (B[0], YS)                              # the point of the surface right above the bulb
IC = math.degrees(math.asin(1 / N))         # 48.753°
I_LIST = [15.0, 30.0, 42.0, IC, 60.0]
GOAL, TIR = 3, 4
AIR_LEN, GRAZE_LEN, REFL_LEN = 44.0, 34.0, 43.0
NUP, NDOWN = 30.0, 24.0                     # normal: length above / below the surface

f1 = lambda x: f'{x:.1f}'
P = lambda p: f'{f1(p[0])} {f1(p[1])}'
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
rad = math.radians

def arrow(at, d, size=9.0, half=4.2):
    tip = add(at, d, size / 2); base = add(at, d, -size / 2); nx, ny = -d[1], d[0]
    return f'<path class="arrow" d="M{P(tip)}L{P(add(base, (nx, ny), half))}L{P(add(base, (nx, ny), -half))}Z"/>'

def state(i):
    """a ray from B at angle i to the vertical: where it meets the surface and where it goes next"""
    hit = (B[0] + HPX * math.tan(rad(i)), YS)
    d_in = (math.sin(rad(i)), -math.cos(rad(i)))                 # direction of travel in water (SVG y down)
    s = N * math.sin(rad(i))
    if s < 1 - 1e-9:                                             # refracts out, bending away from the normal
        phi = math.degrees(math.asin(s)); d_out = (math.sin(rad(phi)), -math.cos(rad(phi))); kind = 'out'; L = AIR_LEN
    elif s < 1 + 1e-9:                                           # the critical angle: runs along the surface
        phi = 90.0; d_out = (1.0, 0.0); kind = 'graze'; L = GRAZE_LEN
    else:                                                        # total internal reflection
        phi = None; d_out = (math.sin(rad(i)), math.cos(rad(i))); kind = 'tir'; L = REFL_LEN
    return dict(i=i, hit=hit, d_in=d_in, d_out=d_out, end=add(hit, d_out, L), phi=phi, kind=kind)

ST = [state(i) for i in I_LIST]
G = ST[GOAL]
R_PX = G['hit'][0] - B[0]

def normal(s): return f'<path class="ln dash" d="M{P((s["hit"][0], YS - NUP))}L{P((s["hit"][0], YS + NDOWN))}"/>'
def ray_in(s): return f'<path class="ray" d="M{P(B)}L{P(s["hit"])}"/>' + arrow(add(B, s['d_in'], 0.55 * math.dist(B, s['hit'])), s['d_in'])
def ray_out(s): return f'<path class="ray" d="M{P(s["hit"])}L{P(s["end"])}"/>' + arrow(add(s['end'], s['d_out'], -4.5), s['d_out'])

def arc(c, r, a0, a1):
    """arc round c from direction angle a0 to a1 (degrees clockwise from straight up, as seen on the screen)"""
    pt = lambda a: (c[0] + r * math.sin(rad(a)), c[1] - r * math.cos(rad(a)))
    return f'M{P(pt(a0))}A{f1(r)} {f1(r)} 0 0 {1 if a1 > a0 else 0} {P(pt(a1))}'
IC_TXT = 'i<tspan dy="4" font-size="12">c</tspan>'

parts = []
# water first (it lies under everything), then the tank outline
parts.append(f'<g data-p="water"><rect class="fill lq" x="{f1(XL + 1.3)}" y="{f1(YS)}" width="{f1(XR - XL - 2.6)}" height="{f1(HPX)}"/>'
             f'<path class="ln thin" d="M{f1(XL)} {f1(YS)}H{f1(XR)}"/></g>')
parts.append(f'<ellipse data-p="disc" class="hi" cx="{f1(O[0])}" cy="{f1(O[1])}" rx="{f1(R_PX)}" ry="5.0"/>')
parts.append(f'<g data-p="tank" data-on><path class="ln" d="M{f1(XL)} {f1(YTOP)}V{f1(YB)}H{f1(XR)}V{f1(YTOP)}"/></g>')
LB_AIR, LB_WATER = (22.0, 46.0), (22.0, 134.0)
parts.append(f'<g data-p="lbw"><text class="lb sm" x="{f1(LB_AIR[0])}" y="{f1(LB_AIR[1])}">air</text>'
             f'<text class="lb sm b" x="{f1(LB_WATER[0])}" y="{f1(LB_WATER[1])}">water, n = 1.33</text></g>')
BULB_R = 7.0
parts.append(f'<g data-p="bulb"><path class="hi" d="M{f1(B[0] - BULB_R)} {f1(YB)}A{f1(BULB_R)} {f1(BULB_R)} 0 0 1 {f1(B[0] + BULB_R)} {f1(YB)}Z"/>'
             f'<text class="lb sm" x="{f1(B[0])}" y="{f1(YB + 17)}" text-anchor="middle">bulb</text></g>')
FAN = [-72, -36, 0, 36, 72]
parts.append('<g data-p="fan">' + ''.join(
    f'<path class="ray" style="stroke-width:2.2" d="M{P(add(B, (math.sin(rad(a)), -math.cos(rad(a))), 12))}L{P(add(B, (math.sin(rad(a)), -math.cos(rad(a))), 30))}"/>' for a in FAN) + '</g>')
# the mirror image of the grazing ray (lighter): rays leave the bulb on every side
SYM_HIT = (B[0] - R_PX, YS); SYM_END = (SYM_HIT[0] - GRAZE_LEN, YS)
parts.append(f'<g data-p="sym" style="opacity:.6"><path class="ray" d="M{P(B)}L{P(SYM_HIT)}L{P(SYM_END)}"/>' + arrow(add(SYM_END, (-1.0, 0.0), -4.5), (-1.0, 0.0)) + '</g>')
for k, s in enumerate(ST):
    if k == GOAL:      # the ray in water is its own part (trs, at the end of the SVG): it is also the slanted side of the triangle
        parts.append(f'<g data-p="st{k}">' + normal(s) + ray_out(s) + '</g>')
    elif k == TIR:
        parts.append(f'<g data-p="st{k} tir">' + normal(s) + ray_in(s) + ray_out(s) + '</g>')
    else:
        parts.append(f'<g data-p="st{k}">' + normal(s) + ray_in(s) + ray_out(s) + '</g>')
# the critical angle at the surface: between the normal (below the surface) and the grazing ray's path in water
LBIC = (G['hit'][0] - 36 * math.sin(rad(IC / 2)), YS + 36 * math.cos(rad(IC / 2)) + 4)
parts.append(f'<g data-p="lbic"><path class="ln thin" d="{arc(G["hit"], 17, 180 + IC, 180)}"/>'
             f'<text class="mth" x="{f1(LBIC[0])}" y="{f1(LBIC[1])}" text-anchor="middle">{IC_TXT}</text></g>')
# the same angle at the bulb, inside the triangle
LBB = (B[0] + 41 * math.sin(rad(IC / 2)), YB - 41 * math.cos(rad(IC / 2)) + 4)
parts.append(f'<g data-p="arcB"><path class="ln thin" d="{arc(B, 22, 0, IC)}"/>'
             f'<text class="mth" x="{f1(LBB[0])}" y="{f1(LBB[1])}" text-anchor="middle">{IC_TXT}</text></g>')
parts.append(f'<path data-p="trc" class="ln thin" d="M{f1(O[0])} {f1(YS + 9)}H{f1(O[0] + 9)}V{f1(YS)}"/>')
LBR, LBH = ((O[0] + G['hit'][0]) / 2, YS - 9.0), (O[0] - 9.0, (YS + YB) / 2 + 5)
parts.append(f'<text data-p="lbr" class="lb g" x="{f1(LBR[0])}" y="{f1(LBR[1])}" text-anchor="middle">r</text>')
parts.append(f'<text data-p="lbh" class="lb b" x="{f1(LBH[0])}" y="{f1(LBH[1])}" text-anchor="end">h</text>')
# the three sides of the triangle, each one tappable (last in the SVG, so they lie on top)
parts.append(f'<g data-p="trh" data-pick="h"><path class="ln" style="stroke-width:3.4" d="M{P(B)}L{P(O)}"/>'
             f'<rect x="{f1(O[0] - 18)}" y="{f1(YS + 14)}" width="32" height="{f1(HPX - 44)}" fill="transparent"/></g>')
parts.append(f'<g data-p="trr" data-pick="r"><path class="ln" style="stroke-width:3.4" d="M{P(O)}L{P(G["hit"])}"/>'
             f'<rect x="{f1(O[0] + 14)}" y="{f1(YS - 14)}" width="{f1(R_PX - 36)}" height="23" fill="transparent"/></g>')
T0, T1 = add(B, G['d_in'], 0.18 * math.dist(B, G['hit'])), add(B, G['d_in'], 0.88 * math.dist(B, G['hit']))
parts.append(f'<g data-p="trs" data-pick="ray">' + ray_in(G) + f'<path d="M{P(T0)}L{P(T1)}" fill="none" stroke="transparent" stroke-width="24"/></g>')

svg = (f'<svg viewBox="0 0 {W_VIEW} {H_VIEW}" xmlns="http://www.w3.org/2000/svg" role="img" '
       'aria-label="Side view of a water tank with a bulb at the bottom centre and rays of light going up to the surface">' + ''.join(parts) + '</svg>')

# ---------------- checks, made on the numbers as written in the SVG (1 decimal)
def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
    ang_v = lambda v: math.degrees(math.atan2(abs(v[0]), abs(v[1])))     # angle of a direction to the vertical (the normal)
    # the tank: the bulb at the bottom centre, the depth to scale
    tk = nums(re.search(r'data-p="tank" data-on><path class="ln" d="([^"]+)"', svg).group(1))      # M xl ytop V yb H xr V ytop
    xl, yb, xr = tk[0], tk[2], tk[3]
    sf = nums(re.search(r'<path class="ln thin" d="(M[^"]+H[^"]+)"/></g>', svg).group(1)); ys = sf[1]
    bulb = nums(re.search(r'data-p="bulb"><path class="hi" d="([^"]+)"', svg).group(1)); bx = (bulb[0] + bulb[7]) / 2
    ok(abs(bx - (xl + xr) / 2) < 0.06 and abs(bulb[1] - yb) < 0.06, 'the bulb is not at the centre of the bottom')
    ok(abs((yb - ys) - H_M * SCALE) < 0.06, f'depth drawn {yb - ys} px, not {H_M * SCALE}')
    print(f'tank {xl}..{xr}, surface y = {ys}, bottom y = {yb}: depth {yb - ys} px = {(yb - ys) / SCALE:.2f} m · bulb at ({bx}, {yb})')
    print(f'critical angle asin(1/{N}) = {IC:.3f}°, tan = {math.tan(rad(IC)):.4f}, r = {H_M * math.tan(rad(IC)):.4f} m = {R_PX:.1f} px')
    print(' state | i set | i drawn | Snell: refraction should be | drawn  | what happens')
    for k, s in enumerate(ST):
        if k == GOAL:
            g_in = re.search(r'data-p="trs" data-pick="ray"><path class="ray" d="([^"]+)"', svg).group(1)
            g = re.search(rf'<g data-p="st{k}">(.*?)</g>', svg).group(1)
        else:
            g = re.search(rf'<g data-p="st{k}[^"]*">(.*?)</g>', svg).group(1); g_in = re.findall(r'<path class="ray" d="([^"]+)"', g)[0]
        g_out = re.findall(r'<path class="ray" d="([^"]+)"', g)[-1]; nr = nums(re.search(r'<path class="ln dash" d="([^"]+)"', g).group(1))
        a = nums(g_in); o = nums(g_out); b0, hit, end = (a[0], a[1]), (a[2], a[3]), (o[2], o[3])
        ok(abs(b0[0] - bx) < 0.06 and abs(b0[1] - yb) < 0.06, f'st{k}: the ray does not start at the bulb')
        ok(abs(hit[1] - ys) < 0.06 and abs(o[0] - hit[0]) < 0.06 and abs(o[1] - hit[1]) < 0.06, f'st{k}: the ray does not bend exactly on the surface')
        ok(xl + 4 < hit[0] < xr - 4, f'st{k}: the ray meets the surface outside the tank')
        ok(abs(nr[0] - hit[0]) < 0.06 and abs(nr[2] - hit[0]) < 0.06 and nr[1] < ys - 5 and nr[3] > ys + 5, f'st{k}: the normal is not vertical through the point of incidence, on both sides')
        i_d = ang_v((hit[0] - b0[0], hit[1] - b0[1])); ok(abs(i_d - s['i']) < 0.2, f'st{k}: drawn i {i_d:.2f} ≠ {s["i"]:.2f}')
        sn = N * math.sin(rad(s['i']))
        if s['kind'] == 'out':
            phi_d = ang_v((end[0] - hit[0], end[1] - hit[1])); ok(end[1] < ys, f'st{k}: the refracted ray must be in air')
            ok(abs(math.sin(rad(phi_d)) - N * math.sin(rad(i_d))) < 0.006, f'st{k}: Snell fails ({i_d:.2f}, {phi_d:.2f})')
            ok(phi_d > i_d, f'st{k}: the ray must bend away from the normal'); want, got, what = f'{math.degrees(math.asin(sn)):6.2f}°', f'{phi_d:6.2f}°', 'comes out, bent away from the normal'
        elif s['kind'] == 'graze':
            ok(abs(end[1] - ys) < 0.06 and end[0] > hit[0], f'st{k}: the grazing ray must run along the surface'); ok(abs(sn - 1) < 1e-9, 'the goal state is not at the critical angle')
            ok(abs(math.sin(rad(i_d)) - 1 / N) < 0.003, f'st{k}: drawn angle {i_d:.2f} is not the critical angle')
            want, got, what = ' 90.00°', ' 90.00°', 'grazes the surface (the last ray out)'
        else:
            r_d = ang_v((end[0] - hit[0], end[1] - hit[1])); ok(sn > 1, f'st{k}: this angle is not beyond the critical angle'); ok(end[1] > ys, f'st{k}: the reflected ray must go back into the water')
            ok(abs(r_d - i_d) < 0.3, f'st{k}: reflection angle {r_d:.2f} ≠ incidence {i_d:.2f}'); ok(end[0] < xr - 3 and end[1] < yb - 3, f'st{k}: the reflected ray leaves the tank')
            want, got, what = f'none (n sin i = {sn:.2f} > 1)', f'reflected at {r_d:.2f}°', 'totally reflected'
        for (x, y) in (hit, end): ok(8 <= x <= W_VIEW - 8 and 8 <= y <= H_VIEW - 8, f'st{k}: point ({x}, {y}) is too close to the edge of the figure')
        print(f'   {k}   | {s["i"]:5.2f} | {i_d:6.2f}  | {want:>27} | {got} | {what}')
    # the grazing ray and the totally reflected ray are both on the board after the ask: keep them apart
    g_end = ST[GOAL]['end'][0] + 4.5; ok(ST[TIR]['hit'][0] - g_end > 8, f'the grazing arrow ends {ST[TIR]["hit"][0] - g_end:.1f} px before the reflected ray: too close')
    # the right triangle: depth (vertical), radius (along the surface), the grazing ray
    th = nums(re.search(r'data-pick="h"><path class="ln"[^>]* d="([^"]+)"', svg).group(1)); tr = nums(re.search(r'data-pick="r"><path class="ln"[^>]* d="([^"]+)"', svg).group(1))
    ts = nums(re.search(r'data-pick="ray"><path class="ray" d="([^"]+)"', svg).group(1))
    ok(abs(th[0] - th[2]) < 0.06 and abs(tr[1] - tr[3]) < 0.06, 'the depth side is not vertical or the radius side is not along the surface')
    ok(abs(th[2] - tr[0]) < 0.06 and abs(th[3] - tr[1]) < 0.06 and abs(tr[2] - ts[2]) < 0.06 and abs(tr[3] - ts[3]) < 0.06 and abs(ts[0] - th[0]) < 0.06 and abs(ts[1] - th[1]) < 0.06, 'the three sides do not close into a triangle')
    hh, rr = abs(th[1] - th[3]), abs(tr[2] - tr[0])
    ok(abs(rr / hh - math.tan(rad(IC))) < 0.004, f'r/h drawn {rr / hh:.4f} ≠ tan i_c {math.tan(rad(IC)):.4f}')
    print(f'triangle: h = {hh} px = {hh / SCALE:.3f} m, r = {rr} px = {rr / SCALE:.3f} m, r/h = {rr / hh:.4f} (tan i_c = {math.tan(rad(IC)):.4f})')
    # the bright circle and the mirror ray
    dc = re.search(r'data-p="disc" class="hi" cx="([\d.]+)" cy="([\d.]+)" rx="([\d.]+)"', svg); cx, cy, rx = map(float, dc.groups())
    ok(abs(cx - bx) < 0.06 and abs(cy - ys) < 0.06 and abs(rx - rr) < 0.06, 'the bright circle is not centred above the bulb with radius r')
    sm = nums(re.search(r'data-p="sym"[^>]*><path class="ray" d="([^"]+)"', svg).group(1))
    ok(abs((bx - sm[2]) - rr) < 0.06 and abs(sm[3] - ys) < 0.06 and abs(sm[5] - ys) < 0.06 and sm[4] > xl + 8, 'the mirror ray is not the mirror image of the grazing ray')
    # every label inside the figure with 8 px margin (text width estimated at 8 px per character, 15 px high)
    for m in re.finditer(r'<text[^>]* x="([\d.]+)" y="([\d.]+)"([^>]*)>(.*?)</text>', svg):
        x, y, rest, t = float(m.group(1)), float(m.group(2)), m.group(3), re.sub(r'<[^>]+>', '', m.group(4)); w = 8.0 * len(t)
        x0 = x - w if 'anchor="end"' in rest else (x - w / 2 if 'anchor="middle"' in rest else x)
        ok(x0 >= 8 and x0 + w <= W_VIEW - 8 and y - 14 >= 8 and y + 3 <= H_VIEW - 8, f'label "{t}" at ({x}, {y}) is too close to the edge')
    ok(not re.search(r'<script|\son\w+\s*=|foreignObject|href', svg), 'forbidden content in the SVG')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all geometry checks passed')

if __name__ == '__main__':
    check()
    open(os.path.join(HERE, 'fig_tank.svg'), 'w', encoding='utf8').write(svg)
    print('wrote fig_tank.svg ·', len(svg), 'characters')
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json'); L = json.load(open(f, encoding='utf8')); L.setdefault('figures', {})['tank'] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json → figures.tank')
