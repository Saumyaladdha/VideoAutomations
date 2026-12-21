#!/usr/bin/env python3
"""Step 6 · voice. Records Sir's voice for every clip of a lesson with Gemini TTS, then trims, levels and converts each take.

usage: python3 pipeline/steps/step06_voice/voice.py <lesson id or folder> [--only clip1,clip2] [--force] [--retake-odd] [--verify] [--new-voice] [--cap N] [--batch N] [--model NAME]
  --verify       after recording, check every new clip (clipcheck.py: cut at the wrong place, a silence inside it, pace) and record
                 the failing ones again, one clip per request, at most 2 more tries each, within --cap. Needs transcription requests
  --new-voice    use the rules-2 voice (a Class 12 teacher, a direction for each kind of line) for a lesson that does not declare
                 "rules": 2. With --force the whole lesson is voiced again in it. A lesson with "rules": 2 always uses it
  --batch N      record up to N clips in one request (default 5; 1 = one request per clip). The take is cut at the long pauses between
                 the clips; a take whose pauses do not match the clips is not used, and its clips are recorded again in smaller groups
  --model NAME   another voice model (each model has its own daily count)
  --main         only the main path: the intro, every scene, the line after each right answer, the end. The wrong-answer lines and
                 hints stay without sound (the player shows their words) until a later run records them. For days when the quota is short
  --only a,b     work on these clips only (they are still skipped if nothing changed, unless --force)
  --force        record again even if the text and prompt are unchanged
  --retake-odd   record again the clips flagged as much too fast / slow (only those that had one take so far)
  --cap N        most requests allowed per day for the model (default 90; the free limit is about 100)

Reads   lessons/<subject>/<id>/lesson.json            (clips = common.clips; the text spoken is each clip's Devanagari `dev`)
Writes  lessons/<subject>/<id>/audio/raw/<clip>.wav   the take exactly as the voice engine returned it
        lessons/<subject>/<id>/audio/<clip>.mp4       the take trimmed, levelled, padded, as AAC (this is what the lesson page plays)
        lessons/<subject>/<id>/dur.json               {clip: seconds}            (build.py needs it; run build.py after this step)
        lessons/<subject>/<id>/voice-meta.json        {clip: {hash, seconds, words, wps, model, voice, when, takes}}
        lessons/<subject>/<id>/status.json            voice: done | failed

API key: environment variable GEMINI_API_KEY, else the file ~/.config/physics-pipeline/gemini.key (chmod 600).
The key is never printed and never written anywhere. Requests are counted per day and per model in
~/.config/physics-pipeline/tts-count.json (the day is the Pacific-time date, because that is when Google resets the quota).
Only clips that are missing, or whose text / prompt / model / voice changed, are recorded; audio of clips that no longer
exist in the lesson is removed.

Two voices. Voice 1 is the one the first lessons were recorded with; a lesson without "rules": 2 keeps it, so its recordings
stay valid. Voice 2 (teacher-review.md, R8) speaks to a Class 12 student a few weeks before the board exam and gives every
kind of line its own direction: the hook, teaching, a question, praise, a nudge, a hint, the exam tip. In voice 2 a request
holds clips of one kind only, so each clip is spoken with its own direction. No numpy: the clean-up maths uses the standard library only. AAC conversion uses macOS
`afconvert` (or the pipeline's ffmpeg-static binary if afconvert is not there)."""
import array, base64, datetime, hashlib, io, json, math, os, re, shutil, statistics, subprocess, sys, tempfile, threading, time, wave
import concurrent.futures as cf, urllib.error, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import PIPE, lesson_dir, load, save, clips, join, mark, common_clips
import subjects

MODEL, VOICE = 'gemini-3.1-flash-tts-preview', 'Achird'
CONF = os.path.expanduser('~/.config/physics-pipeline')
KEYFILE, COUNTFILE = os.path.join(CONF, 'gemini.key'), os.path.join(CONF, 'tts-count.json')
WORKERS, TRIES = 2, 4
LEAD, TAIL = 0.25, 0.5                 # silence added before / after the speech, seconds
ODD_ABS = (1.44, 4.18)                 # words per second outside this is certainly a bad take (0.55-1.6 x of 2.3 w/s)
ODD_REL = (0.72, 1.35)                 # ... and so is a clip this far from the lesson's own median speed

NOTES = """# AUDIO PROFILE: Rohit Sir
A friendly Indian {role} in his early thirties who teaches {who} students one-on-one.

## THE SCENE
A quiet tuition room. He is explaining a board exam question to one student sitting next to him, {scene}.

### DIRECTOR'S NOTES
Style: warm, encouraging, conversational, like talking to a younger sibling. Natural Hinglish with a North Indian accent; {terms}. Not a news reader, not an advertisement.
Pacing: slow and patient. He speaks noticeably slower than everyday conversation, about 110 words per minute, giving every phrase room and never rushing through a clause; a clear short pause at each full stop, a tiny one at commas; warm emphasis on the key word of each sentence (for example 'yahin par marks kat-te hain'); questions end with a real asking tone. Say the transcript exactly once.

#### TRANSCRIPT
"""

# ---- voice 2 (rules version 2): a Class 12 teacher, and a direction for each kind of line
NOTES2 = """# AUDIO PROFILE: Rohit Sir
An Indian {role} in his thirties who prepares {who} students for the board exam.

## THE SCENE
A classroom a few weeks before the board exam. He is taking one student through a board exam question, {scene}.

### DIRECTOR'S NOTES
Style: warm, brisk and clear: a senior teacher speaking to a seventeen-year-old who will write this answer in the exam. Respectful, never childish, never sing-song. Natural Hinglish with a North Indian accent; {terms}. Not a news reader, not an advertisement.
Pacing: a natural classroom pace, about 150 words per minute. A short clear pause at each full stop, a tiny one at commas; the key word of each sentence is stressed; a question ends with a real asking tone.
This line: {direction}
Say the transcript exactly once.

#### TRANSCRIPT
"""
DIRECTION = {
    'hook':   'the opening of the lesson. Curious and a little quick, as if he has just noticed what makes this question interesting.',
    'teach':  'teaching. Steady and clear; each step is said as it is written on the board.',
    'ask':    'teaching, then a question to the student. Slow down for the last sentence, ask it as a real question, and stop.',
    'praise': 'praise after a right answer. Bright and short, a smile in the voice, then the reason said plainly.',
    'nudge':  'a nudge after a wrong answer. Calm and kind, no disappointment; he points the student back to the board.',
    'hint':   'a hint. Quiet and helpful, as if leaning in.',
    'tip':    'the closing exam tip. Firm and unhurried: the one thing to remember in the exam.',
    'part':   'one line that recalls an earlier part. Brisk and matter-of-fact.',
}
KINDS = list(DIRECTION)

def kind_of(L, k):
    """What kind of line a clip is, from its id (and whether its scene ends in an ask)."""
    if k == 'intro': return 'hook'
    if k == 'end': return 'tip'
    if k.startswith('p_'): return 'part'
    if k.endswith('_ok'): return 'praise'
    if re.search(r'_(w\d+|far|sure)$', k): return 'nudge'
    if k.endswith('_hint'): return 'hint'
    for sec in L.get('sections', []):
        for sc in sec.get('scenes', []):
            if sc.get('id') == k: return 'ask' if sc.get('ask') else 'teach'
    return 'teach'

def version(L):
    """The voice a lesson is recorded with: 2 for a lesson that declares "rules": 2, else 1."""
    try: return 2 if int(L.get('rules') or 1) >= 2 else 1
    except (TypeError, ValueError): return 1

def notes_for(L, ver, kind='teach'):
    """The director's notes that go before a clip's words."""
    who = f"Class {L['class']}" if L.get('class') else 'school'
    if ver < 2: return NOTES.format(who=who, **persona(L))
    t = subjects.profile(L.get('subject')).get('teacher') or {}
    return NOTES2.format(who=who, role=t.get('role') or 'teacher', scene=t.get('scene') or 'pointing at a board', terms=t.get('terms') or 'English subject terms said the way Indian teachers say them',
                         direction=DIRECTION.get(kind, DIRECTION['teach']))

def clip_hash(L, k, say, ver):
    return hashlib.sha1('\n'.join([MODEL, VOICE, notes_for(L, ver, kind_of(L, k)) + join(say, 'dev')]).encode()).hexdigest()[:12]

def valid_hashes(L):
    """clip -> the hashes a recording may carry and still be the lesson's words now. A rules-2 lesson accepts voice 2 only;
    an older lesson accepts both (it keeps voice 1, and may have been voiced again with --new-voice)."""
    C = clips(L); vs = (2,) if version(L) == 2 else (1, 2)
    return {k: {clip_hash(L, k, v, ver) for ver in vs} for k, v in C.items()}

def _folder(L):
    """The folder of a lesson, from its id (lessons/<subject>/<id>, a test lesson, or the shared lines), or None."""
    lid = str(L.get('id') or '')
    from common import LESSONS, COMMON_DIR
    cands = [os.path.join(LESSONS, sub, lid) for sub in (sorted(os.listdir(LESSONS)) if os.path.isdir(LESSONS) else [])] + [os.path.join(PIPE, 'tests', lid), COMMON_DIR]
    for c in cands:
        if lid and os.path.isfile(os.path.join(c, 'lesson.json')) and (load(os.path.join(c, 'lesson.json')) or {}).get('id') == lid: return c
    return None

ONCE = 'Say the transcript exactly once.'
MANY = ('The transcript holds several separate takes, one per paragraph. Say each take exactly once, in order. After each take stop completely and stay silent '
        'for three full seconds before the next take, as if the recording were paused.')
LEGACY = {'role': 'physics teacher', 'scene': 'pointing at a chalkboard', 'terms': 'English physics terms said the way Indian teachers say them'}   # Physics keeps the words its recorded lessons were made with

def persona(L):
    """Who Sir is for this lesson's subject (subjects/<slug>/profile.json → teacher)."""
    if subjects.slug(L.get('subject')) == 'physics': return dict(LEGACY)
    t = subjects.profile(L.get('subject')).get('teacher') or {}
    return {'role': t.get('role') or 'teacher', 'scene': t.get('scene') or 'pointing at a board', 'terms': t.get('terms') or 'English subject terms said the way Indian teachers say them'}

def current_hashes(L, d=None):
    """clip -> the hash its recording must carry to match the lesson's words now (the same recipe as main()). build.py uses it to
    leave out a recording whose words have changed since it was made, so an old voice never plays under new words."""
    C = clips(L); ok = valid_hashes(L); own = version(L)
    d = d or _folder(L); meta = (load(os.path.join(d, 'voice-meta.json'), {}) or {}) if d else {}
    # the hash the recording carries, when that is one of the valid ones (an older lesson voiced again with --new-voice); else the lesson's own voice
    return {k: (meta.get(k) or {}).get('hash') if (meta.get(k) or {}).get('hash') in ok[k] else clip_hash(L, k, v, own) for k, v in C.items()}

# ---------- several clips in one take: find the long pauses between them ----------
def split_take(x, sr, nwords):
    """Cut one take into len(nwords) pieces at its longest pauses. Returns the pieces (lists of samples), or None when the pauses
    do not clearly match the clips (wrong number of long pauses, or a pause far from where the word counts say it should be)."""
    k = len(nwords); win = int(0.01 * sr); n = len(x) // win
    if n < 50: return None
    e = [20 * math.log10(math.sqrt(sum(v * v for v in x[i * win:(i + 1) * win]) / win + 1e-12)) for i in range(n)]
    thr = max(-48.0, percentile(e, 95) - 34); sp = [d > thr for d in e]
    if True not in sp: return None
    first, last = sp.index(True), n - 1 - sp[::-1].index(True); runs = []; i = first
    while i <= last:
        if not sp[i]:
            j = i
            while j <= last and not sp[j]: j += 1
            runs.append((j - i, i)); i = j
        else: i += 1
    if len(runs) < k - 1: return None
    # walk through the take: each clip should end about (its words / the speaking rate) after the last cut; the cut is the
    # longest pause near that point, and it must clearly be the longest one there
    speech_total = (last - first + 1) - sum(ln for ln, st in sorted(runs, reverse=True)[:k - 1]); rate = sum(nwords) / max(1, speech_total)   # words per 10 ms of speech
    cuts, pos = [], first
    for idx in range(k - 1):
        dur = nwords[idx] / rate; expect = pos + dur; w = max(200, 0.3 * dur)
        near = sorted(((ln, st) for ln, st in runs if expect - w <= st + ln / 2 <= expect + w and st > pos), reverse=True)
        if not near or near[0][0] < 50: return None                                      # no real pause where this clip should end
        if len(near) > 1 and near[1][0] > 0.82 * near[0][0] and abs((near[1][1] - near[0][1])) > 30: return None   # two pauses of the same size: not sure which
        cuts.append(near[0]); pos = near[0][1] + near[0][0]
    pieces, a = [], 0
    for ln, st in cuts: pieces.append(x[a:(st + ln // 2) * win]); a = (st + ln // 2) * win
    pieces.append(x[a:])
    return pieces

# ---------- the key and the per-day counter (both live outside the project folder) ----------
def api_key():
    k = os.environ.get('GEMINI_API_KEY', '').strip()
    if not k and os.path.exists(KEYFILE):
        with open(KEYFILE, encoding='utf8') as f: k = f.read().strip()
    if not k: sys.exit(f'no Gemini API key: set the environment variable GEMINI_API_KEY, or put the key in {KEYFILE} (then chmod 600 that file)')
    return k

def quota_day():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/Los_Angeles')).date().isoformat()
    except Exception:
        return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)).date().isoformat()

class Counter:
    """Requests made today for one model, shared with every other run through one small JSON file."""
    def __init__(self, cap): self.cap, self.key, self.lock = cap, quota_day() + ' ' + MODEL, threading.Lock()
    def _read(self):
        try:
            with open(COUNTFILE, encoding='utf8') as f: return json.load(f)
        except Exception: return {}
    def used(self): return int(self._read().get(self.key, 0))
    def add(self, n):
        """Add n (may be -1) and return the new total; with n > 0 returns None if that would pass the cap."""
        with self.lock:
            c = self._read(); v = int(c.get(self.key, 0))
            if n > 0 and v + n > self.cap: return None
            c[self.key] = max(0, v + n); os.makedirs(CONF, exist_ok=True)
            tmp = f'{COUNTFILE}.{os.getpid()}.{threading.get_ident()}.tmp'
            with open(tmp, 'w', encoding='utf8') as f: json.dump(c, f, indent=1)
            os.replace(tmp, COUNTFILE); return c[self.key]

# ---------- one request to the voice engine ----------
class Fatal(Exception): pass          # no point in trying again today (day limit, bad key, unknown model)

def tts(prompt, key):
    """Returns the take as WAV bytes (mono 16-bit)."""
    body = {'contents': [{'parts': [{'text': prompt}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOICE}}}},
            # school lessons are sometimes refused by mistake ("no audio … SAFETY"): only block what is rated high
            'safetySettings': [{'category': c, 'threshold': 'BLOCK_ONLY_HIGH'} for c in ('HARM_CATEGORY_HARASSMENT', 'HARM_CATEGORY_HATE_SPEECH', 'HARM_CATEGORY_SEXUALLY_EXPLICIT', 'HARM_CATEGORY_DANGEROUS_CONTENT')]}
    req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent', data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
    with urllib.request.urlopen(req, timeout=240) as r: d = json.load(r)
    try: part = d['candidates'][0]['content']['parts'][0]['inlineData']
    except (KeyError, IndexError, TypeError): raise ValueError('no audio in the reply (' + str((d.get('candidates') or [{}])[0].get('finishReason', '?')) + ')')
    raw = base64.b64decode(part['data'])
    if raw[:4] != b'RIFF':                                      # bare PCM: wrap it as WAV
        m = re.search(r'rate=(\d+)', part.get('mimeType', '')); b = io.BytesIO()
        with wave.open(b, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(int(m.group(1)) if m else 24000); w.writeframes(raw)
        raw = b.getvalue()
    return raw

# ---------- clean-up of a take: trim silence, level, soft-limit, fade, pad (standard library only) ----------
def read_wav(path):
    with wave.open(path) as w:
        if w.getnchannels() != 1 or w.getsampwidth() != 2: raise ValueError(f'{path}: expected mono 16-bit audio')
        a = array.array('h'); a.frombytes(w.readframes(w.getnframes())); sr = w.getframerate()
    if sys.byteorder == 'big': a.byteswap()
    return [v / 32768 for v in a], sr

def percentile(v, p):
    s = sorted(v); k = (len(s) - 1) * p / 100; lo = int(k); hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)

def process(x, sr):
    """Returns (samples with LEAD + speech + TAIL, seconds of speech)."""
    win = int(0.01 * sr); n = len(x) // win
    if n < 10: raise ValueError('the take is empty')
    e = [math.sqrt(sum(v * v for v in x[i * win:(i + 1) * win]) / win + 1e-12) for i in range(n)]   # loudness of every 10 ms
    db = [20 * math.log10(v) for v in e]
    thr = max(-48.0, percentile(db, 95) - 34); sp = [d > thr for d in db]
    if True not in sp: raise ValueError('the take is silent')
    first, last = sp.index(True), n - 1 - sp[::-1].index(True)
    i0, i1 = max(0, first - 2), min(n, last + 5)                 # keep 20 ms before the speech, 40 ms after
    s = x[i0 * win:i1 * win]
    act = [e[i] for i in range(i0, i1) if sp[i]]; rms = math.sqrt(sum(v * v for v in act) / len(act))
    g = 10 ** (-22 / 20) / rms; s = [v * g for v in s]           # speech at -22 dBFS RMS
    lim = 10 ** (-1 / 20)
    if max(abs(v) for v in s) > lim:                             # soft-limit the few peaks above -1 dBFS
        k = 0.7 * lim; s = [v if abs(v) <= k else math.copysign(k + (lim - k) * math.tanh((abs(v) - k) / (lim - k)), v) for v in s]
    f = int(0.008 * sr)
    for i in range(min(f, len(s))): s[i] *= i / (f - 1); s[-1 - i] *= i / (f - 1)
    return [0.0] * int(LEAD * sr) + s + [0.0] * int(TAIL * sr), len(s) / sr

def to_mp4(samples, sr, out):
    a = array.array('h', (max(-32767, min(32767, round(v * 32767))) for v in samples))
    if sys.byteorder == 'big': a.byteswap()
    fd, tmp = tempfile.mkstemp(suffix='.wav'); os.close(fd)
    try:
        with wave.open(tmp, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.tobytes())
        ff = os.path.join(PIPE, 'node_modules', 'ffmpeg-static', 'ffmpeg')
        if shutil.which('afconvert'): cmd = ['afconvert', tmp, '-f', 'mp4f', '-d', 'aac', '-b', '48000', out]
        elif os.path.exists(ff): cmd = [ff, '-y', '-loglevel', 'error', '-i', tmp, '-c:a', 'aac', '-b:a', '48k', '-movflags', '+faststart', out]
        else: raise RuntimeError('neither afconvert nor pipeline/node_modules/ffmpeg-static is available to make the .mp4')
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    finally: os.remove(tmp)

# ---------- main ----------
def main():
    global MODEL
    args = sys.argv[1:]; pos = []; only = None; cap = 90; force = retake = main_only = verify = new_voice = False; batch = 5; i = 0
    while i < len(args):
        a = args[i]
        if a == '--only': i += 1; only = [k for k in args[i].split(',') if k]
        elif a == '--cap': i += 1; cap = int(args[i])
        elif a == '--batch': i += 1; batch = max(1, int(args[i]))
        elif a == '--main': main_only = True
        elif a == '--model': i += 1; MODEL = args[i]
        elif a == '--force': force = True
        elif a == '--verify': verify = True
        elif a == '--new-voice': new_voice = True
        elif a == '--retake-odd': retake = True
        elif a.startswith('--'): sys.exit(f'unknown option {a}\n' + __doc__.split('\n\n')[1])
        else: pos.append(a)
        i += 1
    if len(pos) != 1: sys.exit(__doc__.split('\n\n')[1])
    d = lesson_dir(pos[0]); L = load(os.path.join(d, 'lesson.json'))
    if not L: sys.exit('lesson.json is missing')
    C = clips(L); AUD = os.path.join(d, 'audio'); RAW = os.path.join(AUD, 'raw'); os.makedirs(RAW, exist_ok=True)
    METAP, DURP = os.path.join(d, 'voice-meta.json'), os.path.join(d, 'dur.json'); META = load(METAP, {}); lock = threading.Lock()
    text = {k: join(v, 'dev') for k, v in C.items()}
    empty = [k for k in C if not text[k]]
    if empty: sys.exit('these clips have no `dev` text to speak: ' + ', '.join(empty))
    if only and [k for k in only if k not in C]: sys.exit('no such clip in this lesson: ' + ', '.join(k for k in only if k not in C))
    ver = 2 if new_voice else version(L)                                     # the voice this run records with
    notes_k = lambda k: notes_for(L, ver, kind_of(L, k))
    prompt = lambda k: notes_k(k) + text[k]
    hsh = lambda k: hashlib.sha1('\n'.join([MODEL, VOICE, prompt(k)]).encode()).hexdigest()[:12]
    accepted = valid_hashes(L)                                               # a rules-2 lesson: voice 2 only; an older lesson: either voice
    words = lambda k: len(text[k].split())
    rawp, mp4p = (lambda k: os.path.join(RAW, k + '.wav')), (lambda k: os.path.join(AUD, k + '.mp4'))
    # a clip is good when its words are unchanged (hash) and its take exists: the raw .wav, or at least the finished .mp4
    valid = lambda k: META.get(k, {}).get('hash') in accepted[k] and (os.path.exists(rawp(k)) or os.path.exists(mp4p(k)))

    # audio of clips that are no longer in the lesson
    gone = sorted({os.path.splitext(f)[0] for f in os.listdir(AUD) if f.endswith('.mp4')} | {os.path.splitext(f)[0] for f in os.listdir(RAW) if f.endswith('.wav')} | set(META))
    shared = common_clips()                                                         # the lines every lesson shares: build.py copies their audio here
    gone = [k for k in gone if k not in C and k not in shared]
    for k in gone:
        for p in (rawp(k), mp4p(k)):
            if os.path.exists(p): os.remove(p)
        META.pop(k, None)
    if gone: print('removed audio of clips that are no longer in the lesson:', ', '.join(gone))

    def speed_flags():
        """clip -> why its speed looks wrong (words per second of the speech itself, without the padding)."""
        w = {k: META[k]['wps'] for k in C if valid(k) and META[k].get('wps')}; out = {}
        med = statistics.median(w.values()) if w else 0
        for k, v in w.items():
            if not ODD_ABS[0] <= v <= ODD_ABS[1]: out[k] = 'much too ' + ('slow' if v < ODD_ABS[0] else 'fast')
            elif len(w) >= 5 and not ODD_REL[0] * med <= v <= ODD_REL[1] * med: out[k] = ('slow' if v < med else 'fast') + f' against the lesson median {med:.2f}'
        return out

    scope = only or [k for k in C if not main_only or not re.search(r'_(w\d+|hint|far|sure)$', k)]
    if retake: todo = [k for k in scope if k in speed_flags() and META[k].get('takes', 1) < 2]
    elif force: todo = scope
    else: todo = [k for k in scope if not valid(k)]

    # ----- record -----
    cnt = Counter(cap); notes_of = {}; stop = []; fresh = []; still_wrong = []
    print(f'{L.get("id", os.path.basename(d))}: {len(C)} clips, {len(todo)} to record · {MODEL} / {VOICE} · voice {ver} · requests used today {cnt.used()} of {cap}', flush=True)
    if todo:
        key = api_key(); safe = lambda s: str(s).replace(key, '[key]')
        def call(prompt_text):
            """One request. Returns (wav bytes or None, note); raises nothing. Counts the request; refused requests are not counted."""
            note = []
            for t in range(TRIES):
                if stop: return None, (stop[0] + ' ' + ' '.join(note)).strip()
                if cnt.add(1) is None: stop.append(f'daily cap of {cap} requests reached'); return None, stop[0]
                try: return tts(prompt_text, key), ' '.join(note)
                except ValueError as e:                                             # the engine answered without audio (a refusal): the same words will be refused again
                    return None, 'no audio: ' + str(e)[:60]
                except urllib.error.HTTPError as e:
                    b = safe(e.read().decode('utf8', 'replace')); cnt.add(-1)
                    if e.code == 429 and re.search(r'per[_ ]?day', b, re.I): stop.append('the model\'s daily limit is used up (429)'); return None, stop[0]
                    if e.code == 402: stop.append('the Gemini project has no credits left (402): add funds at https://aistudio.google.com/billing, then run this again'); return None, stop[0]
                    if e.code in (400, 401, 403, 404):
                        m = re.search(r'"message":\s*"([^"]{0,200})', b); stop.append(f'request refused ({e.code}): ' + (m.group(1) if m else b[:200])); return None, stop[0]
                    note.append(str(e.code)); time.sleep(35 if e.code == 429 else 8)
                except Exception as e: note.append(safe(repr(e))[:60]); time.sleep(6)
            return None, 'FAILED after %d tries: %s' % (TRIES, ' '.join(note))
        def keep(k, h, samples_raw, sr, how):
            """Clean one clip's speech, write its files and its record. samples_raw: the clip's part of the take."""
            out, speech = process(samples_raw, sr)
            a = array.array('h', (max(-32767, min(32767, round(v * 32767))) for v in samples_raw))
            if sys.byteorder == 'big': a.byteswap()
            with wave.open(rawp(k), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.tobytes())
            to_mp4(out, sr, mp4p(k))
            with lock:
                META[k] = {'hash': h, 'seconds': round(len(out) / sr, 2), 'speech': round(speech, 2), 'words': words(k), 'wps': round(words(k) / speech, 2),
                           'model': MODEL, 'voice': VOICE, 'when': datetime.datetime.now().isoformat(timespec='seconds'), 'takes': META.get(k, {}).get('takes', 0) + 1, 'how': how}
                save(METAP, META)
            return META[k]['seconds']
        def job(ks):
            """Record the clips ks in one request; if the take cannot be cut cleanly, record them again in two smaller groups."""
            hs = {k: hsh(k) for k in ks}
            if len(ks) == 1:
                k = ks[0]
                for attempt in range(2):
                    raw, note = call(prompt(k))
                    if raw is None: return [(k, None, note)]
                    try: x, sr = read_wav(io.BytesIO(raw)); return [(k, keep(k, hs[k], x, sr, 'single'), note)]
                    except Exception as e: note = 'bad take: ' + str(e)[:50]
                return [(k, None, note)]
            raw, note = call(notes_k(ks[0]).replace(ONCE, MANY) + '\n\n\n'.join(text[k] for k in ks))      # voice 2: every clip of a request is of one kind, so the direction is theirs
            if raw is None and note.startswith('no audio'):                     # refused as a group: try smaller groups, the refusal usually sits in one clip
                h = len(ks) // 2; return [(k, sec, (n2 + ' (regrouped after a refusal)').strip()) for k, sec, n2 in job(ks[:h]) + job(ks[h:])]
            if raw is None: return [(k, None, note) for k in ks]
            try:
                x, sr = read_wav(io.BytesIO(raw)); pieces = split_take(x, sr, [words(k) for k in ks]); res = []
                if pieces:
                    rate = [words(k) / max(0.3, len(pc) / sr) for k, pc in zip(ks, pieces)]; med = statistics.median(rate)
                    if all(0.45 * med <= r <= 1.9 * med for r in rate):
                        for k, pc in zip(ks, pieces): res.append((k, keep(k, hs[k], pc, sr, f'take of {len(ks)}'), note))
                        return res
            except Exception as e: note = (note + ' bad take: ' + str(e)[:50]).strip()
            h = len(ks) // 2                                                    # the pauses did not match the clips: smaller groups
            return [(k, sec, (n2 + ' (regrouped)').strip()) for k, sec, n2 in job(ks[:h]) + job(ks[h:])]
        groups, g, w = [], [], 0
        queue = todo if ver < 2 else sorted(todo, key=lambda k: KINDS.index(kind_of(L, k)))   # voice 2: clips of one kind together (the sort keeps their order)
        for k in queue:                                                         # at most `batch` clips and about 230 words per request
            if g and (len(g) >= batch or w + words(k) > 230 or (ver >= 2 and kind_of(L, k) != kind_of(L, g[0]))): groups.append(g); g, w = [], 0
            g.append(k); w += words(k)
        if g: groups.append(g)
        with cf.ThreadPoolExecutor(WORKERS) as ex:
            for res in ex.map(job, groups):
                for k, sec, note in res:
                    notes_of[k] = note; print(f'  {k:<12}', 'not recorded' if sec is None else f'{sec:5.1f} s', note, flush=True)
                    if sec is not None: fresh.append(k)
        # ----- --verify: does every new clip say its own words, without a silence inside it, at a normal pace? -----
        if verify and fresh:
            import clipcheck
            for attempt in (1, 2, 3):
                A, vnote = clipcheck.audit(d, L, only=fresh)
                wrong = {k: A[k]['errors'] for k in fresh if A.get(k, {}).get('errors')}
                unchecked = [k for k in fresh if not A.get(k, {}).get('checked')]
                if vnote: print(f'  verify: {vnote}', flush=True)
                for k, e in wrong.items(): print(f'  verify {k:<12} ' + '; '.join(e), flush=True)
                if not wrong: print(f'  verify: {len(fresh) - len(unchecked)} new clips say their own words' + (f' · not transcribed: {", ".join(unchecked)}' if unchecked else ''), flush=True); break
                if attempt == 3 or stop: still_wrong.extend(sorted(wrong)); break
                print(f'  verify: recording {len(wrong)} clips again, one per request (try {attempt} of 2)', flush=True)
                for k in sorted(wrong):
                    for k2, sec, note in job([k]): notes_of[k2] = note; print(f'  {k2:<12}', 'not recorded' if sec is None else f'{sec:5.1f} s', note, flush=True)

    # ----- takes that exist but have no .mp4 yet (or an older one): clean up again, no request needed -----
    for k in C:
        if not valid(k) or not os.path.exists(rawp(k)) or (os.path.exists(mp4p(k)) and os.path.getmtime(mp4p(k)) >= os.path.getmtime(rawp(k)) and META[k].get('seconds')): continue
        x, sr = read_wav(rawp(k)); out, speech = process(x, sr); to_mp4(out, sr, mp4p(k))
        META[k].update(seconds=round(len(out) / sr, 2), speech=round(speech, 2), words=words(k), wps=round(words(k) / speech, 2))
    # a changed clip that could not be recorded again must not keep playing its old words
    for k in C:
        if not valid(k) and os.path.exists(mp4p(k)): os.remove(mp4p(k))
    save(METAP, META)
    dur = {k: META[k]['seconds'] for k in C if valid(k) and os.path.exists(mp4p(k))}
    if load(DURP) != dur: save(DURP, dur)                      # untouched when nothing changed, so the built page stays up to date

    # ----- report -----
    flags = speed_flags(); missing = [k for k in (scope if main_only else C) if k not in dur]   # with --main, the lines left for later are not 'missing'
    print(f'\n{"clip":<12} {"seconds":>7} {"words":>5} {"words/s":>7}')
    for k in C:
        if k in dur: print(f'{k:<12} {dur[k]:>7.2f} {words(k):>5} {META[k]["wps"]:>7.2f}  ' + ('new ' if k in todo else '') + ('<-- ' + flags[k] if k in flags else ''))
        else: print(f'{k:<12} {"-":>7} {words(k):>5} {"-":>7}  NO AUDIO ' + notes_of.get(k, ''))
    w = [META[k]['wps'] for k in dur]
    print(f'\n{len(dur)} of {len(C)} clips have audio · {sum(dur.values()):.0f} s in all' + (f' · median {statistics.median(w):.2f} words/s' if w else '') + f' · requests used today {cnt.used()} of {cap}')
    if flags: print('check these by ear (speed far off): ' + ', '.join(flags) + f'\n  to record them again: python3 pipeline/steps/step06_voice/voice.py {L.get("id", d)} --retake-odd')
    if still_wrong: print('STILL WRONG after two more takes (cut at the wrong place, a silence or the pace): ' + ', '.join(still_wrong) + '\n  listen to them, then: python3 pipeline/steps/step06_voice/voice.py ' + str(L.get('id', d)) + ' --only ' + ','.join(still_wrong) + ' --force --batch 1 --verify')
    if missing: print('NO AUDIO for: ' + ', '.join(missing) + (f'\n  reason: {stop[0]}' if stop else ''))
    note = f'{len(dur)} of {len(C)} clips, {sum(dur.values()):.0f} s' + (f'; speed far off: {", ".join(flags)}' if flags else '') + (f'; no audio: {", ".join(missing)}' + (f' ({stop[0]})' if stop else '') if missing else '')
    if still_wrong: note += '; wrong after --verify: ' + ', '.join(still_wrong)
    mark(d, 'voice', 'failed' if missing or still_wrong else 'done', note)
    print('next: python3 pipeline/steps/step07_build/build.py ' + str(L.get('id', d)))
    sys.exit(1 if missing or still_wrong else 0)

if __name__ == '__main__': main()
