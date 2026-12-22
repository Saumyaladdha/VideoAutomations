#!/usr/bin/env python3
"""The situation of the question as a plain diagram (redrawn 21 December 2026: no people, no icons, no stamp).

Every shape is something the two statements or the model answer say:
  vil   the village the peasants desert (there from the start)
  walk  the arrow "peasants desert the village"
  land  Reason (R), first half: uncultivated land, relatively easy to get
  want  Reason (R), second half: competition over labour resources
  res   the verdict on (A), in its own line at the bottom that nothing else uses
  tax   why they left: an excessive revenue demand
  pan   the panchayat that failed to bring about a compromise

Nothing covers anything else: each label has its own box or line, and the space of a part that appears later is empty before.
usage: python3 fig_flight.py           write fig_flight.svg
       python3 fig_flight.py --write   also put it into lesson.json as figures.flight
Standard library only."""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 184


def t(x, y, s, cls='lb sm', anchor='middle'):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'


def build():
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="Peasants desert a village with an excessive revenue demand; elsewhere uncultivated land is easy to get and landholders compete for labour">']
    # why they left (above the village), shown when Sir says it
    p.append('<g data-p="tax">' + t(64, 22, 'Excessive', 'lb sm t4') + t(64, 39, 'revenue demand', 'lb sm t4')
             + '<path class="ln thin s4" d="M64 45V54m-4 -5l4 6l4 -6"/></g>')
    # the village
    p.append('<g data-p="vil" data-on><rect class="ln" x="12" y="58" width="104" height="44" rx="6" fill="#fff"/>'
             + t(64, 87, 'Village', 'lb') + '</g>')
    # the panchayat (below the village)
    p.append('<g data-p="pan">' + t(64, 121, 'Panchayat:', 'lb sm t5') + t(64, 138, 'no compromise', 'lb sm t5') + '</g>')
    # the desertion: an arrow out of the village
    p.append('<g data-p="walk"><path class="ln s1 bold" d="M122 80H166"/><path class="ln s1 bold" d="M158 73l9 7l-9 7"/>'
             + t(144, 68, 'desert', 'lb sm t1') + '</g>')
    # Reason (R), first half
    p.append('<g data-p="land"><rect class="ln s3 f3" x="176" y="12" width="212" height="60" rx="6"/>'
             + t(282, 37, 'Uncultivated land:', 'lb t3') + t(282, 60, 'relatively easy to get', 'lb t3') + '</g>')
    # Reason (R), second half
    p.append('<g data-p="want"><rect class="ln s6 f6" x="176" y="86" width="212" height="60" rx="6"/>'
             + t(282, 111, 'Labour resources:', 'lb t6') + t(282, 134, 'landholders compete', 'lb t6') + '</g>')
    # the verdict on (A): its own line, empty until then
    p.append('<g data-p="res">' + t(200, 172, 'So desertion was effective ✓', 'lb g') + '</g>')
    p.append('</svg>')
    return ''.join(p)


def check(svg):
    assert 'script' not in svg.lower() and 'foreignobject' not in svg.lower()
    for y in re.findall(r'<text[^>]* y="([\d.]+)"', svg):
        assert 8 <= float(y) <= H - 8, y
    parts = set(re.findall(r'data-p="([^"]+)"', svg))
    assert parts == {'vil', 'tax', 'pan', 'walk', 'land', 'want', 'res'}, parts
    assert 'data-pick' not in svg


if __name__ == '__main__':
    svg = build(); check(svg)
    open(os.path.join(HERE, 'fig_flight.svg'), 'w').write(svg)
    if '--write' in sys.argv:
        path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path))
        L.setdefault('figures', {})['flight'] = svg
        open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('figures.flight written into lesson.json')
    print('ok', len(svg), 'characters')
