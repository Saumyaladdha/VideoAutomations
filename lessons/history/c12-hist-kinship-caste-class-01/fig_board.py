#!/usr/bin/env python3
"""The figures of the lesson, drawn part by part. Plain boxes, lines of words and one real map: no people, no icons, no stamps
(redrawn 21 December 2026: every shape carries words of the question or of the model answer, and nothing covers anything else).

meet     (section 1)  the two views of the question as two cards, in the question's own words; under each, a free line
                      for its strong word. Parts: v1 · v2 · x1 · x2.
matches  (section 3)  a list: the four points where practice matched the rule, each with "✓ matched", and a free line at the
                      bottom for the verdict on the second view. Parts: hd (on) · m1 · m2 · m3 · m4 · v2x (left of the bottom line) · v1q (right of it, at the turn).
gotra    (section 4)  father's gotra (orange) and husband's gotra (blue), the queen's name, the rule arrow and the practice
                      arrow (each its own line), and a free line for "same gotra". Parts: fa · hu · qn · rule · prac · same.
map      (section 5)  made by pipeline/tools/map.py (real boundary data, never drawn by hand): three ruling groups of point (VIII),
                      each a pin at a place NCERT ties it to (see MAP_PINS). Every pin can be tapped (the pick ask).
                      Parts: outline · pin_<name> · lab_<name>.
breaks   (section 6)  a list: the points where practice broke the rule; (VI) to (VIII) are there from the start (already written),
                      (IX) and (X) appear as Sir says them. Parts: hd (on) · b6 · b7 · b8 (on) · b1 · b2.
usage: python3 fig_board.py           write fig_<name>.svg for each
       python3 fig_board.py --write   also put them into lesson.json as figures.<name>
Standard library only."""
import os, re, sys, json, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
W = 400


def svg_open(h, label):
    return f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'


def txt(x, y, s, cls='lb sm', anchor='middle'):
    return f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">{s}</text>'


# ---------------------------------------------------------------- 0. the opening (s01): the text and the two views, as the question words them
def fig_meet():
    H = 150
    p = [svg_open(H, 'Two views about the Dharmashastras: exactly how people lived, or no connection with real life')]
    def card(part, x, cls, tcls, name, l1, l2):
        return (f'<g data-p="{part}"><rect class="ln {cls}" x="{x:g}" y="8" width="184" height="92" rx="10"/>'
                + txt(x + 92, 31, name, f'lb sm {tcls}') + txt(x + 92, 58, l1, 'lb') + txt(x + 92, 83, l2, 'lb') + '</g>')
    p.append(card('v1', 10, 's8 f8', 't8', 'First view', '“exactly how', 'people lived”'))
    p.append(card('v2', 206, 's1 f1', 't1', 'Second view', '“no connection', 'with real life”'))
    p.append('<g data-p="x1">' + txt(102, 126, 'too strong: “exactly”', 'lb sm t4') + '</g>')
    p.append('<g data-p="x2">' + txt(298, 126, 'too strong: “no connection”', 'lb sm t4') + '</g>')
    p.append('</svg>')
    return ''.join(p), {'v1', 'v2', 'x1', 'x2'}, set()


# ---------------------------------------------------------------- lists for sections 3 and 6: one line of words for each point
def rows(label, head, hcls, items, sign, scls, verdict=None, on=(), verdict2=None):
    """A plain list: a heading, then one row for each point (its number, a few words of the point, and its sign at the right edge).
    Nothing is drawn on top of anything: each row has its own line, and the verdict has its own line at the bottom, empty until it is shown.
    on: rows that are there from the start (points already written in an earlier section)."""
    H = 36 + 26 * len(items) + (36 if verdict else 6)
    p = [svg_open(H, label), '<g data-p="hd" data-on>' + txt(16, 26, head, f'lb {hcls}', 'start') + '</g>']
    for k, (part, text) in enumerate(items):
        y = 54 + 26 * k
        p.append(f'<g data-p="{part}"' + (' data-on' if part in on else '') + '>' + txt(16, y, text, 'lb', 'start') + txt(384, y, sign, f'lb {scls}', 'end') + '</g>')
    parts = {'hd'} | {part for part, _ in items}
    if verdict:
        part, text = verdict
        if verdict2:    # two verdicts share the bottom line: one at the left edge, one at the right edge, each in its own half
            p.append(f'<g data-p="{part}">' + txt(16, H - 12, text, 'lb t4', 'start') + '</g>'); parts.add(part)
            part2, text2 = verdict2
            p.append(f'<g data-p="{part2}">' + txt(384, H - 12, text2, 'lb t1', 'end') + '</g>'); parts.add(part2)
        else:
            p.append(f'<g data-p="{part}">' + txt(W / 2, H - 12, text, 'lb t4') + '</g>'); parts.add(part)
    p.append('</svg>')
    return ''.join(p), parts, set()


def fig_matches():
    return rows('Four pieces of evidence where practice matched the rule', 'Practice matched the rule', 't3', [
        ('m1', '(I) norms seen as authoritative'), ('m2', '(II) dynasties claimed patriliny'),
        ('m3', '(III) kings, priests rich (partly)'), ('m4', '(IV) chandalas outside: Xuan Zang')], '✓', 't3',
        verdict=('v2x', 'Second view ✗'), verdict2=('v1q', '(V) First view also ✗: why?'))


def fig_breaks():
    return rows('Five pieces of evidence where practice broke the rule', 'Practice broke the rule', 't4', [
        ('b6', '(VI) queens: father’s gotra'), ('b7', '(VII) queens of the same gotra'), ('b8', '(VIII) Brahmana, mlechchha kings'),
        ('b1', '(IX) a Brahmana merchant'), ('b2', '(X) weavers took other work')], '✗', 't4', on=('b6', 'b7', 'b8'))


# ---------------------------------------------------------------- 4. gotra: the rule and the practice, each with its own arrow
def fig_gotra():
    """Three gotras a queen's name could come from, each a box that can be tapped (120 x 70 units: about 88 x 51 px on a 360 px phone).
    All three are navy, so the colour does not give the answer; the practice arrow appears only after the answer."""
    H = 206
    p = [svg_open(H, "Father's, mother's and husband's gotra, and from which of them the queen's name was derived")]
    def box(part, v, x, word):
        return (f'<g data-p="{part}" data-pick="{v}"><rect class="ln" x="{x}" y="12" width="120" height="70" rx="8" fill="#fff"/>'
                + txt(x + 60, 43, word, 'lb') + txt(x + 60, 66, 'gotra', 'lb') + '</g>')
    p.append(box('fa', 'fa', 12, 'Father’s') + box('mo', 'mo', 140, 'Mother’s') + box('hu', 'hu', 268, 'Husband’s'))
    p.append('<g data-p="qn"><rect class="ln" x="120" y="126" width="160" height="40" rx="8" fill="#fff"/>' + txt(200, 152, 'Queen’s name', 'lb') + '</g>')
    p.append('<g data-p="rule"><path class="ln dash s1" d="M328 88L286 124"/><path class="ln s1" d="M296 124l-12 2l3 -11"/>'
             + txt(322, 116, 'rule', 'lb t1', 'start') + '</g>')
    p.append('<g data-p="prac"><path class="ln s2 bold" d="M72 88L114 124"/><path class="ln s2 bold" d="M104 124l12 2l-3 -11"/>'
             + txt(78, 116, 'practice', 'lb t2', 'end') + '</g>')
    p.append('<g data-p="same">' + txt(200, 192, 'Some queens: same gotra ✗ exogamy', 'lb t4') + '</g>')
    p.append('</svg>')
    return ''.join(p), {'fa', 'mo', 'hu', 'qn', 'rule', 'prac', 'same'}, {'fa', 'mo', 'hu'}


# ---------------------------------------------------------------- the turn (V): one subcontinent, far-apart regions (a real map)
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
# name in the answer : latitude, longitude : colour (5 = the kings of point (VIII), 6 = the weavers of (X), 2 = the queens of (VI), as in "gotra")
#   Shungas, Kanvas  Pataliputra (Patna), the Mauryan capital: "the immediate successors of the Mauryas" (NCERT Theme 3)
#   Shakas           Girnar, Junagadh: the rock inscription of the Shaka ruler Rudradaman on the Sudarshana lake, Gujarat (NCERT Themes 2 and 3)
#   Mandasor         Mandsaur, "Mandasor (Madhya Pradesh)" (NCERT Theme 3)
#   Satavahanas      Paithan (Pratishthana) on the Godavari: "parts of western India and the Deccan" (NCERT Theme 3)
# Latitude and longitude: the towns' gazetteer figures (GeoNames / Wikipedia infobox: Patna 25.59 N 85.14 E, Junagadh 21.52 N 70.46 E,
# Mandsaur 24.08 N 75.07 E, Paithan 19.48 N 75.38 E). Cross-check on the drawn map: Patna falls on the Ganga and Paithan on the Godavari.
MAP_PINS = 'Shungas, Kanvas:25.61,85.14:5;Shakas:21.52,70.47:1;Satavahanas:19.48,75.38:2'
MAP_ARGS = ['--bbox', '67.5,15,88.5,28.5', '--focus', 'India', '--pins', MAP_PINS, '--labels',
            '--side', 'Shungas, Kanvas:left;Satavahanas:below',      # names clear of the Ganga and of the coast
            '--max-height', '240', '--text', '20']      # names at 20 units: readable on a 360-wide phone; every pin can be tapped (the pick ask of point (VIII))
MAP_PARTS = {'outline', 'pin_shungas_kanvas', 'lab_shungas_kanvas', 'pin_shakas', 'lab_shakas', 'pin_satavahanas', 'lab_satavahanas'}
MAP_PICKS = {'shungas_kanvas', 'shakas', 'satavahanas'}


def fig_map():
    """Runs the shared map tool (it checks India's official boundary and prints the country each pin fell in; it fails if a check fails)."""
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'map.svg')
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'pipeline', 'tools', 'map.py')] + MAP_ARGS + ['--out', out],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit('map.py failed:\n' + r.stdout + r.stderr)
        log = r.stdout + r.stderr
        for name in ('shungas_kanvas', 'shakas', 'satavahanas'):      # every pin must have fallen inside India
            assert re.search(rf'pin_{name}\s.*in India', log), (name, log)
        svg = open(out, encoding='utf-8').read().strip()
        # During the pick ask the player draws a ring 48 px wide round every pin. On a 360 px phone that is about 37 units
        # each way, so each name is moved clear of its own ring (and of the other rings, the coast and the frame):
        # at least 40 units from its pin, on the side that has room.
        pins = {m.group(1): (float(m.group(2)), float(m.group(3)))
                for m in re.finditer(r'<g data-p="pin_(\w+)" data-pick="\w+"><circle cx="([\d.]+)" cy="([\d.]+)"', svg)}
        assert set(pins) == {'shungas_kanvas', 'shakas', 'satavahanas'}, pins
        place = {'shungas_kanvas': lambda x, y: (x - 40, y + 6, 'end'),       # left of the pin, over the Ganga plain
                 'shakas': lambda x, y: (x - 12, y + 56, 'middle'),            # below, in the Arabian Sea, clear of the coast
                 'satavahanas': lambda x, y: (x + 14, y + 56, 'middle')}            # below, in the Deccan
        for name, f in place.items():
            x, y, anchor = f(*pins[name])
            svg, n = re.subn(rf'(<g data-p="lab_{name}"><text class="[^"]*") x="[\d.]+" y="[\d.]+" style="',
                             rf'\1 x="{x:.1f}" y="{y:.1f}" style="text-anchor:{anchor};', svg)
            assert n == 1, name
        return svg, MAP_PARTS, MAP_PICKS


FIGS = {'meet': fig_meet, 'matches': fig_matches, 'gotra': fig_gotra, 'breaks': fig_breaks, 'map': fig_map}


def check(name, svg, parts, picks):
    assert 'script' not in svg.lower() and 'foreignobject' not in svg.lower()
    h = float(re.search(r'viewBox="0 0 400 ([\d.]+)"', svg).group(1))
    assert 100 <= h <= 240, (name, h)
    for x, y in re.findall(r'<text[^>]* x="([\d.]+)" y="([\d.]+)"', svg):
        assert 8 <= float(x) <= W - 8 and 8 <= float(y) <= h - 8, (name, x, y)
    assert not re.search('[ऀ-ॿ]', svg), name
    got = set(re.findall(r'data-p="([^"]+)"', svg))
    assert got == parts, (name, got)
    assert set(re.findall(r'data-pick="([^"]+)"', svg)) == picks, name


if __name__ == '__main__':
    out = {}
    for name, fn in FIGS.items():
        svg, parts, picks = fn(); check(name, svg, parts, picks); out[name] = svg
        open(os.path.join(HERE, f'fig_{name}.svg'), 'w').write(svg)
    if '--write' in sys.argv:
        path = os.path.join(HERE, 'lesson.json'); L = json.load(open(path))
        L.setdefault('figures', {}).update(out)
        for old in ('reach', 'test'): L['figures'].pop(old, None)      # drawings that are no longer used
        open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('figures', ', '.join(out), 'written into lesson.json')
    print('ok', {k: len(v) for k, v in out.items()})
