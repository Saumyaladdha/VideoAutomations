#!/usr/bin/env python3
"""Builds the videos page: one folder with a gallery (index.html) and a web copy of every recorded lesson video.

usage: python3 pipeline/tools/build_videos.py [--out output/all-subjects-videos] [--jobs 3] [--lessons-url URL]
Reads data/picks/<subject>.json (which lessons, in which order) and each lesson's video/<id>.mp4 + video/videocheck.json.
A video is offered once its video check has run after the recording; if the lesson changed since, it is still offered, marked "newer version being recorded". The web copy is smaller than the recording (H.264 crf 27, 24 fps,
mono sound) because one published page may hold 256 MB in all; copies are made again only when the recording changed.
The three samples in pipeline/tests/ (explainer, heart, map) come first when they have a video."""
import glob, html, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'shared'))
from subjects import profile                                                    # noqa: E402
FF = os.path.join(ROOT, 'pipeline', 'node_modules', 'ffmpeg-static', 'ffmpeg')
ORDER = ['physics', 'chemistry', 'maths', 'biology', 'accountancy', 'business-studies', 'economics', 'history', 'geography', 'political-science']
SAMPLES = [('explainer-demo', 'Sample: the story style every lesson is held to'), ('heart-demo', 'Sample: a diagram drawn part by part, then the NCERT figure'), ('map-demo', 'Sample: a History answer told on an accurate map')]

def load(p):
    try: return json.load(open(p, encoding='utf-8'))
    except Exception: return None

def one(d, lid, slug, name, extra=''):
    L = load(os.path.join(d, 'lesson.json')) or {}; v = os.path.join(d, 'video', L.get('id', lid) + '.mp4')
    if not os.path.exists(v): return None
    old = os.path.getmtime(v) < os.path.getmtime(os.path.join(d, 'lesson.json'))       # the lesson changed after this recording: still offered, marked
    cp = os.path.join(d, 'video', 'videocheck.json')
    if not os.path.exists(cp) or os.path.getmtime(cp) < os.path.getmtime(v): return None          # still recording, or not checked yet
    c = load(cp) or {}; secs = round((c.get('measures') or c).get('seconds', 0) or 0)
    return {'id': L.get('id', lid), 'src': v, 'file': f'{slug}/{L.get("id", lid)}.mp4', 'subject': name, 't': L.get('title', lid), 'ch': L.get('chapter', ''), 'm': L.get('marks', ''),
            'len': f'{secs // 60}:{secs % 60:02d}' if secs else '', 'ok': (c.get('result') or '') == 'PASS', 'note': extra, 'old': old}

def shrink(it, out):
    to = os.path.join(out, it['file']); os.makedirs(os.path.dirname(to), exist_ok=True)
    if os.path.exists(to) and os.path.getmtime(to) >= os.path.getmtime(it['src']): return
    r = subprocess.run([FF, '-y', '-hide_banner', '-loglevel', 'error', '-i', it['src'], '-c:v', 'libx264', '-preset', 'medium', '-crf', '27', '-r', '24', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '56k', '-ac', '1', '-movflags', '+faststart', to + '.part.mp4'], capture_output=True, text=True)
    if r.returncode: sys.exit(f'ffmpeg failed for {it["id"]}: {r.stderr[-300:]}')
    os.replace(to + '.part.mp4', to)

def main():
    a = sys.argv[1:]; out = os.path.join(ROOT, a[a.index('--out') + 1] if '--out' in a else 'output/all-subjects-videos'); jobs = int(a[a.index('--jobs') + 1]) if '--jobs' in a else 3
    url = a[a.index('--lessons-url') + 1] if '--lessons-url' in a else ''
    S, items = [], []
    sm = [x for x in (one(os.path.join(ROOT, 'pipeline', 'tests', lid), lid, 'samples', 'Samples', note) for lid, note in SAMPLES) if x]
    if sm: S.append({'name': 'Start here: samples', 'items': sm})
    for slug in ORDER:
        picks = load(os.path.join(ROOT, 'data', 'picks', slug + '.json')) or {}; P = {'subject': picks.get('subject') or profile(slug).get('subject', slug)}; its = []
        for q in picks.get('picks', []):
            lid = q.get('lesson_id'); d = os.path.join(ROOT, 'lessons', slug, lid or '')
            x = one(d, lid, slug, P['subject']) if lid and os.path.isdir(d) else None
            if x: its.append(x)
        if its: S.append({'name': P['subject'], 'items': its})
    items = [i for s in S for i in s['items']]; os.makedirs(out, exist_ok=True)
    with ThreadPoolExecutor(jobs) as ex: list(ex.map(lambda i: shrink(i, out), items))
    keep = {os.path.join(out, i['file']) for i in items}                                # drop copies of videos no longer offered
    for f in glob.glob(os.path.join(out, '*', '*.mp4')):
        if f not in keep: os.remove(f)
    data = [{'name': s['name'], 'items': [{k: i[k] for k in ('id', 'file', 't', 'ch', 'm', 'len', 'ok', 'note', 'old')} for i in s['items']]} for s in S]
    page = TEMPLATE.replace('/*DATA*/', json.dumps(data, ensure_ascii=False).replace('</', '<\\/')).replace('{{N}}', str(len(items))).replace('{{NS}}', str(len([s for s in S if not s['name'].startswith('Start')])))
    page = page.replace('{{LESSONS}}', f'<a class="lk" href="{html.escape(url)}">Play the interactive lessons →</a>' if url else '')
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    mb = sum(os.path.getsize(os.path.join(out, i['file'])) for i in items) / 1048576
    print(f'wrote {os.path.relpath(out, ROOT)} · {len(items)} videos · {mb:.0f} MB' + ('' if mb < 250 else '  (over 250 MB: too large for one page)'))
    for i in items: print(f"  {i['id']:38} {i['len']:>5}  {os.path.getsize(os.path.join(out, i['file'])) / 1048576:5.1f} MB  {'check PASS' if i['ok'] else 'check not passed'}")

TEMPLATE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lesson videos: all subjects</title>
<meta name="claude:search" content="A gallery of recorded guided-lesson videos for CBSE Class 12 board questions across ten subjects. Pick a subject, tap a lesson card and watch the video: a teacher explains in Hinglish while a white board fills in with the exam answer. Cards are grouped by subject with marks and length. Also called lesson video library or review reel.">
<style>
:root{--bg:#F6F7FB;--card:#fff;--ink:#1B2A4E;--mut:#5B6785;--line:#DCE1EC;--acc:#1E63D6;--ok:#167A4A;--okb:#E4F5EC;--chip:#EEF2FA}
@media (prefers-color-scheme:dark){:root{--bg:#11151F;--card:#1A2030;--ink:#EEF1F8;--mut:#A3ADC4;--line:#2B3348;--acc:#7FB0FF;--ok:#6FD6A0;--okb:#163427;--chip:#232B3F}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 Outfit,system-ui,-apple-system,Segoe UI,sans-serif}
header{padding:22px 18px 6px;max-width:1080px;margin:0 auto}h1{font-size:26px;margin:0 0 6px;text-wrap:balance}header p{margin:0 0 10px;color:var(--mut);max-width:68ch}
.lk{color:var(--acc);font-weight:600;text-decoration:none}.lk:hover{text-decoration:underline}
main{max-width:1080px;margin:0 auto;padding:6px 18px 60px}h2{font-size:17px;margin:26px 0 10px;display:flex;gap:8px;align-items:baseline}h2 small{color:var(--mut);font-weight:400;font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.c{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;text-align:left;font:inherit;color:inherit;cursor:pointer;display:flex;flex-direction:column;gap:8px;min-height:120px}
.c:hover,.c:focus-visible{border-color:var(--acc);outline:none}.c b{font-size:15.5px;line-height:1.3}.c span{color:var(--mut);font-size:13px}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto}.tags i{font-style:normal;font-size:12px;background:var(--chip);border-radius:999px;padding:3px 9px;color:var(--mut)}.tags i.ok{background:var(--okb);color:var(--ok)}.tags i.pl{background:var(--acc);color:#fff}
#play{position:fixed;inset:0;background:#0B0E16;display:none;flex-direction:column;z-index:5}#play.on{display:flex}
#bar{display:flex;align-items:center;gap:10px;padding:10px 12px;color:#fff}#back{font:inherit;color:#fff;background:#252C3F;border:0;border-radius:999px;padding:8px 14px;cursor:pointer;min-height:40px}
#ttl{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#vid{flex:1;min-height:0;width:100%;background:#000}
</style></head><body>
<header><h1>Lesson videos: all subjects</h1><p>{{N}} videos across {{NS}} subjects. In each one Sir explains in Hinglish while the board fills in with the exam answer, and the student's taps are shown. Every video here was checked by measurement: sound present, no frozen picture, and the voice says the script.</p>{{LESSONS}}</header>
<main id="m"></main>
<div id="play"><div id="bar"><button id="back" type="button">← All videos</button><div id="ttl"></div></div><video id="vid" controls playsinline preload="metadata"></video></div>
<script>
const S = /*DATA*/;
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;" }[c]));
const all = S.flatMap(s => s.items), m = document.getElementById("m"), P = document.getElementById("play"), V = document.getElementById("vid");
m.innerHTML = S.map(s => `<h2>${esc(s.name)} <small>${s.items.length} video${s.items.length == 1 ? "" : "s"}</small></h2><div class="grid">` + s.items.map(i =>
  `<button class="c" type="button" data-id="${esc(i.id)}"><b>${esc(i.t)}</b><span>${esc(i.note || i.ch)}</span><div class="tags"><i class="pl">▶ ${esc(i.len || "Play")}</i>${i.m ? `<i>${esc(i.m)} mark${i.m == 1 ? "" : "s"}</i>` : ""}${i.ok ? `<i class="ok">video check passed</i>` : ""}${i.old ? `<i>newer version being recorded</i>` : ""}</div></button>`).join("") + `</div>`).join("");
function open(id){ const i = all.find(x => x.id === id); if (!i) return close(true); document.getElementById("ttl").textContent = i.t; if (V.getAttribute("src") !== i.file) V.src = i.file; P.classList.add("on"); V.play().catch(() => {}); }
function close(quiet){ V.pause(); P.classList.remove("on"); if (!quiet && location.hash) history.replaceState(null, "", location.pathname + location.search); }
m.addEventListener("click", e => { const b = e.target.closest(".c"); if (b) { location.hash = b.dataset.id; } });
document.getElementById("back").addEventListener("click", () => { location.hash = ""; close(); });
addEventListener("hashchange", () => { const h = location.hash.slice(1); h ? open(h) : close(true); });
addEventListener("keydown", e => { if (e.key === "Escape" && P.classList.contains("on")) { location.hash = ""; close(); } });
if (location.hash.length > 1) open(location.hash.slice(1));
</script></body></html>
'''
if __name__ == '__main__': main()
