/* ================= board blocks every subject can use (pipeline/rules/schema.md, "Blocks for every subject") =================
   point    one point of a written answer: number, heading, optional quoted line, wrapped sentences, marks beside the heading
   table    any table: a statement, a comparison ("Basis · X · Y"), data. With "hold": true its rows wait for `reveal` items
   reveal   shows held rows / parts of a table (or of a subject block such as an account), optionally with marks
   A subject adds its own blocks in subjects/<slug>/blocks.js (BOARDX.name = (L, it, k) => html); build.py loads that file after this one.
   Helpers for them: TBL (a table with held rows), MKR (the red marks tick), revealsOf (the reveal items that point at a block). */
const APPLYX = {};
const MKR = (k, m) => m ? `<span class="mkr h" data-w="${k}-mk">✓ ${esc(String(m))}</span>` : "";
const isNum = t => /^[\s₹(−–-]*[\d,.]+\s*(%|Dr\.?|Cr\.?|\))?\s*$/.test(String(t)) && /\d/.test(String(t));
const revealsOf = (L, it) => it.id ? L.sections.flatMap(s => s.scenes).flatMap(sc => sc.board || []).filter(x => x.type === "reveal" && x.ref === it.id) : [];
/* the marks strip under a block: one tick for the block's own "mark", one for each reveal that carries marks */
const marksStrip = (L, it, k) => { const rv = revealsOf(L, it).filter(x => x.mark);
  return it.mark || rv.length ? `<div class="tbm">${MKR(k, it.mark)}${rv.map(x => MKR(x._k, x.mark)).join("")}</div>` : ""; };
/* TBL(k, {title, sub, corner:[left, right], cols, rows:[{key, cls, cells:[{t, cls, span}]}], foot, cls, hold})
   Every body row has a key; with hold the row is hidden (takes no room) until show(k + "-r" + key). */
function TBL(k, o){
  const cell = (c, tag) => { c = c == null ? { t:"" } : typeof c === "object" ? c : { t:c };
    return `<${tag}${c.span ? ` colspan="${c.span}"` : ""} class="${c.cls || ""}${tag === "td" && isNum(c.t) ? " nm" : ""}">${c.html != null ? c.html : MX(c.t == null ? "" : c.t)}</${tag}>`; };
  return `<div class="tb ${o.cls || ""} hc" data-w="${k}">`
    + (o.title ? `<div class="tbt">${MX(o.title)}</div>` : "") + (o.sub ? `<div class="tbs">${MX(o.sub)}</div>` : "")
    + (o.corner ? `<div class="tbc"><span>${esc(o.corner[0])}</span><span>${esc(o.corner[1])}</span></div>` : "")
    + `<table>${o.cols && o.cols.length ? `<thead><tr>${o.cols.map(c => cell(c, "th")).join("")}</tr></thead>` : ""}<tbody>`
    + o.rows.map(r => `<tr class="${r.cls || ""}${o.hold && r.key != null ? " hc" : ""}"${r.key != null ? ` data-w="${k}-r${r.key}"` : ""}>${r.cells.map(c => cell(c, "td")).join("")}</tr>`).join("")
    + `</tbody></table>` + (o.foot ? `<div class="tbf">${MX(o.foot)}</div>` : "") + (o.marks || "") + `</div>`;
}
BOARDX.point = (L, it, k) => `<div class="pt hc" data-w="${k}"><div class="pth">${it.n != null && it.n !== "" ? `<b class="ptn">${esc(String(it.n))}</b>` : ""}<span class="ptt">${MX(it.head || "")}</span>${MKR(k, it.mark)}</div>`
  + (it.quote ? `<p class="ptq">“${MX(it.quote)}”</p>` : "") + (it.text ? `<p class="ptx">${MX(it.text)}</p>` : "") + `</div>`;
/* a comparison whose cells are full sentences: each basis is a band across the table, the two sides sit under it */
const stackTable = (L, it, k) => { const cols = it.cols || [], rows = [];
  (it.rows || []).forEach((r, i) => { const c = Array.isArray(r) ? r : (r.cells || []); rows.push({ key:i, cls:"band", cells:[{ t:c[0], span:cols.length - 1 }] }); rows.push({ key:i, cells:c.slice(1) }); });
  return TBL(k, { title:it.title, sub:it.sub, cols:cols.slice(1), foot:it.foot, hold:it.hold, cls:"cmp stkd" + (it.size === "sm" ? " sm" : ""), marks:marksStrip(L, it, k), rows }); };
/* draw: a drawing inside the copy (a reaction drawn as structures, a small graph): any figure of "figures", in the flow of the answer,
   with its own marks. Unlike "fig" it is not pinned and a section may hold several; all its parts are visible. */
BOARDX.draw = (L, it, k) => `<div class="drw hc" data-w="${k}">${it.title ? `<div class="tbt">${MX(it.title)}</div>` : ""}<div class="drws">${(L.figures && L.figures[it.fig]) || ""}</div>${it.caption ? `<div class="tbf">${MX(it.caption)}</div>` : ""}${it.mark ? `<div class="tbm">${MKR(k, it.mark)}</div>` : ""}</div>`;
BOARDX.table = (L, it, k) => it.kind === "compare" && it.stack ? stackTable(L, it, k) : TBL(k, { title:it.title, sub:it.sub, cols:it.cols, foot:it.foot, hold:it.hold, cls:(it.kind === "compare" ? "cmp" : "") + (it.size === "sm" ? " sm" : ""), marks:marksStrip(L, it, k),
  rows:(it.rows || []).map((r, i) => Array.isArray(r) ? { key:i, cells:r } : { key:i, cls:r.total ? "tot" : "", cells:r.cells || [] }) });
BOARDX.reveal = () => "";
APPLYX.reveal = it => { const k = REF[it.ref]; if (!k) return; const keys = (it.rows || it.parts || []).map(r => k + "-r" + r); show(...keys);
  // the block has grown: keep its lower edge on screen; if it is now taller than the board, keep the newest piece on screen instead
  const box = wq(k)[0], els = keys.flatMap(x => wq(x)), last = els[els.length - 1];
  const tgt = box && elBoard && box.getBoundingClientRect().height <= elBoard.clientHeight - 30 ? box : (last || box);
  if (tgt) { ensure(tgt); later(350, () => ensure(tgt)); }
  if (it.mark) { const mk = it._k + "-mk"; later(800, () => { show(mk); if (tgt === box) ensure(box); }); } };

/* timeline: events on a line of years, each with its gap from the one before ("68 years later"), revealed one by one.
   {"type": "timeline", "id": "t1", "hold": true, "title"?, "events": [{"year": "1917", "label": "Socialist Revolution in Russia", "colour": 4}, …]}
   pieces for reveal: 0, 1, 2 … (one per event). Spacing follows the years when they are numbers. */
BOARDX.timeline = (L, it, k) => { const E = it.events || [], yr = e => { const m = /(\d{3,4})/.exec(String(e.year || "")); return m ? +m[1] : null; };
  return `<div class="tmn hc" data-w="${k}">${it.title ? `<div class="tbt">${MX(it.title)}</div>` : ""}<div class="tmnb">` + E.map((e, i) => {
    const a = i ? yr(E[i - 1]) : null, b = yr(e), gap = a != null && b != null ? b - a : null, sp = gap == null ? 10 : Math.max(8, Math.min(40, gap * 0.6));
    const gl = gap != null && i ? `<span class="tmng">${gap === 0 ? "the same year" : gap + (gap === 1 ? " year" : " years") + " later"}</span>` : "";
    return `<div class="tmnr${it.hold ? " hc" : ""}" data-w="${k}-r${i}" style="--c:var(--k${e.colour || (i % 8) + 1});padding-top:${i ? sp : 0}px">${gl}<span class="tmnd"></span><span class="tmny">${MX(String(e.year || ""))}</span><span class="tmnl">${MX(e.label || "")}</span></div>`; }).join("")
    + `</div>${MKR(k, it.mark) ? `<div class="tbm">${MKR(k, it.mark)}</div>` : ""}</div>`; };
