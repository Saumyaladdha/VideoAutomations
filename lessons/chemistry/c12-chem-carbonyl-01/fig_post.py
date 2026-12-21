"""Lesson-local post-processing for the reaction figures written by subjects/chemistry/tools/smiles.py (round 1 screen fix 1).

usage (from the project root): python3 lessons/chemistry/c12-chem-carbonyl-01/fig_post.py <fig.svg> --over "..." [--under "..."]... [--label "line1|line2"]...
  Crops the empty space around the two structures, puts the arrow conditions back at font 17 (subscripts 12,
  ^{+} as a superscript), the names at font 20 just under the structures ("|" splits a name into two lines),
  and lengthens the arrow to fit its conditions. Keeps the parts m1, a1, m2, n1, n2 so the lesson can show them.
  --under may be given more than once: each is one line under the arrow."""
import re, sys

INK, RED, FONT = '#1B2A4E', '#D7332F', 'Outfit,sans-serif'
FS_NAME, FS_COND, FS_SUB = 20, 17, 12


def width(t, fs):
    t = re.sub(r'\^\{([^}]*)\}', r'\1', t)
    return sum(0.33 if c in ' ,.()-+' else 0.56 for c in t) * fs


def rich(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;')
    t = re.sub(r'\^\{([^}]*)\}', lambda m: f'<tspan dy="-7" font-size="{FS_SUB}">{m.group(1)}</tspan><tspan dy="7"></tspan>', t)
    return re.sub(r'(?<=[A-Za-z)])(\d+)', lambda m: f'<tspan dy="4" font-size="{FS_SUB}">{m.group(1)}</tspan><tspan dy="-4"></tspan>', t)


def main():
    a = sys.argv[1:]; path = a[0]; over, under, labels = [], [], []; i = 1
    while i < len(a):
        {'--over': over, '--under': under, '--label': labels}[a[i]].append(a[i + 1]); i += 2
    svg = open(path, encoding='utf8').read()
    mols = []
    for k in (1, 2):
        m = re.search(rf'<g data-p="m{k}" transform="translate\(([\d.]+) ([\d.]+)\)">(.*?)</g>(?=<text data-p="n{k}"|<g data-p|</svg>)', svg, re.S)
        tx, ty, body = float(m.group(1)), float(m.group(2)), m.group(3)
        nums = [float(v) for d in re.findall(r"d='([^']*)'", body) for v in re.findall(r'-?\d+\.?\d*', d)]
        xs, ys = nums[0::2], nums[1::2]
        mols.append(dict(body=body, x0=min(xs), x1=max(xs), y0=min(ys) + ty, y1=max(ys) + ty, ty=ty))
    H = float(re.search(r'viewBox="0 0 [\d.]+ ([\d.]+)"', svg).group(1))
    mid = float(re.search(r'<path d="M[\d.]+ ([\d.]+)H', svg).group(1))
    L = max(62, max(width(t, FS_COND) for t in over + under) + 14)
    pad, gap = 6, 11
    # horizontal layout: m1 | gap | arrow L | gap | m2
    dx1 = pad - mols[0]['x0']; ax = mols[0]['x1'] + dx1 + gap; dx2 = ax + L + gap - mols[1]['x0']
    m1c = (mols[0]['x0'] + mols[0]['x1']) / 2 + dx1; m2c = (mols[1]['x0'] + mols[1]['x1']) / 2 + dx2
    top = min(mols[0]['y0'], mols[1]['y0'], mid - 10 - FS_COND * len(over)) - pad
    base = max(mols[0]['y1'], mols[1]['y1'], mid + 20 + 19 * (len(under) - 1)) + (FS_NAME + 8 if labels else 0)  # no names: no name row (visual review v1 fix 4)
    oy = -top  # shift everything up so the top is at 0
    parts = []
    lines = [l.split('|') for l in labels]
    for k, (mol, dx, cx) in enumerate(((mols[0], dx1, m1c), (mols[1], dx2, m2c))):
        parts.append(f'<g data-p="m{k + 1}" transform="translate({dx:.1f} {mol["ty"] + oy:.1f})">{mol["body"]}</g>')
        if k == 0:
            g = f'<g data-p="a1"><path d="M{ax:.1f} {mid + oy:.1f}H{ax + L - 8:.1f}" stroke="{INK}" stroke-width="2.2" fill="none"/><path d="M{ax + L:.1f} {mid + oy:.1f}l-11 -5.5v11z" fill="{INK}"/>'
            for j, t in enumerate(over):
                g += f'<text x="{ax + L / 2:.1f}" y="{mid + oy - 10 - 19 * (len(over) - 1 - j):.1f}" text-anchor="middle" font-size="{FS_COND}" fill="{RED}" font-family="{FONT}">{rich(t)}</text>'
            for j, t in enumerate(under):
                g += f'<text x="{ax + L / 2:.1f}" y="{mid + oy + 21 + 19 * j:.1f}" text-anchor="middle" font-size="{FS_COND}" fill="{RED}" font-family="{FONT}">{rich(t)}</text>'
            parts.append(g + '</g>')
        if k < len(lines):
            ls = lines[k]
            ts = ''.join(f'<tspan x="{cx:.1f}" dy="{0 if j == 0 else FS_NAME + 3}">{t}</tspan>' for j, t in enumerate(ls))
            parts.append(f'<text data-p="n{k + 1}" x="{cx:.1f}" y="{base + oy:.1f}" text-anchor="middle" font-size="{FS_NAME}" fill="{INK}" font-family="{FONT}">{ts}</text>')
    nlines = max(len(l) for l in lines) if lines else 0
    W = mols[1]['x1'] + dx2 + pad
    left = min([0] + [cx - width(t, FS_NAME) / 2 - pad for (cx, ls) in zip((m1c, m2c), lines) for t in ls])
    right = max([W] + [cx + width(t, FS_NAME) / 2 + pad for (cx, ls) in zip((m1c, m2c), lines) for t in ls])
    Ht = base + oy + (FS_NAME + 3) * max(nlines - 1, 0) + 7   # no names: nothing to subtract (it cut the bottom of both structures)
    aria = re.search(r'aria-label="([^"]*)"', svg).group(1)
    out = (f'<svg viewBox="{left:.0f} 0 {right - left:.0f} {Ht:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">'
           + ''.join(parts) + '</svg>')
    open(path, 'w', encoding='utf8').write(out)
    print(f'post {path} · {right - left:.0f} × {Ht:.0f} (was {H:.0f} high) · arrow {L:.0f}')


main()
