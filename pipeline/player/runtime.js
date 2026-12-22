/* ================= lesson runtime: plays one lesson.json =================
   A lesson is data (see pipeline/rules/schema.md): sections → scenes → what Sir says, what appears on the board and when, and an optional ask.
   Each section is one part of the continuous board; inside it, board items are written under each other at the moment Sir says them.
   Timing: an item's "at" is the sentence it belongs to (0 = first sentence of the scene) plus an optional fraction: 2.6 = 60% through sentence 2. */
const FIGSTATE = {};                                   // figure name → Set of part names now showing
let REF = {};                                          // author's item id → reveal key
const srcChip = L => { const s = L.source || {}; const t = [s.board, s.year].filter(Boolean).join(" ") || s.label || "Practice";
  return t.replace(/^competency[- ]based question\b.*$/i, "Competency-based"); };   // the teachers' bank label is too long for the card's chip
const srcSub = L => { const s = L.source || {}; return [s.qno ? "Q" + s.qno : "", L.marks ? L.marks + (+L.marks === 1 ? " mark" : " marks") : ""].filter(Boolean).join(" · "); };
const srcLine = L => { const s = L.source || {}; return [s.board, s.year, s.paper, s.qno ? "Q" + s.qno : ""].filter(Boolean).join(" · ") || s.label || "Practice question"; };
/* the question text. [[key|words]] marks a piece Sir can underline / circle / highlight, or the student can tap in a "catch" ask */
const segHTML = t => String(t == null ? "" : t).split(/(\[\[[^\]|]+\|[^\]]+\]\])/).map(p => { const m = /^\[\[([^\]|]+)\|([^\]]+)\]\]$/.exec(p);
  return m ? `<span class="qs" data-seg="${esc(m[1])}">${MX(m[2])}</span>` : MX(p); }).join("").replace(/\n/g, "<br>");
/* the body of the question card: an optional source passage, the text, a data table, sub-parts (a), (b)… and the options of an MCQ */
const qHTML = (L, only) => { const q = L.question || {}; let h = "";
  const ops = o => `<div class="qop${o.some(x => String(x).replace(/\[\[[^\]|]+\||\]\]/g, "").length > 22) ? " one" : ""}">${o.map(x => `<span>${segHTML(x)}</span>`).join("")}</div>`;
  const sub = x => `<div class="qsub"><p class="qpt">${segHTML(x.text)}</p>${x.options ? ops(x.options) : ""}</div>`;
  if (only != null && q.subs && q.subs[only]) return sub(q.subs[only]);             // a later part of the lesson shows just its own sub-question
  if (q.source) h += `<div class="qsrc">${q.source.title ? `<b>${segHTML(q.source.title)}</b>` : ""}<p>${segHTML(q.source.text)}</p>${q.source.from ? `<i>${esc(q.source.from)}</i>` : ""}</div>`;
  if (q.text) h += `<p>${segHTML(q.text)}</p>`;
  if (q.table) h += `${q.table.title ? `<div class="qtt">${segHTML(q.table.title)}</div>` : ""}<table class="qtb">${q.table.cols ? `<tr>${q.table.cols.map(c => `<th>${segHTML(c)}</th>`).join("")}</tr>` : ""}${(q.table.rows || []).map(r => `<tr>${r.map(c => `<td${isNum(String(c).replace(/\[\[[^\]|]+\|([^\]]+)\]\]/g, "$1")) ? ' class="nm"' : ""}>${segHTML(c)}</td>`).join("")}</tr>`).join("")}</table>`;
  if (q.parts) h += q.parts.map(p => `<p class="qpt">${segHTML(p)}</p>`).join("");
  if (q.subs) h += q.subs.map(sub).join("");
  if (q.options) h += ops(q.options);
  return h; };
const qPlain = L => { const q = L.question || {}; return [q.source && q.source.text, q.text].concat(q.parts || [], (q.subs || []).flatMap(x => [x.text].concat(x.options || [])), q.options || []).filter(Boolean).join(" ").replace(/\[\[[^\]|]+\|([^\]]+)\]\]/g, "$1"); };
const figBox = (L, name, cls, extra = "") => `<div class="tank ${cls || ""}" data-figname="${esc(name)}" data-fig>${(L.figures && L.figures[name]) || ""}</div>${extra}`;
const paperHTML = L => `<div class="qcd">${QHEAD(esc(srcChip(L)), esc(srcSub(L)))}${qHTML(L)}</div>`
  + (L.question && L.question.figure && L.figures && L.figures[L.question.figure] ? `<div class="tank qfig">${L.figures[L.question.figure]}</div>` : "");   // .qfig: only the parts with data-on show
const COL = { navy:"", black:"", blue:"b", red:"r", green:"g" };

/* ---------- a section's board, built once with every piece hidden; pieces are revealed as Sir speaks ---------- */
function sectionHTML(L, sec){
  const stamps = []; let lastSheet = null;
  for (const sc of sec.scenes) (sc.board || []).forEach((it, k) => { it._k = sc.id + "-" + k; if (it.id) REF[it.id] = it._k;
    if (it.type === "stamp") stamps.push(it); if (it.type === "sheet") lastSheet = it._k; if (it.type === "sheetrow") it._sheet = it.ref ? null : lastSheet; });
  let html = "";
  for (const sc of sec.scenes) for (const it of (sc.board || [])) { const k = it._k;
    switch (it.type) {
      case "question": html += `<div class="qcd hc${hasCatch(L) ? " qct" : ""}" data-w="${k}" data-qcard>${QHEAD(esc(it.label || srcChip(L)), esc(it.sub || srcSub(L)))}${qHTML(L, it.only)}</div>`; break;
      case "given": html += `<div class="gv hc" data-w="${k}"><div class="gvc"><b>Given</b>${(it.given || []).map(t => `<span>${MX(t)}</span>`).join("")}</div><div class="gvc ask"><b>To find</b>${(it.asked || []).map(t => `<span>${MX(t)}</span>`).join("")}</div></div>`; break;
      case "fig": html += `<div class="figw hc" data-w="${k}">` + figBox(L, it.fig, it.size === "s" ? "sm" : it.size === "l" ? "lg" : "",
          stamps.map(s => `<span class="stamp ${s.tone === "red" ? "" : "g"} h" data-w="${s._k}">${esc(s.text)}</span>`).join("") + `<div class="stt hc" data-id="stt"></div>`) + (it.mark ? `<div class="fmk"><span class="mkr h" data-w="${k}-mk">✓ ${esc(String(it.mark))}</span></div>` : "") + `</div>`; break;
      case "write": { const line = hw(k, MX(it.text), [COL[it.color] || "", it.size === "sm" ? "sm" : "", it.eq ? "eq" : "", it.wrap ? "wr" : "", it.indent ? "in" + Math.min(3, it.indent) : ""].join(" "), true);
        html += it.mark ? `<div class="cln">${line}<span class="mkr h" data-w="${k}-mk">✓ ${esc(it.mark)}</span></div>` : line; break; }   // a line of the exam copy with its marks
      case "row": html += `<div class="row3 hc${it.tone === "alt" ? " v" : ""}" data-w="${k}"><b>${MX(it.label || "")}</b><span>${MX(it.text || "")}</span></div>`; break;
      case "note": html += `<div class="note hc" data-w="${k}"><b>${MX(it.title || "")}</b>${(it.lines || []).map(t => `<div class="hw sm on" style="--n:${t.length}"><span class="hwt">${MX(t)}</span></div>`).join("")}</div>`; break;
      case "heading": html += brk(k, esc(it.text || "")); break;
      case "sheet": html += `<div class="sheetp hc" data-w="${k}">` + hw("", esc(it.title || "Write it like this in the exam"), "sm")
          + (it.rows || []).map(([t, m], i) => `<div class="srow">` + hw(k + "-r" + i, MX(t), "pen2 eq") + `<span class="mkr h" data-w="${k}-m${i}">✓ ${esc(m)}</span></div>`).join("")
          + `</div><div class="msn hc" data-w="${k}">The marks split is a sample; check it against the marking scheme.</div>`; break;
      default: if (typeof BOARDX !== "undefined" && BOARDX[it.type]) html += BOARDX[it.type](L, it, k);   // copy, students, slots, circuit, prism (asks.js)
    }
  }
  return html;
}
/* figure parts (elements with data-p="name") are hidden until shown; data-on means "there from the start" */
function initFigs(){
  elBin.querySelectorAll("[data-figname]").forEach(box => { const name = box.dataset.figname, fresh = !FIGSTATE[name], on = FIGSTATE[name] || (FIGSTATE[name] = new Set());
    box.querySelectorAll("[data-p]").forEach(el => { const ks = el.getAttribute("data-p").split(/\s+/); if (fresh && el.hasAttribute("data-on")) ks.forEach(x => on.add(x));
      if (!ks.some(x => on.has(x))) el.classList.add("h"); }); });
}
function figOp(op, ids){
  const box = elBin && elBin.querySelector("[data-figname]"); if (!box) return; const on = FIGSTATE[box.dataset.figname] || (FIGSTATE[box.dataset.figname] = new Set());
  for (const id of ids || []) { if (op === "show") on.add(id); else if (op === "hide") on.delete(id);
    box.querySelectorAll(`[data-p~="${id}"]`).forEach(el => {
      if (op === "show") { el.classList.remove("h"); if (!/\b(dr|fd|lq)\b/.test(el.getAttribute("class") || "")) el.classList.add("fd"); el.classList.add("on"); }
      else if (op === "hide") { el.classList.remove("on"); el.classList.add("h"); }
      else if (op === "pulse") { let big = false; try { const b = el.getBBox(); big = b.width > 60 || b.height > 60; } catch (e) {}   // a large part glows, a small one grows
        el.classList.remove("pls", "plsl"); void el.getBoundingClientRect(); el.classList.add(big ? "plsl" : "pls"); } }); }
  if (op !== "pulse") ensure(box);
}
function setStatus(text, tone){ const el = elBin && elBin.querySelector('[data-id="stt"]'); if (!el) return;
  el.className = "stt on " + ({blue:"b", green:"g", red:"r", amber:"a"}[tone] || "b"); el.innerHTML = MX(text || ""); ensure(el); }
/* a lesson with a catch ask: its question cards are set with roomier lines from the start, so the phrases have room to become buttons and nothing moves when the ask opens */
const hasCatch = L => L._hc != null ? L._hc : (L._hc = (L.sections || []).some(sec => (sec.scenes || []).some(sc => sc.ask && sc.ask.kind === "catch")));
const lastCard = () => { const c = elBin ? elBin.querySelectorAll("[data-qcard]") : []; return c.length ? c[c.length - 1] : null; };
/* A long question card would fill the whole board with text. It shows as a window of a few lines instead: Sir's marks glide the
   window to each phrase he mentions, and the student can open the full card (a catch ask opens it by itself). */
function compactCard(k){ const c = wq(k)[0]; if (!c || !elBoard || c.classList.contains("qcmp")) return;
  if (c.scrollHeight > elBoard.clientHeight * .4) { c.classList.add("qcmp"); c.insertAdjacentHTML("beforeend", `<button class="qmore" data-act="qopen" aria-expanded="false">Full question ▾</button>`); ensure(c); } }
function openCard(c, on){ if (!c || !c.classList.contains("qcmp")) return; c.classList.toggle("open", on); if (on) c.scrollTop = 0;
  const b = c.querySelector(".qmore"); if (b) { b.textContent = on ? "Show less ▴" : "Full question ▾"; b.setAttribute("aria-expanded", on); } later(60, () => ensure(c, true)); }
function applyItem(it){
  switch (it.type) {
    case "write": show(it._k); if (it.mark) { const k = it._k; later(900, () => show(k + "-mk")); } break;
    case "fig": show(it._k); if (it.mark) { const k = it._k; later(900, () => show(k + "-mk")); } break;
    case "question": show(it._k); compactCard(it._k); break;
    case "given": case "row": case "note": case "heading": case "sheet": case "stamp": show(it._k); break;
    case "mark": { const card = lastCard(), el = card && card.querySelector(`[data-seg="${it.target}"]`); if (!el) break;
      if (it.style === "circle") { el.classList.add("rc"); if (!el.querySelector("svg")) el.insertAdjacentHTML("beforeend", RC(el.offsetWidth + 10, el.offsetHeight + (el.querySelector(".fx") ? 8 : 6))); }   // + the padding of `.rc svg`
      else if (it.style === "highlight") el.classList.add("hl"); else if (it.style === "strike") el.classList.add("xo"); else el.classList.add("sq");
      void el.offsetWidth; el.classList.add("on");
      if (card.classList.contains("qcmp") && !card.classList.contains("open")) { const top = Math.max(0, el.offsetTop - 34); try { card.scrollTo({ top, behavior:"smooth" }); } catch (e) { card.scrollTop = top; } peek(card); }
      else peek(el); break; }
    case "show": figOp("show", it.ids); break;
    case "hide": figOp("hide", it.ids); break;
    case "swap": figOp("hide", it.hide); figOp("show", it.show); break;
    case "pulse": figOp("pulse", it.ids); break;
    case "status": setStatus(it.text, it.tone); break;
    case "strike": wq(REF[it.ref] || "").forEach(el => el.classList.add("strk")); break;
    case "tick": wq(REF[it.ref] || "").forEach(el => el.classList.add("ok")); break;
    case "sheetrow": { const k = it.ref ? REF[it.ref] : it._sheet; if (!k) break; show(k + "-r" + it.n); const n = it.n; later(1100, () => show(k + "-m" + n)); break; }
    default: if (typeof APPLYX !== "undefined" && APPLYX[it.type]) APPLYX[it.type](it);       // reveal, and subject blocks with their own behaviour
      else if (typeof BOARDX !== "undefined" && BOARDX[it.type]) { show(it._k); if (it.mark) { const k = it._k; later(900, () => show(k + "-mk")); } }
  }
}
/* when a lesson is opened part-way (tests, "watch from here"), the figures must already be in the state the earlier sections left them */
function catchUp(L, upto){
  for (const k of Object.keys(FIGSTATE)) delete FIGSTATE[k];
  const figs = L.figures || {}, init = name => { if (FIGSTATE[name]) return; const on = FIGSTATE[name] = new Set(), t = document.createElement("div"); t.innerHTML = figs[name] || "";
    t.querySelectorAll("[data-p][data-on]").forEach(el => el.getAttribute("data-p").split(/\s+/).forEach(x => on.add(x))); };
  for (let i = 0; i < upto; i++) { const sec = L.sections[i]; let cur = null;
    for (const sc of sec.scenes) for (const it of (sc.board || [])) { if (it.type === "fig") { cur = it.fig; init(cur); } const on = cur && FIGSTATE[cur]; if (!on) continue;
      if (it.type === "show") (it.ids || []).forEach(x => on.add(x)); if (it.type === "hide") (it.ids || []).forEach(x => on.delete(x));
      if (it.type === "swap") { (it.hide || []).forEach(x => on.delete(x)); (it.show || []).forEach(x => on.add(x)); } }
    for (const sc of sec.scenes) if (sc.ask && sc.ask.kind === "slider" && cur) { const S = sc.ask.states || [], g = S.find(s => s.goal) || S[S.length - 1], ctl = new Set(S.flatMap(s => s.parts || []));
      ctl.forEach(x => FIGSTATE[cur].delete(x)); ((g && g.parts) || []).forEach(x => FIGSTATE[cur].add(x)); } }
}

/* ---------- one scene: Sir speaks, the board fills in on his words, then (maybe) the student answers ---------- */
function timedRunner(items, clip){
  const so = sentStarts(CAP[clip] || ""), thr = at => { const k = Math.floor(at), fr = at - k; if (k >= so.length) return 1; const a = so[k], b = k + 1 < so.length ? so[k + 1] : 1; return a + fr * (b - a); };
  const list = items.map(it => ({ it, t:thr(it._at), done:false })).sort((x, y) => x.t - y.t);
  return f => { for (const x of list) if (!x.done && f >= x.t - 0.004) { x.done = true; applyItem(x.it); } };
}
async function playScene(L, sec, sc, j){
  setStep(j);
  const board = sc.board || [], timed = board.filter(it => typeof it.at === "number").map(it => (it._at = it.at, it));
  const run = timedRunner(timed, sc.id);
  if (CAP[sc.id]) await say(sc.id, { onProg:run }); run(9);
  if (sc.ask) await runAsk(L, sec, sc);
  board.filter(it => it.at === "end").forEach(applyItem);
}
/* value tiles: big chalk numbers; a long value ("160, 190, 250") gets a smaller size, the same for every tile so they stay alike */
const tilesBody = (opts, st) => { const n = Math.max(...opts.map(o => plain(MX(o.t)).length)), tot = n * opts.length, cls = n > 11 || tot > 26 ? " t3" : n > 6 || tot > 15 ? " t2" : "";
  return tilesBody0(opts, st).replace('<div class="tiles">', `<div class="tiles${cls}">`); };
const tilesBody0 = (opts, st) => `<div class="tiles">${opts.map(o => { const t0 = String(o.t).replace(/^\{([^{}]+\/[^{}]+)\}$/, "$1"), f = /[{}\\]/.test(t0) ? [t0] : t0.split("/");
  return `<button class="tile${st.ok === o.v ? " ok" : ""}${st.no[o.v] ? " no" : ""}${st.last === o.v && !st.ok ? " last" : ""}" data-act="a" data-v="${o.v}"${st.ok || st.no[o.v] ? " disabled" : ""} aria-label="${esc(o.t)}">${f.length === 2 ? `<span class="fr"><i>${MX(f[0])}</i><i>${MX(f[1])}</i></span>` : `<span class="fr1">${MX(o.t)}</span>`}</button>`; }).join("")}</div>`;
/* A pick ask (rules v2, R4): every spot the student may tap is marked while the ask is open, and is easy to hit.
   A small spot gets a ring and a round tap area of at least 48 px (never over the half-way line to its neighbour);
   a large one gets a dashed outline, and the whole outline takes the tap. The markers live in the figure's own svg and go when the ask ends. */
function pickAids(box){
  const NS = "http://www.w3.org/2000/svg", els = [...box.querySelectorAll("[data-pick].pick")]; box.querySelectorAll(".pkm").forEach(g => g.remove());
  const spots = els.map(el => { const svg = el.ownerSVGElement, r = el.getBoundingClientRect(); if (!svg || !r.width || !r.height) return null;
    const m = svg.getScreenCTM(); if (!m) return null; const inv = m.inverse(), pt = (x, y) => { const p = svg.createSVGPoint(); p.x = x; p.y = y; return p.matrixTransform(inv); };
    const a = pt(r.left, r.top), b = pt(r.right, r.bottom), k = (b.x - a.x) / r.width;          // k: svg units in one screen pixel
    return { el, svg, v:el.getAttribute("data-pick"), k, x:a.x, y:a.y, w:b.x - a.x, h:b.y - a.y, cx:(a.x + b.x) / 2, cy:(a.y + b.y) / 2, pw:r.width, ph:r.height, act:el.hasAttribute("data-act"), cls:["no", "ok", "last"].filter(c => el.classList.contains(c)).join(" ") }; }).filter(Boolean);
  for (const s of spots) { const g = document.createElementNS(NS, "g"); g.setAttribute("class", "pkm " + s.cls); g.setAttribute("data-pk", s.v);
    const hit = s.act ? ` data-act="a" data-v="${esc(s.v)}"` : "";
    if (s.pw >= 48 && s.ph >= 48) { const p = 3 * s.k;
      g.innerHTML = `<rect class="pkw" x="${s.x - p}" y="${s.y - p}" width="${s.w + 2 * p}" height="${s.h + 2 * p}" rx="${8 * s.k}"/><rect class="pkr" x="${s.x - p}" y="${s.y - p}" width="${s.w + 2 * p}" height="${s.h + 2 * p}" rx="${8 * s.k}"/><rect class="pkh"${hit} x="${s.x - p}" y="${s.y - p}" width="${s.w + 2 * p}" height="${s.h + 2 * p}"/>`; }
    else { let near = 1e9; for (const o of spots) if (o !== s && o.svg === s.svg) near = Math.min(near, Math.hypot(o.cx - s.cx, o.cy - s.cy));
      const rh = Math.max(Math.min(24 * s.k, near / 2 - s.k), Math.min(s.w, s.h) / 2), rr = Math.min(15 * s.k, rh);
      g.innerHTML = `<circle class="pkw" cx="${s.cx}" cy="${s.cy}" r="${rr}"/><circle class="pkr" cx="${s.cx}" cy="${s.cy}" r="${rr}"/><circle class="pkd" cx="${s.cx}" cy="${s.cy}" r="${3.5 * s.k}"/><circle class="pkh"${hit} cx="${s.cx}" cy="${s.cy}" r="${rh}"/>`; }
    s.svg.appendChild(g); }
}
/* the card of a pick ask names what can be tapped, when there are two to four choices */
const pickNote = opts => { const t = opts.map(o => plain(MX(o.t))).filter(Boolean);
  return t.length >= 2 && t.length <= 4 && t.join("").length <= 110 ? t.slice(0, -1).map(x => `<b>${esc(x)}</b>`).join(", ") + " or " + `<b>${esc(t[t.length - 1])}</b>` : ""; };
/* ---- a catch ask: the student taps words of the question itself (rules v2, R4: what to tap is obvious) ----
   While the ask is open every phrase that can be tapped looks like a button and the rest of the question is dimmed. The card
   says how many there are. Phrases that sit on neighbouring lines (a finger cannot tell them apart), or that cannot all be on
   screen above the card, are also listed on the card as chips: a chip is the same tap as its phrase. */
const CSLOP = 13;                                                   // a tap this close to a phrase counts as a tap on it
function boardHWith(sz){                                            // how tall the board will be once an answer card of this size is open
  if (!elFrame || !elLow || !elBoard) return 0;
  const was = elFrame.classList.contains("asking"), fold = elFrame.classList.contains("fold"), wsz = elFrame.dataset.sz || "", tr = elLow.style.transition;
  elLow.style.transition = "none"; elFrame.classList.add("asking"); elFrame.classList.remove("fold"); elFrame.dataset.sz = sz; const h = elBoard.clientHeight;
  elFrame.classList.toggle("asking", was); elFrame.classList.toggle("fold", fold); elFrame.dataset.sz = wsz; void elLow.offsetHeight; elLow.style.transition = tr; return h; }
function catchSpan(els){                                            // where the phrases are on the board, and how much of the view the pinned figure covers
  const br = elBoard.getBoundingClientRect(), top = r => r.top - br.top + elBoard.scrollTop - binTop(); let y0 = 1e9, y1 = -1e9;
  els.forEach(el => { for (const r of el.getClientRects()) { if (!r.height) continue; y0 = Math.min(y0, top(r)); y1 = Math.max(y1, top(r) + r.height); } });
  const fig = elBin.querySelector(":scope > .figw, :scope > .tank"), cover = fig && !fig.contains(els[0]) ? fig.offsetHeight : 0;
  return { y0, y1, cover, ok:y1 >= y0 }; }
function catchPlan(els){                                            // true = list the phrases on the card as chips too
  if (!els.length || !elBoard || !LIVE) return false;
  const R = els.map(el => [...el.getClientRects()].filter(r => r.width && r.height));
  const tight = R.some((rs, i) => { if (!rs.length) return true; const t = Math.min(...rs.map(r => r.top)), b = Math.max(...rs.map(r => r.bottom)); let up = CSLOP, dn = CSLOP;
    R.forEach((os, j) => { if (j !== i) os.forEach(o => rs.forEach(r => { if (o.right < r.left - CSLOP || o.left > r.right + CSLOP) return;
      if (o.bottom <= r.top + 2) up = Math.min(up, Math.max(0, (r.top - o.bottom) / 2)); else if (o.top >= r.bottom - 2) dn = Math.min(dn, Math.max(0, (o.top - r.bottom) / 2)); else up = dn = 0; })); });
    return b - t + up + dn < 44; });
  const s = catchSpan(els), H = boardHWith("s");
  return tight || !s.ok || s.y1 - s.y0 + 26 > H - s.cover || s.y0 - s.cover - 8 < LIVEMIN - 1; }
function catchView(els){                                            // glide the board so the phrases sit between the pinned figure and the card
  if (!els.length || !elBoard || !elBin || !LIVE || !elBin.contains(els[0])) return;
  const s = catchSpan(els), H = elBoard.clientHeight; if (!s.ok) return;
  const hi = s.y0 - s.cover - 8, lo = s.y1 + 18 - H, y = lo > hi ? hi : Math.max(lo, Math.min(LIVEY, hi));   // they do not all fit: start at the first one (the chips cover the rest)
  LIVEY = Math.max(LIVEMIN, Math.min(Math.max(0, y), maxY())); follow(); }
/* a tap that just misses a phrase (the lines of a paragraph are closer than a finger is wide) goes to the nearest phrase */
function catchNear(e){
  const card = elBin && elBin.querySelector(".qcd.ctch"); if (!card || !e || e.clientX == null || (elCard && elCard.contains(e.target)) || !elBoard.contains(e.target)) return null;
  let best = null, bd = CSLOP + .01;
  card.querySelectorAll(".seg[data-act]").forEach(el => { for (const r of el.getClientRects()) { const dx = Math.max(r.left - e.clientX, 0, e.clientX - r.right), dy = Math.max(r.top - e.clientY, 0, e.clientY - r.bottom), d = Math.hypot(dx, dy); if (d < bd) { bd = d; best = el; } } });
  return best; }
async function runAsk(L, sec, sc){
  const A = sc.ask, board = sc.board || [];
  const opts = (A.options || []).map((o, i) => ({ v:o.v || "o" + i, t:o.t, sub:o.sub || "", ok:!!o.ok, clip:o.ok ? null : (CAP[sc.id + "_w" + i] ? sc.id + "_w" + i : null) }));
  const okO = opts.find(o => o.ok), okClip = CAP[sc.id + "_ok"] ? sc.id + "_ok" : null, hintClip = CAP[sc.id + "_hint"] ? sc.id + "_hint" : null,
    wrongAny = hintClip || (CAP.g_wrong ? "g_wrong" : null), idleClip = hintClip || (CAP.g_idle ? "g_idle" : null);   // an ask with no hint of its own: the lines every lesson shares (pipeline/voice-common)
  /* options written with the paper's own letters, "(A) …", "(C) …": the card shows those letters, so the letter Sir says is the letter on the card (rules v2, R3) */
  const PL = /^\s*\(([A-Ha-h])\)\s+/, own = opts.length > 1 && opts.every(o => PL.test(String(o.t)));
  const list = opts.map(o => own ? [o.v, MX(String(o.t).replace(PL, "")), o.sub ? MX(o.sub) : "", PL.exec(String(o.t))[1].toUpperCase()] : [o.v, MX(o.t), o.sub ? MX(o.sub) : ""]), wrong = {}; opts.forEach(o => { if (o.clip) wrong[o.v] = o.clip; });
  const lim = opts.length === 2 ? 16 : 10, short = opts.length <= 3 && opts.every(o => plain(MX(o.t)).length <= lim), prompt = MX(A.prompt || "");
  const onAns = () => board.filter(it => it.at === "ans").forEach(applyItem);
  window.ASKINFO = { scene:sc.id, kind:A.kind, ok:okO ? okO.v : null, wrong:opts.filter(o => !o.ok).map(o => o.v) };
  let tagged = [];
  const untag = () => { tagged.forEach(el => { el.removeAttribute("data-act"); el.removeAttribute("data-v"); el.removeAttribute("role"); el.removeAttribute("tabindex"); }); tagged = []; };
  const mark = st => { tagged.forEach(el => { const v = el.getAttribute("data-v") || el._v; el.classList.toggle("no", !!st.no[v]); el.classList.toggle("ok", st.ok === v); el.classList.toggle("last", st.last === v && !st.ok); if (st.no[v] || st.ok) { el._v = v; el.removeAttribute("data-act"); } });
    if (elBin) elBin.querySelectorAll(".pkm").forEach(g => { const v = g.getAttribute("data-pk"); g.classList.toggle("no", !!st.no[v]); g.classList.toggle("ok", st.ok === v); g.classList.toggle("last", st.last === v && !st.ok); }); };
  /* what the ask is about stays in view above the answer card: "focus" names a piece of the question card ([[key|…]]) to bring into its window */
  if (A.focus) { const card = lastCard(), el = card && card.querySelector(`[data-seg="${A.focus}"]`);
    if (el && card.classList.contains("qcmp") && !card.classList.contains("open")) { const top = Math.max(0, el.offsetTop - 34); try { card.scrollTo({ top, behavior:"smooth" }); } catch (e) { card.scrollTop = top; } }
    if (card) later(300, () => ensure(card)); }
  let fin = okClip, finTone = "ok", finHead = "";
  const X = typeof ASKX === "undefined" ? null : A.kind === "mcq" && A.bet ? ASKX.bet : ASKX[A.kind];
  if (X) {   // the kinds in asks.js: they publish window.ASKPLAN for test.js / record.js
    window.ASKINFO = { scene:sc.id, kind:A.kind + (A.bet ? "+bet" : ""), ok:"plan", wrong:[], plan:true };
    const r = await X(A, sc, { prompt, opts, list, short, okClip, hintClip, idleClip, wrong, onAns }) || {};
    if (r.clip !== undefined) fin = r.clip; if (r.tone) finTone = r.tone; if (r.head) finHead = r.head; window.ASKPLAN = null; IDLE = null; SLIDE = null; stopLine();
    if (SH) setSheet({ ...SH, sz:"xs", label:"", body:"", done:null, ans:SH.done || "✓ Done" });   // answered: the card shrinks to Sir's bubble and one line of what the student did; the board is what matters now
  } else if (A.kind === "slider") {
    const S = A.states || [], ctl = [...new Set(S.flatMap(s => s.parts || []))], goal = S.findIndex(s => s.goal); let cur = Math.max(0, Math.min(S.length - 1, A.start || 0)), reached = false, moved = false;
    const put = i => { cur = i; figOp("hide", ctl.filter(p => !(S[i].parts || []).includes(p))); figOp("show", S[i].parts || []); if (S[i].status) setStatus(S[i].status, S[i].tone || (S[i].goal ? "green" : "blue"));
      const r = $a('[data-id="sro"]'); if (r) r.innerHTML = MX(S[i].label || ""); };
    window.ASKINFO.goal = goal;
    put(cur);
    setSheet({ q:prompt, label:"Drag the slider", sz:"s", body:`<div class="ro"><span data-id="sro">${MX(S[cur].label || "")}</span></div><div class="slw"><input type="range" class="sl" data-act="slide" min="0" max="${S.length - 1}" step="1" value="${cur}" aria-label="${esc(plain(prompt))}"></div>` });
    SLIDE = v => { moved = true; put(Math.max(0, Math.min(S.length - 1, Math.round(+v)))); if (S[cur].goal && !reached) { reached = true; stopLine(); answer({act:"goal"}); } };
    IDLE = idleT(12000); let nudged = false, self = true;
    for (;;) { const a = await ask(); if (a.act === "goal") break; if (a.act !== "idle") continue;
      if (!nudged && idleClip) { nudged = true; await say(idleClip, {soft:true, tone:"say"}); continue; }
      continue; }                                                                              // never answered for the student: Sir nudges once, then waits
    IDLE = null; SLIDE = null; stopLine(); addXP(self ? (A.xp || 10) : (A.xp || 10) / 2);
  } else {
    if (A.kind === "pick") { const box = elBin.querySelector("[data-figname]"); if (box) { box.querySelectorAll("[data-pick]").forEach(el => { el.setAttribute("data-act", "a"); el.setAttribute("data-v", el.getAttribute("data-pick")); el.classList.add("pick"); tagged.push(el); });
      pickAids(box); later(500, () => { if (window.ASKINFO && window.ASKINFO.scene === sc.id) pickAids(box); }); } }       // again once the board has settled (the figure may still be gliding to its size)
    let chips = false, ccard = null;
    if (A.kind === "catch") { const card = ccard = lastCard(); openCard(card, true); if (card) { opts.forEach(o => { const el = card.querySelector(`[data-seg="${o.v}"]`); if (el) { el.setAttribute("data-act", "a"); el.setAttribute("data-v", o.v); el.setAttribute("role", "button"); el.setAttribute("tabindex", "0"); el.classList.remove("ok", "no", "last", "cok"); el.classList.add("seg"); tagged.push(el); } });
        card.classList.add("ctch"); chips = catchPlan(tagged) || tagged.length < opts.length;      // a phrase missing from the card can still be answered on a chip
        const els = tagged.slice(), view = () => { if (window.ASKINFO && window.ASKINFO.scene === sc.id && card.classList.contains("ctch")) catchView(els); };
        setTimeout(view, 60); setTimeout(view, 480); setTimeout(view, 1000); }                 // now, once the card is up (its rise takes 0.38 s of real time, whatever the playing speed), and once more when the board has settled
      else chips = true;
      window.ASKINFO.catch = { n:opts.length, chips }; }
    const cOne = opts.some(o => plain(MX(o.t)).length > 60), cRows = cOne ? opts.length : Math.ceil(opts.length / 2);     // chips sit two to a row unless a phrase is a whole sentence
    const cAll = ccard ? [...ccard.querySelectorAll("[data-seg]")] : [], cPos = o => { const k = cAll.findIndex(e => e.getAttribute("data-seg") === String(o.v)); return k < 0 ? 1e6 : k; }, cOpts = opts.slice().sort((a, b) => cPos(a) - cPos(b));   // the buttons in the card come in the order the phrases have in the question
    const chipsHTML = st => `<div class="ctc${cOne ? " one" : ""}">` + cOpts.map(o => `<button class="ctb${st.no[o.v] ? " no" : ""}${st.ok === o.v ? " ok" : ""}${st.last === o.v && !st.ok ? " last" : ""}" data-chip${st.no[o.v] || st.ok ? " disabled" : ` data-act="a" data-v="${esc(o.v)}"`}>${MX(o.t)}</button>`).join("") + `</div>`;
    /* how tall the card must be: options that are full sentences (MCQs outside Physics) need more room than short values.
       Count the text lines (about 30 characters fit one line of an option), add the prompt's second line and the "how sure" row of a bet. */
    const lines = opts.reduce((n, o) => n + Math.max(1, Math.ceil(plain(MX(o.t)).length / 30)), 0) + (plain(prompt).length > 40 ? 1 : 0) + (A.bet ? 2 : 0);
    const listed = !short && A.kind !== "tiles" && A.kind !== "catch" && A.kind !== "pick", tall = listed && lines >= 7 ? "xl" : listed && (lines >= 5 || opts.length >= 4) ? "l" : "";
    const body = st => A.kind === "tiles" ? tilesBody(opts, st) : A.kind === "catch" ? `<p class="cnote ctn">Tap one of the <b>${opts.length}</b> <span class="ctk">highlighted phrases</span> ${chips ? "in the question, or here:" : "in the question on the board."}</p>` + (chips ? chipsHTML(st) : "")
      : A.kind === "pick" && elBin && elBin.querySelector("[data-pick]") ? `<p class="cnote">${pickNote(opts) || "Tap it on the figure on the board."}</p>` : optsHTML(list, st, short ? "h qk" : tall ? "dn" : "");
    const nPk = A.kind === "pick" && elBin ? elBin.querySelectorAll(".pkm").length : 0;
    const lab = A.kind === "pick" ? (nPk ? `Tap one of the <b>${nPk}</b> <i class="lgr"></i> marked spots on the figure` : "Tap it on the figure") : A.kind === "catch" ? "" : A.kind === "tiles" ? "Tap a tile" : null;
    const MO = { ok:okO ? okO.v : null, all:opts.map(o => o.v), xp:A.xp || 10, wrong, wrongAny, hint:hintClip, onOk:onAns };
    await mcq(st => { mark(st); const o = { q:prompt, body:body(st), opts:list }; if (lab) o.label = lab; else if (A.kind === "catch") o.label = ""; if (A.kind === "catch" && chips) o.sz = cRows > 2 ? "xl" : "l"; else if (short || A.kind === "tiles" || A.kind === "catch" || A.kind === "pick") o.sz = "s"; else if (tall) o.sz = tall; return o; },
      MO);
    if (MO.revealed) finTone = "say";
    if (A.kind === "catch") { const els = tagged.slice(), card = ccard;         // the right phrase is green while Sir answers; then the buttons and the dimming go, and nothing in the question looks tappable any more
      const clear = () => { els.forEach(el => { if (el.classList.contains("ok")) el.classList.add("cok"); el.classList.remove("seg", "no", "last", "ok"); }); if (card) card.classList.remove("ctch"); };
      clear(); }                                // at once (Sir's praise has already been heard with the phrase green): a timer here could fire after the board is filed under Earlier boards, and the copy there would keep the buttons
    untag(); if (elBin) elBin.querySelectorAll(".pkm").forEach(g => g.remove());
  }
  if (A.kind === "slider") onAns();
  { const timed = board.filter(it => typeof it.at === "string" && /^ok:/.test(it.at)).map(it => (it._at = parseFloat(it.at.slice(3)) || 0, it));
    if (fin) { const run = timedRunner(timed, fin); await say(fin, { tone:finTone, head:finHead, onProg:run }); run(9); } else timed.forEach(applyItem); }
  window.ASKINFO = null; setSheet(null);
}

/* ---------- a lesson.json → a playable lesson ---------- */
/* The model answer on the end board ("end": {"answer": true}; rules/schema.md, rules version 2): the exam copy this lesson wrote, not typed
   again. Every board item that carries marks, in lesson order, as it was written (lines, points, tables, journal entries, accounts,
   drawings), with its marks, under its part's heading. A part (or a lesson without parts) that has an exam sheet shows the filled sheet
   instead; a part whose only answer is a slots sheet filled by an order ask shows that sheet. Then the total: "Marks: 4 of 4".
   part = the part keys the student chose to solve ("b" or "b,d"; null = the whole question): of an OR pair only the part the student did
   is shown. Everything is already written: no pen. */
function answerHTML(L, part){
  const secs = L.sections || [], P = partsOf(L), byId = {}, used = new Set(), groups = [];
  secs.forEach(s => s.scenes.forEach(sc => (sc.board || []).forEach(it => { if (it.id) byId[it.id] = it; })));
  let n = 0, figs = false;
  const chip = m => `<span class="mkr">✓ ${esc(String(m))}</span>`;
  const block = it => { const k = "ma" + (n++);
    if (it.type === "write") return `<div class="cln">${hw(k, MX(it.text), [COL[it.color] || "", it.size === "sm" ? "sm" : "", it.eq ? "eq" : "", it.wrap ? "wr" : ""].join(" "), true)}${it.mark ? chip(it.mark) : ""}</div>`;
    if (it.type === "fig") { figs = true; return `<div class="ansf" data-ansfig="${esc(it.fig)}"><div class="drws">${(L.figures && L.figures[it.fig]) || ""}</div>${it.mark ? `<div class="tbm">${chip(it.mark)}</div>` : ""}</div>`; }
    return typeof BOARDX !== "undefined" && BOARDX[it.type] ? BOARDX[it.type](L, it, k) : ""; };
  const sel = String(part || "").split(",").filter(Boolean), drop = new Set(P.filter(p => p.alt && sel.includes(p.key)).map(p => String(p.alt)));
  const plan = secs.map((_, i) => i).filter(i => { const k = secs[i].part == null ? null : String(secs[i].part), p = k == null ? null : P.find(x => x.key === k);
    return !p ? true : p.alt ? sel.includes(k) : !drop.has(k); });
  for (const i of plan) { const sec = secs[i];
    const key = P.length && sec.part != null ? String(sec.part) : "";
    let g = groups.find(x => x.key === key); if (!g) groups.push(g = { key, marked:[], sheets:[], slots:[], m:0, sm:0 });
    const ord = sec.scenes.map(sc => sc.ask).find(a => a && a.kind === "order");
    for (const sc of sec.scenes) for (const it of (sc.board || [])) {
      if (it.type === "sheet") { g.sheets.push(`<div class="sheetp">${hw("", esc(it.title || "Write it like this in the exam"), "sm")}`
          + (it.rows || []).map(([t, m]) => `<div class="srow">${hw("", MX(t), "pen2 eq")}${m != null && m !== "" ? chip(m) : ""}</div>`).join("") + `</div>`);
        (it.rows || []).forEach(r => { if (r[1] != null && r[1] !== "") g.sm += MVAL(r[1]); }); continue; }
      if (it.type === "slots") { if (ord) g.slots.push(`<div class="sheetp slt">${hw("", esc(it.title || "Write it like this in the exam"), "sm")}`
          + (ord.lines || []).map((l, j) => `<div class="srow sls"><span class="sln">${j + 1}</span>${hw("", MX(l.t), "pen2 eq")}</div>`).join("") + `</div>`); continue; }
      if (it.type === "mark" || (!it.mark && !it.answer)) continue;      // "answer": true puts an unmarked line of the copy (an opening or closing sentence, the line that names the case) into the model answer too
      if (it.mark) g.m += MVAL(it.mark);
      const tgt = it.type === "reveal" ? byId[it.ref] : it; if (!tgt || used.has(tgt)) continue;   // a table written row by row is shown once, whole, with the marks of every row
      used.add(tgt); g.marked.push(block(tgt)); }
  }
  let body = "", tot = 0;
  for (const g of groups) { const pieces = g.sheets.length ? g.sheets : g.marked.length ? g.marked : g.slots; if (!pieces.length) continue;
    const p = g.key ? P.find(x => x.key === g.key) : null; tot += g.sheets.length ? g.sm : g.marked.length ? g.m : 0;
    if (p) body += `<div class="slab sb"><span>${esc(p.label)}${p.title ? " " + esc(p.title) : ""}${p.marks != null ? " · " + esc(String(p.marks)) + (+p.marks === 1 ? " mark" : " marks") : ""}</span></div>`;
    body += pieces.join(""); }
  if (!body) return "";
  const of = L.marks != null && L.marks !== "" ? MVAL(L.marks) : null;
  const d = document.createElement("div");
  d.innerHTML = `<div class="ansb"><div class="ansh">Model answer</div>${body}${tot ? `<div class="anst">Marks: <b>${fmtM(tot)}${of ? " of " + fmtM(of) : ""}</b></div>` : ""}</div>`;
  d.querySelectorAll(".h, .hc").forEach(el => { el.classList.remove("h", "hc"); el.classList.add("on"); });
  d.querySelectorAll("[data-w], [data-id], [data-act], [data-figname], [data-fig], [data-pick]").forEach(el => ["data-w", "data-id", "data-act", "data-figname", "data-fig", "data-pick"].forEach(a => el.removeAttribute(a)));
  if (figs) { catchUp(L, secs.length);                                  // a marked figure is shown as the lesson left it
    d.querySelectorAll("[data-ansfig]").forEach(box => { const on = FIGSTATE[box.dataset.ansfig];
      box.querySelectorAll("[data-p]").forEach(el => { const ks = el.getAttribute("data-p").split(/\s+/); if (on ? !ks.some(x => on.has(x)) : !el.hasAttribute("data-on")) el.remove(); }); }); }
  return d.innerHTML;
}
function endHTML(L, p, part){
  const e = L.end || {};
  return hwOn(MX(e.title || "You solved this yourself!"), "b") + (e.figure && L.figures && L.figures[e.figure] ? `<div class="tank">${L.figures[e.figure]}</div>` : "")
    + (e.answer ? answerHTML(L, part) : "")
    + (L.remember || []).map((t, i) => hwOn(`${i + 1}. ` + MX(t), (i % 2 ? "g sm" : "sm") + " erem wait wr").replace('class="hw on ', 'class="hw ')).join("")
    + (e.card && e.card_at != null ? hwOn(MX(e.card), "b sm erem wait wr").replace('class="hw on ', 'class="hw ') : "")   // a challenge or tip, written as Sir says it
    + `<div class="xpl"><b>${p.xp || 0} XP</b> in this question</div>`;
}
/* The remember points are written one by one while Sir says the end line: point i at end.remember_at[i] (sentence index + fraction,
   like "ok:N.F" timings), by default spread over the sentences after the first. Their room is kept, so nothing below them moves.
   Returns an onProg runner; run(2) writes every point that is left (no end line, or the student tapped on). */
function endProg(L, clip){
  const els = [...document.querySelectorAll(".erem.wait")], so = sentStarts(clip ? (CAP[clip] || "") : ""), n = so.length;
  const npt = (L.remember || []).length, cardAt = L.end && L.end.card != null && L.end.card_at != null ? [L.end.card_at] : [];
  const at = ((L.end && L.end.remember_at) || Array.from({ length:npt }, (_, i) => n > 1 ? 1 + i * (n - 1) / npt : i * .3)).concat(cardAt);
  const thr = a => { const k = Math.floor(a), fr = a - k; if (!clip || k >= n) return 1; const a0 = so[k], b0 = k + 1 < n ? so[k + 1] : 1; return a0 + fr * (b0 - a0); };
  const list = els.map((el, i) => ({ el, t:thr(+at[i] || 0) }));
  let back = 0;
  return f => { let last = null; for (const x of list) if (x.el.classList.contains("wait") && f >= x.t - 0.004) { x.el.classList.remove("wait"); x.el.classList.add("on"); last = x.el; }
    if (last) ensure(last);                                             // under a long model answer the points are further down: the board follows them
    if (f >= 2 && !back) back = setTimeout(ansTop, 900); };          // only after Sir's last word (f = 2: the line has finished)
}
/* when Sir has finished the end line (every point is written by then), the board glides back up so the model answer starts at the top of the view (under a pinned
   figure, if there is one): the verdict and the opening lines are what a teacher reads first; the points stay one swipe below */
function ansTop(){
  if (!elBoard || !elBin || !LIVE) return;
  const a = elBin.querySelector(".ansb"); if (!a) return;
  const fig = elBin.querySelector(":scope > .figw, :scope > .tank"), br = elBoard.getBoundingClientRect();
  const y0 = a.getBoundingClientRect().top - br.top + elBoard.scrollTop - binTop();
  LIVEMIN = 0; LIVEY = Math.max(0, Math.min(y0 - (fig ? fig.offsetHeight + 10 : 8), maxY())); follow();
}
/* Parts of a long question (lesson.json "parts", each section's "part"): the student may solve all of them or only one.
   Sections without a "part" are the shared opening (read the question, Given): they always play. A part that needs an earlier
   part's result starts, when played alone, with its carry-over: the results it takes over, written on the board, and Sir's one line. */
function partsOf(L){ return (L.parts || []).map(p => ({ key:String(p.key), label:p.label || "(" + p.key + ")", title:p.title || "", marks:p.marks, alt:p.alt || null,
  carry:p.carry || [], first:(L.sections || []).findIndex(s => String(s.part) === String(p.key)) })); }
function planOf(L, part){
  const secs = L.sections || [], P = partsOf(L), alts = new Set(P.filter(p => p.alt).map(p => p.key));
  return secs.map((s, i) => i).filter(i => { const k = secs[i].part == null ? null : String(secs[i].part);
    return k == null || (part ? String(part).split(",").includes(k) : !alts.has(k)); });       // part: one key or several, "b,d"       // "all": every part except the OR alternatives
}
function carryHTML(L, p){
  return brk("carry", "Carried over") + p.carry.map((t, i) => hw("carry", MX(t), "b", true)).join("");
}
/* "I solved it": the student checks their own copy against the lesson's exam copy, line by line. The steps are the board items that
   carry marks (lines, points, tables, accounts, drawings), in the order of a full run, so the check always matches the copy Sir writes. */
const MVAL = m => { m = String(m).trim(); const t = { "¼":.25, "½":.5, "1½":1.5, "2½":2.5, "3½":3.5 }; if (t[m] != null) return t[m];
  if (/^\d+(\.\d+)?$/.test(m)) return +m; return m.split("+").reduce((a, x) => a + (t[x.trim()] != null ? t[x.trim()] : +x.trim() || 0), 0); };
/* How each line is marked (the teachers' second review, 22 December 2026; rules/teacher-review.md R13):
   - an MCQ or assertion–reason answer ("Answer: (C) …", "Correct option: (C) …", "Ans. D.", or "check": "mcq") is all or nothing,
     and the letter alone earns the mark: two choices, never a half;
   - any other line is right or wrong: a formula written halfway earns 0, so there is no "half / wrong" choice;
   - part marks only where they are named: a line's "half": "<what earns half>", or a headed point (the heading without its
     explanation earns half its marks: "Heading only"). "half": false turns that off. Keep a "half" label to 2 or 3 words.
   The short label shows the line's own maths on one line (a matrix as [a b; c d]), cut with … by the screen, never by the code. */
const MCQA = /^\s*(?:[Aa]ns(?:wer)?\.?|[Cc]orrect [Oo]ption)\s*[:.]?\s*\(?([A-D])[).]/;     // capital letters only: "Answer: (a) …" is a part, not an option
const shortMX = t => MX(String(t || "").replace(/\\(mat|det)\{([^{}]*)\}/g, (m, w, b) => (w === "det" ? "|" : "[") + b.split(";").map(r => r.split(",").map(c => c.trim()).join(" ")).join("; ") + (w === "det" ? "|" : "]")));
/* the sections a copy check covers: the main run, with each OR alternative the student wrote (alts: part keys) in place of its partner */
function checkPlan(L, alts){
  const secs = L.sections || [], P = partsOf(L), on = new Set((alts || []).map(String)), drop = new Set(P.filter(p => p.alt && on.has(p.key)).map(p => String(p.alt)));
  return secs.map((_, i) => i).filter(i => { const k = secs[i].part == null ? null : String(secs[i].part), p = k == null ? null : P.find(x => x.key === k);
    return !p ? true : p.alt ? on.has(k) : !drop.has(k); });
}
function copySteps(L, only){
  const secs = L.sections || [], ids = {}, out = [];
  secs.forEach(s => s.scenes.forEach(sc => (sc.board || []).forEach(it => { if (it.id) ids[it.id] = it; })));
  const name = it => it.title || ({ table:"the table", journal:"the journal entry", account:"the account", draw:"the drawing", fig:"the diagram" })[it.type] || "this part";
  /* a line that starts with "=" carries on the line above: in the check it gets that line's left side back ("|A| = −22", not "= −22").
     The left side is taken from the last written line with "=" in the same section, when it is short and not a sentence ("Let p = …"). */
  const lhsOf = t => { const m = /^\s*(?:[∴∵]\s*)?([^=]{1,18}?)\s*=(?!=)/.exec(String(t || "")); return m && !/^[A-Za-z]{3,}\s/.test(m[1]) && !/[,:;]$/.test(m[1].trim()) ? m[1].trim() : null; };
  for (const i of (only || planOf(L, null))) { let lhs = null; for (const sc of secs[i].scenes) for (const it of sc.board || []) {
    if (it.type === "write" && !/^\s*[=(]/.test(it.text || "") && /=/.test(it.text || "")) lhs = lhsOf(it.text);   // a bracketed side note "( … )" is not the line the working carries on from
    if (!it.mark || it.type === "mark") continue; let full, short, kind = "line", letter = null, half = null;
    if (it.type === "write") { const t = it.check_text || (/^\s*=/.test(it.text || "") && lhs ? lhs + " " + String(it.text).trim() : it.text); full = MX(t); short = shortMX(t);   // "check_text": what the check shows when the mark stands for more than this one line ("The three equations: …")
      const a = MCQA.exec(it.text || ""); if (it.check === "mcq" || (a && it.check !== "line")) { kind = "mcq"; letter = a ? a[1].toUpperCase() : null; } }
    else if (it.type === "point") { full = (it.head ? `<b class="ph">${it.n ? esc(String(it.n)) + " " : ""}${MX(it.head)}</b>` : (it.n ? esc(String(it.n)) + " " : "")) + MX(it.text || ""); short = shortMX(it.head || it.text || ""); }   // the heading on its own line, then its explanation
    else if (it.type === "reveal") { const r = ids[it.ref] || {}; short = esc(name(r) + ": " + (it.rows || []).join(", ")); full = MX(name(r)) + ` <small>(${esc((it.rows || []).join(", "))})</small>`; }
    else { short = esc(name(it)); full = MX(name(it)); }
    const m = MVAL(it.mark), hv = m / 2;
    if (kind !== "mcq" && it.half !== false && hv >= .5 && Math.abs(hv * 2 - Math.round(hv * 2)) < 1e-9) {
      if (typeof it.half === "string" && it.half.trim()) half = { t:esc(it.half.trim()), v:hv };
      else if (it.type === "point" && it.head && it.text) half = { t:"Heading only", v:hv }; }
    out.push({ m, short, full, kind, letter, half });
  } }
  return out;
}
function makeLesson(L){
  const secs = L.sections || [], P = partsOf(L), MS = copySteps(L);
  // the answer check's few lines: recorded once for every lesson (pipeline/voice-common, added by build.py); these words are the fallback when that recording is missing
  const T = (id, hi, en) => { if (!CAP[id]) { CAP[id] = hi; if (typeof EN !== "undefined") EN[id] = en; } };
  T("mm_intro", "Apni copy se milao: har line ke liye batao, tumne likhi thi ya nahi.", "Match your copy: for each line, say whether you wrote it.");
  T("m_done", "Ho gaya. Ye rahe tumhare marks.", "Done. Here are your marks.");
  T("mx", "Is line par mark hai: exam me ise zaroor likhna.", "This line carries marks: always write it in the exam.");
  T("mm_mcq", "Sahi option chuna tha? Sirf letter likha ho, tab bhi poora mark milta hai.", "Did you choose the right option? The letter alone earns the full mark.");
  T("mm_or", "Is part me OR tha. Tumne kaunsa solve kiya?", "This part had an OR. Which one did you solve?");
  const orPairs = P.filter(p => p.alt).map(b => [P.find(x => x.key === String(b.alt)), b]).filter(([a]) => a);
  const nMax = Math.max(MS.length, ...orPairs.map(([, b]) => copySteps(L, checkPlan(L, [b.key])).length));
  for (let i = 0; i < nMax; i++) T("ms_" + i, `Line ${i + 1}: kya tumhari copy me ye hai?`, `Line ${i + 1}: is this in your copy?`);
  const carry = key => async () => { const p = P.find(x => x.key === String(key)); if (!p || !p.carry.length) return;
    setStage(Math.max(0, p.first)); flush(); setSheet(null); ++SCN; setBoard(carryHTML(L, p));
    show("carry"); if (CAP["p_" + p.key]) await say("p_" + p.key); else await wait(1800); };
  /* a part the student says they already know: Sir shows that part's answer lines; "Yes, it matches" moves on, "No, teach me" plays the part */
  const checkPart = key => async () => { const p = P.find(x => x.key === String(key)); if (!p) return "ok";
    const steps = copySteps(L, secs.map((s, i) => i).filter(i => String(secs[i].part) === p.key)); if (!steps.length) return "ok";
    setStage(Math.max(0, p.first)); flush(); setSheet(null); ++SCN;
    setBoard(brk("chk", `${esc(p.label)} ${esc(p.title || "")} · the answer`) + steps.map(s => `<div class="cln">${hw("chk", s.full, "g wr", true)}<span class="mkr h" data-w="chk">✓ ${fmtM(s.m)}</span></div>`).join(""));
    show("chk"); window.ASKINFO = { scene:"check-" + p.key, kind:"mcq", ok:"ok", wrong:["teach"] };
    setSheet({ q:`${MX(p.label)}: does your answer match?`, label:"Check your copy", sz:"s", body:optsHTML([["ok", "Yes, it matches"], ["teach", "No, teach me"]], {}, "h qk") });
    if (CAP.g_chk) sayBg("g_chk");
    const v = await askV(["ok", "teach"]); stopLine(); window.ASKINFO = null; setSheet(null); if (v === "ok") addXP(5); return v; };
  const scenes = secs.map((sec, i) => async jump => {
    setStage(i); flush(); setSheet(null); ++SCN; REF = REF || {};
    if (i === 0 || jump || !Object.keys(FIGSTATE).length) catchUp(L, i);
    setBoard(sectionHTML(L, sec)); initFigs();
    for (let j = 0; j < sec.scenes.length; j++) await playScene(L, sec, sec.scenes[j], j);
  });
  return { id:L.id, title:L.title || "Question", src:srcLine(L), marks:L.marks || "", qtxt:qPlain(L), paper:() => paperHTML(L), intro:CAP.intro ? "intro" : null,
    hookT:(L.hook && L.hook.title) || srcLine(L), hook:(L.hook && L.hook.text) || "Let's solve this one together, step by step.", blurb:"",
    STAGES:secs.map(s => s.title || ""), STEPS:secs.map(s => s.scenes.map(sc => sc.title || "")), WORDS:L.words || [], scenes, MS, noCheck:!MS.length, mxLine:i => "mx",
    msLine(i){ const s = this.MS[i]; return s && s.kind === "mcq" && CAP.mm_mcq ? "mm_mcq" : "ms_" + i; },
    orPairs, msFor:alts => copySteps(L, checkPlan(L, alts)),
    parts:P, plan:part => planOf(L, part), carry, checkPart, partOf:i => secs[i] && secs[i].part != null ? String(secs[i].part) : null,
    remember:(L.remember || []).map(MX), endLine:CAP.end ? "end" : null, endProg:clip => endProg(L, clip), endCard:(L.end && L.end.card) ? MX(L.end.card) : null, endBoard:(p, part) => endHTML(L, p, part) };
}
