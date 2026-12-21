#!/usr/bin/env python3
"""Figure `field-graph` for c12-phy-moving-charges-01, part (b): the coil of 100 turns sits on its axis, and the curve shows how its field
B falls along the axis, B / B0 = (1 + x^2/R^2)^(-3/2) with R = 10 cm, from B0 at the centre.

usage: python3 lessons/physics/c12-phy-moving-charges-01/fig_field-graph.py      # checks the numbers, writes fig_field-graph.svg

No numbers on the x axis on purpose: the student must not read the answer x = 17.3 cm off the graph before working it out in s11.
Parts (data-p), all hidden at the start, in the order Sir shows them:
  coil    the coil drawn as a real one: a thick ring of blue wire seen at an angle (near half deeper and thicker, fine lines for the
          turns, a line of light, binding tape, the two ends with bare copper tips) around the origin, label "N = 100"
  axes    the B axis and the x axis (the coil's own axis) with their letters
  curve   the field along the axis (green, draws itself) and, under it, a soft green wash (a second element with the same part name)
  b0      the dot at x = 0 and its label B0 (s08, with the answer)
  eighth  dashed level B0/8 and a "?" where the curve meets it (s09, the bridge to the last part)
Colours: coil s1 blue (as the loop in loop-axis), the field s3 green (as B in loop-axis), the rest navy.
"""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'field-graph'
W, H, EDGE = 400, 206, 8
R_CM = 10.0
OX, OY = 66.0, 156.0             # origin: centre of the coil
SX = 8.6                         # px per cm along x
SY = 120.0                       # px for B = B0
XMAX = 35.0                      # cm drawn


def ratio(x_cm): return (1 + (x_cm / R_CM) ** 2) ** -1.5
def X(x_cm): return OX + SX * x_cm
def Y(b): return OY - SY * b
def f1(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


# the point where B = B0/8, found from the curve itself (bisection), must be x = √3 R
lo, hi = 0.0, XMAX
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if ratio(mid) > 1 / 8 else (lo, mid)
X8 = (lo + hi) / 2
assert abs(X8 - math.sqrt(3) * R_CM) < 1e-9, X8
assert abs(ratio(0) - 1) < 1e-12 and abs(ratio(2 * R_CM) - 5 ** -1.5) < 1e-12 and ratio(2 * R_CM) < 1 / 8   # at 2R the field is already below B0/8

SUB = lambda s: f'<tspan dy="4" style="font-size:15px">{s}</tspan>'
NP = ' pointer-events="none"'


# ---------------------------------------------------------------- the coil, drawn as a real coil
# 100 turns of wire in blue insulation, wound into one thick ring and seen at an angle (as the loop in loop-axis): a bundle with a dark
# edge, deeper in colour and thicker on the half nearer the viewer, fine lines along it for the separate turns, a line of light on the
# side facing the lamp (upper left), three bands of binding tape, and the two ends of the wire coming out at the bottom with bare
# copper tips. No gradients: every shade is a flat fill.
NAVY = '#1B2A4E'
CRX, CRY = 16.0, 36.0                                      # the ring on screen: half-width and half-height of its centre line
WIRE_NEAR, WIRE_FAR, EDGE_NEAR, EDGE_FAR, WIRE_LIGHT = '#1F6FB2', '#86B6DE', '#123F68', '#5C8DB8', '#E3F1FC'
TAPE, TAPE_D, COPPER, COPPER_D = '#FBF0CF', '#B8860B', '#D98A4A', '#8A4B1E'
def mix(a, b, t):
    A, B = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))
def c_hw(phi): return 4.5 + 0.9 * math.sin(phi)            # half the thickness of the bundle: 5.4 near (left), 3.6 far (right)
def c_n(phi):
    tx, ty = -CRX * math.cos(phi), CRY * math.sin(phi); m = math.hypot(tx, ty); return (-ty / m, tx / m)      # outward normal on screen
def c_pt(phi, off=0.0): n = c_n(phi); return (OX - CRX * math.sin(phi) + off * n[0], OY - CRY * math.cos(phi) + off * n[1])   # φ = 0 top, 90° nearest
def PT(q): return f'{f1(q[0])} {f1(q[1])}'
def c_band(phi0, phi1, grow=0.0, steps=2):
    ph = [phi0 + (phi1 - phi0) * k / steps for k in range(steps + 1)]
    pts = [c_pt(q, c_hw(q) + grow) for q in ph] + [c_pt(q, -(c_hw(q) + grow)) for q in reversed(ph)]
    return 'M' + 'L'.join(PT(q) for q in pts) + 'Z'
def c_line(frac, steps=64, phi0=0.0, phi1=2 * math.pi):
    """a line along the bundle, `frac` of the way from its middle (0) to its outer edge (+1) or inner edge (−1)"""
    ph = [phi0 + (phi1 - phi0) * k / steps for k in range(steps + 1)]
    return 'M' + 'L'.join(PT(c_pt(q, frac * c_hw(q))) for q in ph)
def c_light(steps=64):
    """the line of light: on the side of the bundle that faces the lamp at the upper left"""
    ph = [2 * math.pi * k / steps for k in range(steps + 1)]
    return 'M' + 'L'.join(PT(c_pt(q, 0.6 * c_hw(q) * (c_n(q)[0] * -0.7071 + c_n(q)[1] * -0.7071) / 0.7071)) for q in ph)
def lead(d, tip):
    """one end of the wire: the same blue wire, thinner, ending in a bare copper tip"""
    return (f'<path style="fill:none;stroke:{EDGE_NEAR};stroke-width:4.2;stroke-linecap:round" d="{d}"/>'
            f'<path style="fill:none;stroke:{WIRE_NEAR};stroke-width:2.4;stroke-linecap:round" d="{d}"/>'
            f'<path style="fill:none;stroke:{COPPER_D};stroke-width:3.4;stroke-linecap:round" d="{tip}"/>'
            f'<path style="fill:none;stroke:{COPPER};stroke-width:1.8;stroke-linecap:round" d="{tip}"/>')
def coil():
    n, eps = 32, math.radians(0.8); edge, body = [], []
    for k in range(n):
        a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n; t = (math.sin((a + b) / 2) + 1) / 2          # 0 far … 1 near
        edge.append(f'<path style="fill:{mix(EDGE_FAR, EDGE_NEAR, t)}" d="{c_band(a - eps, b + eps)}"/>')
        body.append(f'<path style="fill:{mix(WIRE_FAR, WIRE_NEAR, t)}" d="{c_band(a - eps, b + eps, -1.0)}"/>')
    turns = ''.join(f'<path style="fill:none;stroke:{NAVY};stroke-opacity:.3;stroke-width:.8" d="{c_line(fr)}Z"/>' for fr in (-0.42, 0.0, 0.42))
    light = f'<path style="fill:none;stroke:{WIRE_LIGHT};stroke-opacity:.9;stroke-width:1.3;stroke-linecap:round" d="{c_light()}Z"/>'
    tape = ''.join(f'<path style="fill:{TAPE};stroke:{TAPE_D};stroke-width:1.1;stroke-linejoin:round" d="{c_band(math.radians(q - w), math.radians(q + w), 0.9, 4)}"/>'
                   for q, w in ((52, 5.0), (128, 5.0), (228, 3.6)))
    # the two ends leave the bundle at its lowest part, on the near side, and run off to the left
    leads = lead('M61 189C52 188 46 178 31 179', 'M31 179L22 179.4') + lead('M64 192.5C53 196 42 190 30 192', 'M30 192L21 192.6')
    return leads + ''.join(edge) + ''.join(body) + turns + light + tape


def text(cls, x, y, s, anchor='start'):
    a = '' if anchor == 'start' else f' text-anchor="{anchor}"'
    return f'<text class="{cls}" x="{f1(x)}" y="{f1(y)}"{a}>{s}</text>'


def build():
    p = []
    pts = [(X(i / 4), Y(ratio(i / 4))) for i in range(int(XMAX * 4) + 1)]
    # a soft green wash under the curve comes in just after the pen has drawn it (the same part name, a delayed fade); it is first in the file, so it lies under the coil and the axes
    p.append(f'<path data-p="curve" class="f3 fd" style="stroke:none;fill-opacity:.55;--dl:.7s"{NP} d="M{f1(OX)} {f1(OY)}L' + 'L'.join(f'{f1(x)} {f1(y)}' for x, y in pts[::3] + [pts[-1]])
             + f'L{f1(pts[-1][0])} {f1(OY)}Z"/>')
    p.append(f'<g data-p="coil" class="dep"{NP}>{coil()}{text("lb sm t1", OX + 30, OY + 34, "N = 100")}</g>')
    p.append(f'<g data-p="axes"{NP}><path class="ln" d="M{f1(OX)} {f1(OY)}H{f1(X(XMAX) + 8)}M{f1(OX)} {f1(OY)}V{f1(Y(1) - 18)}"/>'
             f'{text("mth t3", OX + 9, Y(1) - 6, "B")}{text("mth", X(XMAX) + 4, OY + 20, "x", "middle")}</g>')
    d = 'M' + 'L'.join(f'{f1(x)} {f1(y)}' for x, y in pts)
    p.append(f'<path data-p="curve" class="ln s3 dr" pathLength="1" style="stroke-width:3.4"{NP} d="{d}"/>')
    p.append(f'<g data-p="b0"{NP}><circle cx="{f1(OX)}" cy="{f1(Y(1))}" r="5.4" class="t3 s3" style="stroke-width:1.6"/>'
             f'<circle cx="{f1(OX - 1.7)}" cy="{f1(Y(1) - 1.9)}" r="1.6" style="fill:#FFFFFF;fill-opacity:.85"/>'
             f'{text("mth t3", OX - 10, Y(1) + 6, "B" + SUB("0"), "end")}</g>')
    y8 = Y(1 / 8)
    p.append(f'<g data-p="eighth"{NP}><path class="ln dash" style="stroke-width:1.8" d="M{f1(OX)} {f1(y8)}H{f1(X(XMAX))}"/>'
             f'{text("mth", X(XMAX), y8 - 9, "B" + SUB("0") + "/8", "end")}'
             f'<circle cx="{f1(X(X8))}" cy="{f1(y8)}" r="6" class="ln s4" style="fill:none;stroke-width:2.4"/>'
             f'{text("lb t4", X(X8) + 4, y8 - 14, "?")}</g>')
    return (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-label="The coil on its axis and a graph of its field B along the axis: B0 at the centre, falling fast">' + ''.join(p) + '</svg>')


def check(svg):
    names = re.findall(r'data-p="([^"]+)"', svg)
    assert names == ['curve', 'coil', 'axes', 'curve', 'b0', 'eighth'], names
    assert not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I)
    assert 'data-on' not in svg and 'data-pick' not in svg
    # no x values on the graph (the answer must not be readable): only these labels
    plain = [re.sub(r'<[^>]+>', '', t) for t in re.findall(r'<text[^>]*>(.*?)</text>', svg)]
    assert set(plain) == {'N = 100', 'B', 'x', 'B0', 'B0/8', '?'}, plain
    # every drawn point inside the margin
    for s in re.findall(r' d="([^"]+)"', svg):
        v = [float(t) for t in re.findall(r'-?\d+\.?\d*', s)]
        if 'H' in s or 'V' in s: continue
        xs, ys = v[0::2], v[1::2]
        assert min(xs) >= EDGE and max(xs) <= W - EDGE and min(ys) >= EDGE and max(ys) <= H - EDGE, s[:40]
    assert OY + CRY + c_hw(math.pi) <= H - EDGE and OX - CRX - c_hw(math.pi / 2) >= EDGE and OY + 34 + 4 <= H - EDGE
    assert c_hw(0) < CRX ** 2 / CRY and c_hw(math.pi / 2) > c_hw(-math.pi / 2), 'the bundle must be thinner than its tightest bend, and thicker on the near side' and Y(1) - 18 >= EDGE and X(XMAX) + 12 <= W - EDGE
    # the curve's first point is B0, and it meets the B0/8 level at x = √3 R
    assert abs(Y(1) - float(re.search(r'data-p="curve" class="ln s3 dr"[^>]* d="M[\d.]+ ([\d.]+)', svg).group(1))) < 0.06
    print(f'graph: B0 at ({f1(OX)}, {f1(Y(1))}), B0/8 level y = {f1(Y(1 / 8))}, meets the curve at x = {X8:.2f} cm = √3 R '
          f'(px {f1(X(X8))}); at 2R the field is B0/{1 / ratio(2 * R_CM):.1f}; checks passed')


if __name__ == '__main__':
    svg = build(); check(svg)
    open(os.path.join(HERE, f'fig_{NAME}.svg'), 'w', encoding='utf8').write(svg)
    print('wrote', f'fig_{NAME}.svg', len(svg), 'characters')
