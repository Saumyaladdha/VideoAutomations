#!/usr/bin/env python3
"""Figure `loop-axis` for c12-phy-moving-charges-01: a circular current loop and the field at a point P on its axis.

usage: python3 lessons/physics/c12-phy-moving-charges-01/fig_loop-axis.py            # checks the physics, writes fig_loop-axis.svg
       python3 lessons/physics/c12-phy-moving-charges-01/fig_loop-axis.py --write    # ... and puts the SVG into lesson.json → figures["loop-axis"]

THE VIEW. Space axes: X along the axis of the loop (to the right on screen), Y up, Z towards the viewer. The page is the X-Y plane:
it holds the axis and the top and bottom elements, and it is drawn true to scale (1 unit = 1 px), so a right angle in it is a right
angle on screen. The loop lies in the Y-Z plane; its depth Z is drawn sideways (oblique view): screen x = Ox + X + K·Z, screen y = Oy − Y,
with K negative, so the half of the loop nearer the viewer is the LEFT half of the upright ellipse.

THE NUMBERS. P is drawn at x = √3 R, the point of part (b): then r = 2R, θ = 60° and r makes 30° with the axis. No angle is written
on the figure as a number.

SENSE OF THE CURRENT. At the top element the current comes out of the page (⊙), flows down the near (left, solid) half, goes into the
page at the bottom element (⊗) and up the far (right, dashed) half. dl × r then gives a dB at P that points up and to the right, and a
field on the axis that points away from the loop (right-hand thumb rule). All of this is asserted below from the cross product.

Parts (data-p), in the order Sir shows them; all start hidden:
  loop   the ellipse: near half solid, far half dashed
  O      centre dot + label                     R      radius O → top element + label
  I      current arrowhead (down, near half) + label
  axis   dashed axis from O through P           P      dot + label
  xdim   dimension line O → P under the axis + label x
  dl     the element at the top (short thick stroke), ⊙, label dl
  r      line dl → P + label
  ra_O   right-angle mark at O (R ⊥ axis)        tri    pale highlight of the triangle O, dl, P
  dB     arrow at P, perpendicular to r + label          [tap target db]
  ra_P   right-angle mark at P (r ⊥ dB)
  dBx    arrow along the axis + label under the axis     [tap target dbx]
  dBp    dashed arrow straight up + label dB⊥            [tap target dbp: the right answer of the pick]
  proj   the two thin projection lines that close the rectangle
  th     arc θ at P between dB and the axis
  dl2    the element at the bottom, ⊗, label dl′        r2     thin line dl′ → P
  dB2    arrow dB′ (mirror image of dB in the axis) + label     dB2p   its dashed perpendicular part, downward
  cancel the two perpendicular parts in red, crossed out (swap: hide dBp, dB2p → show cancel)
  sum    green arrow along the axis, 2 dB_x long + label
  th2    the second θ, at the top element between R and r
  Bax    green arrow B along the axis at P (swap: hide dB, dBx, dB2, cancel, sum, proj, th, ra_P → show Bax)
  lab_r  "r = 2R" (inside the triangle, under r)   lab_x  "x = √3 R ≈ 17.3 cm" under the x dimension line

Every part is one element (a <g> or a <path>), so a pulse moves it as one piece and it fades in when shown. Parts that never show together
share a place: cancel lies on dBp and dB2p, sum and Bax lie on dBx, lab_x lies where r2 passes (r2 is hidden before part (b)).
Only the three tap targets take taps; every other part has pointer-events="none", so a thin line over a tap area cannot swallow a tap.

Check by eye, state by state as the lesson shows it:  node lessons/physics/c12-phy-moving-charges-01/figcheck/check.js
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'loop-axis'
W, H, EDGE = 400, 232, 8

# ---------------------------------------------------------------- the lesson's numbers
R_CM = 10.0                              # part (b): R = 10 cm
X_OVER_R = math.sqrt(3)                  # part (b): x = √3 R
X_CM = X_OVER_R * R_CM                   # 17.32 cm → "17.3 cm"

# ---------------------------------------------------------------- geometry (px)
O = (78.0, 120.0)
R = 72.0
RX = 24.0                                # half-width of the ellipse (R/3; the bank's own figure is a little wider, NCERT's a little narrower)
K = -RX / R                              # screen shift per unit of depth; negative: near side on the left
XP = X_OVER_R * R                        # O → P, 124.7
LDB = 108.0                              # drawn length of dB (≥ 100 so the three tap areas are far apart)
AXIS_END = 340.0

def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return sum(p * q for p, q in zip(a, b))
def norm(a): return math.sqrt(dot(a, a))
def proj3(p): return (O[0] + p[0] + K * p[2], O[1] - p[1])            # space point → screen
def vec3(v): return (v[0] + K * v[2], -v[1])                           # space vector → screen
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
unit = lambda v: (v[0] / math.hypot(*v), v[1] / math.hypot(*v))
ang = lambda v: math.degrees(math.atan2(v[1], v[0]))                   # SVG angle (y down)
dirv = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
f1 = lambda x: f'{x:.1f}'
P_ = lambda p: f'{f1(p[0])} {f1(p[1])}'

# the loop in space: pos(φ) = (0, R cos φ, R sin φ); the current runs towards larger φ, so dl ∝ (0, −sin φ, cos φ)
def loop_pos(phi): return (0.0, R * math.cos(phi), R * math.sin(phi))
def loop_dl(phi): return (0.0, -math.sin(phi), math.cos(phi))

TOP3, BOT3, P3 = loop_pos(0.0), loop_pos(math.pi), (XP, 0.0, 0.0)
DL_TOP3, DL_BOT3 = loop_dl(0.0), loop_dl(math.pi)                      # (0, 0, +1) out of the page; (0, 0, −1) into the page
R_TOP3 = tuple(P3[i] - TOP3[i] for i in range(3))                      # r: from the element to P
R_BOT3 = tuple(P3[i] - BOT3[i] for i in range(3))
DB3 = cross(DL_TOP3, R_TOP3)                                           # Biot–Savart: dB ∝ dl × r
DB3P = cross(DL_BOT3, R_BOT3)

TOP, BOT, PT = proj3(TOP3), proj3(BOT3), proj3(P3)
NEAR = proj3(loop_pos(math.pi / 2))                                    # the point of the loop nearest the viewer
U_DB = unit(vec3(DB3)); U_DB2 = unit(vec3(DB3P))                       # on screen
U_R = unit(sub(PT, TOP)); U_R2 = unit(sub(PT, BOT))                    # along r, r′ (towards P)
DB_TIP = add(PT, U_DB, LDB); DB2_TIP = add(PT, U_DB2, LDB)
DBX_TIP = (DB_TIP[0], PT[1]); DBP_TIP = (PT[0], DB_TIP[1]); DB2P_TIP = (PT[0], DB2_TIP[1])
SUM_TIP = (PT[0] + 2 * (DBX_TIP[0] - PT[0]), PT[1])
BAX_TIP = (PT[0] + 86.0, PT[1])

def physics():
    """Everything the figure claims, asserted on the unrounded numbers."""
    r_s, db_s = sub(PT, TOP), sub(DB_TIP, PT)
    r_len = math.hypot(*r_s)
    # 1. dB ⊥ r (on screen and in space), dl ⊥ r
    assert abs(r_s[0] * db_s[0] + r_s[1] * db_s[1]) < 1e-9, 'dB is not perpendicular to r on screen'
    assert abs(dot(DB3, R_TOP3)) < 1e-9 and abs(dot(DL_TOP3, R_TOP3)) < 1e-9, 'dB ⊥ r or dl ⊥ r fails in space'
    assert abs(DB3[2]) < 1e-12 and abs(DB3P[2]) < 1e-12, 'dB must lie in the page'
    # 2. cos θ (dB with the axis) = R / r = 0.5, θ = 60°; r makes 30° with the axis
    cos_t = db_s[0] / math.hypot(*db_s)
    assert abs(cos_t - R / r_len) < 1e-12 and abs(cos_t - 0.5) < 1e-12, f'cos θ = {cos_t}, R/r = {R / r_len}'
    assert abs(math.degrees(math.acos(cos_t)) - 60) < 1e-9 and abs(math.degrees(math.atan2(R, XP)) - 30) < 1e-9
    # 3. |r| = 2R, r² = x² + R², x = √3 R = 17.3 cm for R = 10 cm
    assert abs(r_len - 2 * R) < 1e-9 and abs(r_len ** 2 - (XP ** 2 + R ** 2)) < 1e-6, f'|r| = {r_len}'
    assert f'{X_CM:.1f}' == '17.3' and abs(XP / R - math.sqrt(3)) < 1e-12
    # 4. dB′ is the mirror image of dB in the axis
    assert abs(DB2_TIP[0] - DB_TIP[0]) < 1e-9 and abs((DB2_TIP[1] - PT[1]) + (DB_TIP[1] - PT[1])) < 1e-9, 'dB′ is not the mirror of dB'
    # 5. the sense of the current: ⊙ at the top gives dB with positive axial and upward parts; ⊗ at the bottom: axial +, downward
    assert DL_TOP3 == (0.0, 0.0, 1.0) and abs(DL_BOT3[2] + 1) < 1e-12 and abs(DL_BOT3[1]) < 1e-12
    assert DB3[0] > 0 and DB3[1] > 0, f'top element: dB ∝ {DB3} must have axial + and upward +'
    assert DB3P[0] > 0 and DB3P[1] < 0 and abs(DB3P[0] - DB3[0]) < 1e-9 and abs(DB3P[1] + DB3[1]) < 1e-9
    assert U_DB[0] > 0 and U_DB[1] < 0, 'on screen dB must point right and up'
    # 6. the near half is the left half, and the current flows DOWN it
    near3 = loop_pos(math.pi / 2); assert near3[2] > 0 and NEAR[0] < O[0] and abs(NEAR[1] - O[1]) < 1e-9
    dl_near = vec3(loop_dl(math.pi / 2)); assert abs(dl_near[0]) < 1e-12 and dl_near[1] > 0, 'the current must point down on the near half'
    # 7. the projected loop is the ellipse that is drawn: centre O, rx = RX, ry = R
    for k in range(72):
        q = proj3(loop_pos(2 * math.pi * k / 72)); assert abs(((q[0] - O[0]) / RX) ** 2 + ((q[1] - O[1]) / R) ** 2 - 1) < 1e-9
    assert abs(TOP[0] - O[0]) < 1e-9 and abs(TOP[1] - (O[1] - R)) < 1e-9 and abs(BOT[1] - (O[1] + R)) < 1e-9
    # 8. the whole loop added up (Biot–Savart, 720 elements): B is along +X (away from the loop), the ⊥ parts cancel,
    #    and the sum equals the bank's result μ0 I R² / 2 (x² + R²)^{3/2}  (μ0 I / 4π set to 1)
    n = 720; B = [0.0, 0.0, 0.0]
    for k in range(n):
        phi = 2 * math.pi * (k + 0.5) / n; pos = loop_pos(phi); dl = tuple(c * R * 2 * math.pi / n for c in loop_dl(phi))
        rv = tuple(P3[i] - pos[i] for i in range(3)); c = cross(dl, rv); rn = norm(rv); B = [B[i] + c[i] / rn ** 3 for i in range(3)]
    closed = 2 * math.pi * R ** 2 / (XP ** 2 + R ** 2) ** 1.5
    assert B[0] > 0 and abs(B[1]) < 1e-9 * B[0] and abs(B[2]) < 1e-9 * B[0] and abs(B[0] / closed - 1) < 1e-9, f'loop sum {B}'
    assert abs(R ** 3 / (XP ** 2 + R ** 2) ** 1.5 - 1 / 8) < 1e-12, 'at this P the field must be one-eighth of the field at the centre'
    # 9. the second θ: the angle at the element between R (towards O) and r equals the angle between dB and the axis
    to_o = unit(sub(O, TOP)); cos2 = to_o[0] * U_R[0] + to_o[1] * U_R[1]; assert abs(cos2 - cos_t) < 1e-12
    # 10. components
    assert abs((DBX_TIP[0] - PT[0]) - LDB * 0.5) < 1e-9 and abs((PT[1] - DBP_TIP[1]) - LDB * math.sin(math.radians(60))) < 1e-9
    assert abs((SUM_TIP[0] - PT[0]) - 2 * LDB * cos_t) < 1e-9
    return dict(r=r_len, cos=cos_t, B=B[0] / closed)

# ---------------------------------------------------------------- drawing helpers
RED, NAVY, BOARD = '#D7332F', '#1B2A4E', '#FEFEFC'      # the player's --pr, --navy and the board
# colour (figure-guide.md, "Colour"): loop s1 blue · r, r′ and the triangle O–dl–P s2/f2 orange · dB and dB′ s6 teal · the components dB_x,
# dB⊥, dB′⊥ s5 purple (all three alike, so colour does not tell which one cancels) · the sum 2 dB_x and B s3 green · red only for the
# current (I, dl, dl′) and the cancel marks · the rest navy (O, R, axis, x, θ, right angles, "r = 2R", "x = √3 R ≈ 17.3 cm")
NP = ' pointer-events="none"'                              # parts that must not catch a tap meant for a pick target

def head(tip, d, size=11.0, half=4.8, fill=None, cls=''):
    base = add(tip, d, -size); n = (-d[1], d[0])
    st = f' style="fill:{fill}"' if fill else ''
    return f'<path class="arrow{" " + cls if cls else ""}"{st} d="M{P_(tip)}L{P_(add(base, n, half))}L{P_(add(base, n, -half))}Z"/>'
def shaft_end(tip, d, size=11.0): return add(tip, d, -(size - 2.0))          # the line stops inside the head
def arc_path(c, r, a0, a1):
    p0, p1 = add(c, dirv(a0), r), add(c, dirv(a1), r); turn = (a1 - a0 + 540) % 360 - 180
    return f'M{P_(p0)}A{f1(r)} {f1(r)} 0 0 {1 if turn > 0 else 0} {P_(p1)}'
def ellipse_arc(phi0, phi1):
    """the part of the loop from φ0 to φ1 (radians, < half a turn), as an SVG arc"""
    a, b = proj3(loop_pos(phi0)), proj3(loop_pos(phi1))
    mid = proj3(loop_pos((phi0 + phi1) / 2)); sweep = 1 if (b[0] - a[0]) * (mid[1] - a[1]) - (b[1] - a[1]) * (mid[0] - a[0]) < 0 else 0
    return f'M{P_(a)}A{f1(RX)} {f1(R)} 0 0 {sweep} {P_(b)}'

# ---------------------------------------------------------------- the wire, drawn as a real round wire
# The loop is a wire in blue insulation, seen at an angle: a tube with a dark edge and a body, both deeper in colour on the half nearer
# the viewer and paler on the far half, a little thicker where it is nearer, a line of light along the side that faces the lamp
# (upper left) and a line of shade on the other side. Its centre line is exactly the ellipse of the projection (asserted in check()).
# No gradients: every shade is a flat fill, so the figure looks the same wherever the player puts it.
WIRE_NEAR, WIRE_FAR, EDGE_NEAR, EDGE_FAR, WIRE_LIGHT = '#1F6FB2', '#86B6DE', '#123F68', '#5C8DB8', '#E3F1FC'
RED_D, RED_L = '#8F1D1A', '#F7B2AC'
LAMP = (-0.7071, -0.7071)                                   # the light comes from the upper left
def mix(a, b, t):
    A, B = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))
def wire_hw(phi): return 3.3 + 0.6 * math.sin(phi)          # half the drawn thickness: 3.9 on the near side, 2.7 on the far side
def wire_n(phi):
    """unit normal of the loop on screen at φ, pointing out of the ellipse"""
    t = vec3(loop_dl(phi)); m = math.hypot(*t); return (-t[1] / m, t[0] / m)
def wire_pt(phi, off=0.0): return add(proj3(loop_pos(phi)), wire_n(phi), off)
def wire_band(phi0, phi1, grow=0.0, steps=2):
    """the piece of the tube from φ0 to φ1 as a closed outline; grow < 0 leaves the dark edge showing, grow > 0 makes a sleeve"""
    ph = [phi0 + (phi1 - phi0) * k / steps for k in range(steps + 1)]
    pts = [wire_pt(q, wire_hw(q) + grow) for q in ph] + [wire_pt(q, -(wire_hw(q) + grow)) for q in reversed(ph)]
    return 'M' + 'L'.join(P_(q) for q in pts) + 'Z'
def wire_line(phi0, phi1, side, steps):
    """a line along the tube: side = +1 on the side that faces the lamp, −1 on the shaded side"""
    ph = [phi0 + (phi1 - phi0) * k / steps for k in range(steps + 1)]
    return 'M' + 'L'.join(P_(wire_pt(q, side * 0.52 * wire_hw(q) * dot(wire_n(q), LAMP) / 0.7071)) for q in ph)
def wire():
    n, eps = 40, math.radians(0.7); out = [[], []]
    for k in range(n):
        a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n; t = (math.sin((a + b) / 2) + 1) / 2       # 0 far … 1 near
        out[0].append(f'<path style="fill:{mix(EDGE_FAR, EDGE_NEAR, t)}" d="{wire_band(a - eps, b + eps)}"/>')
        out[1].append(f'<path style="fill:{mix(WIRE_FAR, WIRE_NEAR, t)}" d="{wire_band(a - eps, b + eps, -0.95)}"/>')
    lines = (f'<path style="fill:none;stroke:{NAVY};stroke-opacity:.22;stroke-width:1.1;stroke-linecap:round" d="{wire_line(0, 2 * math.pi, -1, 72)}Z"/>'
             f'<path style="fill:none;stroke:{WIRE_LIGHT};stroke-opacity:.9;stroke-width:1.2;stroke-linecap:round" d="{wire_line(0, 2 * math.pi, 1, 72)}Z"/>')
    return ''.join(out[0]) + ''.join(out[1]) + lines
def sleeve(phi0, phi1):
    """the current element: a short red piece of the same wire, a little thicker, with its own edge and line of light"""
    return (f'<path style="fill:{RED_D}" d="{wire_band(phi0, phi1, 1.5, 8)}"/><path style="fill:{RED}" d="{wire_band(phi0 + 0.012, phi1 - 0.012, 0.5, 8)}"/>'
            f'<path style="fill:none;stroke:{RED_L};stroke-width:1.3;stroke-linecap:round" d="{wire_line(phi0 + 0.07, phi1 - 0.07, 1, 8)}"/>')
def bead(c, r):
    """a point drawn as a small round bead with a glint"""
    return (f'<circle cx="{f1(c[0])}" cy="{f1(c[1])}" r="{f1(r)}" style="fill:{NAVY}"/>'
            f'<circle cx="{f1(c[0] - r * 0.32)}" cy="{f1(c[1] - r * 0.36)}" r="{f1(r * 0.3)}" style="fill:#FFFFFF;fill-opacity:.8"/>')
def right_angle(c, u, v, s=9.0): return f'M{P_(add(c, u, s))}L{P_(add(add(c, u, s), v, s))}L{P_(add(c, v, s))}'
def text(cls, x, y, s, anchor='start', fill=None):
    a = '' if anchor == 'start' else f' text-anchor="{anchor}"'; st = f' style="fill:{fill}"' if fill else ''
    return f'<text class="{cls}"{st} x="{f1(x)}" y="{f1(y)}"{a}>{s}</text>'
NUM = lambda s: f'<tspan style="font-family:\'Times New Roman\',Times,serif">{s}</tspan>'      # Georgia's digits are old-style (a small 2)
SUB = lambda s, up=False: f'<tspan dy="4" style="font-size:15px{";font-style:normal" if up else ""}">{s}</tspan>'
def cross_mark(c, s=5.5): return f'M{P_((c[0] - s, c[1] - s))}L{P_((c[0] + s, c[1] + s))}M{P_((c[0] - s, c[1] + s))}L{P_((c[0] + s, c[1] - s))}'
def rect(b): return f'<rect x="{f1(b[0])}" y="{f1(b[1])}" width="{f1(b[2] - b[0])}" height="{f1(b[3] - b[1])}" fill="transparent"/>'

UP, DOWN, RIGHT = (0.0, -1.0), (0.0, 1.0), (1.0, 0.0)
SYM_R, SYM_GAP = 6.5, 15.5                                  # ⊙ / ⊗: radius, and distance of its centre from the element
SYM_TOP, SYM_BOT = add(TOP, UP, SYM_GAP), add(BOT, DOWN, SYM_GAP)
ELEM = math.radians(20)                                     # the thick element covers ±20° of the loop
YD = O[1] + 38.0                                            # the x dimension line
MID_DB, MID_DBP, MID_DBX = add(PT, U_DB, LDB / 2), add(PT, UP, (PT[1] - DBP_TIP[1]) / 2), add(PT, RIGHT, (DBX_TIP[0] - PT[0]) / 2)
# the two cancel crosses, 65 % of the way from P to the tips of dB⊥ and dB′⊥: half-way put the lower one on the x dimension line (final check fix 2)
CROSS_FR = 0.65
CROSS_UP, CROSS_DN = add(PT, UP, (PT[1] - DBP_TIP[1]) * CROSS_FR), add(PT, DOWN, (DB2P_TIP[1] - PT[1]) * CROSS_FR)

# labels: (class, x, y of the baseline, anchor, colour, text). Widths in LBW are the browser's (figcheck/check.js prints them).
LB = {
    'O':     ('lb',  O[0] - 6.0,        O[1] + 18.0,       'end',    None,  'O'),
    'R':     ('mth', O[0] - 4.5,        O[1] - 16.0,       'end',    None,  'R'),
    'I':     ('mth', NEAR[0] - 9.0,     NEAR[1] + 6.0,     'end',    RED,   'I'),
    'P':     ('lb',  PT[0] - 10.0,      PT[1] + 28.0,      'middle', None,  'P'),
    'x':     ('mth', O[0] + 44.0,       YD - 6.0,          'middle', None,  'x'),
    'dl':    ('mth', SYM_TOP[0] - SYM_R - 5.0, SYM_TOP[1] + 6.0, 'end', None, 'dl'),
    'r':     ('mth t2', 0, 0, 'middle', None, 'r'),             # placed below, beside the middle of r
    'dB':    ('mth t6', DB_TIP[0] + 6.0,   DB_TIP[1] + 13.0,  'start',  None,  'dB'),
    'dBx':   ('mth t5', MID_DBX[0] + 2.0,  PT[1] + 22.0,      'start',  None,  'dB' + SUB('x')),
    'dBp':   ('mth t5', PT[0] - 7.0,       DBP_TIP[1] + 13.0, 'end',    None,  'dB' + SUB('⊥', True)),
    'th':    ('mth', 0, 0, 'middle', None, 'θ'),
    'dl2':   ('mth', SYM_BOT[0] - SYM_R - 5.0, SYM_BOT[1] + 6.0, 'end', None, 'dl′'),
    'dB2':   ('mth t6', DB2_TIP[0] + 6.0,  DB2_TIP[1] - 1.0,  'start',  None,  'dB′'),
    'sum':   ('mth t3', SUM_TIP[0] - 22.0, PT[1] - 13.0,      'middle', None, NUM('2') + ' dB' + SUB('x')),
    'th2':   ('mth', 0, 0, 'middle', None, 'θ'),
    'Bax':   ('mth t3', BAX_TIP[0] - 8.0,  PT[1] - 11.0,      'middle', None, 'B'),
    'lab_r': ('lb sm', O[0] + 34.0,   O[1] - 11.0,       'start',  None,  'r = 2R'),
    'lab_x': ('lb sm', (O[0] + PT[0]) / 2 + 12.0, YD + 19.0, 'middle', None, f'x = √3 R ≈ {X_CM:.1f} cm'),
}
def _set(k, x, y): c = LB[k]; LB[k] = (c[0], x, y) + c[3:]
_n = (-U_R[1], U_R[0]); _n = _n if _n[1] < 0 else (-_n[0], -_n[1])            # normal of r, pointing up
_m = add(add(TOP, U_R, 0.25 * 2 * R), _n, 10.5); _set('r', _m[0], _m[1] + 1.0)      # nearer the loop, clear of the tap box of dB⊥
TH_R, TH2_R = 22.0, 28.0
_c = add(PT, dirv(-30), TH_R + 12.5); _set('th', _c[0], _c[1] + 5.5)          # θ: on the bisector of the angle, beyond the arc
_c = add(TOP, dirv(46), TH2_R + 18.5); _set('th2', _c[0], _c[1] + 5.5)        # second θ: inside its angle, clear of the far half of the loop
LBW = {'O': 9.3, 'R': 13.5, 'I': 7.7, 'P': 8.9, 'x': 9.9, 'dl': 17.3, 'r': 9.1, 'dB': 24.2, 'dBx': 32.9, 'dBp': 35.4, 'th': 10.9, 'dl2': 22.7,
       'dB2': 29.6, 'sum': 45.7, 'th2': 10.9, 'Bax': 12.9, 'lab_r': 30.8, 'lab_x': 95.0}
def box(k, asc=None, desc=None):
    cls, x, y, anchor = LB[k][:4]; w = LBW[k]
    asc = asc if asc is not None else (10.5 if 'sm' in cls else 12.5); desc = desc if desc is not None else (5.5 if k in ('dBx', 'dBp', 'sum') else 3.5)
    x0 = x if anchor == 'start' else (x - w if anchor == 'end' else x - w / 2); return (x0, y - asc, x0 + w, y + desc)
def lab(k): c = LB[k]; return text(c[0], c[1], c[2], c[5], c[3], c[4])

# tap areas of the pick ask (rules version 2, R4): three separate boxes, each 74 × 72 (at least 48 px on a 360 px phone, where the
# figure is drawn at about 0.675 px a unit), each holding the head and the label of its arrow. The box alone is the tap target:
# the shaft from P stays outside it, so the player's marker is the box and not a ring on top of a label.
PICK = {
    'db':  (226.0, 9.0, 300.0, 81.0),
    'dbp': (134.0, 9.0, 208.0, 81.0),
    'dbx': (226.0, 101.0, 300.0, 173.0),
}

def build():
    p = []
    # the highlight lies under everything, so it is first in the file; it is shown with the answer of the first ask
    p.append(f'<path data-p="tri" class="f2" style="stroke:none"{NP} d="M{P_(O)}L{P_(TOP)}L{P_(PT)}Z"/>')
    far_mid = proj3(loop_pos(-math.pi / 2))
    near = f'M{P_(TOP)}A{f1(RX)} {f1(R)} 0 0 0 {P_(BOT)}'                    # top → left (near) → bottom
    far = f'M{P_(TOP)}A{f1(RX)} {f1(R)} 0 0 1 {P_(BOT)}'                     # top → right (far) → bottom
    assert NEAR[0] < O[0] < far_mid[0]
    # the loop: a real round wire (wire()); `dep` lifts it off the board with a soft shadow
    p.append(f'<g data-p="loop" class="dep"{NP}>{wire()}</g>')
    p.append(f'<g data-p="O"{NP}>{bead(O, 3.2)}{lab("O")}</g>')
    p.append(f'<g data-p="R"{NP}><path class="ln thin" d="M{P_(O)}L{P_(TOP)}"/>{lab("R")}</g>')
    # the current: small glints run along the wire the way the current flows (top → near half → bottom → far half → top;
    # class flow… animates a dashed line along its path, figure-guide.md "Effects"), then the arrowhead and the letter
    flow = near + f'A{f1(RX)} {f1(R)} 0 0 0 {P_(TOP)}'
    p.append(f'<g data-p="I"{NP}><path class="flow7" style="stroke:#FFFFFF;stroke-opacity:.9;stroke-width:1.7;stroke-dasharray:4 14" d="{flow}"/>'
             f'{head(add(NEAR, DOWN, 7.5), DOWN, 14.0, 6.4)}{lab("I")}</g>')
    p.append(f'<path data-p="axis" class="ln dash"{NP} d="M{P_(O)}L{f1(AXIS_END)} {f1(O[1])}"/>')
    p.append(f'<g data-p="P"{NP}>{bead(PT, 3.6)}{lab("P")}</g>')
    a, b = (O[0], YD), (PT[0], YD)
    p.append(f'<g data-p="xdim"{NP}><path class="ln thin" d="M{P_(a)}L{P_(b)}M{f1(a[0])} {f1(YD - 5)}V{f1(YD + 5)}M{f1(b[0])} {f1(YD - 5)}V{f1(YD + 5)}'
             f'M{f1(a[0] + 7)} {f1(YD - 4)}L{P_(a)}L{f1(a[0] + 7)} {f1(YD + 4)}M{f1(b[0] - 7)} {f1(YD - 4)}L{P_(b)}L{f1(b[0] - 7)} {f1(YD + 4)}"/>{lab("x")}</g>')
    sym = lambda c: f'<circle cx="{f1(c[0])}" cy="{f1(c[1])}" r="{f1(SYM_R)}" style="fill:{BOARD};stroke:{NAVY};stroke-width:1.6"/>'
    p.append(f'<g data-p="dl"{NP}>{sleeve(-ELEM, ELEM)}{sym(SYM_TOP)}'
             f'<circle cx="{f1(SYM_TOP[0])}" cy="{f1(SYM_TOP[1])}" r="2.2" style="fill:{NAVY}"/>{lab("dl")}</g>')
    p.append(f'<g data-p="r"{NP}><path class="ln s2" d="M{P_(TOP)}L{P_(PT)}"/>{lab("r")}</g>')
    p.append(f'<path data-p="ra_O" class="ln thin"{NP} d="{right_angle(O, UP, RIGHT)}"/>')
    # dB and its two components: each is a tap target
    p.append(f'<g data-p="dB"><path class="ln s6" style="stroke-width:3.2"{NP} d="M{P_(PT)}L{P_(shaft_end(DB_TIP, U_DB))}"/><g data-pick="db">{head(DB_TIP, U_DB, cls='t6')}{lab("dB")}{rect(PICK["db"])}</g></g>')
    p.append(f'<path data-p="ra_P" class="ln thin"{NP} d="{right_angle(PT, (-U_R[0], -U_R[1]), U_DB, 10.0)}"/>')
    p.append(f'<g data-p="dBx"><path class="ln s5" style="stroke-width:2.4;stroke-dasharray:6 4.5"{NP} d="M{P_(PT)}L{P_(shaft_end(DBX_TIP, RIGHT, 10.0))}"/>'
             f'<g data-pick="dbx">{head(DBX_TIP, RIGHT, 10.0, 4.4, cls='t5')}{lab("dBx")}{rect(PICK["dbx"])}</g></g>')
    dash = 'stroke-width:2.4;stroke-dasharray:6 4.5'
    p.append(f'<g data-p="dBp"><path class="ln s5" style="{dash}"{NP} d="M{P_(PT)}L{P_(shaft_end(DBP_TIP, UP, 10.0))}"/>'
             f'<g data-pick="dbp">{head(DBP_TIP, UP, 10.0, 4.4, cls='t5')}{lab("dBp")}{rect(PICK["dbp"])}</g></g>')
    p.append(f'<path data-p="proj" class="ln thin" style="stroke-dasharray:2 4;stroke-opacity:.65"{NP} d="M{P_(DBP_TIP)}L{P_(DB_TIP)}L{P_(DBX_TIP)}"/>')
    p.append(f'<g data-p="th"{NP}><path class="ln thin" d="{arc_path(PT, TH_R, 0, ang(U_DB))}"/>{lab("th")}</g>')
    p.append(f'<g data-p="dl2"{NP}>{sleeve(math.pi - ELEM, math.pi + ELEM)}{sym(SYM_BOT)}'
             f'<path class="ln thin" d="{cross_mark(SYM_BOT, SYM_R * 0.62)}"/>{lab("dl2")}</g>')
    p.append(f'<path data-p="r2" class="ln thin s2"{NP} d="M{P_(BOT)}L{P_(PT)}"/>')
    p.append(f'<g data-p="dB2"{NP}><path class="ln s6" style="stroke-width:3.2" d="M{P_(PT)}L{P_(shaft_end(DB2_TIP, U_DB2))}"/>{head(DB2_TIP, U_DB2, cls='t6')}{lab("dB2")}</g>')
    p.append(f'<g data-p="dB2p"{NP}><path class="ln s5" style="{dash}" d="M{P_(PT)}L{P_(shaft_end(DB2P_TIP, DOWN, 10.0))}"/>{head(DB2P_TIP, DOWN, 10.0, 4.4, cls='t5')}</g>')
    c = LB['dBp']
    p.append(f'<g data-p="cancel"{NP}><path class="ray dash" d="M{P_(PT)}L{P_(shaft_end(DBP_TIP, UP, 10.0))}"/>{head(DBP_TIP, UP, 10.0, 4.4)}'
             f'<path class="ray dash" d="M{P_(PT)}L{P_(shaft_end(DB2P_TIP, DOWN, 10.0))}"/>{head(DB2P_TIP, DOWN, 10.0, 4.4)}'
             f'<path class="ray" style="stroke-width:2.8" d="{cross_mark(CROSS_UP)}{cross_mark(CROSS_DN)}"/>'
             f'{text(c[0], c[1], c[2], c[5], c[3], RED)}</g>')
    # the green arrow lies on dB_x: a board-coloured strip first covers the blue arrowhead under it, so no blue edge shows beside the green
    p.append(f'<g data-p="sum"{NP}><path style="fill:none;stroke:{BOARD};stroke-width:10.5" d="M{f1(DBX_TIP[0] - 11.5)} {f1(PT[1])}H{f1(DBX_TIP[0] + 1.5)}"/>'
             f'<path class="ln s3" style="stroke-width:4.2" d="M{P_(PT)}L{P_(shaft_end(SUM_TIP, RIGHT, 12.0))}"/>'
             f'{head(SUM_TIP, RIGHT, 12.0, 5.6, cls='t3')}{lab("sum")}</g>')
    p.append(f'<g data-p="th2"{NP}><path class="ln thin" d="{arc_path(TOP, TH2_R, 90, ang(U_R))}"/>{lab("th2")}</g>')
    p.append(f'<g data-p="Bax"{NP}><path class="ln s3" style="stroke-width:4.2" d="M{P_(PT)}L{P_(shaft_end(BAX_TIP, RIGHT, 12.0))}"/>'
             f'{head(BAX_TIP, RIGHT, 12.0, 5.6, cls='t3')}{lab("Bax")}</g>')
    p.append(f'<g data-p="lab_r"{NP}>{lab("lab_r")}</g>')
    p.append(f'<g data-p="lab_x"{NP}>{lab("lab_x")}</g>')
    return (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-label="A circular current loop seen at an angle, and the magnetic field at a point P on its axis">' + ''.join(p) + '</svg>')

ORDER = ['loop', 'O', 'R', 'I', 'axis', 'P', 'xdim', 'dl', 'r', 'ra_O', 'tri', 'dB', 'ra_P', 'dBx', 'dBp', 'proj', 'th', 'dl2', 'r2', 'dB2',
         'dB2p', 'cancel', 'sum', 'th2', 'Bax', 'lab_r', 'lab_x']

# ---------------------------------------------------------------- checks on the SVG as written (1 decimal)
def check(svg):
    bad = []; ok = lambda cond, msg: None if cond else bad.append(msg)
    nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
    def part(name):
        m = re.search(rf'<(\w+) data-p="{name}"[^>]*?(/>|>)', svg); assert m, f'no part {name}'
        if m.group(2) == '/>': return m.group(0)
        end = svg.index(f'</{m.group(1)}>', m.end()); return svg[m.start():end]
    d_of = lambda s, k=0: nums(re.findall(r' d="([^"]+)"', s)[k])
    cosang = lambda u, v: (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    # parts: all there, in the file once each, none shown at the start
    names = re.findall(r'data-p="([^"]+)"', svg)
    ok(sorted(names) == sorted(ORDER), f'parts differ: {sorted(set(names) ^ set(ORDER))}')
    ok('data-on' not in svg, 'every part must start hidden')
    ok(re.findall(r'data-pick="([^"]+)"', svg) == ['db', 'dbx', 'dbp'], 'pick targets must be db, dbx, dbp')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'script, event attribute or link in the figure')
    # the drawn points
    o = d_of(part('R'))[0:2]; top = d_of(part('R'))[2:4]; rr = d_of(part('r')); pt = rr[2:4]
    ok(math.dist(rr[0:2], top) < 0.06, 'r does not start at the top element')
    ax = d_of(part('axis')); ok(abs(ax[1] - ax[3]) < 0.01 and abs(ax[1] - pt[1]) < 0.06 and abs(ax[1] - o[1]) < 0.06, 'O and P are not on the axis')
    ok(ax[2] >= 330, 'the axis must run on to about x = 340')
    ok(abs(top[0] - o[0]) < 0.06, 'R is not perpendicular to the axis')
    Rd, xd, rd = o[1] - top[1], pt[0] - o[0], math.dist(top, pt)
    ok(abs(xd / Rd - math.sqrt(3)) < 0.002, f'x / R = {xd / Rd:.4f}, not √3'); ok(abs(rd / Rd - 2) < 0.002, f'r / R = {rd / Rd:.4f}, not 2')
    dbs = d_of(part('dB')); tip = d_of(part('dB'), 1)[0:2]; ok(math.dist(dbs[0:2], pt) < 0.06, 'dB does not start at P')
    v_db, v_r = (tip[0] - pt[0], tip[1] - pt[1]), (pt[0] - top[0], pt[1] - top[1])
    ok(abs(cosang(v_db, v_r)) < 0.001, f'drawn dB is not perpendicular to drawn r (cos = {cosang(v_db, v_r):.5f})')
    ok(abs(cosang((dbs[2] - dbs[0], dbs[3] - dbs[1]), v_db) - 1) < 1e-5, 'the head of dB is not on its line')
    ok(abs(v_db[0] / math.hypot(*v_db) - 0.5) < 0.001 and v_db[1] < 0, 'cos θ of the drawn dB is not 0.5, or dB does not point up')
    ok(100 <= math.hypot(*v_db) <= 108.1, f'dB is {math.hypot(*v_db):.1f} px long')
    tx = d_of(part('dBx'), 1)[0:2]; tp = d_of(part('dBp'), 1)[0:2]
    ok(abs(tx[1] - pt[1]) < 0.06 and abs(tx[0] - tip[0]) < 0.06, 'dB_x is not the axial part of dB')
    ok(abs(tp[0] - pt[0]) < 0.06 and abs(tp[1] - tip[1]) < 0.06, 'dB⊥ is not the perpendicular part of dB')
    pj = d_of(part('proj')); ok(math.dist(pj[0:2], tp) < 0.06 and math.dist(pj[2:4], tip) < 0.06 and math.dist(pj[4:6], tx) < 0.06, 'the projection lines do not close the rectangle')
    t2 = d_of(part('dB2'), 1)[0:2]; ok(abs(t2[0] - tip[0]) < 0.06 and abs((t2[1] - pt[1]) + (tip[1] - pt[1])) < 0.11, 'dB′ is not the mirror image of dB')
    t2p = d_of(part('dB2p'), 1)[0:2]; ok(abs(t2p[0] - pt[0]) < 0.06 and abs(t2p[1] - t2[1]) < 0.06 and t2p[1] > pt[1], 'the perpendicular part of dB′ must point down')
    bot = d_of(part('r2'))[0:2]; ok(abs(bot[0] - o[0]) < 0.06 and abs((bot[1] - o[1]) - Rd) < 0.06, 'the bottom element is not opposite the top one')
    ts = d_of(part('sum'), 2)[0:2]; ok(abs((ts[0] - pt[0]) - 2 * (tx[0] - pt[0])) < 0.11 and abs(ts[1] - pt[1]) < 0.06, 'the sum is not 2 dB_x along the axis')
    tb = d_of(part('Bax'), 1)[0:2]; ok(tb[0] > pt[0] + 40 and abs(tb[1] - pt[1]) < 0.06, 'B must point along the axis, away from the loop')
    # current: arrowhead on the left (near) half, pointing down; ⊙ above the top element, ⊗ below the bottom one
    ih = nums(re.search(r'class="arrow"[^>]* d="([^"]+)"', part('I')).group(1)); ok(ih[0] < o[0] and ih[1] > ih[3] and ih[1] > ih[5], 'the current arrow must be on the left half and point down')
    fl = re.search(r'class="flow7"[^>]* d="([^"]+)"', part('I')).group(1); fn = nums(fl)
    ok(math.dist(fn[0:2], top) < 0.06 and fl.count(' 0 0 0 ') == 2 and abs(fn[7] - o[0]) < 0.06 and abs(fn[8] - (2 * o[1] - top[1])) < 0.06 and math.dist(fn[-2:], top) < 0.06,
       'the glints of the current must run top → near (left) half → bottom → far half → top')
    # the wire: its centre line is the ellipse of the projection; the near (left) half is thicker and deeper in colour than the far half
    for k in range(24):
        q = wire_pt(2 * math.pi * k / 24); ok(abs(((q[0] - o[0]) / RX) ** 2 + ((q[1] - o[1]) / Rd) ** 2 - 1) < 1e-6, 'the wire is not on the ellipse')
        a, b = wire_pt(2 * math.pi * k / 24, 1.0), wire_pt(2 * math.pi * k / 24, -1.0)
        ok(((a[0] - o[0]) / RX) ** 2 + ((a[1] - o[1]) / Rd) ** 2 > 1 > ((b[0] - o[0]) / RX) ** 2 + ((b[1] - o[1]) / Rd) ** 2, 'the normal of the wire does not point outwards')
    ok(wire_hw(math.pi / 2) > wire_hw(-math.pi / 2) >= 2.2 and wire_hw(math.pi / 2) < RX ** 2 / R / 2, 'wire thickness: near side thicker, and thinner than the tightest bend allows')
    lp = part('loop'); ok(lp.count('<path') == 82 and WIRE_NEAR in lp and WIRE_FAR in lp and 'class="dep"' in lp, 'the wire: 40 edge pieces, 40 body pieces, shade and light')
    ok('⊥' in part('dBp') and '√3' in part('lab_x') and '≈' in part('lab_x') and '17.3 cm' in part('lab_x') and 'r = 2R' in part('lab_r'), 'label text')
    # nothing that gives an answer away: no angle as a number, no result, no r² = x² + R²
    words = re.findall(r'<text[^>]*>(.*?)</text>', svg); plain = [re.sub(r'<[^>]+>', '', w) for w in words]
    ok(not any(re.search(r'°|60|30|\^|²|μ', w) for w in plain), f'an angle or a formula is written on the figure: {plain}')
    ok(set(plain) <= {'O', 'R', 'I', 'P', 'x', 'dl', 'r', 'dB', 'dBx', 'dB⊥', 'θ', 'dl′', 'dB′', '2 dBx', 'B', 'r = 2R', 'x = √3 R ≈ 17.3 cm'}, f'labels: {plain}')
    # canvas: every label and every drawn point inside the edge margin
    ok(W == 400 and 150 <= H <= 240, 'canvas size')
    for k in LB:
        b = box(k); ok(b[0] >= EDGE and b[1] >= EDGE and b[2] <= W - EDGE and b[3] <= H - EDGE, f'label {k} is within {EDGE} px of the edge: {[round(v, 1) for v in b]}')
    for s in re.findall(r' d="([^"]+)"', svg):
        v = nums(re.sub(r'A[\d. ]+? 0 0 [01] ', 'L', s)); xs, ys = v[0::2], v[1::2]
        if 'V' in s: continue
        ok(min(xs) >= EDGE and max(xs) <= W - EDGE and min(ys) >= EDGE and max(ys) <= H - EDGE, f'a line comes within {EDGE} px of the edge: {s[:50]}')
    sizes = [float(x) for x in re.findall(r'font-size:([\d.]+)px', svg)]; ok(all(s >= 15 for s in sizes), f'text below 15 px: {sizes}')
    # tap areas: each at least 32 px, none overlapping, centres at least 48 apart, each holding its arrow's outer half and its label
    ctr = {k: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for k, b in PICK.items()}; ks = list(PICK)
    for k, b in PICK.items(): ok(b[2] - b[0] >= 32 and b[3] - b[1] >= 32, f'tap area {k} is smaller than 32 px')
    for i in range(3):
        for j in range(i + 1, 3):
            a, b = PICK[ks[i]], PICK[ks[j]]
            ok(a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1], f'tap areas {ks[i]} and {ks[j]} overlap')
            ok(math.dist(ctr[ks[i]], ctr[ks[j]]) >= 48, f'tap centres {ks[i]}, {ks[j]} are {math.dist(ctr[ks[i]], ctr[ks[j]]):.0f} apart')
    inside = lambda b, q: b[0] <= q[0] <= b[2] and b[1] <= q[1] <= b[3]
    for k, a, t, l in (('db', MID_DB, DB_TIP, 'dB'), ('dbp', MID_DBP, DBP_TIP, 'dBp'), ('dbx', MID_DBX, DBX_TIP, 'dBx')):
        lbx = box(l); ok(inside(PICK[k], a) and inside(PICK[k], t) and inside(PICK[k], lbx[:2]) and inside(PICK[k], lbx[2:]), f'tap area {k} does not hold its arrow half and label')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print(f'drawn: R = {Rd:.1f}, x = {xd:.1f} (x/R = {xd / Rd:.4f}), r = {rd:.1f} (r/R = {rd / Rd:.4f}), |dB| = {math.hypot(*v_db):.1f}, '
          f'cos(dB, r) = {cosang(v_db, v_r):+.5f}, cos θ = {v_db[0] / math.hypot(*v_db):.4f}')
    print('tap areas: ' + ' · '.join(f'{k} {PICK[k][2] - PICK[k][0]:.0f}×{PICK[k][3] - PICK[k][1]:.0f} centre ({ctr[k][0]:.0f}, {ctr[k][1]:.0f})' for k in ks)
          + ' · centre distances ' + ', '.join(f'{ks[i]}–{ks[j]} {math.dist(ctr[ks[i]], ctr[ks[j]]):.0f}' for i in range(3) for j in range(i + 1, 3)))
    # the cancel crosses: symmetric about the axis, the lower one clear of the x dimension line (its ticks reach YD + 5) by 6 px or more
    ok(abs((CROSS_UP[1] + CROSS_DN[1]) / 2 - PT[1]) < 1e-9 and CROSS_UP[0] == CROSS_DN[0] == PT[0], 'the cancel crosses are not symmetric about the axis')
    ok(CROSS_DN[1] - 5.5 - (YD + 5) >= 6, f'the lower cancel cross is {CROSS_DN[1] - 5.5 - (YD + 5):.1f} px from the x dimension line')
    ok(CROSS_DN[1] + 5.5 <= DB2P_TIP[1] - 10 - 2 and CROSS_UP[1] - 5.5 >= DBP_TIP[1] + 10 + 2, 'a cancel cross touches an arrowhead')
    print(f'cancel crosses at y = {CROSS_UP[1]:.1f} and {CROSS_DN[1]:.1f}; the lower one is {CROSS_DN[1] - 5.5 - (YD + 5):.1f} px clear of the x dimension line')
    print('all checks on the written SVG passed')

if __name__ == '__main__':
    ph = physics()
    print(f'physics: dB ⊥ r (dot = 0), cos θ = R/r = {ph["cos"]:.3f}, r = {ph["r"]:.1f} = 2R, dB′ mirrors dB, ⊙ at the top gives dB up-right, '
          f'loop sum / formula = {ph["B"]:.9f} along +x')
    svg = build(); check(svg)
    open(os.path.join(HERE, f'fig_{NAME}.svg'), 'w', encoding='utf8').write(svg)
    print(f'wrote fig_{NAME}.svg ·', len(svg), 'characters · parts in order:', ' '.join(ORDER))
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json'); L = json.load(open(f, encoding='utf8')); L.setdefault('figures', {})[NAME] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print(f'updated lesson.json → figures["{NAME}"]')
