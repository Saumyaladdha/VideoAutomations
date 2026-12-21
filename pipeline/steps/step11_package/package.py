#!/usr/bin/env python3
"""Step 11 · package. Puts a finished lesson into output/ as one numbered video folder, updates the catalogue and deletes drafts.
usage: python3 pipeline/steps/step11_package/package.py <lesson id or folder> [--keep-drafts] [--force]
Refuses unless validate, compare, voice, build, test and the video check passed, review.md says "Verdict: PASS" and
"Video verdict: PASS" (use --force only to package a draft for a demo; it is marked "draft").

output/Video NN - Class <N> <Chapter> - <Title>/
    Video NN - <Title>.mp4     the video with voice (title and chapter marks inside)
    poster.jpg                 the opening screen (for a thumbnail)
    README.md                  the question, the answer, what happens when, the checks it passed
    script.md                  what Sir says and writes, scene by scene
    interactive/index.html     the same lesson, playable in a browser (tap to answer); audio in interactive/audio/
    data/                      lesson.json (source of truth), manifest.json, question/analysis/plan, review-log.md, reviews/, checks/
A lesson keeps its number when packaged again. output/catalog.json + output/CATALOG.md list every video."""
import datetime, glob, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, lesson_dir, load, save, status, mark, clips, verdict, video_verdict

OUT = os.path.join(ROOT, 'output')
FF = os.path.join(ROOT, 'pipeline', 'node_modules', 'ffmpeg-static', 'ffmpeg')
def mmss(t): t = max(0, t or 0); return f'{int(t // 60)}:{int(t % 60):02d}'
def plain(s): return re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', re.sub(r'[{}]', '', str(s or ''))).strip()
def safe(s): return re.sub(r'\s+', ' ', re.sub(r'[/\\:*?"<>|]', '-', s)).strip(' .')
def esc(s): return re.sub(r'([=;#\\\n])', r'\\\1', str(s))

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; keep = '--keep-drafts' in sys.argv; force = '--force' in sys.argv
    d = lesson_dir(args[0]); L = load(os.path.join(d, 'lesson.json')); lid = L['id']; st = status(d)
    cat_p = os.path.join(OUT, 'catalog.json'); cat = load(cat_p, []) or []; old = next((c for c in cat if c.get('id') == lid), None)
    video = os.path.join(d, 'video', lid + '.mp4')
    if not os.path.exists(video) and old and old.get('video_file'): video = os.path.join(OUT, old['folder'], old['video_file'])   # packaged before: reuse
    vc = load(os.path.join(d, 'video', 'videocheck.json'), {}) or {}
    problems = []
    for step in ('validate', 'compare', 'voice', 'build', 'test', 'videocheck'):
        if (st.get(step) or {}).get('state') != 'done': problems.append(f'step "{step}" is not done ({(st.get(step) or {}).get("state", "not run")})')
    if verdict(d) != 'PASS': problems.append('the last "Verdict:" line of review.md is not PASS (step 9)')
    if video_verdict(d) != 'PASS': problems.append('the last "Video verdict:" line of review.md is not PASS (step 10, video-reviewer)')
    if not os.path.exists(video): problems.append('no video (run record.js)')
    if problems and not force: sys.exit('not packaged:\n  - ' + '\n  - '.join(problems) + '\nFix these, or use --force to package a draft.')
    if not os.path.exists(video): sys.exit('no video to package')

    # number and folder
    for i, c in enumerate(sorted([c for c in cat if not c.get('number')], key=lambda c: c.get('packaged_at', ''))):   # older catalogues had no numbers
        c['number'] = max([x.get('number') or 0 for x in cat]) + 1
    num = old['number'] if old else max([c.get('number') or 0 for c in cat] + [0]) + 1
    title = plain(L.get('title')) or lid; tag = f'Video {num:02d}'
    folder = safe(f'{tag} - Class {L.get("class")} {L.get("chapter")} - {title}'); vfile = safe(f'{tag} - {title}') + '.mp4'
    dst = os.path.join(OUT, folder); tmp = dst + '.new'
    shutil.rmtree(tmp, ignore_errors=True)
    for sub in ('interactive/audio', 'data/reviews', 'data/checks'): os.makedirs(os.path.join(tmp, sub))
    cp = lambda a, b: shutil.copy2(a, os.path.join(tmp, b)) if a and os.path.exists(a) else None

    # the video, with title and chapter marks; the poster
    tl = vc.get('timeline') or []; dur = (vc.get('measures') or {}).get('seconds') or 0
    marks = [e for e in tl if e['what'] in ('question', 'part', 'end')]
    meta = [';FFMETADATA1', f'title={esc(tag + " - " + title)}', f'album={esc("Physics lessons · Class " + str(L.get("class")) + " · " + str(L.get("chapter")))}', f'comment={esc(lid)}']
    for e, n in zip(marks, marks[1:] + [{'t': dur}]):
        if n['t'] > e['t']: meta += ['[CHAPTER]', 'TIMEBASE=1/1000', f'START={int(e["t"] * 1000)}', f'END={int(n["t"] * 1000)}', f'title={esc({"question": "Question", "end": "Wrap-up"}.get(e["what"], e["text"]))}']
    mf = os.path.join(tmp, 'meta.txt'); open(mf, 'w', encoding='utf8').write('\n'.join(meta) + '\n')
    # sound levelled to -16 LUFS (phone video standard; the recording comes out near -24), true peak -1.5 dB; the picture is copied untouched
    ln = 'loudnorm=I=-16:TP=-1.5:LRA=11'
    m1 = re.search(r'\{[^{}]*"input_i"[^{}]*\}', subprocess.run([FF, '-hide_banner', '-nostats', '-i', video, '-vn', '-af', ln + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr)
    if m1:
        j = json.loads(m1[0]); ln += f':measured_I={j["input_i"]}:measured_TP={j["input_tp"]}:measured_LRA={j["input_lra"]}:measured_thresh={j["input_thresh"]}:offset={j["target_offset"]}:linear=true'
    r = subprocess.run([FF, '-v', 'error', '-y', '-i', video, '-i', mf, '-map', '0', '-map_metadata', '1', '-map_chapters', '1', '-c:v', 'copy', '-af', ln, '-ar', '48000', '-c:a', 'aac', '-b:a', '128k',
                        '-movflags', '+faststart', os.path.join(tmp, vfile)], capture_output=True, text=True)
    if r.returncode != 0:
        print('  (could not level the sound or add chapter marks: copying the video as it is)'); shutil.copy2(video, os.path.join(tmp, vfile))
    os.remove(mf)
    subprocess.run([FF, '-v', 'error', '-y', '-ss', '1.5', '-i', video, '-frames:v', '1', '-q:v', '3', os.path.join(tmp, 'poster.jpg')], capture_output=True)

    # script, interactive lesson, data
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'step09_review', 'export_script.py'), d], check=False, capture_output=True)
    cp(os.path.join(d, 'script.md'), 'script.md')
    cp(os.path.join(d, 'index.html'), 'interactive/index.html')
    for f in glob.glob(os.path.join(d, 'audio', '*.mp4')): cp(f, 'interactive/audio/' + os.path.basename(f))
    cp(os.path.join(d, 'lesson.json'), 'data/lesson.json')
    for f in ('question.json', 'analysis.md', 'plan.md', 'variety.md'): cp(os.path.join(d, f), 'data/' + f)
    cp(os.path.join(d, 'review.md'), 'data/review-log.md')
    for f in sorted(glob.glob(os.path.join(d, 'review', '*.md'))): cp(f, 'data/reviews/' + os.path.basename(f))
    for f in ('validate.json', 'compare.json', 'dur.json', 'voice-meta.json', 'status.json'): cp(os.path.join(d, f), 'data/checks/' + f)
    cp(os.path.join(d, 'video', lid + '.record.json'), 'data/checks/record.json')
    for f in ('videocheck.json', 'videocheck.md'): cp(os.path.join(d, 'video', f), 'data/checks/' + f)
    cp(os.path.join(d, 'video', 'check', 'speech.json'), 'data/checks/speech.json')
    for f in sorted(glob.glob(os.path.join(d, 'video', 'check', 'sheet-*.png'))): cp(f, 'data/checks/video-' + os.path.basename(f))
    for rep in glob.glob(os.path.join(d, 'test', '*', 'report.json')):
        t = os.path.basename(os.path.dirname(rep)); cp(rep, f'data/checks/test-{t}.json')
        for sh in sorted(glob.glob(os.path.join(os.path.dirname(rep), 'sheet*.png'))): cp(sh, f'data/checks/screens-{t}-{os.path.basename(sh)}')

    # README
    Q = load(os.path.join(d, 'question.json'), {}) or {}; M = vc.get('measures') or {}
    qtext = plain((L.get('question') or {}).get('text') or Q.get('text')); ans = plain(Q.get('answer'))
    asks = [sc['ask'].get('kind') for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')]
    rv = open(os.path.join(d, 'review.md'), encoding='utf8').read() if os.path.exists(os.path.join(d, 'review.md')) else ''
    rounds = len(re.findall(r'^## Round \d+', rv, re.M)); vrounds = len(re.findall(r'^## Video review', rv, re.M))
    sp = [r.get('score') for r in (vc.get('speech') or {}).values() if r.get('score') is not None]
    status_word = 'final' if not problems else 'DRAFT (not all checks passed)'
    src = (L.get('source') or {}).get('label') or 'Practice question'
    rd = [f'# {tag} · {title}', '',
          f'Class {L.get("class")} · {L.get("subject", "Physics")} · {L.get("chapter")} · {L.get("marks")} marks · {src}  ',
          f'{mmss(dur)} · phone portrait {M.get("picture", "").split(" ")[-1]} · Hinglish voice, English on screen · {status_word}', '',
          f'▶ **Watch:** [{vfile}](<{vfile}>)  ·  **Try it yourself:** [interactive/index.html](interactive/index.html)  ·  **Thumbnail:** [poster.jpg](poster.jpg)', '',
          '## The question', '', qtext, '']
    if ans: rd += [f'**Answer:** {ans}', '']
    rd += ['## What happens in the video', '', '| Time | |', '|---|---|'] + [f'| {e["at"]} | {e["text"]} |' for e in tl] + ['']
    rd += [f'The student answers {len(asks)} asks: {", ".join(asks)}. Sir explains before each one and gives the reason after.', '']
    rd += ['## Checks it passed', '', '| Check | Result |', '|---|---|',
           f'| Physics, script and teaching (content-reviewer) | {verdict(d) or "not reviewed"} after {rounds} review round{"s" if rounds != 1 else ""} |',
           f'| Screens at 3 sizes (test.js + screen-reviewer) | {(st.get("test") or {}).get("state", "?")} · {verdict(d) or "?"} |',
           f'| Video measured (videocheck.py) | {vc.get("result", "?")} · {len(vc.get("errors", []))} errors · {len(vc.get("warnings", []))} warnings |',
           f'| Voice says the script (speech check) | {M.get("speech_checked", "not run")}' + (f', lowest {min(sp):.2f}' if sp else '') + ' |',
           f'| Video watched frame by frame (video-reviewer) | {video_verdict(d) or "not reviewed"}' + (f' after {vrounds} round{"s" if vrounds != 1 else ""}' if vrounds else '') + ' |', '']
    rd += ['## Files', '', '| File | What |', '|---|---|', f'| `{vfile}` | the video, with voice; chapter marks inside |', '| `poster.jpg` | the opening screen |',
           '| `script.md` | what Sir says and writes, scene by scene |', '| `interactive/index.html` | the same lesson, playable in a browser: tap to answer |',
           '| `data/lesson.json` | the lesson data everything is built from |', '| `data/review-log.md`, `data/reviews/` | every review round and what was fixed |',
           '| `data/checks/` | test reports, screen sheets, video check, speech check, recording log |', '',
           f'Lesson id `{lid}` · packaged {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}', '']
    open(os.path.join(tmp, 'README.md'), 'w', encoding='utf8').write('\n'.join(rd))

    man = {'number': num, 'id': lid, 'title': title, 'class': L.get('class'), 'subject': L.get('subject'), 'chapter': L.get('chapter'), 'marks': L.get('marks'), 'source': L.get('source'),
           'question': qtext, 'answer': ans, 'status': 'final' if not problems else 'draft', 'packaged_at': datetime.datetime.now().isoformat(timespec='seconds'),
           'video': {'file': vfile, 'seconds': dur, 'picture': M.get('picture'), 'sound': M.get('sound')}, 'voice': {'clips': len(clips(L)), 'speech_checked': M.get('speech_checked')},
           'asks': asks, 'sections': [s.get('title') for s in L.get('sections', [])], 'timeline': tl,
           'checks': {k: (st.get(k) or {}).get('state') for k in ('validate', 'compare', 'voice', 'build', 'test', 'review', 'video', 'videocheck')} | {'review_verdict': verdict(d), 'video_verdict': video_verdict(d)}}
    man['files'] = sorted(os.path.relpath(os.path.join(r, f), tmp) for r, _, fs in os.walk(tmp) for f in fs) + ['data/manifest.json']
    save(os.path.join(tmp, 'data', 'manifest.json'), man)

    # swap in the new folder; remove this lesson's old folder (renamed title, or the old class-N layout)
    if old and old.get('folder') and os.path.normpath(os.path.join(OUT, old['folder'])) != os.path.normpath(dst):
        p = os.path.join(OUT, old['folder'])
        if os.path.isdir(p) and os.path.commonpath([p, OUT]) == OUT: shutil.rmtree(p)
    shutil.rmtree(dst, ignore_errors=True); os.rename(tmp, dst)
    for p in sorted(glob.glob(os.path.join(OUT, 'class-*', '**', ''), recursive=True), key=len, reverse=True):   # empty leftovers of the old layout
        if os.path.isdir(p) and not os.listdir(p): os.rmdir(p)

    cat = [c for c in cat if c.get('id') != lid] + [{'number': num, 'id': lid, 'title': title, 'class': L.get('class'), 'chapter': L.get('chapter'), 'marks': L.get('marks'),
           'status': man['status'], 'packaged_at': man['packaged_at'], 'video_seconds': dur, 'asks': asks, 'folder': folder, 'video_file': vfile,
           'review': verdict(d), 'video_review': video_verdict(d)}]
    cat.sort(key=lambda c: c['number']); save(cat_p, cat)
    rows = ['# Physics lesson videos', '', 'Each video has its own folder with the MP4, a README (question, answer, what happens when, checks passed), the script and the interactive lesson.', '',
            '| # | Video | Class | Chapter | Marks | Length | Student asks | Checks | Status |', '|---|---|---|---|---|---|---|---|---|']
    for c in cat:
        ok = lambda v: '✓' if v == 'PASS' else '✗'
        rows.append(f'| {c["number"]:02d} | [{c["title"]}](<{c["folder"]}/{c.get("video_file", "")}>) · [about](<{c["folder"]}/README.md>) | {c.get("class")} | {c.get("chapter")} | {c.get("marks")} | {mmss(c.get("video_seconds"))} | {" · ".join(c.get("asks") or [])} | {ok(c.get("review"))} lesson review · {ok(c.get("video_review"))} video review | {c.get("status")} |')
    open(os.path.join(OUT, 'CATALOG.md'), 'w', encoding='utf8').write('\n'.join(rows) + '\n')

    if not keep:   # drafts: single screenshots, video frames; the lesson's own copy of the video (the packaged one is reused if needed).
        # Never audio/raw: those takes are the voice masters; voice.py needs them (or the .mp4) to know a clip is already recorded.
        for f in glob.glob(os.path.join(d, 'test', '*', '[0-9][0-9]_*.png')) + glob.glob(os.path.join(d, 'video', 'frames', '*')): os.remove(f)
        shutil.rmtree(os.path.join(d, 'video', 'check', 'frames'), ignore_errors=True)
        for t in glob.glob(os.path.join(d, 'video', '*.frames.tmp')): shutil.rmtree(t, ignore_errors=True)
        for f in glob.glob(os.path.join(d, 'video', '*.mp4')): os.remove(f)
    mark(d, 'package', 'done' if not problems else 'draft', os.path.relpath(dst, ROOT))
    print(f'packaged {lid} → output/{folder}/' + ('  (DRAFT: ' + '; '.join(problems) + ')' if problems else ''))

if __name__ == '__main__': main()
