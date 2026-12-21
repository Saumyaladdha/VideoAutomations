# Content review, round 1 (after the colour pass): c12-phy-moving-charges-01

Reviewer: a fresh content-reviewer. I did not write or fix this lesson.

The earlier round-1 content review (17:41 build) is kept as `review/round-1-content.before-colour.md`. The lesson then passed round 2 (`review/round-2-final.md`). Since then only the figure has changed:
- `fig_loop-axis.py` / `.svg` were recoloured to the figure-guide palette;
- `lesson.json`, `index.html` and `script.md` were regenerated (18:48 to 18:51).

The script text, asks and board lines are the same as the round-2 PASS. I still re-checked all of them, because this is a fresh review.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `figure-guide.md` (Colour), `subjects/physics/guide.md` §1, §3, §6, §7, `question.json`, `script.md`, `lesson.json` (style, devices), `review.md`, `review/round-*`, `validate.json`, `compare.json`. Contact sheets 390x844 sheet1 to sheet3 and frame `23_2-0-s04-ok`.

## 1. Earlier fixes still in place

Every round-1 content fix is still there:
- s10 cube-root line `{R/(x^2 + R^2)^{1/2}} = {1/2}`;
- s07 "is current ke liye P par loop se door";
- "add" instead of "jodna" (0 hits);
- s03 reads the Biot–Savart line aloud;
- the s09 "=" line sits directly under `B_0 = {μ_{0}NI/2R}`.

The colour pass did not touch any of them.

## 2. Numbers re-solved (Python)

- B_0 = 4π × 10^{−7} × 100 × 2 / (2 × 0.1) = 1.2566 × 10^{−3} T = 4π × 10^{−4} T ≈ 1.26 × 10^{−3} T ✓. The speech: 200/0.2 = 1000 ✓, 4 × 3.14 = 12.56 ✓.
- At x = √3 R: R^3/(x^2 + R^2)^{3/2} = 0.125 ✓, R/(x^2 + R^2)^{1/2} = 0.5 ✓, (x^2 + R^2)^{1/2} = 2R ✓, x = 0.17321 m = 1.732 × 10 cm ≈ 17.3 cm ✓.
- Derivation: Biot–Savart summed over 20 000 elements (I = 2 A, R = 0.1 m, x = 0.13 m) gives B_x = 2.848272 × 10^{−6} T. This equals μ_{0}IR^2/2(x^2 + R^2)^{3/2}. The perpendicular sum is about 10^{−22} ✓.
- Distractors are real mistakes, and their claims are true:
  - x^2: field infinite at the centre ✓.
  - (x + R)^2: added two lengths that are not on one line.
  - x/r: B = 0 at the centre ✓.
  - R/x: a tan ratio.
  - μ_{0}I/2R: N dropped (1.26 × 10^{−5} T).
  - μ_{0}NI/2πR: the wire form (4.0 × 10^{−4} T).
  - 20 cm: B/B_0 = 0.089, stopped at r = 2R.
  - 10 cm: B/B_0 = 0.354, from 2R not squared ✓.
- Figure: `fig_loop-axis.py` re-run in a scratch copy. All assertions pass, and the SVG it prints is byte-identical to the lesson's:
  - dB ⊥ r on screen and in space;
  - dl ⊥ r;
  - cos θ = R/r = 0.5;
  - r = 2R at P = √3 R;
  - dB′ is the mirror of dB;
  - current down on the near half;
  - dB has +x and +y parts.

## 3. Checklist

### Blocking: physics
- ✓ Final answers match the teachers' model answer: B_0 = 1.26 × 10^{−3} T, x ≈ 17.3 cm, B = μ_{0}IR^2/2(x^2 + R^2)^{3/2}.
- ✓ Every number, unit and sign on the board and in the voice is correct. The direction is stated (s07).
- ✓ Each wrong option is a real mistake. Its nudge names the mistake and ends "phir socho" without giving the answer.
- ✓ The figure is physically right (assertions above). The recolour changed no geometry.
- ✓ Both parts are covered on the copy. Marks ½ + 1 + 1 + ½ + 1 + 1 = 5.

### Blocking: the student's experience
- ✓ No answer is visible before its ask, colour included:
  - s03: the right-angle mark and the triangle fill appear only on the answer.
  - s04: dB_x and dB_{⊥} are both purple (s5), so colour does not tell which one cancels. dB′ and the cancel marks come only on the answer.
  - s05: θ at the element appears only on the answer.
  - s08: the B_0 line appears only on the answer.
  - s11: "2R is r" appears only on the answer.
- ✓ Sir sets up every ask. s04 → s05 is bridged by "To pehle copy me wo sentence likho…", and s08 follows two tell scenes.
- ✓ The student does r^2, the cancelling component, cos θ, the B_0 formula and the final x. That is 4 of 6 mark lines, plus the final answer.
- ✓ No Devanagari on screen (sheets checked).
- n/a for content: readability and tests are the screen reviewer's. At the time of review, 390 and 1280 `report.json` are finished with no errors. The 360-wrong run was still recording (44 frames, no report yet).
- ✓ No invented exam year: "Competency-based question · teachers' bank".

### Important: quality
- ✓ The board follows the voice, mid-sentence.
- ✓ Hinglish sounds like a teacher: "Ruko, answer abhi nahi aaya", "Socho, dB ka kaunsa part cancel ho jaayega?". No textbook Hindi, and everyday English words are used ("add", "equal", "perpendicular", "simplify").
- ✓ Each ask is the last sentence of its scene. Prompts are one short line.
- ✓ Praise is a word plus a reason. Nudges end "phir socho".
- ✓ Five asks: tiles, pick, mcq, mcq, tiles. The correct position varies (3rd, 2nd, 1st, 3rd, 2nd).
- ✓ Each answer is followed by a bridge (next step, bank, doubt).
- ✗ **Pen colours / the one red trap (figure s04 to s07).** See fix 1. The trap line itself ("2R is r (dl to P), not x", s11) is red, once ✓.
- ✓ The copy is in exam order with marks. The main path is about 431 s (limit 290 to 440 s).

### Important: variety
- ✓ `compare.json`: 0 errors, 0 warnings against 7 lessons. This is the only Chapter 4 lesson.
- ✓ The style and devices are honest. The `pick` on the figure is the guide's own suggestion for this pattern.
- ✓ The hook (common-mistake) and the ending (wireless charger) are not used by the other lessons compared.

### Guide §7 (physics reviewer's list)
Units ✓ · powers of ten ✓ · what stays constant n/a (no change of state) · direction ✓ · derivation: law in words, figure symbols = equation symbols, reasoning line, result last ✓ · symbol clash (I only current) ✓ · no calculator (√3 = 1.732, π = 3.14) ✓ · marks ✓ · trap in one red line ✓.

## 4. The colour pass, checked against figure-guide "Colour"

Each named part keeps one colour through every state:
- loop: blue s1
- r and r′: orange s2
- dB_x, dB_{⊥}, dB′_{⊥}: purple s5
- 2 dB_x and B: green s3
- I and the current elements: red, as the guide allows for current
- triangle: yellow `hi` highlight

Labels match their parts. Colour never carries meaning alone: every part keeps its label, and the cancel marks also use dashes and ×. All of that is good.

One problem: **dB and dB′ are drawn in red** (`fig_loop-axis.py` lines 190 and 195, class `ray`).
- The guide keeps red for "rays, current and the trap", and lesson-rules keeps it for "traps, mistakes, not this". A field vector is none of these.
- It hurts the teaching at exactly the s04 step. After the praise swap (frame `23_2-0-s04-ok`), these are all red:
  - dB and dB′;
  - the dashed dB_{⊥}/dB′_{⊥} with their × marks;
  - the dB_{⊥} label.

  Only 2 dB_x is green.
- To a student, "everything red is crossed out" reads as "the whole dB cancels". That is the very wrong option of the s04 pick ("the whole dB").
- At s04 the figure also has six colours: blue, orange, yellow highlight, purple, green and red. The guide asks for two to five.

## Fixes

1. **s02 to s07 figure (`fig_loop-axis.py`): give dB and dB′ their own palette colour, not red.**
   - Draw the `dB`, `dB2` lines and arrowheads with `ln s6` (teal).
   - Draw their labels with `t6`, in place of `ray` / `arrow` / `RED` at lines 190 and 195.
   - Keep red only for I, the current elements dl/dl′ and the cancel marks (dashed dB_{⊥}, dB′_{⊥} and ×).
   - Do not use crimson s4: it reads as red.
   - Optionally, make the triangle fill a soft `f2` (r's orange) in place of the yellow `hi`. The figure then has blue, orange, purple, teal and green, with red reserved.
   - Keep dB_x and dB_{⊥} both purple until the s04 answer, so the pick still gives nothing away.
   - Re-run the script's assertions, `build.py` and the three tests.

   This fix is in the Important part of the checklist. No Blocking item fails.

Content verdict: PASS
