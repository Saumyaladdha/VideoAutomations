#!/usr/bin/env python3
"""The map of c12-pol-bipolarity-01: where the two photos of the first decision come from.

  map   (section 2, pinned): Europe from the North Sea to the Urals, drawn by pipeline/tools/map.py from the Natural Earth
        boundary data (never by hand). The USSR is today's fifteen republics drawn as one (crimson); East Europe is today's
        Poland, Czechia, Slovakia, Hungary, Romania and Bulgaria drawn as one (teal, the colour of the "control loosens"
        arrow on the wall); Moscow has the blue of Gorbachev's photo (i), Berlin the orange of the Wall's photo (iii).

Parts (data-p), in the order Sir uses them:
  on from the start   outline (today's countries)
  hidden until shown  c_ussr, lab_c_ussr; pin_moscow, lab_moscow; pin_berlin, lab_berlin (the two pins are the tap targets
                      "moscow" and "berlin" of the pick ask); c_east_europe, lab_c_east_europe (after the pick)

Limits of the tool, on purpose not worked around: present-day borders only, so East Germany cannot be shaded (Berlin sits
at the western edge of the teal area, and the status line says that East Berlin was in the Soviet bloc).
Coordinates: Wikipedia (the REST summary of "Berlin" and of "Moscow", read 2026-12-18): Berlin 52.52 N 13.405 E,
Moscow 55.7558 N 37.6178 E. map.py prints the country each pin falls in: Moscow in Russia, Berlin in Germany.

usage: python3 fig_map.py            make fig_map.svg (map.py prints its checks)
       python3 fig_map.py --write    also put it into lesson.json as figures.map
look:  node pipeline/tools/render_svg.js lessons/political-science/c12-pol-bipolarity-01/fig_map.svg out.png --width 366 [--hide]
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(HERE, 'fig_map.svg')

USSR = ['Russia', 'Ukraine', 'Belarus', 'Estonia', 'Latvia', 'Lithuania', 'Moldova', 'Georgia', 'Armenia', 'Azerbaijan',
        'Kazakhstan', 'Uzbekistan', 'Turkmenistan', 'Kyrgyzstan', 'Tajikistan']            # the fifteen republics
EAST = ['Poland', 'Czechia', 'Slovakia', 'Hungary', 'Romania', 'Bulgaria']                # the Soviet bloc in East Europe, as far as today's borders show it
PINS = 'Moscow:55.7558,37.6178:1;Berlin:52.52,13.405:2'                                    # latitude, longitude, colour (1 blue, 2 orange)

if __name__ == '__main__':
    assert len(USSR) == 15
    cmd = [sys.executable, os.path.join(ROOT, 'pipeline', 'tools', 'map.py'), '--bbox', '4,39.8,60,62.6',
           '--countries', f'USSR={"+".join(USSR)}:4,East Europe={"+".join(EAST)}:6', '--shade',
           '--pins', PINS, '--labels', '--pick', 'Moscow,Berlin', '--max-height', '210', '--text', '20', '--out', OUT]   # wide and short, large names: a small phone shows it widest
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    print(r.stdout, end=''); print(r.stderr, end='', file=sys.stderr)
    if r.returncode: sys.exit(r.returncode)
    said = r.stdout + r.stderr
    assert re.search(r'pin_moscow.* in Russia', said) and re.search(r'pin_berlin.* in Germany', said), 'a pin fell in the wrong country'
    svg = open(OUT, encoding='utf-8').read().strip()
    for p in ('outline', 'c_ussr', 'lab_c_ussr', 'c_east_europe', 'lab_c_east_europe', 'pin_moscow', 'lab_moscow', 'pin_berlin', 'lab_berlin'):
        assert f'data-p="{p}"' in svg, p
    assert svg.count('data-pick=') == 2 and 'data-pick="moscow"' in svg and 'data-pick="berlin"' in svg
    if '--write' in sys.argv:
        p = os.path.join(HERE, 'lesson.json'); L = json.load(open(p, encoding='utf-8'))
        L.setdefault('figures', {})['map'] = svg
        open(p, 'w', encoding='utf-8').write(json.dumps(L, ensure_ascii=False, indent=1))
        print('written into lesson.json: figures.map')
