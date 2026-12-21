#!/usr/bin/env node
/* Step 10 · video. Records a built lesson playing by itself, in real time, as an MP4 with Sir's voice.

   usage: node pipeline/steps/step10_video/record.js <lesson id or folder> [--out path.mp4] [--size 390x844] [--no-taps] [--max-seconds N]
     --out path.mp4    where to write the video (default lessons/<subject>/<id>/video/<id>.mp4)
     --size WxH        the phone screen in CSS px (default 390x844; the video is twice that: 780x1688)
     --no-taps         do not draw the grey "finger" dot where the student taps
     --max-seconds N   a quick check: stop after N s of video. Written to <id>.check.mp4 (unless --out), status.json is not touched
     (rarely needed: --fps 30, --crf 18, --keep-work keeps the temporary frame file)

   Before it: voice.py, then build.py (it refuses to run if index.html is older than lesson.json or dur.json).
   Writes: <out>.mp4 (H.264 yuv420p + AAC, faststart) and <out minus .mp4>.record.json (where every voice clip sits
   in the video, the answers given, capture numbers, warnings), and video: done | failed in the lesson's status.json.

   How it works: headless Chrome plays the lesson at normal speed (RATE 1). The picture comes from the DevTools
   screencast (JPEG frames with timestamps, kept in one temporary file, about 5-8 MB per second) and is turned into
   constant-frame-rate H.264 afterwards. Headless capture has no sound, so every stretch of audio the page really
   plays is logged from inside the page (clip, position, clock time) and the same clips are laid on the video by ffmpeg.
   The video opens the way a lesson does: the question screen, with Sir saying the intro. About a second after the intro
   ends the student taps "Solve with Sir"; from there the student always gives the right answer, 0.8-1.2 s after Sir stops
   talking, using what the page publishes in window.ASKINFO (the same contract as test.js). The page is loaded once so
   the web fonts can load, then the question screen is entered again (the page's own back button) and that moment is
   video time 0. The Mac is kept awake with caffeinate.
   It stops with an error if the lesson does not move for 120 s or pauses itself. Exit code 0 = video written. */
const path = require('path'), fs = require('fs'), os = require('os');
const { spawn, spawnSync } = require('child_process');
const { pathToFileURL } = require('url');
const puppeteer = require(path.join(__dirname, '..', '..', 'node_modules', 'puppeteer-core'));
const ffmpegPath = require(path.join(__dirname, '..', '..', 'node_modules', 'ffmpeg-static'));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const SCALE = 2;                 // device scale factor: 390x844 CSS px -> 780x1688 video
const STUCK_MS = 120000;         // no change in the lesson for this long = failure
const FRAME_LEAD_MS = 16;        // a screencast frame's timestamp runs about one 60 Hz frame ahead of the page clock
const fail = m => { console.error('record.js: ' + m); process.exit(1); };

/* ---------- arguments and checks ---------- */
const USAGE = 'usage: node pipeline/steps/step10_video/record.js <lesson id or folder> [--out path.mp4] [--size 390x844] [--no-taps] [--max-seconds N]';
const opt = { out: null, size: '390x844', taps: true, fps: 30, crf: 18, keep: false, max: 0 }, pos = [];
for (let a = process.argv.slice(2), i = 0; i < a.length; i++) {
  const k = a[i];
  if (k === '--out') opt.out = a[++i]; else if (k === '--max-seconds') opt.max = +a[++i]; else if (k === '--size') opt.size = a[++i]; else if (k === '--fps') opt.fps = +a[++i]; else if (k === '--crf') opt.crf = +a[++i];
  else if (k === '--no-taps') opt.taps = false; else if (k === '--keep-work') opt.keep = true;
  else if (k.startsWith('--')) fail('unknown option ' + k + '\n' + USAGE); else pos.push(k);
}
if (pos.length !== 1) fail(USAGE);
const DIR = fs.existsSync(pos[0]) && fs.statSync(pos[0]).isDirectory() ? path.resolve(pos[0]) : (a => { const R = path.join(__dirname, '..', '..', '..', 'lessons'); for (const s of fs.readdirSync(R)) { const d = path.join(R, s, a); if (fs.existsSync(path.join(d, 'lesson.json'))) return d; } return path.join(R, a); })(pos[0]);   // lessons/<subject>/<id>
const at = f => path.join(DIR, f), mtime = f => fs.existsSync(at(f)) ? fs.statSync(at(f)).mtimeMs : 0;
if (!fs.existsSync(at('lesson.json'))) fail('no lesson.json in ' + DIR);
const L = JSON.parse(fs.readFileSync(at('lesson.json'), 'utf8')), ID = L.id || path.basename(DIR);
const BUILD = 'python3 pipeline/steps/step07_build/build.py ' + ID;
if (!fs.existsSync(at('index.html'))) fail('the lesson is not built yet. Run: ' + BUILD);
for (const f of ['lesson.json', 'dur.json']) if (mtime(f) > mtime('index.html')) fail(`index.html is older than ${f}, so the page does not match the lesson any more. Run: ${BUILD}`);
const m = /^(\d+)x(\d+)$/.exec(opt.size || ''); if (!m) fail('--size must look like 390x844');
const W = +m[1], H = +m[2];
if (![opt.fps, opt.crf].every(v => isFinite(v) && v > 0) || !(opt.max >= 0)) fail('bad --fps, --crf or --max-seconds');
if (!fs.existsSync(CHROME)) fail('Chrome not found at ' + CHROME + ' (set the CHROME environment variable)');
if (!ffmpegPath || !fs.existsSync(ffmpegPath)) fail('ffmpeg-static is missing: run "npm install" in ' + path.join(__dirname, '..'));
const OUT = path.resolve(opt.out || path.join(DIR, 'video', ID + (opt.max ? '.check' : '') + '.mp4')), BASE = OUT.replace(/\.mp4$/i, ''), LOGF = BASE + '.record.json';
const WORK = path.join(os.tmpdir(), `lesson-record-${process.pid}.frames`);
fs.mkdirSync(path.dirname(OUT), { recursive: true });

/* status.json, the same shape common.mark() writes */
function mark(state, note) {
  if (opt.max) return;                                   // a quick check is not the lesson's video
  let st = {}; try { st = JSON.parse(fs.readFileSync(at('status.json'), 'utf8')); } catch (e) {}
  const d = new Date(), z = n => String(n).padStart(2, '0');
  st.video = { state, at: `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}T${z(d.getHours())}:${z(d.getMinutes())}:${z(d.getSeconds())}`, note };
  fs.writeFileSync(at('status.json'), JSON.stringify(st, null, 1));
}

/* keep the Mac awake for as long as this process lives (a sleeping or dimmed Mac ruins a real-time recording) */
let awake = null;
if (spawnSync('which', ['caffeinate']).status === 0) { awake = spawn('caffeinate', ['-dimsu', '-w', String(process.pid)], { stdio: 'ignore' }); awake.on('error', () => { awake = null; }); }
process.on('exit', () => { try { if (awake) awake.kill(); } catch (e) {} if (!opt.keep) try { fs.rmSync(WORK, { force: true }); } catch (e) {} });
process.on('SIGINT', () => { mark('failed', 'interrupted'); process.exit(130); });   // Chrome is closed by puppeteer's own exit hook

/* ---------- runs in the page before its own script: the audio log and the tap dot ---------- */
function pageHook(showTaps) {
  const R = window.__REC = { segs: [], notes: [], startAt: 0 };
  const now = () => performance.timeOrigin + performance.now();          // epoch ms, the same clock as the frame timestamps
  const MP = HTMLMediaElement.prototype, seen = new WeakSet();
  let cur = null;
  const close = (el, why) => {
    if (!cur || cur.el !== el) return; const s = cur; cur = null;
    let c1 = el.currentTime; if (why === 'ended' && isFinite(el.duration)) c1 = el.duration;
    R.segs.push({ src: s.src, c0: s.c0, c1, w0: s.w0, w1: now(), muted: s.muted, rate: s.rate, why, smp: s.smp, len: isFinite(el.duration) ? el.duration : null });
  };
  const open = el => { close(el, 'restart'); cur = { el, src: el.currentSrc, c0: el.currentTime, w0: now(), muted: el.muted || el.volume === 0, rate: el.playbackRate, smp: [] }; };
  const attach = el => {
    if (seen.has(el)) return; seen.add(el);
    el.addEventListener('playing', () => open(el));
    el.addEventListener('pause', () => close(el, 'pause'));
    el.addEventListener('ended', () => close(el, 'ended'));
    el.addEventListener('timeupdate', () => { if (cur && cur.el === el && cur.smp.length < 400) cur.smp.push([now(), el.currentTime]); });
    el.addEventListener('waiting', () => R.notes.push({ t: now(), ev: 'waiting', src: el.currentSrc, ct: el.currentTime }));
    el.addEventListener('error', () => R.notes.push({ t: now(), ev: 'error', src: el.currentSrc }));
  };
  // pause() and a new src are hooked synchronously: the 'pause' event arrives after the position has already been reset
  const play = MP.play, pause = MP.pause, d = Object.getOwnPropertyDescriptor(MP, 'src');
  MP.play = function () { attach(this); return play.apply(this, arguments); };
  MP.pause = function () { close(this, 'pause'); return pause.apply(this, arguments); };
  Object.defineProperty(MP, 'src', { configurable: true, enumerable: d.enumerable, get: d.get, set(v) { close(this, 'newsrc'); attach(this); return d.set.call(this, v); } });
  R.snapshot = () => { const a = R.segs.slice(); if (cur) a.push({ src: cur.src, c0: cur.c0, c1: cur.el.currentTime, w0: cur.w0, w1: now(), muted: cur.muted, rate: cur.rate, why: 'recording-end', smp: cur.smp, len: isFinite(cur.el.duration) ? cur.el.duration : null }); return { segs: a, notes: R.notes, startAt: R.startAt, now: now() }; };

  // the "finger": a translucent dot shown where the automated student taps (headless Chrome draws no cursor)
  const T = window.__TAP = { el: null };
  T.at = (x, y, on, pressed) => { const e = T.el; if (!e) return; e.style.left = x + 'px'; e.style.top = y + 'px'; e.style.opacity = on ? '1' : '0'; e.style.transform = 'scale(' + (pressed ? 0.72 : 1) + ')'; };
  T.off = () => { if (T.el) { T.el.style.opacity = '0'; T.el.style.transform = 'scale(1)'; } };
  if (showTaps) {
    const mk = () => { const e = document.createElement('div'); e.setAttribute('aria-hidden', 'true');
      e.style.cssText = 'position:fixed;left:-99px;top:-99px;width:38px;height:38px;margin:-19px 0 0 -19px;border-radius:50%;box-sizing:border-box;background:rgba(30,30,40,.26);border:2px solid rgba(255,255,255,.9);box-shadow:0 1px 6px rgba(0,0,0,.35);pointer-events:none;z-index:2147483647;opacity:0;transition:opacity .16s ease,transform .14s ease;';
      document.documentElement.appendChild(e); T.el = e; };
    if (document.body) mk(); else document.addEventListener('DOMContentLoaded', mk);
  }
}

/* loads the web fonts the page's text needs, so no frame of the video shows a fallback font. Returns "" or what went wrong. */
async function loadFonts() {
  const text = new Set(document.documentElement.innerText + JSON.stringify([LESSONS, CAP, EN]));
  const covers = f => String(f.unicodeRange || 'U+0-10FFFF').split(',').some(r => { const m = /U\+([0-9A-F?]+)(?:-([0-9A-F]+))?/i.exec(r); if (!m) return true;
    const lo = parseInt(m[1].replace(/\?/g, '0'), 16), hi = parseInt(m[2] || m[1].replace(/\?/g, 'F'), 16); for (const ch of text) { const c = ch.codePointAt(0); if (c >= lo && c <= hi) return true; } return false; });
  const faces = [...document.fonts].filter(covers), late = new Promise(r => setTimeout(() => r('late'), 10000));
  const res = await Promise.race([Promise.all(faces.map(f => f.load().then(() => 1, () => 0))), late]);
  if (res === 'late') return 'the web fonts did not load within 10 s';
  const bad = res.filter(v => !v).length; await document.fonts.ready; await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  return !faces.length ? 'the page declares no web fonts (is the machine offline?)' : bad ? bad + ' of ' + faces.length + ' web font files did not load' : '';
}

(async () => {
  const t00 = Date.now(), say = (...a) => console.log(((Date.now() - t00) / 1000).toFixed(1).padStart(6) + 's', ...a);
  const warns = [], warn = msg => { if (!warns.includes(msg)) { warns.push(msg); say('WARNING', msg); } };
  const url = pathToFileURL(at('index.html')).href + '#' + ID;
  console.log(`recording ${url}\n  -> ${OUT}  (${W}x${H} css px, scale ${SCALE}, ${opt.fps} fps${opt.max ? ', first ' + opt.max + ' s only' : ''})${awake ? '  [caffeinate on]' : ''}`);
  if (!awake) warn('caffeinate not found: keep the computer awake and the screen on until this ends');

  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', defaultViewport: null, args: [
    '--autoplay-policy=no-user-gesture-required', '--mute-audio', `--force-device-scale-factor=${SCALE}`, `--window-size=${W},${H}`, '--hide-scrollbars',
    '--disable-background-timer-throttling', '--disable-backgrounding-occluded-windows', '--disable-renderer-backgrounding'] });
  let fd = null, p = null;
  const cleanup = () => { try { if (fd != null) fs.closeSync(fd); } catch (e) {} fd = null; if (!opt.keep) try { fs.rmSync(WORK, { force: true }); } catch (e) {} };
  try {
    p = await browser.newPage();
    const cdp = await p.createCDPSession();
    // a real device scale factor (the flag above) + an emulated W x H viewport: the screencast then delivers W*2 x H*2 frames
    await cdp.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 0, mobile: false });
    await p.evaluateOnNewDocument(pageHook, opt.taps);
    p.on('pageerror', e => warn('page error: ' + e.message));
    p.on('console', msg => { if (msg.type() === 'error') warn('console error: ' + msg.text().slice(0, 300)); });

    /* ---------- load on the question screen, check the page, load the fonts ---------- */
    await p.goto(url, { waitUntil: 'load', timeout: 60000 });
    const boot = await p.evaluate(() => typeof MODE !== 'string' ? null : { rate: RATE, dpr: devicePixelRatio, w: innerWidth, h: innerHeight, ids: LESSONS.map(l => l.id), clips: Object.keys(CAP), silent: Object.keys(CAP).filter(k => !DUR[k]) });
    if (!boot) throw new Error('index.html does not look like a lesson page (no MODE). Run: ' + BUILD);
    if (!boot.ids.includes(ID)) throw new Error(`index.html holds lesson ${boot.ids.join(', ')}, not ${ID}. Run: ${BUILD}`);
    const noFile = boot.clips.filter(k => !boot.silent.includes(k) && !fs.existsSync(at(path.join('audio', k + '.mp4'))));
    if (boot.silent.length) warn(`${boot.silent.length} of ${boot.clips.length} clips have no audio (Sir is silent there, subtitles only): ${boot.silent.join(', ')}. Run voice.py, then build.py`);
    if (noFile.length) warn('audio files missing for: ' + noFile.join(', ') + '. Run voice.py, then build.py');
    if (boot.rate !== 1) await p.evaluate(() => { RATE = 1; });
    const fontNote = await p.evaluate(loadFonts); if (fontNote) warn(fontNote + '; the video may show fallback fonts');
    say(`page ready: ${boot.w}x${boot.h} css px, devicePixelRatio ${boot.dpr}, ${boot.clips.length - boot.silent.length} of ${boot.clips.length} clips with audio`);

    /* ---------- picture: screencast frames -> one temp file ---------- */
    fd = fs.openSync(WORK, 'w');
    const frames = []; let off = 0, capturing = true;
    cdp.on('Page.screencastFrame', e => {
      cdp.send('Page.screencastFrameAck', { sessionId: e.sessionId }).catch(() => {});
      if (!capturing) return;
      const buf = Buffer.from(e.data, 'base64'); fs.writeSync(fd, buf);
      frames.push({ ts: e.metadata.timestamp * 1000, off, len: buf.length }); off += buf.length;
    });
    // every frame is taken (60 a second while the picture changes). Taking every 2nd one loses changes that last a single frame,
    // such as a new subtitle: Chrome sends nothing more until the next change, so the video would show the old picture until then.
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, everyNthFrame: 1 });
    await sleep(400);
    // enter the question screen afresh, now that the fonts are there: the page's own back button (it runs go(<lesson id>)). This is video time 0.
    const startAt = await p.evaluate(id => { const t = performance.timeOrigin + performance.now(), b = document.querySelector('[data-act="back"]');
      window.__REC.startAt = t; if (b) b.dispatchEvent(new MouseEvent('click', { bubbles: true })); else go(id); return t; }, ID);
    await p.waitForFunction(() => MODE === 'q' && !!SH, { timeout: 10000 }).catch(() => { throw new Error('the question screen did not open'); });
    say('question screen opened: recording');

    /* ---------- the student ---------- */
    const state = () => p.evaluate(() => ({ mode: MODE, stage: STAGE, step: STEP, line: LINE ? (typeof LINE.src === 'string' ? LINE.src : 'text') : '', card: !!SH, paused: PAUSED, hidden: document.hidden, ask: window.ASKINFO || null }));
    // a tap: the dot lands on the first enabled element that carries this answer, then the same synthetic click test.js uses
    const touch = (v, press) => p.evaluate((v, press) => {
      const el = [...document.querySelectorAll('[data-act="a"]')].find(e => e.getAttribute('data-v') === v && !e.disabled); if (!el) return false;
      const b = el.getBoundingClientRect(); window.__TAP.at(b.left + b.width / 2, b.top + b.height / 2, true, press);
      if (press) el.dispatchEvent(new MouseEvent('click', { bubbles: true })); return true; }, v, press);
    const tap = async v => { if (!await touch(v, false)) return false; await sleep(260); const ok = await touch(v, true); await sleep(240); await p.evaluate(() => window.__TAP.off()); return ok; };
    // a slider: one step at a time toward the goal, the dot riding on the thumb
    const slide = async goal => {
      for (let i = 0; i < 60; i++) {
        const done = await p.evaluate(g => { const e = document.querySelector('.card [data-act="slide"]'); if (!e || !window.ASKINFO) return true;
          const v = +e.value; if (v !== g) e.value = v + (g > v ? 1 : -1); e.dispatchEvent(new Event('input', { bubbles: true }));
          const b = e.getBoundingClientRect(), lo = +e.min || 0, hi = +e.max || 100; window.__TAP.at(b.left + 12 + (b.width - 24) * (+e.value - lo) / (hi - lo || 1), b.top + b.height / 2, true, true);
          return +e.value === g; }, goal);
        await sleep(400); if (done) break;
      }
      await p.evaluate(() => window.__TAP.off()); return true;
    };

    // the newer asks (player/asks.js) publish window.ASKPLAN('right'): taps, slides and drags, carried out with the finger dot
    const plan = async () => {
      const acts = await p.evaluate(() => window.ASKPLAN ? window.ASKPLAN('right') : null); if (!acts || !acts.length) return false;
      for (const a of acts) {
        const ok = await p.evaluate(a => { const el = document.querySelector(a.tap || a.slide || a.drag); if (!el || el.disabled) return false; const b = el.getBoundingClientRect();
          if (a.tap) window.__TAP.at(b.left + b.width / 2, b.top + b.height / 2, true, false); return true; }, a);
        if (!ok) { await p.evaluate(() => window.__TAP.off()); return false; }
        if (a.tap && /data-act="bet"/.test(a.tap)) await sleep(1300);          // let "How sure are you?" be read before the bet is tapped
        if (a.tap) { await sleep(300); await p.evaluate(a => { const el = document.querySelector(a.tap); if (!el) return; const b = el.getBoundingClientRect(); window.__TAP.at(b.left + b.width / 2, b.top + b.height / 2, true, true); el.dispatchEvent(new MouseEvent('click', { bubbles: true })); }, a); await sleep(420); }
        if (a.slide) for (let i = 0; i < 400; i++) { const done = await p.evaluate(a => { const e = document.querySelector(a.slide); if (!e) return true; const v = +e.value, st = +e.step || 1, lo = +e.min || 0, hi = +e.max || 100;
            if (Math.abs(v - a.to) >= st / 2) e.value = v + (a.to > v ? st : -st); e.dispatchEvent(new Event('input', { bubbles: true }));
            const b = e.getBoundingClientRect(); window.__TAP.at(b.left + 12 + (b.width - 24) * (+e.value - lo) / (hi - lo || 1), b.top + b.height / 2, true, true); return Math.abs(+e.value - a.to) < st / 2; }, a);
          await sleep(90); if (done) break; }
        if (a.drag) { const r = await p.evaluate(sel => { const b = document.querySelector(sel).getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; }, a.drag);
          const pt = ([fx, fy]) => [r[0] + fx * r[2], r[1] + fy * r[3]];
          await p.evaluate(([x, y]) => window.__TAP.at(x, y, true, false), pt(a.pts[0])); await sleep(350);
          for (let k = 0; k < a.pts.length; k++) { const [x, y] = pt(a.pts[k]);
            await p.evaluate((sel, x, y, ty) => { const el = document.querySelector(sel); window.__TAP.at(x, y, true, true); if (el) el.dispatchEvent(new PointerEvent(ty, { clientX: x, clientY: y, pointerId: 7, pointerType: 'touch', isPrimary: true, bubbles: true })); }, a.drag, x, y, k ? 'pointermove' : 'pointerdown');
            await sleep(160); }
          const [x, y] = pt(a.pts[a.pts.length - 1]); await p.evaluate((sel, x, y) => { const el = document.querySelector(sel); if (el) el.dispatchEvent(new PointerEvent('pointerup', { clientX: x, clientY: y, pointerId: 7, pointerType: 'touch', isPrimary: true, bubbles: true })); }, a.drag, x, y); }
      }
      await sleep(240); await p.evaluate(() => window.__TAP.off()); return true;
    };

    let lastKey = '', lastChange = Date.now(), pausedSince = 0, partial = false; const answers = [], tried = {}, qSince = Date.now();
    const videoMs = () => { const f = frames.find(f => f.ts >= startAt + 50); return f ? Date.now() - f.ts : 0; };
    while (true) {
      if (opt.max && videoMs() >= opt.max * 1000 + 150) { partial = true; say(`stopping after ${opt.max} s (--max-seconds)`); break; }
      const s = await state();
      const key = `${s.mode}:${s.stage}:${s.step}:${s.ask ? 'ask ' + s.ask.scene : s.card ? 'card' : 'talk'}:${s.line}`;
      if (key !== lastKey) { say(`scene ${s.stage} step ${s.step}  ${s.line ? 'Sir: ' + s.line : s.ask ? 'waiting for the answer to ' + s.ask.scene : '-'}`); lastKey = key; lastChange = Date.now(); }
      else if (Date.now() - lastChange > STUCK_MS) throw new Error(`the lesson is stuck: nothing changed for ${STUCK_MS / 1000} s at ${key}`);
      if (s.paused) { if (!pausedSince) pausedSince = Date.now(); else if (Date.now() - pausedSince > 5000) throw new Error(`the lesson paused itself at ${key}${s.hidden ? ' (the page says it is hidden)' : ''}; a recording with a pause in it is no use`); } else pausedSince = 0;
      if (s.mode === 'end') {
        // let Sir finish the closing line: at least 4.5 s, at most 60 s after the end screen appears
        const t = Date.now(); say('end screen reached, waiting for the closing line');
        while (Date.now() - t < 60000) { const talking = await p.evaluate(() => !!LINE); if (!talking && Date.now() - t >= 4500) break; await sleep(200); }
        await sleep(3000); break;                                                      // hold the end card: the last words and lines stay readable
      }
      if (s.mode === 'q') {
        // the question screen: let Sir finish the intro, wait about a second more, then tap "Solve with Sir"
        if (!s.line && !s.paused && Date.now() - qSince > 2500 && Date.now() - (tried['(question)'] || 0) > 6000) {
          await sleep(1000); const t = Date.now(); tried['(question)'] = t;
          const PARTS = (process.argv.includes('--part') ? process.argv[process.argv.indexOf('--part') + 1] : '').split(',').filter(Boolean);   // --part b,d: a video of only those parts
          if (PARTS.length) { for (const k of PARTS) { await p.evaluate(k => { const b = document.querySelector(`.pchb[data-v="${k}"]`); if (b) b.click(); }, k); await sleep(500); }
            if (await tap('parts')) { answers.push({ wall: t, scene: '(question)', kind: 'start', value: 'parts ' + PARTS.join(',') }); say('  chose parts ' + PARTS.join(', ')); lastChange = Date.now(); } else warn('question screen: could not start the chosen parts'); }
          else if (await tap('stuck')) { answers.push({ wall: t, scene: '(question)', kind: 'start', value: 'stuck' }); say('  tapped "Solve with Sir"'); lastChange = Date.now(); }
          else warn('question screen: no "Solve with Sir" button to tap');
        }
        await sleep(150); continue;
      }
      if (s.mode !== 'guided') throw new Error('the lesson left the guided flow (mode ' + s.mode + ')');
      if (s.ask && !s.line && Date.now() - (tried[s.ask.scene] || 0) > 6000) {
        await sleep(800 + Math.random() * 400);                                     // a quick student: answers about a second after Sir stops (long pauses felt like dead air)
        const s2 = await state();
        if (s2.ask && s2.ask.scene === s.ask.scene && !s2.line && !s2.paused) {
          const a = s2.ask, t = Date.now(); if (answers.some(x => x.scene === a.scene)) warn(`ask ${a.scene}: the first answer did not register, answering again`);
          tried[a.scene] = t;
          const ok = a.plan ? await plan() : a.kind === 'slider' ? await slide(a.goal) : await tap(a.ok);
          if (ok) { answers.push({ wall: t, scene: a.scene, kind: a.kind, value: a.plan ? 'plan' : a.kind === 'slider' ? a.goal : a.ok }); say(`  answered ${a.scene} (${a.kind}): ${a.plan ? 'its plan' : a.kind === 'slider' ? 'slider to ' + a.goal : a.ok}`); lastChange = Date.now(); }
          else warn(`ask ${a.scene}: nothing on screen to tap for the right answer "${a.ok}"`);
        }
        continue;
      }
      await sleep(150);
    }
    const stopWall = Date.now();
    capturing = false; await cdp.send('Page.stopScreencast').catch(() => {});
    const snap = await p.evaluate(() => window.__REC.snapshot());
    const xp = await p.evaluate(() => P.xp).catch(() => null);
    const clipId = src => decodeURIComponent(src.split('/').pop() || '').replace(/\.mp4$/, '');
    const caps = await p.evaluate(() => CAP).catch(() => ({}));
    await browser.close();
    fs.closeSync(fd); fd = null;

    /* ---------- timeline ---------- */
    // video time 0 = the first frame at least 50 ms after the question screen was entered (a frame already on its way may still show the screen before)
    const i0 = frames.findIndex(f => f.ts >= startAt + 50), F = i0 < 0 ? [] : frames.slice(i0);
    if (F.length < 2) throw new Error('no frames were captured');
    const T0 = F[0].ts, dur = opt.max ? Math.min(opt.max, (stopWall - T0) / 1000) : (stopWall - T0) / 1000, nOut = Math.round(dur * opt.fps), slot = 1000 / opt.fps;
    const gaps = []; for (let i = 1; i < F.length; i++) gaps.push(F[i].ts - F[i - 1].ts);
    const sorted = gaps.slice().sort((a, b) => a - b), pc = x => sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * x))];
    const cap = { frames: F.length, firstFrameAfterStartMs: Math.round(T0 - startAt), avgFps: +(F.length / dur).toFixed(2), intervalMs: { p50: +pc(.5).toFixed(1), p90: +pc(.9).toFixed(1), p99: +pc(.99).toFixed(1), max: +sorted[sorted.length - 1].toFixed(0) },
      gapsOver100ms: gaps.filter(g => g >= 100).length, gapsOver1s: gaps.filter(g => g >= 1000).length, jpegMB: +(off / 1048576).toFixed(0) };

    // audio: one entry per stretch of a clip that was really played, placed where it started
    const clips = [];
    for (const s of snap.segs) {
      if (s.muted) continue;
      const id = clipId(s.src), file = at(path.join('audio', id + '.mp4')), rate = s.rate || 1; let c0 = s.c0, played = s.c1 - s.c0;
      // start = median over the element's own (clock, position) reports, so one late event cannot shift the clip
      const est = [s.w0].concat((s.smp || []).filter(q => q[1] >= s.c0 && q[1] <= s.c1 + 0.01).map(q => q[0] - (q[1] - s.c0) * 1000 / rate)).sort((a, b) => a - b);
      let start = (est[est.length >> 1] + FRAME_LEAD_MS - T0) / 1000;
      if (start + played < 0.03 || start >= dur) continue;                           // played before the recording began (while the fonts loaded) or after its end
      if (!fs.existsSync(file)) { warn('clip file missing: ' + file); continue; }
      if (rate !== 1) warn(`clip ${id} played at rate ${rate}; it is placed at normal speed`);
      if (start < 0) { c0 -= start; played += start; start = 0; }
      if (start + played > dur) played = dur - start; if (played < 0.03) continue;
      // if the element's position did not advance in step with the clock (a stall), part of this clip is off by up to that much
      const slip = est.length > 2 ? est[est.length - 1] - est[0] : 0;
      if (slip > 150) warn(`clip ${id}: playback position slipped ${Math.round(slip)} ms against the clock while it played (stall?)`);
      const cut = !(s.why === 'ended' || (s.len != null && s.c1 >= s.len - 0.12));
      if (cut && !partial) warn(`clip ${id} was cut short after ${played.toFixed(1)} s (${s.why})`);
      clips.push({ id, file, start: +start.toFixed(3), from: +c0.toFixed(3), played: +played.toFixed(3), slipMs: Math.round(slip), cut, why: s.why, len: s.len, text: caps[id] || '' });
    }
    clips.sort((a, b) => a.start - b.start);
    for (let i = 1; i < clips.length; i++) if (clips[i].start < clips[i - 1].start + clips[i - 1].played - 0.05) warn(`clips ${clips[i - 1].id} and ${clips[i].id} overlap`);
    for (const n of snap.notes) if (n.ev === 'error') warn('audio error on ' + clipId(n.src));
    if (!clips.length) warn('no voice was played: the video is silent');
    say(`captured ${F.length} frames over ${dur.toFixed(1)} s, ${clips.length} voice clips; encoding...`);

    /* ---------- encode: frames -> constant frame rate H.264, clips -> one AAC track ---------- */
    const SR = 48000, args = ['-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(opt.fps), '-c:v', 'mjpeg', '-i', 'pipe:0'];
    const fl = ['[0:v]scale=w=trunc(iw/2)*2:h=trunc(ih/2)*2:in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p[v]'];
    clips.forEach((c, i) => {
      args.push('-i', c.file);
      const f = [`atrim=start=${c.from}:duration=${c.played}`, 'asetpts=PTS-STARTPTS', `aresample=${SR}`, 'aformat=sample_fmts=fltp:channel_layouts=mono'];
      if (c.from > 0.01) f.push('afade=t=in:st=0:d=0.02');
      if (c.cut && c.played > 0.1) f.push(`afade=t=out:st=${(c.played - 0.04).toFixed(3)}:d=0.04`);   // no click where a line was cut short
      f.push(`adelay=${Math.round(c.start * SR)}S:all=1`);
      fl.push(`[${i + 1}:a]${f.join(',')}[a${i}]`);
    });
    if (clips.length) fl.push(clips.map((c, i) => `[a${i}]`).join('') + (clips.length > 1 ? `amix=inputs=${clips.length}:normalize=0:dropout_transition=0,` : '') + `apad=whole_dur=${dur.toFixed(3)},atrim=0:${dur.toFixed(3)}[aout]`);
    else fl.push(`anullsrc=r=${SR}:cl=mono,atrim=0:${dur.toFixed(3)}[aout]`);
    args.push('-filter_complex', fl.join(';'), '-map', '[v]', '-map', '[aout]',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', String(opt.crf), '-pix_fmt', 'yuv420p', '-r', String(opt.fps),
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
      '-c:a', 'aac', '-b:a', '128k', '-ar', String(SR), '-ac', '2', '-movflags', '+faststart', '-t', dur.toFixed(3), OUT);
    const ff = spawn(ffmpegPath, args, { stdio: ['pipe', 'inherit', 'pipe'] });
    let fferr = ''; ff.stderr.on('data', d => { fferr += d; });
    const ffDone = new Promise(res => ff.on('close', res)); let pipeErr = null; ff.stdin.on('error', e => { pipeErr = e; });
    // output frame n shows the newest captured frame stamped no later than a quarter slot after n/fps (captured frames sit on a
    // 60 Hz grid, so the quarter-slot margin keeps the choice steady instead of flickering between neighbours)
    const rfd = fs.openSync(WORK, 'r'); let j = 0, held = -1, buf = null;
    for (let n = 0; n < nOut && !pipeErr; n++) {
      const t = T0 + n * slot + slot / 4;
      while (j + 1 < F.length && F[j + 1].ts <= t) j++;
      if (j !== held) { buf = Buffer.allocUnsafe(F[j].len); fs.readSync(rfd, buf, 0, F[j].len, F[j].off); held = j; }
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    fs.closeSync(rfd); ff.stdin.end();
    const code = await ffDone;
    if (code !== 0) throw new Error('ffmpeg failed (' + code + '): ' + fferr.slice(-1500));

    /* ---------- report ---------- */
    const probe = spawnSync(ffmpegPath, ['-hide_banner', '-i', OUT], { encoding: 'utf8' }).stderr || '';
    const mDur = /Duration: (\d+):(\d+):([\d.]+)/.exec(probe), streams = probe.split('\n').filter(l => /Stream #/.test(l)).map(l => l.trim());
    const outDur = mDur ? +mDur[1] * 3600 + +mDur[2] * 60 + +mDur[3] : null, size = fs.statSync(OUT).size, mmss = t => Math.floor(t / 60) + ':' + (t % 60).toFixed(2).padStart(5, '0');
    if (!streams.some(l => /Video: h264/.test(l)) || !streams.some(l => /Audio: aac/.test(l))) throw new Error('the written file does not have both an H.264 and an AAC stream: ' + streams.join(' | '));
    const ans = answers.map(a => ({ at: +((a.wall - T0) / 1000).toFixed(2), scene: a.scene, kind: a.kind, value: a.value }));
    fs.writeFileSync(LOGF, JSON.stringify({ lesson: ID, url, out: OUT, finished: !partial, recordedAt: new Date().toISOString(), viewport: [W, H], scale: SCALE, fps: opt.fps, duration: outDur, bytes: size, streams, xp, capture: cap,
      clips: clips.map(c => ({ ...c, file: undefined })), answers: ans, warnings: warns }, null, 1));
    console.log('\n===== ' + OUT + (partial ? '  (quick check: the first ' + opt.max + ' s only)' : '') + ' =====');
    console.log(`duration: ${outDur != null ? outDur.toFixed(2) + ' s (' + mmss(outDur) + ')' : '?'}   size: ${(size / 1048576).toFixed(2)} MB`);
    streams.forEach(l => console.log('  ' + l));
    console.log(`capture: ${cap.frames} frames from Chrome (${cap.avgFps} per second on average; a still picture sends none), frame interval ms p50/p90/p99/max = ${cap.intervalMs.p50}/${cap.intervalMs.p90}/${cap.intervalMs.p99}/${cap.intervalMs.max}`);
    console.log(`answers: ${ans.length}${ans.length ? '  ' + ans.map(a => `${a.scene} at ${mmss(a.at)}`).join(', ') : ''}`);
    console.log('voice (offset in the video, clip, seconds played):');
    for (const c of clips) console.log(`  ${mmss(c.start).padStart(8)}  ${c.id.padEnd(12)} ${c.played.toFixed(2).padStart(6)} s${c.from > 0.01 ? ' [from ' + c.from.toFixed(2) + ']' : ''}${c.cut ? ' *cut: ' + c.why : ''}  ${c.text.slice(0, 64)}`);
    console.log(warns.length ? 'warnings:\n  ' + warns.join('\n  ') : 'warnings: none');
    console.log('log: ' + LOGF);
    mark('done', `${mmss(outDur || dur)} · ${(size / 1048576).toFixed(1)} MB · ${clips.length} voice clips · ${ans.length} answers` + (warns.length ? ` · ${warns.length} warnings (see ${path.basename(LOGF)})` : ''));
    cleanup(); process.exit(0);
  } catch (e) {
    console.error('\nRECORDING FAILED: ' + (e && e.message || e));
    try { if (p) { await p.screenshot({ path: BASE + '.failed.png' }); console.error('the screen at that moment: ' + BASE + '.failed.png'); } } catch (e2) {}
    try { await browser.close(); } catch (e2) {}
    mark('failed', String(e && e.message || e).slice(0, 300));
    cleanup(); process.exit(1);
  }
})();
