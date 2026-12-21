#!/usr/bin/env python3
"""Figure `prism` for c12-prism-min-deviation-01: an equilateral prism (A = 60°, n = √2) with five ray states.

usage: python3 lessons/c12-prism-min-deviation-01/fig_prism.py            # checks the physics, writes fig_prism.svg
       python3 lessons/c12-prism-min-deviation-01/fig_prism.py --write    # ... and puts the SVG into lesson.json → figures.prism

Parts, in the order Sir names them:
  pr              the prism (there from the start)
  lbA             apex arc + "A = 60°"
  st0 … st4       the ray for i = 30, 38, 45, 55, 65°: incident ray, ray inside, emergent ray (with arrowheads)
  lbd0 … lbd4     the deviation of that state: incident ray continued (dashed), emergent ray traced back (dashed),
                  the δ arc where the two dashed lines meet, and the letter δ
  nrm             normals at the entry and exit points of the goal state (st2) with the i and e arcs
  lbi, lbe        "i = 45°", "e = 45°" between each ray and its normal (goal state)
  lbpar           "inside ray ∥ base" + a green dotted line under the inside ray (goal state)
The refract/hit maths traces each ray through the prism with Snell's law.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A_DEG, N = 60.0, math.sqrt(2)
I_LIST = [30, 38, 45, 55, 65]
GOAL = 2
H_VIEW = 236
NIN, NOUT = 22, 36          # normal length inside / outside the glass

# equilateral prism: side 216, apex up
apex = (200.0, 22.0)
bl = (92.0, 22.0 + 108.0 * math.sqrt(3))
br = (308.0, 22.0 + 108.0 * math.sqrt(3))

def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return (dx / L, dy / L)
def refract(d, nrm, n1, n2):
    """d: unit direction of travel; nrm: unit normal pointing back into the incident medium."""
    c = -(nrm[0] * d[0] + nrm[1] * d[1]); r = n1 / n2; k = 1 - r * r * (1 - c * c)
    return (r * d[0] + (r * c - math.sqrt(k)) * nrm[0], r * d[1] + (r * c - math.sqrt(k)) * nrm[1])
def hit(p, d, a, b):
    """where the line p + t·d meets the line through a and b"""
    ex, ey = b[0] - a[0], b[1] - a[1]; den = d[0] * ey - d[1] * ex
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den; return (p[0] + t * d[0], p[1] + t * d[1])
def meet(p, d, q, e):
    den = d[0] * e[1] - d[1] * e[0]; t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den; return (p[0] + t * d[0], p[1] + t * d[1])
add = lambda p, d, s=1.0: (p[0] + s * d[0], p[1] + s * d[1])
ang = lambda v: math.degrees(math.atan2(v[1], v[0]))          # SVG angle (y down), degrees
dirv = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
f1 = lambda x: f'{x:.1f}'
P = lambda p: f'{f1(p[0])} {f1(p[1])}'

fl = unit(bl, apex); nl_out = (fl[1], -fl[0])           # left face, outward normal (left-up)
fr = unit(apex, br); nr_out = (fr[1], -fr[0])           # right face, outward normal (right-up)
M = ((bl[0] + apex[0]) / 2, (bl[1] + apex[1]) / 2)      # entry point: the midpoint of the left face

def physics(i):
    """the textbook numbers for A = 60°, n = √2"""
    r1 = math.degrees(math.asin(math.sin(math.radians(i)) / N)); r2 = A_DEG - r1
    e = math.degrees(math.asin(N * math.sin(math.radians(r2))))
    return dict(r1=r1, r2=r2, e=e, dev=i + e - A_DEG)

def state(i):
    nin = (-nl_out[0], -nl_out[1]); th = math.atan2(nin[1], nin[0]) - math.radians(i)
    d = (math.cos(th), math.sin(th))                     # incident direction
    ins = refract(d, nl_out, 1.0, N)                     # inside the glass
    Q = hit(M, ins, apex, br)                            # exit point on the right face
    out = refract(ins, (-nr_out[0], -nr_out[1]), N, 1.0)  # emergent direction
    X = meet(M, d, Q, out)                               # incident line meets the emergent line traced back
    P0 = add(M, d, -92); P3 = add(Q, out, 92)
    return dict(i=i, d=d, ins=ins, out=out, M=M, Q=Q, X=X, P0=P0, P3=P3, **physics(i))

ST = [state(i) for i in I_LIST]

# ---------- simple collision helpers (estimates; the real check is done in the browser by figcheck/check.js)
def seg_pts(a, b, step=1.5):
    L = math.dist(a, b); n = max(2, int(L / step)); return [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
def box_dist(box, pts):
    x0, y0, x1, y1 = box; best = 1e9
    for (x, y) in pts:
        dx = max(x0 - x, 0, x - x1); dy = max(y0 - y, 0, y - y1); best = min(best, math.hypot(dx, dy))
    return best
def text_box(x, y, w, anchor='start', asc=11.0, desc=3.5):
    x0 = x if anchor == 'start' else (x - w if anchor == 'end' else x - w / 2); return (x0, y - asc, x0 + w, y + desc)

prism_pts = seg_pts(apex, br) + seg_pts(br, bl) + seg_pts(bl, apex)
LBA = (180.0, 44.0)                     # "A = 60°" just left of the apex, outside the glass (text-anchor end)
lbA_box = text_box(*LBA, 52, 'end')

def ray_lines(s, ext_len, back_extra=0):
    """the drawn lines of one state, for clearance checks"""
    fwd_end = add(s['X'], s['d'], ext_len)
    return dict(inc=seg_pts(s['P0'], s['M']), ins=seg_pts(s['M'], s['Q']), out=seg_pts(s['Q'], s['P3']),
                fwd=seg_pts(s['M'], fwd_end), back=seg_pts(s['Q'], add(s['X'], s['out'], -back_extra)))

def normals(s):
    return dict(n1=seg_pts(add(M, nl_out, -NIN), add(M, nl_out, NOUT)), n2=seg_pts(add(s['Q'], nr_out, -NIN), add(s['Q'], nr_out, NOUT)))

def place_delta(s, extra):
    """the nearest point to X inside the δ angle where the letter δ (ink about 6 × 9 px in the player's font) clears every line"""
    a0, a1 = ang(s['d']), ang(s['out'])
    for r in [x * 0.5 for x in range(36, 200)]:
        for fr in (0.5, 0.42, 0.58, 0.34, 0.66, 0.26, 0.74):
            c = add(s['X'], dirv(a0 + fr * (a1 - a0)), r); box = (c[0] - 3.5, c[1] - 4.5, c[0] + 3.5, c[1] + 4.5)
            if all(box_dist(box, o) >= 4.1 for o in extra + [prism_pts]):
                return c, r
    raise SystemExit(f'no room for δ in state i={s["i"]}')

def arc_path(c, r, a0, a1):
    """the short arc from angle a0 to angle a1 (degrees, SVG y-down)"""
    p0, p1 = add(c, dirv(a0), r), add(c, dirv(a1), r); turn = (a1 - a0 + 540) % 360 - 180
    return f'M{P(p0)}A{f1(r)} {f1(r)} 0 0 {1 if turn > 0 else 0} {P(p1)}'

def arrow(at, d, size=9.0, half=4.2):
    tip = add(at, d, size / 2); base = add(at, d, -size / 2); nx, ny = -d[1], d[0]
    return f'<path class="arrow" d="M{P(tip)}L{P(add(base, (nx, ny), half))}L{P(add(base, (nx, ny), -half))}Z"/>'

g = ST[GOAL]
NRM = normals(g)
# labels of the goal state, between each ray and its normal
LBI = (M[0] - 31, M[1] + 1.0)          # text-anchor end
LBE = (g['Q'][0] + 31, g['Q'][1] + 1.0)  # text-anchor start
LBPAR_Y = M[1] + 33
lbi_box = text_box(*LBI, 54, 'end'); lbe_box = text_box(*LBE, 54, 'start'); lbpar_box = text_box(200, LBPAR_Y, 124, 'middle')
PAR_Y = M[1] + 8; PAR_X = (172.0, 228.0)

parts, DELTA = [], []
for k, s in enumerate(ST):
    # how far the dashed incident line runs beyond X: far enough to frame the δ angle
    ext = 0
    lines = None
    for ext in range(40, 90, 2):
        lines = ray_lines(s, ext)
        c, r = place_delta(s, list(lines.values()) + ([NRM['n1'], NRM['n2'], seg_pts(lbe_box[:2], lbe_box[2:]), seg_pts(lbi_box[:2], lbi_box[2:])] if k == GOAL else []) + [seg_pts(lbA_box[:2], lbA_box[2:]), seg_pts((lbA_box[0], lbA_box[3]), (lbA_box[2], lbA_box[1]))])
        if r + 10 <= ext: break
    # the δ arc at X: just inside the letter when the letter is close, else small; always clear of the faces and the inside ray
    ra = max(10.0, min(18.0, r - 8))
    arc_pts = lambda rr: [add(s['X'], dirv(ang(s['d']) + t * (ang(s['out']) - ang(s['d'])) / 10), rr) for t in range(11)]
    while ra > 9 and any(box_dist((p[0], p[1], p[0], p[1]), prism_pts + lines['ins']) < 4 for p in arc_pts(ra)):
        ra -= 0.5
    DELTA.append(dict(c=c, r=r, ext=ext, ra=ra))
    fwd_end = add(s['X'], s['d'], ext)
    rays = (f'<g data-p="st{k}"><path class="ray" d="M{P(s["P0"])}L{P(s["M"])}L{P(s["Q"])}L{P(s["P3"])}"/>'
            + arrow(add(s['P0'], s['d'], 0.5 * math.dist(s['P0'], s['M'])), s['d']) + arrow(add(s['Q'], s['out'], 0.55 * 92), s['out']) + '</g>')
    dev = (f'<g data-p="lbd{k}"><path class="ray dash" d="M{P(s["M"])}L{P(fwd_end)}"/><path class="ray dash" d="M{P(s["Q"])}L{P(s["X"])}"/>'
           f'<path class="ln thin" d="{arc_path(s["X"], ra, ang(s["d"]), ang(s["out"]))}"/>'
           f'<text class="lb sm g" x="{f1(c[0])}" y="{f1(c[1] + 4.5)}" text-anchor="middle">δ</text></g>')
    parts.append(rays + dev)

# normals and the i, e arcs (goal state)
q2 = g['Q']
nrm = ('<g data-p="nrm">'
       f'<path class="ln dash" d="M{P(add(M, nl_out, -NIN))}L{P(add(M, nl_out, NOUT))}"/>'
       f'<path class="ln dash" d="M{P(add(q2, nr_out, -NIN))}L{P(add(q2, nr_out, NOUT))}"/>'
       f'<path class="ln thin" d="{arc_path(M, 17, ang((-g["d"][0], -g["d"][1])), ang(nl_out))}"/>'
       f'<path class="ln thin" d="{arc_path(q2, 17, ang(nr_out), ang(g["out"]))}"/>'
       '</g>')
apex_arc = arc_path(apex, 17, ang(unit(apex, br)), ang(unit(apex, bl)))
svg = ('<svg viewBox="0 0 400 236" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A ray of light passing through an equilateral glass prism">'
       f'<g data-p="pr" data-on><path class="fill2 dr" pathLength="1" d="M{P(apex)}L{P(br)}L{P(bl)}Z"/></g>'
       f'<g data-p="lbA"><path class="ln thin" d="{apex_arc}"/><text class="lb sm" x="{f1(LBA[0])}" y="{f1(LBA[1])}" text-anchor="end">A = 60°</text></g>'
       + ''.join(parts) + nrm
       + f'<text data-p="lbi" class="lb sm r" x="{f1(LBI[0])}" y="{f1(LBI[1])}" text-anchor="end">i = 45°</text>'
       + f'<text data-p="lbe" class="lb sm r" x="{f1(LBE[0])}" y="{f1(LBE[1])}">e = 45°</text>'
       + f'<g data-p="lbpar"><path class="ln good" style="stroke-width:3" stroke-dasharray="3 5" d="M{f1(PAR_X[0])} {f1(PAR_Y)}H{f1(PAR_X[1])}"/>'
       + f'<text class="lb sm g" x="200" y="{f1(LBPAR_Y)}" text-anchor="middle">inside ray ∥ base</text></g>'
       + '</svg>')

# ---------------- checks, made on the numbers as written in the SVG (1 decimal)
def check():
    bad = []
    ok = lambda cond, msg: None if cond else bad.append(msg)
    nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
    face_dist = lambda p, a, b: abs((b[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b[1] - a[1])) / math.dist(a, b)
    on_seg = lambda p, a, b: -0.5 <= ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / math.dist(a, b) <= math.dist(a, b) + 0.5
    angle_between = lambda u, v: math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))))
    tri = nums(re.search(r'data-p="pr"[^>]*><path[^>]* d="([^"]+)"', svg).group(1))
    A_, B_, C_ = (tri[0], tri[1]), (tri[2], tri[3]), (tri[4], tri[5])
    sides = [math.dist(A_, B_), math.dist(B_, C_), math.dist(C_, A_)]
    ok(max(sides) - min(sides) < 0.2, f'prism not equilateral: {sides}')
    ok(abs(angle_between((B_[0] - A_[0], B_[1] - A_[1]), (C_[0] - A_[0], C_[1] - A_[1])) - 60) < 0.05, 'apex angle is not 60°')
    print(f'prism sides {[round(x, 1) for x in sides]}, apex angle {angle_between((B_[0]-A_[0], B_[1]-A_[1]), (C_[0]-A_[0], C_[1]-A_[1])):.2f}°')
    print(' i | r1    | e (label) | δ (status) | drawn i / r1 / r2 / e / δ          | bend on face (px) | δ vertex = X (px)')
    for k, s in enumerate(ST):
        g_ = re.search(rf'<g data-p="st{k}"><path class="ray" d="([^"]+)"', svg).group(1); v = nums(g_)
        p0, m, q, p3 = (v[0], v[1]), (v[2], v[3]), (v[4], v[5]), (v[6], v[7])
        din, dins, dout = (m[0] - p0[0], m[1] - p0[1]), (q[0] - m[0], q[1] - m[1]), (p3[0] - q[0], p3[1] - q[1])
        i_d = angle_between((-din[0], -din[1]), nl_out); r1_d = angle_between(dins, (-nl_out[0], -nl_out[1]))
        r2_d = angle_between(dins, nr_out); e_d = angle_between(dout, nr_out); dv_d = angle_between(din, dout)
        # bends exactly on the faces, inside the face segments
        dM, dQ = face_dist(m, C_, A_), face_dist(q, A_, B_)
        ok(dM < 0.15 and on_seg(m, C_, A_), f'st{k}: entry bend {m} is {dM:.2f} px off the left face')
        ok(dQ < 0.15 and on_seg(q, A_, B_), f'st{k}: exit bend {q} is {dQ:.2f} px off the right face')
        ok(abs(m[0] - M[0]) < 0.06 and abs(m[1] - M[1]) < 0.06, f'st{k}: entry point is not the midpoint of the left face')
        # Snell at both faces with n = √2 (from the drawn points)
        ok(abs(math.sin(math.radians(i_d)) - N * math.sin(math.radians(r1_d))) < 0.004, f'st{k}: Snell fails at entry ({i_d:.2f}, {r1_d:.2f})')
        ok(abs(math.sin(math.radians(e_d)) - N * math.sin(math.radians(r2_d))) < 0.004, f'st{k}: Snell fails at exit ({e_d:.2f}, {r2_d:.2f})')
        ok(abs(r1_d + r2_d - 60) < 0.15, f'st{k}: r1 + r2 = {r1_d + r2_d:.2f}, not A')
        ph = physics(I_LIST[k])
        ok(abs(i_d - I_LIST[k]) < 0.15, f'st{k}: drawn i {i_d:.2f} ≠ {I_LIST[k]}')
        ok(abs(e_d - ph['e']) < 0.2 and abs(dv_d - ph['dev']) < 0.2, f'st{k}: drawn e/δ {e_d:.2f}/{dv_d:.2f} ≠ {ph["e"]:.2f}/{ph["dev"]:.2f}')
        # the δ arc: centred where the incident line meets the emergent line traced back
        dl = re.search(rf'<g data-p="lbd{k}"><path class="ray dash" d="([^"]+)"/><path class="ray dash" d="([^"]+)"/><path class="ln thin" d="([^"]+)"/>', svg)
        fwd, back, arc = nums(dl.group(1)), nums(dl.group(2)), nums(dl.group(3))
        X = meet(m, din, q, dout)
        ok(abs(back[2] - X[0]) < 0.3 and abs(back[3] - X[1]) < 0.3, f'st{k}: dashed back-trace ends at {back[2:4]}, not at X {X}')
        ok(face_dist((back[0], back[1]), A_, B_) < 0.15 and math.dist((back[0], back[1]), q) < 0.1, f'st{k}: back-trace does not start at the exit point')
        ok(face_dist((fwd[2], fwd[3]), p0, m) < 0.3 and abs(fwd[0] - m[0]) < 0.06, f'st{k}: the dashed incident line is not the incident ray continued')
        a0, a1 = (arc[0], arc[1]), (arc[7], arc[8]); ra = arc[2]
        ok(abs(math.dist(a0, X) - ra) < 0.35 and abs(math.dist(a1, X) - ra) < 0.35, f'st{k}: δ arc is not centred on X')
        ok(face_dist(a0, p0, m) < 0.3 and face_dist(a1, q, p3) < 0.3, f'st{k}: δ arc does not run from the incident line to the emergent line')
        print(f'{I_LIST[k]:>3}| {ph["r1"]:5.2f} | {ph["e"]:5.2f} ({ph["e"]:.1f}) | {ph["dev"]:5.2f} ({ph["dev"]:.1f})  | {i_d:5.2f} {r1_d:5.2f} {r2_d:5.2f} {e_d:5.2f} {dv_d:5.2f} | {dM:.2f}, {dQ:.2f}        | X=({X[0]:.1f}, {X[1]:.1f}) arc r={ra}')
    # normals at the goal state's entry and exit points, along the face normals
    nv = re.findall(r'<g data-p="nrm"><path class="ln dash" d="([^"]+)"/><path class="ln dash" d="([^"]+)"/>', svg)[0]
    gs = nums(re.search(rf'<g data-p="st{GOAL}"><path class="ray" d="([^"]+)"', svg).group(1))
    for (lab, seg, pt, face) in (('entry', nums(nv[0]), (gs[2], gs[3]), (C_, A_)), ('exit', nums(nv[1]), (gs[4], gs[5]), (A_, B_))):
        a, b = (seg[0], seg[1]), (seg[2], seg[3]); fv = (face[1][0] - face[0][0], face[1][1] - face[0][1])
        ok(abs(angle_between((b[0] - a[0], b[1] - a[1]), fv) - 90) < 0.1, f'{lab} normal is not perpendicular to its face')
        ok(face_dist(pt, a, b) < 0.15, f'{lab} normal does not pass through the {lab} point')
        ok(face_dist(a, *face) > 5 and face_dist(b, *face) > 5, f'{lab} normal is not drawn on both sides')
    # inside ray of the goal state parallel to the base
    ok(abs(gs[3] - gs[5]) < 0.06, 'goal state: inside ray is not parallel to the base')
    # values written for the lesson (slider labels and statuses)
    for k, s in enumerate(ST):
        print(f'   state {k}: label "{slider_label(k)}" · status "{slider_status(k)}"')
    if bad:
        print('\nFAILED:'); [print('  ', b) for b in bad]; sys.exit(1)
    print('all geometry checks passed')

def slider_label(k):
    s = ST[k]; e = round(s['e'], 1)
    return f'i = {s["i"]}° · e = {e:g}°'
def slider_status(k):
    return 'smallest δ = 30.0°: our answer ✓' if k == GOAL else f'deviation δ = {ST[k]["dev"]:.1f}°'

if __name__ == '__main__':
    check()
    for k, dl in enumerate(DELTA): print(f'   δ letter st{k}: at ({dl["c"][0]:.1f}, {dl["c"][1]:.1f}), {dl["r"]:.0f} px from X, dashed line runs {dl["ext"]} px past X, arc r = {dl["ra"]}')
    open(os.path.join(HERE, 'fig_prism.svg'), 'w', encoding='utf8').write(svg)
    print('wrote fig_prism.svg ·', len(svg), 'characters')
    if '--write' in sys.argv:
        f = os.path.join(HERE, 'lesson.json'); L = json.load(open(f, encoding='utf8')); L['figures']['prism'] = svg
        json.dump(L, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json → figures.prism')
