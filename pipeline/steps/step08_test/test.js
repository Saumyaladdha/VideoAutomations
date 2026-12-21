#!/usr/bin/env node
/* Step 8 · test. Plays a built lesson by itself in headless Chrome, answers every ask, and reports problems.
   usage: node pipeline/steps/step08_test/test.js <lesson id or folder> [--size 390x844] [--wrong] [--rate 3] [--from N] [--controls]
   --wrong     answer each ask wrongly once before the right answer (this exercises every wrong-answer line)
   --controls  also press the player's controls part-way (pause, hear again, skip, previous step, the list of steps); always on for tests/all-asks
   Checks from the teachers' review (pipeline/rules/teacher-review.md):
     C1  after a wrong answer the bubble is never the green "Correct!", and nothing is marked right before the student taps it
     C4  every spot a pick ask lets the student tap is marked and at least 44 px (48 wanted) on a phone; the tick and cross of "mark a copy" too
     C9  the controls work, and the lesson still reaches its end after going back a step
   Output: lessons/<subject>/<id>/test/<tag>/NN_*.png, sheet*.png (contact sheets) and report.json. Exit code 0 = finished with no errors. */
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', 'node_modules', 'puppeteer-core'));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const args = process.argv.slice(2), flag = n => args.includes('--' + n), opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
/* A queue for the whole machine: at most SLOTS tests run at once (many agents test in parallel, and an overloaded Mac makes
   Chrome drop its page: "Target closed"). A slot is a folder holding the owner's process id; a dead owner's slot is taken over. */
const SLOTS = +(process.env.TEST_SLOTS || 6), SLOTDIR = path.join(require('os').tmpdir(), 'lesson-test-slots');
let SLOT = null;
const alive = pid => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === 'EPERM'; } };
async function takeSlot() {
  fs.mkdirSync(SLOTDIR, { recursive: true }); const t0 = Date.now(); let said = false;
  for (;;) {
    for (let k = 0; k < SLOTS; k++) { const d = path.join(SLOTDIR, 'slot' + k);
      try { fs.mkdirSync(d); fs.writeFileSync(path.join(d, 'pid'), String(process.pid)); SLOT = d; return; }
      catch (e) { let pid = 0; try { pid = +fs.readFileSync(path.join(d, 'pid'), 'utf8'); } catch (x) {}
        const old = (() => { try { return Date.now() - fs.statSync(d).mtimeMs; } catch (x) { return 0; } })();
        if ((pid && !alive(pid)) || (!pid && old > 5000) || old > 15 * 60000) { try { fs.rmSync(d, { recursive: true, force: true }); } catch (x) {} } } }
    if (!said) { console.error('waiting for a free test slot (other tests are running)…'); said = true; }
    if (Date.now() - t0 > 30 * 60000) throw new Error('no free test slot after 30 minutes');
    await sleep(1500 + Math.floor(process.pid % 700));
  }
}
const freeSlot = () => { if (SLOT) { try { fs.rmSync(SLOT, { recursive: true, force: true }); } catch (e) {} SLOT = null; } };
process.on('exit', freeSlot); for (const sg of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(sg, () => { freeSlot(); process.exit(130); });
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async () => {
  const arg = args.find(a => !a.startsWith('--') && a !== opt('size') && a !== opt('rate') && a !== opt('from'));
  const dir = fs.existsSync(arg) ? path.resolve(arg) : (a => { const R = path.join(__dirname, '..', '..', '..', 'lessons'); for (const s of fs.readdirSync(R)) { const d = path.join(R, s, a); if (fs.existsSync(path.join(d, 'lesson.json'))) return d; } return path.join(R, a); })(arg);   // lessons/<subject>/<id>
  const L = JSON.parse(fs.readFileSync(path.join(dir, 'lesson.json'), 'utf8'));
  const [W, H] = opt('size', '390x844').split('x').map(Number), RATE = +opt('rate', 3), WRONG = flag('wrong'), FROM = opt('from', '0');
  const tag = `${W}x${H}${WRONG ? '-wrong' : ''}`, out = path.join(dir, 'test', tag); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  await takeSlot();
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
  const p = await b.newPage(); await p.setViewport({ width: W, height: H, deviceScaleFactor: 2 });
  const CONTROLS = flag('controls') || (L.id === 'test-all-asks' && !WRONG && FROM === '0');
  const rep = { lesson: L.id, size: `${W}x${H}`, wrongFirst: WRONG, finished: false, errors: [], overflow: [], hidden: [], sizeChanges: [], asks: [], seconds: 0, taps: [], tapWarnings: [], controls: null };
  const fail = m => { if (!rep.errors.includes(m)) rep.errors.push(m); };
  /* C1: a wrong answer is waiting to be put right in this scene (wrongAt = when it was given); final = the kinds whose whole result is then "not right" (a far guess, a round with a miss) */
  let wrongIn = '', wrongAt = 0, wrongFinal = {};
  /* C4: the size of what the student has to tap, measured once for each ask as it opens */
  const measured = {};
  const measure = async a => { if (measured[a.scene]) return; measured[a.scene] = 1;
    const m = await p.evaluate(() => { const box = el => { const r = el.getBoundingClientRect(); return { w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }, out = { pick: [], nomark: [], cpb: [], seg: [] };
      for (const el of document.querySelectorAll('.bin [data-pick].pick[data-act]')) { const v = el.getAttribute('data-pick'), g = [...document.querySelectorAll('.bin .pkm')].find(x => x.getAttribute('data-pk') === v), h = g && g.querySelector('.pkh');
        if (!g || !h || !g.querySelector('.pkr')) out.nomark.push(v); else out.pick.push(Object.assign({ v }, box(h))); }
      for (const el of document.querySelectorAll('.bin .cpy.live .cpb')) out.cpb.push(box(el));
      for (const el of document.querySelectorAll('.bin .seg[data-act]')) out.seg.push(box(el));
      return out; }).catch(() => null);
    if (!m) return; const phone = W <= 430;
    for (const v of m.nomark) fail(`ask ${a.scene} (pick): the spot "${v}" has no marker on the figure, so a student cannot see where to tap`);
    for (const t of m.pick) { rep.taps.push({ scene: a.scene, kind: 'pick', v: t.v, w: t.w, h: t.h }); const d = Math.min(t.w, t.h);
      if (phone && d < 44) fail(`ask ${a.scene} (pick): the tap area of "${t.v}" is ${t.w}×${t.h} px, under 44 px (its neighbour is too close: move the spots apart in the figure)`);
      else if (phone && d < 48) rep.tapWarnings.push(`ask ${a.scene} (pick): the tap area of "${t.v}" is ${t.w}×${t.h} px, under the 48 px wanted`); }
    for (const t of m.cpb) { rep.taps.push({ scene: a.scene, kind: 'examine', w: t.w, h: t.h }); if (Math.min(t.w, t.h) < 44) fail(`ask ${a.scene} (examine): a tick or cross button is ${t.w}×${t.h} px, under 44 px`); }
    if (a.kind === 'examine' && !m.cpb.length) fail(`ask ${a.scene} (examine): the copy shows no tick and cross buttons`);
    for (const t of m.seg) { rep.taps.push({ scene: a.scene, kind: 'catch', w: t.w, h: t.h }); if (phone && t.h < 20) rep.tapWarnings.push(`ask ${a.scene} (catch): a phrase to tap is only ${t.h} px tall`); }
  };
  /* C9: the controls, pressed once while Sir is speaking in the third step (so there is a step to go back to) */
  let ctlDone = !CONTROLS;
  const controls = async () => { const c = {}; ctlDone = true; const st = () => p.evaluate(() => ({ paused: PAUSED, line: LINE && typeof LINE.src === 'string' ? LINE.src : '', stage: STAGE, step: STEP, mode: MODE, running: RUNNING, xp: P.xp || 0, board: !!document.querySelector('.bin').textContent.trim(), played: BACK.played.slice(), xpAt: Object.assign({}, BACK.xp) }));
    const click = sel => p.evaluate(sel => { const e = document.querySelector(sel); if (!e) return false; e.dispatchEvent(new MouseEvent('click', { bubbles: true })); return true; }, sel);
    const a = await st();
    c.pause = (await click('.pc [data-act="pause"]')) && (await st()).paused === true; await sleep(250); c.resume = (await click('.pov [data-act="pause"], .pc [data-act="pause"]')) && (await st()).paused === false;
    c.replay = (await click('.pc [data-act="replay"]')) && !!(await st()).running;
    c.steps = (await click('.ht[data-act="steps"]')) && (await p.evaluate(() => document.querySelectorAll('.wm .stb').length)) >= 2 && (await click('.wm [data-act="wclose"]')); await sleep(200);
    const b = await st(); c.skip = (await click('.pc [data-act="skip"]')); await sleep(500);
    c.prev = await click('.pc [data-act="prev"]'); await sleep(1500); const d = await st();
    c.prevTo = `step ${b.stage + 1} → step ${d.stage + 1}`;
    c.prev = c.prev && d.running && d.mode === 'guided' && d.board && d.stage <= b.stage && b.played.includes(d.stage) && d.xp === (b.xpAt[d.stage] || 0);
    rep.controls = c; for (const k of ['pause', 'resume', 'replay', 'steps', 'skip', 'prev']) if (!c[k]) fail(`controls: "${k}" did not work (was at step ${a.stage + 1}, line ${a.line})`); };
  p.on('pageerror', e => rep.errors.push('pageerror: ' + e.message));
  p.on('console', async m => { if (m.type() !== 'error') return; const a = await Promise.all(m.args().map(h => h.evaluate(v => v && v.stack ? v.stack : String(v)).catch(() => '?'))); const t = a.join(' '); if (!/favicon|fonts\.g/.test(t)) rep.errors.push('console: ' + t.slice(0, 600)); });
  await p.goto('file://' + path.join(dir, 'index.html') + '#' + L.id + '@' + FROM, { waitUntil: 'load' });
  await p.evaluate(r => { RATE = r; try { AUD.playbackRate = r; } catch (e) {} }, RATE);
  let n = 0, lastShot = 0, lastKey = '', prevHid = '', prevHid2 = '', t0 = Date.now(), tried = {}, figs = {};
  const shot = async t => { await p.screenshot({ path: path.join(out, String(n++).padStart(2, '0') + '_' + t.replace(/[^a-z0-9]+/gi, '-').slice(0, 40) + '.png') }); lastShot = Date.now(); };
  const tap = v => p.evaluate(v => { const el = [...document.querySelectorAll('[data-act="a"]')].find(e => e.getAttribute('data-v') === v && !e.disabled); if (el) el.dispatchEvent(new MouseEvent('click', { bubbles: true })); return !!el; }, v);
  /* the newer asks (player/asks.js) publish window.ASKPLAN(which): taps, slides and drags; carry them out one by one */
  const runPlan = async acts => {
    for (const a of acts || []) {
      const found = await p.evaluate(a => { const el = document.querySelector(a.tap || a.slide || a.drag); if (!el || el.disabled) return false;
        if (a.tap) el.dispatchEvent(new MouseEvent('click', { bubbles: true })); return true; }, a);
      if (!found) return false;
      if (a.slide) for (let i = 0; i < 400; i++) { const done = await p.evaluate(a => { const e = document.querySelector(a.slide); if (!e) return true; const v = +e.value, st = +e.step || 1;
          if (Math.abs(v - a.to) < st / 2) { e.dispatchEvent(new Event('input', { bubbles: true })); return true; } e.value = v + (a.to > v ? st : -st); e.dispatchEvent(new Event('input', { bubbles: true })); return false; }, a); if (done) break; await sleep(30); }
      if (a.drag) await p.evaluate(async a => { const el = document.querySelector(a.drag), r = el.getBoundingClientRect();
        const at = ([fx, fy]) => ({ clientX: r.left + fx * r.width, clientY: r.top + fy * r.height, pointerId: 7, pointerType: 'touch', isPrimary: true, bubbles: true });
        el.dispatchEvent(new PointerEvent('pointerdown', at(a.pts[0]))); for (const q of a.pts) { el.dispatchEvent(new PointerEvent('pointermove', at(q))); await new Promise(z => setTimeout(z, 30)); }
        el.dispatchEvent(new PointerEvent('pointerup', at(a.pts[a.pts.length - 1]))); }, a);
      await sleep(220);
    }
    return true;
  };
  while (Date.now() - t0 < 480000) {
    const s = await p.evaluate(() => {
      const board = document.querySelector('.board'), bw = board ? board.clientWidth : 0;
      const over = [...document.querySelectorAll('.bin .hw, .bin .row3, .bin .gvc span, .bin .srow, .bin .qcd, .bin .tb, .bin .tb table, .bin .pt')].filter(e => e.offsetHeight && getComputedStyle(e).visibility !== 'hidden' && (e.getBoundingClientRect().right > board.getBoundingClientRect().right - 4 || (e.parentElement && e.classList.contains('hw') && (e.querySelector('.hwt') || e).getBoundingClientRect().width > e.parentElement.clientWidth + 2))   /* the text, not the pen that ends past it */).map(e => e.textContent.trim().slice(0, 40));
      const f = document.querySelector('.bin [data-figname] svg'), r = f && !(f.getAnimations && f.getAnimations().length) ? f.getBoundingClientRect() : null;   // not mid-glide: a carried figure animates to its new size
      /* anything already written that is cut off at the bottom of the board, or hidden under the subtitle bar (only checked with no card open) */
      let hid = '';
      if (!SH && board) {
        const br2 = board.getBoundingClientRect();
        for (const el of document.querySelectorAll('.bin .bc:not(.hbc) > .on')) {
          if (!el.offsetHeight || el.closest('.hbc')) continue;
          const lr = el.getBoundingClientRect(); if (lr.bottom <= br2.top + 4) continue;          // scrolled up past the top: fine
          if (lr.height > br2.height - 30 && lr.top < br2.bottom - 60) continue;                   // a block taller than the board (a long case, a long table) fills the view: it cannot fit
          const x = Math.max(lr.left + 4, Math.min(lr.left + lr.width / 2, lr.right - 4)), y = Math.min(lr.bottom - 3, innerHeight - 1), top = y > 0 ? document.elementFromPoint(x, y) : null;
          if (lr.bottom > br2.bottom + 2 || (top && !board.contains(top))) { hid = (el.textContent || '').trim().slice(0, 40) || el.className; break; }
        }
      }
      /* with a card open: a button of the card cut off at its bottom edge */
      let cut = '';
      const cd = document.querySelector('.card:not([hidden])');
      if (SH && cd) { const db = cd.querySelector('.db'), cb = (db || cd).getBoundingClientRect();   // the card's body scrolls: anything below its visible bottom needs a scroll to be found
        for (const el of cd.querySelectorAll('.db button, .db .opt, .db .tile')) { if (!el.offsetHeight) continue; const r2 = el.getBoundingClientRect(); if (r2.bottom > cb.bottom + 1) { cut = 'card: ' + ((el.textContent || '').trim().slice(0, 40) || el.className); break; } } }
      if (SH && cd && !cut) for (const el of cd.querySelectorAll('.db .opt .tx, .db .tile, .db .chp, .db .ordb .hw')) { if (el.offsetHeight && el.scrollWidth > el.clientWidth + 2) { cut = 'card: text does not fit its button: ' + (el.textContent || '').trim().slice(0, 40); break; } }
      if (!hid && cut) hid = cut;
      const bub = document.querySelector('.card:not([hidden]) .bub'), bh = bub && bub.querySelector('b');
      return { tone: LINE ? LINE.tone : '', bubOk: !!(SH && bub && (bub.classList.contains('ok') || (bh && /^correct/i.test(bh.textContent.trim())))), okMark: !!document.querySelector('.card:not([hidden]) .opt.ok, .card:not([hidden]) .tile.ok, .bin .pkm.ok, .bin .seg.ok[role="button"]'),   // only this ask's own marks: a spot or phrase found in an earlier ask keeps its tick
        mode: MODE, stage: STAGE, step: STEP, line: LINE && typeof LINE.src === 'string' ? LINE.src : '', card: !!SH, ask: window.ASKINFO || null, over, hid, fig: r ? Math.round(r.width) + 'x' + Math.round(r.height) : '', figName: f ? f.closest('[data-figname]').dataset.figname + '@' + STAGE : '', xp: P.xp };
    });
    const key = s.mode + ':' + s.stage + ':' + s.step + ':' + s.line + ':' + (s.card ? 'card' : '');
    for (const o of s.over) if (!rep.overflow.includes(o)) rep.overflow.push(o);
    // a newly written line still covered on three samples in a row (about 1 s) counts as hidden; two were not enough on a busy machine, where the board's glide lags
    if (s.hid && s.hid === prevHid && s.hid === prevHid2 && !rep.hidden.includes(s.hid)) { rep.hidden.push(s.hid); await shot('hidden'); }
    prevHid2 = prevHid; prevHid = s.hid;
    if (s.fig && s.fig !== '0x0' && s.figName) { const k = s.figName; if (figs[k] && figs[k] !== s.fig && !rep.sizeChanges.some(x => x.startsWith(k + ':'))) rep.sizeChanges.push(k + ': ' + figs[k] + ' → ' + s.fig); figs[k] = figs[k] || s.fig; }
    if (key !== lastKey) { lastKey = key; if (Date.now() - lastShot > 900) await shot(`${s.stage}-${s.step}-${s.line || 'ask'}`); }
    else if (Date.now() - lastShot > 3200) await shot(`${s.stage}-${s.step}-${s.line || 'ask'}`);
    if (s.mode === 'end') { await sleep(3500); await shot('end'); rep.finished = true; rep.xp = s.xp; break; }
    /* C1: after a wrong answer, never the green bubble, and nothing ticked until the student (the test) taps the right one */
    if (wrongIn && (!s.ask || s.ask.scene !== wrongIn)) wrongIn = '';
    if (wrongIn) { if (s.bubOk && Date.now() - wrongAt < 2500) fail(`ask ${wrongIn}: the bubble says "Correct!" right after a wrong answer`);
      if (s.okMark) fail(`ask ${wrongIn}: an option was marked right after a wrong answer, without the student tapping it`); }
    if (s.ask && wrongFinal[s.ask.scene] && s.tone === 'ok' && (s.line === s.ask.scene + '_ok' || s.line === s.ask.scene + '_far')) fail(`ask ${s.ask.scene} (${s.ask.kind}): the closing line has the green "Correct!" heading although the answer was not right`);
    if (!ctlDone && s.mode === 'guided' && s.stage >= 2 && s.line && !s.card && !s.ask) await controls();
    if (s.ask && !s.line) {
      await sleep(700); await shot('ask-' + s.ask.scene); await measure(s.ask); wrongIn = '';
      if (s.ask.kind === 'slider') { for (let i = 0; i < 30; i++) { const done = await p.evaluate(g => { const e = document.querySelector('.card [data-act="slide"]'); if (!e || !window.ASKINFO) return true; const v = +e.value; if (v === g) { e.dispatchEvent(new Event('input', { bubbles: true })); return true; } e.value = v + (g > v ? 1 : -1); e.dispatchEvent(new Event('input', { bubbles: true })); return false; }, s.ask.goal); await sleep(350); if (done) break; } rep.asks.push({ scene: s.ask.scene, kind: 'slider' }); }
      else if (s.ask.plan) { const which = WRONG && !tried[s.ask.scene] ? 'wrong' : 'right'; tried[s.ask.scene] = 1;
        let acts = await p.evaluate(w => window.ASKPLAN ? window.ASKPLAN(w) : null, which); let used = which;
        if (which === 'wrong' && (!acts || !acts.length)) { acts = await p.evaluate(() => window.ASKPLAN ? window.ASKPLAN('right') : null); used = 'right'; }
        const ok = acts && acts.length ? await runPlan(acts) : false; rep.asks.push({ scene: s.ask.scene, kind: s.ask.kind, tapped: used + ' plan (' + (acts || []).length + ' steps)', wrong: used === 'wrong', found: ok });
        if (used === 'wrong' && ok) { if (/^(estimate|lightning)/.test(s.ask.kind)) wrongFinal[s.ask.scene] = 1; else if (/^mcq/.test(s.ask.kind)) { wrongIn = s.ask.scene; wrongAt = Date.now(); } }
        if (!ok) rep.errors.push(`ask ${s.ask.scene} (${s.ask.kind}): its ${used} plan could not be carried out`); }
      else { const w = WRONG && !tried[s.ask.scene] && s.ask.wrong.length ? s.ask.wrong[0] : null; tried[s.ask.scene] = 1; const v = w || s.ask.ok;
        const ok = await tap(v); rep.asks.push({ scene: s.ask.scene, kind: s.ask.kind, tapped: v, wrong: !!w, found: ok }); if (!ok) rep.errors.push(`ask ${s.ask.scene}: nothing to tap for "${v}"`);
        if (w && ok) { wrongIn = s.ask.scene; wrongAt = Date.now(); } }
      await sleep(800); await shot('after-' + s.ask.scene);
    }
    await sleep(300);
  }
  rep.seconds = Math.round((Date.now() - t0) / 1000);
  if (!rep.finished) rep.errors.push('the lesson did not reach the end (stuck at ' + lastKey + ')');
  if (CONTROLS && !rep.controls) rep.errors.push('controls: never checked (the lesson has no third step with Sir speaking)');
  // contact sheets, 12 screens each
  const files = fs.readdirSync(out).filter(f => /^\d+_.*\.png$/.test(f)).sort();
  for (let i = 0, k = 0; i < files.length; i += 12, k++) { const part = files.slice(i, i + 12);
    const html = `<body style="margin:0;background:#888;display:grid;grid-template-columns:repeat(6,300px);gap:6px;padding:6px;font:11px sans-serif;width:max-content">` + part.map(f => `<div><img src="${f}" style="width:300px;display:block"><div style="background:#000;color:#fff;padding:1px 3px;overflow:hidden;white-space:nowrap">${f}</div></div>`).join('') + '</body>';
    fs.writeFileSync(path.join(out, '_s.html'), html); const q = await b.newPage(); await q.setViewport({ width: 6 * 306 + 6, height: 600 }); await q.goto('file://' + path.join(out, '_s.html'), { waitUntil: 'load' }); await q.screenshot({ path: path.join(out, 'sheet' + k + '.png'), fullPage: true }); await q.close(); }
  fs.rmSync(path.join(out, '_s.html'), { force: true });
  // Figures whose drawing runs past their own edge (a wrong crop cuts a molecule's ring or a label in half). A warning, not a
  // failure: a scene's sky or road may run off the edge on purpose. Pictures that hold a photo or crop on purpose are skipped.
  rep.figcut = await p.evaluate(figs => { const out = [], box = document.createElement('div'); box.style.cssText = 'position:absolute;left:-9999px;top:0;width:400px'; document.body.appendChild(box);
    for (const [name, svg] of Object.entries(figs || {})) { if (/<image|overflow:\s*hidden/.test(svg)) continue; box.innerHTML = svg; const el = box.querySelector('svg'); if (!el || !el.viewBox || !el.viewBox.baseVal) continue;
      for (const g of el.querySelectorAll('[data-p]')) { g.style.display = 'inline'; g.style.opacity = 1; g.style.visibility = 'visible'; }
      let b; try { b = el.getBBox(); } catch (e) { continue; } const v = el.viewBox.baseVal, tol = Math.max(4, 0.03 * Math.min(v.width, v.height)), side = [];
      if (b.y + b.height > v.y + v.height + tol) side.push(Math.round(b.y + b.height - v.y - v.height) + ' below'); if (b.y < v.y - tol) side.push(Math.round(v.y - b.y) + ' above');
      if (b.x + b.width > v.x + v.width + tol) side.push(Math.round(b.x + b.width - v.x - v.width) + ' to the right'); if (b.x < v.x - tol) side.push(Math.round(v.x - b.x) + ' to the left');
      if (side.length) out.push(`${name}: the drawing runs ${side.join(', ')} of its edge (viewBox ${v.width}×${v.height})`); }
    box.remove(); return out; }, L.figures).catch(() => []);
  rep.screens = files.length; rep.sheets = Math.ceil(files.length / 12);
  fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(rep, null, 1));
  const good = rep.finished && !rep.errors.length && !rep.overflow.length && !rep.hidden.length && !rep.sizeChanges.length;
  console.log(`${good ? 'PASS' : 'FAIL'} ${L.id} ${tag}: finished=${rep.finished} asks=${rep.asks.length} errors=${rep.errors.length} overflow=${rep.overflow.length} hidden=${rep.hidden.length} sizeChanges=${rep.sizeChanges.length} screens=${rep.screens} (${rep.seconds}s) → ${path.join(out, 'report.json')}`);
  for (const e of rep.errors.slice(0, 6)) console.log('  error:', e.slice(0, 300)); for (const o of rep.overflow.slice(0, 6)) console.log('  too wide:', o); for (const o of rep.hidden) console.log('  cut off at the bottom / under the subtitles:', o); for (const o of rep.sizeChanges) console.log('  figure changed size:', o); for (const o of rep.figcut || []) console.log('  figure may be cut off (look at it):', o); for (const o of rep.tapWarnings) console.log('  small tap area:', o); if (rep.controls) console.log('  controls:', JSON.stringify(rep.controls));
  await b.close(); process.exit(good ? 0 : 1);
})().catch(e => { console.error('test failed to run:', e.message); process.exit(2); });
