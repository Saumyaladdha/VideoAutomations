#!/usr/bin/env python3
"""An accurate outline map with pins, for History, Geography and Political Science figures.

Prints an <svg viewBox="0 0 400 H"> drawn from real boundary data (Natural Earth, public domain, in data/maps/). Places are put by
latitude and longitude. The outline is there from the start (data-on); every pin, label, river and named country is its own part,
so the lesson shows them one by one, and every pin and named country can be tapped (data-pick) in a pick ask.

  python3 pipeline/tools/map.py india --pins "Harappa:30.63,72.87;Lothal:22.52,72.25" --labels --rivers Indus --out fig.svg
  python3 pipeline/tools/map.py india --pins "…" --letters              pins marked A, B, C ("identify the place marked A")
  python3 pipeline/tools/map.py europe --countries "Russia,Ukraine" --shade --labels
  python3 pipeline/tools/map.py --bbox 66,20,80,36 --pins "…" --labels  any region: --bbox lon0,lat0,lon1,lat1 (west,south,east,north)
  python3 pipeline/tools/map.py india --list                            the regions, and the countries and rivers inside this map

Pins:      "Name:lat,lon" separated by ";" (north and east positive; "23.5S,46.6W" also works). ":N" at the end picks colour N (1 to 8).
Sides:     the script chooses where each name sits. To keep one pin's name on one side of its pin: --side "Lothal:left;Harappa:above"
           (left, right, above or below). The name then stays beside its pin, and all the checks still run.
Pick asks: every pin and named country can be tapped. A pick ask takes 2 to 4 options, so with more of them name the options: --pick "Lothal,Dholavira,Harappa".
Countries: names separated by ","; ":N" picks the colour; "USSR=Russia+Ukraine+Belarus" draws several countries as one part.
Rivers:    names separated by "," (each river is a part), or "all" for the main rivers of the region as one part.

Parts made (figure-guide.md):  outline (data-on) · c_<name> (data-pick="<name>"), lab_c_<name> · riv_<name>, lab_riv_<name> · rivers ·
                               pin_<name> (data-pick="<name>"), lab_<name>
                               With --letters, lab_… is the letter A, B, C (countries first, then pins) and name_<name> / name_c_<name> is the name.

INDIA: every map is drawn from Natural Earth's India point-of-view file, which shows the whole of Jammu and Kashmir, Ladakh with
Aksai Chin, and Arunachal Pradesh inside India, as the Survey of India does. Before anything is drawn the script checks that Gilgit,
Aksai Chin, Tawang and other places lie inside India, in the data and again in the drawing. If the check fails it draws nothing.

The script checks its own work (pins inside the map, labels inside the frame and clear of each other) and prints where every pin fell
(which country), so a swapped latitude and longitude is seen at once. Exit code 0 = all checks passed.
Standard library only."""
import sys, os, re, json, math, glob, argparse, difflib, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'data', 'maps')
W = 400
LAND, NEUTRAL = 3, '#F2F0E9'                # focus land: soft green (f3) · other land: a quiet warm grey
PIN_COLOUR, RIVER_COLOUR, COUNTRY_COLOUR = 4, 1, 2
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
HALO = 'paint-order:stroke;stroke:#FEFEFC;stroke-width:3.2px;stroke-linejoin:round'
SOUTH_ASIA = ['AFG', 'PAK', 'IND', 'NPL', 'BTN', 'BGD', 'LKA', 'MDV']
REGIONS = {                                  # lon0, lat0, lon1, lat1 (west, south, east, north) and the countries in the land colour
    'world': dict(bbox=(-180, -57, 180, 84), focus=None, about='the world without Antarctica'),
    'india': dict(bbox=(67.0, 6.0, 98.0, 37.6), focus=['IND'], about='India with its neighbours around it'),
    'south-asia': dict(bbox=(59.5, -1.2, 99.0, 39.0), focus=SOUTH_ASIA, about='Afghanistan to Bangladesh, Sri Lanka and the Maldives'),
    'europe': dict(bbox=(-11.5, 34.5, 42.0, 71.5), focus=None, about='Europe, from Iceland and Portugal to western Russia'),
    'asia': dict(bbox=(25, -11, 150, 78), focus=None, about='Asia'),
    'africa': dict(bbox=(-19, -36, 53, 38.5), focus=None, about='Africa'),
    'west-asia': dict(bbox=(24, 11, 64, 43), focus=None, about='West Asia (the Middle East)'),
    'southeast-asia': dict(bbox=(91, -11.5, 142, 29), focus=None, about='South-East Asia'),
    'north-america': dict(bbox=(-170, 6, -50, 74), focus=None, about='North America'),
    'south-america': dict(bbox=(-83, -56.5, -33, 13.5), focus=None, about='South America'),
}
LEVELS = [('world', 'countries_ind_world.geojson'), ('regional', 'countries_ind_regional_*.geojson'), ('south-asia', 'countries_ind_south_asia.geojson')]

# India's official boundary: places that must lie inside India, and places across the border that must not (name, lat N, lon E)
INDIA_IN = [('Gilgit', 35.92, 74.31), ('Aksai Chin', 35.0, 79.5), ('Tawang', 27.59, 91.87), ('Muzaffarabad', 34.37, 73.47), ('Skardu', 35.30, 75.63),
            ('Hunza', 36.32, 74.66), ('Shaksgam valley', 36.1, 76.6), ('Siachen', 35.4, 77.1), ('Leh', 34.16, 77.58), ('Demchok', 32.70, 79.45),
            ('Anini', 28.8, 95.9), ('Walong', 28.13, 97.02), ('Port Blair', 11.62, 92.73)]
INDIA_OUT = [('Lahore', 31.55, 74.34), ('Kathmandu', 27.71, 85.32), ('Lhasa', 29.65, 91.10), ('Dhaka', 23.81, 90.41), ('Kashgar', 39.47, 75.99),
             ('Mount Kailash', 31.07, 81.31), ('Thimphu', 27.47, 89.64), ('Colombo', 6.93, 79.86)]
INDIA_BOX = (68.0, 6.5, 97.5, 37.2)
INDIA_AND_AROUND = {'IND', 'PAK', 'CHN', 'NPL', 'BTN', 'BGD', 'MMR', 'LKA', 'AFG'}

# other names people use: countries (to the three-letter code in the data) and rivers (to the names in the data, source to mouth)
COUNTRY_ALIAS = {'usa': 'USA', 'us': 'USA', 'unitedstates': 'USA', 'america': 'USA', 'uk': 'GBR', 'britain': 'GBR', 'greatbritain': 'GBR', 'england': 'GBR',
                 'burma': 'MMR', 'ceylon': 'LKA', 'persia': 'IRN', 'holland': 'NLD', 'uae': 'ARE', 'southkorea': 'KOR', 'northkorea': 'PRK', 'drc': 'COD',
                 'drcongo': 'COD', 'ivorycoast': 'CIV', 'czechrepublic': 'CZE', 'turkey': 'TUR', 'swaziland': 'SWZ', 'macedonia': 'MKD', 'easttimor': 'TLS',
                 'bosnia': 'BIH', 'russianfederation': 'RUS', 'syria': 'SYR', 'laos': 'LAO', 'vietnam': 'VNM', 'tanzania': 'TZA', 'capeverde': 'CPV'}
RIVER_ALIAS = {'ganga': ['Ganges'], 'ganges': ['Ganges'], 'indus': ['Shiquan', 'Indus'], 'sindhu': ['Shiquan', 'Indus'],
               'brahmaputra': ['Maquan', 'Yarlung', 'Dihang', 'Brahmaputra'], 'tsangpo': ['Maquan', 'Yarlung'], 'kaveri': ['Cauvery'], 'mahanadi': ['Mahäna Nadï'],
               'tapti': ['Tapi'], 'satluj': ['Sutlej'], 'teesta': ['Tista'], 'lohit': ['Luhit'], 'pennar': ['Penner'], 'kosi': ['Sapt'], 'irrawaddy': ['Ayeyarwady'],
               'danube': ['Donau', 'Danube'], 'rhine': ['Rhein', 'Rhine'], 'amazon': ['Amazonas'], 'yangtze': ['Tuotuo', 'Tongtian', 'Jinsha', 'Chang Jiang'],
               'huangho': ['Huang'], 'yellow': ['Huang'], 'mekong': ['Za', 'Lancang', 'Mekong']}

# width of every character of the label font ("Caveat Brush", the player's handwriting) at 100 px, measured in Chrome
CW = {' ': 21.2, '!': 22.1, '"': 35, '#': 55.3, '$': 43.2, '%': 80.3, '&': 49, "'": 19, '(': 28.3, ')': 30.1, '*': 36.6, '+': 51.6, ',': 20.3, '-': 40.7, '.': 20,
      '/': 27.9, '0': 44.7, '1': 34.8, '2': 41.6, '3': 42.6, '4': 46, '5': 44, '6': 47, '7': 39.4, '8': 45.4, '9': 46.2, ':': 20.7, ';': 21.4, '<': 51.6, '=': 38.3,
      '>': 51.6, '?': 43.9, '@': 64.5, 'A': 46.7, 'B': 48.2, 'C': 44.3, 'D': 53.4, 'E': 40.1, 'F': 47, 'G': 52, 'H': 55.3, 'I': 38, 'J': 41.2, 'K': 49.6, 'L': 36.2,
      'M': 67.5, 'N': 53.6, 'O': 48.8, 'P': 46.6, 'Q': 48.5, 'R': 49.3, 'S': 43.2, 'T': 47.7, 'U': 50.8, 'V': 47.4, 'W': 66, 'X': 50.7, 'Y': 45.7, 'Z': 49.6,
      '[': 28.3, '\\': 27.9, ']': 30.1, '^': 48.2, '_': 64, '`': 31.3, 'a': 43.1, 'b': 43.2, 'c': 36, 'd': 43.6, 'e': 38, 'f': 32.7, 'g': 40.1, 'h': 42.6, 'i': 22.7,
      'j': 23.5, 'k': 41.6, 'l': 24, 'm': 58.8, 'n': 44.4, 'o': 38.3, 'p': 43.6, 'q': 43.8, 'r': 34, 's': 34, 't': 34.9, 'u': 43.9, 'v': 38.7, 'w': 52.7, 'x': 40.5,
      'y': 41.1, 'z': 40.8, '{': 28.3, '|': 25.2, '}': 30.1, '~': 51.6}


def die(msg, code=2):
    print('map.py: ' + msg, file=sys.stderr); sys.exit(code)


def say(*a):
    print(*a, file=sys.stderr)


def key(s):
    """A name without accents, case, spaces or punctuation: 'Godävari' -> 'godavari'."""
    s = unicodedata.normalize('NFKD', s)
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if not unicodedata.combining(c)).lower())


def slug(s):
    s = unicodedata.normalize('NFKD', s)
    return re.sub(r'[^a-z0-9]+', '_', ''.join(c for c in s if not unicodedata.combining(c)).lower()).strip('_') or 'x'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def text_w(s, fs):
    return sum(CW.get(c, 50) for c in s) * fs / 100 * 1.05


# ---------------------------------------------------------------- geometry
def dp(pts, tol):
    """Douglas-Peucker on an open line; the two ends stay."""
    n = len(pts)
    if n < 3: return list(pts)
    keep = [False] * n; keep[0] = keep[-1] = True; stack = [(0, n - 1)]; t2 = tol * tol
    while stack:
        a, b = stack.pop()
        if b - a < 2: continue
        ax, ay = pts[a]; dx, dy = pts[b][0] - ax, pts[b][1] - ay; L2 = dx * dx + dy * dy
        best, bi = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i][0] - ax, pts[i][1] - ay
            if L2 == 0: d = px * px + py * py
            else:
                t = max(0.0, min(1.0, (px * dx + py * dy) / L2)); ex, ey = px - t * dx, py - t * dy; d = ex * ex + ey * ey
            if d > best: best, bi = d, i
        if best > t2: keep[bi] = True; stack.append((a, bi)); stack.append((bi, b))
    return [p for p, k in zip(pts, keep) if k]


def dp_ring(r, tol):
    n = len(r)
    if n < 5: return list(r)
    far = max(range(1, n), key=lambda i: (r[i][0] - r[0][0]) ** 2 + (r[i][1] - r[0][1]) ** 2)
    return dp(r[:far + 1], tol)[:-1] + dp(r[far:] + [r[0]], tol)[:-1]


def clip_ring(ring, box):
    """Sutherland-Hodgman: the part of a ring inside a box."""
    x0, y0, x1, y1 = box
    def cut(pts, inside, cross):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            if inside(b):
                if not inside(a): out.append(cross(a, b))
                out.append(b)
            elif inside(a): out.append(cross(a, b))
        return out
    ix = lambda X: (lambda a, b: (X, a[1] + (b[1] - a[1]) * (X - a[0]) / (b[0] - a[0])))
    iy = lambda Y: (lambda a, b: (a[0] + (b[0] - a[0]) * (Y - a[1]) / (b[1] - a[1]), Y))
    for inside, cross in ((lambda p: p[0] >= x0, ix(x0)), (lambda p: p[0] <= x1, ix(x1)), (lambda p: p[1] >= y0, iy(y0)), (lambda p: p[1] <= y1, iy(y1))):
        ring = cut(ring, inside, cross)
        if len(ring) < 3: return []
    return ring


def clip_line(line, box):
    """The pieces of a line inside a box (Liang-Barsky, segment by segment)."""
    x0, y0, x1, y1 = box; out, cur = [], []
    for a, b in zip(line, line[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; t0, t1 = 0.0, 1.0; ok = True
        for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
            if p == 0:
                if q < 0: ok = False; break
            else:
                t = q / p
                if p < 0: t0 = max(t0, t)
                else: t1 = min(t1, t)
        if not ok or t0 > t1:
            if cur: out.append(cur); cur = []
            continue
        s = (a[0] + t0 * dx, a[1] + t0 * dy); e = (a[0] + t1 * dx, a[1] + t1 * dy)
        if not cur: cur = [s]
        elif cur[-1] != s: out.append(cur); cur = [s]
        cur.append(e)
        if t1 < 1.0: out.append(cur); cur = []
    if cur: out.append(cur)
    return [l for l in out if len(l) > 1]


def clip_halfplane(poly, px, py, nx, ny):
    """The part of a convex polygon where (p - (px, py)) . (nx, ny) <= 0."""
    out = []
    for i in range(len(poly)):
        a, b = poly[i - 1], poly[i]
        da = (a[0] - px) * nx + (a[1] - py) * ny; db = (b[0] - px) * nx + (b[1] - py) * ny
        if (da <= 0) != (db <= 0):
            t = da / (da - db); out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        if db <= 0: out.append(b)
    return out


def in_rings(x, y, rings):
    """Even-odd test of a point against a set of rings (a polygon with holes, or several polygons)."""
    c = False
    for r in rings:
        for i in range(len(r)):
            a, b = r[i - 1], r[i]
            if (a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]: c = not c
    return c


def ring_area_centroid(r):
    A = cx = cy = 0.0
    for i in range(len(r)):
        (x0, y0), (x1, y1) = r[i - 1], r[i]; c = x0 * y1 - x1 * y0
        A += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    if abs(A) < 1e-9: return 0.0, r[0]
    return abs(A) / 2, (cx / (3 * A), cy / (3 * A))


def num(i):
    """A coordinate held as tenths of a unit, written short."""
    s = f'{i / 10:.1f}'.rstrip('0').rstrip('.')
    if s in ('', '-', '-0'): return '0'
    return s.replace('0.', '.', 1) if s.startswith('0.') or s.startswith('-0.') else s


def path_d(lines, closed=False):
    """Path data for lines given in units, one decimal, relative moves (short)."""
    out = []
    for pts in lines:
        q = []
        for x, y in pts:
            p = (round(x * 10), round(y * 10))
            if not q or q[-1] != p: q.append(p)
        if closed and len(q) > 1 and q[0] == q[-1]: q.pop()
        if len(q) < (3 if closed else 2): continue
        s = [f'M{num(q[0][0])} {num(q[0][1])}l']; first = True
        for a, b in zip(q, q[1:]):
            dx, dy = num(b[0] - a[0]), num(b[1] - a[1])
            s.append(('' if first or dx.startswith('-') else ' ') + dx + ('' if dy.startswith('-') else ' ') + dy); first = False
        out.append(''.join(s) + ('z' if closed else ''))
    return ''.join(out)


# ---------------------------------------------------------------- data
def load_countries(level):
    pat = dict(LEVELS)[level]; files = sorted(glob.glob(os.path.join(DATA, pat)))
    if not files: die(f'no boundary data for "{level}" in {DATA} (expected {pat}). Build it: python3 data/maps/tools/build.py')
    feats, tol, box = [], 0.0, None
    for fp in files:
        d = json.load(open(fp, encoding='utf-8'))
        if 'India' not in str(d.get('point_of_view', '')):
            die(f'{os.path.basename(fp)} is not an India point-of-view file: it may show a wrong boundary for India. Nothing drawn.', 3)
        tol = max(tol, d.get('tolerance_deg', 0)); box = d.get('bbox') or box
        for f in d['features']:
            p = f['properties']; g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
            polys = [[[(c[0], c[1]) for c in r] for r in poly] for poly in polys]
            xs = [c[0] for poly in polys for c in poly[0]]; ys = [c[1] for poly in polys for c in poly[0]]
            feats.append(dict(p, polys=polys, box=(min(xs), min(ys), max(xs), max(ys))))
    return feats, tol, box, [os.path.basename(f) for f in files]


def india_in_data(feats, where):
    """What is wrong with India's boundary in these features (an empty list = the official boundary)."""
    ind = [f for f in feats if f['a3'] == 'IND']
    if len(ind) != 1: return [f'{where}: {len(ind)} features for India (1 expected)']
    rings = [r for poly in ind[0]['polys'] for r in poly]; bad = []
    for name, lat, lon in INDIA_IN:
        if not in_rings(lon, lat, rings): bad.append(f'{where}: {name} ({lat} N, {lon} E) is NOT inside India')
        other = [f['name'] for f in feats if f['a3'] != 'IND' and f['box'][0] <= lon <= f['box'][2] and f['box'][1] <= lat <= f['box'][3]
                 and in_rings(lon, lat, [r for poly in f['polys'] for r in poly])]
        if other: bad.append(f'{where}: {name} is also inside {", ".join(other)}')
    for name, lat, lon in INDIA_OUT:
        if in_rings(lon, lat, rings): bad.append(f'{where}: {name} ({lat} N, {lon} E) is inside India')
    return bad


def load_rivers(fname):
    fp = os.path.join(DATA, fname)
    if not os.path.exists(fp): die(f'no river data: {fp} is missing. Build it: python3 data/maps/tools/build.py')
    d = json.load(open(fp, encoding='utf-8'))
    return [dict(name=f['properties']['name'], rank=f['properties'].get('scalerank', 9), lines=[[(c[0], c[1]) for c in l] for l in f['geometry']['coordinates']])
            for f in d['features']]


# ---------------------------------------------------------------- the map
class Map:
    def __init__(self, bbox, max_h, min_h=120):
        lon0, lat0, lon1, lat1 = bbox
        if not (-180 <= lon0 < lon1 <= 180 and -90 <= lat0 < lat1 <= 90): die('--bbox is lon0,lat0,lon1,lat1 = west,south,east,north, with west < east and south < north (a map across the 180° line is not supported)')
        self.c = math.cos(math.radians((lat0 + lat1) / 2))
        wd, hd = (lon1 - lon0) * self.c, lat1 - lat0
        K = min(W / wd, max_h / hd)
        H = hd * K
        if H < min_h:                                                           # too flat: show more north and south
            grow = (min_h / K - hd) / 2; lat0, lat1 = max(-90, lat0 - grow), min(90, lat1 + grow); H = (lat1 - lat0) * K
        extra = (W / K - wd) / self.c / 2                                       # room left at the sides: show more west and east
        if extra > 1e-9:
            lon0, lon1 = lon0 - extra, lon1 + extra
            if lon0 < -180: lon0, lon1 = -180, min(180, lon1 + (-180 - lon0))
            if lon1 > 180: lon0, lon1 = max(-180, lon0 - (lon1 - 180)), 180
        self.K, self.KX = K, K * self.c
        self.lon0, self.lat0, self.lon1, self.lat1 = lon0, lat0, lon1, lat1
        self.H = int(round(H)); self.frame = (0.0, 0.0, float(W), float(self.H))

    def xy(self, lon, lat):
        return ((lon - self.lon0) * self.KX, (self.lat1 - lat) * self.K)

    def sees(self, box):
        return not (box[2] < self.lon0 or box[0] > self.lon1 or box[3] < self.lat0 or box[1] > self.lat1)


def draw_land(M, feats, focus, detail, detail_india):
    """Fills and outlines of every country in the frame, as path data, with India's drawn rings (for the boundary check).
    India and the countries around it are drawn with their own tolerance (detail_india), so that the boundary check can ask for more."""
    vis = [f for f in feats if M.sees(f['box'])]
    seg = {}
    for i, f in enumerate(vis):
        for poly in f['polys']:
            for r in poly:
                for a, b in zip(r, r[1:]):
                    seg.setdefault((a, b) if a <= b else (b, a), set()).add(i)
    is_focus = lambda f: focus is None or f['a3'] in focus
    edge = lambda a, b: (abs(a[0]) == 180 and abs(b[0]) == 180) or (a[1] <= -89.9 and b[1] <= -89.9)       # on the 180° line or the pole: not a coast
    fills = {True: [], False: []}; isles = {True: [], False: []}; specks = {True: [], False: []}; lines = {'F': [], 'c': [], 'b': []}
    drawn = set(); india = []
    for i, f in enumerate(vis):
        fo = is_focus(f); had = False; small = []; tol = detail_india if f['a3'] in INDIA_AND_AROUND else detail
        for poly in f['polys']:
            for ri, r in enumerate(poly):
                xs = [p[0] for p in r]; ys = [p[1] for p in r]; rb = (min(xs), min(ys), max(xs), max(ys))
                if not M.sees(rb):
                    if ri == 0: break
                    continue
                size = max((rb[2] - rb[0]) * M.KX, (rb[3] - rb[1]) * M.K)
                if size < 1.3:                                                   # an island too small to draw as a shape
                    if ri == 0:
                        if size >= 0.7 or (not had and not small): small.append((size, M.xy((rb[0] + rb[2]) / 2, (rb[1] + rb[3]) / 2)))
                        break
                    continue
                proj = [M.xy(*p) for p in r[:-1]]
                whole = M.lon0 <= rb[0] and rb[2] <= M.lon1 and M.lat0 <= rb[1] and rb[3] <= M.lat1
                if whole and ri == 0 and len(poly) == 1 and all(len(seg[(a, b) if a <= b else (b, a)]) == 1 and not edge(a, b) for a, b in zip(r, r[1:])):
                    pr = dp_ring(proj, tol)                                      # an island wholly on the map: one shape, filled and outlined
                    if len(pr) >= 3:
                        isles[fo].append(pr); had = True
                        if f['a3'] == 'IND': india.append(pr)
                    continue
                pr = clip_ring(proj, M.frame)
                if len(pr) >= 3:
                    pr = dp_ring(pr, tol)
                    if len(pr) >= 3:
                        fills[fo].append(pr); had = True
                        if f['a3'] == 'IND': india.append(pr)
                # the outline: a border shared with a neighbour is drawn once
                run, cls = None, None
                def flush():
                    if run and cls:
                        for piece in clip_line([M.xy(*p) for p in run], M.frame):
                            piece = dp(piece, tol)
                            if len(piece) > 1: lines[cls].append(piece)
                for a, b in zip(r, r[1:]):
                    k = (a, b) if a <= b else (b, a); users = seg[k]
                    if edge(a, b): c = None
                    elif len(users) > 1:
                        if k in drawn: c = None
                        else: drawn.add(k); c = 'F' if focus is not None and any(is_focus(vis[u]) for u in users) else 'b'
                    else: c = 'F' if focus is not None and fo else 'c'
                    if c != cls or run is None:
                        flush(); run, cls = ([a, b] if c else None), c
                    else: run.append(b)
                flush()
        for size, (x, y) in sorted(small, reverse=True):
            if 0.6 <= x <= W - 0.6 and 0.6 <= y <= M.H - 0.6: specks[fo].append((x, y))
    sample = []
    for l in [l for cls in lines for l in lines[cls]] + [r + [r[0]] for k in isles for r in isles[k]]:
        for a, b in zip(l, l[1:]):
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 3))
            sample += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
    dot = lambda x, y: [(x - .5, y - .5), (x + .5, y - .5), (x + .5, y + .5), (x - .5, y + .5)]
    d = dict(fill_focus=path_d(fills[True], closed=True), fill_other=path_d(fills[False], closed=True),
             isle_focus=path_d(isles[True] + [dot(*s) for s in specks[True]], closed=True), isle_other=path_d(isles[False] + [dot(*s) for s in specks[False]], closed=True),
             focus=path_d(lines['F']), coast=path_d(lines['c']), border=path_d(lines['b']))
    return d, india, sample, vis


def country_shape(M, members, detail):
    """One named country (or several drawn as one): its filled rings and its outer outline, in units."""
    seg = {}
    for f in members:
        for poly in f['polys']:
            for r in poly:
                for a, b in zip(r, r[1:]):
                    k = (a, b) if a <= b else (b, a); seg[k] = seg.get(k, 0) + 1
    fills, lines = [], []
    for f in members:
        for poly in f['polys']:
            for ri, r in enumerate(poly):
                xs = [p[0] for p in r]; ys = [p[1] for p in r]
                if not M.sees((min(xs), min(ys), max(xs), max(ys))):
                    if ri == 0: break
                    continue
                pr = clip_ring([M.xy(*p) for p in r[:-1]], M.frame)
                if len(pr) >= 3:
                    pr = dp_ring(pr, detail)
                    if len(pr) >= 3: fills.append(pr)
                run = None
                for a, b in zip(r, r[1:]):
                    k = (a, b) if a <= b else (b, a)
                    ok = seg[k] == 1 and not (abs(a[0]) == 180 and abs(b[0]) == 180) and not (a[1] <= -89.9 and b[1] <= -89.9)
                    if ok:
                        if run is None: run = [a, b]
                        else: run.append(b)
                    if (not ok or b is r[-1]) and run:
                        for piece in clip_line([M.xy(*p) for p in run], M.frame):
                            piece = dp(piece, detail)
                            if len(piece) > 1: lines.append(piece)
                        run = None
    return fills, lines


# ---------------------------------------------------------------- labels
class Label:
    """One piece of text to place. kind: 'pin' (beside a point), 'line' (beside a point on a river), 'area' (on a country)."""
    def __init__(self, part, text, anchor, kind, colour, fs, clear):
        self.part, self.text, self.anchor, self.kind, self.colour, self.fs, self.clear = part, text, anchor, kind, colour, fs, clear
        self.w = text_w(text, fs); self.up = 0.70 * fs; self.down = 0.24 * fs; self.box = None; self.ring = 0
        self.own = re.sub(r'^(lab|name)_', 'pin_', part) if kind == 'pin' else None
        self.letter = False                                                      # a letter A, B, C: stays right beside its pin and is placed before the names
        self.sib = None                                                          # for a name: the letter of the same pin; the name likes to sit right after it ("C Lothal")
        self.anchors = [anchor]                                                  # a river's name may sit at any of several points along the river
        self.side = None                                                         # --side: 'left', 'right', 'above' or 'below' keeps a pin's name on that side of its pin

    def candidates(self):
        px, py = self.anchor; w, up, dn = self.w, self.up, self.down; h = up + dn; out = []
        if self.sib is not None and self.sib.box:                               # right after its letter: "C Lothal"
            b = self.sib.box; cy = (b[1] + b[3]) / 2
            out.append((-1.0, 0, (b[2] + 4, cy - h / 2, b[2] + 4 + w, cy + h / 2)))
            out.append((-0.4, 0, (b[0] - 4 - w, cy - h / 2, b[0] - 4, cy + h / 2)))
        if self.kind == 'area':
            for j, (dx, dy) in enumerate([(0, 0), (0, -h), (0, h), (-w * .3, 0), (w * .3, 0), (0, -2 * h), (0, 2 * h), (-w * .5, -h), (w * .5, -h), (-w * .5, h), (w * .5, h)]):
                out.append((j * 1.5, 0, (px - w / 2 + dx, py - h / 2 + dy, px + w / 2 + dx, py + h / 2 + dy)))
            return out
        if self.kind == 'line':                                                 # close beside the river, never with a leader
            for ai, (ax, ay) in enumerate(self.anchors):
                for ring, d in enumerate([self.clear, self.clear + 5, self.clear + 11]):
                    s = d * 0.72
                    for pref, (x0, y0) in [(0, (ax + d, ay - h / 2)), (0.3, (ax - d - w, ay - h / 2)), (0.5, (ax + s, ay - s - h)), (0.6, (ax + s, ay + s)),
                                           (0.7, (ax - s - w, ay - s - h)), (0.8, (ax - s - w, ay + s)), (0.9, (ax - w / 2, ay - d - h)), (1.0, (ax - w / 2, ay + d))]:
                        out.append((pref + ring * 2.5 + ai * 0.8, 0, (x0, y0, x0 + w, y0 + h)))
            return out
        if self.side:                                                           # --side: right beside the pin on that side, at one of two distances (never far enough for a leader)
            for ring, d in enumerate([self.clear, self.clear + 5] if self.letter else [self.clear, self.clear + 7]):
                x0, y0 = {'right': (px + d, py - h / 2), 'left': (px - d - w, py - h / 2), 'above': (px - w / 2, py - d - h), 'below': (px - w / 2, py + d)}[self.side]
                out.append((ring * 3.5, ring, (x0, y0, x0 + w, y0 + h)))
            return out
        for ring, d in enumerate([self.clear, self.clear + 5] if self.letter else [self.clear, self.clear + 7, self.clear + 15, self.clear + 26, self.clear + 40]):
            s = d * 0.72
            for pref, (x0, y0) in [(0, (px + d, py - h / 2)), (0.6, (px - d - w, py - h / 2)), (1.0, (px + s, py - s - h)), (1.2, (px + s, py + s)),
                                   (1.4, (px - s - w, py - s - h)), (1.6, (px - s - w, py + s)), (1.8, (px - w / 2, py - d - h)), (2.0, (px - w / 2, py + d))]:
                out.append((pref + ring * 3.5, ring, (x0, y0, x0 + w, y0 + h)))
        return out


def overlap(a, b, pad=0.0):
    return min(a[2], b[2]) - max(a[0], b[0]) + pad > 0 and min(a[3], b[3]) - max(a[1], b[1]) + pad > 0


def leader_of(L, ring, box):
    """The thin line from a far label back to its place (None when the label sits beside it)."""
    if L.kind != 'pin' or ring < 2: return None
    px, py = L.anchor; return ((px, py), (min(max(px, box[0]), box[2]), min(max(py, box[1]), box[3])))


def seg_point(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def seg_cross(p, q):
    o = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return o(p[0], p[1], q[0]) * o(p[0], p[1], q[1]) < 0 and o(q[0], q[1], p[0]) * o(q[0], q[1], p[1]) < 0


def place_labels(labels, H, dots, ink, soft, margin=5):
    """Puts every label where it does not sit on another label, on a pin or outside the frame, and where its leader crosses nothing.
    dots: [(x, y, r, owner part)]; ink: points of the coloured lines (rivers, named outlines) with their part; soft: points of the base outline."""
    def cost(L, pref, ring, box):
        if box[0] < margin or box[1] < margin or box[2] > W - margin or box[3] > H - margin: return None
        c = pref; ld = leader_of(L, ring, box)
        for (x, y, r, owner) in dots:
            if owner == L.own: continue
            nx, ny = min(max(x, box[0]), box[2]), min(max(y, box[1]), box[3]); d = math.hypot(nx - x, ny - y)
            if d < r: c += 400
            elif d < r + 7: c += 25                                             # a name right beside another place reads as that place's name
            if ld and seg_point((x, y), *ld) < r: c += 250
        for O in labels:
            if O is L or not O.box or (L.letter and not O.letter): continue      # a letter does not make way for a name: the name moves
            if overlap(box, O.box, 1.5): c += 500
            ol = leader_of(O, O.ring, O.box)
            if ld and clip_line(list(ld), (O.box[0] - 1, O.box[1] - 1, O.box[2] + 1, O.box[3] + 1)): c += 300
            if ol and clip_line(list(ol), (box[0] - 1, box[1] - 1, box[2] + 1, box[3] + 1)): c += 300
            if ld and ol and seg_cross(ld, ol): c += 300
        mine = re.sub(r'^(lab|name)_', '', L.part)                             # a small country's own outline does not push its letter out of it
        c += min(14, 1.6 * sum(1 for x, y, o in ink if not (L.kind == 'area' and o == mine) and box[0] - 1 <= x <= box[2] + 1 and box[1] - 1 <= y <= box[3] + 1))
        if L.kind == 'line':                                                    # a river's name must not hug another river
            c += min(40, 6 * sum(1 for x, y, o in ink if o != L.part[4:] and box[0] - 7 <= x <= box[2] + 7 and box[1] - 7 <= y <= box[3] + 7))
        c += min(5, 0.22 * sum(1 for x, y in soft if box[0] <= x <= box[2] and box[1] <= y <= box[3]))
        return c
    for sweep in range(6):
        moved = False
        for L in labels:
            best = None
            for pref, ring, box in L.candidates():
                c = cost(L, pref, ring, box)
                if c is not None and (best is None or c < best[0]): best = (c, ring, box)
            if best is None:                                                    # nothing fits in the frame: push the first choice into it
                _, ring, b = L.candidates()[0]
                x0 = min(max(b[0], margin), W - margin - L.w); y0 = min(max(b[1], margin), H - margin - (b[3] - b[1])); best = (9999, ring, (x0, y0, x0 + L.w, y0 + b[3] - b[1]))
            if best[2] != L.box: moved = True
            L.box, L.ring, L.cost = best[2], best[1], best[0]
        if not moved: break


def label_svg(L, on):
    x0, y0, x1, y1 = L.box; s = ''
    if L.kind == 'pin' and L.ring >= 2:                                         # far from its place: a thin leader
        px, py = L.anchor; nx, ny = min(max(px, x0), x1), min(max(py, y0), y1); d = math.hypot(nx - px, ny - py) or 1
        a = (px + (nx - px) / d * min(L.clear - 2, d), py + (ny - py) / d * min(L.clear - 2, d))
        s = f'<path class="ln s{L.colour}" style="stroke-width:1" d="M{a[0]:.1f} {a[1]:.1f}L{nx:.1f} {ny:.1f}"/>'
    return (f'<g data-p="{L.part}"{on}>{s}<text class="lb t{L.colour}" x="{x0:.1f}" y="{y0 + L.up:.1f}" style="font-size:{L.fs}px;{HALO}">{esc(L.text)}</text></g>')


# ---------------------------------------------------------------- command line
def parse_pins(spec):
    pins = []
    for item in [s.strip() for s in spec.split(';') if s.strip()]:
        m = re.match(r'^(.+?):\s*(-?[\d.]+)\s*°?\s*([NSns]?)\s*,\s*(-?[\d.]+)\s*°?\s*([EWew]?)\s*(?::\s*([1-8]))?$', item)
        if not m: die(f'cannot read the pin "{item}". Write "Name:lat,lon", for example "Harappa:30.63,72.87"')
        lat = float(m.group(2)) * (-1 if m.group(3).upper() == 'S' else 1); lon = float(m.group(4)) * (-1 if m.group(5).upper() == 'W' else 1)
        if not (-90 <= lat <= 90 and -180 <= lon <= 180): die(f'pin "{m.group(1)}": latitude {lat}, longitude {lon} is not a place on Earth (the order is lat,lon)')
        pins.append(dict(name=m.group(1).strip(), lat=lat, lon=lon, colour=int(m.group(6) or PIN_COLOUR)))
    ids = [slug(p['name']) for p in pins]
    for p, i in zip(pins, ids):
        if ids.count(i) > 1: die(f'two pins are named "{p["name"]}": give every pin its own name')
        p['id'] = i
    return pins


def find_country(feats, name):
    k = key(name); a3 = COUNTRY_ALIAS.get(k)
    for f in feats:
        if f['a3'] == a3 or k in (key(f['name']), key(f['name_long']), key(f['admin']), f['a3'].lower()): return f
    names = sorted(set(f['name_long'] for f in feats))
    near = difflib.get_close_matches(name, names, 4, 0.5)
    die(f'no country named "{name}" in the data.' + (f' Did you mean: {", ".join(near)}?' if near else '') + ' See them all with --list')


def parse_countries(spec, feats):
    out = []
    for item in [s.strip() for s in spec.split(',') if s.strip()]:
        colour = COUNTRY_COLOUR; m = re.match(r'^(.*):\s*([1-8])$', item)
        if m: item, colour = m.group(1).strip(), int(m.group(2))
        label, members = (item.split('=', 1) + [None])[:2] if '=' in item else (item, item)
        mem = [find_country(feats, n.strip()) for n in members.split('+') if n.strip()]
        out.append(dict(name=label.strip(), id=slug(label), members=mem, colour=colour))
    ids = [c['id'] for c in out]
    if len(set(ids)) != len(ids): die('a country is named twice in --countries')
    return out


def find_rivers(rivers, name):
    want = RIVER_ALIAS.get(key(name)) or [name]
    got = [r for w in want for r in rivers if key(r['name']) == key(w)]
    return got


def main():
    ap = argparse.ArgumentParser(description='An accurate outline map with pins (SVG for a lesson figure). Regions: ' + ', '.join(REGIONS), add_help=True)
    ap.add_argument('region', nargs='?', help='one of: ' + ', '.join(REGIONS) + ' (or give --bbox)')
    ap.add_argument('--bbox', help='lon0,lat0,lon1,lat1 = west,south,east,north in degrees (west and south negative)')
    ap.add_argument('--pins', default='', help='"Name:lat,lon;Name:lat,lon" (":N" at the end picks colour 1 to 8)')
    ap.add_argument('--labels', action='store_true', help='write the names beside the pins, rivers and named countries')
    ap.add_argument('--letters', action='store_true', help='mark the named countries and the pins A, B, C instead of their names (with --labels the names are extra parts name_<pin>, name_c_<country>)')
    ap.add_argument('--countries', default='', help='"Russia,Ukraine": outline these countries, each as its own part that can be tapped')
    ap.add_argument('--shade', action='store_true', help='also fill the named countries softly')
    ap.add_argument('--focus', help='"India,Nepal": the countries shown in the land colour (the others turn grey); "all" for every country')
    ap.add_argument('--rivers', nargs='?', const='all', default='', help='"Indus,Ganga": each river as its own part; alone or "all": the main rivers as one part')
    ap.add_argument('--max-height', type=float, default=420, help='the tallest the figure may be, in units (default 420, for a figure pinned with "size": "l"; 240 for an ordinary figure)')
    ap.add_argument('--text', type=float, help='size of the names in units (default 17, and up to 22 on a tall map, which a small phone shows narrower; never under 15)')
    ap.add_argument('--detail', type=float, default=0.5, help='how closely the outline follows the data, in units (default 0.5; smaller = finer and a bigger file)')
    ap.add_argument('--data', choices=[l for l, _ in LEVELS], help='force a boundary file (default: the South Asia file when the whole map is inside it, otherwise the coarsest one that is fine enough)')
    ap.add_argument('--pick', help='"Lothal,Dholavira": only these pins and countries can be tapped (default: all of them; "none": none). A pick ask takes 2 to 4 options, and every part that can be tapped must be one of them')
    ap.add_argument('--side', default='', help='"Lothal:left;Harappa:above": keep the name of this pin on one side of its pin (left, right, above or below); the checks still run')
    ap.add_argument('--on', action='store_true', help='every part is there from the start (a map shown complete, as a question prints it)')
    ap.add_argument('--list', action='store_true', help='print the regions, and the countries and rivers inside this map, and stop')
    ap.add_argument('--data-dir', help='another folder of boundary files (default data/maps; used by the tests)')
    ap.add_argument('--out', help='write the SVG to this file (default: print it)')
    a = ap.parse_args()
    global DATA
    if a.data_dir: DATA = os.path.abspath(a.data_dir)
    if a.text is not None and a.text < 15: die('--text under 15 cannot be read on a phone')
    if a.bbox:
        try: bbox = tuple(float(v) for v in a.bbox.split(','))
        except ValueError: bbox = ()
        if len(bbox) != 4: die('--bbox needs four numbers: lon0,lat0,lon1,lat1')
        region, focus = a.region or 'bbox', (REGIONS[a.region]['focus'] if a.region in REGIONS else None)
    elif a.region in REGIONS: region, bbox, focus = a.region, REGIONS[a.region]['bbox'], REGIONS[a.region]['focus']
    else: die(('no region named "%s". ' % a.region if a.region else 'which region? ') + 'Regions: ' + ', '.join(REGIONS) + '. Or give --bbox lon0,lat0,lon1,lat1')
    M = Map(bbox, a.max_height)
    # the player limits a pinned figure's HEIGHT, so a small phone (360 x 640) shows a tall map narrower: its names, pins and tap areas grow to match
    big = max(1.0, min(1.3, M.H / 320))
    if a.text is None: a.text = round(17 * big)

    # the boundary file: the South Asia file (finest, every island) when the whole frame is inside it; otherwise the coarsest that is fine enough
    level, last = a.data, None
    for lv, pat in reversed(LEVELS):
        if level: break
        fp = sorted(glob.glob(os.path.join(DATA, pat)))
        if not fp: continue
        head = open(fp[0], encoding='utf-8').read(1500)
        tol = float(re.search(r'"tolerance_deg":([\d.]+)', head).group(1)); bb = re.search(r'"bbox":\[([-\d.,]+)\]', head)
        if bb:
            b = [float(v) for v in bb.group(1).split(',')]
            if b[0] + .01 <= M.lon0 and M.lon1 <= b[2] - .01 and b[1] + .01 <= M.lat0 and M.lat1 <= b[3] - .01: level = lv
            continue
        last = last or lv
        if tol * M.K <= 0.36: level = None; last = lv                          # a coarser file is still fine enough: keep looking
    level = level or last
    if not level: die(f'no boundary data in {DATA}. Build it: python3 data/maps/tools/build.py')
    feats, tol, fbox, files = load_countries(level)
    if fbox and not (fbox[0] < M.lon0 and M.lon1 < fbox[2] and fbox[1] < M.lat0 and M.lat1 < fbox[3]): die(f'the "{level}" file only covers {fbox}; this map goes outside it')

    # India's boundary, checked in the data before anything is drawn
    bad = india_in_data(feats, f'data "{level}"')
    if bad:
        for b in bad: say('  ' + b)
        die('STOP: this boundary file does not show India\'s official boundary (Survey of India). Nothing drawn. Rebuild data/maps from the India point-of-view file.', 3)
    if focus is not None and a.focus is None: focus = set(focus)
    if a.focus: focus = None if a.focus.strip().lower() == 'all' else set(find_country(feats, n.strip())['a3'] for n in a.focus.split(',') if n.strip())

    rfile = 'rivers_south_asia.geojson' if level == 'south-asia' else 'rivers_world.geojson'
    rivers = load_rivers(rfile) if (a.rivers or a.list) else []
    riv_here = [r for r in rivers if any(M.lon0 <= x <= M.lon1 and M.lat0 <= y <= M.lat1 for l in r['lines'] for x, y in l)]
    if a.list:
        print('regions:'); [print(f'  {k:16s}{v["about"]}  (bbox {",".join(str(x) for x in v["bbox"])})') for k, v in REGIONS.items()]
        print(f'\nthis map: {region}, {M.lon0:.1f} to {M.lon1:.1f} E, {M.lat0:.1f} to {M.lat1:.1f} N, data "{level}"')
        print('countries in it:', ', '.join(sorted(f['name_long'] for f in feats if M.sees(f['box']))))
        print(f'rivers in it ({rfile}):', ', '.join(sorted(r['name'] for r in riv_here)))
        print('river names also understood:', ', '.join(sorted(RIVER_ALIAS)))
        return 0

    # the land, and India's boundary checked again in the drawing itself
    detail = detail_india = a.detail
    for attempt in range(7):
        land, india, soft, vis = draw_land(M, feats, focus, detail, detail_india)
        badd = []
        if M.sees(INDIA_BOX):
            for name, lat, lon in INDIA_IN:
                x, y = M.xy(lon, lat)
                if name != 'Port Blair' and 1 < x < W - 1 and 1 < y < M.H - 1 and not in_rings(x, y, india): badd.append(f'{name} is not inside India in the drawing')
            for name, lat, lon in INDIA_OUT:
                x, y = M.xy(lon, lat)
                if 1 < x < W - 1 and 1 < y < M.H - 1 and in_rings(x, y, india): badd.append(f'{name} is inside India in the drawing')
        if not badd: break
        detail_india /= 2                                                       # a small map: follow India's boundary more closely and look again
    if badd:
        for b in badd: say('  ' + b)
        die('STOP: the drawing does not keep India\'s official boundary at this size. Nothing drawn. Use a larger map (--bbox) or a finer --detail.', 3)
    india_note = (f'India boundary: official (Survey of India): {len(INDIA_IN)} places such as Gilgit, Aksai Chin and Tawang are inside India and {len(INDIA_OUT)} places '
                  f'across the border are outside, in the data ({", ".join(files)}) and in the drawing') if M.sees(INDIA_BOX) else 'India is not on this map (the data still passed the India boundary check)'

    on = ' data-on=""' if a.on else ''
    pick_only = None if a.pick is None else set() if a.pick.strip().lower() == 'none' else set(slug(n) for n in a.pick.split(',') if n.strip())
    can_pick = lambda i: pick_only is None or i in pick_only
    sw = 0.72 if M.K < 3 else 1.0                                              # thinner lines on a world map
    out = []; ink = []; dots = []; labels = []; notes = []; errors = []
    # ---- the outline (there from the start)
    g = ['<g data-p="outline" data-on="">']
    if land['fill_other']: g.append(f'<path fill="{NEUTRAL}" fill-rule="evenodd" d="{land["fill_other"]}"/>')
    if land['fill_focus']: g.append(f'<path class="f{LAND}" fill-rule="evenodd" d="{land["fill_focus"]}"/>')
    coast = f'stroke-width:{0.9 * sw:.2f};stroke-opacity:.8'; strong = f'stroke-width:{1.25 * sw:.2f}'
    if land['isle_other']: g.append(f'<path class="ln" style="fill:{NEUTRAL};{coast}" d="{land["isle_other"]}"/>')
    if land['isle_focus']: g.append(f'<path class="ln f{LAND}" style="{coast if focus is None else strong}" d="{land["isle_focus"]}"/>')
    if land['border']: g.append(f'<path class="ln" style="stroke-width:{0.7 * sw:.2f};stroke-opacity:.42" d="{land["border"]}"/>')
    if land['coast']: g.append(f'<path class="ln" style="{coast}" d="{land["coast"]}"/>')
    if land['focus']: g.append(f'<path class="ln" style="{strong}" d="{land["focus"]}"/>')
    g.append(f'<rect class="ln" x=".5" y=".5" width="{W - 1}" height="{M.H - 1}" style="stroke-width:1;stroke-opacity:.28"/></g>')
    out.append(''.join(g))

    # ---- named countries
    countries = parse_countries(a.countries, feats) if a.countries else []
    pins = parse_pins(a.pins) if a.pins else []; lettered = []
    if a.letters and len(pins) + len(countries) > 26: die('--letters marks at most 26 places')
    sides = {}
    for item in [s.strip() for s in a.side.split(';') if s.strip()]:           # --side "Name:left;Name:above"
        m = re.match(r'^(.+):\s*(left|right|above|below)$', item, re.I)
        if not m: die(f'cannot read --side "{item}". Write "Name:side" with side = left, right, above or below, for example "Lothal:left"')
        if slug(m.group(1)) not in [P['id'] for P in pins]: die(f'--side names "{m.group(1).strip()}", which is not a pin of this map (pins: {", ".join(P["name"] for P in pins) or "none"})')
        sides[slug(m.group(1))] = m.group(2).lower()
    if sides and not (a.labels or a.letters): die('--side moves a name, so it needs --labels (or --letters)')
    for C in countries:
        fills, lines = country_shape(M, C['members'], detail)
        if not fills: errors.append(f'{C["name"]} is not on this map'); continue
        largest = max(fills, key=lambda r: ring_area_centroid(r)[0]); area, cen = ring_area_centroid(largest)
        xs = [p[0] for r in fills for p in r]; ys = [p[1] for r in fills for p in r]; size = max(max(xs) - min(xs), max(ys) - min(ys))
        s = [f'<g data-p="c_{C["id"]}"' + (f' data-pick="{C["id"]}"' if can_pick(C['id']) else '') + f'{on}>']
        s.append(f'<path class="f{C["colour"]}" fill-rule="evenodd" d="{path_d(fills, closed=True)}"/>' if a.shade else f'<path fill="transparent" fill-rule="evenodd" d="{path_d(fills, closed=True)}"/>')
        s.append(f'<path class="ln s{C["colour"]}" style="stroke-width:{1.9 * sw:.2f}" d="{path_d(lines)}"/>')
        if size < 14:                                                           # a very small country: a ring around it, and a finger-sized place to tap
            mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            s.append(f'<circle class="ln s{C["colour"]}" style="stroke-width:1.4" cx="{mx:.1f}" cy="{my:.1f}" r="{max(6, size / 2 + 3):.1f}"/><circle cx="{mx:.1f}" cy="{my:.1f}" r="16" fill="transparent"/>')
            notes.append(f'c_{C["id"]}: only {size:.0f} units across on this map, so it has a ring around it')
        out.append(''.join(s) + '</g>')
        for l in lines:
            for p, q in zip(l, l[1:]):
                n = max(1, int(math.hypot(q[0] - p[0], q[1] - p[1]) / 3)); ink += [(p[0] + (q[0] - p[0]) * t / n, p[1] + (q[1] - p[1]) * t / n, f'c_{C["id"]}') for t in range(n)]
        if a.labels or a.letters:
            anchor = cen
            if len(C['members']) == 1:
                lx, ly = M.xy(*C['members'][0]['label'])
                if 12 < lx < W - 12 and 12 < ly < M.H - 12 and in_rings(lx, ly, fills): anchor = (lx, ly)
            if size < 14: mk = lambda part, text, fs: Label(part, text, ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2), 'pin', C['colour'], fs, max(9, size / 2 + 5))
            else: mk = lambda part, text, fs: Label(part, text, anchor, 'area', C['colour'], fs, 0)
            if a.letters:                                                       # the country is marked A, B, C; its name is an extra part
                labels.append(mk(f'lab_c_{C["id"]}', LETTERS[len(lettered)], max(a.text + 2, 19))); labels[-1].letter = True; labels[-1].own = None; lettered.append(C['name'])
                if a.labels: labels.append(mk(f'name_c_{C["id"]}', C['name'], a.text)); labels[-1].sib = labels[-2]; labels[-1].own = None
            else: labels.append(mk(f'lab_c_{C["id"]}', C['name'], a.text)); labels[-1].own = None
        notes.append(f'c_{C["id"]}: {C["name"]}' + (f' = {" + ".join(m["name"] for m in C["members"])}' if len(C['members']) > 1 else ''))

    # ---- rivers
    if a.rivers:
        def river_lines(rs):
            ls = []
            for r in rs:
                for l in r['lines']:
                    for piece in clip_line([M.xy(*p) for p in l], M.frame):
                        piece = dp(piece, detail)
                        if len(piece) > 1 and sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(piece, piece[1:])) > 0.5: ls.append(piece)
            return ls
        if a.rivers.strip().lower() == 'all':
            top = 3 if M.K < 3 else 5 if M.K < 8 else 6
            ls = river_lines([r for r in riv_here if r['rank'] <= top])
            if ls: out.append(f'<g data-p="rivers"{on}><path class="ln s{RIVER_COLOUR}" style="stroke-width:{1.3 * sw:.2f}" d="{path_d(ls)}"/></g>')
            else: errors.append('no main river on this map')
        else:
            for name in [n.strip() for n in a.rivers.split(',') if n.strip()]:
                rs = find_rivers(rivers, name); ls = river_lines(rs)
                if not rs:
                    near = difflib.get_close_matches(name, [r['name'] for r in riv_here], 4, 0.5)
                    die(f'no river named "{name}" in {rfile}.' + (f' Did you mean: {", ".join(near)}?' if near else '') + ' See the rivers of this map with --list')
                if not ls: errors.append(f'the river {name} is not on this map'); continue
                rid = slug(name)
                out.append(f'<g data-p="riv_{rid}"{on}><path class="ln s{RIVER_COLOUR}" style="stroke-width:{2.0 * sw:.2f}" d="{path_d(ls)}"/></g>')
                pts = []
                for l in ls:
                    for p, q in zip(l, l[1:]):
                        n = max(1, int(math.hypot(q[0] - p[0], q[1] - p[1]) / 3)); pts += [(p[0] + (q[0] - p[0]) * t / n, p[1] + (q[1] - p[1]) * t / n) for t in range(n)]
                ink += [(x, y, f'riv_{rid}') for x, y in pts]
                notes.append(f'riv_{rid}: {name} = {", ".join(dict.fromkeys(r["name"] for r in rs))} ({rfile})')
                if a.labels:
                    longest = max(ls, key=lambda l: sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(l, l[1:])))
                    total = sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(longest, longest[1:]))
                    def along(fr):
                        acc = 0
                        for p, q in zip(longest, longest[1:]):
                            d = math.hypot(q[0] - p[0], q[1] - p[1])
                            if acc + d >= total * fr: t = (total * fr - acc) / (d or 1); return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
                            acc += d
                        return longest[-1]
                    L = Label(f'lab_riv_{rid}', name, along(0.45), 'line', RIVER_COLOUR, a.text, 5); L.anchors = [along(fr) for fr in (0.45, 0.6, 0.3, 0.75, 0.15, 0.88)]
                    labels.append(L)

    # ---- pins
    for i, P in enumerate(pins):
        P['x'], P['y'] = M.xy(P['lon'], P['lat'])
        if not (6 <= P['x'] <= W - 6 and 6 <= P['y'] <= M.H - 6):
            die(f'the pin "{P["name"]}" ({P["lat"]} N, {P["lon"]} E) is outside this map ({M.lon0:.1f} to {M.lon1:.1f} E, {M.lat0:.1f} to {M.lat1:.1f} N). '
                'The order is lat,lon. Use another region or --bbox')
        def country_at(lon, lat):
            for f in vis:
                if f['box'][0] <= lon <= f['box'][2] and f['box'][1] <= lat <= f['box'][3] and in_rings(lon, lat, [r for poly in f['polys'] for r in poly]): return f['name']
        P['in'] = country_at(P['lon'], P['lat'])
        if P['in']: P['in'] = 'in ' + P['in']
        else:                                                                   # a port on a simplified coast: look a little way around
            r = max(1.6 * tol, 1.5 / M.K)
            near = [c for c in (country_at(P['lon'] + r * math.cos(t * math.pi / 6) / M.c, P['lat'] + r * math.sin(t * math.pi / 6)) for t in range(12)) if c]
            P['in'] = f'on the coast of {max(set(near), key=near.count)}' if near else None
        dots.append((P['x'], P['y'], 7.5 * big, f'pin_{P["id"]}'))
    for i, P in enumerate(pins):
        near = [Q for Q in pins if Q is not P and can_pick(Q['id']) and math.hypot(Q['x'] - P['x'], Q['y'] - P['y']) < 34 * big]
        if near:                                                                # close neighbours: each pin keeps the side nearer to it
            poly = [(P['x'] + 17 * big * math.cos(2 * math.pi * t / 28), P['y'] + 17 * big * math.sin(2 * math.pi * t / 28)) for t in range(28)]
            for Q in near: poly = clip_halfplane(poly, (P['x'] + Q['x']) / 2, (P['y'] + Q['y']) / 2, Q['x'] - P['x'], Q['y'] - P['y'])
            hit = '<path fill="transparent" d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in poly) + 'Z"/>'
            for Q in near:
                d = math.hypot(Q['x'] - P['x'], Q['y'] - P['y'])
                if d < 22 and P['id'] < Q['id'] and can_pick(P['id']) and can_pick(Q['id']): notes.append(f'CLOSE: {P["name"]} and {Q["name"]} are only {d:.0f} units apart: hard to tap apart on a phone. Zoom in with --bbox')
        else: hit = f'<circle cx="{P["x"]:.1f}" cy="{P["y"]:.1f}" r="{16 * big:.1f}" fill="transparent"/>'
        if not can_pick(P['id']): hit = ''
        P['svg'] = (f'<g data-p="pin_{P["id"]}"' + (f' data-pick="{P["id"]}"' if can_pick(P['id']) else '') + f'{on}>{hit}<circle class="t{P["colour"]}" cx="{P["x"]:.1f}" cy="{P["y"]:.1f}" r="{4.6 * big:.1f}" '
                    f'style="stroke:#FEFEFC;stroke-width:1.5"/></g>')
        if a.letters:
            labels.append(Label(f'lab_{P["id"]}', LETTERS[len(lettered)], (P['x'], P['y']), 'pin', P['colour'], max(a.text + 2, 19), 7.5 * big)); labels[-1].letter = True; lettered.append(P['name'])
            if a.labels: labels.append(Label(f'name_{P["id"]}', P['name'], (P['x'], P['y']), 'pin', P['colour'], a.text, 8 * big)); labels[-1].sib = labels[-2]
        elif a.labels: labels.append(Label(f'lab_{P["id"]}', P['name'], (P['x'], P['y']), 'pin', P['colour'], a.text, 8 * big))
        if P['id'] in sides: by_part = {L.part: L for L in labels}; by_part[f'lab_{P["id"]}'].side = sides[P['id']]

    order = [L for L in labels if L.letter] + [L for L in labels if not L.letter and L.side] + [L for L in labels if not L.letter and not L.side]   # a name with a --side takes its place first
    place_labels(order, M.H, dots, ink, soft)
    by = {L.part: L for L in labels}
    for C in countries:
        for part in (f'lab_c_{C["id"]}', f'name_c_{C["id"]}'):
            if part in by: out.append(label_svg(by[part], on))
    for L in labels:
        if L.part.startswith('lab_riv_'): out.append(label_svg(L, on))
    for P in pins:
        out.append(P['svg'])
        for part in (f'lab_{P["id"]}', f'name_{P["id"]}'):
            if part in by: out.append(label_svg(by[part], on))

    what = [REGIONS[region]['about'] if region in REGIONS and not a.bbox else f'{M.lon0:.0f} to {M.lon1:.0f} E, {M.lat0:.0f} to {M.lat1:.0f} N']
    marked = [C['name'] for C in countries] + [P['name'] for P in pins]
    aria = 'Map: ' + what[0] + (('. Places marked ' + ', '.join(LETTERS[:len(lettered)]) if a.letters else '. Marked: ' + ', '.join(marked)) if marked else '')
    svg = f'<svg viewBox="0 0 {W} {M.H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(aria)}">' + ''.join(out) + '</svg>'

    # ---------------------------------------------------------------- checks
    for i, L in enumerate(labels):
        b = L.box
        if b[0] < 3.9 or b[1] < 3.9 or b[2] > W - 3.9 or b[3] > M.H - 3.9: errors.append(f'{L.part} ("{L.text}") leaves the frame')
        for O in labels[i + 1:]:
            if overlap(b, O.box): errors.append(f'{L.part} ("{L.text}") and {O.part} ("{O.text}") overlap: zoom in with --bbox, use --letters, or a smaller --text')
        for (x, y, r, owner) in dots:
            nx, ny = min(max(x, b[0]), b[2]), min(max(y, b[1]), b[3])
            if owner != L.own and (nx - x) ** 2 + (ny - y) ** 2 < (5.5 * big) ** 2: errors.append(f'{L.part} ("{L.text}") sits on {owner}')
    leaders = [(L, leader_of(L, L.ring, L.box)) for L in labels if leader_of(L, L.ring, L.box)]
    for i, (L, ld) in enumerate(leaders):
        for O, ol in leaders[i + 1:]:
            if seg_cross(ld, ol): errors.append(f'the leaders of {L.part} and {O.part} cross: zoom in with --bbox or mark fewer places')
        for O in labels:
            if O is not L and clip_line(list(ld), O.box): errors.append(f'the leader of {L.part} runs through {O.part} ("{O.text}"): zoom in with --bbox or mark fewer places')
    for i, P in enumerate(pins):
        for Q in pins[i + 1:]:
            if math.hypot(Q['x'] - P['x'], Q['y'] - P['y']) < 10 * big: errors.append(f'the pins {P["name"]} and {Q["name"]} touch on this map: zoom in with --bbox')
    names = [x for m in re.findall(r'data-p="([^"]+)"', svg) for x in m.split()]
    if len(set(names)) != len(names): errors.append('two parts have the same name: ' + ', '.join(sorted(n for n in set(names) if names.count(n) > 1)))
    if re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href', svg, re.I): errors.append('forbidden content in the SVG (check the names for "on…=" or links)')
    if re.search(r'[ऀ-ॿ]', svg): errors.append('Devanagari in the figure: names on screen are English')
    if any(L.fs < 15 for L in labels): errors.append('text under 15 units')

    say(f'map: {region} · {M.lon0:.2f} to {M.lon1:.2f} E, {M.lat0:.2f} to {M.lat1:.2f} N · viewBox 400 x {M.H} · {M.K:.1f} units per degree · data "{level}" · {len(svg) / 1024:.0f} KB')
    say(india_note)
    for P in pins:
        say(f'  pin_{P["id"]:<14s} {abs(P["lat"]):6.2f} {"N" if P["lat"] >= 0 else "S"} {abs(P["lon"]):7.2f} {"E" if P["lon"] >= 0 else "W"}  at ({P["x"]:5.1f}, {P["y"]:5.1f})  '
            + (P['in'] if P['in'] else 'IN THE SEA or on an island too small for this data: check the numbers (lat,lon)'))
    for n in notes: say('  ' + n)
    if sides: say('sides: ' + ' · '.join(f'{P["name"]} {sides[P["id"]]}' for P in pins if P['id'] in sides))
    if lettered: say('letters: ' + ' · '.join(f'{LETTERS[i]} = {n}' for i, n in enumerate(lettered)))
    say('parts: ' + ' '.join(names)); picks = re.findall(r'data-pick="([^"]+)"', svg)
    if picks: say('picks: ' + ' '.join(picks) + ('   (a pick ask takes 2 to 4 options and every one of these must be an option: choose them with --pick)' if len(picks) > 4 else ''))
    if pick_only:
        for n in sorted(pick_only - set(picks)): errors.append(f'--pick names "{n}", which is not a pin or a named country of this map')
    if M.H > 240: say(f'the figure is {M.H} units tall: pin it with "size": "l"' + (f' (a 360 x 640 phone shows a map this tall at about {min(100, round(100 * 270 * 400 / (M.H * 330)))}% of the board width, so the names are {a.text:g} units and the pins larger)' if big > 1 else ''))
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as fh: fh.write(svg + '\n')
        say('wrote ' + a.out)
    else: print(svg)
    if errors:
        say('CHECKS FAILED:'); [say('   ' + e) for e in dict.fromkeys(errors)]
        return 1
    say('all checks passed'); return 0


if __name__ == '__main__':
    sys.exit(main())
