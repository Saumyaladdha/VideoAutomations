#!/usr/bin/env python3
"""Figure `layers` for c12-tir-three-liquids-01: three liquid layers (A at the bottom, B, C on top) and a laser ray.

usage: python3 lessons/c12-tir-three-liquids-01/fig_layers.py            # checks the physics, writes fig_layers.svg
       python3 lessons/c12-tir-three-liquids-01/fig_layers.py --write    # ... and puts the SVG into lesson.json → figures.layers

Refractive indices: A = n, B = 3n/4, C = 2n/3 (n cancels in every angle). The ray is drawn for the sample sin θ = 0.7,
which is ≥ 2/3: θ = 44.43°, r1 = 68.96° in B, and sin r2 = 1.05 > 1, so the ray is totally reflected at B–C.

Parts, in the order Sir names them:
  box             the container (there from the start)
  layA layB layC  the three liquids with their labels (A: n, B: 3n/4, C: 2n/3)
  ray1            the laser ray in A, up to the A–B boundary
  nrm1            the normal at the A–B boundary, the θ arc and the letter θ
  ray2            the refracted ray in B with its angle r1 at A–B
  nrm2            the normal at the B–C boundary and the same angle r1 there (parallel boundaries)
  rfl             the ray reflected back into B at B–C (shown only with the last line of the proof)
  noC             the words "no light in C"
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 150                            # wide and short: it stays pinned above the copy
XL, XR = 14.0, 386.0                      # container walls
Y_TOP, Y_BC, Y_AB, Y_BOT = 10.0, 48.0, 92.0, 142.0
N_A, N_B, N_C = 1.0, 3 / 4, 2 / 3          # in units of n
SIN_T = 0.7                                # the sample: sin θ ≥ 2/3
P1X = 150.0                                # where the ray meets A–B
RFL_FRAC = 0.72                            # how far the reflected ray is drawn back towards A–B

theta = math.asin(SIN_T)
sin_r1 = N_A * SIN_T / N_B                 # Snell at A–B
r1 = math.asin(sin_r1)
sin_r2 = N_B * sin_r1 / N_C                # Snell at B–C: > 1 means no refracted ray in C

f1 = lambda x: f'{x:.1f}'
P = lambda p: f'{f1(p[0])} {f1(p[1])}'
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])

P1 = (P1X, Y_AB)
d_in = (math.sin(theta), -math.cos(theta))                 # incident ray in A (up and to the right; y is down in SVG)
P0 = add(P1, d_in, -(Y_BOT - Y_AB) / math.cos(theta))      # it starts on the bottom of the container
d_b = (math.sin(r1), -math.cos(r1))                        # refracted ray in B
P2 = add(P1, d_b, (Y_AB - Y_BC) / math.cos(r1))            # it meets B–C here
d_rf = (math.sin(r1), math.cos(r1))                        # reflected at B–C: same angle, going down
P3 = add(P2, d_rf, RFL_FRAC * (Y_AB - Y_BC) / math.cos(r1))

def arrow(at, d, size=9.0, half=4.2):
    tip = add(at, d, size / 2); base = add(at, d, -size / 2); nx, ny = -d[1], d[0]
    return f'M{P(tip)}L{P(add(base, (nx, ny), half))}L{P(add(base, (nx, ny), -half))}Z'

def arc(c, r, a0, a1):
    """arc round c from direction a0 to direction a1 (degrees from "up", clockwise positive)"""
    pt = lambda a: (c[0] + r * math.sin(math.radians(a)), c[1] - r * math.cos(math.radians(a)))
    return f'M{P(pt(a0))}A{f1(r)} {f1(r)} 0 0 {1 if a1 > a0 else 0} {P(pt(a1))}'

def polar(c, r, a):
    return (c[0] + r * math.sin(math.radians(a)), c[1] - r * math.cos(math.radians(a)))

TH, R1 = math.degrees(theta), math.degrees(r1)
# letters, each in the middle of its angle
LB_TH = polar(P1, 32, 180 + TH / 2)        # θ: between the normal below P1 and the incident ray
LB_R1A = polar(P1, 28, R1 / 2)             # r1: between the normal above P1 and the ray in B
LB_R1B = polar(P2, 28, 180 + R1 / 2)       # r1 again: between the normal below P2 and the same ray
NOC_X = 174.0                              # "no light in C": in C, between the labels on the left and the normal at P2

FS = 'style="font-size:17px"'               # the index of each liquid: 17 px, so it stays readable when the figure is shown small
def frac(x, y, top, bot):
    """a stacked fraction centred on x, its bar at y"""
    return (f'<text class="lb" {FS} x="{f1(x)}" y="{f1(y - 3.5)}" text-anchor="middle">{top}</text>'
            f'<path class="ln thin" d="M{f1(x - 12)} {f1(y)}H{f1(x + 12)}"/>'
            f'<text class="lb" {FS} x="{f1(x)}" y="{f1(y + 14.5)}" text-anchor="middle">{bot}</text>')

def layer(name, y0, y1, op, letter, value):
    mid = (y0 + y1) / 2
    lab = (f'<text class="lb" x="24" y="{f1(mid + 6.5)}">{letter}:</text>'
           + (frac(64, mid, *value) if isinstance(value, tuple) else f'<text class="lb" x="64" y="{f1(mid + 6.5)}" text-anchor="middle">{value}</text>'))
    return (f'<rect data-p="{name}" class="fill lq" style="opacity:{op}" x="{f1(XL)}" y="{f1(y0)}" width="{f1(XR - XL)}" height="{f1(y1 - y0)}"/>'
            f'<path data-p="{name}" class="ln thin" d="M{f1(XL)} {f1(y0)}H{f1(XR)}"/>'
            f'<g data-p="{name}">{lab}</g>')

sub1 = 'r<tspan dy="4" font-size="11">1</tspan>'
svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three liquid layers A, B and C, and a laser ray in A meeting the A–B boundary at angle theta">'
       f'<path data-p="box" data-on class="ln" d="M{f1(XL)} {f1(Y_TOP - 6)}V{f1(Y_BOT)}H{f1(XR)}V{f1(Y_TOP - 6)}"/>'
       + layer('layA', Y_AB, Y_BOT, 1, 'A', 'n')
       + layer('layB', Y_BC, Y_AB, .62, 'B', ('3n', '4'))
       + layer('layC', Y_TOP, Y_BC, .3, 'C', ('2n', '3'))
       + f'<path data-p="ray1" class="ray dr" pathLength="1" d="M{P(P0)}L{P(P1)}"/>'
       + f'<path data-p="ray1" class="arrow" d="{arrow(add(P0, d_in, 0.5 * math.dist(P0, P1)), d_in)}"/>'
       + f'<path data-p="nrm1" class="ln dash" d="M{f1(P1[0])} {f1(Y_AB - 32)}V{f1(Y_AB + 38)}"/>'
       + f'<path data-p="nrm1" class="ln thin" d="{arc(P1, 20, 180, 180 + TH)}"/>'
       + f'<text data-p="nrm1" class="mth" x="{f1(LB_TH[0])}" y="{f1(LB_TH[1] + 5.5)}" text-anchor="middle">θ</text>'
       + f'<path data-p="ray2" class="ray dr" pathLength="1" d="M{P(P1)}L{P(P2)}"/>'
       + f'<path data-p="ray2" class="arrow" d="{arrow(add(P1, d_b, 0.55 * math.dist(P1, P2)), d_b)}"/>'
       + f'<path data-p="ray2" class="ln thin" d="{arc(P1, 15, 0, R1)}"/>'
       + f'<text data-p="ray2" class="mth" x="{f1(LB_R1A[0])}" y="{f1(LB_R1A[1] + 5.5)}" text-anchor="middle">{sub1}</text>'
       + f'<path data-p="nrm2" class="ln dash" d="M{f1(P2[0])} {f1(Y_BC - 30)}V{f1(Y_BC + 32)}"/>'
       + f'<path data-p="nrm2" class="ln thin" d="{arc(P2, 15, 180, 180 + R1)}"/>'
       + f'<text data-p="nrm2" class="mth" x="{f1(LB_R1B[0])}" y="{f1(LB_R1B[1] + 5.5)}" text-anchor="middle">{sub1}</text>'
       + f'<path data-p="rfl" class="ray dr" pathLength="1" d="M{P(P2)}L{P(P3)}"/>'
       + f'<path data-p="rfl" class="arrow" d="{arrow(add(P2, d_rf, 0.6 * math.dist(P2, P3)), d_rf)}"/>'
       + f'<text data-p="noC" class="lb g" {FS} x="{f1(NOC_X)}" y="{f1((Y_TOP + Y_BC) / 2 + 6)}" text-anchor="middle">no light in C</text>'
       + '</svg>')

# ---------------- checks, made on the numbers as written in the SVG (1 decimal)
def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
    seg = lambda part: nums(re.search(rf'<path data-p="{part}" class="ray dr" pathLength="1" d="([^"]+)"', svg).group(1))
    from_normal = lambda a, b: math.degrees(math.atan2(abs(b[0] - a[0]), abs(b[1] - a[1])))      # angle of the segment with the vertical (the normal)
    a = seg('ray1'); b = seg('ray2'); c = seg('rfl')
    p0, p1, p2, p3 = (a[0], a[1]), (a[2], a[3]), (b[2], b[3]), (c[2], c[3])
    ok(abs(p1[1] - Y_AB) < 0.06 and abs(b[1] - Y_AB) < 0.06 and abs(b[0] - p1[0]) < 0.06, 'the ray does not bend exactly on the A–B boundary')
    ok(abs(p2[1] - Y_BC) < 0.06 and abs(c[1] - Y_BC) < 0.06 and abs(c[0] - p2[0]) < 0.06, 'the ray does not turn exactly on the B–C boundary')
    th_d, r1_d, rf_d = from_normal(p0, p1), from_normal(p1, p2), from_normal(p2, p3)
    # the question's condition and Snell's law at A–B, from the drawn points
    ok(math.sin(math.radians(th_d)) >= 2 / 3, f'drawn θ = {th_d:.2f}° does not satisfy sin θ ≥ 2/3')
    ok(abs(math.sin(math.radians(th_d)) - SIN_T) < 0.004, f'drawn θ = {th_d:.2f}°, wanted sin θ = {SIN_T}')
    ok(abs(N_A * math.sin(math.radians(th_d)) - N_B * math.sin(math.radians(r1_d))) < 0.004, f'Snell fails at A–B: θ = {th_d:.2f}°, r1 = {r1_d:.2f}°')
    ok(r1_d > th_d, 'the ray must bend away from the normal in B (B is rarer than A)')
    # at B–C the ray arrives at r1 again (parallel boundaries); Snell would need sin r2 > 1, so it is totally reflected at the same angle
    s2 = N_B * math.sin(math.radians(r1_d)) / N_C
    ok(s2 > 1, f'sin r2 = {s2:.3f} is not above 1: this sample would refract into C')
    ok(abs(s2 - 1.5 * math.sin(math.radians(th_d))) < 0.004, 'sin r2 is not (3/2) sin θ')
    ok(math.sin(math.radians(r1_d)) > N_C / N_B, 'r1 is not above the critical angle of B–C (sin C = 8/9)')
    ok(math.sin(math.radians(th_d)) < N_B / N_A, 'θ is above the critical angle of A–B: the ray would never reach B')
    ok(abs(rf_d - r1_d) < 0.3, f'reflected at {rf_d:.2f}°, not at r1 = {r1_d:.2f}°')
    ok(p3[1] > p2[1] and p3[0] > p2[0] and p3[1] < Y_AB, 'the reflected ray must go back down into B and stay in B')
    ok(all(y >= Y_BC - 0.06 for y in (a[1], a[3], b[1], b[3], c[1], c[3])), 'a ray enters C')
    # normals: vertical, through the two points, on both sides of their boundary
    for part, pt, yb in (('nrm1', p1, Y_AB), ('nrm2', p2, Y_BC)):
        v = nums(re.search(rf'<path data-p="{part}" class="ln dash" d="([^"]+)"', svg).group(1))
        ok(abs(v[0] - pt[0]) < 0.06 and v[1] < yb - 5 and v[2] > yb + 5, f'{part} is not a normal through the ray\'s point')
    # everything inside the picture, with 8 px margin for text
    for x, y in re.findall(r'<text[^>]* x="([\d.]+)" y="([\d.]+)"', svg):
        ok(8 <= float(x) <= W - 8 and Y_TOP + 12 <= float(y) <= H - 8, f'a label at ({x}, {y}) is too close to the edge')
    ok(NOC_X - 56 > 64 + 14 + 6 and NOC_X + 56 < P2[0] - 6, '"no light in C" (about 112 px wide) touches the labels or the normal at B–C')
    for p in (p0, p1, p2, p3): ok(XL < p[0] < XR and Y_TOP <= p[1] <= Y_BOT + 0.06, f'ray point {p} is outside the container')
    # letters clear of the lines beside them (centre to line, px)
    clear = lambda c, a_deg, half: math.dist(c, P1 if c is not LB_R1B else P2) * math.sin(math.radians(half))
    ok(clear(LB_TH, 0, TH / 2) > 9 and clear(LB_R1A, 0, R1 / 2) > 12 and clear(LB_R1B, 0, R1 / 2) > 12, 'an angle letter touches its ray or normal')
    print(f'sample sin θ = {SIN_T}: θ = {TH:.2f}°, r1 = {R1:.2f}°, sin r2 = {sin_r2:.3f} (> 1: total internal reflection at B–C)')
    print(f'drawn: θ = {th_d:.2f}°, r1 = {r1_d:.2f}°, reflected at {rf_d:.2f}° · n sin θ = {math.sin(math.radians(th_d)):.4f} n, (3n/4) sin r1 = {N_B * math.sin(math.radians(r1_d)):.4f} n')
    print(f'points: P0 {P(P0)} · P1 {P(P1)} · P2 {P(P2)} · P3 {P(P3)}')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all geometry checks passed')

if __name__ == '__main__':
    check()
    open(os.path.join(HERE, 'fig_layers.svg'), 'w', encoding='utf8').write(svg)
    print('wrote fig_layers.svg ·', len(svg), 'characters')
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json'); L = json.load(open(f, encoding='utf8')); L.setdefault('figures', {})['layers'] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json → figures.layers')
