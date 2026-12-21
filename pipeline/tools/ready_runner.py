#!/usr/bin/env python3
"""Watches lessons/READY-FOR-VOICE.txt (one lesson id or folder per line, appended by editing agents) and, for each new entry,
runs voice -> speech check (one retake of any clip that fails) -> build -> test.js at 390x844 and 360x640 --wrong, several lessons at once.
usage: python3 pipeline/tools/ready_runner.py <log folder> [--jobs 5] [--expect N]   (stops after N lessons, or when the file has a line STOP)"""
import os, re, subprocess, sys, time, threading, concurrent.futures as cf
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a = sys.argv[1:]; LOG = a[0]; jobs = int(a[a.index('--jobs') + 1]) if '--jobs' in a else 5; expect = int(a[a.index('--expect') + 1]) if '--expect' in a else 0
os.makedirs(LOG, exist_ok=True); READY = os.path.join(ROOT, 'lessons', 'READY-FOR-VOICE.txt'); SUM = os.path.join(LOG, 'summary.log'); lock = threading.Lock()
def run(cmd, log, env=None):
    with open(log, 'a') as f:
        f.write('$ ' + ' '.join(cmd) + '\n'); f.flush()
        r = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT, env={**os.environ, **(env or {})})
    return r.returncode
def tail(log, pat):
    t = open(log, encoding='utf8', errors='replace').read().splitlines(); m = [l for l in t if re.search(pat, l)]; return m[-1] if m else ''
def one(x):
    name = os.path.basename(x.rstrip('/')); log = os.path.join(LOG, name + '.log'); open(log, 'w').close(); res = []
    run(['python3', 'pipeline/steps/step06_voice/voice.py', x, '--cap', '600', '--batch', '5'], log)
    run(['python3', 'pipeline/steps/step06_voice/check_speech.py', x], log, {'STT_CAP': '400'})
    bad = re.findall(r'--only (\S+) --force', open(log).read().split('$ python3 pipeline/steps/step06_voice/check_speech.py')[-1])
    for clips in bad[:1]:
        run(['python3', 'pipeline/steps/step06_voice/voice.py', x, '--only', clips, '--force', '--batch', '1', '--cap', '600'], log)
        run(['python3', 'pipeline/steps/step06_voice/check_speech.py', x], log, {'STT_CAP': '400'})
    res.append('speech: ' + tail(log, r'say their words').split(': ', 1)[-1][:60])
    b = run(['python3', 'pipeline/steps/step07_build/build.py', x], log); res.append('build ' + ('ok' if b == 0 else 'FAILED'))
    for size in (['--size', '390x844'], ['--size', '360x640', '--wrong']):
        run(['node', 'pipeline/steps/step08_test/test.js', x] + size, log)
    res.append(' / '.join(l.split(':')[0] for l in open(log).read().splitlines() if re.match(r'^(PASS|FAIL) ', l))[-40:])
    with lock:
        with open(SUM, 'a') as f: f.write(f"{time.strftime('%H:%M')} {name} · " + ' · '.join(res) + '\n')
seen, futs = set(), []
with cf.ThreadPoolExecutor(jobs) as ex:
    while True:
        lines = [l.strip() for l in open(READY).read().splitlines() if l.strip()]
        for l in lines:
            if l != 'STOP' and l not in seen: seen.add(l); futs.append(ex.submit(one, l))
        if 'STOP' in lines or (expect and len(seen) >= expect): break
        time.sleep(10)
    cf.wait(futs)
with open(SUM, 'a') as f: f.write('RUNNER-DONE ' + time.strftime('%H:%M') + '\n')
