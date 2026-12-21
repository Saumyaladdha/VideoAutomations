#!/usr/bin/env python3
"""Splits every chapter PDF (raw/<subject>-chNN.pdf) into one record per question -> parsed/<subject>-chNN.json.
Each record keeps the question and its SME solution as laid-out text, with page, section, marks and year tag.
usage: <python with pymupdf> tools/parse.py [subject-slug ...]"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QRE = re.compile(r'^(.*?)Q\.\s*(\d+)\b\s?(.*)$')
SEC = re.compile(r'^\s*Section\s*[–-]?\s*([A-Z])\s*$')
YEAR = re.compile(r'(20\d\d(?:\s*Comptt\.?)?)\s*(?:/\s*(Set\s*[^\s]+(?:\s*\([A-Z]\))?))?')
MARK = re.compile(r'(\d+)\s*Marks?\b')
SOL = re.compile(r'^\s*(Correct Answer|Solution|Answer|Explanation|Working|Ans\.?)\s*:')
HEAD = re.compile(r'^\s*(\S.*?)\s*\((\d+)\s*Marks?(?:\s*each)?\)\s*$')

def clean(line):
    line = line.replace('​', '').replace('\xa0', ' ').rstrip()
    return re.sub(r' {12,}', '    ', line)

def pages(item):
    """The laid-out text of every page, cached in text/<chapter>.sorted.txt (slow to make, so made once)."""
    cache = os.path.join(ROOT, 'text', f"{item['slug']}-ch{item['ch']:02d}.sorted.txt")
    if not os.path.exists(cache):
        import pymupdf
        d = pymupdf.open(os.path.join(ROOT, item['pdf']))
        open(cache, 'w', encoding='utf8').write('\f'.join(p.get_text('text', sort=True) for p in d))
    return open(cache, encoding='utf8').read().split('\f')

def chapter(item):
    qs = []; cur = None; sec = ''; secname = ''; secmarks = None; want_name = False
    for pn, ptext in enumerate(pages(item), 1):
        for raw in ptext.split('\n'):
            ln = clean(raw)
            if re.match(r'^\s*Page \d+ of \d+\s*$', ln): continue
            m = SEC.match(ln)
            if m: sec = m.group(1); want_name = True; secname = ''; continue
            h = HEAD.match(ln)
            if h and len(ln.strip()) < 110 and (want_name or cur is None or cur.get('done')): secname = ln.strip(); secmarks = int(h.group(2)); want_name = False; continue
            if want_name and ln.strip(): secname = ln.strip(); want_name = False; continue
            m = QRE.match(ln)
            if m and int(m.group(2)) == (cur['n'] + 1 if cur else 1) :
                # a stray piece of the question's maths can land before the "Q. N" label: keep it with the question
                cur = {'n': int(m.group(2)), 'page': pn, 'section': sec, 'section_name': secname, 'secmarks': secmarks, 'lines': [m.group(3)] + ([m.group(1).strip()] if m.group(1).strip() else [])}; qs.append(cur); continue
            if cur is not None:
                if SOL.match(ln): cur['done'] = True
                cur['lines'].append(ln)
    out = []
    for q in qs:
        q.pop('done', None); secm = q.pop('secmarks'); lines = q.pop('lines'); cut = next((k for k, l in enumerate(lines) if SOL.match(l)), None)
        # the marks / year line sits just above the solution marker
        head = lines[:cut] if cut is not None else lines; tail = lines[cut:] if cut is not None else []
        while head and not head[-1].strip(): head.pop()
        meta_i = next((k for k in range(len(head) - 1, -1, -1) if MARK.search(head[k]) or YEAR.search(head[k])), None)
        meta = ' '.join(l.strip() for l in head[meta_i:]) if meta_i is not None and meta_i >= len(head) - 6 else ''
        qtext = head[:meta_i] if meta and meta_i is not None else head
        mm = MARK.search(meta); ym = YEAR.search(meta); also = re.search(r'Also:\s*([0-9, Comptt.]+)', meta)
        squash = lambda ls: re.sub(r'\n{3,}', '\n\n', '\n'.join(ls)).strip('\n')
        q.update(id=f"{item['slug']}-ch{item['ch']:02d}-q{q['n']:03d}", marks=int(mm.group(1)) if mm else secm, year=ym.group(1) if ym else None,
                 set=(ym.group(2) or '').strip() if ym else '', also=also.group(1).strip(' ,') if also else '', question=squash(qtext), solution=squash(tail), meta=meta.strip())
        out.append(q)
    return out

def main():
    idx = json.load(open(os.path.join(ROOT, 'index.json'))); want = set(sys.argv[1:])
    for it in idx:
        if want and it['slug'] not in want: continue
        qs = chapter(it)
        json.dump({'subject': it['subject'], 'ch': it['ch'], 'chapter': it['chapter'], 'source': f"https://drive.google.com/file/d/{it['file_id']}/view", 'questions': qs},
                  open(os.path.join(ROOT, 'parsed', f"{it['slug']}-ch{it['ch']:02d}.json"), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
        nosol = sum(1 for q in qs if not q['solution']); nomark = sum(1 for q in qs if q['marks'] is None); noyear = sum(1 for q in qs if not q['year'])
        flag = '' if len(qs) == it.get('stated_total') else '  <-- COUNT DIFFERS'
        print(flush=True, end=''); print(f"{it['slug']}-ch{it['ch']:02d}  stated {it.get('stated_total')}  parsed {len(qs)}  no-solution {nosol}  no-marks {nomark}  no-year {noyear}{flag}")

main()
