#!/usr/bin/env python3
"""A question's own picture as a figure for lesson.json: from a link, from a PDF page of a question bank, or a crop of a page image.
Use it when the question prints a picture that is shown as it is (a photo, a cartoon, a map, a printed diagram). Redraw a figure only when
Sir must build it part by part (pipeline/rules/figure-guide.md).

usage (run with the tools environment: pipeline/.venv/bin/python pipeline/tools/qimage.py …):
  … url  <https link to a png/jpg/webp/gif> [--max 640]                      print an <svg> holding the picture
  … pdf  <file.pdf> <page> --list                                            list the pictures printed on that page (index, size, place)
  … pdf  <file.pdf> <page> <index> [--max 640]                               print an <svg> holding picture <index> of that page
  … crop <page.png> <x0> <y0> <x1> <y1> [--max 640]                          print an <svg> of that part of a page image (pixels, or 0-1 fractions)
Add --out fig.svg to write a file. The <svg> has one part, data-p="art" data-on; add pointers, highlights and covers as your own parts on top,
in the picture's viewBox units (the printed size after --max). Pages of the teachers' banks: data/sme-cbq/pages/<subject>/pNNN.png and the
PDFs in data/sme-cbq/raw/. Check the picture's source and licence before using a picture from a link; never use one whose use is not allowed."""
import base64, io, sys, urllib.request

def svg(png_bytes, cap, mx):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert('RGB'); im.thumbnail((mx, mx * 2))
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); w, h = im.size
    cap = cap.replace('"', "'").replace('<', '')
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{cap}"><image data-p="art" data-on width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/></svg>'

def main():
    a = sys.argv[1:]; mx = int(a[a.index('--max') + 1]) if '--max' in a else 640; out = a[a.index('--out') + 1] if '--out' in a else None
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] not in ('--max', '--out'))]
    if not pos: sys.exit(__doc__)
    mode = pos[0]
    if mode == 'url':
        u = pos[1]
        if not u.startswith('https://'): sys.exit('only https links')
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'lesson-pipeline'}), timeout=60) as r:
            if not r.headers.get('Content-Type', '').startswith('image/'): sys.exit('the link is not an image')
            data = r.read()
        s = svg(data, 'Figure from the question', mx)
    elif mode == 'pdf':
        import pymupdf
        doc = pymupdf.open(pos[1]); page = doc[int(pos[2]) - 1]; imgs = page.get_images(full=True)
        if '--list' in a:
            for i, im in enumerate(imgs):
                rects = page.get_image_rects(im[0]); print(f'{i}: {im[2]}×{im[3]} px at ' + ', '.join(f'({r.x0:.0f},{r.y0:.0f})-({r.x1:.0f},{r.y1:.0f})' for r in rects))
            if not imgs: print('no pictures on this page: it may be drawn as lines; use crop on the page image instead')
            return
        im = imgs[int(pos[3])]; pix = pymupdf.Pixmap(doc, im[0])
        if pix.n - pix.alpha >= 4: pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        s = svg(pix.tobytes('png'), f'Figure from page {pos[2]}', mx)
    elif mode == 'crop':
        from PIL import Image
        im = Image.open(pos[1]); W, H = im.size; x0, y0, x1, y1 = map(float, pos[2:6])
        if max(x0, y0, x1, y1) <= 1: x0, x1, y0, y1 = x0 * W, x1 * W, y0 * H, y1 * H
        b = io.BytesIO(); im.crop((int(x0), int(y0), int(x1), int(y1))).save(b, 'PNG'); s = svg(b.getvalue(), 'Figure from the question', mx)
    else: sys.exit(__doc__)
    if out: open(out, 'w').write(s); print('wrote', out)
    else: print(s)

if __name__ == '__main__': main()
