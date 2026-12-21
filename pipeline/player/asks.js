/* ================= more ask kinds (pipeline/rules/schema.md, "More ask kinds") =================
   Board items: copy (a student's written answer), students (two answers side by side), slots (an empty exam sheet),
   circuit (a live resistor circuit), prism (a live prism with a ray the student drags).
   Asks: examine (mark a copy), order (write the exam lines in order), sort (cards into boxes), estimate (guess first),
   circuit (build it), aim (aim the ray), lightning (true/false round), two (an mcq over a "students" item: plain mcq),
   and any mcq with "bet": true (choose how sure you are).
   Every ask here publishes window.ASKPLAN(which): the taps, drags and slides of a "right" or a "wrong" answer, which
   test.js and record.js carry out (record.js with the finger dot). Actions: {tap:sel} | {slide:sel, to} | {drag:sel, pts:[[fx,fy]…]}. */
const BOARDX = {}, ASKX = {};
const lastIn = sel => { const a = elBin ? elBin.querySelectorAll(sel) : []; return a.length ? a[a.length - 1] : null; };
const shk = el => { if (!el) return; el.classList.remove("shk"); void el.offsetWidth; el.classList.add("shk"); };
const clipOr = (id, alt) => CAP[id] ? id : alt || (CAP.g_wrong ? "g_wrong" : null);   // a wrong choice with no nudge of its own: the ask's hint, else the line every lesson shares

/* ---------- board items ---------- */
BOARDX.copy = (L, it, k) => `<div class="cpy hc" data-w="${k}"><div class="cpyh">${esc(it.who ? it.who + "’s answer" : "A student’s answer")}</div>`
  + (it.lines || []).map((t, i) => `<div class="cpl">${hwOn(MX(t), "sm cpt", .3 + i * .7)}<span class="cpm" data-mk="${i}"></span></div>`).join("") + `</div>`;
BOARDX.students = (L, it, k) => `<div class="stu hc" data-w="${k}">` + (it.students || []).map((s, j) => `<div class="stc"><b>${esc(s.name || "")}</b>`
  + (s.lines || []).map((t, i) => hwOn(MX(t), "sm", .3 + j * 1.4 + i * .7)).join("") + `</div>`).join("") + `</div>`;
BOARDX.slots = (L, it, k) => `<div class="sheetp slt hc" data-w="${k}">${hw("", esc(it.title || "Write it like this in the exam"), "sm")}`
  + Array.from({ length:it.n || 4 }, (_, i) => `<div class="srow sls" data-slot="${i}"><span class="sln">${i + 1}</span></div>`).join("") + `</div>`;
BOARDX.circuit = (L, it, k) => { const st = it.start || (it.R || []).map(() => "s");
  return `<div class="cir hc" data-w="${k}" data-cir='${esc(JSON.stringify({ V:it.V, R:it.R, start:st }))}'><svg class="cirs" viewBox="0 0 320 196" role="img" aria-label="Circuit">${cirSVG(it.V, it.R, st)}</svg></div>`; };
BOARDX.prism = (L, it, k) => { const D = { A:it.A || 60, n:it.n || 1.5, i:it.i || 30, graph:it.graph !== false };
  return `<div class="prz hc" data-w="${k}" data-prz='${esc(JSON.stringify(D))}'><svg class="przs" data-aim viewBox="0 0 340 236" role="img" aria-label="Prism with a ray">${przSVG(D, D.i, {})}</svg>`
    + (D.graph ? `<svg class="przg" viewBox="0 0 320 92" aria-label="Deviation against the angle of incidence">${przGraph({}, null, przScale(D))}</svg>` : "") + `</div>`; };

/* ---------- the circuit: series resistors along the top wire, parallel ones as rungs on the right ---------- */
function cirCalc(V, R, pos){ const s = R.filter((_, i) => pos[i] === "s"), p = R.filter((_, i) => pos[i] === "p");
  const Rt = s.reduce((a, b) => a + b, 0) + (p.length ? 1 / p.reduce((a, b) => a + 1 / b, 0) : 0); return { Rt, I:Rt ? V / Rt : 0 }; }
function cirSVG(V, R, pos){
  const s = R.filter((_, i) => pos[i] === "s"), p = R.filter((_, i) => pos[i] === "p"), { Rt, I } = cirCalc(V, R, pos), top = 40, bot = 160, xl = 36;
  const sx = s.map((_, i) => 86 + i * 58), p0 = 86 + s.length * 58 + (s.length ? 0 : 34) /* no series resistor: rungs clear of the battery label */, px = p.map((_, i) => p0 + i * 60), xr = p.length ? px[px.length - 1] : 292;
  const box = (x, y, v, vert) => vert ? `<rect class="cirr" x="${x - 11}" y="${y - 24}" width="22" height="48" rx="4"/><text class="cirt" x="${x + 15}" y="${y + 6}">${v} Ω</text>`
    : `<rect class="cirr" x="${x - 24}" y="${y - 11}" width="48" height="22" rx="4"/><text class="cirt" x="${x - 16}" y="${y - 17}">${v} Ω</text>`;
  const open = !Rt, ok = Math.round(I * 100) / 100, sp = open ? 0 : Math.max(.35, 2.4 / I);
  /* nothing connected: the top wire is broken (an open circuit), never a closed bare loop, which would be a short circuit */
  const path = open ? `M${xl} ${bot} L${xl} ${top} L150 ${top} M176 ${top} L${xr} ${top} L${xr} ${bot} L${xl} ${bot}` : `M${xl} ${bot} L${xl} ${top} L${xr} ${top} L${xr} ${bot} L${xl} ${bot}`,
    rungs = px.slice(0, -1).map(x => `M${x} ${top} L${x} ${bot}`).join(" ");
  return `<path class="cirw" d="${path} ${rungs}"/>` + (open ? "" : `<path class="cirf" style="animation-duration:${sp}s" d="${path} ${rungs}"/>`)
    + `<rect x="${xl - 13}" y="${(top + bot) / 2 - 16}" width="26" height="32" fill="#fff"/><line class="cirb1" x1="${xl - 13}" y1="${(top + bot) / 2 - 6}" x2="${xl + 13}" y2="${(top + bot) / 2 - 6}"/><line class="cirb2" x1="${xl - 7}" y1="${(top + bot) / 2 + 5}" x2="${xl + 7}" y2="${(top + bot) / 2 + 5}"/><text class="cirt" x="${xl + 16}" y="${(top + bot) / 2 + 6}">${V} V</text>`
    + sx.map((x, i) => box(x, top, s[i])).join("") + px.map((x, i) => box(x, 100, p[i], 1)).join("")
    + (open ? `<circle cx="150" cy="${top}" r="3.5" class="cirw" fill="#fff"/><circle cx="176" cy="${top}" r="3.5" class="cirw" fill="#fff"/>` : "")
    + `<circle cx="64" cy="${bot}" r="16" fill="#fff" class="cirw"/><text class="cirt" x="58" y="${bot + 7}">A</text><text class="cirm" x="${xl - 8}" y="${bot + 31}">${open ? "open circuit" : "I = " + ok + " A"}</text>`;   // the ammeter sits by the battery, before any junction: it reads the total current
}
/* ---------- the prism: exact refraction, ray in from the lower left; the student drags the ray's tail ---------- */
const V2 = { sub:(p, q) => [p[0] - q[0], p[1] - q[1]], add:(p, q) => [p[0] + q[0], p[1] + q[1]], mul:(p, k) => [p[0] * k, p[1] * k], dot:(p, q) => p[0] * q[0] + p[1] * q[1],
  nor:p => { const h = Math.hypot(p[0], p[1]); return [p[0] / h, p[1] / h]; }, rot:(v, a) => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)] };
function przGeo(A){ const r = Math.PI / 180, h = 190, a = [170, 26], half = h * Math.tan(A / 2 * r), b = [170 - half, 26 + h], c = [170 + half, 26 + h];
  const P = V2.add(a, V2.mul(V2.sub(b, a), .55)), tAB = V2.nor(V2.sub(b, a)); let nIn = V2.nor([-tAB[1], tAB[0]]); if (V2.dot(nIn, V2.sub(c, P)) < 0) nIn = V2.mul(nIn, -1);
  const tAC = V2.nor(V2.sub(c, a)); let mOut = V2.nor([tAC[1], -tAC[0]]); if (V2.dot(mOut, V2.sub(b, a)) > 0) mOut = V2.mul(mOut, -1); return { a, b, c, P, nIn, mOut }; }
function przCalc(D, i){ const r = Math.PI / 180, G = przGeo(D.A), din = V2.rot(G.nIn, -i * r), r1 = Math.asin(Math.sin(i * r) / D.n), d1 = V2.rot(G.nIn, -r1);
  const den = d1[0] * (G.c[1] - G.a[1]) - d1[1] * (G.c[0] - G.a[0]), s = ((G.a[0] - G.P[0]) * (G.c[1] - G.a[1]) - (G.a[1] - G.P[1]) * (G.c[0] - G.a[0])) / den, Q = V2.add(G.P, V2.mul(d1, s));
  const r2 = Math.acos(Math.min(1, V2.dot(d1, G.mOut))), se = D.n * Math.sin(r2); let e = null, d2 = null;
  if (se < 1) { e = Math.asin(se); const tg = V2.nor(V2.sub(d1, V2.mul(G.mOut, V2.dot(d1, G.mOut)))); d2 = V2.add(V2.mul(G.mOut, Math.cos(e)), V2.mul(tg, Math.sin(e))); }
  return { G, din, Q, e:e == null ? null : e / r, d2, dev:e == null ? null : i + e / r - D.A }; }
const przTail = (D, i, len = 140) => { const c = przCalc(D, i), P = c.G.P, d = c.din;          // the tail stays inside the figure, so its grip can be seen and grabbed
  const lim = [d[0] > 0 ? (P[0] - 16) / d[0] : 1e9, d[1] > 0 ? (P[1] - 16) / d[1] : d[1] < 0 ? (P[1] - 220) / d[1] : 1e9]; return V2.sub(P, V2.mul(d, Math.min(len, ...lim))); };
function przSVG(D, i, pts, goal){ const c = przCalc(D, i), G = c.G, S = przTail(D, i), N = 36, f = n => n.toFixed(1);
  const done = goal && c.dev != null && Math.abs(i - goal.i) <= (goal.tol || 1.5);
  return `<polygon class="przp" points="${G.a} ${G.b} ${G.c}"/><text class="cirt" x="${G.a[0] - 26}" y="${G.a[1] + 6}">${D.A}°</text>`
    + `<line class="przn" x1="${f(G.P[0] - G.nIn[0] * N)}" y1="${f(G.P[1] - G.nIn[1] * N)}" x2="${f(G.P[0] + G.nIn[0] * N)}" y2="${f(G.P[1] + G.nIn[1] * N)}"/>`
    + `<line class="przn" x1="${f(c.Q[0] - G.mOut[0] * N)}" y1="${f(c.Q[1] - G.mOut[1] * N)}" x2="${f(c.Q[0] + G.mOut[0] * N)}" y2="${f(c.Q[1] + G.mOut[1] * N)}"/>`
    + `<line class="przl" x1="${f(S[0])}" y1="${f(S[1])}" x2="${f(G.P[0])}" y2="${f(G.P[1])}"/><line class="przl${done ? " par" : ""}" x1="${f(G.P[0])}" y1="${f(G.P[1])}" x2="${f(c.Q[0])}" y2="${f(c.Q[1])}"/>`
    + (c.d2 ? `<line class="przl" x1="${f(c.Q[0])}" y1="${f(c.Q[1])}" x2="${f(c.Q[0] + c.d2[0] * 130)}" y2="${f(c.Q[1] + c.d2[1] * 130)}"/>` : "")
    + `<circle class="przh" cx="${f(S[0])}" cy="${f(S[1])}" r="13"/>`; }
/* the graph's scale comes from this prism's own deviation over the range (fixed for the lesson, so dots never jump) */
function przScale(D, rng){ const [a, b] = rng || [28, 75], ds = []; for (let k = a; k <= b; k++) { const d = przCalc(D, k).dev; if (d != null) ds.push(d); }
  const lo = Math.floor(Math.min(...ds) - 1), hi = Math.ceil(Math.max(...ds) + 1); return { a, b, lo, hi:Math.max(hi, lo + 6) }; }
function przGraph(pts, goal, S){ S = S || { a:25, b:75, lo:28, hi:54 }; const X = v => 26 + (v - S.a) / (S.b - S.a) * 284, Y = v => 80 - (Math.max(S.lo, Math.min(S.hi, v)) - S.lo) / (S.hi - S.lo) * 72;
  return `<line class="przga" x1="26" y1="80" x2="312" y2="80"/><line class="przga" x1="26" y1="6" x2="26" y2="80"/><text class="przgt" x="292" y="91">i →</text><text class="przgt" x="4" y="13">δ</text>`
    + Object.entries(pts).map(([k, v]) => `<circle class="przgd${goal && Math.abs(k - goal.i) <= (goal.tol || 1.5) ? " min" : ""}" cx="${X(+k).toFixed(1)}" cy="${Y(v).toFixed(1)}" r="3.2"/>`).join(""); }

/* ---------- asks ---------- */
ASKX.examine = async (A, sc, c) => {
  /* the student is the examiner. Every line of the copy carries two buttons, a tick and a cross: nothing hides behind a second tap (rules v2, R4) */
  const box = lastIn(".cpy"); if (!box) return {};
  const lines = A.lines || [], st = lines.map(() => ""), want = lines.map(l => l.ok ? "t" : "x"), marks = [...box.querySelectorAll("[data-mk]")];
  const BT = [["t", "✓", "right"], ["x", "✗", "wrong"]], done = `<button class="btn" data-act="done">Done marking</button>`;
  marks.forEach((m, i) => { m.className = "cpm two"; m.innerHTML = BT.map(([k, ch, w]) => `<button class="cpb ${k}" data-act="mk" data-v="${i}:${k}" aria-pressed="false" aria-label="Line ${i + 1} is ${w}">${ch}</button>`).join(""); });
  const paint = () => marks.forEach((m, i) => { m.classList.toggle("set", !!st[i]); m.querySelectorAll(".cpb").forEach(b => { const on = b.classList.contains(st[i] || "-"); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }); });
  setSheet({ q:c.prompt, label:"Mark each line: ✓ right or ✗ wrong", sz:"s", body:done }); paint(); box.classList.add("live"); ensure(box);
  /* the test's wrong answer: every line ticked (so the nudge for the line that is really wrong plays); if every line is right, line 1 crossed */
  window.ASKPLAN = which => { const tgt = which !== "wrong" ? want : want.includes("x") ? lines.map(() => "t") : want.map((t, i) => i ? t : "x");
    return tgt.map((t, i) => st[i] === t ? null : { tap:`[data-act="mk"][data-v="${i}:${t}"]` }).filter(Boolean).concat([{ tap:'[data-act="done"]' }]); };
  let tries = 0, nudged = false; IDLE = idleT(15000);
  for (;;) { const a = await ask();
    if (a.act === "idle") { if (!nudged && c.idleClip) { nudged = true; await say(c.idleClip, { soft:true, tone:"hint" }); } continue; }
    if (a.act === "mk") { const [i, k] = String(a.v).split(":"); st[+i] = k; paint(); continue; }
    if (a.act !== "done") continue;
    if (st.some(s => !s)) { if (CAP.g_markall) say("g_markall", { soft:true, tone:"hint" }).catch(() => {}); else bubTone("hint", "Mark every line first: ✓ or ✗."); continue; }
    tries++; const bad = lines.map((_, i) => st[i] !== want[i] ? i : -1).filter(i => i >= 0);
    if (!bad.length) break;
    // the wrong line is NOT highlighted: Sir's nudge says what to rethink, the student finds the line (highlighting it and then saying "phir socho" gave it away)
    setSheet({ q:c.prompt, label:bad.length === 1 ? "One line is marked wrong: find it" : `${bad.length} lines are marked wrong: find them`, sz:"s", body:done });
    const cl = clipOr(sc.id + "_w" + bad[0], c.hintClip); if (cl) await say(cl, { soft:true, tone:"no" });
  }
  IDLE = null; box.classList.remove("live"); marks.forEach((m, i) => { m.className = "cpm " + st[i]; m.innerHTML = `<i class="cpf">${st[i] === "t" ? "✓" : "✗"}</i>`; });   // the marked copy stays on the board
  addXP(tries === 1 ? (A.xp || 15) : (A.xp || 15) / 2); c.onAns(); return {};
};
ASKX.order = async (A, sc, c) => {
  const box = lastIn(".slt"), L = A.lines || [], n = L.length, need = L.map((l, i) => l.needs || (i ? [i - 1] : [])), done = [];
  const SHUF = { 3:[2, 0, 1], 4:[2, 0, 3, 1], 5:[3, 0, 4, 1, 2] };                 // no line in its own place, and never simply reversed
  const sh = A.shuffle || SHUF[n] || L.map((_, i) => i).reverse();
  const sheet = () => setSheet({ q:c.prompt, sz:"l", label:done.length ? "Tap the next line" : "Tap the first line to write it",
    body:`<div class="ordc">${sh.filter(i => !done.includes(i)).map(i => `<button class="opt ordb" data-act="ord" data-v="${i}"><span class="hw sm">${MX(L[i].t)}</span></button>`).join("")}</div>` });
  sheet(); if (box) ensure(box);
  const next = d => L.findIndex((_, i) => !d.includes(i) && need[i].every(j => d.includes(j)));
  window.ASKPLAN = which => { if (which === "wrong") { const bad = sh.find(i => !done.includes(i) && need[i].some(j => !done.includes(j))); return bad == null ? [] : [{ tap:`[data-act="ord"][data-v="${bad}"]` }]; }
    const d = [...done], acts = []; for (let g = 0; g < 40 && d.length < n; g++) { const x = next(d); if (x < 0) break; acts.push({ tap:`[data-act="ord"][data-v="${x}"]` }); d.push(x); } return acts; };
  let errs = 0;
  for (;;) { const a = await ask(); if (a.act !== "ord") continue; const i = +a.v; if (done.includes(i)) continue;
    if (need[i].some(j => !done.includes(j))) { errs++; shk($a(`.card [data-act="ord"][data-v="${i}"]`)); const cl = clipOr(sc.id + "_w" + i, c.hintClip); if (cl) await say(cl, { soft:true, tone:"no" }); continue; }
    done.push(i); const row = box && box.querySelectorAll("[data-slot]")[done.length - 1];
    if (row) { row.insertAdjacentHTML("beforeend", hwOn(MX(L[i].t), "pen2 eq")); ensure(box); }
    if (done.length === n) break; sheet(); }
  setSheet({ q:c.prompt, sz:"s", label:"", body:"", done:`✓ All ${n} in order` });   // finished: a small card, so the board with the answer is in view
  addXP(errs ? (A.xp || 15) / 2 : (A.xp || 15)); c.onAns(); return {};
};
ASKX.sort = async (A, sc, c) => {
  /* the boxes come first and the cards under them: as cards move into the boxes, the pool below shrinks, so the boxes
     never move under the student's finger and the card keeps about the same height */
  const C = A.cards || [], bins = A.bins || ["Given", "To find"], put = C.map(() => -1); let sel = -1, errs = 0;
  const sheet = () => setSheet({ q:c.prompt, sz:"l", label:sel < 0 ? "Tap a card, then its box" : "Now tap its box",
    body:`<div class="srtb${bins.length > 2 ? " b3" : ""}" style="grid-template-columns:repeat(${bins.length},minmax(0,1fr))">${bins.map((b, j) => { const inn = C.map((x, i) => put[i] === j ? `<em class="chp ok">✓ ${MX(x.t)}</em>` : "").join("");
        return `<button class="bxn b${j % 3}${sel >= 0 ? " ready" : ""}" data-act="bin" data-v="${j}"><span>${esc(b)}</span><div class="bxi">${inn || `<i class="bxh">${sel >= 0 ? "Put it here" : "Empty"}</i>`}</div></button>`; }).join("")}</div>`
      + `<div class="srtc">${C.map((x, i) => put[i] < 0 ? `<button class="chp${sel === i ? " sel" : ""}" data-act="chip" data-v="${i}">${MX(x.t)}</button>` : "").join("")}</div>` });
  sheet();
  window.ASKPLAN = which => { const left = C.map((_, i) => i).filter(i => put[i] < 0); if (!left.length) return [];
    if (which === "wrong") { const i = left[0]; return [{ tap:`[data-act="chip"][data-v="${i}"]` }, { tap:`[data-act="bin"][data-v="${(C[i].bin + 1) % bins.length}"]` }]; }
    return left.flatMap(i => [{ tap:`[data-act="chip"][data-v="${i}"]` }, { tap:`[data-act="bin"][data-v="${C[i].bin}"]` }]); };
  for (;;) { const a = await ask();
    if (a.act === "chip") { sel = +a.v; sheet(); continue; }
    if (a.act !== "bin" || sel < 0) continue; const i = sel, j = +a.v; sel = -1;
    if (C[i].bin !== j) { errs++; sheet(); shk($a(`.card [data-act="chip"][data-v="${i}"]`)); const cl = clipOr(sc.id + "_w" + i, c.hintClip); if (cl) await say(cl, { soft:true, tone:"no" }); continue; }
    put[i] = j; sheet(); if (put.every(p => p >= 0)) break; }
  addXP(errs ? (A.xp || 10) / 2 : (A.xp || 10)); c.onAns(); return {};
};
ASKX.estimate = async (A, sc, c) => {
  const lo = +A.min || 0, hi = +A.max || 10, step = +A.step || 1, ans = +A.answer, close = A.close != null ? +A.close : step, unit = A.unit || "";
  let g = A.start != null ? +A.start : lo + Math.round((hi - lo) / 2 / step) * step, locked = false;
  const fmt = v => `${+(+v).toFixed(3)}${unit ? " " + unit : ""}`, pc = v => ((v - lo) / (hi - lo) * 100).toFixed(2);
  const ticks = Array.from({ length:5 }, (_, k) => lo + (hi - lo) * k / 4).map(v => `<span style="left:${pc(v)}%">${+v.toFixed(2)}</span>`).join("");
  const body = () => `<div class="est"><div class="estv"><span>${locked ? "You guessed" : "Your guess"}</span><b data-id="estv">${fmt(g)}</b>${locked ? `<span>Answer</span><b class="g">${fmt(ans)}</b>` : ""}</div>`
    + `<div class="slw estw"><input type="range" class="sl" data-act="slide" min="${lo}" max="${hi}" step="${step}" value="${g}" aria-label="Your guess"${locked ? " disabled" : ""}>${locked ? `<i class="estp" style="left:${pc(ans)}%"></i>` : ""}</div><div class="estt">${ticks}</div></div>`
    + (locked ? "" : `<button class="btn" data-act="lock">Lock my guess</button>`);
  setSheet({ q:c.prompt, label:"Drag to guess", body:body() });
  SLIDE = v => { g = +v; const e = $a('[data-id="estv"]'); if (e) e.textContent = fmt(g); };
  window.ASKPLAN = which => [{ slide:'.card [data-act="slide"]', to:which === "wrong" ? lo : ans }, { tap:'[data-act="lock"]' }];
  for (;;) { const a = await ask(); if (a.act === "lock") break; }
  const near = Math.abs(g - ans) <= close + 1e-9;
  SLIDE = null; locked = true; setSheet({ q:c.prompt, label:"", body:body(), done:`<span class="${near ? "" : "nt"}">Your guess ${fmt(g)} · Answer ${fmt(ans)}</span>` });
  addXP(near ? (A.xp || 10) : (A.xp || 10) / 2); c.onAns();
  // a guess that was far off is never "Correct!": the bubble's heading is the answer itself (rules v2, R1)
  return near ? { clip:c.okClip } : { clip:clipOr(sc.id + "_far", c.okClip), tone:"say", head:"Answer: " + fmt(ans) };
};
ASKX.circuit = async (A, sc, c) => {
  const box = lastIn(".cir"); if (!box) return {};
  const D = JSON.parse(box.dataset.cir), R = D.R, pos = (box._pos || D.start).slice(), goal = A.goal || {}, NM = { s:"in a line", p:"side by side", o:"not used" }, nx = p => p === "s" ? "p" : p === "p" ? "o" : "s";
  const hit = st => { const r = cirCalc(D.V, R, st); return goal.I != null ? Math.abs(r.I - goal.I) < .005 : goal.R != null ? Math.abs(r.Rt - goal.R) < .005 : false; };
  const all = []; (function rec(i, cur){ if (i === R.length) { all.push(cur.slice()); return; } for (const p of ["s", "p", "o"]) { cur[i] = p; rec(i + 1, cur); } })(0, []);
  const target = () => all.filter(hit).sort((x, y) => x.filter((p, i) => p !== pos[i]).length - y.filter((p, i) => p !== pos[i]).length)[0];
  const draw = () => { box._pos = pos; box.querySelector(".cirs").innerHTML = cirSVG(D.V, R, pos); };
  const sheet = () => setSheet({ q:c.prompt, label:"Tap a resistor to move it", sz:"s", body:`<div class="cirb">${R.map((r, i) => `<button class="opt cirk" data-act="pos" data-v="${i}"><span class="hw sm">${r} Ω</span><small>${NM[pos[i]]}</small></button>`).join("")}</div>` });
  draw(); sheet(); ensure(box);
  window.ASKPLAN = which => { if (which === "wrong") return []; const t = target(), acts = []; if (!t) return acts;
    t.forEach((p, i) => { let q = pos[i], k = 0; while (q !== p && k++ < 3) { q = nx(q); acts.push({ tap:`[data-act="pos"][data-v="${i}"]` }); } }); return acts; };
  let nudged = false, self = true; IDLE = idleT(15000);
  while (!hit(pos)) { const a = await ask();
    if (a.act === "idle") { if (!nudged && c.idleClip) { nudged = true; await say(c.idleClip, { soft:true, tone:"hint" }); continue; }
      continue; }                                                                            // never answered for the student: Sir nudges once, then waits
    if (a.act !== "pos") continue; const i = +a.v; pos[i] = nx(pos[i]); draw(); sheet(); }
  IDLE = null; addXP(self ? (A.xp || 15) : (A.xp || 15) / 2); c.onAns(); return {};
};
ASKX.aim = async (A, sc, c) => {
  /* The student drags the ray's tail. The ask finishes when they let go near the goal, and only after the graph has dots on
     both sides of it (goal - 3 or less, goal + 3 or more), so they see the deviation fall and rise again: the minimum is found, not told. */
  const box = lastIn(".prz"); if (!box) return {};
  const D = JSON.parse(box.dataset.prz), sv = box.querySelector(".przs"), gr = box.querySelector(".przg"), goal = A.goal || { i:45, tol:1.5 }, tol = goal.tol || 1.5, [lo, hi] = A.range || [28, 75];
  let i = box._i || D.i; const pts = box._pts || {}, SC = przScale(D, [lo, hi]); let reached = false, self = true, nudged = false, told = false;
  const near = () => Math.abs(i - goal.i) <= tol, keys = () => Object.keys(pts).map(Number), explored = () => keys().some(k => k <= goal.i - 3) && keys().some(k => k >= goal.i + 3);
  const draw = () => { const r = przCalc(D, i); box._i = i; box._pts = pts; if (r.dev != null) pts[Math.round(i)] = r.dev; const g = reached ? goal : null;   // green only once found: no hint while dragging
    sv.innerHTML = przSVG(D, i, pts, g); if (gr) gr.innerHTML = przGraph(pts, g, SC);
    const set = (id, t) => { const e = $a(`[data-id="${id}"]`); if (e) e.textContent = t; };
    set("pi", Math.round(i) + "°"); set("pe", r.e == null ? "–" : r.e.toFixed(1) + "°"); set("pd", r.dev == null ? "–" : r.dev.toFixed(1) + "°"); };
  const finish = () => { if (reached) return; reached = true; i = goal.i; draw(); answer({ act:"goal" }); };
  setSheet({ q:c.prompt, label:`Drag the <i class="lgr"></i> ring at the start of the ray, both ways`, sz:"s", body:`<div class="przr"><span>i <b data-id="pi"></b></span><span>e <b data-id="pe"></b></span><span>δ <b data-id="pd"></b></span></div>` });
  draw(); box.classList.add("live"); ensure(box);
  const fromPt = (x, y) => { const r = sv.getBoundingClientRect(), p = [(x - r.left) / r.width * 340, (y - r.top) / r.height * 236], G = przGeo(D.A), din = V2.nor(V2.sub(G.P, p));
    const ang = Math.acos(Math.max(-1, Math.min(1, V2.dot(din, G.nIn)))) * 180 / Math.PI; return Math.max(lo, Math.min(hi, Math.round(ang))); };
  let drag = false;
  const down = e => { if (reached) return; drag = true; try { sv.setPointerCapture(e.pointerId); } catch (x) {} move(e); };
  const move = e => { if (!drag || reached) return; const k = fromPt(e.clientX, e.clientY); if (IDLE) IDLE.left = IDLE.ms; if (k !== i) { i = k; draw(); } };
  const up = () => { if (!drag) return; drag = false; if (reached || !near()) return;
    if (explored()) finish(); else if (!told) { told = true; if (c.hintClip) say(c.hintClip, { soft:true, tone:"hint" }).catch(() => {}); else if (CAP.g_aim) say("g_aim", { soft:true, tone:"hint" }).catch(() => {}); else bubTone("hint", "Thoda aage bhi le jao: dekho δ us taraf kya karta hai.", "Both ways"); } };
  sv.addEventListener("pointerdown", down); sv.addEventListener("pointermove", move); sv.addEventListener("pointerup", up); sv.addEventListener("pointercancel", up);
  const sweep = () => { const far = i <= goal.i ? Math.min(hi, goal.i + Math.max(12, goal.i - i)) : Math.max(lo, goal.i - Math.max(12, i - goal.i)), seq = []; let k = i;
    while (k !== far) { k += far > k ? 1 : -1; seq.push(k); } while (k !== goal.i) { k += goal.i > k ? 1 : -1; seq.push(k); } return seq; };
  window.ASKPLAN = which => { if (which === "wrong" || reached) return [];
    return [{ drag:".prz.live .przs", pts:sweep().map(k => { const t = przTail(D, k, 90); return [t[0] / 340, t[1] / 236]; }) }]; };
  IDLE = idleT(15000);
  for (;;) { const a = await ask(); if (a.act === "goal") break; if (a.act !== "idle") continue;
    if (!nudged && c.idleClip) { nudged = true; await say(c.idleClip, { soft:true, tone:"hint" }); continue; }
    continue; }                                                                              // never answered for the student: Sir nudges once, then waits
  IDLE = null; sv.removeEventListener("pointerdown", down); sv.removeEventListener("pointermove", move); sv.removeEventListener("pointerup", up); sv.removeEventListener("pointercancel", up); box.classList.remove("live");
  addXP(self ? (A.xp || 15) : (A.xp || 15) / 2); c.onAns(); return {};
};
ASKX.lightning = async (A, sc, c) => {
  /* a quick true / false round at the student's own pace: no timer, and nothing is ever answered for them.
     Each tap gets its verdict at once; after 15 s with no tap Sir nudges once (the ask's hint, else the line every lesson shares). */
  const C = A.cards || [], YES = ["Right!", "Exactly!", "Correct!", "Well done!", "Spot on!"]   /* English on screen, always */; let k = 0, score = 0;
  const body = () => `<div class="lgt"><div class="lgtc">${k < C.length ? MX(C[k].t) : `${score} / ${C.length}`}</div></div>`
    + (k < C.length ? `<div class="lgtb"><button class="opt" data-act="tf" data-v="0">✗ False</button><button class="opt" data-act="tf" data-v="1">✓ True</button></div>` : "");
  const sheet = () => setSheet({ q:c.prompt, label:k < C.length ? `True or false · ${k + 1} of ${C.length}` : "", body:body() });
  sheet();
  window.ASKPLAN = which => k >= C.length ? [] : which === "wrong" ? [{ tap:`[data-act="tf"][data-v="${C[k].true ? 0 : 1}"]` }] : C.slice(k).map(x => ({ tap:`[data-act="tf"][data-v="${x.true ? 1 : 0}"]` }));
  let nudged = false; IDLE = idleT(15000);
  try { for (;;) { const a = await ask();
      if (a.act === "idle") { if (!nudged && c.idleClip) { nudged = true; await say(c.idleClip, { soft:true, tone:"hint" }); } continue; }
      if (a.act !== "tf" || k >= C.length) continue;
      const ok = (a.v === "1") === !!C[k].true; if (ok) score++; const tr = !!C[k].true; k++; sheet();
      bubTone(ok ? "ok" : "no", ok ? YES[(k - 1) % YES.length] : "Not quite.", ok ? "+" + (A.xp_each || 5) + " XP" : "It was " + (tr ? "true" : "false")); if (k >= C.length) break; } }
  finally { IDLE = null; }
  setSheet({ q:c.prompt, label:"", body:body(), done:`<span class="${score === C.length ? "" : "nt"}">${score} of ${C.length} right</span>` }); addXP(score * (A.xp_each || 5)); c.onAns();
  return score === C.length ? {} : { tone:"say" };                                           // a round with a miss does not end on "Correct!"
};
ASKX.bet = async (A, sc, c) => {
  const BET = [["Sure", 2], ["Think so", 1], ["Guessing", .5]], st = { no:{}, ok:null, pick:null }; let tries = 0, forced = false;
  // sentence-length options need the taller, denser card (the "how sure" row takes two more lines); the size stays the same through the ask
  const lines = c.opts.reduce((n, o) => n + Math.max(1, Math.ceil(plain(MX(o.t)).length / 30)), 0) + (plain(c.prompt).length > 40 ? 1 : 0) + 2;
  const sz = c.short ? "" : lines >= 7 ? "xl" : lines >= 5 ? "l" : "", ocl = c.short ? "h qk" : sz ? "dn" : "";
  const sheet = () => setSheet({ q:c.prompt, sz, label:forced ? "One is left: tap it" : st.pick == null ? "Choose an answer" : "How sure are you?",
    body:optsHTML(c.list, st, ocl) + (st.pick != null && !st.ok ? `<div class="betr">${BET.map((b, i) => `<button class="opt betb" data-act="bet" data-v="${i}">${b[0]}</button>`).join("")}</div>` : "") });
  sheet();
  const okV = (c.opts.find(o => o.ok) || {}).v;
  window.ASKPLAN = which => { const w = c.opts.find(o => !o.ok && !st.no[o.v]); const v = which === "wrong" && w ? w.v : okV;
    return forced ? [{ tap:`.card [data-act="a"][data-v="${okV}"]` }] : [{ tap:`.card [data-act="a"][data-v="${v}"]` }, { tap:'[data-act="bet"][data-v="0"]' }]; };
  for (;;) { const a = await ask();
    if (a.act === "a") { if (st.no[a.v]) continue;
      if (forced) { if (a.v !== okV) continue; st.ok = okV; st.last = null; st.pick = null; forced = false; sheet(); c.onAns(); return { tone:"say" }; }   // the last one left: their tap, no bet, no XP, and not "Correct!"
      st.pick = a.v; sheet(); continue; }
    if (a.act !== "bet" || st.pick == null) continue; const [, k] = BET[+a.v], v = st.pick; tries++;
    if (v === okV) { st.ok = v; st.pick = null; const won = Math.round((A.xp || 10) * k / (tries > 1 ? 2 : 1));
      setSheet({ q:c.prompt, sz, label:`${BET[+a.v][0]} · ×${k} XP`, body:optsHTML(c.list, st, ocl) }); addXP(won); c.onAns(); break; }   // the chosen bet stays on the card
    st.no[v] = true; st.pick = null; sheet();
    if (+a.v === 0 && CAP[sc.id + "_sure"]) await say(sc.id + "_sure", { tone:"no" });              // sure and wrong: the short "so sure?" line first, then the nudge that names this option's mistake
    const cl = c.wrong[v] || clipOr("", c.hintClip); if (cl) await say(cl, { soft:true, tone:"no" });
    if (c.opts.filter(o => !st.no[o.v]).length === 1) { forced = true; st.last = okV; sheet(); } }   // only the right one is left: it glows and waits for the student's own tap (rules v2, R1)
  return {};
};

/* ---------- cell: tap the right cell of a grid (where an entry goes in a matrix or adj A, a Punnett square, a column of an account) ----------
   ask fields: rows, cols, ok: [row, col] (from 1), fill?: {"1,1": "4", …} cells already written, value?: what appears in the cell when found,
   label?: the small line that says what to tap, name?: written before the grid ("adj A ="), bracket?: "mat" | "det" | "none", rowh?/colh?: row and column heads, wrong?: [{cell:[r, c], say}] nudges */
ASKX.cell = async (A, sc, c) => {
  const R = +A.rows || 3, K = +A.cols || 3, ok = (A.ok || [1, 1]).join(","), fill = A.fill || {}, W = A.wrong || [], no = {}; let errs = 0, done = false;
  const cellHTML = (r, k) => { const kk = r + "," + k;
    if (fill[kk] != null) return `<span class="celf">${MX(fill[kk])}</span>`;
    if (done && kk === ok) return `<span class="celb ok">${MX(A.value != null ? A.value : "✓")}</span>`;
    return `<button class="celb${no[kk] ? " no" : ""}" data-act="cell" data-v="${kk}"${no[kk] || done ? " disabled" : ""} aria-label="Row ${r}, column ${k}"></button>`; };
  const grid = () => `<div class="celw">${A.name ? `<span class="celn">${MX(A.name)}</span>` : ""}<div class="cel ${A.bracket || "mat"}"><div class="celg" style="grid-template-columns:${A.rowh ? "auto " : ""}repeat(${K},minmax(38px,1fr))">`
    + (A.colh ? (A.rowh ? `<i></i>` : "") + A.colh.map(h => `<i class="ch">${MX(h)}</i>`).join("") : "")
    + Array.from({ length:R }, (_, r) => (A.rowh ? `<i class="rh">${MX(A.rowh[r] || "")}</i>` : "") + Array.from({ length:K }, (_, k) => cellHTML(r + 1, k + 1)).join("")).join("") + `</div></div></div>`;
  const sheet = () => setSheet({ q:c.prompt, sz:R > 2 ? "l" : "", label:done ? "" : (A.label || "Tap the empty cell where it goes"), body:grid() });
  sheet();
  window.ASKPLAN = which => { const w = W.map(x => x.cell.join(",")).find(k => !no[k]) || Array.from({ length:R * K }, (_, i) => `${Math.floor(i / K) + 1},${i % K + 1}`).find(k => k !== ok && fill[k] == null && !no[k]);
    return [{ tap:`.card [data-act="cell"][data-v="${which === "wrong" && w ? w : ok}"]` }]; };
  for (;;) { const a = await ask(); if (a.act !== "cell") continue;
    if (a.v === ok) { done = true; sheet(); break; }
    errs++; no[a.v] = true; sheet(); shk($a(`.card [data-v="${a.v}"]`));
    const i = W.findIndex(x => x.cell.join(",") === a.v), cl = i >= 0 ? clipOr(sc.id + "_w" + i, c.hintClip) : clipOr("", c.hintClip); if (cl) await say(cl, { soft:true, tone:"no" }); }
  addXP(errs ? (A.xp || 10) / 2 : (A.xp || 10)); c.onAns(); return {};
};
