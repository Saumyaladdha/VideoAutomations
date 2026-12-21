"""Lesson-local colour pass for the reaction figures (figure-guide.md, "Colour"). Run after fig_post.py.

usage (from the project root): python3 lessons/chemistry/c12-chem-carbonyl-01/fig_colour.py <fig.svg> m1=1 m2=5
  Each molecule part mN gets palette colour N for its carbon skeleton (bonds sN) and its name nN (tN).
  Hetero-atoms keep one colour across the lesson: O crimson (4), N teal (6); Na takes its molecule's colour.
  The arrow a1 stays navy; its reagents and conditions are pink (8).
  Only colours change: the old colour stays as the attribute fallback, the class sets the palette colour."""
import re, sys

NAVY, O_RED, N_BLUE = '#1B2A4E', '#FF0000', '#0000FF'
HEX = {1: '#1F6FB2', 2: '#D97706', 3: '#1E8C5A', 4: '#C8384E', 5: '#7A4FB0', 6: '#0E8C8C', 7: '#B8860B', 8: '#C2459A'}
O_C, N_C, COND_C = 4, 6, 8


def colour_mol(body, c):
    def bond(m):
        cls, d, style = m.group(1), m.group(2), m.group(3)
        sm = re.search(r'stroke:(#[0-9A-Fa-f]{6});', style)
        if not sm: return m.group(0)
        old = sm.group(1).upper()
        n = {NAVY: c, O_RED: O_C, N_BLUE: N_C}.get(old)
        if n is None: return m.group(0)
        style = style.replace(sm.group(0), '')
        cls = f'{cls} s{n}' if cls else f's{n}'
        return f"<path class='{cls}' d='{d}' style='{style}' stroke='{HEX[n]}' />"
    body = re.sub(r"<path (?:class='([^']*)' )?d='([^']*)' style='([^']*)' />", bond, body)

    def glyph(m):
        n = {NAVY: c, O_RED: O_C, N_BLUE: N_C}.get(m.group(3).upper())
        if n is None: return m.group(0)
        return f"<path class='{m.group(1)} t{n}' d='{m.group(2)}' fill='{HEX[n]}'/>"
    return re.sub(r"<path class='([^']*)' d='([^']*)' fill='(#[0-9A-Fa-f]{6})'/>", glyph, body)


def main():
    path, specs = sys.argv[1], dict(a.split('=') for a in sys.argv[2:])
    svg = open(path, encoding='utf8').read()
    if re.search(r"class='(?:[^']* )?s\d+'", svg): sys.exit(f'{path} is already coloured: make it again with its fig_*.sh')
    for part, n in specs.items():
        n = int(n); k = part[1:]
        svg = re.sub(rf'(<g data-p="{part}" [^>]*>)(.*?)(</g>(?=<text data-p="n{k}"|<g data-p|<text data-p|</svg>))',
                     lambda m: m.group(1) + colour_mol(m.group(2), n) + m.group(3), svg, flags=re.S)
        svg = re.sub(rf'<text data-p="n{k}" ([^>]*?)fill="{NAVY}"', rf'<text data-p="n{k}" class="t{n}" \1fill="{HEX[n]}"', svg)
    # the reagents and conditions over and under the arrow
    def arrow(m):
        return re.sub(r'<text ([^>]*?)fill="#D7332F"', rf'<text class="t{COND_C}" \1fill="{HEX[COND_C]}"', m.group(0))
    svg = re.sub(r'<g data-p="a1">.*?</g>', arrow, svg, flags=re.S)
    open(path, 'w', encoding='utf8').write(svg)
    print(f'colour {path} · ' + ' '.join(f'{p}={n}' for p, n in specs.items()))


main()
