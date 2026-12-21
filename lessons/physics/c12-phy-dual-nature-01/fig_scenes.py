#!/usr/bin/env python3
"""The picture figures of c12-phy-dual-nature-01 (figure polish: drawn as real things): street, thr, photons, wall.

usage: python3 fig_scenes.py            check the physics, write fig_<name>.svg
       python3 fig_scenes.py --write    ... and put them into lesson.json → figures

street   the opening challenge, set in an evening street: a real street light (steel pole, arm, lamp head with a glass bowl) with a
         photocell on top (a glass bulb, the caesium cathode as an orange coating under its dome, the anode below). A girl holds a torch
         of DIM BLUE light on the left and a boy a torch of BRIGHT RED light on the right, both aimed at the cell. The student taps
         the torch that keeps the lamp OFF (pick: blue, red). Blue 450 nm: E = hc/λ = 2.76 eV > 2.14 eV, electrons come out, the
         relay keeps the lamp off. Red 700 nm: 1.77 eV < 2.14 eV, no electron however bright. The photon waves in the two beams
         are drawn to scale: λ_blue : λ_red = 450 : 700. Parts: sky (there from the start), pole, lamp, cell, blue, red, elec.
thr      part (i): an energy ladder, drawn as a solid pillar beside a block of caesium. The top of the block (and the orange dashed
         level) is φ_0 = 2.14 eV; the green pillar just reaches it (hν_0 = φ_0). Parts: base, need, ph0.
photons  part (iii): dim against brighter daylight of the same frequency, on a caesium plate. Each photon is the same gold wave (hν);
         each frees one electron. Parts: dim, dimE, bri, briE, same.
wall     part (iv): the same ladder as thr. The red-light pillar 1.77 eV stops 0.37 eV short of φ_0 = 2.14 eV.
         Parts: base, need, ph7, gap.
Every height is to scale (52 px for 1 eV). Part names and pick values are the ones lesson.json uses.
Colours (figure-guide.md): photocell cathode and caesium orange 2 (as φ_0 everywhere), blue light 1, red light crimson 4, lamp gold 7,
photon energy pillars green 3 (just enough) and crimson 4 (red light), electrons blue 1, the shortfall purple 5, photons gold 7.
People, the sun and the cloud come from the scene kit (pipeline/tools/scene.py).
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K

H_PL, C, E = 6.63e-34, 3e8, 1.6e-19
PHI = 2.14
ev = lambda nm: H_PL * C / (nm * 1e-9) / E
E_BLUE, E_RED = ev(450), ev(700)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
NAVY = '#1B2A4E'
PAL = K.C                                    # the player's eight line colours
LAM_RED = 15.0                               # px for one wavelength of the red light in the street beams
LAM_BLUE = LAM_RED * 450 / 700               # blue is shorter in the true ratio


def check():
    assert E_BLUE > PHI, E_BLUE
    assert abs(E_RED - 1.77) < 0.01 and E_RED < PHI, E_RED
    assert abs(round(PHI - 1.77, 2) - 0.37) < 1e-9
    assert abs(LAM_BLUE / LAM_RED - 450 / 700) < 1e-9
    print(f'blue 450 nm: {E_BLUE:.2f} eV > {PHI} eV (emits) · red 700 nm: {E_RED:.2f} eV < {PHI} eV (no emission) · short by {PHI - 1.77:.2f} eV')


def wave(x0, y0, x1, y1, amp=4.5, n=4, cls='ln s7', packet=False):
    """a photon: a short wavy arrow from (x0, y0) to (x1, y1) with n full waves; packet=True lets the wave swell and die like a wave packet"""
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    pts = []
    for k in range(73):
        t = k / 72; env = (1 - max(0, t - .85) / .15) * (min(1, t / .18) if packet else 1)
        s = amp * math.sin(t * n * 2 * math.pi) * env
        pts.append((x0 + ux * L * t + nx * s, y0 + uy * L * t + ny * s))
    d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts)
    tip = (x1 + ux * 6, y1 + uy * 6)
    hd = f'M{f(tip[0] - 8 * ux - 4.2 * nx)} {f(tip[1] - 8 * uy - 4.2 * ny)}L{f(tip[0])} {f(tip[1])}L{f(tip[0] - 8 * ux + 4.2 * nx)} {f(tip[1] - 8 * uy + 4.2 * ny)}'
    return f'<path class="{cls}" fill="none" d="{d}"/><path class="{cls}" fill="none" d="{hd}"/>'


def torch(cx, cy, ang, col, lens):
    """a hand torch centred at (cx, cy) pointing at angle ang (degrees, 0 = right, negative = up): ribbed body, flared head, glass"""
    body, dark = K.col(col, 'mid'), PAL[col]
    up = -1 if abs(ang) > 90 else 1          # the shine stays on the upper side when the torch points left
    return (f'<g transform="rotate({f(ang)} {f(cx)} {f(cy)})" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect x="{f(cx - 21)}" y="{f(cy - 6.5)}" width="33" height="13" rx="4" fill="{body}"/>'
            f'<rect x="{f(cx - 18)}" y="{f(cy - 4.6 * up - (0 if up > 0 else 2.4))}" width="26" height="2.4" rx="1.2" fill="#FFFFFF" opacity=".5" stroke="none"/>'
            f'<path d="M{f(cx - 12)} {f(cy - 6.5)}V{f(cy + 6.5)}M{f(cx - 7)} {f(cy - 6.5)}V{f(cy + 6.5)}M{f(cx - 2)} {f(cy - 6.5)}V{f(cy + 6.5)}" fill="none" stroke="{dark}" stroke-width="1.5" opacity=".75"/>'
            f'<rect x="{f(cx + 1)}" y="{f(cy - 9.6 * up - (0 if up > 0 else -6.6) - (3 if up > 0 else 6.6))}" width="7" height="3" rx="1.2" fill="{dark}" stroke-width="1.4"/>'
            f'<path d="M{f(cx + 11)} {f(cy - 6.5)}L{f(cx + 22)} {f(cy - 11.5)}V{f(cy + 11.5)}L{f(cx + 11)} {f(cy + 6.5)}Z" fill="{dark}"/>'
            f'<ellipse cx="{f(cx + 22)}" cy="{f(cy)}" rx="3.4" ry="11.5" fill="{lens}" stroke-width="1.7"/></g>')


def street():
    W, H = 400, 232
    G = 198                                   # top of the pavement
    cx, cy, r = 212, 30, 17                   # the photocell's glass bulb
    FEET, KH = G + 5, 74                      # the two students: where they stand, how tall
    k = KH / 100
    GX, BX = 27, 373
    hand_l, hand_r = (GX + 33 * k, FEET - 78 * k), (BX - 33 * k, FEET - 78 * k)      # the pointing hand of the scene kit's person
    tl, tr = (cx - 6, cy + 3), (cx + 6, cy + 3)                                      # where each beam meets the cell
    def aim(t, tgt):
        d = (tgt[0] - t[0], tgt[1] - t[1]); L = math.hypot(*d); return (d[0] / L, d[1] / L), math.degrees(math.atan2(d[1], d[0]))
    ul, al = aim(hand_l, tl); ur, ar = aim(hand_r, tr)
    cl, cr = (hand_l[0] + 9 * ul[0], hand_l[1] + 9 * ul[1]), (hand_r[0] + 9 * ur[0], hand_r[1] + 9 * ur[1])      # torch centres
    hl, hr = (cl[0] + 23 * ul[0], cl[1] + 23 * ul[1]), (cr[0] + 23 * ur[0], cr[1] + 23 * ur[1])                  # the glass of each torch
    def beam(h, tgt, half_src, half_tgt):
        dx, dy = tgt[0] - h[0], tgt[1] - h[1]; l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l
        p = [(h[0] + nx * half_src, h[1] + ny * half_src), (tgt[0] + nx * half_tgt, tgt[1] + ny * half_tgt),
             (tgt[0] - nx * half_tgt, tgt[1] - ny * half_tgt), (h[0] - nx * half_src, h[1] - ny * half_src)]
        return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in p) + 'Z'
    def packets(h, u, starts, lam, cycles, amp, cls, off=0):
        """photon wave packets along a beam: each `cycles` wavelengths long, starting `s` px from the torch, `off` px to the side"""
        nx, ny = -u[1], u[0]; o = ''
        for s in starts:
            a = (h[0] + u[0] * s + nx * off, h[1] + u[1] * s + ny * off); e = lam * cycles
            o += wave(a[0], a[1], a[0] + u[0] * e, a[1] + u[1] * e, amp=amp, n=cycles, cls=cls, packet=True)
        return o
    Ll, Lr = math.hypot(tl[0] - hl[0], tl[1] - hl[1]), math.hypot(tr[0] - hr[0], tr[1] - hr[1])
    blue_waves = packets(hl, ul, (35, 67), LAM_BLUE, 3, 3.2, 'ln thin s1')          # clear of the pole (28 px along) and of the arm
    red_waves = packets(hr, ur, (Lr * .06, Lr * .36, Lr * .64), LAM_RED, 2, 3.6, 'ln s4', 6) + packets(hr, ur, (Lr * .2, Lr * .5), LAM_RED, 2, 3.6, 'ln s4', -6)
    # ---- the evening street behind everything (there from the start)
    bld = [(58, 30, 50, 0), (90, 24, 72, 1), (116, 34, 40, 0), (152, 24, 56, 1), (252, 30, 46, 1), (284, 26, 76, 0), (312, 34, 42, 1), (346, 22, 58, 0)]
    town = ''
    for (x, w, h, c) in bld:
        town += f'<rect x="{x}" y="{G - h}" width="{w}" height="{h}" fill="{("#D9D7EF", "#E4DDF1")[c]}"/>'
        for i in range(int(h // 16)):
            for j in range(int(w // 11)):
                if (x + 3 * i + 5 * j) % 3: town += f'<rect x="{x + 4 + j * 10}" y="{G - h + 6 + i * 14}" width="4" height="5" rx="1" fill="#FFF3C2"/>'
    sky = (f'<g data-p="sky" data-on=""><defs><linearGradient id="street-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCE5FA"/><stop offset=".55" stop-color="#F1E8F5"/><stop offset="1" stop-color="#FFE9CE"/></linearGradient>'
           f'<radialGradient id="street-glass" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#E3F1FB"/><stop offset="1" stop-color="#C3DDF2"/></radialGradient>'
           f'<linearGradient id="street-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C3CCDA"/><stop offset="1" stop-color="#7C89A2"/></linearGradient></defs>'
           f'<rect x="3" y="3" width="394" height="{H - 6}" rx="14" fill="url(#street-sky)"/>'
           f'<path d="M34 24a12 12 0 1 0 14 17a10 10 0 0 1 -14 -17Z" fill="#FFF7D6" stroke="#E6D08A" stroke-width="1.4" stroke-linejoin="round"/>'
           f'<circle cx="84" cy="30" r="1.5" fill="#F4DD98"/><circle cx="300" cy="46" r="1.5" fill="#F4DD98"/><circle cx="352" cy="74" r="1.3" fill="#F4DD98"/><circle cx="20" cy="76" r="1.3" fill="#F4DD98"/>'
           + town +
           f'<circle cx="194" cy="{G - 13}" r="13" fill="#D3E7D8"/><circle cx="228" cy="{G - 10}" r="10" fill="#DCEDDF"/><path d="M194 {G}v-12M228 {G}v-9" stroke="#B9CDBF" stroke-width="2.4" stroke-linecap="round"/>'
           f'<path d="M3 {G}H397V{H - 17}Q397 {H - 3} 383 {H - 3}H17Q3 {H - 3} 3 {H - 17}Z" fill="#DFE4EC"/>'
           f'<rect x="3" y="{G}" width="394" height="9" fill="#F3EEE3"/>'
           f'<path d="M3 {G + 9}H397" stroke="#B9C2D0" stroke-width="1.6"/><path d="M3 {G}H397" stroke="{NAVY}" stroke-width="2.4"/>'
           f'<path d="M{"M".join(f"{x} {G + 1.5}V{G + 8}" for x in range(40, 390, 46))}" stroke="#D2CBBB" stroke-width="1.3"/></g>')
    # ---- the two beams lie behind the lamp: each belongs to its torch's part
    beam_blue = (f'<g data-p="blue"><path d="{beam(hl, tl, 5, 6)}" fill="#3F8FD8" opacity=".2"/></g>')
    beam_red = (f'<g data-p="red"><path class="glow" d="{beam(hr, tr, 9, 13)}" fill="#F0566B" opacity=".42"/><path d="{beam(hr, tr, 4, 6)}" fill="#FFC2C9" opacity=".55"/>{red_waves}</g>')
    # ---- the street light: pole with a curved arm
    arm = f'M100 {G - 6}V98Q100 64 130 62L188 59'
    pole = (f'<g data-p="pole"><ellipse cx="102" cy="{G + 4}" rx="20" ry="3.2" fill="{NAVY}" opacity=".13"/>'
            f'<path d="{arm}" fill="none" stroke="{NAVY}" stroke-width="8.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{arm}" fill="none" stroke="#9AA7BC" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M98.8 {G - 12}V100" fill="none" stroke="#E3E9F2" stroke-width="1.4" stroke-linecap="round"/>'
            f'<rect x="92" y="{G - 11}" width="16" height="14" rx="3" fill="#74819B" stroke="{NAVY}" stroke-width="2.2"/>'
            f'<path d="M95 {G - 6}H105" stroke="#AEB9CB" stroke-width="1.6" stroke-linecap="round"/></g>')
    # ---- the lamp head: steel housing, glass bowl below (not lit)
    lamp = (f'<g data-p="lamp"><g class="dep"><path d="M184 60Q183 54 191 53.5L238 50.5Q252 50 254 59Q254.5 64 249 64H189Q184.5 64 184 60Z" fill="url(#street-steel)" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path class="s7 f7" d="M197 64Q222 81 247 64Z" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M207 66.4Q214 69.6 223 70" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M192 57.5L236 54.6" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity=".7"/></g>'
            f'<text class="lb t7" x="222" y="99" text-anchor="middle">lamp</text></g>')
    # ---- the photocell: glass bulb on a socket, the caesium cathode under the dome, the anode below it
    ca = 11.5; a0 = math.radians(205); a1 = math.radians(335)
    c0, c1 = (cx + ca * math.cos(a0), cy + ca * math.sin(a0)), (cx + ca * math.cos(a1), cy + ca * math.sin(a1))
    cell = (f'<g data-p="cell"><rect x="{cx - 7}" y="{cy + r - 2.5}" width="14" height="8.5" rx="2" fill="#5E6B86" stroke="{NAVY}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#street-glass)" fill-opacity=".93" stroke="{NAVY}" stroke-width="2.3"/>'
            f'<path d="M{cx} {cy + r - 1}V{cy + 8}" stroke="{NAVY}" stroke-width="1.8" stroke-linecap="round"/><circle cx="{cx}" cy="{cy + 6}" r="2.6" fill="#DCE3EE" stroke="{NAVY}" stroke-width="1.6"/>'
            f'<path class="ln s2 bold" fill="none" d="M{f(c0[0])} {f(c0[1])}A{ca} {ca} 0 0 1 {f(c1[0])} {f(c1[1])}"/>'
            f'<path d="M{cx - 11.5} {cy - 8}Q{cx - 9} {cy - 13} {cx - 4} {cy - 14.4}" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>'
            f'<path class="ln thin" d="M180 15L{cx - r - 1} 21"/><path class="ln thin s2" d="M180 35Q190 33 {f(c0[0] - 2)} {f(c0[1] + .5)}"/>'
            f'<text class="lb" x="177" y="22" text-anchor="end">photocell</text><text class="lb t2" x="177" y="41" text-anchor="end">caesium</text></g>')
    # ---- the two students with their torches
    girl = K.student(GX, FEET, KH, 'girl', pose='pointing', facing='right', top=8)
    boy = K.student(BX, FEET, KH, 'boy', pose='pointing', facing='left', top=6)
    grip = lambda h, u: f'<ellipse cx="{f(h[0] + u[0] * 1.5)}" cy="{f(h[1] + u[1] * 1.5)}" rx="4.4" ry="3.4" transform="rotate({f(math.degrees(math.atan2(u[1], u[0])) + 90)} {f(h[0] + u[0] * 1.5)} {f(h[1] + u[1] * 1.5)})" fill="{K.SKIN["medium"]}" stroke="{NAVY}" stroke-width="1.8"/>'
    blue = (f'<g data-p="blue" data-pick="blue"><ellipse cx="{GX}" cy="{FEET + 1}" rx="15" ry="2.6" fill="{NAVY}" opacity=".13"/>{blue_waves}{girl}{torch(*cl, al, 1, "#D6ECFF")}{grip(hand_l, ul)}'
            f'<text class="lb t1" x="10" y="{H - 8}">dim blue</text>'
            f'<rect x="4" y="112" width="116" height="{H - 4 - 112}" fill="transparent"/></g>')
    red = (f'<g data-p="red" data-pick="red"><ellipse cx="{BX}" cy="{FEET + 1}" rx="15" ry="2.6" fill="{NAVY}" opacity=".13"/>{boy}{torch(*cr, ar, 4, "#FFE9D6")}{grip(hand_r, ur)}'
           f'<text class="lb t4" x="{W - 10}" y="{H - 8}" text-anchor="end">bright red</text>'
           f'<rect x="{W - 120}" y="112" width="116" height="{H - 4 - 112}" fill="transparent"/></g>')
    # ---- electrons crossing from the cathode to the anode (shown with the answer)
    elec = (f'<g data-p="elec"><path class="flow1" d="M{cx - 7} {cy - 8}L{cx - 2} {cy + 4}"/><path class="flow1" d="M{cx} {cy - 10}V{cy + 2}"/><path class="flow1" d="M{cx + 7} {cy - 8}L{cx + 2} {cy + 4}"/></g>')
    return (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="An evening street: a street light with a photocell on top; a girl shines a dim blue torch and a boy a bright red torch at the cell">'
            + sky + beam_blue + beam_red + pole + lamp + cell + blue + red + elec + '</svg>')


def ladder(name, bars):
    """an energy ladder drawn as real things: a floor, a block of caesium whose top is the level φ_0 = 2.14 eV (with the orange
    dashed level across), and photon-energy pillars (label, eV, colour, part, x). 52 px for 1 eV."""
    W, H = 400, 192
    B, K_EV = 160, 52                         # floor y, px per eV
    top = B - PHI * K_EV
    BX0 = 306                                 # left face of the caesium block
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Energy of one photon against the work function of caesium">',
         f'<defs><linearGradient id="{name}-metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FDE8C8"/><stop offset=".5" stop-color="#F8CF96"/><stop offset="1" stop-color="#EFB061"/></linearGradient>'
         f'<linearGradient id="{name}-round" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1B2A4E" stop-opacity=".1"/><stop offset=".22" stop-color="#FFFFFF" stop-opacity=".7"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="#1B2A4E" stop-opacity=".2"/></linearGradient></defs>',
         f'<g data-p="base"><ellipse cx="214" cy="{B + 8}" rx="182" ry="4" fill="{NAVY}" opacity=".1"/>'
         f'<rect x="36" y="{B}" width="356" height="6" rx="3" fill="#DDE3EC" stroke="{NAVY}" stroke-width="2.2"/>'
         f'<text class="lb" x="40" y="{B + 23}">energy of ONE photon</text></g>',
         f'<g data-p="need"><g class="dep"><path d="M{BX0} {B}V{f(top + 7)}Q{BX0} {f(top)} {BX0 + 7} {f(top)}H392V{B}Z" fill="url(#{name}-metal)" stroke="{PAL[2]}" stroke-width="2.4" stroke-linejoin="round"/>'
         f'<path d="M{BX0 + 7} {f(top + 9)}V{B - 8}" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
         f'<path d="M{BX0 + 22} {f(top + 26)}h22M{BX0 + 40} {f(top + 48)}h26M{BX0 + 20} {f(top + 72)}h18M{BX0 + 46} {f(top + 92)}h24" fill="none" stroke="#E09A48" stroke-width="1.8" stroke-linecap="round" opacity=".7"/></g>'
         f'<path class="ln dash s2 bold" d="M40 {f(top)}H{BX0}"/>'
         f'<text class="lb t2" x="40" y="{f(top - 10)}">φ<tspan dy="5" font-size="15">0</tspan><tspan dy="-5"> = 2.14 eV</tspan></text><text class="lb t2" x="{(BX0 + 392) // 2}" y="{f(top - 10)}" text-anchor="middle">caesium</text></g>']
    for (lab, e, col, part, x) in bars:
        y = B - e * K_EV; d = f'M{x} {f(y)}V{B}A28 5 0 0 0 {x + 56} {B}V{f(y)}'
        s.append(f'<g data-p="{part}" class="lq"><path class="s{col}" d="{d}Z" fill="{K.mix(K.T[col], PAL[col], .3)}" stroke-width="2.6" stroke-linejoin="round"/><path d="{d}Z" fill="url(#{name}-round)"/>'
                 f'<ellipse class="s{col}" cx="{x + 28}" cy="{f(y)}" rx="28" ry="5" fill="#FFFFFF" stroke-width="2.6"/><ellipse class="f{col}" cx="{x + 28}" cy="{f(y)}" rx="26.6" ry="3.7" opacity=".75"/></g>'
                 f'<g data-p="{part}"><text class="lb t{col}" x="{x - 8}" y="{f(y + e * K_EV / 2 + 6)}" text-anchor="end">{lab}</text></g>')
        if part == 'ph7':
            s.append(f'<g data-p="gap"><path class="ln s5 bold" d="M{x + 70} {f(top)}V{f(y)}M{x + 64} {f(top)}H{x + 76}M{x + 64} {f(y)}H{x + 76}"/>'
                     f'<text class="lb t5" x="{x + 84}" y="{f((top + y) / 2 + 6)}">0.37 eV short</text></g>')
    s.append('</svg>')
    return ''.join(s)


def photons():
    W, H = 400, 206
    PB, PF, PT = 149, 157, 168                # the caesium plate: back edge of its top face, front edge, bottom
    LAND = 153                                # where a photon meets the top face
    def panel(x0, n, tag):
        xs = [x0 + 55, x0 + 125] if n == 2 else [x0 + 26 + i * 37 for i in range(n)]
        ph = ''.join(wave(x + 14, 80, x, LAND - 6, amp=4, n=3, cls='ln s7') for x in xs)
        el = ''
        for x in xs:
            ex, ey = x + 18, 131
            el += (f'<path class="ln thin s1" d="M{f(ex - 8)} {ey + 9}l-4 6M{f(ex - 3)} {ey + 11}l-3.4 5.2"/>'
                   f'<circle cx="{f(ex)}" cy="{ey}" r="6.6" fill="url(#photons-e)" stroke="{PAL[1]}" stroke-width="2"/>'
                   f'<path class="ln thin s1" d="M{f(ex + 5)} {ey - 7}l8 -12m-7.4 3.2l7.4 -3.2l-.6 8"/>')
        return ph, el
    def plate(x0):
        return (f'<ellipse cx="{x0 + 96}" cy="{PT + 3}" rx="88" ry="3.6" fill="{NAVY}" opacity=".13"/>'
                f'<path d="M{x0 + 10} {PF}H{x0 + 182}V{PT - 4}Q{x0 + 182} {PT} {x0 + 178} {PT}H{x0 + 14}Q{x0 + 10} {PT} {x0 + 10} {PT - 4}Z" fill="url(#photons-front)" stroke="{PAL[2]}" stroke-width="2.2" stroke-linejoin="round"/>'
                f'<path d="M{x0 + 10} {PF}L{x0 + 20} {PB}H{x0 + 172}L{x0 + 182} {PF}Z" fill="#FEEBCB" stroke="{PAL[2]}" stroke-width="2.2" stroke-linejoin="round"/>'
                f'<path d="M{x0 + 30} {PB + 3}H{x0 + 120}" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".9"/>')
    def room(x0, fill):
        return (f'<rect x="{x0 - 8}" y="34" width="188" height="144" rx="12" fill="{fill}"/>'
                f'<path d="M{x0 - 8} 162H{x0 + 180}V166Q{x0 + 180} 178 {x0 + 168} 178H{x0 + 4}Q{x0 - 8} 178 {x0 - 8} 166Z" fill="#D9E1EC" opacity=".8"/>')
    dph, del_ = panel(14, 2, 'dim')
    bph, bel = panel(214, 4, 'bri')
    dim_sky = K.sun(14 + 152, 56, 8, face=False) + K.cloud(14 + 142, 61, 48)
    bri_sky = f'<circle cx="{214 + 152}" cy="56" r="22" fill="#FFE27A" opacity=".45"/>' + K.sun(214 + 152, 56, 10.5, face=False)
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dim daylight: two photons free two electrons from the caesium plate. Brighter light of the same frequency: four photons free four electrons">',
         '<defs><linearGradient id="photons-front" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6C383"/><stop offset="1" stop-color="#E9A24C"/></linearGradient>'
         '<radialGradient id="photons-e" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#8DC3F0"/><stop offset="1" stop-color="#2F7FC4"/></radialGradient>'
         '<linearGradient id="photons-day" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4C4"/><stop offset=".6" stop-color="#E9F4FD"/><stop offset="1" stop-color="#E1F0FC"/></linearGradient></defs>',
         f'<g data-p="dim">{room(14, "#E6ECF4")}{dim_sky}{plate(14)}<text class="lb" x="24" y="56">dim</text>{dph}</g>',
         f'<g data-p="dimE">{del_}<text class="lb sm t1" x="24" y="{H - 10}">2 photons → 2 electrons</text></g>',
         f'<g data-p="bri">{room(214, "url(#photons-day)")}{bri_sky}{plate(214)}<text class="lb" x="224" y="56">brighter</text>{bph}</g>',
         f'<g data-p="briE">{bel}<text class="lb sm t1" x="224" y="{H - 10}">4 photons → 4 electrons</text></g>',
         f'<g data-p="same"><text class="lb t7" x="200" y="22" text-anchor="middle">each photon: hν, the same</text></g>',
         '</svg>']
    return ''.join(s)


FIGS = {
    'street': street(),
    'thr': ladder('thr', [('hν₀', PHI, 3, 'ph0', 100)]),
    'photons': photons(),
    'wall': ladder('wall', [('1.77 eV', 1.77, 4, 'ph7', 100)]),
}
PARTS = {'street': {'sky', 'pole', 'lamp', 'cell', 'blue', 'red', 'elec'}, 'thr': {'base', 'need', 'ph0'},
         'photons': {'dim', 'dimE', 'bri', 'briE', 'same'}, 'wall': {'base', 'need', 'ph7', 'gap'}}

if __name__ == '__main__':
    check()
    for k, v in FIGS.items():
        assert '<script' not in v and not re.search(r'\son\w+=', v)
        assert set(re.findall(r'data-p="([^"]+)"', v)) == PARTS[k], (k, set(re.findall(r'data-p="([^"]+)"', v)))
        assert [m for m in re.findall(r'data-on', v)] == (['data-on'] if k == 'street' else []), k      # only the street's sky is there from the start
        open(os.path.join(HERE, f'fig_{k}.svg'), 'w', encoding='utf8').write(v); print(f'wrote fig_{k}.svg · {len(v)} characters')
    assert set(re.findall(r'data-pick="([^"]+)"', FIGS['street'])) == {'blue', 'red'}
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p, encoding='utf8'))
        L['figures'].update(FIGS); json.dump(L, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('updated lesson.json → figures', list(FIGS))
