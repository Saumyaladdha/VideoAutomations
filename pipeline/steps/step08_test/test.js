#!/usr/bin/env node
/* Step 8 · test. Plays a built lesson by itself in headless Chrome, answers every ask, and reports problems.
   usage: node pipeline/steps/step08_test/test.js <lesson id or folder> [--size 390x844] [--wrong] [--rate 3] [--from N] [--controls] [--out DIR]
   --wrong     answer each ask wrongly once before the right answer (this exercises every wrong-answer line)
   --out DIR   write the screenshots and report.json to DIR, not to the lesson's own test/<size> folder (a second look that leaves the lesson's results alone)
   --controls  also press the player's controls part-way (pause, hear again, skip, previous step, the list of steps); always on for tests/all-asks
   Checks from the teachers' review (pipeline/rules/teacher-review.md):
     C1  after a wrong answer the bubble is never the green "Correct!", and nothing is marked right before the student taps it
     C4  every spot a pick ask lets the student tap is marked and at least 44 px (48 wanted) on a phone; the tick and cross of "mark a copy" too
     C9  the controls work, and the lesson still reaches its end after going back a step
     C13 figure: nothing covered. In every figure on the board, on every screen: a label covered by another part of the figure (a stamp
         drawn over numbers), two labels on top of each other, a label running outside the figure. Any of them fails the run (rep.figure).
         A label painted over completely by a solid shape cannot be seen, so it is only noted (rep.figureNotes)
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
  const arg = args.find(a => !a.startsWith('--') && a !== opt('size') && a !== opt('rate') && a !== opt('from') && a !== opt('out'));
  const dir = fs.existsSync(arg) ? path.resolve(arg) : (a => { const R = path.join(__dirname, '..', '..', '..', 'lessons'); for (const s of fs.readdirSync(R)) { const d = path.join(R, s, a); if (fs.existsSync(path.join(d, 'lesson.json'))) return d; } return path.join(R, a); })(arg);   // lessons/<subject>/<id>
  const L = JSON.parse(fs.readFileSync(path.join(dir, 'lesson.json'), 'utf8'));
  const [W, H] = opt('size', '390x844').split('x').map(Number), RATE = +opt('rate', 3), WRONG = flag('wrong'), FROM = opt('from', '0');
  const tag = `${W}x${H}${WRONG ? '-wrong' : ''}`, out = opt('out') ? path.resolve(opt('out')) : path.join(dir, 'test', tag); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  await takeSlot();
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
  const p = await b.newPage(); await p.setViewport({ width: W, height: H, deviceScaleFactor: 2 });
  const CONTROLS = flag('controls') || (L.id === 'test-all-asks' && !WRONG && FROM === '0');
  const rep = { lesson: L.id, size: `${W}x${H}`, wrongFirst: WRONG, finished: false, errors: [], overflow: [], hidden: [], sizeChanges: [], figure: [], figureNotes: [], asks: [], seconds: 0, taps: [], tapWarnings: [], controls: null };
  const fail = m => { if (!rep.errors.includes(m)) rep.errors.push(m); };
  /* C1: a wrong answer is waiting to be put right in this scene (wrongAt = when it was given); final = the kinds whose whole result is then "not right" (a far guess, a round with a miss) */
  let wrongIn = '', wrongAt = 0, wrongFinal = {};
  /* C4: the size of what the student has to tap, measured once for each ask as it opens */
  const measured = {};
  const measure = async a => { if (measured[a.scene]) return; measured[a.scene] = 1;
    const m = await p.evaluate(async () => { const box = el => { const r = el.getBoundingClientRect(); return { w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }, out = { pick: [], nomark: [], cpb: [], seg: [] };
      if (document.querySelector('.bin [data-pick].pick[data-act]')) await new Promise(r => setTimeout(r, 700));   // the card rises first: a spot behind it must be seen as covered
      for (const el of document.querySelectorAll('.bin [data-pick].pick[data-act]')) { const v = el.getAttribute('data-pick'), g = [...document.querySelectorAll('.bin .pkm')].find(x => x.getAttribute('data-pk') === v), h = g && g.querySelector('.pkh');
        if (!g || !h || !g.querySelector('.pkr')) out.nomark.push(v);
        else { const r = h.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, top = cx >= 0 && cy >= 0 && cx <= innerWidth && cy <= innerHeight ? document.elementFromPoint(cx, cy) : null;
          out.pick.push(Object.assign({ v, seen: !!top && !top.closest('.card') && !!top.closest('.bin') }, box(h))); } }
      for (const el of document.querySelectorAll('.bin .cpy.live .cpb')) out.cpb.push(box(el));
      /* a catch ask (tap words of the question): each phrase must be in view, not covered, and comfortable to tap (44 px with the near-miss margin), or be on the card as a chip */
      const segs = [...document.querySelectorAll('.bin .seg[data-act]')];
      if (segs.length) { await new Promise(r => setTimeout(r, 1100));                       // the card rises and the board glides the phrases into view
        const SL = 13, bd = document.querySelector('.board').getBoundingClientRect(), cd = document.querySelector('.card:not([hidden])'), cr = cd ? cd.getBoundingClientRect() : null, bot = Math.min(bd.bottom, cr ? cr.top : 1e9);
        const R = segs.map(el => [...el.getClientRects()].filter(r => r.width && r.height));
        segs.forEach((el, i) => { const rs = R[i], v = el.getAttribute('data-v'), t = Math.min(...rs.map(r => r.top)), b = Math.max(...rs.map(r => r.bottom)); let up = SL, dn = SL;
          R.forEach((os, j) => { if (j !== i) os.forEach(o => rs.forEach(r => { if (o.right < r.left - SL || o.left > r.right + SL) return; if (o.bottom <= r.top + 2) up = Math.min(up, Math.max(0, (r.top - o.bottom) / 2)); else if (o.top >= r.bottom - 2) dn = Math.min(dn, Math.max(0, (o.top - r.bottom) / 2)); else up = dn = 0; })); });
          const seen = rs.length > 0 && rs.every(r => r.top >= bd.top - 1 && r.bottom <= bot + 1), top = rs.length ? document.elementFromPoint(rs[0].left + Math.min(rs[0].width / 2, 12), rs[0].top + rs[0].height / 2) : null;
          const chip = cd && [...cd.querySelectorAll('[data-chip]')].find(x => x.getAttribute('data-v') === v), ch = chip ? chip.getBoundingClientRect() : null, cs = getComputedStyle(el);
          out.seg.push({ v, w: Math.round(rs.reduce((n, r) => n + r.width, 0)), h: Math.round((b - t) * 10) / 10, hit: Math.round(b - t + up + dn), seen, free: !!top && (top === el || el.contains(top)), chip: ch ? Math.round(ch.height) : 0, chipSeen: !!ch && (d => ch.top >= d.top - 1 && ch.bottom <= d.bottom + 1)((chip.closest('.db') || cd).getBoundingClientRect()),
            button: cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && parseFloat(cs.borderTopWidth) >= 1 && cs.borderTopStyle === 'solid' }); });
        out.note = cd ? (cd.querySelector('.ctn') || {}).textContent || '' : ''; out.legend = !!(cd && cd.querySelector('.ctn .ctk')); }
      return out; }).catch(() => null);
    if (!m) return; const phone = W <= 430;
    for (const v of m.nomark) fail(`ask ${a.scene} (pick): the spot "${v}" has no marker on the figure, so a student cannot see where to tap`);
    for (const t of m.pick) { rep.taps.push({ scene: a.scene, kind: 'pick', v: t.v, w: t.w, h: t.h }); const d = Math.min(t.w, t.h);
      if (!t.seen) fail(`ask ${a.scene} (pick): the spot "${t.v}" is off the screen or behind the card while the ask is open, so it cannot be tapped`);
      if (phone && d < 44) fail(`ask ${a.scene} (pick): the tap area of "${t.v}" is ${t.w}×${t.h} px, under 44 px (its neighbour is too close: move the spots apart in the figure)`);
      else if (phone && d < 48) rep.tapWarnings.push(`ask ${a.scene} (pick): the tap area of "${t.v}" is ${t.w}×${t.h} px, under the 48 px wanted`); }
    for (const t of m.cpb) { rep.taps.push({ scene: a.scene, kind: 'examine', w: t.w, h: t.h }); if (Math.min(t.w, t.h) < 44) fail(`ask ${a.scene} (examine): a tick or cross button is ${t.w}×${t.h} px, under 44 px`); }
    if (a.kind === 'examine' && !m.cpb.length) fail(`ask ${a.scene} (examine): the copy shows no tick and cross buttons`);
    for (const t of m.seg) { rep.taps.push({ scene: a.scene, kind: 'catch', v: t.v, w: t.w, h: t.h, hit: t.hit, chip: t.chip });
      if (!t.button) fail(`ask ${a.scene} (catch): the phrase "${t.v}" does not look like a button (no fill or border), so a student cannot see that it can be tapped`);
      if (!(t.seen && t.free) && !(t.chip && t.chipSeen)) fail(`ask ${a.scene} (catch): the phrase "${t.v}" is ${t.seen ? 'covered by something' : 'not on screen above the card'} and the card has no chip for it`);
      if (t.hit < 44 && !(t.chip >= 44 && t.chipSeen)) fail(`ask ${a.scene} (catch): the phrase "${t.v}" has a tap area only ${t.hit} px tall (another phrase is on the next line) and no chip of 44 px on the card`); }
    if (m.seg.length && (!m.legend || !new RegExp('\\b' + m.seg.length + '\\b').test(m.note))) fail(`ask ${a.scene} (catch): the card does not say what to tap and how many phrases there are ("${(m.note || '').slice(0, 60)}")`);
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
  /* C13 figure: nothing covered (rules/figure-guide.md). Runs in the page on every sample. For each figure on the board it looks at every
     visible <text>: (a) covered: at 2 of 3 points on its letters the topmost painted thing is another part of the same figure (not the
     text itself, not a see-through tap area, not the player's own card or bars: a point under those is left out); (b) two labels whose boxes
     overlap by more than a quarter of the smaller one; (c) a label running more than 2 px outside the figure. Returns [{key, fig, text, why}]. */
  const figCheck = () => p.evaluate(() => { const out = [], seen = new Set();
    try {
      const st = document.createElement('style'); st.textContent = '.bin [data-figname] svg *{pointer-events:visiblePainted!important}'; document.head.appendChild(st);   // a part drawn with pointer-events:none still covers what is under it
      try {
        const num = v => { const m = /rgba?\(([^)]+)\)/.exec(v || ''); if (!m) return v && v !== 'none' ? 1 : 0; const q = m[1].split(/[,\s/]+/).filter(Boolean); return q.length > 3 ? parseFloat(q[3]) : 1; };
        const eff = (el, root) => { let o = 1; for (let e = el; e && e !== root.parentNode; e = e.parentNode) { if (e.nodeType !== 1) break; o *= parseFloat(getComputedStyle(e).opacity || 1); } return o; };
        const label = el => { const g = el.closest('[data-p]'), t = el.closest('text'); return (t ? 'the label "' + (t.textContent || '').trim().slice(0, 24) + '"' : 'a ' + el.tagName.toLowerCase()) + (g ? ' of the part "' + g.getAttribute('data-p') + '"' : ''); };
        const ACCENT = /^[\^ˆ→⃗¯‾~˙·′″°\-–−_|]+$/;
        for (const svg of document.querySelectorAll('.bin [data-figname] svg')) {
          if (svg.parentNode.closest && svg.parentNode.closest('svg')) continue;                      // an inner <svg>: its outer one is checked
          const box = svg.closest('[data-figname]'), fig = box.dataset.figname, sr = svg.getBoundingClientRect(); if (sr.width < 20 || sr.height < 20 || sr.bottom < 0 || sr.top > innerHeight) continue;
          if (svg.getAnimations && svg.getAnimations().length) continue;                              // gliding to its new size
          const rich = !!svg.querySelector('image, foreignObject'), T = [];
          for (const t of svg.querySelectorAll('text')) { const txt = (t.textContent || '').trim(); if (!txt || t.closest('defs, symbol, clipPath, mask, pattern')) continue;
            const cs = getComputedStyle(t); if (cs.visibility !== 'visible' || cs.display === 'none') continue; const r = t.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
            if (eff(t, svg) <= 0.2 || num(cs.fill) * parseFloat(cs.fillOpacity || 1) <= 0.2) continue;
            const m = t.getScreenCTM(), rot = m ? Math.abs(m.b) > 0.05 * Math.abs(m.a) : false;
            /* points on its letters: three letters along it, at three heights (so one thin line across it never counts as cover) */
            const pts = []; let tight = null;
            try { const n = t.getNumberOfChars(), idx = []; for (let i = 0; i < n; i++) if (/\S/.test(t.textContent[i] || 'x')) idx.push(i);
              const pick = idx.length >= 3 ? [idx[Math.floor(idx.length * 0.15)], idx[Math.floor(idx.length * 0.5)], idx[Math.min(idx.length - 1, Math.floor(idx.length * 0.85))]] : idx.length === 2 ? [idx[0], idx[1], idx[0]] : [idx[0] || 0, idx[0] || 0, idx[0] || 0];
              const fx = idx.length >= 3 ? [0.5, 0.5, 0.5] : idx.length === 2 ? [0.5, 0.5, 0.25] : [0.3, 0.5, 0.7], fy = [0.42, 0.56, 0.68];
              pick.forEach((ci, k) => { const e = t.getExtentOfChar(ci), q = new DOMPoint(e.x + e.width * fx[k], e.y + e.height * fy[k]).matrixTransform(m); pts.push([q.x, q.y]); });
              let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const ci of [idx[0] || 0, idx[idx.length - 1] || 0]) { const e = t.getExtentOfChar(ci); for (const [cx, cy] of [[e.x, e.y + e.height * 0.2], [e.x + e.width, e.y + e.height * 0.2], [e.x, e.y + e.height * 0.85], [e.x + e.width, e.y + e.height * 0.85]]) { const q = new DOMPoint(cx, cy).matrixTransform(m); x0 = Math.min(x0, q.x); y0 = Math.min(y0, q.y); x1 = Math.max(x1, q.x); y1 = Math.max(y1, q.y); } }
              if (!t.querySelector('tspan[x], tspan[y], tspan[dy]')) tight = { left: x0, top: y0, right: x1, bottom: y1 };
            } catch (e) { pts.length = 0; }
            if (!pts.length) pts.push([r.left + r.width * 0.25, r.top + r.height * 0.45], [r.left + r.width * 0.5, r.top + r.height * 0.55], [r.left + r.width * 0.75, r.top + r.height * 0.6]);
            T.push({ t, txt, r, rot, pts, tight: tight || r });
          }
          const add = (it, why) => { const key = fig + '|' + it.txt; if (seen.has(key)) return; seen.add(key); out.push({ key, fig, text: it.txt.slice(0, 40), why }); };
          const coverOf = it => { let cov = 0, solid = 0, known = 0, by2 = null;
              for (const [x, y] of it.pts) { if (x < 1 || y < 1 || x > innerWidth - 1 || y > innerHeight - 1 || x < sr.left || x > sr.right || y < sr.top || y > sr.bottom) continue;
                let first = null, opq = false, found = false;                                           // what lies above the label at this point, top first
                for (const el of document.elementsFromPoint(x, y)) {
                  if (it.t.contains(el)) { found = true; break; }
                  if (el === svg || !svg.contains(el)) break;                                           // under the card, a bar, or nothing hit: this point says nothing
                  if (el.closest('.pkm')) continue;                                                     // the player's tap ring
                  const o = eff(el, svg); if (o < 0.35) continue;
                  const cs = getComputedStyle(el), ot = el.closest('text');
                  if (ot) { if (num(cs.fill) * parseFloat(cs.fillOpacity || 1) * o < 0.35 || (ot.textContent || '').trim() === it.txt) continue;   // the same words drawn twice are an outline, not a cover
                    first = first || el; continue; }
                  const fa = /^(image|use)$/i.test(el.tagName) ? o : num(cs.fill) * parseFloat(cs.fillOpacity || 1) * o, sa = (parseFloat(cs.strokeWidth) || 0) > 0 ? num(cs.stroke) * parseFloat(cs.strokeOpacity || 1) * o : 0;
                  if (fa >= 0.35) { first = first || el; if (fa >= 0.95) opq = true; continue; }
                  if (sa >= 0.35 && el.isPointInStroke) { let inS = false; try { inS = el.isPointInStroke(new DOMPoint(x, y).matrixTransform(el.getScreenCTM().inverse())); } catch (e) {} if (inS) first = first || el; }
                }
                if (!found) continue; known++; if (first) { cov++; by2 = by2 || first; if (opq) solid++; }
              }
              /* painted over completely by a solid shape: the label cannot be seen at all, which looks clean; it is a note, not a failure */
              if (known >= 2 && solid === known) return { note: true, why: 'is painted over by ' + label(by2) + ' (it cannot be seen; better to hide its part)' };
              if (cov >= 2 && cov >= known * 0.6) return { why: (solid ? 'is partly covered by ' : 'is covered by ') + label(by2) };
              return null; };
          for (const it of T) it.a = rich ? null : coverOf(it);
          for (const it of T) {
            /* (c) outside the figure */
            const b = it.tight, by = Math.max(sr.left - b.left, b.right - sr.right, sr.top - b.top, b.bottom - sr.bottom);
            if (by > 2 && !it.rot && !(it.a && it.a.note)) { add(it, 'runs ' + Math.round(by) + ' px outside the figure'); continue; }
            /* (a) covered */
            if (it.a) { if (it.a.note) { const key = fig + '|' + it.txt; if (!seen.has(key)) { seen.add(key); out.push({ key, fig, text: it.txt.slice(0, 40), why: it.a.why, note: true }); } } else add(it, it.a.why); continue; }
            /* (b) on top of another label */
            if (it.rot || ACCENT.test(it.txt)) continue;
            for (const ot of T) { if (ot === it || ot.rot || (ot.a && ot.a.note) || ACCENT.test(ot.txt) || ot.t.contains(it.t) || it.t.contains(ot.t)) continue; const a = it.tight, c = ot.tight;
              const w = Math.min(a.right, c.right) - Math.max(a.left, c.left), h = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top); if (w <= 0 || h <= 0) continue;
              const A = (a.right - a.left) * (a.bottom - a.top), C = (c.right - c.left) * (c.bottom - c.top), sm = Math.min(A, C); if (sm <= 0) continue;
              if (ot.txt === it.txt && w * h > 0.8 * Math.max(A, C)) continue;                           // the same words drawn twice
              if (w * h > 0.25 * sm) { add(A <= C ? it : ot, 'overlaps the label "' + (A <= C ? ot : it).txt.slice(0, 24) + '"'); break; } }
          }
        }
      } finally { st.remove(); }
    } catch (e) {}
    return out; }).catch(() => []);
  let figPrev = new Set();
  while (Date.now() - t0 < 480000) {
    const s = await p.evaluate(() => {
      const board = document.querySelector('.board'), bw = board ? board.clientWidth : 0;
      const over = [...document.querySelectorAll('.bin .hw, .bin .row3, .bin .gvc span, .bin .srow, .bin .qcd, .bin .tb, .bin .tb table, .bin .pt')].filter(e => e.offsetHeight && (getComputedStyle(e).visibility !== 'hidden' || e.classList.contains('erem')) /* an end line still waiting to be written is measured too */ && (e.getBoundingClientRect().right > board.getBoundingClientRect().right - 4 || (e.parentElement && e.classList.contains('hw') && (e.querySelector('.hwt') || e).getBoundingClientRect().width > e.parentElement.clientWidth + 2))   /* the text, not the pen that ends past it */).map(e => e.textContent.trim().slice(0, 40))
        .concat([...document.querySelectorAll('.bin .row3 span, .bin .row3 b')].filter(e => e.offsetHeight && getComputedStyle(e).visibility !== 'hidden' && e.scrollWidth > e.clientWidth + 1).map(e => 'row text cut off: ' + e.textContent.trim().slice(0, 40)));   // a row keeps its text on one line and hides the rest: that is a cut-off line too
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
    // C13: a finding that is there on two samples in a row (so not a part still fading or sliding in)
    { const fc = await figCheck(), now = new Set(fc.map(x => x.key));
      let fresh = '';
      for (const x of fc) { const to = x.note ? rep.figureNotes : rep.figure; if (figPrev.has(x.key) && !rep.figure.some(y => y.key === x.key) && !to.some(y => y.key === x.key)) { to.push({ key: x.key, fig: x.fig, text: x.text, why: x.why, at: `${s.stage}-${s.step}-${s.line || 'ask'}` }); if (!x.note) fresh = x.fig; } }
      rep.figureNotes = rep.figureNotes.filter(y => !rep.figure.some(z => z.key === y.key));    // a label first painted over and later only half covered is a failure
      if (fresh) await shot('figure-' + fresh);                                                  // one picture for everything found on this screen
      figPrev = now; }
    if (s.fig && s.fig !== '0x0' && s.figName) { const k = s.figName; if (figs[k] && figs[k] !== s.fig && !rep.sizeChanges.some(x => x.startsWith(k + ':'))) rep.sizeChanges.push(k + ': ' + figs[k] + ' → ' + s.fig); figs[k] = figs[k] || s.fig; }
    if (key !== lastKey) { lastKey = key; if (Date.now() - lastShot > 900) await shot(`${s.stage}-${s.step}-${s.line || 'ask'}`); }
    else if (Date.now() - lastShot > 3200) await shot(`${s.stage}-${s.step}-${s.line || 'ask'}`);
    if (s.mode === 'end') { await sleep(3500); await shot('end'); await sleep(5000); await shot('end-answer');   /* the second shot is after Sir's last word: the board has glided back to the top of the model answer */
      rep.finished = true; rep.xp = s.xp; break; }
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
  const good = rep.finished && !rep.errors.length && !rep.overflow.length && !rep.hidden.length && !rep.sizeChanges.length && !rep.figure.length;
  console.log(`${good ? 'PASS' : 'FAIL'} ${L.id} ${tag}: finished=${rep.finished} asks=${rep.asks.length} errors=${rep.errors.length} overflow=${rep.overflow.length} hidden=${rep.hidden.length} sizeChanges=${rep.sizeChanges.length} figure=${rep.figure.length} screens=${rep.screens} (${rep.seconds}s) → ${path.join(out, 'report.json')}`);
  for (const e of rep.errors.slice(0, 6)) console.log('  error:', e.slice(0, 300)); for (const o of rep.overflow.slice(0, 6)) console.log('  too wide:', o); for (const o of rep.hidden) console.log('  cut off at the bottom / under the subtitles:', o); for (const o of rep.sizeChanges) console.log('  figure changed size:', o); for (const o of rep.figure) console.log(`  figure ${o.fig}: "${o.text}" ${o.why} (seen at ${o.at})`); for (const o of rep.figureNotes) console.log(`  figure ${o.fig}, look at it: "${o.text}" ${o.why} (seen at ${o.at})`); for (const o of rep.figcut || []) console.log('  figure may be cut off (look at it):', o); for (const o of rep.tapWarnings) console.log('  small tap area:', o); if (rep.controls) console.log('  controls:', JSON.stringify(rep.controls));
  await b.close(); process.exit(good ? 0 : 1);
})().catch(e => { console.error('test failed to run:', e.message); process.exit(2); });
