#!/usr/bin/env python3
"""Builds one easy-to-read page from the subject playbooks (subjects/*.md) and the past-paper research
(pipeline/research/*.md).  usage: python3 pipeline/tools/build_playbooks.py  ->  output/subject-playbooks/index.html"""
import html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORDER = ['physics', 'chemistry', 'biology', 'maths', 'accountancy', 'business-studies', 'history', 'geography', 'political-science']
RES = [('cbse-science-maths', 'Board papers: science and maths'), ('cbse-commerce-humanities', 'Board papers: commerce and humanities'), ('pyq-sources', 'Where past-year questions come from')]

REFS = {}

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', t)
    ref = lambda m: f'<a href="{REFS[m.group(2).lower()]}">{m.group(1)}</a>' if m.group(2).lower() in REFS else m.group(0)
    t = re.sub(r'\[([^\]]+)\]\[([^\]]+)\]', ref, t)
    t = re.sub(r'\[(([^\]]+))\](?![(\[])', lambda m: f'<a class="src" href="{REFS[m.group(1).lower()]}">{m.group(1)}</a>' if m.group(1).lower() in REFS else m.group(0), t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?![*\w])', r'<i>\1</i>', t)
    return t

def md(text, depth=1):
    """A small Markdown subset: headings, paragraphs, bullet and numbered lists (one nesting level), pipe tables, code fences, quotes."""
    REFS.clear(); keep = []
    for ln in text.replace('\r', '').split('\n'):
        m = re.match(r'^\[([^\]]+)\]:\s*(https?://\S+)', ln)
        if m: REFS[m.group(1).lower()] = html.escape(m.group(2), quote=True)
        else: keep.append(ln)
    out, lines, i = [], keep, 0
    cells = lambda row: [c.strip() for c in row.strip().strip('|').split('|')]
    while i < len(lines):
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        if ln.startswith('```'):
            j = i + 1; buf = []
            while j < len(lines) and not lines[j].startswith('```'): buf.append(lines[j]); j += 1
            out.append('<pre>' + html.escape('\n'.join(buf)) + '</pre>'); i = j + 1; continue
        m = re.match(r'^(#{1,4})\s+(.*)$', ln)
        if m:
            lv = min(6, len(m.group(1)) + depth); out.append(f'<h{lv}>{inline(m.group(2).strip())}</h{lv}>'); i += 1; continue
        if ln.lstrip().startswith('|') and i + 1 < len(lines) and re.match(r'^\s*\|?[\s:|-]+\|[\s:|-]*$', lines[i + 1]):
            head = cells(ln); j = i + 2; rows = []
            while j < len(lines) and lines[j].lstrip().startswith('|'): rows.append(cells(lines[j])); j += 1
            out.append('<div class="scroll"><table class="stack"><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'); i = j; continue
        if re.match(r'^\s*([-*]|\d+[.)])\s+', ln):
            j = i; items = []
            while j < len(lines) and (re.match(r'^\s*([-*]|\d+[.)])\s+', lines[j]) or (lines[j].startswith('  ') and lines[j].strip())):
                m2 = re.match(r'^(\s*)([-*]|\d+[.)])\s+(.*)$', lines[j])
                if m2: items.append([len(m2.group(1)), m2.group(2)[0].isdigit(), m2.group(3)])
                elif items: items[-1][2] += ' ' + lines[j].strip()
                j += 1
            tag = 'ol' if items[0][1] else 'ul'; buf = [f'<{tag}>']; inner = False
            for ind, num, txt in items:
                if ind >= 2 and not inner: buf.append('<ul>'); inner = True
                if ind < 2 and inner: buf.append('</ul>'); inner = False
                buf.append(f'<li>{inline(txt)}</li>')
            if inner: buf.append('</ul>')
            buf.append(f'</{tag}>'); out.append(''.join(buf)); i = j; continue
        if ln.startswith('>'):
            j = i; buf = []
            while j < len(lines) and lines[j].startswith('>'): buf.append(lines[j].lstrip('> ').rstrip()); j += 1
            out.append('<blockquote>' + inline(' '.join(buf)) + '</blockquote>'); i = j; continue
        j = i; buf = []
        while j < len(lines) and lines[j].strip() and not re.match(r'^(#{1,4}\s|\s*([-*]|\d+[.)])\s|\||```|>)', lines[j]): buf.append(lines[j].strip()); j += 1
        out.append('<p>' + inline(' '.join(buf)) + '</p>'); i = max(j, i + 1)
    return '\n'.join(out)

def main():
    secs = []
    for s in ORDER:
        p = os.path.join(ROOT, 'pipeline', 'subjects', s + '.md')
        if os.path.exists(p):
            t = open(p, encoding='utf8').read(); m = re.match(r'^#\s+(.*)$', t, re.M); name = re.sub(r':\s*playbook.*$', '', m.group(1)).strip() if m else s.title()
            secs.append((s, name, md(re.sub(r'^#\s+.*\n', '', t, count=1))))
    for s, name in RES:
        p = os.path.join(ROOT, 'pipeline', 'research', s + '.md')
        if os.path.exists(p):
            t = open(p, encoding='utf8').read(); secs.append((s, name, md(re.sub(r'^#\s+.*\n', '', t, count=1))))
    nav = ''.join(f'<a href="#{s}">{html.escape(n)}</a>' for s, n, _ in secs)
    body = ''.join(f'<section id="{s}"><h2>{html.escape(n)}</h2>{b}</section>' for s, n, b in secs)
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Subject playbooks</title>
<meta name="claude:search" content="Playbooks for turning CBSE Class 12 exam questions into guided lessons, one per subject: Physics, Chemistry, Biology, Maths, Accountancy, Business Studies, History, Geography and Political Science. Each says how teachers write a full-marks answer, how the answer must look, lesson length by marks, where the student answers, which interactions fit, new tools to build and a chapter-by-chapter table. Research on board paper patterns and question sources follows.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#F4F6F8,#0E151D);--ink:light-dark(#16263A,#E8EEF4);--ink2:light-dark(#44536A,#A9B6C6);--panel:light-dark(#FFFFFF,#18222E);--line:light-dark(#DCE3EA,#2A3644);--pri:light-dark(#0E6F80,#7FD9E6);--band:light-dark(#DDF1F5,#123A41)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-padding-top:64px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 "Outfit",system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--band);padding:28px max(5vw,16px) 18px}}
h1{{font-size:clamp(32px,6vw,46px);line-height:1.05;margin:0 0 8px}}
header p{{margin:0;max-width:66ch;color:var(--ink2)}}
nav{{position:sticky;top:0;z-index:5;display:flex;gap:8px;overflow-x:auto;padding:10px max(5vw,16px);background:var(--bg);border-bottom:1px solid var(--line)}}
nav a{{flex:none;text-decoration:none;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:999px;padding:6px 13px;font-size:14px}}
main{{max-width:980px;margin:0 auto;padding:8px max(5vw,16px) 60px}}
section{{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:6px 22px 22px;margin-top:22px}}
h2{{font-size:30px;line-height:1.1;margin:18px 0 4px;color:var(--pri)}}
h3{{font-size:20px;margin:26px 0 6px;padding-top:14px;border-top:1px solid var(--line)}}
h4,h5{{font-size:17px;margin:18px 0 4px}}
p{{margin:8px 0;max-width:74ch;overflow-wrap:anywhere}} li{{margin:4px 0;max-width:72ch;overflow-wrap:anywhere}} td,th,h2,h3,h4,h5{{overflow-wrap:anywhere}} a.src{{font-size:.85em;white-space:nowrap}} ul,ol{{padding-left:22px;margin:8px 0}}
a{{color:var(--pri)}} code{{background:light-dark(#EEF2F6,#223040);border-radius:5px;padding:1px 5px;font-size:.92em;overflow-wrap:anywhere}}
pre{{background:light-dark(#EEF2F6,#223040);border-radius:10px;padding:10px 12px;overflow-x:auto;font-size:14px;white-space:pre-wrap;overflow-wrap:anywhere}}
blockquote{{margin:10px 0;padding:8px 14px;border-left:4px solid var(--pri);background:light-dark(#F3F8FA,#16242F);border-radius:0 10px 10px 0}}
.scroll{{overflow-x:auto;margin:10px 0}}
table{{border-collapse:collapse;width:100%;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}}
th{{font-weight:600;background:light-dark(#F3F6F9,#1E2A38)}}
@media(max-width:600px){{table{{font-size:14px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em}}.stack td::before{{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;white-space:normal;font-weight:600;color:var(--ink2);font-size:13px}}.stack td:empty{{display:none}}}}
</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head><body>
<header><h1>Subject playbooks</h1><p>How each subject's teachers write a full-marks answer, and what a guided lesson must do to match it. One section per subject, built from the teachers' own question banks, followed by research on the board papers.</p></header>
<nav>{nav}</nav>
<main>{body}</main>
</body></html>'''
    out = os.path.join(ROOT, 'output', 'subject-playbooks'); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(page)
    print('built', os.path.join(out, 'index.html'), len(page), 'bytes,', len(secs), 'sections:', ', '.join(s for s, _, _ in secs))

if __name__ == '__main__': main()
