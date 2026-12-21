#!/usr/bin/env python3
"""Step 6 · voice: the checks on one recorded clip that need no video (teacher-review.md, C2 and C5).

  C2  cut at the wrong place   the clip lost its last (or first) words, or starts (or ends) with words of another clip.
                               This is what happens when several clips are recorded in one take and the take is cut one
                               sentence late: Sir's question ends up inside the praise that follows it.
  C5  silence                  a silence of 1.5 s or more inside the clip (the lesson looks stuck)
  C5  pace                     under 1.8 or over 3.6 words a second

check_speech.py prints these; voice.py --verify records the failing clips again, one per request. Used as a module:
  audit(d, L, only=None, redo=False) -> ({clip: {'errors': [...], 'cut': bool}}, note)"""
import array, difflib, os, re, subprocess, sys, wave
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'step10_video'))   # the transcription and the sound-alike comparison live with the video check
from common import load, save, clips
import videocheck as vc

SILENCE_S = 1.5                        # a pause this long inside a clip is an error
PACE = (1.8, 3.6)                      # words a second of the speech itself
PACE_MIN_WORDS = 5                     # a two-word "Wah, sahi!" has no meaningful pace
RUN = 3                                # this many words in a row, missing or foreign, at an edge of the clip = a wrong cut

# Words the transcriber writes as a sign or leaves out, and readings of letters: they must not look like a missing or foreign word.
# ("5 minus 6" comes back as "5 - 6", "P and L" as "P&L", "Aa" as "capital A small a", "10 to the power 14" as "10^14".)
SOFT = set('minus plus into equal equals the power raise raised divide divided upon of capital small times'.split())

def _keys(text):
    """The clip's words as sound keys, ready to compare: the soft words are dropped, letters said one by one are joined
    ("capital A small a" = "Aa"), and every number, in words or digits, becomes one mark (#): numbers are compared by the
    main speech check, here only the place of the words matters."""
    raw = []
    for w in vc.toks(text):
        if w in SOFT: continue
        if w[0].isdigit() or w in vc.NUMW:
            if not raw or raw[-1][0] != '#': raw.append(('#', False))
            continue
        if len(w) == 1 and w.isalpha() and raw and raw[-1][1]: raw[-1] = (raw[-1][0] + w, True); continue
        raw.append((w, len(w) == 1 and w.isalpha()))
    words = [w for w, _ in raw]
    return [w if w == '#' else vc.key_of(w) for w in words], words

def _align(expected, heard):
    """(script words, heard words, which script words were heard, which heard words are the script's)."""
    ke, E = _keys(expected); kh, H = _keys(heard)
    me, mh = [False] * len(E), [False] * len(H)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ke, kh, autojunk=False).get_opcodes():
        same = op == 'equal' or (op == 'replace' and difflib.SequenceMatcher(None, ''.join(ke[i1:i2]), ''.join(kh[j1:j2])).ratio() >= 0.6)
        if same:
            for i in range(i1, i2): me[i] = True
            for j in range(j1, j2): mh[j] = True
    return E, H, me, mh, ke, kh

def _lead(flags):
    n = 0
    for f in flags:
        if f: break
        n += 1
    return n

def boundary(expected, heard):
    """What is wrong at the two ends of a clip: {'lost_end': words, 'lost_start': words, 'foreign_start': words, 'foreign_end': words}
    (only the keys that apply). A run of 3 or more words counts; one misheard word does not."""
    if heard is None: return {}
    E, H, me, mh, ke, kh = _align(expected, heard); out = {}
    if not E: return out
    if not any(me): return {'lost_end': E, 'foreign_start': H} if H else {'lost_end': E}
    a, b = _lead(me), _lead(me[::-1]); c, e = _lead(mh), _lead(mh[::-1])
    if b >= min(RUN, len(E)): out['lost_end'] = E[len(E) - b:]
    if a >= min(RUN, len(E)): out['lost_start'] = E[:a]
    if c >= RUN: out['foreign_start'] = H[:c]
    if e >= RUN: out['foreign_end'] = H[len(H) - e:]
    return out

def _has(run_keys, keys):
    """Is the run of words (its first 4 sound keys) spoken somewhere in keys? The words must come in order, close together;
    one may be missing and a few others may stand between them (the transcription hears "functions hain, but book mein" loosely)."""
    probe = run_keys[:4]
    if len(probe) < 2: return False
    same = lambda x, y: x == y or difflib.SequenceMatcher(None, x, y).ratio() >= 0.75
    for i in range(len(keys)):
        if not same(probe[0], keys[i]) and not (len(probe) >= 4 and same(probe[1], keys[i])): continue
        j, hit = i, 0
        for x in probe:
            nxt = next((n for n in range(j, min(len(keys), i + len(probe) + 4)) if same(x, keys[n])), None)
            if nxt is not None: hit += 1; j = nxt + 1
        if hit >= len(probe) - (1 if len(probe) >= 4 else 0): return True
    return False

def samples_of(path):
    """(samples as floats, rate) of a clip: decoded with the pipeline's ffmpeg, or read directly when it is a .wav."""
    if path.endswith('.wav'):
        with wave.open(path) as w:
            a = array.array('h'); a.frombytes(w.readframes(w.getnframes())); sr = w.getframerate()
    else:
        if not os.path.exists(vc.FF): return None, 0
        raw = subprocess.run([vc.FF, '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', 'pipe:1'], capture_output=True).stdout
        a = array.array('h'); a.frombytes(raw[:len(raw) // 2 * 2]); sr = 16000
    if sys.byteorder == 'big': a.byteswap()
    return [v / 32768 for v in a], sr

def silences(path, min_s=SILENCE_S):
    """[(start s, length s)] of every silence of min_s or more INSIDE the speech of a clip (the quiet before the first and after the last word does not count)."""
    import math
    x, sr = samples_of(path)
    if not x: return []
    win = int(0.01 * sr); n = len(x) // win
    if n < 20: return []
    db = [20 * math.log10(math.sqrt(sum(v * v for v in x[i * win:(i + 1) * win]) / win + 1e-12)) for i in range(n)]
    top = sorted(db)[int(0.95 * (n - 1))]; thr = max(-48.0, top - 34); sp = [v > thr for v in db]
    if True not in sp: return []
    first, last = sp.index(True), n - 1 - sp[::-1].index(True); out = []; i = first
    while i <= last:
        if not sp[i]:
            j = i
            while j <= last and not sp[j]: j += 1
            if (j - i) * 0.01 >= min_s: out.append((round(i * 0.01, 2), round((j - i) * 0.01, 2)))
            i = j
        else: i += 1
    return out

def audit(d, L, only=None, redo=False):
    """Check the recorded clips of a lesson (all of them, or the ones in `only`). Transcribes what was not transcribed yet
    (videocheck.speech_check keeps the result by audio hash, so an unchanged clip costs nothing)."""
    import voice                                                                         # here, not at the top: voice.py imports this file for --verify
    C = clips(L); meta = load(os.path.join(d, 'voice-meta.json'), {}) or {}; ok = voice.valid_hashes(L)
    # a recording of an older script (the lesson's words changed since) is not checked and not transcribed: build.py does not play it either
    stale = {k for k in C if os.path.exists(os.path.join(d, 'audio', k + '.mp4')) and (meta.get(k) or {}).get('hash') not in ok[k]}
    res, note = vc.speech_check(d, L, redo, skip=stale)
    order = list(C); out = {}
    heard_keys = {k: _keys(r['heard'])[0] for k, r in res.items() if r.get('heard') is not None}
    script_keys = {k: _keys(' '.join(s.get('hi', '') for s in C[k]))[0] for k in C}
    for k in order:
        if only is not None and k not in only: continue
        f = os.path.join(d, 'audio', k + '.mp4')
        if not os.path.exists(f): continue
        if k in stale: out[k] = {'errors': [], 'cut': False, 'checked': False, 'stale': True}; continue
        errs, cut = [], False; r = res.get(k) or {}
        if r.get('heard') is not None:
            b = boundary(r['expected'], r['heard']); i = order.index(k)
            near = [order[j] for j in (i + 1, i - 1, i + 2, i - 2) if 0 <= j < len(order)] + [x for x in order if x != k]
            for what, words in b.items():
                wk = _keys(' '.join(words))[0]
                if what.startswith('lost'):
                    where = next((o for o in near if o in heard_keys and _has(wk, heard_keys[o])), None)
                    errs.append(f'cut at the wrong place: its {"last" if what == "lost_end" else "first"} words are missing ("{" ".join(words)[:70]}")' + (f'; they are spoken in clip {where}' if where else ''))
                else:
                    where = next((o for o in near if _has(wk, script_keys.get(o, []))), None)
                    errs.append(f'cut at the wrong place: it {"starts" if what == "foreign_start" else "ends"} with words that are not its own ("{" ".join(words)[:70]}")' + (f'; they belong to clip {where}' if where else ''))
                cut = True
        for s0, ln in silences(f): errs.append(f'a silence of {ln:.1f} s inside the clip, at {s0:.1f} s (limit {SILENCE_S} s)')
        m = meta.get(k) or {}
        if m.get('wps') and (m.get('words') or 0) >= PACE_MIN_WORDS and not PACE[0] <= m['wps'] <= PACE[1]:
            errs.append(f'{m["wps"]} words a second: too {"slow" if m["wps"] < PACE[0] else "fast"} (limit {PACE[0]} to {PACE[1]})')
        out[k] = {'errors': errs, 'cut': cut, 'checked': r.get('heard') is not None}
    p = os.path.join(d, 'video', 'check', 'clipcheck.json')
    save(p, out if only is None else {**{k: v for k, v in (load(p, {}) or {}).items() if k in C}, **out})   # a check of a few clips keeps the others' results
    return out, note
