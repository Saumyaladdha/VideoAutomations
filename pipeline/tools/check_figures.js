#!/usr/bin/env node
/* Finds figures whose drawing runs past their own edge (a wrong crop cuts a ring or a label in half).
   usage: node pipeline/tools/check_figures.js [lesson id or folder …]     (no argument: every lesson)
   The same check runs inside test.js, as a warning. Pictures that hold a photo, or crop on purpose (overflow:hidden), are skipped. */
const path = require('path'), fs = require('fs'), ROOT = path.join(__dirname, '..', '..');
const puppeteer = require(path.join(__dirname, '..', 'node_modules', 'puppeteer-core'));
const find = a => { if (fs.existsSync(path.join(a, 'lesson.json'))) return path.resolve(a); for (const s of fs.readdirSync(path.join(ROOT, 'lessons'))) { const d = path.join(ROOT, 'lessons', s, a); if (fs.existsSync(path.join(d, 'lesson.json'))) return d; } return null; };
(async () => {
  let dirs = process.argv.slice(2).map(find).filter(Boolean);
  if (!process.argv[2]) for (const s of fs.readdirSync(path.join(ROOT, 'lessons'))) { const sd = path.join(ROOT, 'lessons', s); if (fs.statSync(sd).isDirectory()) for (const l of fs.readdirSync(sd)) if (fs.existsSync(path.join(sd, l, 'lesson.json'))) dirs.push(path.join(sd, l)); }
  const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' }), p = await b.newPage(); let n = 0;
  for (const d of dirs) { const L = JSON.parse(fs.readFileSync(path.join(d, 'lesson.json'), 'utf8'));
    const out = await p.evaluate(figs => { const out = [], box = document.createElement('div'); box.style.cssText = 'position:absolute;left:0;top:0;width:400px'; document.body.appendChild(box);
      for (const [name, svg] of Object.entries(figs || {})) { if (/<image|overflow:\s*hidden/.test(svg)) continue; box.innerHTML = svg; const el = box.querySelector('svg'); if (!el || !el.viewBox || !el.viewBox.baseVal) continue;
        let b; try { b = el.getBBox(); } catch (e) { continue; } const v = el.viewBox.baseVal, tol = Math.max(4, 0.03 * Math.min(v.width, v.height)), side = [];
        if (b.y + b.height > v.y + v.height + tol) side.push(Math.round(b.y + b.height - v.y - v.height) + ' below'); if (b.y < v.y - tol) side.push(Math.round(v.y - b.y) + ' above');
        if (b.x + b.width > v.x + v.width + tol) side.push(Math.round(b.x + b.width - v.x - v.width) + ' to the right'); if (b.x < v.x - tol) side.push(Math.round(v.x - b.x) + ' to the left');
        if (side.length) out.push(`${name}: the drawing runs ${side.join(', ')} of its edge (viewBox ${v.width}×${v.height})`); }
      box.remove(); return out; }, L.figures);
    for (const o of out) { console.log(`${path.basename(d)} · ${o}`); n++; } }
  console.log(n ? `${n} figure(s) to look at in ${dirs.length} lessons` : `no figure runs past its edge in ${dirs.length} lessons`); await b.close();
})().catch(e => { console.error('failed:', e.message); process.exit(2); });
