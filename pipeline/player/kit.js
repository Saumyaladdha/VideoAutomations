/* ---------- whiteboard kit: small helpers every lesson uses ---------- */
/* Markup for board text, options, prompts and captions (rules/schema.md, "Maths and text markup"):
   {a/b} stacked fraction (may nest) · x_1, x_{12} subscript · x^2, x^{-1}, Fe^{3+} superscript · plain 2/3 and (3n/4) also become fractions
   (unless the subject's profile turns that off: Accountancy writes A/c and c/d) · √{x+1} root with a bar · ∫_{0}^{1} limits on the sign ·
   \lim{x→0} · \mat{a,b;c,d} matrix · \det{a,b;c,d} determinant · \vec{a} arrow · \hat{i} cap · \bar{x} bar ·
   \to{over}{under} reaction arrow with conditions · \eq{over}{under} equilibrium arrow · **bold** · __underline__ · *italic* ·
   \nuc{235}{92}{U} a nuclide (mass number over atomic number, before the symbol) · [F(x)]_{a}^{b} limits stacked after the bracket ·
   x^n, A^−1 a single letter or a signed number is raised without braces. A fraction inside a power or a subscript stays on one line (3/2). */
const SCREEN = (typeof LESSONS !== "undefined" && LESSONS[0] && LESSONS[0].screen) || {};
const MXfin = h => {
  h = h.replace(/([A-Za-zα-ωΑ-Ω)\]])_(\d{1,3})(?!\d)/g, "$1<sub>$2</sub>").replace(/([A-Za-zθλμρωΩΔ)\]])_([A-Za-z][A-Za-z0-9]{0,2})(?![A-Za-z0-9])/g, "$1<sub>$2</sub>");
  h = h.replace(/\^(\d*[+−-])(?![\w(])/g, "<sup>$1</sup>").replace(/\^([−-]?\d+)/g, "<sup>$1</sup>").replace(/\^([A-Za-z])(?![A-Za-z{])/g, "<sup>$1</sup>");
  if (SCREEN.auto_fractions !== false) h = fracs(h);
  h = h.replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/__([^_]+)__/g, "<u>$1</u>").replace(/(^|[\s(“"])\*([A-Za-z][^*]{0,60})\*/g, "$1<i class=\"it\">$2</i>");
  return h.replace(/θ/g, `<i class="th">θ</i>`); };
const MX = s => { let h = esc(String(s == null ? "" : s)); const T = [], tok = x => "\u0001" + (T.push(x) - 1) + "\u0002", f = MXfin;
  const small = x => { const keep = SCREEN.auto_fractions; SCREEN.auto_fractions = false; try { return MXfin(x); } finally { SCREEN.auto_fractions = keep; } };   // inside a power or subscript: 3/2 stays on one line
  const grid = (body, cls) => { const rows = body.split(";").map(r => r.split(",")), n = Math.max(...rows.map(r => r.length));
    return `<span class="mtx ${cls}"><i class="mb l"></i><span class="mg" style="grid-template-columns:repeat(${n},auto)">${rows.map(r => r.map(c => `<span>${f(c.trim())}</span>`).join("")).join("")}</span><i class="mb r"></i></span>`; };
  for (let i = 0, prev = null; i < 12 && prev !== h; i++) { prev = h;      // innermost braces first, so pieces can nest
    h = h.replace(/\\(mat|det)\{([^{}]*)\}/g, (m, w, b) => tok(grid(b, w === "det" ? "dt" : "")));
    h = h.replace(/\\(to|eq)\{([^{}]*)\}(?:\{([^{}]*)\})?/g, (m, w, a, b) => tok(`<span class="rx"><i>${f(a || "")}</i><b>${w === "eq" ? "⇌" : "⟶"}</b><i>${f(b || "")}</i></span>`));
    h = h.replace(/\\lim\{([^{}]*)\}/g, (m, a) => tok(`<span class="lmt u"><b>lim</b><i>${f(a)}</i></span>`));
    h = h.replace(/\\vec\{([^{}]*)\}/g, (m, a) => tok(`<span class="vc">${f(a)}</span>`)).replace(/\\hat\{([^{}]*)\}/g, (m, a) => tok(`<span class="vc ht">${f(a)}</span>`)).replace(/\\bar\{([^{}]*)\}/g, (m, a) => tok(`<span class="ovl">${f(a)}</span>`));
    h = h.replace(/([∫∑∮])_\{([^{}]*)\}\^\{([^{}]*)\}/g, (m, sg, a, b) => tok(`<span class="lmt"><i>${small(b)}</i><b>${sg}</b><i>${small(a)}</i></span>`));
    h = h.replace(/\]_\{([^{}]*)\}\^\{([^{}]*)\}/g, (m, a, b) => tok(`]<span class="lmt bk"><i>${small(b)}</i><i>${small(a)}</i></span>`));
    h = h.replace(/\\nuc\{([^{}]*)\}\{([^{}]*)\}\{([^{}]*)\}/g, (m, a, z, x) => tok(`<span class="nuc"><span><i>${esc(a)}</i><i>${esc(z)}</i></span>${f(x)}</span>`));
    h = h.replace(/√\{([^{}]*)\}/g, (m, a) => tok(`<span class="rt"><svg class="rts" viewBox="0 0 12 30" preserveAspectRatio="none" aria-hidden="true"><path d="M0.8 17.5L3.4 16.2L6.6 28.5L11.4 1.2"/></svg><span>${f(a)}</span></span>`));
    h = h.replace(/_\{([^{}]+)\}/g, (m, a) => tok(`<sub>${small(a)}</sub>`)).replace(/\^\{([^{}]+)\}/g, (m, a) => tok(`<sup>${small(a)}</sup>`));
    h = h.replace(/\{([^{}\/]+)\/([^{}\/]+)\}/g, (m, a, b) => tok(FR(f(a.trim()), f(b.trim())))); }
  h = f(h);
  for (let i = 0; i < 12 && h.indexOf("\u0001") >= 0; i++) h = h.replace(/\u0001(\d+)\u0002/g, (m, n) => T[+n]);
  return h; };
const QHEAD = (a, b) => `<div class="qch"><span class="chip">${a}</span><span class="cht">${b}</span></div>`;
/* The red loop Sir draws round a piece of the question. It is drawn for the size of that piece (w x h in CSS px, the padding of
   `.rc svg` included), so the pen is equally thick all the way round, and its ends are square enough to go round the first and
   last letter instead of through them. One pen stroke: up the left side, along the top, down the right, back along the bottom,
   and a little past where it began. */
const RC = (w, h) => { const f = n => +n.toFixed(1), r = Math.max(3, Math.min(10, h * .36, w / 2 - 2)), c = r * .45, a = 1.4, b = w - 1.4, t = 1.5, u = h - 1.5, m = h / 2;
  const d = `M${f(a + .5)} ${f(m + 2)}C${f(a - .2)} ${f(t + r)} ${f(a + c * .4)} ${f(t + .6)} ${f(a + r)} ${f(t + .4)}`
    + `C${f(w * .35)} ${f(t - .7)} ${f(w * .7)} ${f(t - .3)} ${f(b - r)} ${f(t + .5)}C${f(b - c * .4)} ${f(t + .8)} ${f(b + .3)} ${f(t + r - c)} ${f(b)} ${f(m)}`
    + `C${f(b - .2)} ${f(u - r + c)} ${f(b - c * .5)} ${f(u - .3)} ${f(b - r)} ${f(u)}C${f(w * .65)} ${f(u + .8)} ${f(w * .3)} ${f(u + .4)} ${f(a + r)} ${f(u - .3)}`
    + `C${f(a + c * .3)} ${f(u - .6)} ${f(a - .5)} ${f(u - r + c)} ${f(a + .9)} ${f(m - 4)}`;
  return `<svg viewBox="0 0 ${f(w)} ${f(h)}" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="${d}"/></svg>`; };
/* one handwritten line. k = reveal key ("" = already there), c = classes (b blue, r red, g green, sm small, eq equation), cl = takes no room until shown */
const hw = (k, html, c = "", cl = false) => `<div class="hw ${c}${k ? (cl ? " hc" : " h") : ""}"${k ? ` data-w="${k}"` : ""} style="--n:${plain(html).length}"><span class="hwt">${html}</span><i class="pen"></i></div>`;
const hwOn = (html, c = "", dl = 0) => `<div class="hw on ${c}" style="--n:${plain(html).length};--dl:${dl}s"><span class="hwt">${html}</span><i class="pen"></i></div>`;
const wq = k => elBin ? [...elBin.querySelectorAll(`[data-w~="${k}"]`)] : [];
/* reveal pieces by key; the board follows the newest one, and a part heading moves the board on */
function show(...ks){ let last = null, part = null;
  for (const k of ks) for (const el of wq(k)) { if (el.classList.contains("on") && !el.classList.contains("h") && !el.classList.contains("hc")) continue; el.classList.remove("h", "hc"); el.classList.add("on"); last = el; if (el.classList.contains("sb")) part = el; }
  if (part) ensure(part);
  if (last && last !== part) ensure(last);
}
const brk = (k, t) => `<div class="slab sb hc" data-w="${k}"><span>${t}</span></div>`;
let SCN = 0;                                                   // a late reveal never lands on a later section's board
const later = (ms, fn) => { const me = SCN; (async () => { await wait(ms); if (me === SCN) fn(); })().catch(() => {}); };
