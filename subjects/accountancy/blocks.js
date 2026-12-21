/* ================= Accountancy: board blocks only this subject has =================
   journal   journal entries in the exam format: Date · Particulars · L.F. · Debit (₹) · Credit (₹);
             the debit line ends "Dr.", the credit line starts "To" and is indented, the narration is in brackets
   account   a T-shaped account: title, period, "Dr." top left and "Cr." top right, Particulars · Amount on each side, totals level
   Both can be written piece by piece: give the block an "id" and "hold": true, then `reveal` items show the pieces as Sir says them.
     journal pieces: the entry number (0, 1, …)          account pieces: "dr0", "dr1", …, "cr0", …, "total"
   account with "partners": ["Riya", "Sana", "Tara"] is the Partners' Capital (or Current) Accounts: one amount column per partner on each
   side: rows are [particulars, amount, amount, amount]. Eight columns do not fit a phone, so the debit side is written above the credit
   side (a wide board shows them side by side, as in the exam). Pieces: "dr0", …, "cr0", …, "drtotal", "crtotal" (or "total" for both). */
BOARDX.journal = (L, it, k) => { const rows = [];
  (it.entries || []).forEach((e, i) => { const lines = e.lines || [];
    lines.forEach((ln, j) => rows.push({ key:i, cells:[{ t:j === 0 ? (e.date || "") : "", cls:"mut" }, ln.cr != null && ln.dr == null ? { t:"To " + String(ln.t).replace(/^To\s+/, ""), cls:"in" } : { html:`<span class="jl"><span>${MX(String(ln.t).replace(/\s*\.*\s*Dr\.?$/, ""))}</span><span class="jd">Dr.</span></span>` }, "", ln.dr == null ? "" : ln.dr, ln.cr == null ? "" : ln.cr] }));
    if (e.narration) rows.push({ key:i, cells:[{ t:"" }, { t:"(" + String(e.narration).replace(/^\(|\)$/g, "") + ")", cls:"mut" }, "", "", ""] }); });
  return TBL(k, { cls:"jr", title:it.title || "Journal", sub:it.sub, cols:["Date", "Particulars", "L.F.", "Debit (₹)", "Credit (₹)"], rows, hold:it.hold, foot:it.foot, marks:marksStrip(L, it, k) }); };
BOARDX.account = (L, it, k) => { if (it.partners) return capAccounts(L, it, k);
 const dr = it.dr || [], cr = it.cr || [], n = Math.max(dr.length, cr.length), rows = [];
  const side = (a, i, w) => { const x = a[i]; if (!x) return [{ t:"" }, { t:"" }]; const sub = /^\s{2,}|^›/.test(String(x[0]));
    return [{ t:String(x[0]).replace(/^›\s*/, "").trim(), cls:(sub ? "in " : "") + "ac", key:w + i }, { t:x[1] == null ? "" : x[1], cls:"ac", key:w + i }]; };
  for (let i = 0; i < n; i++) rows.push({ keys:[dr[i] ? "dr" + i : "", cr[i] ? "cr" + i : ""].filter(Boolean), cells:[...side(dr, i, "dr"), ...side(cr, i, "cr")] });
  if (it.total) rows.push({ cls:"tot", keys:["total"], cells:[{ t:"" }, { t:it.total[0], key:"total", cls:"ac" }, { t:"" }, { t:it.total[1] == null ? it.total[0] : it.total[1], key:"total", cls:"ac" }] });
  // with "hold" the account grows as it is filled: a row appears when its first cell is revealed, and each cell is its own piece,
  // so one side can be written before the other
  const cell = c => `<td class="${c.cls || ""}${isNum(c.t) ? " nm" : ""}">${c.key && it.hold ? `<span class="h" data-w="${k}-r${c.key}">${MX(c.t)}</span>` : MX(c.t)}</td>`;
  return `<div class="tb acc hc" data-w="${k}"><div class="tbt">${MX(it.title || "")}</div>${it.period ? `<div class="tbs">${MX(it.period)}</div>` : ""}<div class="tbc"><span>Dr.</span><span>Cr.</span></div>`
    + `<table><thead><tr><th>Particulars</th><th>Amount (₹)</th><th>Particulars</th><th>Amount (₹)</th></tr></thead><tbody>${rows.map(r => `<tr class="${r.cls || ""}${it.hold ? " hc" : ""}"${it.hold ? ` data-w="${r.keys.map(x => k + "-r" + x).join(" ")}"` : ""}>${r.cells.map(cell).join("")}</tr>`).join("")}</tbody></table>`
    + (it.foot ? `<div class="tbf">${MX(it.foot)}</div>` : "") + marksStrip(L, it, k) + `</div>`; };

function capAccounts(L, it, k){ const P = it.partners || [], tot = it.total || [];
  const side = (rows, w, head, t) => { const body = (rows || []).map((r, i) => ({ key:w + i, cells:r })).concat(t ? [{ key:w + "total", cls:"tot", cells:[""].concat(t) }] : []);
    return `<div class="acs"><div class="acsh">${head}</div><table><thead><tr><th>Particulars</th>${P.map(n => `<th>${esc(n)} (₹)</th>`).join("")}</tr></thead><tbody>`
      + body.map(r => `<tr class="${r.cls || ""}${it.hold ? " hc" : ""}"${it.hold ? ` data-w="${k}-r${r.key}${r.cls ? " " + k + "-rtotal" : ""}"` : ""}>${r.cells.map((c, j) => `<td class="${j && isNum(c) ? "nm" : ""}${/^›|^\s{2,}/.test(String(c)) ? " in" : ""}">${MX(String(c == null ? "" : c).replace(/^›\s*/, ""))}</td>`).join("")}</tr>`).join("") + `</tbody></table></div>`; };
  return `<div class="tb acc cap hc" data-w="${k}"><div class="tbt">${MX(it.title || "Partners’ Capital Accounts")}</div>${it.period ? `<div class="tbs">${MX(it.period)}</div>` : ""}`
    + `<div class="acw">${side(it.dr, "dr", "Dr.", tot[0])}${side(it.cr, "cr", "Cr.", tot[1])}</div>` + (it.foot ? `<div class="tbf">${MX(it.foot)}</div>` : "") + marksStrip(L, it, k) + `</div>`; }
