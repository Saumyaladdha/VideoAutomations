#!/usr/bin/env node
/* Step 8 · test, part 2: the copy check. Plays "I solved it → Check your copy" in a built lesson, in headless Chrome, and checks how it marks.
   usage: node pipeline/steps/step08_test/copycheck.js <lesson id or folder> [--size 360x640] [--rate 4]
   Added after the teachers' second review (22 December 2026, pipeline/rules/teacher-review.md R13): MCQs got half marks, an OR part could
   not be checked, and a formula written halfway earned half. test.js plays the guided lesson only, so none of this was ever tested.
   For the main run and for each OR alternative (the student says which one they wrote), three passes:
     all right   every line "Yes": the score must be the question's full marks;
     none        every line "Not written": the score must be 0, and the "this line carries marks" card must come and go;
     half        "half" wherever it is offered, else "Yes": the score must be the full marks less half of each line that offers it.
   On every line: an MCQ or assertion–reason answer offers exactly two choices and no half; no choice reads "Half / wrong"; a half is
   offered only where the line names what earns it; the line's short label shows its maths (no raw \vec, {, }, no "…" put in by code);
   the step marks add up to the question's marks; nothing on the card is cut off or runs outside the screen.
   Output: lessons/<subject>/<id>/test/copy-check/NN_*.png and report.json (the same keys as test.js, so the review page's gate reads it).
   Exit code 0 = finished with no errors. */
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', 'node_modules', 'puppeteer-core'));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async () => {
  const arg = args.find(a => !a.startsWith('--') && a !== opt('size') && a !== opt('rate'));
  const dir = fs.existsSync(arg || '') ? path.resolve(arg) : (a => { const R = path.join(__dirname, '..', '..', '..', 'lessons'); for (const s of fs.readdirSync(R)) { const d = path.join(R, s, a); if (fs.existsSync(path.join(d, 'lesson.json'))) return d; } return null; })(arg);
  if (!dir) { console.error('no such lesson: ' + arg); process.exit(2); }
  const L = JSON.parse(fs.readFileSync(path.join(dir, 'lesson.json'), 'utf8'));
  const [W, H] = opt('size', '360x640').split('x').map(Number), RATE = +opt('rate', 4);
  const out = path.join(dir, 'test', 'copy-check'); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const rep = { lesson: L.id, size: `${W}x${H}`, kind: 'copy-check', finished: false, errors: [], overflow: [], hidden: [], sizeChanges: [], figure: [], runs: [], seconds: 0 };
  const fail = m => { if (!rep.errors.includes(m)) rep.errors.push(m); };
  const t0 = Date.now();
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
  let n = 0;
  try {
    const p = await b.newPage(); await p.setViewport({ width: W, height: H, deviceScaleFactor: 2 });
    p.on('pageerror', e => fail('pageerror: ' + e.message));
    const shot = async t => p.screenshot({ path: path.join(out, String(n++).padStart(2, '0') + '_' + t.replace(/[^a-z0-9]+/gi, '-').slice(0, 40) + '.png') });
    const tap = v => p.evaluate(v => { const el = [...document.querySelectorAll('[data-act="a"],[data-act="next"]')].find(e => (e.getAttribute('data-v') || e.getAttribute('data-act')) === v && !e.disabled && e.offsetParent); if (el) el.dispatchEvent(new MouseEvent('click', { bubbles: true })); return !!el; }, v);
    const state = () => p.evaluate(() => ({ mode: MODE, step: STEP, marks: P.marks, total: Q && Q.marks, n: Q && Q.MS ? Q.MS.length : 0,
      opts: [...document.querySelectorAll('[data-act="a"]')].filter(e => e.offsetParent && !e.closest('.bin')).map(e => ({ v: e.getAttribute('data-v'), t: e.innerText.replace(/\s+/g, ' ').trim() })),
      next: !![...document.querySelectorAll('[data-act="next"]')].find(e => e.offsetParent) }));
    const info = await (async () => { await p.goto('file://' + path.join(dir, 'index.html') + '#' + L.id, { waitUntil: 'load' }); await sleep(1200);
      await p.screenshot({ path: path.join(out, 'question.png') });   // the question screen: the whole case, the hook, the parts menu with its OR choices (the final check looks at it)
      return p.evaluate(() => ({ marks: +String(Q.marks).replace('½', '.5') || 0, or: (Q.orPairs || []).map(([a, b]) => [a.key, b.key, a.label, b.label]), noCheck: !!Q.noCheck })); })();
    if (info.noCheck) { rep.finished = true; rep.note = 'this lesson has no marked lines: no copy check'; }
    else {
      const MV = m => { m = String(m).trim(); const t = { '½': .5, '1½': 1.5, '2½': 2.5, '3½': 3.5 }; return t[m] != null ? t[m] : +m || 0; };
      const total = MV(L.marks);
      // every combination of OR choices: the main run, then each alternative on its own (two ORs in one question are rare; each is tried)
      const choices = [[]].concat(info.or.map(([, k]) => [k]));
      for (const ch of choices) for (const pass of ['all', 'none', 'half']) {
        const tag = (ch.length ? ch.join('+') : 'main') + ' · ' + pass, run = { run: tag, steps: 0, expect: null, got: null };
        await p.goto('about:blank'); await p.goto('file://' + path.join(dir, 'index.html') + '#' + L.id + '@check', { waitUntil: 'load' });   // a real reload: a new hash alone keeps the last run's state
        await p.evaluate(r => { RATE = r; try { AUD.playbackRate = r; } catch (e) {} }, RATE);
        let expect = 0, seenStep = -1, guard = Date.now(), orDone = 0;
        // the OR question first, if the lesson has one
        for (const [a, bb] of info.or) {
          for (;;) { const s = await state(); const vs = s.opts.map(o => o.v);
            if (vs.includes(a) && vs.includes(bb)) { await sleep(900); if (vs.length !== 2) fail(`OR question offers ${vs.length} choices`); if (ch.length === 0 && pass === 'all' && !orDone++) await shot('or-question'); await tap(ch.includes(bb) ? bb : a); break; }
            if (s.mode === 'check' && s.opts.some(o => o.v === 'full')) { fail(`the copy check never asked which OR alternative was written (${a} or ${bb})`); break; }
            if (Date.now() - guard > 20000) { fail('timed out waiting for the OR question'); break; } await sleep(150); }
        }
        const steps = await p.evaluate(() => (Q.MS || []).map(s => ({ m: s.m, kind: s.kind, half: s.half ? s.half.v : 0, short: s.short, plain: (d => { d.innerHTML = s.short; return d.textContent; })(document.createElement('div')) })));
        const sum = steps.reduce((a, s) => a + s.m, 0);
        if (Math.abs(sum - total) > 1e-9) fail(`${tag}: the lines checked add up to ${sum}, the question has ${total} marks`);
        for (const [i, s] of steps.entries()) {
          if (/\\[a-z]+|[{}]/.test(s.plain)) fail(`line ${i + 1}: its label shows raw markup ("${s.plain.slice(0, 40)}")`);
          if (/^\W*$/.test(s.plain) || /(^|\s)…/.test(s.plain) || /\.\.\.\.?/.test(s.plain)) fail(`line ${i + 1}: its label is unreadable ("${s.plain.slice(0, 40)}")`);
          if (s.kind === 'mcq' && s.half) fail(`line ${i + 1}: an MCQ answer offers a half`);
        }
        for (;;) {
          if (Date.now() - guard > 90000) { fail(`${tag}: timed out at step ${seenStep + 1}`); break; }
          const s = await state();
          if (s.mode === 'end') { run.got = s.marks; break; }
          if (s.mode !== 'check') { await sleep(150); continue; }
          if (s.next && !s.opts.length) { await tap('next'); await sleep(200); continue; }
          const vs = s.opts.map(o => o.v);
          if (!vs.includes('full') || s.step === seenStep) { await sleep(150); continue; }
          seenStep = s.step; run.steps++; const st = steps[s.step] || {};
          await sleep(900);                                                   // the card rises first: measure it where it stops
          s.opts = (await state()).opts;
          for (const o of s.opts) if (/half\s*\/\s*wrong/i.test(o.t)) fail(`line ${s.step + 1}: a choice reads "${o.t}"`);
          if (st.kind === 'mcq' && (vs.length !== 2 || vs.includes('half'))) fail(`line ${s.step + 1} (an MCQ answer): offers ${vs.join(', ')}, must be right or wrong only`);
          if (vs.includes('half') && !st.half) fail(`line ${s.step + 1}: offers a half that the line does not name`);
          const lay = await p.evaluate(() => { const bad = [];
            for (const e of document.querySelectorAll('.opt, .model, .msl')) { if (!e.offsetParent || e.closest('.bin')) continue; const r = e.getBoundingClientRect();
              if (r.left < -1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1) bad.push(`${e.className.split(' ')[0]} "${e.innerText.trim().slice(0, 30)}" runs outside the screen`);
              const tx = e.querySelector('.tx') || e; if (tx.scrollWidth > tx.clientWidth + 2) bad.push(`${e.className.split(' ')[0]} "${e.innerText.trim().slice(0, 30)}" is cut off`);
              if (e.classList.contains('opt')) for (const fy of [0.2, 0.8]) { const x = r.left + r.width / 2, y = r.top + fy * r.height, top = y < innerHeight ? document.elementFromPoint(x, y) : null;
                if (!top || !e.contains(top)) { bad.push(`choice "${e.innerText.trim().slice(0, 30)}" is hidden (at ${Math.round(fy * 100)}% of its height: ${top ? (top.className && top.className.baseVal == null ? top.className : top.tagName) : 'off the screen'})`); break; } } }
            return bad; });
          for (const x of lay) if (!rep.overflow.includes(`line: ${x}`)) rep.overflow.push(`line: ${x}`);
          if (ch.length === 0 && pass === 'all') await shot(`line-${s.step + 1}-${st.kind || 'line'}`);
          if (ch.length && pass === 'all') await shot(`${ch.join('+')}-line-${s.step + 1}`);
          const pick = pass === 'all' ? 'full' : pass === 'none' ? 'no' : (vs.includes('half') ? 'half' : 'full');
          expect += pick === 'full' ? st.m : pick === 'half' ? st.half : 0;
          await tap(pick); await sleep(250);
        }
        run.expect = expect;
        if (run.got == null) fail(`${tag}: never reached the end`);
        else if (Math.abs(run.got - expect) > 1e-9) fail(`${tag}: scored ${run.got}, expected ${expect}`);
        if (pass === 'all' && run.got != null && Math.abs(run.got - total) > 1e-9) fail(`${tag}: every line written, but the score is ${run.got} of ${total}`);
        if (run.steps !== steps.length) fail(`${tag}: ${run.steps} lines were asked, the check has ${steps.length}`);
        if (pass === 'all' || pass === 'none') await shot(`${(ch.length ? ch.join('+') : 'main')}-${pass}-end`);
        rep.runs.push(run);
      }
      rep.finished = !rep.errors.some(e => /timed out|never reached/.test(e));
    }
  } catch (e) { fail('test crashed: ' + (e && e.message || e)); }
  rep.seconds = Math.round((Date.now() - t0) / 1000);
  fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(rep, null, 1));
  await b.close();
  const bad = rep.errors.length + rep.overflow.length;
  console.log(`${bad ? 'FAIL' : 'PASS'} ${L.id} copy check: ${rep.runs.length} runs, ${rep.errors.length} errors, ${rep.overflow.length} overflow · ${rep.seconds} s`);
  for (const e of rep.errors.concat(rep.overflow)) console.log('  ' + e);
  process.exit(bad || !rep.finished ? 1 : 0);
})();
