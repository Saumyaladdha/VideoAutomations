#!/usr/bin/env python3
"""Builds the small boundary files in data/maps/ from Natural Earth (public domain).

Sources (all from https://github.com/nvkelso/natural-earth-vector at one fixed commit, see COMMIT below):
  geojson/ne_10m_admin_0_countries_ind.geojson    countries, INDIA POINT OF VIEW: the whole of Jammu and Kashmir, Ladakh with Aksai Chin
                                                  and Arunachal Pradesh are inside India, as on Survey of India maps
  geojson/ne_10m_rivers_lake_centerlines.geojson  rivers, 1:10 million (used for South Asia)
  geojson/ne_50m_rivers_lake_centerlines.geojson  rivers, 1:50 million (used for the world)

What it does to them: keeps a few properties, rounds the coordinates, removes points that do not change the shape (Douglas-Peucker, done
arc by arc so that two countries sharing a border keep exactly the same border points), drops very small islands in the coarser files,
and cuts the South Asia file to its box. Nothing is moved or redrawn. One thing is added: a country too small to survive in a file
(Vatican, Monaco, …) is kept as a tiny diamond at its own place, so that it can still be found and marked.

Every countries file is checked before it is written: Gilgit, Aksai Chin, Tawang and other places must lie inside India, and places
across the border must not. If a check fails nothing is written.

usage: python3 data/maps/tools/build.py [--src DIR]      DIR holds the three source files (they are downloaded there if missing)
Standard library only."""
import json, math, os, sys, hashlib, urllib.request, datetime
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
COMMIT = 'ca96624a56bd078437bca8184e78163e5039ad19'
BASE = f'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/{COMMIT}/geojson/'
SRC = {'ne_10m_admin_0_countries_ind.geojson': None, 'ne_10m_rivers_lake_centerlines.geojson': None, 'ne_50m_rivers_lake_centerlines.geojson': None}
LICENCE = 'Public domain (Natural Earth, naturalearthdata.com/about/terms-of-use): free for any use, commercial too, no permission or credit needed'
SA_BOX = (55.0, -2.0, 103.0, 42.0)                 # the South Asia file: lon0, lat0, lon1, lat1

# places that decide whether a file shows India's official boundary: (name, lat N, lon E)
INDIA_IN = [('Gilgit', 35.92, 74.31), ('Aksai Chin', 35.0, 79.5), ('Tawang', 27.59, 91.87), ('Muzaffarabad', 34.37, 73.47), ('Skardu', 35.30, 75.63),
            ('Hunza', 36.32, 74.66), ('Shaksgam valley', 36.1, 76.6), ('Siachen', 35.4, 77.1), ('Leh', 34.16, 77.58), ('Demchok', 32.70, 79.45),
            ('Anini', 28.8, 95.9), ('Walong', 28.13, 97.02), ('Port Blair', 11.62, 92.73)]
INDIA_OUT = [('Lahore', 31.55, 74.34), ('Kathmandu', 27.71, 85.32), ('Lhasa', 29.65, 91.10), ('Dhaka', 23.81, 90.41), ('Kashgar', 39.47, 75.99),
             ('Mount Kailash', 31.07, 81.31), ('Thimphu', 27.47, 89.64), ('Colombo', 6.93, 79.86)]

# the files to make: name, coordinate decimals, tolerance in degrees, smallest island kept (square degrees), which features, box
LEVELS = [
    dict(level='world', files={'countries_ind_world': None}, nd=2, tol=0.10, min_area=0.02, box=None),
    dict(level='regional', nd=2, tol=0.022, min_area=0.0012, box=None,
         files={'countries_ind_regional_asia': ['Asia'], 'countries_ind_regional_europe': ['Europe'], 'countries_ind_regional_africa': ['Africa'],
                'countries_ind_regional_north_america': ['North America'], 'countries_ind_regional_south_america_oceania': ['South America', 'Oceania', 'Antarctica', 'Seven seas (open ocean)']}),
    dict(level='south-asia', files={'countries_ind_south_asia': None}, nd=3, tol=0.005, min_area=0.0, box=SA_BOX),
]


def fetch(src_dir):
    os.makedirs(src_dir, exist_ok=True)
    for name in SRC:
        p = os.path.join(src_dir, name)
        if not os.path.exists(p):
            print('downloading', BASE + name); urllib.request.urlretrieve(BASE + name, p)
        SRC[name] = hashlib.sha256(open(p, 'rb').read()).hexdigest()


# ---------------------------------------------------------------- geometry
def polys_of(geom):
    c = geom['coordinates']
    return [c] if geom['type'] == 'Polygon' else c


def clean_ring(ring, nd):
    """Rounded points of a closed ring, without the repeated last point and without repeats."""
    out = []
    for x, y, *_ in ring:
        p = (round(x, nd), round(y, nd))
        if not out or out[-1] != p: out.append(p)
    if len(out) > 1 and out[0] == out[-1]: out.pop()
    return out


def area(ring):
    """Area of a ring in square degrees, with east-west shrunk by the latitude."""
    if len(ring) < 3: return 0.0
    k = math.cos(math.radians(sum(p[1] for p in ring) / len(ring)))
    return abs(sum(ring[i - 1][0] * ring[i][1] - ring[i][0] * ring[i - 1][1] for i in range(len(ring)))) / 2 * k


def dp(pts, tol):
    """Douglas-Peucker on an open line; the two ends stay."""
    n = len(pts)
    if n < 3: return list(pts)
    k = math.cos(math.radians((pts[0][1] + pts[-1][1]) / 2))
    keep = [False] * n; keep[0] = keep[-1] = True; stack = [(0, n - 1)]
    while stack:
        a, b = stack.pop()
        if b - a < 2: continue
        ax, ay = pts[a][0] * k, pts[a][1]; bx, by = pts[b][0] * k, pts[b][1]; dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
        best, bi = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i][0] * k - ax, pts[i][1] - ay
            if L2 == 0: d = px * px + py * py
            else:
                t = max(0.0, min(1.0, (px * dx + py * dy) / L2)); ex, ey = px - t * dx, py - t * dy; d = ex * ex + ey * ey
            if d > best: best, bi = d, i
        if best > tol * tol: keep[bi] = True; stack.append((a, bi)); stack.append((bi, b))
    return [p for p, k_ in zip(pts, keep) if k_]


def simplify(features, tol):
    """features: [{'polys': [[ring, …], …]}]. Simplifies every ring. A border shared by two rings is cut into the same arcs in both and
    each arc is simplified once, so the two countries keep the very same border points (no gaps, no overlaps)."""
    nb = defaultdict(set)
    for f in features:
        for poly in f['polys']:
            for r in poly:
                n = len(r)
                for i in range(n): nb[r[i]].add(r[i - 1]); nb[r[i]].add(r[(i + 1) % n])
    cache = {}
    def arc(a):
        a = tuple(a); rv = a[::-1]; key = a if a <= rv else rv
        if key not in cache: cache[key] = dp(key, tol)
        s = cache[key]; return s if key == a else s[::-1]
    for f in features:
        new = []
        for poly in f['polys']:
            rings = []
            for ri, r in enumerate(poly):
                n = len(r)
                if n < 3: continue
                J = [i for i in range(n) if len(nb[r[i]]) > 2]
                if not J:                                   # a ring of its own (an island): start at its lowest point, cut at the farthest
                    s = r.index(min(r)); q = r[s:] + r[:s]
                    far = max(range(1, n), key=lambda i: (q[i][0] - q[0][0]) ** 2 + (q[i][1] - q[0][1]) ** 2)
                    out = arc(q[:far + 1])[:-1] + arc(q[far:] + [q[0]])[:-1]
                else:
                    out = []
                    for a, b in zip(J, J[1:] + [J[0] + n]):
                        seg = [r[i % n] for i in range(a, b + 1)]
                        out += arc(seg)[:-1]
                d = []
                for p in out:
                    if not d or d[-1] != p: d.append(p)
                if len(d) > 1 and d[0] == d[-1]: d.pop()
                if len(d) >= 3 and area(d) > 0: rings.append(d)
                elif ri == 0: rings = []; break             # the outer ring is gone: so is the polygon
            if rings: new.append(rings)
        f['polys'] = new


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


def inside(lat, lon, polys):
    c = False
    for poly in polys:
        for r in poly:
            for i in range(len(r)):
                a, b = r[i - 1], r[i]
                if (a[1] > lat) != (b[1] > lat) and lon < (b[0] - a[0]) * (lat - a[1]) / (b[1] - a[1]) + a[0]: c = not c
    return c


def india_check(features, label):
    """The list of what is wrong with India's boundary in these features (empty = it is the official boundary)."""
    ind = [f for f in features if f['a3'] == 'IND']
    if len(ind) != 1: return [f'{label}: {len(ind)} features for India']
    bad = []
    for name, lat, lon in INDIA_IN:
        if not inside(lat, lon, ind[0]['polys']): bad.append(f'{label}: {name} ({lat} N, {lon} E) is NOT inside India')
        other = [f['name'] for f in features if f['a3'] != 'IND' and inside(lat, lon, f['polys'])]
        if other: bad.append(f'{label}: {name} is also inside {", ".join(other)}')
    for name, lat, lon in INDIA_OUT:
        if inside(lat, lon, ind[0]['polys']): bad.append(f'{label}: {name} ({lat} N, {lon} E) is inside India')
    return bad


# ---------------------------------------------------------------- build
def load_countries(path, nd):
    out = []
    for f in json.load(open(path, encoding='utf-8'))['features']:
        p = f['properties']
        polys = [[clean_ring(r, nd) for r in poly] for poly in polys_of(f['geometry'])]
        polys = [[poly[0]] + [r for r in poly[1:] if len(r) >= 3] for poly in polys if len(poly[0]) >= 3]
        big = max((poly[0] for poly in polys_of(f['geometry'])), key=lambda r: (max(c[0] for c in r) - min(c[0] for c in r)) * (max(c[1] for c in r) - min(c[1] for c in r)))
        centre = ((max(c[0] for c in big) + min(c[0] for c in big)) / 2, (max(c[1] for c in big) + min(c[1] for c in big)) / 2)
        out.append(dict(name=p['NAME'], name_long=p['NAME_LONG'], admin=p['ADMIN'], a3=p['ADM0_A3'], sov=p['SOVEREIGNT'], kind=p['TYPE'],
                        continent=p['CONTINENT'], subregion=p['SUBREGION'], label=[round(p['LABEL_X'], 2), round(p['LABEL_Y'], 2)],
                        polys=polys, centre=centre))
    return out


def num(v, nd):
    s = f'{v:.{nd}f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def geojson(features, nd, meta, lines=False):
    parts = []
    for f in features:
        props = {k: v for k, v in f.items() if k not in ('polys', 'lines')}
        if lines: geom = '{"type":"MultiLineString","coordinates":[' + ','.join('[' + ','.join(f'[{num(x, nd)},{num(y, nd)}]' for x, y in l) + ']' for l in f['lines']) + ']}'
        else: geom = '{"type":"MultiPolygon","coordinates":[' + ','.join('[' + ','.join('[' + ','.join(f'[{num(x, nd)},{num(y, nd)}]' for x, y in r + [r[0]]) + ']' for r in poly) + ']' for poly in f['polys']) + ']}'
        parts.append('{"type":"Feature","properties":' + json.dumps(props, ensure_ascii=False, separators=(',', ':')) + ',"geometry":' + geom + '}')
    head = json.dumps(dict(type='FeatureCollection', **meta), ensure_ascii=False, separators=(',', ':'))[:-1]
    return head + ',"features":[\n' + ',\n'.join(parts) + '\n]}\n'


def main():
    src_dir = sys.argv[sys.argv.index('--src') + 1] if '--src' in sys.argv else os.path.join(OUT, '_src')
    fetch(src_dir); today = datetime.date.today().isoformat(); written = []; todo = []
    cpath = os.path.join(src_dir, 'ne_10m_admin_0_countries_ind.geojson')
    raw = load_countries(cpath, 6)
    bad = india_check(raw, 'the source file')
    if bad: print('\n'.join(bad)); sys.exit('STOP: the source file does not show India\'s official boundary. Nothing written.')
    print('source file: India boundary check passed,', sum(len(r) for f in raw for poly in f['polys'] for r in poly), 'points')
    for L in LEVELS:
        feats = load_countries(cpath, L['nd']); tiny = []
        if L['box']:
            bx = L['box']
            feats = [f for f in feats if any(bx[0] <= x <= bx[2] and bx[1] <= y <= bx[3] for poly in f['polys'] for x, y in poly[0])]
        simplify(feats, L['tol'])
        for f in feats:
            if not f['polys']:                              # a country too small for this file (Vatican, Monaco, …): a tiny diamond at its place
                (cx, cy), e = f['centre'], 2 * 10 ** -L['nd']
                f['polys'] = [[[(round(cx - e, L['nd']), round(cy, L['nd'])), (round(cx, L['nd']), round(cy - e, L['nd'])), (round(cx + e, L['nd']), round(cy, L['nd'])), (round(cx, L['nd']), round(cy + e, L['nd']))]]]
                tiny.append(f['name'])
            big = max(area(poly[0]) for poly in f['polys'])
            f['polys'] = [poly for poly in f['polys'] if area(poly[0]) >= L['min_area'] or area(poly[0]) == big]
            if L['box']:
                f['polys'] = [q for q in ([[c for c in (clip_ring(r, L['box']) for r in poly) if len(c) >= 3] if clip_ring(poly[0], L['box']) else [] for poly in f['polys']]) if q]
                f['polys'] = [[[(round(x, L['nd']), round(y, L['nd'])) for x, y in r] for r in poly] for poly in f['polys']]
        feats = [f for f in feats if f['polys']]
        for f in feats: f.pop('centre', None)
        if tiny: print(f'{L["level"]}: kept as a tiny diamond:', ', '.join(tiny))
        bad = india_check(feats, L['level'])
        if bad: print('\n'.join(bad)); sys.exit(f'STOP: after simplifying, the {L["level"]} file no longer shows India\'s official boundary. Nothing written.')
        for fname, conts in L['files'].items():
            part = [f for f in feats if conts is None or f['continent'] in conts]
            meta = dict(name=fname, level=L['level'], source=BASE + 'ne_10m_admin_0_countries_ind.geojson', source_sha256=SRC['ne_10m_admin_0_countries_ind.geojson'],
                        point_of_view='India (Natural Earth ne_10m_admin_0_countries_ind)', licence=LICENCE, fetched=today, tolerance_deg=L['tol'], decimals=L['nd'])
            if L['box']: meta['bbox'] = list(L['box'])
            todo.append((fname + '.geojson', geojson(part, L['nd'], meta), len(part), sum(len(r) for f in part for poly in f['polys'] for r in poly)))
        print(f'{L["level"]}: India boundary check passed ({len(INDIA_IN)} places inside, {len(INDIA_OUT)} outside)')
    # rivers
    def rivers(src, nd, tol, box, fname, level):
        groups = {}
        for f in json.load(open(os.path.join(src_dir, src), encoding='utf-8'))['features']:
            g, p = f['geometry'], f['properties']
            if not g or not p.get('name'): continue
            name = ' '.join(p['name'].split())
            for l in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']):
                l = [(c[0], c[1]) for c in l]
                for piece in (clip_line(l, box) if box else [l]):
                    q = []
                    for x, y in piece:
                        pt = (round(x, nd), round(y, nd))
                        if not q or q[-1] != pt: q.append(pt)
                    q = dp(q, tol)
                    if len(q) > 1:
                        G = groups.setdefault(name, dict(name=name, scalerank=int(p.get('scalerank') or 0), lines=[]))
                        G['scalerank'] = min(G['scalerank'], int(p.get('scalerank') or 0)); G['lines'].append(q)
        feats = sorted(groups.values(), key=lambda g: (g['scalerank'], g['name']))
        meta = dict(name=fname, level=level, source=BASE + src, source_sha256=SRC[src], licence=LICENCE, fetched=today, tolerance_deg=tol, decimals=nd)
        if box: meta['bbox'] = list(box)
        todo.append((fname + '.geojson', geojson(feats, nd, meta, lines=True), len(feats), sum(len(l) for f in feats for l in f['lines'])))
    rivers('ne_50m_rivers_lake_centerlines.geojson', 2, 0.03, None, 'rivers_world', 'world')
    rivers('ne_10m_rivers_lake_centerlines.geojson', 3, 0.005, SA_BOX, 'rivers_south_asia', 'south-asia')
    for fname, text, nf, npts in todo:
        with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as fh: fh.write(text)
        kb = len(text.encode('utf-8')) / 1024
        print(f'wrote {fname}: {nf} features, {npts} points, {kb:.0f} KB' + ('   TOO BIG' if kb > 400 else ''))
    print('sha256 of the sources:'); [print(' ', v, k) for k, v in SRC.items()]


if __name__ == '__main__':
    main()
