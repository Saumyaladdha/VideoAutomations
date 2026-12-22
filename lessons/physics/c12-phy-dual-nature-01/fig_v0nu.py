#!/usr/bin/env python3
"""Figure `v0nu` for c12-phy-dual-nature-01: stopping potential V_0 against frequency ν for caesium (φ_0 = 2.14 eV).

usage: python3 lessons/physics/c12-phy-dual-nature-01/fig_v0nu.py            # checks the physics, writes fig_v0nu.svg
       python3 lessons/physics/c12-phy-dual-nature-01/fig_v0nu.py --write    # ... and puts the SVG into lesson.json → figures.v0nu

Every point is computed from  V_0 = (h/e)ν − φ_0/e  with the unrounded values of the passage:
h = 6.63 × 10^{−34} J s, e = 1.6 × 10^{−19} C, φ_0 = 2.14 eV. Nothing is drawn from a rounded label
(4.14 × 10^{−15} × 5.2 × 10^{14} = 2.15 V, not 2.14 V).

Parts, in the order Sir names them (all start hidden; no data-on). The s06 pick ask ("where does h/e show?") taps the solid line itself
(a <g data-pick="tri"> around `line` with a 26 px transparent copy of the path), nu0 or icpt. The slope triangle tri and the label
"slope = h/e" (its own part trl) are NOT tap targets: they are the reward, shown with the answer, so nothing gives the answer away:
  ax     the two axes: ν from 0 to 10 × 10^{14} Hz, named "ν (Hz)"; V_0 from −2.14 V to +2 V, named "V_0 (V)"; origin "0".
         The ν axis is at V_0 = 0, so the V_0 axis goes on below it. No ticks, no numbers (as the bank's figure and NCERT Figure 11.5)
  line   the solid line, ONE path with class `dr` (it draws itself): (ν_0, 0) → (10 × 10^{14} Hz, +2.004 V)
  nu0    a dot where the line leaves the ν axis (5.164 × 10^{14} Hz); "ν_0" and under it the copy's value "5.2 × 10^{14} Hz"
  tri    the dotted slope triangle: run 7 → 9 × 10^{14} Hz at +0.761 V, rise to +1.589 V; "slope = h/e"
  ext    the line produced back, dashed: (ν_0, 0) → (0, −2.14 V)
  icpt   a dot at (0, −2.14 V) on the V_0 axis; "−φ_0/e"
Scale: 29 px for 1 × 10^{14} Hz, 45 px for 1 V.
Colour (figure-guide.md, "Colour"): axes navy ln; the line V_0(ν), solid and dashed, blue s1; ν_0 dot and labels orange t2;
slope triangle and "slope = h/e" green s3/t3; intercept dot and "−φ_0/e" purple t5.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- the physics (the passage's numbers, unrounded)
H_PLANCK = 6.63e-34          # J s
E_CHARGE = 1.6e-19           # C  (1 eV = 1.6 × 10^{−19} J)
PHI_EV = 2.14                # eV, work function of caesium
PHI_J = PHI_EV * E_CHARGE    # J
SLOPE = H_PLANCK / E_CHARGE  # V s  (h/e)
NU0 = PHI_J / H_PLANCK       # Hz   (threshold frequency)
V0 = lambda nu: SLOPE * nu - PHI_J / E_CHARGE      # volts
NU_MAX = 10e14               # right end of the solid line
TRI = (7e14, 9e14)           # run of the slope triangle
V_TOP = 2.0                  # the V_0 axis is named for −2.14 V … +2 V

# ---------------- the drawing (px)
W, H_VIEW = 400, 229          # 229, not 230: 230 is 195.5 px at 340 wide and the height rounded both ways (final check fix 3)
X0, KX = 72.0, 29.0          # V_0 axis at x = X0; KX px for 1 × 10^{14} Hz
Y0, KY = 114.0, 45.0         # ν axis at y = Y0 (V_0 = 0); KY px for 1 V
X = lambda nu: X0 + KX * nu / 1e14
Y = lambda v: Y0 - KY * v
f2 = lambda x: f'{x:.2f}'
P = lambda x, y: f'{f2(x)} {f2(y)}'

AX_RIGHT = X(NU_MAX) + 24            # tip of the ν axis
AX_TOP = Y(V_TOP) - 14               # tip of the V_0 axis
AX_BOTTOM = Y(V0(0)) + 6             # the V_0 axis ends just under the intercept
DOT_R = 4.0
p_nu0 = (X(NU0), Y(V0(NU0)))         # where the line leaves the ν axis
p_end = (X(NU_MAX), Y(V0(NU_MAX)))   # top of the solid line
p_icpt = (X(0), Y(V0(0)))            # the intercept on the V_0 axis
t_a = (X(TRI[0]), Y(V0(TRI[0])))     # triangle: lower point on the line
t_b = (X(TRI[1]), Y(V0(TRI[0])))     # triangle: the right angle
t_c = (X(TRI[1]), Y(V0(TRI[1])))     # triangle: upper point on the line

# ---------------- text (sizes: symbols 18 px, words 19 px, the value 17 px, subscripts and powers 15 px: nothing under 15)
SYM = 'class="mth" style="font-size:18px;fill:inherit"'
sub0 = '<tspan dy="5" font-size="15">0</tspan>'
def nu0_value():
    """the copy's value of ν_0 (line 4 of the copy): two significant figures"""
    m, e = f'{NU0:.1e}'.split('e'); return m, int(e)
NU0_M, NU0_E = nu0_value()

# label: x, y of the baseline, anchor, classes, inner markup, plain text, then its INK box measured in Chrome with the player's fonts
# (Caveat Brush, Georgia italic), glyph by glyph: left and right edge from x, height above and depth below the baseline
LABELS = {
    'V0':    (X0 - 10, Y(V_TOP) + 4, 'end', 'lb', f'<tspan {SYM}>V</tspan>{sub0}<tspan dy="-5"> (V)</tspan>', 'V0 (V)', -43.5, -0.9, 13.7, 5.1),
    'zero':  (X0 - 10, Y0 + 6.5, 'end', 'lb', '0', '0', -8.0, -0.6, 12.1, 0.1),
    'nu':    (W - 10, Y0 + 22, 'end', 'lb', f'<tspan {SYM}>ν</tspan> (Hz)', 'ν (Hz)', -43.6, -1.0, 13.7, 2.8),
    'nu0':   (p_nu0[0] + 8, Y0 + 19, 'start', 'lb t2', f'<tspan {SYM}>ν</tspan>{sub0}', 'ν0', -0.1, 16.4, 8.9, 5.1),
    'nu0v':  (p_nu0[0] + 8, Y0 + 56, 'start', 'lb t2', f'<tspan font-size="17">{NU0_M} × 10</tspan><tspan dy="-7" font-size="15">{NU0_E}</tspan><tspan dy="7" font-size="17"> Hz</tspan>', f'{NU0_M} × 10{NU0_E} Hz', -0.1, 79.1, 16.7, 0.9),
    # above the line, left of the triangle (final check fix 1): under the triangle's base the dashes read as a bar on the h (ħ)
    'slope': (268 - 79.1, 62, 'start', 'lb t3', f'slope = <tspan {SYM}>h/e</tspan>', 'slope = h/e', 0.8, 79.1, 13.6, 4.9),
    'icpt':  (X0 - 10, p_icpt[1] + 5, 'end', 'lb t5', f'<tspan {SYM}>−φ</tspan>{sub0}<tspan dy="-5" {SYM}>/e</tspan>', '−φ0/e', -51.2, -0.4, 13.4, 5.1),
}
def text(k):
    x, y, anchor, cls, inner = LABELS[k][:5]
    return f'<text class="{cls}" x="{f2(x)}" y="{f2(y)}"' + (f' text-anchor="{anchor}"' if anchor != 'start' else '') + f'>{inner}</text>'
def box(k):
    x, y, _, _, _, _, dx0, dx1, asc, desc = LABELS[k]; return (x + dx0, y - asc, x + dx1, y + desc)

rect = lambda x0, y0, x1, y1: f'<rect x="{f2(x0)}" y="{f2(y0)}" width="{f2(x1 - x0)}" height="{f2(y1 - y0)}" fill="transparent"/>'  # a tap area for the pick ask
head = lambda tip, d: (f'M{P(tip[0] - 9 * d[0] - 4.5 * d[1], tip[1] - 9 * d[1] - 4.5 * d[0])}L{P(*tip)}L{P(tip[0] - 9 * d[0] + 4.5 * d[1], tip[1] - 9 * d[1] + 4.5 * d[0])}')
svg = (f'<svg viewBox="0 0 {W} {H_VIEW}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Graph of stopping potential against frequency of the light for caesium: a straight line">'
       '<g data-p="ax">'
       f'<path class="ln" d="M{P(X0, Y0)}H{f2(AX_RIGHT)}{head((AX_RIGHT, Y0), (1, 0))}"/>'
       f'<path class="ln" d="M{P(X0, AX_BOTTOM)}V{f2(AX_TOP)}{head((X0, AX_TOP), (0, -1))}"/>'
       + text('V0') + text('zero') + text('nu') + '</g>'
       f'<g data-pick="tri"><path data-p="line" class="ray s1 dr" pathLength="1" d="M{P(*p_nu0)}L{P(*p_end)}"/>'
       f'<path d="M{P(*p_nu0)}L{P(*p_end)}" fill="none" stroke="transparent" stroke-width="26"/></g>'
       f'<g data-p="nu0" data-pick="nu0"><circle class="arrow t2" cx="{f2(p_nu0[0])}" cy="{f2(p_nu0[1])}" r="{DOT_R:g}"/>' + text('nu0') + text('nu0v') + rect(p_nu0[0] - 14, p_nu0[1] - 12, box('nu0v')[2] + 6, box('nu0v')[3] + 6) + '</g>'
       f'<g data-p="tri"><path class="ln thin s3" stroke-dasharray="2 4" d="M{P(*t_a)}H{f2(t_b[0])}V{f2(t_c[1])}"/></g>'
       f'<path data-p="ext" class="ray dash s1" d="M{P(*p_nu0)}L{P(*p_icpt)}"/>'
       f'<g data-p="icpt" data-pick="icpt"><circle class="arrow t5" cx="{f2(p_icpt[0])}" cy="{f2(p_icpt[1])}" r="{DOT_R:g}"/>' + text('icpt') + rect(box('icpt')[0] - 6, p_icpt[1] - 22, p_icpt[0] + 22, min(p_icpt[1] + 14, H_VIEW)) + '</g>'
       '<g data-p="trl">' + text('slope') + '</g>'
       '</svg>')

# ---------------- checks, made on the numbers as written in the SVG (2 decimals), turned back into Hz and V
def seg_pts(a, b, step=1.0):
    L = math.dist(a, b); n = max(2, int(L / step)); return [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
def box_dist(bx, pts):
    x0, y0, x1, y1 = bx
    return min(math.hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)) for (x, y) in pts)

def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
    hz = lambda x: (x - X0) / KX * 1e14               # px → Hz
    volt = lambda y: (Y0 - y) / KY                    # px → V
    EPS_HZ, EPS_V = 0.006 / KX * 1e14, 0.006 / KY     # what rounding to 2 decimals can move a point

    # the equation itself
    ok(abs(V0(PHI_J / H_PLANCK)) < 1e-12, 'V_0 is not 0 at ν = φ_0/h')
    ok(abs(V0(0) - (-2.14)) < 1e-12, 'V_0 is not −2.14 V at ν = 0')
    ok(abs(NU0 - 5.164e14) < 0.001e14 and f'{NU0_M} × 10^{NU0_E}' == '5.2 × 10^14', f'ν_0 = {NU0:.4e} Hz does not round to the copy\'s 5.2 × 10^14 Hz')
    ok(abs(SLOPE - 4.14e-15) < 0.005e-15, f'h/e = {SLOPE:.4e} V s, not 4.14 × 10^−15')
    print(f'h/e = {SLOPE:.4e} V s · ν_0 = φ_0/h = {NU0:.4e} Hz · V_0(0) = {V0(0):+.3f} V · V_0(10 × 10^14 Hz) = {V0(NU_MAX):+.3f} V')

    # the solid line, as drawn
    m = re.search(r'<path data-p="line" class="([^"]+)" pathLength="1" d="([^"]+)"', svg)
    ok(m and 'dr' in m.group(1).split() and m.group(2).count('M') == 1, 'the solid line is not one path with class dr')
    a = nums(m.group(2)); la, lb = (a[0], a[1]), (a[2], a[3])
    ok(abs(hz(la[0]) - NU0) < EPS_HZ and abs(volt(la[1])) < EPS_V, f'the solid line does not start at (ν_0, 0): {hz(la[0]):.4e} Hz, {volt(la[1]):+.4f} V')
    ok(abs(hz(lb[0]) - 10e14) < EPS_HZ and abs(volt(lb[1]) - 2.004) < 0.001, f'the solid line does not end at (10 × 10^14 Hz, +2.004 V): {hz(lb[0]):.4e} Hz, {volt(lb[1]):+.4f} V')
    ok(all(volt(y) >= -EPS_V for (_, y) in seg_pts(la, lb)), 'the solid part goes below the ν axis (a stopping potential is never negative)')
    ok(all(abs(volt(y) - V0(hz(x))) < 2 * EPS_V for (x, y) in seg_pts(la, lb)), 'a point of the solid line is off V_0 = (h/e)ν − φ_0/e')
    drawn_slope = (volt(lb[1]) - volt(la[1])) / (hz(lb[0]) - hz(la[0]))
    ok(abs(drawn_slope / SLOPE - 1) < 5e-4, f'slope of the drawn line {drawn_slope:.4e} ≠ h/e')
    print(f'solid line as drawn: ({hz(la[0]) / 1e14:.3f} × 10^14 Hz, {volt(la[1]):+.3f} V) → ({hz(lb[0]) / 1e14:.3f} × 10^14 Hz, {volt(lb[1]):+.3f} V), slope {drawn_slope:.4e} V s')

    # the dot ν_0 and its value
    c = nums(re.search(r'<g data-p="nu0"[^>]*><circle class="arrow t2" ([^>]+)/>', svg).group(1))
    ok(math.dist((c[0], c[1]), la) < 0.01 and abs(c[1] - Y0) < 0.01, 'the dot ν_0 is not where the line leaves the ν axis')
    ok('>5.2 × 10</tspan><tspan dy="-7" font-size="15">14</tspan>' in svg, 'the value under ν_0 is not 5.2 × 10^14 Hz')

    # the slope triangle, as drawn
    t = nums(re.search(r'<g data-p="tri"[^>]*><path class="ln thin s3" stroke-dasharray="[^"]+" d="([^"]+)"', svg).group(1))
    ta, tb, tc = (t[0], t[1]), (t[2], t[1]), (t[2], t[3])
    run, rise = hz(tb[0]) - hz(ta[0]), volt(tc[1]) - volt(tb[1])
    ok(abs(hz(ta[0]) - 7e14) < EPS_HZ and abs(hz(tb[0]) - 9e14) < EPS_HZ, 'the run of the triangle is not 7 → 9 × 10^14 Hz')
    ok(abs(volt(ta[1]) - 0.761) < 0.001 and abs(volt(tc[1]) - 1.589) < 0.001, f'the triangle is not at +0.761 V → +1.589 V: {volt(ta[1]):+.4f}, {volt(tc[1]):+.4f}')
    ok(abs(run - 2e14) < 2 * EPS_HZ and abs(rise - 0.829) < 0.001, f'run {run:.3e} Hz, rise {rise:.4f} V')
    ok(abs((rise / run) / SLOPE - 1) < 1e-3, f'rise ÷ run = {rise / run:.4e} V s ≠ h/e = {SLOPE:.4e} V s')
    for (nm, pt) in (('lower', ta), ('upper', tc)):
        ok(abs(volt(pt[1]) - V0(hz(pt[0]))) < 2 * EPS_V, f'the {nm} corner of the triangle is not on the line')
    print(f'triangle as drawn: run {run / 1e14:.3f} × 10^14 Hz, rise {rise:.3f} V, rise ÷ run = {rise / run:.4e} V s (h/e = {SLOPE:.4e})')

    # the dashed part and the intercept
    e = nums(re.search(r'<path data-p="ext" class="ray dash s1" d="([^"]+)"', svg).group(1)); ea, eb = (e[0], e[1]), (e[2], e[3])
    ok(math.dist(ea, la) < 0.01, 'the dashed part does not start where the solid line starts')
    ok(abs(hz(eb[0])) < EPS_HZ and abs(volt(eb[1]) - (-2.14)) < EPS_V, f'the dashed part does not end at (0, −2.14 V): {hz(eb[0]):.3e} Hz, {volt(eb[1]):+.4f} V')
    ext_slope = (volt(ea[1]) - volt(eb[1])) / (hz(ea[0]) - hz(eb[0]))
    ok(abs(ext_slope / SLOPE - 1) < 5e-4, 'the dashed part is not the same straight line produced back')
    ok(all(volt(y) <= EPS_V for (_, y) in seg_pts(ea, eb)), 'the dashed part goes above the ν axis')
    c = nums(re.search(r'<g data-p="icpt"[^>]*><circle class="arrow t5" ([^>]+)/>', svg).group(1))
    ok(math.dist((c[0], c[1]), eb) < 0.01 and abs(c[0] - X0) < 0.01, 'the intercept dot is not at the end of the dashed part, on the V_0 axis')
    print(f'dashed part as drawn: → ({hz(eb[0]) / 1e14:.3f} × 10^14 Hz, {volt(eb[1]):+.3f} V), slope {ext_slope:.4e} V s')

    # the axes
    ax = re.search(r'<g data-p="ax">(.*?)</g>', svg).group(1); hx, vx = [nums(d) for d in re.findall(r'<path class="ln" d="([^"]+)"', ax)]
    ok(abs(volt(hx[1])) < 1e-9 and abs(hz(hx[0])) < 1e-3 and hz(hx[2]) >= 10e14, 'the ν axis is not at V_0 = 0 from 0 to 10 × 10^14 Hz')
    ok(abs(hz(vx[0])) < 1e-3 and volt(vx[1]) <= -2.14 and volt(vx[2]) >= 2.0, 'the V_0 axis does not run from −2.14 V to +2 V')
    ok(volt(vx[1]) < -1, 'the V_0 axis does not go on below the ν axis')

    # parts: order, all hidden at the start, no pick
    order = [x for x in re.findall(r'data-p="([^"]+)"', svg)]
    ok(order == ['ax', 'line', 'nu0', 'tri', 'ext', 'icpt', 'trl'], f'parts are {order}')
    ok('data-on' not in svg and re.findall(r'data-pick="([^"]+)"', svg) == ['tri', 'nu0', 'icpt'], 'no part may be shown from the start; the pick parts are the line (tri), nu0, icpt')
    ok('data-pick' not in re.search(r'<g data-p="tri"[^>]*>', svg).group(0), 'the slope triangle is the reward, not a tap target')
    for (part, lab) in (('trl', 'slope = '), ('icpt', '−φ')):
        ok(svg.count(lab) == 1 and lab in re.search(rf'<g data-p="{part}"[^>]*>(.*?)</g>', svg).group(1), f'the label "{lab}…" must be inside part {part} only')
    ok('700' not in svg, 'no mark for the 700 nm light')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'no scripts, events or links')

    # text: the words, the sizes, the room
    words = [re.sub(r'<[^>]+>', '', t) for t in re.findall(r'<text[^>]*>(.*?)</text>', svg)]
    ok(words == ['V0 (V)', '0', 'ν (Hz)', 'ν0', '5.2 × 1014 Hz', '−φ0/e', 'slope = h/e'], f'labels are {words}')
    sizes = [float(x) for x in re.findall(r'font-size[=:]"?(\d+\.?\d*)', svg)]
    ok(min(sizes) >= 15, f'text smaller than 15 px: {sorted(set(sizes))}')
    lines = dict(line=seg_pts(la, lb), ext=seg_pts(ea, eb), nu_axis=seg_pts((hx[0], hx[1]), (hx[2], hx[1])), V_axis=seg_pts((vx[0], vx[1]), (vx[0], vx[2])),
                 tri=seg_pts(ta, tb) + seg_pts(tb, tc), dots=[la, eb])
    print('label                 ink box (x0, y0, x1, y1)         nearest stroke (centre line)')
    for k in LABELS:
        b = box(k)
        ok(b[0] >= 8 and b[1] >= 8 and b[2] <= W - 8 and b[3] <= H_VIEW - 8, f'label {k} is not inside the viewBox with 8 px to spare: {[round(v, 1) for v in b]}')
        near = min((box_dist(b, pts), nm) for nm, pts in lines.items())
        ok(near[0] >= 5.0, f'label {k} is {near[0]:.1f} px from the {near[1]}')
        for k2 in LABELS:
            if k2 > k:
                b2 = box(k2); ok(b[2] + 3 <= b2[0] or b2[2] + 3 <= b[0] or b[3] + 1 <= b2[1] or b2[3] + 1 <= b[1], f'labels {k} and {k2} overlap')
        print(f'  {k:<6} {LABELS[k][5]:<14} ({b[0]:6.1f}, {b[1]:6.1f}, {b[2]:6.1f}, {b[3]:6.1f})   {near[0]:5.1f} px from the {near[1]}')
    # the slope label against the line and the triangle, its box as tall as the full font size (19 px) plus the descent
    sx, sy = LABELS['slope'][0], LABELS['slope'][1]
    sbox = (sx + LABELS['slope'][6], sy - 19, sx + LABELS['slope'][7], sy + LABELS['slope'][9])
    for nm in ('line', 'tri'):
        d = box_dist(sbox, lines[nm]); ok(d >= 8, f'"slope = h/e" is {d:.1f} px from the {nm} (at least 8)')
        print(f'  "slope = h/e" (full height) is {d:.1f} px from the {nm}')
    ok(H_VIEW <= 230 and W == 400, 'the figure must be 400 wide and at most 230 high')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all checks passed')

if __name__ == '__main__':
    check()
    open(os.path.join(HERE, 'fig_v0nu.svg'), 'w', encoding='utf8').write(svg)
    print('wrote fig_v0nu.svg ·', len(svg), 'characters')
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json')
        if not os.path.exists(f): sys.exit('no lesson.json yet: nothing updated')
        L = json.load(open(f, encoding='utf8')); L.setdefault('figures', {})['v0nu'] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json → figures.v0nu')
