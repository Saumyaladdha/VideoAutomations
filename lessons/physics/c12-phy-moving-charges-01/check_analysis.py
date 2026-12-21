import math, re

mu0 = 4 * math.pi * 1e-7

# ---------- (a) the derivation, checked by adding up the loop numerically ----------
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(p*q for p, q in zip(a, b))
def norm(a): return math.sqrt(dot(a, a))

def loop_field(I, R, x, n=20000):
    """Biot-Savart summed over a loop in the y-z plane, centre O, point P = (x, 0, 0).
    Current sense: at the top (0, R, 0) the element points along +z (out of the page)."""
    B = [0.0, 0.0, 0.0]; worst_dl_r = 0.0; worst_dB_r = 0.0
    for k in range(n):
        phi = 2*math.pi*(k+0.5)/n; dphi = 2*math.pi/n
        pos = (0.0, R*math.cos(phi), R*math.sin(phi))
        dl = (0.0, -R*math.sin(phi)*dphi, R*math.cos(phi)*dphi)
        r = (x-pos[0], -pos[1], -pos[2])
        rn = norm(r)
        c = cross(dl, r)
        dB = tuple(mu0/(4*math.pi)*I*ci/rn**3 for ci in c)
        worst_dl_r = max(worst_dl_r, abs(dot(dl, r))/(norm(dl)*rn))
        worst_dB_r = max(worst_dB_r, abs(dot(dB, r))/(norm(dB)*rn))
        B = [B[i]+dB[i] for i in range(3)]
    return B, worst_dl_r, worst_dB_r

I, R, x = 2.0, 0.1, 0.25
B, w1, w2 = loop_field(I, R, x)
closed = mu0*I*R**2/(2*(x**2+R**2)**1.5)
print('(a) numeric  B = (%.6e, %.1e, %.1e) T' % tuple(B))
print('    formula  B = %.6e T   ratio %.9f' % (closed, B[0]/closed))
print('    largest |cos(angle between dl and r)| =', '%.1e' % w1, ' -> dl is perpendicular to r for every element')
print('    largest |cos(angle between dB and r)| =', '%.1e' % w2, ' -> dB is perpendicular to r')

# the two elements of the figure: top (0, R, 0) with dl along +z, bottom (0, -R, 0) with dl along -z
top = cross((0, 0, 1), (x, -R, 0)); bot = cross((0, 0, -1), (x, R, 0))
print('    top element    dB is along', top, ' -> axial +, perpendicular +(up)')
print('    bottom element dB is along', bot, ' -> axial +, perpendicular -(down): the perpendicular parts cancel, the axial parts add')
r = math.hypot(x, R)
cos_theta = top[0]/norm(top)     # angle between dB and the axis
print('    cos(theta) between dB and the axis = %.6f ; R/r = %.6f ; x/r = %.6f' % (cos_theta, R/r, x/r))
print('    dB.r for the top element =', dot(top, (x, -R, 0)))

# symbolic identity of the last two lines: (mu0 I R / 4 pi (x^2+R^2)^{3/2}) * 2 pi R = mu0 I R^2 / 2 (x^2+R^2)^{3/2}
lhs = mu0*I*R/(4*math.pi*(x**2+R**2)**1.5)*2*math.pi*R
print('    line "x 2 pi R" = %.6e ; last line = %.6e' % (lhs, closed))
print('    x = 0 gives %.6e ; mu0 I / 2R = %.6e' % (mu0*I*R**2/(2*R**3), mu0*I/(2*R)))

# ---------- (b) the numbers ----------
N, R, I = 100, 0.1, 2.0
B0 = mu0*N*I/(2*R)
print('\n(b) B0 = mu0 N I / 2R = %.6e T  = 4 pi x 10^-4 = %.6e  -> 1.26 x 10^-3 T' % (B0, 4*math.pi*1e-4))
print('    by hand: 4 x 3.14 = %.2f -> 12.56 x 10^-4 = 1.256 x 10^-3 -> 1.26 x 10^-3 T' % (4*3.14))
xs = math.sqrt(3)*R
print('    x = sqrt(3) R = %.5f m = %.2f cm -> 17.3 cm' % (xs, xs*100))
Bx = mu0*N*I*R**2/(2*(xs**2+R**2)**1.5)
print('    check: B(x) = %.6e T ; B0/8 = %.6e T ; B/B0 = %.6f' % (Bx, B0/8, Bx/B0))
print('    (x^2+R^2)^(1/2) = %.4f m = 2R ; x^2/R^2 = %.4f' % (math.hypot(xs, R), xs**2/R**2))
print('    whole loop summed numerically at x = sqrt(3)R, N = 100: %.6e T' % (N*loop_field(I, R, xs)[0][0]))
print('    figure angles at x = sqrt(3)R: theta = %.2f deg, angle of r with the axis = %.2f deg' % (math.degrees(math.atan2(xs, R)), math.degrees(math.atan2(R, xs))))

# ---------- the wrong answers (for the options) ----------
print('\nWrong answers')
print('  N left out, or R = 10 (cm not changed): %.3e T | %.3e T' % (mu0*I/(2*R), mu0*N*I/(2*10)))
print('  the 2 dropped (mu0 N I / R): %.3e T' % (mu0*N*I/R))
print('  straight-wire formula mu0 N I / 2 pi R: %.3e T' % (mu0*N*I/(2*math.pi*R)))
print('  mu0/4pi used for mu0: %.3e T' % (1e-7*N*I/(2*R)))
print('  r taken for x: 2R = %.1f cm' % (2*R*100))
print('  2 not squared (x^2 + R^2 = 2R^2): x = R = %.1f cm' % (R*100))
print('  power 3/2 read as 1 (x^2 + R^2 = 8R^2): x = sqrt(7) R = %.2f cm' % (math.sqrt(7)*R*100))
print('  power 3/2 read as 3 (x^2 + R^2 = 2R^2): x = R = %.1f cm' % (math.sqrt(2-1)*R*100))
print('  B taken as 1/x^3 from the centre, "x = 2R": %.1f cm ; real B/B0 at x = 2R = %.4f' % (2*R*100, R**3/((2*R)**2+R**2)**1.5))
print('  "falls BY one-eighth" (B = 7/8 B0): x = %.2f cm' % (R*100*math.sqrt((8/7)**(2/3)-1)))
x=0.25; R=0.1; I=2.0
print('  (a) with cos(theta) = x/r: mu0 I R x / 2 (x^2+R^2)^{3/2} -> at x = 0 it gives', mu0*I*R*0/(2*R**3), 'T (must be mu0 I / 2R)')
print('  (a) dB added without resolving: mu0 I R / 2 (x^2+R^2) -> at x = 0: %.3e T, right there, but too big elsewhere by r/R' % (mu0*I*R/(2*R*R)))

# ---------- board line lengths, counted as validate.py counts them ----------
def plain(t):
    t = str(t)
    t = re.sub(r'\\(?:vec|hat|bar|lim)\{([^{}]*)\}', r'\1', t)
    for _ in range(3): t = re.sub(r'\{([^{}/]+)/([^{}]+)\}', lambda m: max(m.group(1), m.group(2), key=len), t)
    t = re.sub(r'\*\*|__', '', t)
    return re.sub(r'[_^{}]', '', t)
lines = [
 ('dB = {μ_{0}/4π} · {I dl sin 90°/r^2}, r^2 = x^2 + R^2', '', 'bank, one line'),
 ('dB = {μ_{0}/4π} · {I dl sin 90°/r^2}', '', 'split'),
 ('r^2 = x^2 + R^2', '', 'split'),
 ('dB = {μ_{0}/4π} · {I dl/x^2 + R^2}', '½', ''),
 ('cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}', '', ''),
 ('B = ∮dB cos θ = {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl', '', 'bank, one line'),
 ('B = ∮dB cos θ', '', 'split'),
 ('= {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl', '', 'split, indent'),
 ('B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR', '1', ''),
 ('B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}}', '½', ''),
 ('B_0 = {μ_{0}NI/2R} = {4π × 10^{−7} × 100 × 2/2 × 0.1}', '', 'bank, one line'),
 ('B_0 = {μ_{0}NI/2R}', '', 'split'),
 ('= {4π × 10^{−7} × 100 × 2/2 × 0.1}', '', 'split, indent'),
 ('B_0 = 1.26 × 10^{−3} T', '1', ''),
 ('{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}', '', ''),
 ('(x^2 + R^2)^{1/2} = 2R', '', ''),
 ('x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10', '', 'bank, one line'),
 ('x^2 = 3R^2 ⇒ x = √{3} R', '', 'split'),
 ('= 1.732 × 10 cm', '', 'split, indent, unit added'),
 ('x ≈ 17.3 cm', '1', ''),
]
print('\nLine lengths (limit 44; 40 with a mark)')
for t, m, note in lines:
    L = len(plain(t)); lim = 40 if m else 44
    print('  %2d %s %-4s %s   %s' % (L, 'ok ' if L <= lim else 'LONG', m, t, ('[' + note + ']') if note else ''))
