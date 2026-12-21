#!/usr/bin/env python3
"""Step 10b · video check. Measures the recorded video and prepares what the video-reviewer agent looks at.

usage: python3 pipeline/steps/step10_video/videocheck.py <lesson id or folder> [--no-speech] [--redo-speech]
  --no-speech     skip the speech check (no Gemini request)
  --redo-speech   transcribe every clip again, even the ones already checked

Reads  lessons/<subject>/<id>/: video/<id>.mp4, video/<id>.record.json, lesson.json, voice-meta.json, audio/*.mp4
Writes lessons/<subject>/<id>/video/check/:
  frames/NN_m-ss_<what>.jpg   one frame at every moment that matters: the question screen, the end of every voice
                              line (what the board shows after Sir says it), every ask before and after the answer, the end card
  sheet-N.png                 those frames, 8 to a sheet, each captioned with the time and what Sir just said
  speech.json                 what the voice really says, clip by clip (Gemini transcription), against the script
  videocheck.json / videocheck.md   every measurement, the timeline, errors and warnings, Result PASS or FIX
and videocheck: done | failed in status.json.

Errors (Result FIX): no sound track, wrong picture size, recording not finished, an ask not answered, a black screen,
  a voice line cut off, dead air of 8 s or more, a clip whose words clearly differ from the script (similarity < 0.6).
Warnings (the video-reviewer judges them): picture frozen 12 s or more, 5-8 s of silence between lines, a pause of
  1.5 s or more inside a line, a clip 5 dB louder or quieter than the others, voice much too fast or slow, a clip
  whose words partly differ (similarity < 0.85), the peak level near clipping, audio and picture slipping apart.

The speech check sends the lesson's own voice clips (made by Gemini TTS) to Gemini for transcription: one request per
10 clips, only for clips not checked before (by audio hash), at most 60 requests a day (~/.config/physics-pipeline/stt-count.json).
The API key comes from GEMINI_API_KEY or ~/.config/physics-pipeline/gemini.key and is never printed."""
import base64, datetime, difflib, hashlib, html, json, os, re, shutil, statistics, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import ROOT, lesson_dir, load, save, mark, clips

FF = os.path.join(ROOT, 'pipeline', 'node_modules', 'ffmpeg-static', 'ffmpeg')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CFG = os.path.expanduser('~/.config/physics-pipeline')
MODEL = 'gemini-flash-latest'; STT_CAP = int(os.environ.get('STT_CAP') or 60); BATCH = 10   # env STT_CAP raises the day's limit
SIZE = (780, 1688)
ODD_WPS = (1.44, 4.18)                 # same limits as voice.py: words per second outside this is a bad take

def mmss(t): t = max(0, t); return f'{int(t // 60)}:{int(t % 60):02d}'
def plain(s): return re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', re.sub(r'[{}]', '', str(s or ''))).strip()
def ff(args): return subprocess.run([FF, '-hide_banner', '-nostats'] + args, capture_output=True, text=True)

# ---------------------------------------------------------------- the timeline: what happens when, from the recording log
def timeline(L, R):
    sec_of, title = {}, {}
    for i, sec in enumerate(L.get('sections', [])):
        for sc in sec.get('scenes', []): sec_of[sc['id']] = i; title[i] = sec.get('title') or f'Part {i + 1}'
    asks = {sc['id']: sc['ask'] for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')}
    cl = R.get('clips', []); ans = R.get('answers', []); out = [{'t': 0.0, 'what': 'question', 'text': 'Question screen, Sir reads the intro'}]
    for a in ans:
        if a['kind'] == 'start': out.append({'t': a['at'], 'what': 'start', 'text': 'Student taps "Solve with Sir"'})
    seen = set()
    for c in cl:
        base = c['id'].split('_')[0]
        if base in sec_of and sec_of[base] not in seen:
            seen.add(sec_of[base]); out.append({'t': c['start'], 'what': 'part', 'text': f'Part {sec_of[base] + 1} · {title[sec_of[base]]}'})
        if c['id'] in asks:
            a = asks[c['id']]; out.append({'t': round(c['start'] + c['played'], 2), 'what': 'ask', 'scene': c['id'], 'kind': a.get('kind'), 'text': f'Ask ({a.get("kind")}): {plain(a.get("prompt"))}'})
        if c['id'] == 'end': out.append({'t': c['start'], 'what': 'end', 'text': f'End: {plain((L.get("end") or {}).get("title")) or "wrap-up"}'})
    n = 0
    for a in ans:
        if a['kind'] == 'start': continue
        ask = asks.get(a['scene'], {}); n += 1
        DONE = {'examine': 'marks every line of the copy', 'order': 'writes the exam lines in order', 'sort': 'sorts every card', 'estimate': 'locks a guess', 'circuit': 'builds the circuit',
                'aim': 'finds the angle', 'lightning': 'finishes the lightning round'}
        if a['value'] == 'plan':
            right = DONE.get(a['kind'].split('+')[0], 'answers')
            if a['kind'].endswith('+bet'): right = next((plain(o.get('t')) for o in ask.get('options', []) if o.get('ok')), 'answers') + ', and says how sure'
            out.append({'t': a['at'], 'what': 'answer', 'scene': a['scene'], 'text': f'Student {right}' if a['kind'] != 'mcq+bet' else f'Student answers: {right}'}); continue
        if a['kind'] == 'slider':
            st = ask.get('states') or []; v = a['value']; right = plain(st[v].get('label')) if isinstance(v, int) and 0 <= v < len(st) else str(v)
        else: right = next((plain(o.get('t')) for o in ask.get('options', []) if o.get('ok') or o.get('v') == a['value']), str(a['value']))
        out.append({'t': a['at'], 'what': 'answer', 'scene': a['scene'], 'text': f'Student answers: {right}'})
    out.sort(key=lambda e: (e['t'], ['question', 'start', 'part', 'ask', 'answer', 'end'].index(e['what'])))
    for e in out: e['t'] = round(e['t'], 2); e['at'] = mmss(e['t'])
    return out

def saying(R, t):
    """(clip id, text) of the voice line playing at t, or the last one that ended before t."""
    best = None
    for c in R.get('clips', []):
        if c['start'] <= t: best = c
    return (best['id'], best.get('text', '')) if best else ('', '')

# ---------------------------------------------------------------- speech check
# Devanagari -> Roman letters (rough, enough to compare by sound: the transcriber sometimes answers in Devanagari)
_V = dict(zip('अआइईउऊऋएऐओऔऑऍ', 'a aa i ee u oo ri e ai o au o e'.split()))
_M = dict(zip('ािीुूृेैोौॉॅ', 'aa i ee u oo ri e ai o au o e'.split()))
_C = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह', 'k kh g gh n ch chh j jh n t th d dh n t th d dh n p ph b bh m y r l v sh sh s h'.split()))
_NUK = {'क': 'q', 'ख': 'kh', 'ग': 'g', 'ज': 'z', 'ड': 'd', 'ढ': 'dh', 'फ': 'f', 'य': 'y'}   # ड़ is typed d in Hinglish (pakda, badi)
_PRE = {'क़': 'क़', 'ख़': 'ख़', 'ग़': 'ग़', 'ज़': 'ज़', 'ड़': 'ड़', 'ढ़': 'ढ़', 'फ़': 'फ़', 'य़': 'य़'}
def roman(s):
    for a, b in _PRE.items(): s = s.replace(a, b)
    out, i = [], 0
    while i < len(s):
        ch = s[i]; nx = s[i + 1] if i + 1 < len(s) else ''
        if ch in _C:
            c = _C[ch]
            if nx == '़': c = _NUK.get(ch, c); i += 1; nx = s[i + 1] if i + 1 < len(s) else ''
            if nx in _M: out.append(c + _M[nx]); i += 2; continue
            if nx == '्': out.append(c); i += 2; continue
            out.append(c + 'a'); i += 1; continue
        if ch in _V: out.append(_V[ch])
        elif ch in 'ंँ': out.append('n')
        elif ch == 'ः': out.append('h')
        elif '०' <= ch <= '९': out.append(str(ord(ch) - ord('०')))
        elif ch == '।': out.append('.')
        elif ch not in '़्': out.append(ch)
        i += 1
    return ''.join(out)

def key_of(w):
    "A spelling-free sound skeleton of a word: phir/fir, hai/he, nikalni/nikaalni all match."
    if w[0].isdigit(): return w
    w = re.sub(r'(.)\1+', r'\1', w.replace('ph', 'f').replace('w', 'v').replace('z', 'j').replace('q', 'k').replace('x', 'ks'))
    k = re.sub(r'(.)\1+', r'\1', w[0] + re.sub(r'[aeiouyh]', '', w[1:]))
    return ALIAS.get(k, k)
ALIAS = {'mn': 'm'}                  # me / mein / men ("in") are one word to the ear
# number words (English and Hindi) count the same as digits, on both sides
NUM = {key_of(w): str(n) for n, w in list(enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()))
       + list(zip(range(1, 11), 'ek do teen chaar paanch chhe saat aath nau das'.split()))}
SYM = {'/': ' by ', '+': ' plus ', '×': ' into ', '%': ' percent ', '°': ' degree '}
def toks(s):
    s = roman(s or '').lower()
    for a, b in SYM.items(): s = s.replace(a, b)
    return re.findall(r'[a-z]+|\d+(?:\.\d+)?', s)

# A number that Sir says in Hindi words ("nabbe hazaar", "unnees sau navaasi", "dedh") comes back from the transcriber as digits
# ("90 000", "1989", "1.5"). Such a stretch is taken as said correctly: the words on one side are all number words and the other
# side is all digits. (Limit: the VALUE is not compared, so a wrong number spoken in place of the right one is not caught here.)
NUMW = set("""shunya ek do teen chaar char paanch panch chhe chhah saat aath nau das gyaarah gyarah baarah barah terah chaudah pandrah solah satrah
 athaarah atharah unnees unnis bees ikkees ikkis baees bais teis teees chaubees pachchees pachees chhabbees sattaees atthaees untees tees ikattees
 battees taintees chauntees paintees chhattees saintees adtees untaalees chaalees chalis iktaalees bayaalees taintaalees chavaalees paintaalees
 chhiyaalees saintaalees adtaalees unchaas pachaas pachas ikyaavan baavan tirpan chauvan pachpan chhappan sattaavan atthaavan unsath saath sath
 iksath baasath tirsath chaunsath painsath chhiyaasath sadsath adsath unhattar sattar ikhattar bahattar tihattar chauhattar pachhattar chhihattar
 satattar athattar unaasi assi ikyaasi bayaasi tiraasi chauraasi pachaasi chhiyaasi sattaasi atthaasi navaasi nabbe ikyaanve baanve tiraanve
 chauraanve pachaanve chhiyaanve sattaanve atthaanve ninyaanve sau hazaar hajaar hazar lakh laakh crore karod dedh dhai adhai aadha adha sava paune
 saadhe sadhe point minus is to by and third half fourth quarter hundred thousand million i ii iii iv v vi vii viii ix x
 one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty
 fifty sixty seventy eighty ninety""".split())
def _numbers(E, H):
    "True if E (words of the script) are all number words and H (what was heard) is all digits or number words, with a digit on one side."
    num = lambda w: w[0].isdigit() or w in NUMW
    return bool(E or H) and all(num(w) for w in E) and all(num(w) for w in H) and any(w[0].isdigit() for w in E + H)

def compare_words(expected, heard):
    "(similarity 0-1 of the two sound skeletons, letter by letter; the word differences, for people to read)."
    E, H = toks(expected), toks(heard)
    for op, i1, i2, j1, j2 in reversed(difflib.SequenceMatcher(None, [NUM.get(key_of(w), key_of(w)) for w in E], [NUM.get(key_of(w), key_of(w)) for w in H], autojunk=False).get_opcodes()):
        if op != 'equal' and _numbers(E[i1:i2], H[j1:j2]): del E[i1:i2]; del H[j1:j2]          # a number in words against the same stretch in digits
        elif op == 'delete' and all(w in ('is', 'to') for w in E[i1:i2]): del E[i1:i2]             # "is to" of a ratio, written ":" by the transcriber
    ke, kh = [NUM.get(key_of(w), key_of(w)) for w in E], [NUM.get(key_of(w), key_of(w)) for w in H]
    score = difflib.SequenceMatcher(None, ''.join(ke), ''.join(kh), autojunk=False).ratio(); diffs = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ke, kh, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and difflib.SequenceMatcher(None, ''.join(ke[i1:i2]), ''.join(kh[j1:j2])).ratio() >= 0.75): continue
        diffs.append({'replace': 'said instead', 'delete': 'missing', 'insert': 'extra'}[op] + ': ' + (f'"{" ".join(E[i1:i2])}"' if i2 > i1 else '') + (' → ' if op == 'replace' else '') + (f'"{" ".join(H[j1:j2])}"' if j2 > j1 else ''))
    return round(score, 3), diffs

def api_key():
    k = os.environ.get('GEMINI_API_KEY')
    p = os.path.join(CFG, 'gemini.key')
    if not k and os.path.exists(p): k = open(p).read().strip()
    return k

def count_today(add=0):
    p = os.path.join(CFG, 'stt-count.json'); d = load(p, {}) or {}; day = datetime.date.today().isoformat()
    if add: d = {day: d.get(day, 0) + add}; os.makedirs(CFG, exist_ok=True); save(p, d)
    return d.get(day, 0)

PROMPT = ('You will hear {n} short audio clips of a teacher speaking Hinglish (Hindi mixed with English). '
          'Each clip comes right after its label. Transcribe each clip exactly as spoken, word for word, using ONLY Roman (Latin) letters, '
          'never Devanagari: Hindi words the way Indians type Hinglish (e.g. "ye question hai"), English words in normal English spelling, numbers as digits. '
          'Do not correct, complete, translate or summarise. If a word is unclear write [?]. If a clip has no speech write "".'
          ' Return one item per clip, in the same order, with the clip label exactly as given.')

def transcribe(batch, key):
    parts = [{'text': PROMPT.format(n=len(batch))}]
    for k, p in batch:
        mp3 = subprocess.run([FF, '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-b:a', '32k', '-f', 'mp3', 'pipe:1'], capture_output=True).stdout
        parts += [{'text': f'Clip {k}:'}, {'inline_data': {'mime_type': 'audio/mp3', 'data': base64.b64encode(mp3).decode()}}]
    body = {'contents': [{'role': 'user', 'parts': parts}], 'generationConfig': {'temperature': 0, 'responseMimeType': 'application/json',
            'responseSchema': {'type': 'ARRAY', 'items': {'type': 'OBJECT', 'properties': {'clip': {'type': 'STRING'}, 'text': {'type': 'STRING'}}, 'required': ['clip', 'text']}}}}
    req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent', data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
    with urllib.request.urlopen(req, timeout=300) as r: d = json.load(r)
    txt = ''.join(p.get('text', '') for p in d['candidates'][0]['content']['parts'] if not p.get('thought'))
    items = json.loads(txt); lab = lambda x: re.sub(r'^clip\s*', '', str(x.get('clip', '')).strip().lower()).rstrip(':').strip()
    got = {lab(x): x.get('text', '') for x in items}
    out = {k: got.get(k.lower()) for k, _ in batch}
    if len(items) == len(batch): out = {k: (v if v is not None else items[i].get('text', '')) for i, (k, v) in enumerate(out.items())}   # same count: match by position
    return out

def speech_check(d, L, redo, skip=()):
    # skip: clips to leave out (check_speech.py leaves out a recording of an older script, so no request is spent on it)
    C = clips(L); p = os.path.join(d, 'video', 'check', 'speech.json'); old = {} if redo else (load(p, {}) or {}); res, todo = {}, []
    for k, sents in C.items():
        f = os.path.join(d, 'audio', k + '.mp4')
        if not os.path.exists(f) or k in skip: continue
        h = hashlib.sha1(open(f, 'rb').read()).hexdigest()[:16]; exp = ' '.join(s.get('hi', '') for s in sents)
        if old.get(k, {}).get('hash') == h and old[k].get('heard') is not None: res[k] = old[k]
        else: res[k] = {'hash': h, 'expected': exp, 'heard': None}; todo.append((k, f))
    note = ''
    if todo:
        key = api_key()
        if not key: note = 'no Gemini key: speech not checked'
        else:
            for i in range(0, len(todo), BATCH):
                if count_today() >= STT_CAP: note = f'daily cap of {STT_CAP} transcription requests reached: {len(todo) - i} clips not checked'; break
                b = todo[i:i + BATCH]
                try: got = transcribe(b, key); count_today(1)
                except urllib.error.HTTPError as e: note = f'transcription failed: HTTP {e.code} {e.reason}'; break
                except Exception as e: note = f'transcription failed: {type(e).__name__}'; break
                for k, _ in b:
                    if got.get(k) is not None: res[k]['heard'] = got[k]
                print(f'  speech: transcribed {min(i + BATCH, len(todo))} of {len(todo)} clips')
    for k, r in res.items():
        if r.get('heard') is not None: r['score'], r['diffs'] = compare_words(r['expected'], r['heard'])
    save(p, res); return res, note

# ---------------------------------------------------------------- frames and contact sheets
def frames(d, R, tl, dur):
    out = os.path.join(d, 'video', 'check'); fd = os.path.join(out, 'frames')
    shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    for f in os.listdir(out):
        if f.startswith('sheet-'): os.remove(os.path.join(out, f))
    ev = [(1.5, 'question', 'Question screen')]
    for e in tl:
        if e['what'] == 'start': ev.append((e['t'] + 2.5, 'lesson-starts', 'Just after "Solve with Sir"'))
        if e['what'] == 'ask': ev.append((e['t'] + 1.2, 'ask-' + e['scene'], e['text']))
        if e['what'] == 'answer': ev.append((e['t'] + 1.8, 'answered-' + e['scene'], e['text']))
    for c in R.get('clips', []):
        ev.append((c['start'] + c['played'] - 0.25, 'after-' + c['id'], f'End of voice line {c["id"]}'))
        if c['id'] == 'end':   # the closing line writes the remember points one by one: three frames inside it
            for f, w in ((0.3, 'a'), (0.55, 'b'), (0.8, 'c')): ev.append((c['start'] + c['played'] * f, f'end-{w}', f'During the end line ({int(f * 100)}%)'))
        elif c['played'] > 12: ev.append((c['start'] + c['played'] / 2, 'mid-' + c['id'], f'Middle of voice line {c["id"]}'))   # long lines: check the board keeps up
    ev.append((dur - 0.8, 'end-card', 'Last frame'))
    ev.sort(); keep = []
    for t, w, txt in ev:
        if 0 <= t < dur and not (keep and t - keep[-1][0] < 0.6): keep.append((t, w, txt))
    shots = []
    for i, (t, w, txt) in enumerate(keep, 1):
        name = f'{i:02d}_{int(t // 60)}-{int(t % 60):02d}_{w}.jpg'
        ff(['-y', '-ss', f'{t:.2f}', '-i', os.path.join(d, 'video', os.path.basename(d) + '.mp4'), '-frames:v', '1', '-vf', 'scale=390:-2', '-q:v', '3', os.path.join(fd, name)])
        cid, said = saying(R, t)
        shots.append({'file': 'frames/' + name, 't': round(t, 2), 'at': mmss(t), 'what': txt, 'clip': cid, 'sir': said})
    sheets = []
    for s in range(0, len(shots), 8):
        grp = shots[s:s + 8]; n = len(sheets) + 1
        cells = ''.join(f'<div class=c><img src="{html.escape(x["file"])}"><b>{x["at"]} · #{s + j + 1} · {html.escape(x["what"])}</b><i>Sir ({html.escape(x["clip"])}): …{html.escape(x["sir"][-150:])}</i></div>' for j, x in enumerate(grp))
        page = os.path.join(out, f'sheet-{n}.html')
        open(page, 'w', encoding='utf8').write('<meta charset=utf8><style>body{margin:0;padding:12px;background:#555;font:13px/1.3 -apple-system,Helvetica,Arial;width:1256px}'
            '.c{display:inline-block;vertical-align:top;width:300px;margin:4px;background:#fff;padding:4px;box-sizing:border-box}img{width:292px;display:block;border:1px solid #ccc}'
            'b{display:block;margin:4px 0 2px}i{display:block;color:#444;font-style:normal;height:64px;overflow:hidden}</style>' + cells)
        png = os.path.join(out, f'sheet-{n}.png')
        if os.path.exists(CHROME):
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--screenshot={png}', '--window-size=1280,1520', 'file://' + page], capture_output=True, timeout=90)
        os.remove(page)
        if os.path.exists(png): sheets.append({'file': f'sheet-{n}.png', 'frames': f'#{s + 1}–#{s + len(grp)}', 'from': grp[0]['at'], 'to': grp[-1]['at']})
    return shots, sheets

# ---------------------------------------------------------------- main
def main():
    a = sys.argv[1:]; d = lesson_dir([x for x in a if not x.startswith('--')][0]); lid = os.path.basename(d)
    L = load(os.path.join(d, 'lesson.json')); mp4 = os.path.join(d, 'video', lid + '.mp4'); R = load(os.path.join(d, 'video', lid + '.record.json'), {}) or {}
    E, W, M = [], [], {}
    if not os.path.exists(mp4) or not R: sys.exit(f'no video or record log in {d}/video: run record.js first')
    os.makedirs(os.path.join(d, 'video', 'check'), exist_ok=True)
    print(f'video check · {lid}')
    # 1. streams, size, duration
    info = ff(['-i', mp4]).stderr
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', info); dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0
    v = re.search(r'Video: (\w+).*?, (\d+)x(\d+)', info); au = re.search(r'Audio: (\w+)[^,\n]*, (\d+) Hz', info)
    M['length'] = mmss(dur); M['seconds'] = round(dur, 2); M['picture'] = f'{v[1]} {v[2]}x{v[3]}' if v else 'none'; M['sound'] = f'{au[1]} {au[2]} Hz' if au else 'none'
    M['size_MB'] = round(os.path.getsize(mp4) / 1048576, 1)
    if not au: E.append('no sound track')
    if not v or (int(v[2]), int(v[3])) != SIZE: E.append(f'picture is {M["picture"]}, expected {SIZE[0]}x{SIZE[1]}')
    if not R.get('finished'): E.append('the recording did not finish (record.json finished: false)')
    if abs(dur - (R.get('duration') or 0)) > 1.5: W.append(f'video length {dur:.1f} s differs from the recorder\'s {R.get("duration")} s')
    if dur < 90 or dur > 600: W.append(f'length {mmss(dur)} is outside 1:30–10:00')
    for w in R.get('warnings', []): W.append('recorder: ' + w)
    # 2. asks answered
    asks = [sc['id'] for sec in L.get('sections', []) for sc in sec.get('scenes', []) if sc.get('ask')]
    done = {x['scene'] for x in R.get('answers', [])}
    for s in asks:
        if s not in done: E.append(f'ask {s} was never answered in the video')
    if '(question)' not in done: E.append('"Solve with Sir" was never tapped')
    # 3. picture and sound in one pass
    an = ff(['-i', mp4, '-vf', 'blackdetect=d=0.4:pix_th=0.10,freezedetect=n=0.002:d=12', '-af', 'silencedetect=n=-45dB:d=1.5,volumedetect,ebur128=framelog=quiet', '-f', 'null', '-']).stderr
    blacks = [(float(a), float(b)) for a, b in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', an)]
    for b0, b1 in blacks: E.append(f'black screen {mmss(b0)}–{mmss(b1)} ({b1 - b0:.1f} s)')
    fs = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', an)]; fe = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', an)] + [dur] * 9
    t_start = next((x['at'] for x in R.get('answers', []) if x['kind'] == 'start'), 0)
    for f0, f1 in zip(fs, fe):
        if f1 <= t_start + 1: continue        # the question screen stands still while Sir reads the intro: that is fine
        cid, said = saying(R, f0 + 1)
        W.append(f'picture does not move {mmss(f0)}–{mmss(f1)} ({f1 - f0:.0f} s) while Sir says {cid}: "{said[:90]}…"')
    M['mean_volume_dB'] = float((re.search(r'mean_volume: (-?[\d.]+)', an) or [0, 0])[1]); M['max_volume_dB'] = float((re.search(r'max_volume: (-?[\d.]+)', an) or [0, 0])[1])
    lu = re.search(r'I:\s+(-?[\d.]+) LUFS', an); M['loudness_LUFS'] = float(lu[1]) if lu else None
    if M['loudness_LUFS'] is not None and not -30 <= M['loudness_LUFS'] <= -10: W.append(f'loudness {M["loudness_LUFS"]} LUFS is far from normal speech (package.py levels it to -16 LUFS, but check the voice clips)')
    if M['max_volume_dB'] > -0.3: W.append(f'peak level {M["max_volume_dB"]} dB: near clipping')
    if M['mean_volume_dB'] < -32: W.append(f'mean level {M["mean_volume_dB"]} dB: quiet')
    cl = R.get('clips', [])
    sil = [(float(a), float(b)) for a, b in re.findall(r'silence_start: (-?[\d.]+)[\s\S]*?silence_end: ([\d.]+)', an)]
    for s0, s1 in sil:
        for c in cl:
            if c['start'] + 0.3 < s0 and s1 < c['start'] + c['played'] - 0.3: W.append(f'a {s1 - s0:.1f} s pause inside voice line {c["id"]} at {mmss(s0)}')
    # 4. gaps between voice lines (dead air)
    gaps = []
    for c0, c1 in zip(cl, cl[1:]):
        g = c1['start'] - (c0['start'] + c0['played']); gaps.append(g)
        if c1['id'].split('_')[0] == c0['id'].split('_')[0] and '_' in c1['id']:     # an ask: the student is answering (sorting, dragging, ordering)
            if g >= 20: W.append(f'{g:.1f} s for the student to answer {c0["id"]} at {mmss(c0["start"] + c0["played"])}: check the ask is not too long in the video')
            continue
        if g >= 8: E.append(f'{g:.1f} s of dead air between {c0["id"]} and {c1["id"]} at {mmss(c0["start"] + c0["played"])}')
        elif g >= 5: W.append(f'{g:.1f} s of silence between {c0["id"]} and {c1["id"]} at {mmss(c0["start"] + c0["played"])}')
    if cl and dur - (cl[-1]['start'] + cl[-1]['played']) > 6: W.append(f'the video runs {dur - cl[-1]["start"] - cl[-1]["played"]:.1f} s past the last voice line')
    M['voice_lines_in_video'] = len(cl); M['longest_gap_s'] = round(max(gaps), 1) if gaps else 0
    for c in cl:
        if c.get('cut'): E.append(f'voice line {c["id"]} was cut off ({c.get("why")}) at {mmss(c["start"] + c["played"])}')
        if abs(c.get('slipMs', 0)) > 250: W.append(f'voice line {c["id"]} slips {c["slipMs"]} ms against the picture')
    # 5. every clip: level and pace
    lv = {}
    for f in sorted(os.listdir(os.path.join(d, 'audio'))):
        if f.endswith('.mp4'):
            mv = re.search(r'mean_volume: (-?[\d.]+)', ff(['-i', os.path.join(d, 'audio', f), '-af', 'volumedetect', '-f', 'null', '-']).stderr)
            if mv: lv[f[:-4]] = float(mv[1])
    if len(lv) >= 3:
        med = statistics.median(lv.values())
        for k, x in lv.items():
            if abs(x - med) >= 5: W.append(f'clip {k} is {abs(x - med):.1f} dB {"louder" if x > med else "quieter"} than the others')
    meta = load(os.path.join(d, 'voice-meta.json'), {}) or {}
    for k, x in meta.items():
        if isinstance(x, dict) and x.get('wps') and not ODD_WPS[0] <= x['wps'] <= ODD_WPS[1]: W.append(f'clip {k}: {x["wps"]} words/s, much too {"slow" if x["wps"] < ODD_WPS[0] else "fast"}')
    # 6. speech
    sp, note = ({}, 'skipped (--no-speech)') if '--no-speech' in a else speech_check(d, L, '--redo-speech' in a)
    if note: W.append('speech check: ' + note)
    checked = {k: r for k, r in sp.items() if r.get('score') is not None}
    for k, r in sorted(checked.items(), key=lambda x: x[1]['score']):
        if r['score'] < 0.6: E.append(f'clip {k}: the voice does not say the script (similarity {r["score"]}): ' + '; '.join(r['diffs'][:4]))
        elif r['score'] < 0.85: W.append(f'clip {k}: words partly differ (similarity {r["score"]}): ' + '; '.join(r['diffs'][:4]))
    M['speech_checked'] = f'{len(checked)} of {len(clips(L))} clips' + (f', median similarity {statistics.median(r["score"] for r in checked.values()):.2f}' if checked else '')
    # 7. timeline + frames
    tl = timeline(L, R); shots, sheets = frames(d, R, tl, dur)
    res = 'PASS' if not E else 'FIX'
    rep = {'lesson': lid, 'checked_at': datetime.datetime.now().isoformat(timespec='seconds'), 'result': res, 'errors': E, 'warnings': W, 'measures': M,
           'timeline': tl, 'frames': shots, 'sheets': sheets, 'speech': {k: {x: r.get(x) for x in ('score', 'expected', 'heard', 'diffs')} for k, r in sp.items()}}
    save(os.path.join(d, 'video', 'videocheck.json'), rep)
    md = [f'# Video check · {lid}', '', f'**Result: {res}** · {len(E)} errors · {len(W)} warnings · checked {rep["checked_at"]}', '',
          '| Measure | Value |', '|---|---|'] + [f'| {k} | {x} |' for k, x in M.items()] + ['']
    md += ['## Errors', ''] + ([f'- {x}' for x in E] or ['None.']) + ['', '## Warnings', ''] + ([f'- {x}' for x in W] or ['None.']) + ['']
    md += ['## Timeline', '', '| Time | What happens |', '|---|---|'] + [f'| {e["at"]} | {e["text"]} |' for e in tl] + ['']
    md += ['## Speech check (what the voice says against the script)', '', '| Clip | Similarity | Differences |', '|---|---|---|']
    md += [f'| {k} | {r["score"]} | {"; ".join(r["diffs"][:3]) or "—"} |' for k, r in sorted(checked.items(), key=lambda x: x[1]['score'])] + ['']
    md += ['## Frames to look at', ''] + [f'- `check/{s["file"]}`: frames {s["frames"]} ({s["from"]}–{s["to"]})' for s in sheets]
    md += [''] + [f'{i}. {x["at"]} · {x["what"]} · `check/{x["file"]}`' for i, x in enumerate(shots, 1)]
    open(os.path.join(d, 'video', 'videocheck.md'), 'w', encoding='utf8').write('\n'.join(md) + '\n')
    mark(d, 'videocheck', 'done' if res == 'PASS' else 'failed', f'{len(E)} errors, {len(W)} warnings')
    print(f'  {M["length"]} · {M["picture"]} · sound {M["sound"]} · {len(shots)} frames on {len(sheets)} sheets · speech {M["speech_checked"]}')
    for x in E: print('  ERROR', x)
    for x in W: print('  warn ', x)
    print(f'Result: {res}  →  {os.path.relpath(os.path.join(d, "video", "videocheck.md"), ROOT)}')
    sys.exit(0 if res == 'PASS' else 1)

if __name__ == '__main__': main()
