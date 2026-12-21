#!/usr/bin/env python3
"""Step 7 · build. Turns lessons/<subject>/<id>/lesson.json (+ audio durations) into a self-contained lessons/<subject>/<id>/index.html.
usage: python3 pipeline/steps/step07_build/build.py <lesson id or folder>"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import PIPE, lesson_dir, load, clips, join, mark, common_clips, COMMON_DIR
import subjects

def main():
    d = lesson_dir(sys.argv[1]); L = load(os.path.join(d, 'lesson.json'))
    if not L: sys.exit('lesson.json is missing')
    C = clips(L); dur = load(os.path.join(d, 'dur.json'), {})
    dur = {k: v for k, v in dur.items() if k in C and v and os.path.exists(os.path.join(d, 'audio', k + '.mp4'))}
    # a recording whose words changed after it was made is left out (subtitles only) until voice.py records it again
    meta = load(os.path.join(d, 'voice-meta.json'), {}) or {}
    if meta:
        sys.path.insert(0, os.path.join(PIPE, 'steps', 'step06_voice')); import voice
        now = voice.current_hashes(L); stale = [k for k in dur if meta.get(k, {}).get('hash') and meta[k]['hash'] != now.get(k)]
        for k in stale: dur.pop(k)
        if stale: print(f'words changed since recording, played as subtitles until voiced again: {", ".join(stale)}')
    cap = {k: join(v, 'hi') for k, v in C.items()}; en = {k: join(v, 'en') for k, v in C.items()}
    # the lines every lesson shares (the answer check, the fallback nudges): their words, and their one recording, copied beside the lesson's own clips
    if os.path.abspath(d) != os.path.abspath(COMMON_DIR):
        import shutil as _sh
        cdur = load(os.path.join(COMMON_DIR, 'dur.json'), {}) or {}
        for k, v in common_clips().items():
            if k in C: continue
            cap[k] = join(v, 'hi'); en[k] = join(v, 'en'); src = os.path.join(COMMON_DIR, 'audio', k + '.mp4'); to = os.path.join(d, 'audio', k + '.mp4')
            if cdur.get(k) and os.path.exists(src):
                os.makedirs(os.path.dirname(to), exist_ok=True)
                if not os.path.exists(to) or os.path.getsize(to) != os.path.getsize(src) or os.path.getmtime(to) < os.path.getmtime(src): _sh.copyfile(src, to)
                dur[k] = cdur[k]
    rd = lambda f: open(os.path.join(PIPE, 'player', f), encoding='utf8').read()
    P = subjects.profile(L.get('subject')); sub_js, sub_css = subjects.block_files(L.get('subject'))
    L = {**L, 'screen': P.get('screen') or {}}        # the subject's screen options travel with the lesson (kit.js SCREEN)
    js = '\n'.join(['"use strict";', 'const CAP = ' + json.dumps(cap, ensure_ascii=False) + ';', 'const EN = ' + json.dumps(en, ensure_ascii=False) + ';',
                    'const DUR = ' + json.dumps(dur) + ';', 'const LESSONS = ' + json.dumps([L], ensure_ascii=False).replace('</', '<\\/') + ';',
                    rd('avatar.js'), rd('engine.js'), rd('kit.js'), rd('asks.js'), rd('blocks.js'), sub_js, rd('runtime.js'), rd('app.js')])
    # the player's script must parse, or the page shows nothing: check it with node before writing the page
    import subprocess, tempfile, shutil
    if shutil.which('node'):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf8') as tf: tf.write(js)
        r = subprocess.run(['node', '--check', tf.name], capture_output=True, text=True); os.remove(tf.name)
        if r.returncode != 0: sys.exit('the player script does not parse (a broken edit in pipeline/player/?):\n' + r.stderr.strip()[-1200:])
    title = (L.get('title') or 'Lesson').replace('<', '')
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Caveat+Brush&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
{rd('player.css')}
{rd('blocks.css')}
{sub_css}
</style>
</head>
<body>
<div class="stage"><div class="phone"><div id="app"></div></div></div>
<script>
{js}
</script>
</body>
</html>
"""
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(html)
    missing = [k for k in C if k not in dur]
    mark(d, 'build', 'done', f'{len(C)} clips, {len(dur)} with audio')
    print(f'built {os.path.join(d, "index.html")} · {len(html)} bytes · {len(C)} clips · {len(dur)} with audio' + (f' · no audio yet: {len(missing)}' if missing else ''))

if __name__ == '__main__': main()
