#!/usr/bin/env python3
"""Puts the lessons of every subject on one page for review: output/all-subjects-trial/.

usage: python3 pipeline/tools/build_hub.py [--reworked] [--out output/all-subjects-trial] [--only <subject> …]
  --reworked   offer only the lessons that passed the visual rework; list the others as being improved
  --finished   offer only lessons that are finished under rules version 2 (validated, voiced for their present words, three clean
               test runs); a lesson still in work is left off the page
Reads data/picks/<subject>.json (which lessons, in which order) and each lesson's built page and audio.
Writes  index.html                       the hub: subjects, and under each its lessons (marks, pattern, format, what it had to solve)
        <subject>/<lesson id>/index.html  the playable lesson, with audio/ beside it (with --embed: the clips inside the page, one file per lesson)
A lesson that is not built yet is listed as "not ready" and left out of the files."""
import glob, html, json, os, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, DATA, LESSONS, load, verdict, picks
import subjects

ORDER = ['physics', 'chemistry', 'maths', 'biology', 'accountancy', 'business-studies', 'economics', 'history', 'geography', 'political-science']

def finished(d, L):
    """--finished: is this lesson ready to show a teacher? It declares rules 2, validate.json is newer than lesson.json and has no
    errors, every clip of the lesson has a recording of its present words, review/final-check.md (written after the last edit by a reviewer
    who did not write the lesson) ends "Verdict: PASS", the page is newer than the lesson and the last
    recording, and the three test runs, every OR alternative's two runs (test/<size>-or-<key>) and the copy check (copycheck.js)
    made after that page all finished clean."""
    mt = lambda p: os.path.getmtime(p) if os.path.exists(p) else 0
    lj, pg = mt(os.path.join(d, 'lesson.json')), mt(os.path.join(d, 'index.html'))
    V = load(os.path.join(d, 'validate.json'), None)
    if L.get('rules') != 2 or V is None or V.get('errors') or mt(os.path.join(d, 'validate.json')) < lj or pg < lj: return False
    sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'steps', 'step06_voice')); import voice
    from common import clips
    meta = load(os.path.join(d, 'voice-meta.json'), {}) or {}; now = voice.current_hashes(L)
    for k in clips(L):
        if (meta.get(k) or {}).get('hash') != now.get(k) or not os.path.exists(os.path.join(d, 'audio', k + '.mp4')): return False
    if pg < mt(os.path.join(d, 'dur.json')): return False
    if silent(os.path.join(d, 'index.html'), L): return False                              # the built page itself must know every clip (dates alone were not enough: a page built mid-recording played silent)
    # the asks (the outsider test, teacher-review.md R7) and every screen were checked by a reviewer who did not write the lesson, after its last edit
    ac = os.path.join(d, 'review', 'final-check.md')
    if mt(ac) < lj or not open(ac, encoding='utf8').read().rstrip().splitlines()[-1].strip().startswith('Verdict: PASS'): return False
    reps = [load(f, {}) or {} for f in glob.glob(os.path.join(d, 'test', '*', 'report.json')) if mt(f) >= pg]
    # the copy check ("I solved it"), played and marked after this page was built (copycheck.js; the teachers' second review, R13)
    if not any(r.get('kind') == 'copy-check' for r in reps): return False
    # every OR alternative was played on a screen after this page was built (run.py's test step: test/<size>-or-<key>)
    from common import or_dirs
    if any(mt(os.path.join(o, 'report.json')) < pg for o in or_dirs(d, L)): return False
    return len(reps) >= 4 + len(or_dirs(d, L)) and all(r.get('finished') and not any(r.get(x) for x in ('errors', 'overflow', 'hidden', 'sizeChanges', 'figure')) for r in reps)

def silent(page, L):
    """The clips of the lesson that this built page would play without sound (they are missing from the page's DUR table)."""
    from common import clips
    h = open(page, encoding='utf-8').read(); i = h.find('const DUR = '); j = h.find('};', i)
    try: D = json.loads(h[i + 12:j + 1])
    except Exception: return list(clips(L))
    return [k for k in clips(L) if not D.get(k)]

def embed(page, d, to):
    """--embed: one file per lesson. The voice clips go inside the page (the player then plays them from memory), so a
    lesson is one file to upload in place of thirty. Only this copy changes; the lesson's own page still uses audio/."""
    import base64
    h = open(page, encoding='utf-8').read()
    clips = {os.path.basename(f)[:-4]: 'data:audio/mp4;base64,' + base64.b64encode(open(f, 'rb').read()).decode() for f in sorted(glob.glob(os.path.join(d, 'audio', '*.mp4')))}
    for old, new in (('AUD.src = "audio/" + src + ".mp4"', 'AUD.src = AUDIOB[src] || ("audio/" + src + ".mp4")'),
                     ('AUD.src = "audio/" + ln.src + ".mp4"', 'AUD.src = AUDIOB[ln.src] || ("audio/" + ln.src + ".mp4")'),
                     ('AUD.src = "audio/p_open.mp4"', 'AUD.src = AUDIOB.p_open || "audio/p_open.mp4"')):
        if clips and old not in h: sys.exit(f'--embed: the player no longer has `{old}` (update embed() in build_hub.py)')
        h = h.replace(old, new)
    L = load(os.path.join(d, 'lesson.json')) or {}; miss = silent(page, L) if clips else []
    if miss and '--finished' in a_args: sys.exit(f'--embed: {os.path.basename(d)} would play {len(miss)} clips without sound (run build.py for it): ' + ', '.join(miss[:8]))
    i = h.index('<script')
    open(to, 'w', encoding='utf-8').write(h[:i] + '<script>window.AUDIOB=' + json.dumps(clips, separators=(',', ':')) + ';</script>\n' + h[i:])

def main():
    global a_args
    a = sys.argv[1:]; a_args = a; out = os.path.join(ROOT, a[a.index('--out') + 1] if '--out' in a else 'output/all-subjects-trial')
    only = a[a.index('--only') + 1:] if '--only' in a else None
    if os.path.isdir(out): shutil.rmtree(out)
    os.makedirs(out); S = []
    for slug in ORDER:
        if only and slug not in only: continue
        P = picks(slug)
        if not P: continue
        items = []
        for q in P['picks']:
            lid = q['lesson_id']; d = os.path.join(LESSONS, slug, lid); L = load(os.path.join(d, 'lesson.json')) or {}; page = os.path.join(d, 'index.html')
            dur = load(os.path.join(d, 'dur.json'), {}) or {}; ready = bool(L) and os.path.exists(page)
            asks = [sc['ask'].get('kind') + (' + bet' if sc['ask'].get('bet') else '') for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')]
            n_clips = sum(1 for _ in glob.glob(os.path.join(d, 'audio', '*.mp4')))
            V = load(os.path.join(d, 'validate.json'), {}) or {}
            reps = [load(f, {}) or {} for f in glob.glob(os.path.join(d, 'test', '*', 'report.json'))]
            tested = len(reps) >= 3 and all(r.get('finished') and not any(r.get(x) for x in ('errors', 'overflow', 'hidden', 'sizeChanges', 'figure')) for r in reps)
            if ready and (V.get('errors') or not os.path.exists(os.path.join(d, 'validate.json'))): ready = False      # a lesson with rule errors is not shown
            if ready and '--reworked' in a_args:                                              # only lessons that passed the visual rework are offered; the rest are listed as being improved
                rv = open(os.path.join(d, 'review.md'), encoding='utf8').read() if os.path.exists(os.path.join(d, 'review.md')) else ''
                import re as _re
                if not _re.search(r'## Visual rework check[\s\S]*?^Verdict: PASS', rv, _re.M): ready = False
            if ready and '--finished' in a_args: ready = finished(d, L)                        # rules version 2, voiced for the words as they are now, three clean test runs
            main_clips = ['intro', 'end'] + [sc['id'] for sec in L.get('sections', []) for sc in sec.get('scenes', [])] + [sc['id'] + '_ok' for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')]
            secs = round(sum(dur.get(k, 0) for k in main_clips))
            if ready:
                t = os.path.join(out, slug, q['lesson_id']); os.makedirs(os.path.join(t, 'audio'))
                if '--embed' in a_args: embed(page, d, os.path.join(t, 'index.html')); os.rmdir(os.path.join(t, 'audio'))
                else:
                    shutil.copy(page, os.path.join(t, 'index.html'))
                    for f in glob.glob(os.path.join(d, 'audio', '*.mp4')): shutil.copy(f, os.path.join(t, 'audio'))
            vid = os.path.join(d, 'video', lid + '.mp4'); has_vid = '--no-videos' not in a_args and ready and os.path.exists(vid) and os.path.getmtime(vid) >= os.path.getmtime(os.path.join(d, 'lesson.json'))
            if has_vid: shutil.copy(vid, os.path.join(out, slug, lid, 'video.mp4'))
            items.append({'vid': has_vid, 'tested': tested, 'id': q['lesson_id'], 'dir': f'{slug}/{q["lesson_id"]}', 't': L.get('title') or q['chapter'], 'ch': q['chapter'], 'm': q['marks'], 'pat': q['pattern'].replace('-', ' '), 'fmt': q['format'],
                          'ty': q.get('type') or '', 'ch_': q.get('challenge') or '', 'asks': asks, 'ready': ready, 'voice': n_clips > 0, 'len': f'{secs // 60}:{secs % 60:02d}' if secs else '', 'v': verdict(d) or ''})
        if '--finished' in a_args: items = [i for i in items if i['ready']]                  # a lesson still in work is left off the page, not shown with a label
        if items or '--finished' not in a_args: S.append({'slug': slug, 'name': P['subject'], 'items': items})
    # demo lessons that show what the pipeline can draw (silent): a section of their own at the end
    SHOW = [('explainer-demo', 'Riya, a car and a lightning bolt', 'Physics · Class 12 · Electric Charges and Fields', 'The standard every lesson is held to: one character, one story, a scene that changes, guess first, the surprise, an everyday analogy, then the exam lines'),
            ('heart-demo', 'Human heart, drawn part by part', 'Biology · Class 11 · Body Fluids and Circulation', 'Drawn as a student draws it in the exam: chambers, valves and vessels as Sir names them, blue and red blood flow, tap the chambers; it ends with the NCERT textbook figure'),
            ('map-demo', 'Harappan sites on the map', 'History · Class 12 · Bricks, Beads and Bones', 'An accurate map (India with its official boundary): the sites appear one by one and the student taps the right pin')]
    items = []
    for lid, t, ch, note in ([] if '--finished' in a_args else SHOW):                      # the samples predate rules version 2: not on the finished page
        d = os.path.join(ROOT, 'pipeline', 'tests', lid); L = load(os.path.join(d, 'lesson.json')) or {}
        if not os.path.exists(os.path.join(d, 'index.html')): continue
        os.makedirs(os.path.join(out, 'showcase', lid)); t_ = os.path.join(out, 'showcase', lid); clips = glob.glob(os.path.join(d, 'audio', '*.mp4'))
        if '--embed' in a_args: embed(os.path.join(d, 'index.html'), d, os.path.join(t_, 'index.html'))
        else:
            shutil.copy(os.path.join(d, 'index.html'), os.path.join(t_, 'index.html'))
            if clips: os.makedirs(os.path.join(t_, 'audio')); [shutil.copy(f, os.path.join(t_, 'audio')) for f in clips]
        asks = [sc['ask'].get('kind') for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')]
        vid = os.path.join(d, 'video', L.get('id', lid) + '.mp4'); has_vid = '--no-videos' not in a_args and os.path.exists(vid) and os.path.getmtime(vid) >= os.path.getmtime(os.path.join(d, 'lesson.json'))
        if has_vid: shutil.copy(vid, os.path.join(t_, 'video.mp4'))
        items.append({'vid': has_vid, 'tested': True, 'id': L.get('id', lid), 'dir': f'showcase/{lid}', 't': t, 'ch': ch, 'm': L.get('marks', ''), 'pat': (L.get('pattern') or '').replace('-', ' '), 'fmt': L.get('format', ''),
                      'ty': 'Sample', 'ch_': note, 'asks': asks, 'ready': True, 'voice': bool(clips), 'len': '', 'v': ''})
    if items: S.insert(0, {'slug': 'showcase', 'name': 'Start here: three samples', 'items': items})
    n = sum(1 for s in S for i in s['items'] if i['ready'])
    page = TEMPLATE.replace('/*DATA*/', json.dumps(S, ensure_ascii=False).replace('</', '<\\/')).replace('{{N}}', str(n)).replace('{{NS}}', str(len(S)))
    page = page.replace('{{INTRO2}}', "  <p>These lessons follow the teachers' review of 21 December: length and the number of questions follow the marks, the first question comes within 20 seconds, feedback is one line, every step Sir speaks is written, and each part ends with the exam answer in points. Turn the sound on.</p>" if '--finished' in a_args else '  <p>Each subject has three questions of different marks and formats, one of them chosen because it is hard to show on a board. Turn the sound on.</p>')
    vu = a_args[a_args.index('--videos-url') + 1] if '--videos-url' in a_args else ''
    page = page.replace('{{VIDEOS}}', f'  <p><a href="{html.escape(vu)}" style="font-weight:600">Watch the recorded videos of these lessons →</a></p>\n' if vu else '')
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(page)
    files = sum(len(f) for _, _, f in os.walk(out)); size = sum(os.path.getsize(os.path.join(r, x)) for r, _, f in os.walk(out) for x in f)
    print(f'wrote {os.path.relpath(out, ROOT)} · {n} lessons of {len(S)} subjects · {files} files · {size / 1e6:.1f} MB')
    for s in S:
        for i in s['items']: print(f"  {s['slug']:<18} {i['id']:<34} {i['m']} marks  {'ready' if i['ready'] else 'NOT READY':<9} {'tested' if i['tested'] else 'draft':<7} {'video' if i['vid'] else '':<5} {'voice' if i['voice'] else 'no voice':<8} {i['len']:>5}  {i['v']}")

TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guided lessons: all subjects</title>
<meta name="claude:search" content="Trial of the lesson pipeline on every CBSE Class 12 subject: three guided lessons per subject made from the teachers' competency-based questions, of different marks and formats. Each lesson writes the exam answer on a white board while Sir explains in Hinglish.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#EEF1F4,#0E151D);--ink:light-dark(#16263A,#E8EEF4);--ink2:light-dark(#4A5A70,#A9B6C6);--panel:light-dark(#FFFFFF,#18222E);--line:light-dark(#DCE3EA,#2A3644);--pri:#12A5B8;--chip:light-dark(#E8F7FA,#123A41);--chipt:light-dark(#0E6F80,#9FE3EE);--warn:light-dark(#8A5300,#F2C879)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{height:100%;margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.5 "Outfit",system-ui,sans-serif;overflow-x:clip}
main{max-width:860px;margin:0 auto;padding:28px max(4vw,16px) 48px}
h1{font-size:clamp(28px,5.5vw,40px);line-height:1.08;margin:0 0 8px;text-wrap:balance}
h2{font-size:22px;margin:0}
p{margin:0 0 14px;color:var(--ink2);max-width:66ch}
nav{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 6px}
nav a{font-size:14px;text-decoration:none;color:var(--chipt);background:var(--chip);border-radius:999px;padding:5px 12px;min-height:32px;display:inline-flex;align-items:center}
section{margin-top:26px}
.sh{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
.sh span{color:var(--ink2);font-size:14px}
ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
div.q{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:14px 16px;display:grid;gap:5px}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.acts button{min-height:44px;padding:8px 16px;border-radius:12px;font:600 15px "Outfit",system-ui,sans-serif;cursor:pointer;border:1px solid var(--line);background:var(--panel);color:var(--ink)}
.acts button.pl{background:var(--pri);border-color:var(--pri);color:#fff}
.acts button:disabled{opacity:.5;cursor:default}
.acts button:focus-visible{outline:3px solid var(--pri);outline-offset:2px}
#play video{flex:1;width:100%;min-height:0;background:#000;object-fit:contain}
button.back:focus-visible,nav a:focus-visible{outline:3px solid var(--pri);outline-offset:2px}
.q b{font-size:18.5px;line-height:1.22}
.q .meta{color:var(--ink2);font-size:14.5px}
.q .ch{font-size:14px;color:var(--ink2)}
.tags{display:flex;gap:6px;flex-wrap:wrap;margin-top:3px}
.tags i{font-style:normal;font-size:12.5px;background:var(--chip);color:var(--chipt);border-radius:999px;padding:2px 9px}
.tags i.m{background:light-dark(#16263A,#E8EEF4);color:light-dark(#fff,#16263A);font-weight:600}
.tags i.w{background:transparent;border:1px solid var(--line);color:var(--warn)}
#play{position:fixed;inset:0;background:var(--bg);display:none;flex-direction:column}
#play.on{display:flex}
#play iframe{flex:1;border:0;width:100%;background:#fff}
button.back{flex:none;border:0;background:var(--panel);color:var(--ink);font:600 15px "Outfit",system-ui,sans-serif;padding:10px 16px;text-align:left;border-bottom:1px solid var(--line);min-height:44px;cursor:pointer}
</style>
</head>
<body>
<main id="home">
  <h1>Guided lessons: all subjects</h1>
  <p>{{N}} lessons across {{NS}} subjects, made by one pipeline from the teachers' competency-based questions and model answers. In every lesson the board becomes the exam copy, with the marks beside the lines. Sir speaks in Hinglish; the screen is in English.</p>
{{INTRO2}}
{{VIDEOS}}  <nav id="nav" aria-label="Subjects"></nav>
  <div id="list"></div>
</main>
<div id="play"><button class="back" id="back" type="button">← All lessons</button><iframe id="frame" title="Lesson" allow="autoplay"></iframe><video id="vid" controls playsinline hidden></video></div>
<script>
{
const S = /*DATA*/;
const $ = s => document.querySelector(s), esc = s => String(s).replace(/[&<>"]/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;" }[c]));
$("#nav").innerHTML = S.map(s => `<a href="#${s.slug}">${esc(s.name)}</a>`).join("");
$("#list").innerHTML = S.map(s => `<section id="${s.slug}"><div class="sh"><h2>${esc(s.name)}</h2><span>${(r => r == s.items.length ? r + (r == 1 ? " lesson" : " lessons") : r + " of " + s.items.length + " ready")(s.items.filter(i => i.ready).length)}</span></div><ul>` + s.items.map(i =>
  `<li><div class="q"><b>${esc(i.t)}</b><span class="meta">${esc(i.ch)}${i.ty ? " · " + esc(i.ty) : ""}${i.len ? " · about " + i.len + " min" : ""}</span>`
  + (i.ch_ ? `<span class="ch">${esc(i.ch_)}</span>` : "")
  + `<div class="tags"><i class="m">${i.m} mark${i.m == 1 ? "" : "s"}</i><i>${esc(i.pat)}</i><i>copy: ${esc(i.fmt)}</i>${[...new Set(i.asks)].map(a => `<i>${esc(a)}</i>`).join("")}${i.voice ? `<i>with Sir's voice</i>` : ""}</div>`
  + `<div class="acts"><button class="pl" type="button" data-dir="${i.dir}" data-id="${i.id}"${i.ready ? "" : " disabled"}>Try the lesson</button>${i.vid ? `<button type="button" data-vid="${i.dir}/video.mp4">Watch the video</button>` : ""}</div></div></li>`).join("") + `</ul></section>`).join("");
const open = (dir, id) => { $("#vid").hidden = true; $("#frame").hidden = false; $("#frame").src = dir + "/index.html#" + id; $("#play").classList.add("on"); $("#home").hidden = true; };
const watch = src => { $("#frame").hidden = true; $("#vid").hidden = false; $("#vid").src = src; $("#play").classList.add("on"); $("#home").hidden = true; try { $("#vid").play().catch(() => {}); } catch (e) {} };
const close = () => { $("#frame").src = "about:blank"; try { $("#vid").pause(); } catch (e) {} $("#vid").removeAttribute("src"); $("#play").classList.remove("on"); $("#home").hidden = false; };
document.addEventListener("click", e => { const b = e.target.closest("button.pl"); if (b && !b.disabled) open(b.dataset.dir, b.dataset.id); const v = e.target.closest("button[data-vid]"); if (v) watch(v.dataset.vid); });
$("#back").onclick = close;

}
</script>
</body>
</html>
'''
if __name__ == '__main__': main()
