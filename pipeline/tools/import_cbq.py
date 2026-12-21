#!/usr/bin/env python3
"""Import the teachers' chapter-wise CBQ bank (Word files, one folder per subject) into data/sme-cbq/chapters/.

usage:
  python3 pipeline/tools/import_cbq.py "<folder with the subject folders>"     import everything (safe to run again)
  python3 pipeline/tools/import_cbq.py "<folder>" --only biology,maths          only these subjects
  python3 pipeline/tools/import_cbq.py --index                                  rebuild INDEX.md and index.json from what is already imported

For every subject it writes  data/sme-cbq/chapters/<subject>/
  source/<file>                  the teachers' file, copied byte for byte (Word files and the CBSE reference PDFs)
  chNN-<chapter>.md              the chapter to read: every question, its options, marks, source and answer, as the teachers wrote them
  chNN-<chapter>.json            the same questions as data (id, number, type, marks, text, options, parts, answer, images, parse)
  images/chNN-<chapter>/         the pictures of that chapter, taken out of the Word file
and  data/sme-cbq/chapters/INDEX.md + index.json   (what is there, subject by subject).

The teachers' wording is never changed. Where the reader is not sure it split a question correctly, the question keeps its
full text and gets "parse": "check" with the reason in "parse_notes".

Four layouts are understood (found in the files of December 2026):
  table     a table with one row per question (Accountancy, Business Studies, Economics, Biology, Chemistry, Geography, Political Science)
  history   "Question N", a small Type / Marks / Source table, the question, then "Answer:" (History)
  maths     "CBQ-001 [TYPE]", the question with formulas, then a source line "… | Marks: 1 Mark" (Maths; no answers in the files)
  physics   "Q7. (source) [Section A | 1 Mark | Application]", the question, then "Concept Used: …" (Physics; no answers in the files)
Standard library only."""
import os, re, sys, json, shutil, zipfile, collections
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'data', 'sme-cbq', 'chapters')

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
V = '{urn:schemas-microsoft-com:vml}'

# folder name (lower case, trimmed) -> subject name, folder in data/ and subjects/, code used in question ids
SUBJECTS = {'accountancy': ('Accountancy', 'accountancy', 'acc'), 'business': ('Business Studies', 'business-studies', 'bst'),
            'business studies': ('Business Studies', 'business-studies', 'bst'), 'biology': ('Biology', 'biology', 'bio'),
            'chemistry': ('Chemistry', 'chemistry', 'chem'), 'economics': ('Economics', 'economics', 'eco'),
            'geography': ('Geography', 'geography', 'geo'), 'history': ('History', 'history', 'hist'), 'maths': ('Maths', 'maths', 'math'),
            'mathematics': ('Maths', 'maths', 'math'), 'physics': ('Physics', 'physics', 'phy'),
            'political science': ('Political Science', 'political-science', 'pol')}

# private marks inside the text while reading; turned into markdown or plain notation when writing
SUB0, SUB1, SUP0, SUP1, IMG0, IMG1 = '\ue000', '\ue001', '\ue002', '\ue003', '\ue004', '\ue005'


# ---------------------------------------------------------------- formulas (Word's OMML) to LaTeX

ACCENT = {'\u20d7': 'vec', '\u2192': 'vec', '\u0302': 'hat', '^': 'hat', '\u0304': 'bar', '\u00af': 'bar', '\u0305': 'bar', '\u0307': 'dot',
          '\u0308': 'ddot', '\u0303': 'tilde', '~': 'tilde', '\u20d6': 'overleftarrow'}
NARY = {'\u222b': r'\int', '\u2211': r'\sum', '\u220f': r'\prod', '\u222c': r'\iint', '\u222e': r'\oint', '\u22c3': r'\bigcup', '\u22c2': r'\bigcap'}
FUNCS = {'sin', 'cos', 'tan', 'cot', 'sec', 'cosec', 'csc', 'log', 'ln', 'lim', 'max', 'min', 'det', 'exp'}

def _val(el, tag, default=None):
    """m:val of a property such as <m:begChr m:val="["/> inside the element's *Pr child."""
    for pr in el:
        if pr.tag.endswith('Pr'):
            c = pr.find(M + tag)
            if c is not None: return c.get(M + 'val', '')
    return default

def _kids(el, tag):
    c = el.find(M + tag)
    return omml(c) if c is not None else ''

def _delim(ch, left):
    if ch == '': return r'\left.' if left else r'\right.'
    ch = {'{': r'\{', '}': r'\}', '\u2016': r'\|', '\u230a': r'\lfloor', '\u230b': r'\rfloor', '\u2308': r'\lceil', '\u2309': r'\rceil',
          '\u27e8': r'\langle', '\u27e9': r'\rangle'}.get(ch, ch)
    return (r'\left' if left else r'\right') + ch

def omml(el):
    """One OMML element (or a run of them) as LaTeX. Unknown structures fall back to their contents in order."""
    t = el.tag
    if t == M + 'r':
        s = ''.join(x.text or '' for x in el.iter(M + 't'))
        rpr = el.find(M + 'rPr')
        if rpr is not None and rpr.find(M + 'nor') is not None and re.search(r'[A-Za-z]{2}', s): return r'\text{' + s + '}'
        return s
    if t == W + 'r': return ''.join(x.text or '' for x in el.iter(W + 't'))
    if t == M + 'f':
        num, den = _kids(el, 'num'), _kids(el, 'den')
        return f'{num}/{den}' if _val(el, 'type') == 'lin' else r'\frac{' + num + '}{' + den + '}'
    if t == M + 'sSup': return '{' + _kids(el, 'e') + '}^{' + _kids(el, 'sup') + '}'
    if t == M + 'sSub': return '{' + _kids(el, 'e') + '}_{' + _kids(el, 'sub') + '}'
    if t == M + 'sSubSup': return '{' + _kids(el, 'e') + '}_{' + _kids(el, 'sub') + '}^{' + _kids(el, 'sup') + '}'
    if t == M + 'sPre': return '{}_{' + _kids(el, 'sub') + '}^{' + _kids(el, 'sup') + '}{' + _kids(el, 'e') + '}'
    if t == M + 'rad':
        deg = _kids(el, 'deg')
        return (r'\sqrt[' + deg + ']{' if deg and _val(el, 'degHide') not in ('1', 'on', 'true') else r'\sqrt{') + _kids(el, 'e') + '}'
    if t == M + 'd':
        beg, end, sep = _val(el, 'begChr', '('), _val(el, 'endChr', ')'), _val(el, 'sepChr', '|')
        inner = (' ' + sep + ' ').join(omml(e) for e in el.findall(M + 'e'))
        return _delim(beg, True) + ' ' + inner + ' ' + _delim(end, False)
    if t == M + 'm':
        rows = [' & '.join(omml(e) for e in mr.findall(M + 'e')) for mr in el.findall(M + 'mr')]
        return r'\begin{matrix} ' + r' \\ '.join(rows) + r' \end{matrix}'
    if t == M + 'eqArr':
        return r'\begin{aligned} ' + r' \\ '.join(omml(e) for e in el.findall(M + 'e')) + r' \end{aligned}'
    if t == M + 'nary':
        ch = _val(el, 'chr', '\u222b'); op = NARY.get(ch, ch); sub, sup = _kids(el, 'sub'), _kids(el, 'sup')
        return op + ('_{' + sub + '}' if sub else '') + ('^{' + sup + '}' if sup else '') + ' ' + _kids(el, 'e')
    if t == M + 'func':
        name = _kids(el, 'fName'); bare = name.strip()
        return ('\\' + bare if bare in FUNCS - {'cosec'} else (r'\operatorname{cosec}' if bare == 'cosec' else name)) + ' ' + _kids(el, 'e')
    if t == M + 'limLow':
        base = _kids(el, 'e'); bare = base.strip()
        return ('\\' + bare if bare in FUNCS else base) + '_{' + _kids(el, 'lim') + '}'
    if t == M + 'limUpp': return r'\overset{' + _kids(el, 'lim') + '}{' + _kids(el, 'e') + '}'
    if t == M + 'acc':
        ch = _val(el, 'chr', '\u0302')
        return '\\' + ACCENT.get(ch, 'hat') + '{' + _kids(el, 'e') + '}'
    if t == M + 'bar': return (r'\underline{' if _val(el, 'pos') == 'bot' else r'\overline{') + _kids(el, 'e') + '}'
    if t == M + 'groupChr':
        ch = _val(el, 'chr', '\u23df')
        return (r'\overbrace{' if ch == '\u23de' else r'\underbrace{' if ch == '\u23df' else '{') + _kids(el, 'e') + '}'
    if t == M + 'borderBox': return r'\boxed{' + _kids(el, 'e') + '}'
    if t.endswith('Pr'): return ''
    return ''.join(omml(c) for c in el)

def latex(el):
    s = re.sub(r'\s+', ' ', omml(el)).strip()
    s = re.sub(r'\{([A-Za-z0-9])\}(?=[\^_])', r'\1', s)          # {x}^{2} -> x^{2}
    return '$' + s + '$' if s else ''


# ---------------------------------------------------------------- reading a Word file

class Doc:
    """A .docx read into blocks: ('p', style, text, listed) and ('t', rows) where a row is a list of cells and a cell is a list of blocks."""
    def __init__(self, path):
        self.path = path; self.z = zipfile.ZipFile(path); self.rels = {}
        try:
            for r in ET.fromstring(self.z.read('word/_rels/document.xml.rels')):
                self.rels[r.get('Id')] = r.get('Target', '')
        except KeyError: pass
        body = ET.fromstring(self.z.read('word/document.xml')).find(W + 'body')
        self.blocks = self._blocks(body)

    def media(self, name):
        try: return self.z.read('word/' + name.lstrip('/'))
        except KeyError: return None

    def _img(self, rid):
        t = self.rels.get(rid, '')
        return IMG0 + t + IMG1 if t.startswith('media/') else ''

    def _run(self, r):
        out = []; va = None
        rpr = r.find(W + 'rPr')
        if rpr is not None and rpr.find(W + 'vertAlign') is not None: va = rpr.find(W + 'vertAlign').get(W + 'val')
        for c in r:
            t = c.tag
            if t == W + 't': out.append(c.text or '')
            elif t == W + 'tab': out.append('\t')
            elif t in (W + 'br', W + 'cr'): out.append('\n')
            elif t == W + 'noBreakHyphen': out.append('-')
            elif t == W + 'drawing':
                for b in c.iter(A + 'blip'): out.append(self._img(b.get(R + 'embed')))
            elif t in (W + 'pict', W + 'object'):
                for b in c.iter(V + 'imagedata'): out.append(self._img(b.get(R + 'id')))        # a <w:pict> without a picture is a ruled line: nothing to keep
        s = ''.join(out)
        if va == 'superscript' and s.strip(): return SUP0 + s + SUP1
        if va == 'subscript' and s.strip(): return SUB0 + s + SUB1
        return s

    def _inline(self, el):
        out = []
        for c in el:
            t = c.tag
            if t == W + 'r': out.append(self._run(c))
            elif t in (M + 'oMath', M + 'oMathPara'): out.append(latex(c))
            elif t in (W + 'pPr', W + 'rPr', W + 'bookmarkStart', W + 'bookmarkEnd', W + 'proofErr'): pass
            elif t == W + 'del': pass
            else: out.append(self._inline(c))                                                     # hyperlink, ins, smartTag, sdt…
        s = ''.join(out)
        return s.replace(SUP1 + SUP0, '').replace(SUB1 + SUB0, '')

    def _para(self, p):
        ppr = p.find(W + 'pPr'); style = ''; listed = False
        if ppr is not None:
            s = ppr.find(W + 'pStyle'); style = s.get(W + 'val', '') if s is not None else ''
            listed = ppr.find(W + 'numPr') is not None
        return ('p', style, self._inline(p), listed)

    def _blocks(self, parent):
        out = []
        for el in parent:
            if el.tag == W + 'p': out.append(self._para(el))
            elif el.tag == W + 'tbl':
                rows = []
                for tr in el.findall(W + 'tr'):
                    cells = []
                    for tc in tr.findall(W + 'tc'):
                        tcpr = tc.find(W + 'tcPr'); vm = tcpr.find(W + 'vMerge') if tcpr is not None else None
                        cells.append([] if (vm is not None and vm.get(W + 'val') != 'restart') else self._blocks(tc))
                    rows.append(cells)
                out.append(('t', rows))
            elif el.tag == W + 'sdt':
                c = el.find(W + 'sdtContent')
                if c is not None: out.extend(self._blocks(c))
        return out


def cell_text(blocks):
    """The text of a table cell (or of any list of blocks): paragraphs on their own lines, an inner table as a markdown table."""
    out = []
    for b in blocks:
        if b[0] == 'p':
            t = b[2].rstrip()
            out.append(('- ' + t.lstrip()) if b[3] and t.strip() else t)
        else: out.append(md_table(b[1]))
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip('\n')

def md_table(rows):
    """A (small, inner) table as markdown; a table of one cell is a quoted box (a source passage)."""
    grid = [[cell_text(c).replace('\n', ' / ').replace('|', '\\|') for c in r] for r in rows]
    if not grid: return ''
    if len(grid) == 1 and len(grid[0]) == 1:
        return '\n'.join('> ' + ln for ln in cell_text(rows[0][0]).split('\n'))
    n = max(len(r) for r in grid)
    grid = [r + [''] * (n - len(r)) for r in grid]
    return '\n'.join(['| ' + ' | '.join(grid[0]) + ' |', '|' + ' --- |' * n] + ['| ' + ' | '.join(r) + ' |' for r in grid[1:]])


# ---------------------------------------------------------------- small helpers

def slugify(s, n=56):
    s = re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', ' and ').replace("'", '')).strip('-')
    return s[:n].rstrip('-') or 'chapter'

def clean(s): return re.sub(r'[ \t]+', ' ', s.replace('\u00a0', ' ')).strip()

HEAD = {'Title': 1, 'Heading1': 1, 'Heading2': 2, 'Heading3': 3, 'Heading4': 4}
CHAP = re.compile(r'^\s*Chapter\s+(\d+)\s*[:.\-\u2013]\s*(.+?)\s*$', re.I)

def marks_of(text):
    """(number or None, the cell as written). '3+2=5' -> 5, '2 (1+1)' -> 2, '1 Mark' -> 1, 'Not given' / '1 each' -> None."""
    s = clean(text)
    if not s or re.search(r'each|not given', s, re.I): return None, s
    t = s.split('=')[-1] if '=' in s else s
    m = re.match(r'\s*(\d+)\s*(\u00bd)?', t)
    if not m: return None, s
    v = int(m.group(1)) + (.5 if m.group(2) else 0)
    return (int(v) if v == int(v) else v), s

OPT = re.compile(r'(?:^|(?<=[\n\t])|(?<=\s\s))[ \t]*(\(?)([A-Da-d])([.)])[ \t]+')

def options_of(text):
    """Options (A) to (D) found in a question's text, in order, each as written. [] when the letters are not a clean A, B, C(, D) run."""
    hits = [m for m in OPT.finditer(text) if not (m.group(1) == '' and m.group(3) == ')' and False)]
    best = []
    for i, m in enumerate(hits):
        if m.group(2).lower() != 'a': continue
        run = [m]
        for n in hits[i + 1:]:
            if n.group(2).lower() == 'abcd'[len(run)] if len(run) < 4 else False: run.append(n)
            elif len(run) >= 4: break
        if len(run) >= 3 and len(run) > len(best): best = run
    out = []
    for k, m in enumerate(best):
        end = best[k + 1].start() if k + 1 < len(best) else len(text)
        seg = text[m.start():end]
        if k + 1 == len(best): seg = seg.split('\n')[0] if '\n' in seg.strip('\n') and not seg.strip().count('\n') == 0 else seg
        out.append(clean(seg.replace('\n', ' ')))
    return out

PART = re.compile(r'(?m)^[ \t]*(\((?:[ivx]{1,4}|[IVX]{1,4}|[a-e]|[A-E]|\d{1,3}(?:\.\d)?)\)|(?:[ivx]{1,4}|[a-e]|\d{1,2})[.)])[ \t]+\S')

def parts_of(text):
    """Sub-parts at the start of lines: (i) (ii), (a) (b), 1. 2., (113.1)… Returned as the lines themselves."""
    lines = [clean(ln) for ln in text.split('\n') if PART.match(ln)]
    return lines if len(lines) >= 2 else []

def images_in(*texts):
    seen = []
    for t in texts:
        for m in re.finditer(IMG0 + '(.*?)' + IMG1, t or ''):
            if m.group(1) not in seen: seen.append(m.group(1))
    return seen

def is_mcq(q):
    t = (q.get('type') or '') + ' ' + (q.get('group') or '')
    return bool(re.search(r'\bMCQ\b|multiple[- ]choice|assertion|A-R\b|\bAR\b', t, re.I))

def finish(q):
    """Options / parts from the text, the list of pictures, and the parse verdict."""
    text = q.get('text', '')
    opts = options_of(text)
    q['options'] = opts if (opts and (is_mcq(q) or q.get('marks') == 1)) else []
    letters = re.compile(r'^\(?[A-Da-d][.)]\s')                                         # with options found, lettered lines are the options, not sub-parts
    q['parts'] = [p for p in parts_of(text) if not (q['options'] and letters.match(p))]
    if len(q['parts']) < 2: q['parts'] = []
    q['images'] = images_in(text, q.get('answer', ''), q.get('picture', ''))
    notes = q.setdefault('parse_notes', [])
    if not clean(re.sub(IMG0 + '.*?' + IMG1, '', text)) and not q['images']: notes.append('question text is empty')
    if q.get('marks') is None and not q.get('marks_text'): notes.append('marks are not given in the file')
    ar = bool(re.search(r'assertion', text, re.I) and re.search(r'reason', text, re.I))      # Assertion and Reason: the four standard options are often not printed
    if is_mcq(q) and not q['options'] and not q['images'] and not q.get('summary') and '$' not in text and not ar:
        notes.append('labelled as a choose-one question but options (A) to (D) were not found in the text')
    if re.search(r'\[(?:Figure|Structure|Graph|Diagram)[^\]]*(?:original|PDF)[^\]]*\]', text + ' ' + q.get('answer', ''), re.I):
        q['figure_missing'] = True; notes.append('note: the file only names a figure here ("see PDF page …"); the picture itself is not in the file')
    q['parse'] = 'check' if [n for n in notes if not n.startswith('note:')] else 'ok'
    return q


# ---------------------------------------------------------------- the four layouts

def col_key(h):
    h = clean(h).lower().rstrip(':')
    if h in ('no.', 'no', 'q. no.', 'q.no.', 's. no.', 'sr. no.'): return 'no'
    if h in ('subtopic', 'sub-topic', 'sub topic', 'topic'): return 'subtopic'
    if h in ('source', 'question source'): return 'source'
    if h in ('type', 'question type'): return 'type'
    if h in ('picture', 'map', 'figure', 'image'): return 'picture'
    if h == 'marks': return 'marks'
    if h.startswith('question'): return 'question'
    if h.startswith('answer') or h.startswith('solution'): return 'answer'
    if h.startswith('why competency'): return 'why'
    return None

def parse_table_layout(doc):
    """Chapters -> questions, for files where a table holds one question per row. One file may hold several chapters (Chemistry)."""
    chapters = []; cur = None; path = []; first_heading = None; pending = None        # pending: an "…: answer details" block being read
    def chapter(n, name):
        nonlocal cur, path
        cur = {'n': n, 'name': name, 'notes': [], 'questions': [], 'front': [], 'summary': False, 'answer_label': ''}
        chapters.append(cur); path = []
    def ensure():
        if cur is None: chapter(None, '')
    for b in doc.blocks:
        if b[0] == 'p':
            _, style, text, listed = b; t = clean(text)
            if not t: continue
            m = CHAP.match(t)
            if style in HEAD or (m and len(t) < 120 and style != 'Intro'):
                pending = None
                if m:
                    if cur is not None and cur['n'] is None and not cur['questions']:       # text before the first chapter heading belongs to it
                        cur['n'], cur['name'] = int(m.group(1)), clean(m.group(2)); path = []
                    elif cur is not None and cur['n'] == int(m.group(1)): pass
                    else: chapter(int(m.group(1)), clean(m.group(2)))
                    continue
                if first_heading is None: first_heading = t
                ensure(); lvl = HEAD.get(style, 2)
                path = [h for h in path if h[0] < lvl] + [(lvl, t)]
                continue
            ensure()
            m = re.match(r'^(.*?):\s*answer details\s*$', t, re.I)
            if m: pending = {'label': clean(m.group(1)), 'lines': []}; cur.setdefault('details', []).append(pending); continue
            if pending is not None and (t.startswith('\u2022') or listed or t.startswith('-')):
                pending['lines'].append(t); continue
            pending = None
            (cur['notes'] if cur['questions'] else cur['front']).append(t)
        else:
            rows = b[1]; ensure(); pending = None
            if not rows: continue
            head = [clean(cell_text(c)) for c in rows[0]]; keys = [col_key(h) for h in head]
            if 'question' not in keys:
                (cur['notes'] if cur['questions'] else cur['front']).append(md_table(rows)); continue
            qi = keys.index('question')
            if 'summary' in head[qi].lower(): cur['summary'] = True
            if 'answer' in keys: cur['answer_label'] = head[keys.index('answer')]
            group = ''
            topic = ' \u203a '.join(h[1] for h in path if h[1] != first_heading)
            for r in rows[1:]:
                cells = [cell_text(c) for c in r]
                filled = [c for c in cells if clean(c)]
                if not filled: continue
                if len(r) < len(head) and len(filled) == 1 or (len(filled) == 1 and len(r) == len(head) and not clean(cells[qi])):
                    group = clean(filled[0]); continue                                     # a label row: "Multiple choice questions (1 mark each)"
                q = {'topic': topic, 'group': group, 'summary': cur['summary'], 'parse_notes': []}
                if len(r) != len(head): q['parse_notes'].append(f'row has {len(r)} cells, the table header has {len(head)}')
                extra = {}
                for k, h, c in zip(keys, head, cells):
                    if k == 'question': q['text'] = c
                    elif k == 'answer': q['answer'] = c; q['answer_label'] = h
                    elif k == 'marks': q['marks'], q['marks_text'] = marks_of(c)
                    elif k == 'no': q['number_in_file'] = clean(c)
                    elif k == 'why': q['why_competency'] = c
                    elif k == 'picture': q['picture'] = c
                    elif k: q[k] = clean(c.replace('\n', ' / ')) if k in ('source', 'type', 'subtopic') else c
                    elif clean(c): extra[h] = c
                if extra: q['extra'] = extra
                q.setdefault('text', ''); q.setdefault('answer', '')
                if q.get('picture'): q['text'] = q['text'] + '\n' + q['picture']
                m = re.match(r'^\s*Q\.?\s*(\d+)[.)]\s', q['text'])
                if not q.get('number_in_file') and m: q['number_in_file'] = m.group(1)
                cur['questions'].append(q)
    for c in chapters:                                                                      # attach "answer details" to the question of that source
        for d in c.get('details', []):
            hit = [q for q in c['questions'] if q.get('source', '') == d['label']] or [q for q in c['questions'] if q.get('source', '').startswith(d['label'])]
            if hit:
                for q in hit: q['answer_details'] = d['lines']
            else: c['notes'].append(d['label'] + ': answer details\n' + '\n'.join(d['lines']))
        c.pop('details', None)
    return [c for c in chapters if c['questions'] or c['notes'] or c['front']]

def parse_history(doc):
    c = {'n': None, 'name': '', 'notes': [], 'front': [], 'questions': [], 'summary': False, 'answer_label': 'Answer'}
    q = None; topic = ''; where = None
    def close():
        nonlocal q
        if q is not None:
            q['text'] = re.sub(r'\n{3,}', '\n\n', '\n'.join(q.pop('_q'))).strip('\n'); q['answer'] = re.sub(r'\n{3,}', '\n\n', '\n'.join(q.pop('_a'))).strip('\n')
            if not q.get('_meta'): q['parse_notes'].append('the Type / Marks / Source table is missing')
            q.pop('_meta', None); c['questions'].append(q)
        q = None
    for b in doc.blocks:
        if b[0] == 'p':
            _, style, text, listed = b; t = clean(text)
            m = re.match(r'^Question\s+(\d+)\s*$', t)
            if m:
                close(); q = {'number_in_file': m.group(1), 'topic': topic, 'group': '', 'summary': False, 'parse_notes': [], '_q': [], '_a': []}; where = 'q'; continue
            if style in HEAD:
                close(); where = None; topic = re.sub(r'^\d+\.\s*', '', t) if t else topic; continue
            if q is None:
                if t: c['front'].append(t)
                continue
            m = re.match(r'^Answer\s*:\s*(.*)$', t)
            if m and where == 'q':
                where = 'a'; q['answer_label'] = 'Answer ' + m.group(1).strip() if m.group(1).strip() else 'Answer'; continue
            (q['_q'] if where == 'q' else q['_a']).append(text.rstrip())
        else:
            rows = b[1]
            first = clean(cell_text(rows[0][0])) if rows and rows[0] else ''
            if q is not None and where == 'q' and not q.get('_meta') and first == 'Type' and all(len(r) == 2 for r in rows):
                q['_meta'] = True
                for r in rows:
                    k, v = clean(cell_text(r[0])).lower(), clean(cell_text(r[1]))
                    if k == 'type': q['type'] = v
                    elif k == 'marks': q['marks'], q['marks_text'] = marks_of(v)
                    elif k == 'source': q['source'] = v
                    elif k.startswith('sub-topic') or k.startswith('subtopic'): q['subtopic'] = v
                    else: q.setdefault('extra', {})[k] = v
                continue
            if q is None: c['front'].append(md_table(rows)); continue
            (q['_q'] if where == 'q' else q['_a']).append(md_table(rows))
    close()
    return [c]

def parse_maths(doc):
    c = {'n': None, 'name': '', 'notes': [], 'front': [], 'questions': [], 'summary': False, 'answer_label': ''}
    q = None; topic = ''; where = None
    def close():
        nonlocal q
        if q is not None:
            q['text'] = re.sub(r'\n{3,}', '\n\n', '\n'.join(q.pop('_q'))).strip('\n'); after = '\n'.join(q.pop('_a')).strip('\n')
            q['answer'] = after
            if not q.get('source'): q['parse_notes'].append('the source line (… | Marks: N) is missing')
            c['questions'].append(q)
        q = None
    for b in doc.blocks:
        if b[0] == 'p':
            _, style, text, listed = b; t = clean(text)
            m = re.match(r'^CBQ-(\d+)\s*\[(.*)\]\s*$', t)
            if style == 'QuestionLabel' or m:
                close(); q = {'number_in_file': (m.group(1) if m else t), 'type': clean(m.group(2)).title() if m else '', 'label': t, 'topic': topic, 'group': '', 'summary': False,
                              'parse_notes': [], '_q': [], '_a': []}; where = 'q'; continue
            mc = CHAP.match(t)
            if style in ('Title', 'Subtitle') or (mc and q is None):
                if mc: c['n'], c['name'] = int(mc.group(1)), clean(mc.group(2))
                elif t: c['front'].append(t)
                continue
            if style in HEAD:
                close(); where = None; topic = re.sub(r'^Topic\s*\d*\s*:\s*', '', t); continue
            if q is None:
                if t: c['front'].append(t)
                continue
            if style == 'SourceLine' or (where == 'q' and re.search(r'\|\s*Marks\s*:', t)):
                m = re.match(r'^(.*?)\s*\|\s*Marks\s*:\s*(.*)$', t)
                q['source'] = clean(m.group(1)) if m else t
                q['marks'], q['marks_text'] = marks_of(m.group(2)) if m else (None, '')
                where = 'a'; continue
            if not t and where == 'a': continue
            (q['_q'] if where == 'q' else q['_a']).append(text.rstrip())
        else:
            if q is None: c['front'].append(md_table(b[1])); continue
            (q['_q'] if where == 'q' else q['_a']).append(md_table(b[1]))
    close()
    return [c]

PHYQ = re.compile(r'^Q\.?\s*(\d+)\.\s+\((.*)\)\s+\[(.*)\]\s*$')

def parse_physics(doc):
    chapters = []; cur = None; q = None; topic = ''; front = []
    def close():
        nonlocal q
        if q is not None:
            q['text'] = re.sub(r'\n{3,}', '\n\n', '\n'.join(q.pop('_q'))).strip('\n'); q['answer'] = ''
            if not q.get('concept'): q['parse_notes'].append('note: no "Concept Used" line')
            cur['questions'].append(q)
        q = None
    for b in doc.blocks:
        if b[0] == 'p':
            _, style, text, listed = b; t = clean(text)
            m = CHAP.match(t)
            if m and style in HEAD:
                close(); cur = {'n': int(m.group(1)), 'name': clean(m.group(2)), 'notes': [], 'front': [], 'questions': [], 'summary': False, 'answer_label': ''}
                chapters.append(cur); topic = ''; continue
            if style in HEAD:
                close(); topic = re.sub(r'^Topic\s*:\s*', '', t); continue
            if cur is None:
                if t: front.append(t)
                continue
            m = PHYQ.match(t)
            if m:
                close(); bits = [clean(x) for x in m.group(3).split('|')]
                q = {'number_in_file': m.group(1), 'source': clean(m.group(2)), 'topic': topic, 'group': '', 'summary': False, 'parse_notes': [], '_q': [],
                     'section': bits[0] if bits else '', 'type': bits[2] if len(bits) > 2 else ''}
                q['marks'], q['marks_text'] = marks_of(bits[1]) if len(bits) > 1 else (None, '')
                continue
            if q is None:
                if t: cur['notes'].append(t)
                continue
            m = re.match(r'^Concept Used\s*:\s*(.*)$', t)
            if m: q['concept'] = clean(m.group(1)); q['subtopic'] = q['concept']; continue
            q['_q'].append(text.rstrip())
        else:
            if cur is None: front.append(md_table(b[1])); continue
            if q is None: cur['notes'].append(md_table(b[1])); continue
            q['_q'].append(md_table(b[1]))
    close()
    if chapters: chapters[0]['front'] = front
    return chapters

def layout_of(doc):
    styles = collections.Counter(b[1] for b in doc.blocks if b[0] == 'p'); texts = [clean(b[2]) for b in doc.blocks if b[0] == 'p']
    if styles.get('QuestionLabel') or sum(1 for t in texts if re.match(r'^CBQ-\d+\s*\[', t)) > 2: return 'maths'
    if sum(1 for t in texts if PHYQ.match(t)) > 5: return 'physics'
    if sum(1 for t in texts if re.match(r'^Question\s+\d+$', t)) > 2: return 'history'
    return 'table'

PARSERS = {'table': parse_table_layout, 'history': parse_history, 'maths': parse_maths, 'physics': parse_physics}


# ---------------------------------------------------------------- writing

def name_from_file(fn):
    """(chapter number, chapter name) read from a file name such as 'Ch 04 - Planning - CBQ.docx' or 'CHAPTER_3_Kinship, Caste and Class.docx'."""
    base = os.path.splitext(os.path.basename(fn))[0]
    m = re.search(r'(?i)(?:chapter|ch)[ _.\-]*0*(\d+)[ _.\-]*(.*)$', base)
    if not m: return None, ''
    name = m.group(2).replace('_', ' ')
    name = re.sub(r'(?i)[ \-]*(?:all competency based questions|cbq bank|cbq)\s*$', '', name).strip(' -')
    return int(m.group(1)), clean(name)

def plain(s, images_dir):
    """Text for the JSON: sub and superscripts as _{…} and ^{…}, a picture as ![figure](path)."""
    s = s.replace(SUB0, '_{').replace(SUB1, '}').replace(SUP0, '^{').replace(SUP1, '}')
    return re.sub(IMG0 + '(.*?)' + IMG1, lambda m: f'![figure]({images_dir}/{os.path.basename(m.group(1))})', s)

def mdtext(s, images_dir):
    """Text for the markdown file: line breaks kept, sub and superscripts shown, pictures linked."""
    out = []; in_table = False
    for ln in s.split('\n'):
        if ln.startswith('|'):
            if not in_table: out.append('')                                               # a markdown table needs an empty line before and after it
            in_table = True; out.append(ln); continue
        if in_table: out.append(''); in_table = False
        esc = re.sub(r'(\$[^$]*\$)|([*_#<])', lambda m: m.group(1) or '\\' + m.group(2), ln)
        if esc.startswith('> '): out.append(esc.replace('\t', ' ').rstrip() + '  '); continue
        out.append(esc.replace('\t', ' \u2003').rstrip() + '  ')
    if in_table: out.append('')
    s = '\n'.join(out)
    s = s.replace(SUB0, '<sub>').replace(SUB1, '</sub>').replace(SUP0, '<sup>').replace(SUP1, '</sup>')
    return re.sub(IMG0 + '(.*?)' + IMG1, lambda m: f'\n\n![figure]({images_dir}/{os.path.basename(m.group(1))})\n\n', s)

TEXT_FIELDS = ('text', 'answer', 'why_competency', 'picture')

def write_chapter(doc, subj, slug, code, ch, source_rel, layout, out_dir):
    n = ch['n']; nn = f'{n:02d}' if n is not None else '00'
    base = f'ch{nn}-{slugify(ch["name"])}' if ch['name'] else f'ch{nn}'
    img_rel = f'images/{base}'; used = []
    qs = []; seen = collections.Counter()
    nums = [q.get('number_in_file') for q in ch['questions']]
    own = all(x and re.fullmatch(r'\d+', x) for x in nums) and len(set(nums)) == len(nums)        # the file numbers its questions, with no repeats
    for i, q in enumerate(ch['questions'], 1):
        finish(q)
        num = int(q['number_in_file']) if own else i
        q['id'] = f'{code}-ch{nn}-q{num:03d}'; seen[q['id']] += 1
        if q.get('number_in_file') and not own: q['parse_notes'].append('note: numbered by position; the number in the file is not usable as an id')
        for im in q['images']:
            if im not in used: used.append(im)
        rec = collections.OrderedDict()
        rec['id'] = q['id']; rec['subject'] = subj; rec['chapter_n'] = n; rec['chapter'] = ch['name']; rec['number'] = num
        if q.get('number_in_file'): rec['number_in_file'] = q['number_in_file']
        for k in ('label', 'topic', 'group', 'subtopic', 'concept', 'section', 'type'):
            if q.get(k): rec[k] = q[k]
        rec['marks'] = q.get('marks'); rec['marks_text'] = q.get('marks_text', '')
        rec['source'] = q.get('source', '')
        if q.get('summary'): rec['question_is_summary'] = True
        rec['text'] = plain(q['text'], img_rel)
        rec['options'] = [plain(o, img_rel) for o in q['options']]
        rec['parts'] = [plain(p, img_rel) for p in q['parts']]
        rec['answer'] = plain(q.get('answer', ''), img_rel); rec['has_answer'] = bool(clean(q.get('answer', '')))
        if q.get('answer_label'): rec['answer_label'] = q['answer_label']
        if q.get('answer_details'): rec['answer_details'] = q['answer_details']
        if q.get('why_competency'): rec['why_competency'] = plain(q['why_competency'], img_rel)
        if q.get('extra'): rec['extra'] = q['extra']
        rec['images'] = [f'{img_rel}/{os.path.basename(im)}' for im in q['images']]
        if q.get('figure_missing'): rec['figure_missing'] = True
        rec['parse'] = q['parse']
        if q['parse_notes']: rec['parse_notes'] = q['parse_notes']
        qs.append((q, rec))
    for q, rec in qs:
        if seen[rec['id']] > 1: rec['parse'] = 'check'; rec.setdefault('parse_notes', []).append('this id is used twice in the chapter')
    # pictures
    if used:
        os.makedirs(os.path.join(out_dir, img_rel), exist_ok=True)
        for im in used:
            data = doc.media(im)
            if data is not None:
                with open(os.path.join(out_dir, img_rel, os.path.basename(im)), 'wb') as f: f.write(data)
    recs = [r for _, r in qs]
    by_marks = collections.Counter(str(r['marks']) if r['marks'] is not None else (r['marks_text'] or 'not given') for r in recs)
    by_type = collections.Counter(re.split(r'\s+/\s+', r.get('type') or '(no type)')[0] for r in recs)
    info = collections.OrderedDict(subject=subj, slug=slug, **{'class': 12}, chapter_n=n, chapter=ch['name'], file=base + '.md', data=base + '.json',
                                   source_file=source_rel, layout=layout, questions=len(recs),
                                   question_is_summary=bool(ch.get('summary')), with_answer=sum(1 for r in recs if r['has_answer']),
                                   with_picture=sum(1 for r in recs if r['images']), figure_missing=sum(1 for r in recs if r.get('figure_missing')),
                                   to_check=sum(1 for r in recs if r['parse'] == 'check'),
                                   by_marks=dict(sorted(by_marks.items(), key=lambda kv: (not kv[0].replace('.', '').isdigit(), float(kv[0]) if kv[0].replace('.', '').isdigit() else 0, kv[0]))),
                                   by_type=dict(by_type.most_common()))
    with open(os.path.join(out_dir, base + '.json'), 'w', encoding='utf-8') as f:
        json.dump(collections.OrderedDict([(('question_count' if k == 'questions' else k), v) for k, v in info.items()] + [('notes', [plain(x, img_rel) for x in ch['front'] + ch['notes']]), ('questions', recs)]), f, ensure_ascii=False, indent=1)
    # the chapter to read
    L = [f'# {subj} · Chapter {n}: {ch["name"]}' if n is not None else f'# {subj}: {ch["name"] or "all chapters"}', '',
         f'Teachers\' CBQ bank. Source file: `{source_rel}`. {len(recs)} questions'
         + (f', {info["with_answer"]} with an answer' if info['with_answer'] != len(recs) else ', all with an answer')
         + (f', {info["to_check"]} to check by hand' if info['to_check'] else '') + '.', '']
    if ch.get('summary'): L += ['> In this file the teachers give a **summary** of each question, with the paper, set and question number. The full wording is in that paper.', '']
    if not info['with_answer']: L += ['> The teachers\' file has **no answers** for this chapter: questions only.', '']
    if ch['front']: L += ['## About this file', ''] + [mdtext(x, img_rel) + '\n' for x in ch['front']]
    last_topic = None; last_group = None
    for q, r in qs:
        if q.get('topic') != last_topic:
            last_topic = q.get('topic'); last_group = None
            if last_topic: L += [f'## {last_topic}', '']
        if q.get('group') != last_group:
            last_group = q.get('group')
            if last_group: L += [f'### {last_group}', '']
        mt = str(r['marks_text'] or (r['marks'] if r['marks'] is not None else ''))
        if mt and not re.search(r'mark|given|each', mt, re.I): mt += ' mark' if mt == '1' else ' marks'
        head = f'#### {r["id"]}' + (f' · {mt}' if mt else '') + (f' · {r["type"]}' if r.get('type') else '') + (' · CHECK' if r['parse'] == 'check' else '')
        L += [head, '']
        meta = [f'**Subtopic:** {r["subtopic"]}' if r.get('subtopic') else '', f'**Source:** {r["source"]}' if r.get('source') else '',
                f'**In the file:** {q.get("label") or "No. " + r["number_in_file"]}' if r.get('number_in_file') else '', f'**Section:** {r["section"]}' if r.get('section') else '']
        L += ['  \n'.join(m for m in meta if m), '']
        L += ['**Question' + (' (summary)' if r.get('question_is_summary') else '') + '**', '', mdtext(q['text'], img_rel), '']
        if r['has_answer']: L += [f'**{r.get("answer_label") or "Answer"}**', '', mdtext(q['answer'], img_rel), '']
        if r.get('answer_details'): L += ['**Answer details**', ''] + [mdtext(x, img_rel) for x in r['answer_details']] + ['']
        if r.get('why_competency'): L += ['**Why competency based:** ' + mdtext(q['why_competency'], img_rel).replace('  \n', ' / ').strip(), '']
        if r.get('parse_notes'): L += ['*Reader\'s note: ' + '; '.join(r['parse_notes']) + '*', '']
        L += ['---', '']
    if ch['notes']: L += ['## Notes at the end of the file', ''] + [mdtext(x, img_rel) + '\n' for x in ch['notes']]
    with open(os.path.join(out_dir, base + '.md'), 'w', encoding='utf-8') as f: f.write(re.sub(r'\n{3,}', '\n\n', '\n'.join(L)).rstrip() + '\n')
    return info

def import_subject(folder, subj, slug, code):
    out_dir = os.path.join(OUT, slug); src_dir = os.path.join(out_dir, 'source')
    os.makedirs(src_dir, exist_ok=True)
    for f in os.listdir(out_dir):                                                           # what an earlier run wrote (never the source files)
        if re.match(r'^ch\d\d.*\.(md|json)$', f) or f == 'subject.json': os.remove(os.path.join(out_dir, f))
    if os.path.isdir(os.path.join(out_dir, 'images')): shutil.rmtree(os.path.join(out_dir, 'images'))
    files = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(folder) for f in fs if not f.startswith(('.', '~$')))
    infos = []; others = []; problems = []
    def chno(p):
        n, _ = name_from_file(p); return (n if n is not None else 999, os.path.basename(p))
    for p in sorted(files, key=chno):
        fn = os.path.basename(p); shutil.copyfile(p, os.path.join(src_dir, fn)); rel = f'source/{fn}'
        if not fn.lower().endswith('.docx'):
            others.append({'file': rel, 'bytes': os.path.getsize(p), 'what': 'reference file from the teachers (not split into questions)'}); continue
        try:
            doc = Doc(p); layout = layout_of(doc); chapters = PARSERS[layout](doc)
        except Exception as e:
            problems.append(f'{fn}: could not be read ({type(e).__name__}: {e})'); continue
        fn_n, fn_name = name_from_file(fn)
        for ch in chapters:
            if ch['n'] is None: ch['n'] = fn_n
            if not ch['name']: ch['name'] = fn_name
            if not ch['questions']:
                problems.append(f'{fn}: no questions found' + (f' in chapter {ch["n"]}' if len(chapters) > 1 else '')); continue
            infos.append(write_chapter(doc, subj, slug, code, ch, rel, layout, out_dir))
    infos.sort(key=lambda i: (i['chapter_n'] if i['chapter_n'] is not None else 999))
    S = collections.OrderedDict(subject=subj, slug=slug, code=code, chapters=len(infos), questions=sum(i['questions'] for i in infos),
                                with_answer=sum(i['with_answer'] for i in infos), with_picture=sum(i['with_picture'] for i in infos),
                                to_check=sum(i['to_check'] for i in infos), figure_missing=sum(i['figure_missing'] for i in infos), question_is_summary=any(i['question_is_summary'] for i in infos),
                                source_files=len([f for f in files if f.lower().endswith('.docx')]), other_files=others, problems=problems, chapter_list=infos)
    with open(os.path.join(out_dir, 'subject.json'), 'w', encoding='utf-8') as f: json.dump(S, f, ensure_ascii=False, indent=1)
    return S

def write_index():
    subs = []
    for slug in sorted(os.listdir(OUT)) if os.path.isdir(OUT) else []:
        p = os.path.join(OUT, slug, 'subject.json')
        if os.path.exists(p): subs.append(json.load(open(p, encoding='utf-8')))
    tot = lambda k: sum(s[k] for s in subs)
    L = ['# The teachers\' CBQ bank, chapter by chapter', '',
         f'{tot("questions")} competency-based questions in {tot("chapters")} chapters of {len(subs)} subjects, from the teachers\' Word files. '
         'Made by `python3 pipeline/tools/import_cbq.py "<folder>"`; do not edit by hand, run it again.', '',
         'Open a chapter\'s `.md` to read it; the `.json` beside it is the same questions as data. `source/` has the teachers\' own files, untouched. '
         '"To check" counts questions the reader could not split with confidence: they keep their full text and are marked CHECK in the chapter.', '',
         '| Subject | Chapters | Questions | With answer | With picture | To check | Notes |', '|---|---|---|---|---|---|---|']
    for s in subs:
        note = []
        if s['question_is_summary']: note.append('questions are summaries with the paper reference')
        if not s['with_answer']: note.append('no answers in the files')
        elif s['with_answer'] < s['questions']: note.append(f'{s["questions"] - s["with_answer"]} answers left blank by the teachers')
        if s.get('figure_missing'): note.append(f'{s["figure_missing"]} questions name a figure that is not in the file')
        if s['other_files']: note.append(f'{len(s["other_files"])} reference PDF' + ('s' if len(s['other_files']) > 1 else ''))
        if s['problems']: note.append(f'{len(s["problems"])} problem' + ('s' if len(s['problems']) > 1 else ''))
        L.append(f'| [{s["subject"]}](#{s["slug"]}) | {s["chapters"]} | {s["questions"]} | {s["with_answer"]} | {s["with_picture"]} | {s["to_check"]} | {"; ".join(note)} |')
    L += [f'| **Total** | **{tot("chapters")}** | **{tot("questions")}** | **{tot("with_answer")}** | **{tot("with_picture")}** | **{tot("to_check")}** | |', '']
    for s in subs:
        L += [f'## {s["subject"]}', '<a id="' + s['slug'] + '"></a>', '',
              f'Folder `{s["slug"]}/` · ids `{s["code"]}-chNN-qNNN` · {s["questions"]} questions.', '',
              '| Ch | Chapter | File | Questions | By marks | By type | With answer | To check |', '|---|---|---|---|---|---|---|---|']
        for i in s['chapter_list']:
            bm = ', '.join(f'{k}m: {v}' if k.replace('.', '').isdigit() else f'{k}: {v}' for k, v in i['by_marks'].items())
            bt = ', '.join(f'{k}: {v}' for k, v in list(i['by_type'].items())[:5]) + (f', +{len(i["by_type"]) - 5} more' if len(i['by_type']) > 5 else '')
            L.append(f'| {i["chapter_n"]} | {i["chapter"]} | [{i["file"]}]({s["slug"]}/{i["file"].replace(" ", "%20")}) | {i["questions"]} | {bm} | {bt} | {i["with_answer"]} | {i["to_check"]} |')
        L.append('')
        for o in s['other_files']: L.append(f'- Reference file: `{s["slug"]}/{o["file"]}` ({o["bytes"] / 1048576:.1f} MB), kept as it is.')
        for p in s['problems']: L.append(f'- Problem: {p}')
        L.append('')
    with open(os.path.join(OUT, 'INDEX.md'), 'w', encoding='utf-8') as f: f.write('\n'.join(L).rstrip() + '\n')
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8') as f:
        json.dump({'subjects': subs, 'totals': {k: tot(k) for k in ('chapters', 'questions', 'with_answer', 'with_picture', 'to_check')}}, f, ensure_ascii=False, indent=1)
    return subs

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if '--index' not in a:
        src = a[0]; only = set(a[a.index('--only') + 1].split(',')) if '--only' in a else None
        if not os.path.isdir(src): sys.exit(f'not a folder: {src}')
        os.makedirs(OUT, exist_ok=True)
        for d in sorted(os.listdir(src)):
            p = os.path.join(src, d)
            if not os.path.isdir(p): continue
            key = d.strip().lower()
            if key not in SUBJECTS: print(f'skipped (not a known subject folder): {d!r}'); continue
            subj, slug, code = SUBJECTS[key]
            if only and slug not in only: continue
            S = import_subject(p, subj, slug, code)
            print(f'{slug:<18} {S["chapters"]:>3} chapters  {S["questions"]:>5} questions  {S["with_answer"]:>5} with answer  {S["to_check"]:>4} to check'
                  + (f'  problems: {len(S["problems"])}' if S['problems'] else ''))
            for pr in S['problems']: print('   problem:', pr)
    subs = write_index()
    print(f'index: {sum(s["questions"] for s in subs)} questions, {sum(s["chapters"] for s in subs)} chapters, {len(subs)} subjects -> {os.path.relpath(os.path.join(OUT, "INDEX.md"), ROOT)}')

if __name__ == '__main__': main()
