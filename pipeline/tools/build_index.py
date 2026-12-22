#!/usr/bin/env python3
"""Writes PLAY.html at the project root: one page from which a person opens and plays every built lesson, and the reference videos.

usage: python3 pipeline/tools/build_index.py
Reads  lessons/<subject>/<id>/lesson.json and index.html (the built page; it plays the voice from audio/ beside it)
       reference-videos/*/*.mp4
Writes PLAY.html (links are relative, so it works straight from the folder: double-click it, no server needed).
Run it after build.py has rebuilt lessons, so the list matches what is on disk. A lesson with no built page is left out."""
import glob, html, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))
from common import ROOT, LESSONS, load

ORDER = ['physics', 'chemistry', 'maths', 'biology', 'accountancy', 'business-studies', 'economics', 'history', 'geography', 'political-science']
NAMES = {'maths': 'Mathematics', 'business-studies': 'Business Studies', 'political-science': 'Political Science'}
E_ = html.escape

def main():
    subs = [s for s in ORDER if os.path.isdir(os.path.join(LESSONS, s))] + sorted(
        s for s in os.listdir(LESSONS) if os.path.isdir(os.path.join(LESSONS, s)) and s not in ORDER)
    blocks, n, n_ok = [], 0, 0
    for s in subs:
        rows = []
        for d in sorted(glob.glob(os.path.join(LESSONS, s, '*'))):
            L = load(os.path.join(d, 'lesson.json'))
            if not L or not os.path.exists(os.path.join(d, 'index.html')): continue
            clips = len(glob.glob(os.path.join(d, 'audio', '*.mp4')))
            m = L.get('marks')
            fc = os.path.join(d, 'review', 'final-check.md'); ok = False
            if os.path.exists(fc) and os.path.getmtime(fc) >= os.path.getmtime(os.path.join(d, 'lesson.json')):
                v = [l.strip() for l in open(fc, encoding='utf8') if l.startswith('Verdict:')]
                ok = bool(v) and v[-1] == 'Verdict: PASS'
            n_ok += ok
            rows.append((L.get('chapter', ''), m or 0, f'''<a class="row" href="lessons/{s}/{os.path.basename(d)}/index.html">
  <span class="t">{E_(L.get('title', L.get('id', '')))}</span>
  <span class="c">{E_(L.get('chapter', ''))}</span>
  <span class="m">{m} mark{'s' if m != 1 else ''}</span>
  <span class="v">{'<b class="ok">checked</b> ' if ok else ''}{'with voice' if clips else 'silent'}</span></a>'''))
        if rows:
            rows.sort(key=lambda r: (r[0], r[1])); n += len(rows)
            blocks.append(f'<section><h2>{E_(NAMES.get(s, s.title()))} <i>{len(rows)}</i></h2>\n' + '\n'.join(r[2] for r in rows) + '\n</section>')
    vids = []
    for group in sorted(glob.glob(os.path.join(ROOT, 'reference-videos', '*'))):
        files = sorted(glob.glob(os.path.join(group, '*.mp4')))
        if files:
            label = os.path.basename(group).replace('-', ' ').capitalize()
            vids.append(f'<section><h2>{E_(label)} <i>{len(files)}</i></h2>\n' + '\n'.join(
                f'<a class="row" href="reference-videos/{os.path.basename(group)}/{os.path.basename(f)}"><span class="t">{E_(os.path.basename(f)[:-4])}</span><span class="c">video (mp4, with sound)</span><span class="m"></span><span class="v">play</span></a>'
                for f in files) + '\n</section>')
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guided lessons: play</title>
<style>
:root {{ --ink:#16202c; --soft:#5a6675; --line:#e2e7ee; --bg:#f6f8fb; --card:#fff; --go:#0b62d6; }}
@media (prefers-color-scheme: dark) {{ :root {{ --ink:#e9eef5; --soft:#9aa7b7; --line:#2a3340; --bg:#11161d; --card:#19212b; --go:#7db4ff; }} }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.45 -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
main {{ max-width:860px; margin:0 auto; padding:28px 16px 60px; }}
h1 {{ font-size:26px; margin:0 0 6px; }}
p.lead {{ color:var(--soft); margin:0 0 22px; max-width:62ch; }}
h2 {{ font-size:17px; margin:26px 0 8px; }}
h2 i {{ font-style:normal; font-weight:400; color:var(--soft); margin-left:6px; }}
h3 {{ font-size:13px; letter-spacing:.06em; text-transform:uppercase; color:var(--soft); margin:38px 0 0; }}
a.row {{ display:grid; grid-template-columns:minmax(0,1.4fr) minmax(0,1.2fr) 74px 150px; gap:12px; align-items:center; padding:12px 14px; background:var(--card);
  border:1px solid var(--line); border-radius:10px; margin:6px 0; color:inherit; text-decoration:none; }}
a.row:hover, a.row:focus-visible {{ border-color:var(--go); outline:none; }}
.t {{ font-weight:600; }} .c {{ color:var(--soft); font-size:14px; }} .m {{ font-variant-numeric:tabular-nums; font-size:14px; }}
.v {{ color:var(--go); font-size:14px; text-align:right; }}
.ok {{ font-weight:600; color:#13804a; font-size:12px; border:1px solid #13804a; border-radius:4px; padding:0 4px; }}
@media (max-width:600px) {{ a.row {{ grid-template-columns:1fr auto; }} .c {{ grid-column:1 / -1; order:3; }} .v {{ display:none; }} }}
code {{ background:var(--card); border:1px solid var(--line); border-radius:5px; padding:1px 5px; font-size:14px; }}
</style></head><body><main>
<h1>Guided lessons</h1>
<p class="lead">{n} lessons from CBSE board questions. Open one and press Start: Sir speaks, the board fills in with the exam answer, and you answer the small questions on the way. Use Google Chrome. Each lesson is a page in <code>lessons/&lt;subject&gt;/&lt;id&gt;/index.html</code> with its voice in the <code>audio</code> folder beside it. <b class="ok">checked</b> marks the {n_ok} lessons an independent final reviewer passed (<code>review/final-check.md</code> ends <code>Verdict: PASS</code>).</p>
{chr(10).join(blocks)}
{'<h3>Reference videos</h3>' + chr(10) + chr(10).join(vids) if vids else ''}
</main></body></html>
'''
    with open(os.path.join(ROOT, 'PLAY.html'), 'w', encoding='utf8') as f: f.write(page)
    print(f'PLAY.html: {n} lessons, {sum(v.count("<a ") for v in vids)} videos')

if __name__ == '__main__': main()
