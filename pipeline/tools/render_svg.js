#!/usr/bin/env node
/* Look at a figure before it goes into a lesson: renders an SVG file (or the "figures" of a lesson.json) to a PNG at phone width,
   on the board's background, with the player's figure styles. Every data-p part is shown (add --hide to keep parts hidden as at the start).
   usage: node pipeline/tools/render_svg.js <file.svg | lesson.json:figureName> <out.png> [--width 366] [--hide] */
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', 'node_modules', 'puppeteer-core'));
const a = process.argv.slice(2), wv = a.includes('--width') ? a[a.indexOf('--width') + 1] : null, pos = a.filter(x => !x.startsWith('--') && x !== wv);
const W = a.includes('--width') ? +a[a.indexOf('--width') + 1] : 366;
(async () => {
  if (pos.length < 2) { console.error('usage: node pipeline/tools/render_svg.js <file.svg | lesson.json:figureName> <out.png> [--width 366] [--hide]'); process.exit(1); }
  let svg; const m = /^(.*lesson\.json):(.+)$/.exec(pos[0]);
  svg = m ? JSON.parse(fs.readFileSync(m[1], 'utf8')).figures[m[2]] : fs.readFileSync(pos[0], 'utf8');
  if (!svg) { console.error('no such figure'); process.exit(1); }
  const css = fs.readFileSync(path.join(__dirname, '..', 'player', 'player.css'), 'utf8') + fs.readFileSync(path.join(__dirname, '..', 'player', 'blocks.css'), 'utf8');
  const html = `<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Caveat+Brush&display=swap"><style>${css}
    html,body{margin:0;background:#FBFAF6} .wrap{width:${W}px;padding:10px} ${a.includes('--hide') ? '' : '.h{visibility:visible!important;display:initial!important;opacity:1!important}'}</style>
    <div class="wrap"><div class="bin"><div class="bc"><div class="figw on"><div class="tank" data-fig>${svg}</div></div></div></div></div>`;
  const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage(); await p.setViewport({ width: W + 20, height: 500, deviceScaleFactor: 2 }); await p.setContent(html, { waitUntil: 'networkidle0' });
  if (a.includes('--hide')) await p.evaluate(() => document.querySelectorAll('[data-p]:not([data-on])').forEach(e => e.style.visibility = 'hidden'));
  else await p.evaluate(() => document.querySelectorAll('[data-p]').forEach(e => { e.classList.remove('h'); e.classList.add('on'); e.style.opacity = 1; e.style.visibility = 'visible'; }));
  const el = await p.$('.wrap'); await el.screenshot({ path: pos[1] }); await b.close(); console.log('wrote', pos[1]);
})().catch(e => { console.error(String(e)); process.exit(1); });
