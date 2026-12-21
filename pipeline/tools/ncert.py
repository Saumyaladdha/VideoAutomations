#!/usr/bin/env python3
"""NCERT textbook look-up (Class 12 Physics, Chemistry, Biology): the text and the printed figures of a chapter.
Reads the DynamoDB table `ncert_content` (region ap-southeast-1) with the aws CLI. READ ONLY: it only queries.

usage:
  python3 pipeline/tools/ncert.py figures BIO12L 2                 list the figures of chapter 2: number, page, caption, image address
  python3 pipeline/tools/ncert.py fetch   BIO12L 2 2.1 out.png     save the image of Figure 2.1
  python3 pipeline/tools/ncert.py svg     BIO12L 2 2.1 [--max 640] print an <svg> that holds the figure (for lesson.json "figures"): add your
                                                                   own data-p parts (highlights, pointers, labels) on top of it, in its viewBox units
  python3 pipeline/tools/ncert.py text    BIO12L 2 [--grep word]   the chapter's paragraphs (with --grep: only those that contain the word)
  python3 pipeline/tools/ncert.py pdf  chapter.pdf 6 [out.png]     a chapter PDF from ncert.nic.in: save page 6 as a picture, to find the figure's box
  python3 pipeline/tools/ncert.py pdf  chapter.pdf 6 "132,414,534,690" [--max 640] [--label "Figure 15.2 …"]
                                                                   print an <svg> that holds that box of the page (in PDF points: x0,y0,x1,y1)
Books: PHY12L, CHE12L, BIO12L (latest edition); PHY12O, CHE12O, BIO12O (older edition). Other classes and subjects are not in the table:
for those, download the chapter PDF from ncert.nic.in (for example Class 11 Biology chapter 15: textbook/pdf/kebo115.pdf) and use `pdf`.
The page's own "© NCERT" mark stays in the picture: never remove it. The `pdf` command needs PyMuPDF (pipeline/.venv)."""
import base64, json, os, re, subprocess, sys, tempfile, urllib.request

def items(book, ch, kind):
    out, start = [], None
    while True:
        cmd = ['aws', 'dynamodb', 'query', '--table-name', 'ncert_content', '--region', 'ap-southeast-1', '--output', 'json',
               '--key-condition-expression', 'PK = :p AND begins_with(SK, :s)', '--filter-expression', '#k = :k', '--expression-attribute-names', '{"#k":"kind"}',
               '--expression-attribute-values', json.dumps({':p': {'S': f'BOOK#{book}#CH#{int(ch):02d}'}, ':s': {'S': 'PG#'}, ':k': {'S': kind}})]
        if start: cmd += ['--exclusive-start-key', json.dumps(start)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0: sys.exit('aws query failed (signed in? run: aws login --region ap-south-1)\n' + r.stderr.strip()[-400:])
        d = json.loads(r.stdout); out += d.get('Items', []); start = d.get('LastEvaluatedKey')
        if not start: break
    un = lambda v: list(v.values())[0]
    return sorted(({k: un(v) for k, v in x.items() if k in ('SK', 'number', 'caption', 'image', 'page_printed', 'text', 'body', 'order')} for x in out), key=lambda x: x['SK'])

def figure(book, ch, num):
    f = [x for x in items(book, ch, 'figure') if str(x.get('number', '')).strip() == str(num) or str(x.get('caption', '')).startswith(f'Figure {num}')]
    if not f: sys.exit(f'no Figure {num} in {book} chapter {ch}; run "figures" to list them')
    return f[0]

def download(url):
    if not url.startswith('https://'): sys.exit('unexpected image address')
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'lesson-pipeline'}), timeout=60) as r: return r.read()

def pdf(a):
    """A page, or a box of a page, of a chapter PDF. Runs under pipeline/.venv, where PyMuPDF lives."""
    try: import pymupdf
    except ImportError:
        v = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.venv', 'bin', 'python')
        if os.path.exists(v) and not os.environ.get('NCERT_VENV'): os.environ['NCERT_VENV'] = '1'; os.execv(v, [v, os.path.abspath(__file__)] + sys.argv[1:])
        sys.exit('PyMuPDF is missing: python3 -m venv pipeline/.venv && pipeline/.venv/bin/pip install pymupdf')
    page = pymupdf.open(a[1])[int(a[2]) - 1]
    box = a[3] if len(a) > 3 and re.fullmatch(r'[\d.]+(,[\d.]+){3}', a[3]) else None
    if not box:
        out = a[3] if len(a) > 3 else 'page.png'; page.get_pixmap(dpi=72).save(out)
        print(f'saved {out}: 1 pixel = 1 PDF point; the page is {page.rect.width:.0f} × {page.rect.height:.0f}'); return
    mx = int(a[a.index('--max') + 1]) if '--max' in a else 640; lab = (a[a.index('--label') + 1] if '--label' in a else 'Figure of the NCERT textbook').replace('"', "'")
    r = pymupdf.Rect(*map(float, box.split(','))); z = 2 * mx / max(r.width, r.height)                # drawn at twice the size, for sharp phones
    b = base64.b64encode(page.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=r).tobytes('jpeg', jpg_quality=82)).decode()
    w, h = round(r.width * z / 2), round(r.height * z / 2)
    print(f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{lab}"><image data-p="art" data-on width="{w}" height="{h}" href="data:image/jpeg;base64,{b}"/></svg>')

def main():
    a = sys.argv[1:]
    if a and a[0] == 'pdf' and len(a) >= 3: return pdf(a)
    if len(a) < 3: sys.exit(__doc__)
    cmd, book, ch = a[0], a[1].upper(), a[2]
    if cmd == 'figures':
        for x in items(book, ch, 'figure'): print(f"{x.get('number', '?'):>6} · p{x.get('page_printed', '?'):>4} · {' '.join(str(x.get('caption', '')).split())[:110]}\n         {x.get('image', '(no image)')}")
    elif cmd == 'text':
        g = a[a.index('--grep') + 1].lower() if '--grep' in a else None
        for kind in ('para', 'list'):
            for x in items(book, ch, kind):
                t = ' '.join(str(x.get('text') or x.get('body') or '').split())
                if t and (not g or g in t.lower()): print(t + '\n')
    elif cmd == 'fetch':
        open(a[4], 'wb').write(download(figure(book, ch, a[3])['image'])); print('saved', a[4])
    elif cmd == 'svg':
        mx = int(a[a.index('--max') + 1]) if '--max' in a else 640; f = figure(book, ch, a[3])
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, 'f.png'); open(p, 'wb').write(download(f['image']))
            subprocess.run(['sips', '-Z', str(mx), p], capture_output=True)                      # macOS: fit inside mx × mx
            r = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', p], capture_output=True, text=True).stdout
            w, h = int(re.search(r'pixelWidth: (\d+)', r)[1]), int(re.search(r'pixelHeight: (\d+)', r)[1]); b = base64.b64encode(open(p, 'rb').read()).decode()
        cap = ' '.join(str(f.get('caption', '')).split()).replace('"', "'")
        print(f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{cap}"><image data-p="art" data-on width="{w}" height="{h}" href="data:image/png;base64,{b}"/></svg>')
    else: sys.exit(__doc__)

if __name__ == '__main__': main()
