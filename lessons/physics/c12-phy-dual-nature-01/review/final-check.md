# Final check · c12-phy-dual-nature-01

4 marks · case with four 1-mark MCQs (the paper's own options) · checked on 21 Dec 2026, about 19:10.
Judged: `lesson.json` as saved at 17:46 (rules version 2), `index.html` built at 19:04, and the screenshots of the test runs of 19:05 to 19:08 (all three sizes are newer than `lesson.json` and the build). Nothing was edited except this file.

The asks are sound now: all four pass. The lesson fails on three screen and test faults, the worst being the answer label of part (ii), which reads "ħ/e" on the graph.

## A. Every ask

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's options (A) to (D) | Board: Given (φ_0 = 2.14 eV, h, 1 eV in J) and To find (ν_0), all from the passage. Sir: "At the threshold frequency a photon can only just free an electron. What does nu naught come to?" | pass | hν_0 = φ_0 is not on the board and the change from eV to J is not named. The student needs the relation, the conversion and the division. Right answer (B) 5.2 × 10^14 Hz. |
| s04 | tiles, the paper's options (A) to (D) | Board: the two axes only, V_0 (V) and ν (Hz). Sir: "Recall Einstein's photoelectric equation: what is the slope of this line?" | pass | The equation is not written; the line, ν_0 and the slope triangle appear only after the right answer (a wrong tap shows axes only, `13_after-s04.png`). Right answer (C) h/e. |
| s06 | mcq, the paper's options (A) to (D) | Board: dim picture (2 photons) and brighter picture (4 photons), no electrons, no counts; the line "Brighter daylight, same frequency". Sir: "The daylight gets brighter, but the frequency is the same. What will change in the photocell?" | pass | The reason ("one photon frees one electron", "more photons, more photoelectrons") now comes after the answer, in s07. The picture shows more photons of the same kind, which is the meaning of "brighter"; the student must still link it to the saturation current and reject the stopping potential (A), a real trap. Right answer (B). |
| s08 | mcq, the paper's options (A) to (D) | Board: one photon of 1.77 eV; the 2.14 eV level and the "0.37 eV short" gap are not shown. Sir: "Now there is only 700 nanometre light, 1.77 electron volt in each photon. Make this light very bright: will electrons come out of the caesium?" | pass | The student must fetch 2.14 eV from the passage, compare it with one photon and reject brightness (D) and 0.37 eV (A). The comparison is written only after the right answer. Right answer (C). |

Checked for all four:

- **Numbers (Python).** φ_0 = 2.14 × 1.6 × 10^−19 = 3.424 × 10^−19 J (board: 3.42); ν_0 = 3.424 × 10^−19 ÷ 6.63 × 10^−34 = 5.164 × 10^14 Hz (board: ≈ 5.2 × 10^14, option B); h/e = 4.14 × 10^−15 V s; 2.14 − 1.77 = 0.37 eV; 1240 ÷ 700 = 1.77 eV; the wrong options of (i) are ½, 1.5 and 2 times the answer (the paper's own).
- **Letters and words.** Every card shows the paper's options, letters and order. Sir names each answer by letter and words ("option C, no electrons are emitted"). The answer lines on the board match `question.json`: (B), (C), (B), (C).
- **No confidence step.** No `bet`, no `sure_say`, no "How sure" screen.
- **Wording.** Praise 10 to 13 words, nudges 13 to 18 words, each nudge ends "phir socho". First ask at 17 s; voice 132 s of 210 s allowed.

### The earlier review (`review/ask-review-1.md`)

| Fix | State |
|---|---|
| 1. s06: ask before explaining | applied (reason moved to s07; counts and electrons appear after the answer) |
| 2. s06: nudge for (D) | applied, as worded |
| 3. s06: remove the confidence step | applied |
| 4. s02: Sir's line without "units dhyan se dekho" | applied ("Nu naught kitna aayega?") |
| 5. s02: nudge for (A) | applied |
| 6. Variety (optional) | part (ii) is now `tiles`; fine |
| 7. "lagbhag" → "about" | applied |

## B. Screen faults

1. **The answer label of part (ii) reads "ħ/e".** On the graph the dashed base of the slope triangle touches the top of the label "slope = h/e", so the bar sits on the "h" and it reads as h-bar, a different constant. It also touches the "l" of "slope". Seen at every size: `test/360x640-wrong/17_2-1-s05.png`, `18_2-1-s05.png`, `19_3-0-s06.png`; `test/390x844/11_2-1-s05.png`, `12_2-1-s05.png`, `13_3-0-s06.png`; `test/1280x720/11_2-1-s05.png`, `12_2-1-s05.png`. The screen test cannot catch a label against a line.
2. **End screen: the figure covers the start of the model answer.** At 360x640 (`test/360x640-wrong/38_end.png`) and 1280x720 (`test/1280x720/26_end.png`) the photons figure sits over the top of the block: the heading "MODEL ANSWER" and the whole of part (i), "Answer: (B) 5.2 × 10^14 Hz", are hidden; the heading of part (ii) is half hidden at 360x640; the chip "XP in this question" is cut by the end card. At 390x844 (`test/390x844/26_end.png`) the block is whole, but the last board line is cut by the card. No end line is cut at the right edge.
3. **The 390x844 test fails.** `test/390x844/report.json`: `sizeChanges: ["v0nu@2: 340x195 → 340x196"]`. The graph changes height by 1 px when its second part appears.

Checked and clean: no option cut off once a card has opened (the four options of every card are whole in `03_ask-s02.png`, `12_ask-s04.png`, `21_ask-s06.png`, `30_ask-s08.png` at 360x640); a wrong tap never reveals the answer on the figure; each part ends with its answer line and "✓ 1"; the model answer gives letter and words for all four parts, 4 of 4 marks; no draft tag, no Devanagari on screen; the figures are a clean graph and bar pictures, no people.

## C. The numbers

- `validate.py`: **0 errors**, 1 warning (part (i) has 7 lines on the copy for 1 mark; the lines are the written working that R9 asks for). 4 asks, first ask 17 s, longest talk 34 s, 32 of 32 clips recorded.
- `test/360x640-wrong/report.json` (19:07): finished, 8 taps, errors, overflow, hidden, sizeChanges, figure all empty.
- `test/1280x720/report.json` (19:08): finished, all empty.
- `test/390x844/report.json` (19:06): finished, errors, overflow, hidden and figure empty, **sizeChanges 1** (fault 3).
- `test/390x844-wrong/` is from 18 December (an older lesson with other asks); not judged.

## Fixes

1. **Graph label (`fig_v0nu.py`, part `trl`).** Move "slope = h/e" off the triangle's base. Place it above the line, to the left of the triangle: `<text class="lb t3" x="268" y="62" text-anchor="end">slope = <tspan class="mth" …>h/e</tspan></text>` (the line is at y = 84 there, so the label is 16 units clear; the V_0 axis is at x = 72). Add a check to the script that no point of `tri` or `line` is within 8 units of the label's box, taking the label's height as its full font size. Rebuild and look at `18_2-1-s05.png` at 360x640: the "h" must stand clear.
2. **End screen (`lesson.json`, `end`).** Delete `"figure": "photons"` (the picture is already on the board in part (iii)). After the rebuild, `38_end.png` at 360x640 and `26_end.png` at 1280x720 must show the block from "MODEL ANSWER" and part (i) down to "Marks: 4 of 4" with nothing over it. If the board still does not fit above the end card at 360x640, also drop one of the two `remember` lines that the end card repeats ("Brighter: more photons, more current only").
3. **Graph height (`fig_v0nu.py`).** The view box is 400 × 230, which is 195.5 px high at 340 px wide: a half pixel that rounds both ways. Set `H_VIEW = 229` (194.65 px) and keep the parts inside it, then run the 390x844 test again: `sizeChanges` must be empty.

### Polish (does not hold the lesson back)

- s04: Sir says "is line ka slope" while only the axes are on the board. Show `line` (not `nu0`, `tri`, `trl`) at sentence 1.2, before the card; the paper already says the graph is a straight line, so nothing is given away.
- s07 at 360x640 (`27_3-1-s07.png`): the labels "2 photons → 2 electrons" and "4 photons → 4 electrons" are about 9 px. Readable, but small; make the figure `"size": "m"` in s06 if room allows.
- Three clips run a little over the R8 times though inside the word limits: praise `s08_ok` 6.6 s (limit 6 s), nudges `s02_w3` and `s08_w3` 7.4 s (limit 7 s).
- For the player, not this lesson: the "Earlier boards" pill lies over a part heading while the board glides (`test/360x640-wrong/01_1-0-s02.png`, `02_1-0-ask.png`; `test/390x844/07_1-1-s03.png`). After a right answer the card still says "Tap to answer" (`34_after-s08.png`).

Verdict: FIX

## Re-check after the fixes

Re-checked on 21 Dec 2026, about 19:45, by a fresh reviewer who neither wrote nor reviewed this lesson before. Judged: `lesson.json` (19:23), `index.html` (19:23, built after the shared player change of 19:22), and the screen tests of 19:24 to 19:26 at all three sizes (newer than both). `review/writer-notes.md` was checked against the files and screens, not taken on trust. Nothing was edited except this file.

### The three fixes

| Fix | State | Seen in |
|---|---|---|
| 1. Graph label "slope = h/e" off the triangle | **applied.** The label stands above the line, left of the triangle, well clear of both; it reads h/e, not ħ/e. `fig_v0nu.py` now checks an 8-unit gap from `line` and `tri`. | `test/360x640-wrong/17_2-1-s05.png`, `18_2-1-s05.png`, `19_3-0-s06.png`; `test/1280x720/12_2-1-s05.png`; `test/390x844/11_2-1-s05.png` |
| 2. End screen: figure removed, model answer whole | **applied.** `end` has no `figure`. The end board shows "MODEL ANSWER", parts (i) to (iv) each with letter and words and ✓ 1, "Marks: 4 of 4", the two remember lines; nothing over it. | `test/360x640-wrong/38_end.png`, `test/390x844/26_end.png`, `test/1280x720/26_end.png` |
| 3. Graph height 1 px jump at 390x844 | **applied.** `H_VIEW = 229`; `test/390x844/report.json` has `sizeChanges: []`. | report.json |
| Polish: show `line` before the s04 card | applied. The axes and the line show before the card; `nu0`, `tri`, `trl` come only with and after the right answer. The paper says the graph is a straight line, so nothing is given away. | `11_2-0-s04.png`, `12_ask-s04.png` |

### A. Every ask, judged fresh

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's (A)–(D) | Board: Given φ_0 = 2.14 eV, h = 6.63 × 10^−34 J s, 1 eV = 1.6 × 10^−19 J; To find ν_0 (all from the passage). Sir: "At the threshold frequency a photon can only just free an electron. What does nu naught come to?" | pass | hν_0 = φ_0 and the eV→J change are not on the board; an outsider cannot get 5.2 × 10^14 Hz. Wrong options are the paper's (½, 1.5 and 2 times). Right: (B). |
| s04 | tiles, the paper's (A)–(D) | Board: axes V_0 (V), ν (Hz) and the bare line (no ν_0, no triangle, no labels). Sir: "Recall Einstein's photoelectric equation: what is the slope of this line?" | pass | Naming the equation does not give the slope: the student must recall eV_0 = hν − φ_0 and divide by e. (A) h and (B) e/h are real slips, (D) is the intercept. Right: (C) h/e. |
| s06 | mcq, the paper's (A)–(D) | Board: dim (2 photons) and brighter (4 photons) pictures, no electrons, no counts; line "Brighter daylight, same frequency" (the stem). Sir: "The daylight gets brighter, but the frequency is the same. What will change in the photocell?" | pass | The reason (one photon frees one electron; more photons, more current) comes only in s07 (`21_ask-s06.png` shows no electrons). (A) stopping potential is the real trap; the student must know intensity sets the saturation current. Right: (B). |
| s08 | mcq, the paper's (A)–(D) | Board: one photon bar "1.77 eV" on "energy of ONE photon"; the 2.14 eV level, the caesium bar and "0.37 eV short" are not shown (`30_ask-s08.png`). Sir: "Only 700 nm light, 1.77 eV in each photon. Make it very bright: will electrons come out?" | pass | The student must fetch φ_0 = 2.14 eV, compare one photon with it, and reject (A) 0.37 eV and (D) brightness. Right: (C). |

- **Numbers (Python, recomputed).** 2.14 × 1.6 × 10^−19 = 3.424 × 10^−19 J; ÷ 6.63 × 10^−34 = 5.164 × 10^14 Hz ≈ 5.2 × 10^14 (B); ½, 1.5, 2 times give 2.58 × 10^14, 7.75 × 10^14, 1.03 × 10^15 (the paper's A, C, D); h/e = 4.14 × 10^−15 V s; 1240 ÷ 700 = 1.77 eV; 2.14 − 1.77 = 0.37 eV. Board lines and answer letters agree with `question.json`: (B), (C), (B), (C).
- **No confidence step**: no `bet`, `sure_say` or "How sure" anywhere in `lesson.json`.
- **Wording.** Praise 10 to 13 words, each a word and the reason; nudges 13 to 18 words, each ends "phir socho"; prompts are the paper's stems and read without Sir. Main-path voice about 149 s of 210 s; first ask at about 19 s; end clip 9.5 s.
- **`review/ask-review-1.md`**: all seven fixes are still in place (s06 asks before explaining, its (D) nudge as worded, no confidence step, s02 line "Nu naught kitna aayega?", s02 (A) nudge, part (ii) as `tiles`, "about" not "lagbhag").

### B. Screens

Every `test/360x640-wrong` sheet and screen was looked at; the ask screens (`03`, `06`, `12`, `15`, `21`, `24`, `30`, `33`), `18_2-1-s05`, `28_3-1-ask`, `35_4-1-s09`, `37_4-1-end`, `38_end` singly; `test/1280x720` sheets with `12_2-1-s05` and `26_end` singly; `test/390x844` sheets with `26_end` singly.

No screen fault in the lesson. All four options of every card are whole; the question is one tap away (header icon); a wrong tap never shows the answer on the figure; each part ends with its answer line and ✓ 1; the end card shows the full model answer with letter and words for each part, no line cut at the right; no draft tag, no Devanagari; the figures are a clean graph and bar pictures, no people.

Notes for the shared player (not this lesson; already in `pipeline/KNOWN-ISSUES.md` lines 22 and 71): the "Earlier boards · 4" pill sits over the (iii) answer line as it scrolls off the top in `35_4-1-s09.png` (and the s07 glide, `26_3-1-s07.png`); at 1280x720 the "40 XP in this question" chip runs under the top edge of the end card (`26_end.png`), reachable by scrolling; after a right answer the card still says "Tap to answer".

### C. The numbers

- `validate.py c12-phy-dual-nature-01`: **PASS, 0 errors**, 1 warning (part (i) has 7 lines for 1 mark: the written working R9 asks for). 4 asks, 32 of 32 clips.
- `test/360x640-wrong/report.json` (19:25): finished, 8 taps (wrong first at each ask), errors, overflow, hidden, sizeChanges, figure all empty.
- `test/390x844/report.json` (19:24) and `test/1280x720/report.json` (19:26): finished, all empty, `sizeChanges` empty.
- `test/390x844-wrong/` is from 18 December (an older version of the lesson); not judged.

### Polish (does not hold the lesson back)

- s06 hint (only after the student sits idle): "Brighter se photons ka number badla, energy nahi" is the most leading of the four hints. If the clip is ever recorded again, use "Brighter light me kya zyada hota hai, aur wo kis cheez ko badalta hai?"
- s04: Sir's "Einstein ki photoelectric equation yaad karo" could be shortened to "Is line ka slope kya hai?" at the next re-voice; it does not give the answer.
- Still a little over the R8 seconds though inside the word limits: `s08_ok` 6.6 s, `s02_w3` and `s08_w3` 7.4 s.
- s07 figure labels "2 photons → 2 electrons" are small at 360 wide but readable (`28_3-1-ask.png`).

Verdict: PASS
