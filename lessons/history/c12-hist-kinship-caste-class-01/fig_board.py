#!/usr/bin/env python3
"""The pictures of the lesson, drawn part by part (visual-first.md). Simple shapes, no people's faces, no king.

test     (section 1)  the rule (a scroll, gold) against real life (a walled city, teal); huts outside the wall for
                      Xuan Zang's example; the test arrow; the two piles Matched (green) and Broke (crimson).
                      Parts: scroll · town · huts · test · pm · pb.
matches  (section 2)  four green tiles, one for each of points (I) to (IV). Parts: m1 · m2 · m3 · m4.
gotra    (section 3)  father's gotra (orange) and husband's gotra (blue); the rule arrow; the queen's name;
                      what the queens did; some queens of the same gotra; the rule about kings.
                      Parts: fa · hu · rule · qn · prac · same · kings.  Picks: fa · hu.
map      (section 4, pinned at point (V)) the subcontinent of "great regional diversity", made by pipeline/tools/map.py
                      (real boundary data, never drawn by hand): three rivers and four pins named in the answer's own words,
                      each at a place NCERT ties it to (see MAP_PINS). Parts: outline · riv_<river> · pin_<name> · lab_<name>.
breaks   (section 4)  four crimson tiles for points (IX) to (XII). Parts: b1 · b2 · b3 · b3s (the (XI) verdict, after the ask) · b4.

meet     (section 1)  the opening scene, drawn with the scene kit: Riya (left), the scroll, Aman (right), their bubbles.
                      Parts: riya · scroll0 · bub_r · aman · bub_a.
usage: python3 fig_board.py           write fig_<name>.svg for each
       python3 fig_board.py --write   also put them into lesson.json as figures.<name>
Standard library only."""
import os, re, sys, json, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K   # the shared scene kit: Riya, Aman, the rule book (visual-first.md 0b)
W = 400


def svg_open(h, label):
    return f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'


def txt(x, y, s, cls='lb sm', anchor='middle'):
    return f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">{s}</text>'


def house(x, base, w, cls):
    h = w * 0.8
    return (f'<rect class="ln {cls}" x="{x:g}" y="{base - h:g}" width="{w:g}" height="{h:g}"/>'
            f'<path class="ln {cls}" d="M{x - 4:g} {base - h:g}L{x + w / 2:g} {base - h - w * 0.55:g}L{x + w + 4:g} {base - h:g}Z"/>')


def hut(x, base, w, cls):
    return (f'<path class="ln {cls}" d="M{x:g} {base:g}V{base - w * 0.5:g}L{x + w / 2:g} {base - w:g}L{x + w:g} {base - w * 0.5:g}V{base:g}Z"/>')


def scroll(x, y, w, h, cls='s7 f7'):
    """A palm-leaf text: a rounded strip with two rolled ends and ruled lines."""
    out = [f'<rect class="ln {cls}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="6"/>',
           f'<ellipse class="ln {cls}" cx="{x:g}" cy="{y + h / 2:g}" rx="6" ry="{h / 2:g}"/>',
           f'<ellipse class="ln {cls}" cx="{x + w:g}" cy="{y + h / 2:g}" rx="6" ry="{h / 2:g}"/>']
    for k in range(3):
        yy = y + h * (k + 1) / 4
        out.append(f'<path class="ln thin s7" d="M{x + 12:g} {yy:g}H{x + w - 12:g}"/>')
    return ''.join(out)


# ---------------------------------------------------------------- 1. the test
def fig_test():
    H = 236
    p = [svg_open(H, 'The rule in the texts against real life, and two piles: matched and broke')]
    # the rule: a scroll on the left
    p.append('<g data-p="scroll">' + scroll(26, 26, 110, 52)
             + txt(81, 104, 'The rule', 'lb t7') + txt(81, 124, 'Dharmashastras', 'lb sm t7') + '</g>')
    # real life: a walled city on the right
    town = [f'<rect class="ln s6 f6" x="236" y="18" width="104" height="72" rx="10"/>']
    for x in (248, 280, 312):
        town.append(house(x, 82, 18, 's6'))
    p.append('<g data-p="town">' + ''.join(town) + txt(288, 112, 'Real life', 'lb t6') + '</g>')
    # huts outside the wall (Xuan Zang's example)
    p.append('<g data-p="huts">' + hut(352, 88, 22, 's6 f6') + hut(366, 60, 18, 's6 f6')
             + txt(374, 128, 'outside', 'lb sm t6') + txt(374, 144, 'the city', 'lb sm t6') + '</g>')
    # the test
    p.append('<g data-p="test"><path class="ln dash" d="M146 52H222"/><path class="arrow" d="M230 52l-10 -6v12z"/>'
             '<circle class="ln s5 f5" cx="184" cy="52" r="13"/>' + txt(184, 58, '?', 'lb t5')
             + txt(184, 92, 'matched', 'lb sm t5') + txt(184, 108, 'or broke?', 'lb sm t5') + '</g>')
    # the two piles
    def pile(x, cls, tcls, name, mark):
        return (f'<path class="ln {cls}" d="M{x:g} 168h150l-12 52h-126z"/>'
                + txt(x + 75, 196, name, f'lb {tcls}') + txt(x + 75, 214, mark, f'lb sm {tcls}'))
    p.append('<g data-p="pm">' + pile(30, 's3 f3', 't3', 'Matched', '✓ the rule held') + '</g>')
    p.append('<g data-p="pb">' + pile(220, 's4 f4', 't4', 'Broke', '✗ the rule broke') + '</g>')
    # s02, the analogy: the school rule book says "tie every day", a real student has no tie; swapped for the piles
    p.append(K.book(52, 226, 46, colour=4, part='rulebook'))
    p.append('<g data-p="rbl">' + txt(84, 190, 'rule book:', 'lb sm t4', 'start') + txt(84, 208, 'tie every day', 'lb sm t4', 'start') + '</g>')
    p.append(K.student(232, 228, 84, 'boy', part='kid'))
    p.append('<g data-p="kidl">' + txt(258, 196, 'real life:', 'lb sm t6', 'start') + txt(258, 214, 'no tie!', 'lb sm t4', 'start') + '</g>')
    p.append('</svg>')
    return ''.join(p), {'scroll', 'town', 'huts', 'test', 'pm', 'pb', 'rulebook', 'rbl', 'kid', 'kidl'}, set()


# ---------------------------------------------------------------- 0. the opening scene (s01): Riya and Aman argue over the scroll
def fig_meet():
    H = 236
    p = [svg_open(H, 'Riya and Aman argue over a palm-leaf text: exactly how people lived, or no connection')]
    p.append(K.student(52, 228, 124, 'girl', pose='pointing', part='riya'))
    p.append(K.student(348, 228, 124, 'boy', pose='happy', facing='left', mood='happy', part='aman'))
    p.append('<g data-p="scroll0">' + scroll(145, 132, 110, 52) + txt(200, 210, 'Dharmashastras', 'lb sm t7') + '</g>')
    p.append(K.speech(116, 42, 'exactly how\npeople lived!', tail=(62, 112), colour=8, part='bub_r'))
    p.append(K.speech(290, 52, 'no connection!', tail=(340, 112), colour=1, part='bub_a'))
    p.append('</svg>')
    return ''.join(p), {'riya', 'aman', 'scroll0', 'bub_r', 'bub_a'}, set()


# ---------------------------------------------------------------- tiles for sections 2 and 4
def tiles(H, label, names, frame, contents, later=(), who=None):
    """later: tiles whose sign (the verdict line) is its own part '<name>s', shown only after the student answers.
    who: (part, name, hair, top, text) a small bust of Riya or Aman in a strip under the tiles, with a crimson verdict."""
    extra = set()
    if who:
        part, nm, hair, top, text = who; TH = H; H = H + 58
    p = [svg_open(H, label)]
    if who:
        if part == 'aman_x':      # s04 picks who the matched pile answers: both students, tappable; the verdict comes after
            p.append(K.group(K.bust(40, H - 8, 15, hair='short', top=1), K.label('Aman', 72, H - 30, colour=1, anchor='start'), part='who_a', pick='aman'))
            p.append(K.group(K.bust(352, H - 8, 15, hair='pony', top=8), K.label('Riya', 314, H - 30, colour=8, anchor='end'), part='who_r', pick='riya'))
            p.append(K.label(text, 122, H - 30, colour=4, anchor='start', part=part))
            extra = {part, 'who_a', 'who_r'}
        else:
            p.append(K.group(K.bust(40, H - 8, 15, hair=hair, top=top, mood='surprised'),
                             K.label(nm, 72, H - 30, colour=top, anchor='start'),
                             K.label(text, 72 + len(nm) * 7.6 + 10, H - 30, colour=4, anchor='start'), part=part))
            extra = {part}
        H = TH
    xs = [8, 106, 204, 302]
    for k, (name, (num, icon, l1, l2, sign)) in enumerate(zip(names, contents)):
        x = xs[k]
        p.append(f'<g data-p="{name}"><rect class="ln {frame}" x="{x}" y="10" width="90" height="{H - 20}" rx="10"/>'
                 + txt(x + 45, 32, num, 'lb sm') + icon(x + 45, 70)
                 + txt(x + 45, 114, l1, 'lb sm') + txt(x + 45, 132, l2, 'lb sm')
                 + ('</g>' + f'<g data-p="{name}s">' if name in later else '') + sign(x + 45, H - 22) + '</g>')
    p.append('</svg>')
    return ''.join(p), set(names) | {n + 's' for n in later} | extra, {'aman', 'riya'} if 'who_a' in extra else set()


def tick(cx, y):
    return txt(cx, y, '✓ matched', 'lb sm t3')


def cross(cx, y):
    return txt(cx, y, '✗ broke', 'lb sm t4')


def i_scroll(cx, cy):
    return scroll(cx - 26, cy - 14, 52, 28)


def i_line(cx, cy):          # father to son: two circles and an arrow (patriliny)
    return (f'<circle class="ln s1 f1" cx="{cx - 22}" cy="{cy - 8}" r="11"/><circle class="ln s1 f1" cx="{cx + 22}" cy="{cy + 10}" r="9"/>'
            f'<path class="ln s1" d="M{cx - 10} {cy - 3}L{cx + 8} {cy + 5}"/><path class="arrow" d="M{cx + 13} {cy + 8}l-11 -1l5 -8z"/>')


def i_coins(cx, cy):         # a stack of coins
    return ''.join(f'<ellipse class="ln s7 f7" cx="{cx}" cy="{cy + 14 - 9 * k}" rx="20" ry="6"/>' for k in range(4))


def i_wall(cx, cy):          # a wall with a hut outside it
    return (f'<path class="ln s6" d="M{cx - 30} {cy - 22}V{cy + 18}"/><path class="ln thin s6" d="M{cx - 30} {cy - 22}h-6M{cx - 30} {cy - 8}h-6M{cx - 30} {cy + 6}h-6"/>'
            + hut(cx - 12, cy + 18, 30, 's6 f6'))


def i_scales(cx, cy):        # a merchant's balance
    return (f'<path class="ln s7" d="M{cx} {cy - 22}V{cy + 18}M{cx - 26} {cy - 14}H{cx + 26}M{cx - 14} {cy + 18}H{cx + 14}"/>'
            f'<path class="ln s7 f7" d="M{cx - 36} {cy + 2}h20l-10 -16z"/><path class="ln s7 f7" d="M{cx + 16} {cy + 2}h20l-10 -16z"/>')


def i_spool(cx, cy):         # a spool of silk thread
    return (f'<rect class="ln s5 f5" x="{cx - 14}" y="{cy - 16}" width="28" height="32" rx="4"/>'
            f'<path class="ln s5" d="M{cx - 20} {cy - 18}H{cx + 20}M{cx - 20} {cy + 18}H{cx + 20}M{cx + 14} {cy}C{cx + 30} {cy + 4} {cx + 24} {cy + 20} {cx + 36} {cy + 22}"/>')


def i_book(cx, cy):          # an open book: one epic
    return (f'<path class="ln s8 f8" d="M{cx} {cy - 12}C{cx - 10} {cy - 20} {cx - 26} {cy - 20} {cx - 32} {cy - 14}V{cy + 16}C{cx - 26} {cy + 10} {cx - 10} {cy + 10} {cx} {cy + 18}Z"/>'
            f'<path class="ln s8 f8" d="M{cx} {cy - 12}C{cx + 10} {cy - 20} {cx + 26} {cy - 20} {cx + 32} {cy - 14}V{cy + 16}C{cx + 26} {cy + 10} {cx + 10} {cy + 10} {cx} {cy + 18}Z"/>')


def i_ask(cx, cy):           # a speech bubble with a question mark
    return (f'<path class="ln s1 f1" d="M{cx - 30} {cy - 20}h60v32h-34l-12 12v-12h-14z"/>' + txt(cx, cy + 4, '?', 'lb t1'))


def fig_matches():
    return tiles(170, 'Four pieces of evidence where practice matched the rule', ['m1', 'm2', 'm3', 'm4'], 's3', [
        ('(I)', i_scroll, 'norms seen as', 'authoritative', tick),
        ('(II)', i_line, 'patriliny', 'claimed', tick),
        ('(III)', i_coins, 'kings, priests', 'rich: partly', tick),
        ('(IV)', i_wall, 'chandalas', 'outside', tick)], who=('aman_x', 'Aman:', 'short', 1, '“no connection” ✗'))


def fig_breaks():
    return tiles(170, 'Four pieces of evidence where practice broke or questioned the rule', ['b1', 'b2', 'b3', 'b4'], 's4', [
        ('(IX)', i_scales, 'Brahmana', 'merchant', cross),
        ('(X)', i_spool, 'weavers took', 'other work', cross),
        ('(XI)', i_book, 'one epic,', 'one marriage', lambda cx, y: txt(cx, y, '? suggests', 'lb sm t8')),
        ('(XII)', i_ask, 'a chandala', 'questions', lambda cx, y: txt(cx, y, 'challenged', 'lb sm t1'))], later=('b3',),
        who=('riya_x', 'Riya:', 'pony', 8, '“exactly” ✗'))


# ---------------------------------------------------------------- 3. gotra and kings
def fig_gotra():
    H = 240
    p = [svg_open(H, "Father's gotra and husband's gotra, the queen's name, and the rule about kings")]
    p.append('<g data-p="fa" data-pick="fa"><circle class="ln s2 f2" cx="80" cy="66" r="57"/>'
             + txt(80, 60, "Father's", 'lb t2') + txt(80, 84, 'gotra', 'lb t2')
             + '<rect x="20" y="6" width="120" height="120" fill="transparent"/></g>')
    p.append('<g data-p="hu" data-pick="hu"><circle class="ln s1 f1" cx="320" cy="66" r="57"/>'
             + txt(320, 60, "Husband's", 'lb t1') + txt(320, 84, 'gotra', 'lb t1')
             + '<rect x="260" y="6" width="120" height="120" fill="transparent"/></g>')
    p.append('<g data-p="qn"><rect class="ln" x="138" y="118" width="124" height="40" rx="8" fill="#fff"/>'
             + txt(200, 144, "Queen's name", 'lb') + '</g>')
    p.append('<g data-p="rule"><path class="ln dash s1" d="M282 112L268 120"/><path class="arrow" d="M262 124l4 -11l7 8z"/>'
             + txt(300, 144, 'rule', 'lb sm t1', 'start') + '</g>')
    p.append('<g data-p="prac"><path class="ln s2 bold" d="M118 112L132 120"/><path class="arrow" d="M138 124l-4 -11l-7 8z"/>'
             + txt(100, 144, 'practice', 'lb sm t2', 'end') + '<rect class="ln s2 f2" x="138" y="118" width="124" height="40" rx="8"/>'
             + txt(200, 144, "Queen's name", 'lb t2') + '</g>')
    p.append('<g data-p="same"><circle class="ln s2 f2" cx="306" cy="206" r="11"/><circle class="ln s2 f2" cx="340" cy="206" r="11"/>'
             '<path class="ln s2" d="M317 206H329"/>' + txt(323, 186, 'same gotra', 'lb sm t2')
             + txt(323, 231, '✗ exogamy', 'lb sm t4') + '</g>')
    p.append('<g data-p="kings"><rect class="ln s5 f5" x="12" y="172" width="236" height="60" rx="8"/>'
             + txt(22, 191, 'Kings: only Kshatriyas?', 'lb sm t5', 'start')
             + txt(22, 209, '✗ Shungas, Kanvas: Brahmanas', 'lb sm t4', 'start')
             + txt(22, 226, '✗ Shakas: mlechchhas', 'lb sm t4', 'start') + '</g>')
    p.append('</svg>')
    return ''.join(p), {'fa', 'hu', 'qn', 'rule', 'prac', 'same', 'kings'}, {'fa', 'hu'}


# ---------------------------------------------------------------- the turn (V): one subcontinent, far-apart regions (a real map)
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
# name in the answer : latitude, longitude : colour (5 = the kings of point (VIII), 6 = the weavers of (X), 2 = the queens of (VI), as in "gotra")
#   Shungas, Kanvas  Pataliputra (Patna), the Mauryan capital: "the immediate successors of the Mauryas" (NCERT Theme 3)
#   Shakas           Girnar, Junagadh: the rock inscription of the Shaka ruler Rudradaman on the Sudarshana lake, Gujarat (NCERT Themes 2 and 3)
#   Mandasor         Mandsaur, "Mandasor (Madhya Pradesh)" (NCERT Theme 3)
#   Satavahanas      Paithan (Pratishthana) on the Godavari: "parts of western India and the Deccan" (NCERT Theme 3)
# Latitude and longitude: the towns' gazetteer figures (GeoNames / Wikipedia infobox: Patna 25.59 N 85.14 E, Junagadh 21.52 N 70.46 E,
# Mandsaur 24.08 N 75.07 E, Paithan 19.48 N 75.38 E). Cross-check on the drawn map: Patna falls on the Ganga and Paithan on the Godavari.
MAP_PINS = 'Shungas, Kanvas:25.61,85.14:5;Shakas:21.52,70.47:5;Mandasor:24.07,75.07:6;Satavahanas:19.48,75.38:2'
MAP_ARGS = ['--bbox', '66,13.5,91,32', '--focus', 'India', '--pins', MAP_PINS, '--labels', '--rivers', 'Ganga,Narmada,Godavari',
            '--max-height', '240', '--text', '20', '--pick', 'none']      # names at 20 units: readable on a 360-wide phone
MAP_PARTS = {'outline', 'riv_ganga', 'riv_narmada', 'riv_godavari', 'lab_riv_ganga', 'lab_riv_narmada', 'lab_riv_godavari',
             'pin_shungas_kanvas', 'lab_shungas_kanvas', 'pin_shakas', 'lab_shakas', 'pin_mandasor', 'lab_mandasor',
             'pin_satavahanas', 'lab_satavahanas'}


def fig_map():
    """Runs the shared map tool (it checks India's official boundary and prints the country each pin fell in; it fails if a check fails)."""
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'map.svg')
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'pipeline', 'tools', 'map.py')] + MAP_ARGS + ['--out', out],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit('map.py failed:\n' + r.stdout + r.stderr)
        log = r.stdout + r.stderr
        for name in ('shungas_kanvas', 'shakas', 'mandasor', 'satavahanas'):      # every pin must have fallen inside India
            assert re.search(rf'pin_{name}\s.*in India', log), (name, log)
        return open(out, encoding='utf-8').read().strip(), MAP_PARTS, set()


FIGS = {'meet': fig_meet, 'test': fig_test, 'matches': fig_matches, 'gotra': fig_gotra, 'breaks': fig_breaks, 'map': fig_map}


def check(name, svg, parts, picks):
    assert 'script' not in svg.lower() and 'foreignobject' not in svg.lower()
    h = float(re.search(r'viewBox="0 0 400 ([\d.]+)"', svg).group(1))
    assert 150 <= h <= 240, (name, h)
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
        L['figures'].pop('reach', None)      # the drawing the map replaced
        open(path, 'w').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
        print('figures', ', '.join(out), 'written into lesson.json')
    print('ok', {k: len(v) for k, v in out.items()})
