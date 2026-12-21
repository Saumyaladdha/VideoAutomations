#!/usr/bin/env python3
"""The recap picture of the explainer demo (shown on the end card): the closed metal car beside the closed steel tiffin,
the memory hook of the lesson. Built from the scene kit (pipeline/tools/scene.py).
usage: python3 fig_recap.py     check the picture and write fig_recap.svg
Standard library only."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))          # pipeline/tools
import scene as K

W, H = 400, 168
BASE = 124


def parts():
    P = K.car_points(104, BASE, 156)
    cab = 'M' + 'L'.join(f'{K.n(x)},{K.n(y)}' for x, y in P['cabin']) + 'Z'
    return [K.backdrop(3, 3, 397, BASE + 8, kind='day'),
            K.sun(366, 30, 12, face=False),
            K.road(3, 397, BASE, h=12),
            K.car(104, BASE, 156, colour=1),
            K.Frag(f'<path d="{cab}" fill="#BDEBCF" opacity=".75"/>'),
            K.bust(*P['seat'], hair='pony', top=8, mood='happy'),
            K.label('E = 0', P['cabin'][0][0] + 19, P['seat'][1] - 10, colour=3, size='sm'),
            K.label('=', 215, BASE - 34, size='lg'),
            K.tiffin(304, BASE, 112, cls='dep'),
            K.label('closed metal body', 104, BASE + 32, colour=1, size='sm'),
            K.label('closed steel box', 304, BASE + 32, colour=7, size='sm')]


def build():
    return K.scene(W, H, parts(), 'A closed metal car beside a closed steel tiffin box: both keep what is inside safe')


if __name__ == '__main__':
    svg = build(); bad = K.check(W, H, parts())
    open(os.path.join(HERE, 'fig_recap.svg'), 'w', encoding='utf8').write(svg + '\n')
    print('wrote', os.path.join(HERE, 'fig_recap.svg'), f'({len(svg)} characters)', 'all checks passed' if not bad else f'{len(bad)} warnings')
    sys.exit(1 if bad else 0)
