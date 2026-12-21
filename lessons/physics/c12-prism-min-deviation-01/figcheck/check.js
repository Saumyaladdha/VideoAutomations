/* Renders figure "prism" (lessons/c12-prism-min-deviation-01/fig_prism.svg) at 390 px wide for every state the lesson shows,
   saves figcheck/<n>_<name>.png, and measures, with the browser's real text boxes, how close each visible label comes to every visible line.
   usage: node lessons/c12-prism-min-deviation-01/figcheck/check.js */
const path = require('path'), fs = require('fs');
const ROOT = path.join(__dirname, '..', '..', '..');
const puppeteer = require(path.join(ROOT, 'pipeline', 'node_modules', 'puppeteer-core'));
const svg = fs.readFileSync(path.join(__dirname, '..', 'fig_prism.svg'), 'utf8');
const css = fs.readFileSync(path.join(ROOT, 'pipeline', 'player', 'player.css'), 'utf8');
const base = ['pr', 'lbA'];
const CASES = [['1_read', base], ['2_see-it-st0', [...base, 'st0', 'lbd0']], ['3_slider-st1', [...base, 'st1', 'lbd1']], ['4_slider-st2-goal', [...base, 'st2', 'lbd2']],
  ['5_slider-st3', [...base, 'st3', 'lbd3']], ['6_slider-st4', [...base, 'st4', 'lbd4']], ['7_after-answer', [...base, 'st2', 'lbd2', 'nrm', 'lbi', 'lbe', 'lbpar']]];
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage(); await p.setViewport({ width: 390, height: 260, deviceScaleFactor: 2 });
  const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Caveat+Brush&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap"><style>${css}
    body{margin:0;background:#FEFEFC} .tank{width:390px} .tank svg{max-height:none!important} .off{display:none}</style></head><body><div class="tank">${svg}</div></body></html>`;
  fs.writeFileSync(path.join(__dirname, '_page.html'), html);
  await p.goto('file://' + path.join(__dirname, '_page.html'), { waitUntil: 'networkidle0' }).catch(() => {});
  let worst = [];
  for (const [name, on] of CASES) {
    const res = await p.evaluate(on => {
      const s = document.querySelector('svg');
      s.querySelectorAll('[data-p]').forEach(el => { const ks = el.getAttribute('data-p').split(/\s+/); el.classList.toggle('off', !ks.some(k => on.includes(k))); });
      const vis = el => { for (let e = el; e && e !== s; e = e.parentElement) if (e.classList.contains('off')) return false; return true; };
      const texts = [...s.querySelectorAll('text')].filter(vis), lines = [...s.querySelectorAll('path')].filter(vis);
      const out = [];
      const cv = document.createElement('canvas').getContext('2d');
      const ink = t => { const cs = getComputedStyle(t); cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; const a = t.getAttribute('text-anchor') || 'start';
        cv.textAlign = a === 'end' ? 'right' : a === 'middle' ? 'center' : 'left'; const m = cv.measureText(t.textContent), x = +t.getAttribute('x'), y = +t.getAttribute('y');
        return { x: x - m.actualBoundingBoxLeft, y: y - m.actualBoundingBoxAscent, width: m.actualBoundingBoxLeft + m.actualBoundingBoxRight, height: m.actualBoundingBoxAscent + m.actualBoundingBoxDescent }; };
      for (const t of texts) { const bb = ink(t); let best = 1e9, who = '';
        for (const l of lines) { const L = l.getTotalLength(); const w = parseFloat(getComputedStyle(l).strokeWidth) / 2 || 0;
          for (let k = 0; k <= L; k += 0.75) { const q = l.getPointAtLength(k); const dx = Math.max(bb.x - q.x, 0, q.x - bb.x - bb.width), dy = Math.max(bb.y - q.y, 0, q.y - bb.y - bb.height);
            const d = Math.hypot(dx, dy) - w; if (d < best) { best = d; who = (l.closest('[data-p]') || l).getAttribute('data-p') + ' ' + (l.getAttribute('class') || ''); } } }
        out.push({ text: t.textContent, gap: Math.round(best * 10) / 10, nearest: who, box: [bb.x, bb.y, bb.width, bb.height].map(v => Math.round(v)) }); }
      return { out, font: getComputedStyle(texts[0]).fontFamily };
    }, on);
    await p.screenshot({ path: path.join(__dirname, name + '.png'), clip: { x: 0, y: 0, width: 390, height: Math.ceil(390 * 236 / 400) + 2 } });
    console.log(name, '·', res.out.map(o => `"${o.text}" ink ${o.box} gap ${o.gap} to ${o.nearest}`).join(' | '), '· font', res.font.slice(0, 30));
    worst.push(...res.out.map(o => ({ ...o, name })));
  }
  const tight = worst.filter(o => o.gap < 2.5);
  console.log(tight.length ? 'TOO CLOSE: ' + tight.map(o => `${o.name} "${o.text}" ${o.gap}px to ${o.nearest}`).join('; ') : 'every label clears every visible line by at least 2.5 px (stroke edge to text box)');
  fs.rmSync(path.join(__dirname, '_page.html'), { force: true }); await b.close();
})();
