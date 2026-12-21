#!/usr/bin/env python3
"""The situation of the question, drawn part by part: a peasant deserts his village in Mughal India.

Left: his village under an excessive revenue demand (crimson sack), the panchayat that could not bring a compromise (purple).
Middle: the peasant (blue) walking away along the path.
Right: uncultivated land (green) and two landholders who both beckon him (teal), i.e. competition over labour: the two halves of Reason (R).
The "Workers wanted!" sign (part wantlb) shows only after the tap, so the pick cannot be won by matching words.
After the verdict on (A): the peasant farms the new land (part "farm" replaces "walk").

Parts: vil (on) · tax · pan · walk · land · want · wantlb · farm.  Picks: pan · land · want.
usage: python3 fig_flight.py           write fig_flight.svg
       python3 fig_flight.py --write   also put it into lesson.json as figures.flight
Standard library only."""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 178
GROUND = 130


def person(x, feet, h, cls, arm=None, lean=0):
    """A simple standing figure: head, body, legs, arms. arm = (dx, dy) of the right hand from the shoulder."""
    r = h * 0.13
    hy = feet - h + r
    neck = hy + r
    hip = feet - h * 0.42
    sh = neck + h * 0.08
    ax, ay = arm if arm else (h * 0.2, h * 0.28)
    return (f'<circle class="ln {cls}" cx="{x + lean:.1f}" cy="{hy:.1f}" r="{r:.1f}"/>'
            f'<path class="ln {cls}" d="M{x + lean:.1f} {neck:.1f}L{x:.1f} {hip:.1f}'
            f'M{x:.1f} {hip:.1f}L{x - h * 0.14:.1f} {feet}M{x:.1f} {hip:.1f}L{x + h * 0.14:.1f} {feet}'
            f'M{x + lean * 0.8:.1f} {sh:.1f}L{x - h * 0.2:.1f} {sh + h * 0.28:.1f}'
            f'M{x + lean * 0.8:.1f} {sh:.1f}L{x + lean * 0.8 + ax:.1f} {sh + ay:.1f}"/>')


def hut(x, w, h):
    top = GROUND - h
    return (f'<rect class="ln" x="{x}" y="{top}" width="{w}" height="{h}" fill="#fff"/>'
            f'<path class="ln" d="M{x - 6} {top}L{x + w / 2} {top - h * 0.7}L{x + w + 6} {top}Z" fill="#fff"/>'
            f'<rect class="ln thin" x="{x + w / 2 - 6}" y="{GROUND - 18}" width="12" height="18"/>')


def tufts(x0, x1, y, step, cls):
    return ''.join(f'<path class="ln thin {cls}" d="M{x - 4} {y - 9}L{x} {y}L{x + 4} {y - 9}M{x} {y}V{y - 11}"/>'
                   for x in range(x0, x1 + 1, step))


def sprouts(x0, x1, y, step):
    return ''.join(f'<path class="ln s3" d="M{x} {y}V{y - 12}M{x} {y - 6}q-6 -3 -8 -9M{x} {y - 8}q6 -3 8 -8"/>'
                   for x in range(x0, x1 + 1, step))


def build():
    G = GROUND
    p = []
    p.append(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
             f'aria-label="A peasant leaves his village with its heavy revenue demand and goes to uncultivated land where two landholders compete for his labour">')
    # village: ground and two huts, there from the start
    p.append(f'<g data-p="vil" data-on><path class="ln thin" d="M8 {G}H392"/>'
             + hut(20, 42, 30) + hut(76, 36, 26)
             + f'<text class="lb sm" x="34" y="{G + 21}">Village</text></g>')
    # the excessive revenue demand: a heavy sack pressing on the village
    p.append('<g data-p="tax"><g transform="translate(6 -22) scale(0.8)">'
             '<path class="ln s4 f4 dep" d="M44 50q-4 -10 8 -12h22q12 2 8 12q22 14 16 38q-4 14 -36 14q-32 0 -34 -14q-4 -24 16 -38z"/>'
             '<path class="ln s4" d="M46 50h34"/></g>'
             '<path class="ln s4" d="M44 64v9m-5 -5l5 6l5 -6M82 64v12m-5 -5l5 6l5 -6"/>'
             '<text class="lb sm t4" x="94" y="22">Excessive</text>'
             '<text class="lb sm t4" x="94" y="39">revenue demand</text></g>')
    # the panchayat under its tree: no compromise
    p.append(f'<g data-p="pan" data-pick="pan">'
             f'<rect x="126" y="50" width="66" height="{H - 50}" fill="transparent"/>'
             f'<path class="ln s5" d="M160 {G}V90"/><path class="ln s5 f5" d="M142 88q-14 -4 -8 -18q-2 -16 16 -16q8 -12 20 -2q16 0 12 16q10 14 -8 20z"/>'
             + person(146, G, 34, 's5') + person(174, G, 34, 's5', arm=(-7, 14))
             + f'<text class="lb sm t5" x="128" y="{G + 21}">Panchayat</text>'
             f'<text class="lb sm t5" x="128" y="{G + 38}">no compromise</text></g>')
    # the peasant walking away along the path
    p.append(f'<g data-p="walk"><path class="flow1" d="M200 {G + 8}H252"/>'
             f'<path class="ln s1" d="M246 {G + 2}l8 6l-8 6"/>'
             + person(222, G, 46, 's1 bold', arm=(-14, -12), lean=3)
             + f'<path class="ln s1" d="M212 {G - 51}l22 -14"/><circle class="ln s1 f1" cx="208" cy="{G - 48}" r="7"/>'
             f'<text class="lb sm t1" x="190" y="58">Peasant</text></g>')
    # uncultivated land elsewhere
    p.append(f'<g data-p="land" data-pick="land"><rect x="256" y="{G - 24}" width="136" height="{H - G + 24}" fill="transparent"/>'
             f'<path class="ln s3 f3" d="M258 {G}q4 -16 26 -18h80q22 2 26 18z"/>'
             + tufts(272, 378, G - 2, 18, 's3')
             + f'<text class="lb sm t3" x="262" y="{G + 21}">Uncultivated land</text></g>')
    # two landholders elsewhere both beckon the peasant: competition over labour
    p.append(f'<g data-p="want" data-pick="want"><rect x="244" y="30" width="148" height="{G - 54}" fill="transparent"/>'
             + person(268, G - 24, 44, 's6', arm=(-14, -14))
             + person(382, G - 24, 50, 's6', arm=(-20, -20)) + '</g>')
    # the sign, shown only after the tap so the words cannot give the answer away
    p.append(f'<g data-p="wantlb"><path class="ln s6" d="M323 {G - 24}V80"/>'
             '<rect class="ln s6 f6" x="290" y="40" width="66" height="40" rx="5"/>'
             '<text class="lb sm t6" x="296" y="57">Workers</text><text class="lb sm t6" x="296" y="74">wanted!</text></g>')
    # after the verdict: the peasant farms the new land
    p.append('<g data-p="farm">' + sprouts(266, 350, G - 4, 14)
             + person(350, G - 2, 44, 's1 bold', arm=(-16, 10))
             + f'<path class="ln s1" d="M334 {G - 26}l-12 24h-8"/>'
             + '</g>')
    p.append('</svg>')
    return ''.join(p)


def check(svg):
    import re
    assert 'script' not in svg.lower() and 'foreignobject' not in svg.lower()
    for x, y in re.findall(r'<text[^>]* x="([\d.]+)" y="([\d.]+)"', svg):
        assert 8 <= float(x) <= W - 8 and 8 <= float(y) <= H - 8, (x, y)
    parts = set(re.findall(r'data-p="([^"]+)"', svg))
    assert parts == {'vil', 'tax', 'pan', 'walk', 'land', 'want', 'wantlb', 'farm'}, parts
    assert set(re.findall(r'data-pick="([^"]+)"', svg)) == {'pan', 'land', 'want'}


if __name__ == '__main__':
    svg = build(); check(svg)
    open(os.path.join(HERE, 'fig_flight.svg'), 'w').write(svg)
    if '--write' in sys.argv:
        path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path))
        L.setdefault('figures', {})['flight'] = svg
        open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('figures.flight written into lesson.json')
    print('ok', len(svg), 'characters')
