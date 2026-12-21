#!/usr/bin/env node
/* Plays the "I solved it" answer check of a built lesson and reports, for every line Sir says there, whether it played as
   a voice clip ("a") or as text only ("t"). usage: node pipeline/tools/check_paths.js <lesson folder> */
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', 'node_modules', 'puppeteer-core'));
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async () => {
  const dir = path.resolve(process.argv[2]);
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
  const p = await b.newPage(); await p.setViewport({ width: 390, height: 844 }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.join(dir, 'index.html'), { waitUntil: 'load' });
  const seen = {}; const note = async () => { const r = await p.evaluate(() => typeof LINE !== 'undefined' && LINE && typeof LINE.src === 'string' ? [LINE.src, LINE.mode] : null); if (r) seen[r[0]] = r[1]; };
  const tap = async sel => p.evaluate(s => { const e = document.querySelector(s); if (e && !e.disabled) { e.click(); return true; } return false; }, sel);
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  let ok = false; for (let i = 0; i < 40 && !ok; i++) { ok = await tap('[data-act="a"][data-v="solved"]'); await sleep(250); }
  if (!ok) { console.log('no "I solved it" button found'); await b.close(); process.exit(2); }
  const order = ['no', 'half', 'full']; let k = 0, done = false;
  for (let i = 0; i < 400 && !done; i++) { await note();
    if (await tap('.card [data-act="a"][data-v="' + order[k % 3] + '"]')) { k++; await sleep(300); await note(); }
    done = await p.evaluate(() => typeof MODE !== 'undefined' && MODE === 'end'); await sleep(200); }
  for (let i = 0; i < 12; i++) { await note(); await sleep(250); }
  await b.close();
  const txt = Object.keys(seen).filter(x => seen[x] !== 'a');
  console.log(path.basename(dir) + ': answered ' + k + ' lines · spoken: ' + Object.keys(seen).map(x => x + ':' + seen[x]).join(' ') + (errs.length ? ' · page errors: ' + errs.join(' | ') : ''));
  console.log(done && !txt.length && !errs.length ? 'PASS: every line of the answer check has voice' : 'FIX: ' + (done ? '' : 'the check did not reach its end; ') + (txt.length ? 'text only: ' + txt.join(', ') : ''));
  process.exit(done && !txt.length && !errs.length ? 0 : 1);
})();
