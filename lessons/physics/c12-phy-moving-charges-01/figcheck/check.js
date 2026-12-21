/* Renders figure "loop-axis" (../fig_loop-axis.svg) as wide as it is on a 360 px phone, for every state the lesson shows (plan.md, section 4),
   saves figcheck/<n>_<name>.png, and measures with the browser's real text boxes:
     - how close each visible label comes to every visible line (stroke edge to the ink box of the text),
     - whether two visible labels overlap,
     - whether a label comes within 8 viewBox units of the edge,
     - the three tap areas of the pick ask (size, overlap, distance between centres, and what a tap at the centre hits).
   usage: node lessons/physics/c12-phy-moving-charges-01/figcheck/check.js [--width 340] */
const path = require('path'), fs = require('fs');
const ROOT = path.join(__dirname, '..', '..', '..', '..');
const puppeteer = require(path.join(ROOT, 'pipeline', 'node_modules', 'puppeteer-core'));
const svg = fs.readFileSync(path.join(__dirname, '..', 'fig_loop-axis.svg'), 'utf8');
const css = fs.readFileSync(path.join(ROOT, 'pipeline', 'player', 'player.css'), 'utf8');
const a = process.argv.slice(2), WPX = a.includes('--width') ? +a[a.indexOf('--width') + 1] : 340;
const [VW, VH] = /viewBox="0 0 (\d+) (\d+)"/.exec(svg).slice(1).map(Number);
const s02 = ['loop', 'O', 'R', 'I', 'axis', 'P', 'xdim', 'dl', 'r'];
const s03 = [...s02, 'ra_O', 'tri'];
const s04a = [...s03, 'dB', 'ra_P', 'dBx', 'dBp', 'proj', 'th', 'dl2', 'r2'];
const s04b = [...s04a, 'dB2', 'dB2p'];
const s04c = [...s04b.filter(x => x !== 'dBp' && x !== 'dB2p'), 'cancel', 'sum'];
const s05 = [...s04c, 'th2'];
const gone7 = ['dB', 'dBx', 'dB2', 'cancel', 'sum', 'proj', 'th', 'ra_P'];
const s07 = [...s05.filter(x => !gone7.includes(x)), 'Bax'];
const s10 = s07.filter(x => !['Bax', 'th2', 'dl2', 'r2'].includes(x));
const CASES = [['01_s02-set-up', s02], ['02_s03-answer-triangle', s03], ['03_s04-pick-ask', s04a], ['04_s04-answer-dB2', s04b], ['05_s04-praise-cancel-sum', s04c],
  ['06_s05-answer-theta2', s05], ['07_s07-B-on-axis', s07], ['08_s10-clean', s10], ['09_s11-answer-r-2R', [...s10, 'lab_r']], ['10_s11-praise-x', [...s10, 'lab_r', 'lab_x']]];
(async () => {
  const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage(); await p.setViewport({ width: WPX, height: 400, deviceScaleFactor: 3 });
  const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Caveat+Brush&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap"><style>${css}
    body{margin:0;background:#FEFEFC} .tank{width:${WPX}px} .tank svg{max-height:none!important} .off{display:none}</style></head><body><div class="tank">${svg}</div></body></html>`;
  fs.writeFileSync(path.join(__dirname, '_page.html'), html);
  await p.goto('file://' + path.join(__dirname, '_page.html'), { waitUntil: 'networkidle0' }).catch(() => {});
  await p.evaluate(() => document.fonts.ready);
  const all = []; let widths = {};
  for (const [name, on] of CASES) {
    const res = await p.evaluate((on, VW, VH) => {
      const s = document.querySelector('svg'), k = VW / s.getBoundingClientRect().width;
      s.querySelectorAll('[data-p]').forEach(el => { const ks = el.getAttribute('data-p').split(/\s+/); el.classList.toggle('off', !ks.some(x => on.includes(x))); });
      const vis = el => { for (let e = el; e && e !== s; e = e.parentElement) if (e.classList.contains('off')) return false; return true; };
      const who = el => (el.closest('[data-p]') || el).getAttribute('data-p');
      const texts = [...s.querySelectorAll('text')].filter(vis), lines = [...s.querySelectorAll('path,circle')].filter(el => vis(el) && !el.classList.contains('hi') && !el.classList.contains('arrow'));
      // ink box of a text: the union of the boxes of its characters, trimmed to the letters (cap height above, a little below the baseline)
      const ink = t => { const n = t.getNumberOfChars(); let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
        for (let i = 0; i < n; i++) { const e = t.getExtentOfChar(i), q = t.getStartPositionOfChar(i), fs = e.height; if (t.textContent[i] === ' ') continue;
          x0 = Math.min(x0, e.x); x1 = Math.max(x1, e.x + e.width); y0 = Math.min(y0, q.y - fs * 0.62); y1 = Math.max(y1, q.y + fs * 0.12); }
        return { x: x0, y: y0, width: x1 - x0, height: y1 - y0 }; };
      const out = [], boxes = [];
      for (const t of texts) { const bb = ink(t); let best = 1e9, near = '';
        for (const l of lines) { if (who(l) === who(t) && l.tagName === 'circle') continue; const L = l.getTotalLength(); const cs = getComputedStyle(l), w = cs.stroke === 'none' ? 0 : parseFloat(cs.strokeWidth) / 2 || 0;
          for (let d = 0; d <= L; d += 0.5) { const q = l.getPointAtLength(d); const dx = Math.max(bb.x - q.x, 0, q.x - bb.x - bb.width), dy = Math.max(bb.y - q.y, 0, q.y - bb.y - bb.height);
            const g = Math.hypot(dx, dy) - w; if (g < best) { best = g; near = who(l); } } }
        const edge = Math.min(bb.x, bb.y, VW - bb.x - bb.width, VH - bb.y - bb.height);
        out.push({ part: who(t), text: t.textContent, gap: Math.round(best * 10) / 10, near, edge: Math.round(edge * 10) / 10, w: Math.round(bb.width * 10) / 10, box: [bb.x, bb.y, bb.x + bb.width, bb.y + bb.height].map(v => Math.round(v)) }); boxes.push(bb); }
      const clash = [];
      for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) { const A = boxes[i], B = boxes[j];
        const gx = Math.max(A.x - B.x - B.width, B.x - A.x - A.width), gy = Math.max(A.y - B.y - B.height, B.y - A.y - A.height);
        if (Math.max(gx, gy) < 2) clash.push(`"${texts[i].textContent}" (${who(texts[i])}) and "${texts[j].textContent}" (${who(texts[j])}): ${Math.max(gx, gy).toFixed(1)}`); }
      // tap areas
      const picks = [...s.querySelectorAll('[data-pick]')].filter(vis).map(g => { const r = g.querySelector('rect'), x = +r.getAttribute('x'), y = +r.getAttribute('y'), w = +r.getAttribute('width'), h = +r.getAttribute('height');
        const pt = s.createSVGPoint(); pt.x = x + w / 2; pt.y = y + h / 2; const sc = pt.matrixTransform(s.getScreenCTM()); const hit = document.elementFromPoint(sc.x, sc.y), hg = hit && hit.closest('[data-pick]');
        return { v: g.getAttribute('data-pick'), x, y, w, h, cx: x + w / 2, cy: y + h / 2, css: [w / k, h / k].map(v => Math.round(v)), hit: hg ? hg.getAttribute('data-pick') : (hit ? hit.tagName : 'nothing') }; });
      return { out, clash, picks, font: [...new Set(texts.map(t => getComputedStyle(t).fontFamily.split(',')[0]))].join(' / '), scale: k };
    }, on, VW, VH);
    await p.screenshot({ path: path.join(__dirname, name + '.png'), clip: { x: 0, y: 0, width: WPX, height: Math.ceil(WPX * VH / VW) + 2 } });
    console.log(name, '·', res.out.map(o => `${o.part} "${o.text}" gap ${o.gap} to ${o.near}`).join(' | '));
    if (res.clash.length) console.log('   LABELS TOUCH:', res.clash.join('; '));
    if (res.picks.length && name.includes('pick')) { const P = res.picks; console.log('   tap areas:', P.map(q => `${q.v} ${q.w}×${q.h} (on the phone ${q.css[0]}×${q.css[1]} px), a tap at its centre hits "${q.hit}"`).join(' · '));
      for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const A = P[i], B = P[j], d = Math.hypot(A.cx - B.cx, A.cy - B.cy), ov = !(A.x + A.w <= B.x || B.x + B.w <= A.x || A.y + A.h <= B.y || B.y + B.h <= A.y);
        console.log(`   ${A.v}–${B.v}: centres ${d.toFixed(0)} apart${ov ? ' · OVERLAP' : ''}`); if (ov || d < 48 || A.hit !== A.v || B.hit !== B.v) all.push({ name, part: 'pick', text: A.v + '/' + B.v, gap: -1, near: 'tap areas', edge: 99 }); } }
    all.push(...res.out.map(o => ({ ...o, name }))); res.clash.forEach(c => all.push({ name, part: 'labels', text: c, gap: -1, near: 'label', edge: 99 }));
    res.out.forEach(o => widths[o.part + ' ' + o.text] = o.w); var font = res.font, scale = res.scale;
  }
  console.log('fonts:', font, '· 1 viewBox unit =', (1 / scale).toFixed(3), 'px · smallest text on the phone:', (15 / scale).toFixed(1), 'px');
  console.log('label widths (viewBox units):', JSON.stringify(widths));
  const tight = all.filter(o => o.gap < 2), edge = all.filter(o => o.edge < 8);
  console.log(tight.length ? 'TOO CLOSE: ' + tight.map(o => `${o.name} ${o.part} "${o.text}" ${o.gap} to ${o.near}`).join('; ') : 'every label clears every visible line by at least 2 units (stroke edge to ink box), and no two labels touch');
  console.log(edge.length ? 'NEAR THE EDGE: ' + edge.map(o => `${o.name} ${o.part} "${o.text}" ${o.edge}`).join('; ') : 'every label is at least 8 units inside the edge');
  fs.rmSync(path.join(__dirname, '_page.html'), { force: true }); await b.close(); process.exit(tight.length || edge.length ? 1 : 0);
})();
