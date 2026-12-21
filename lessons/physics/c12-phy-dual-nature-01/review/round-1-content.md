# Content review · round 1 (this run) · c12-phy-dual-nature-01

Reviewer: content-reviewer (fresh agent, did not write the lesson).

This lesson already went through a full review cycle: round 1 FIX, then round 2 PASS (`review.md`, `review/round-2-final.md`). After round 2, `fig_v0nu.py` and `lesson.json` were changed at 18:44 to put the figure in colour. This run calls that review "round 1", so the earlier round-1 content review is kept, unchanged, at `review/earlier-run/round-1-content.md`.

Read: review-checklist.md, lesson-rules.md, exam-first.md, figure-guide.md ("Colour"), subjects/physics/guide.md (§1, §7), question.json, lesson.json, script.md (exported 18:48), plan.md, review.md, validate.json (0 errors, 0 warnings), compare.json (0 errors, 1 warning), test/390x844 and test/360x640-wrong reports and sheets (built 18:45, after the colour change).

## Earlier fixes landed

All 9 round-1 fixes and the two examiner notes are in the current lesson.json and script.md:
- s02 is an `examine` of Kabir's copy, where he dropped the 1.6. The correct copy is written one operation per line on `ok`.
- `(i) hν_{0} = φ_{0}` and a red `φ_{0} is in eV, h is in J s` are written as Sir says them.
- s06 uses device `what-if`.
- The Hinglish wording is fixed ("decide karti hai", "photons ka number", "cut karti hai").
- s06 writes `φ_{0} = 2.14 eV (caesium)` before its ask.
- In s01 the (iii) sentence comes before (iv).
- s04 splits `with slope {h/e}.` onto its own line and has no red status line.
- s02 highlights `thr` at 0.4.
- The 0.516 × 10^{15} → 5.16 × 10^{14} step is spoken.

Nothing has regressed.

## Re-solve (Python; the passage's h = 6.63 × 10^{−34} J s, 1 eV = 1.6 × 10^{−19} J)

| Quantity | Board / voice | Python | OK |
|---|---|---|---|
| 2.14 × 1.6 | 3.42 | 3.424 | ✓ |
| 3.42 ÷ 6.63 | 0.516 | 0.5158 | ✓ |
| ν_0 | ≈ 5.2 × 10^{14} Hz, (B) | 5.164 × 10^{14} Hz | ✓ |
| Kabir's line 3 (1.6 dropped) | ≈ 3.2 × 10^{14} Hz | 3.228 × 10^{14} Hz | ✓ (consistent with his line 2) |
| (i) distractors | 2.6, 7.8 × 10^{14}, 1.0 × 10^{15} Hz | 1.08, 3.23, 4.14 eV, none 2.14 | wrong, as they should be |
| slope | h/e, (C) | 4.144 × 10^{−15} V s | ✓ |
| intercept | −φ_0/e | −2.14 V | ✓ |
| 700 nm photon | 1.77 eV | 1.776 eV (1240/700 = 1.771) | ✓ |
| (iv) distractor A | 0.37 eV | 2.14 − 1.77 = 0.37 | ✓ |

Answers (B), (C), (B), (C) are the teachers' model answer. Marks 1 + 1 + 1 + 1 = 4.

## The colour change (the reason for this run)

I re-ran `fig_v0nu.py` and every check passed. The SVG it writes is byte-identical to `lesson.json → figures.v0nu`. Pixel positions match the equation:
- ν_0 at x = 221.77 (5.164 × 10^{14} Hz);
- the intercept at y = 210.3 (−2.14 V);
- the solid line ends at (362.0, 23.83);
- the triangle rises from 79.77 to 42.48 over 7 → 9 × 10^{14} Hz.

Against figure-guide.md "Colour":
- ✓ **Four colours plus navy axes** (within 2 to 5): the V_0(ν) line, solid and dashed, is blue `s1`; the ν_0 dot and label are orange `t2`; the slope triangle and label are green `s3`/`t3`; the intercept dot and label are purple `t5`. The axes stay navy `ln`.
- ✓ **Colour never carries the meaning alone.** Every coloured part keeps its label (ν_0 with 5.2 × 10^{14} Hz, "slope = h/e", −φ_0/e). The extension keeps its dashes.
- ✓ **No answer given away by colour.** During the s03 ask only the navy axes are shown (390 `15`/`16`, 360 `18` to `22`). The coloured parts appear in s04, which has no ask.
- ✓ **No red on the figure.** The line and dots carry the base classes `ray` and `arrow` (red), but the colour classes come later in the built CSS. They render blue, orange and purple (390 `20`, 360 `24` to `27`), so red stays for the board's trap lines.
- ✓ **The colours match their meaning.** The green "slope = h/e" appears at 1.8, after Sir has said "h by e hi slope hai" at sentence 1. It agrees with the green answer line `Answer: (C) {h/e}` at 4.5. The orange ν_0 value equals part (i)'s answer.

## Checklist

### Blocking: physics
- ✓ The final answers are correct and match the model answer.
- ✓ Every number, unit and sign on the board and in the voice is right (table above). φ_{0} is in eV; the eV → J change is written in the (i) working line.
- ✓ Every wrong option is a real mistake, and its nudge names it without giving the answer:
  - s02: line-by-line nudges;
  - s03: "divide by h" and "slope is h";
  - s05: "more" and "less";
  - s06: "0.37 eV" and "if it is bright".
- ✓ The figure is physically right and to scale. The solid line covers only ν ≥ ν_0; the dashed extension runs to −φ_0/e.
- ✓ All four sub-parts are on the copy, each with the letter, the option's words and [1].

### Blocking: the student's experience
- ✓ No ask has its answer visible before it is asked:
  - s02: the ✓ ✗ ✗ marks appear only after Done;
  - s03: only the axes are shown;
  - s05: the red line, point and answer come only on `ok`;
  - s06: the point appears only at `ans`.
- ✓ Sir explains before each ask, and every scene opens with a bridge ("To pehle", "Ab part (ii)", "Ab wahi phrase", "Ab isi idea ko").
- ✓ The student does the decisions:
  - the eV → J slip in (i);
  - the rearrangement in (ii);
  - photon energy in (iii);
  - the final answer of (iv).
- ✓ Nothing on screen is in Devanagari (Python scan of every field except `dev`).
- ✓ 390×844 and 360×640 are readable with no overflow, hidden items or size changes (report.json, sheets).
- ✓ Nothing jumps. The figure builds part by part, and the line draws itself (`dr`).
- ✓ The 390×844 and 360×640-wrong runs finished with 0 errors. The 1280×720 run was still in progress while I reviewed (35 shots, no report.json yet). The orchestrator should confirm it finishes before the voice step.
- ✓ No invented year or source ("Competency-based question · teachers' bank").

### Important: quality
- ✗ **What Sir says is written on the board as he says it: one gap, in s05.** Sentence 2 ("Light photons me aati hai; ek photon ki energy h nu hai, aur ek photon ek hi electron ko nikalta hai") is the key idea of both (iii) and (iv), and it is never written. During s05's 20 s set-up the board shows only the question card and its highlight (360 `28`, `29`). See fix 1.
- ✓ The Hinglish sounds like a teacher, with English physics words.
- ✓ Each ask is the last sentence of its scene, and every card prompt is one short line.
- ✓ Praise is a word plus the reason. Every wrong nudge ends "phir socho".
- ✓ Ask kinds: examine, mcq, tiles, mcq (4 asks). The correct option sits at C, 2nd and 1st.
- ✓ Every answer is followed by a bridge.
- ✓ The trap is said in context, in red, once in each place: the eV/J caution in (i) and "Brighter ≠ more energy per photon" in (iii).
- ✓ The copy on the board is the exam sheet, and the marks add up to 4.
- ✓ Length: main path about 319 s for 4 marks (limit 200 to 320 s).

### Important: variety
- ✓ compare.json has 0 errors. Its one warning (same ending as c12-tir-three-liquids-01) is answered in plan.md.
- ✓ The `style` and the devices are honest (s02 `be-the-examiner`, s06 `what-if`).
- ✓ The examine fits (i), and the part titles name this question.
- ✓ The hook, opening and end differ from the other lessons in the chapter. This is the only Ch 11 lesson so far.
- ✓ The explanation device was chosen for this question.

## Notes (not lesson fixes)

- **A. [voice, next step]** The recorded voice still holds the pre-round-1 text (`status.json`: speech failed, 4 wrong; build has 24 of 25 clips with audio; `s02_w0` has no audio). Run `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `check_speech.py`, before the video.
- **B. [figure, nit]** The coloured line and dots keep the red base classes `ray` and `arrow`; only CSS order makes them blue, orange and purple. If the player ever loads blocks.css before player.css, the graph turns red and clashes with the trap colour. A figure-artist could use `ln s1` (with a stroke width) and a plain dot class instead. This does not affect the lesson as it is built now.

## Fixes

1. **[Important] s05, write the photon idea as Sir says it.** Add before the ask: `{"type": "write", "text": "One photon: E = hν, frees one electron", "color": "blue", "size": "sm", "at": 1.35}` (38 characters, under 44). It does not give the tile away: the student still has to see that ν is unchanged ("same frequency" on the card). It also carries the "one photon, one electron" idea that s06's ask needs. Nothing in the voice changes.

Content verdict: PASS

(Every Blocking item passes, and the colour change is correct. Fix 1 is an Important item for the writer, recommended but not blocking.)
