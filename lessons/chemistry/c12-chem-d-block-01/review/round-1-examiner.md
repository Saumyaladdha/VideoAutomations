# Examiner, round 1: c12-chem-d-block-01 (Chemistry, Ch 4 Q1, MCQ, 1 mark)

Read: `question.json`, `lesson.json`, `script.md`, `subjects/chemistry/guide.md` sections 2, 3 and 7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`, and the 1280x720 screenshots `05_0-0-ask.png`, `10_1-1-s03.png` and `11_1-1-end.png`.

## 1. The copy as the board shows it at the end

| # | Scene · at | Block | Text | Mark |
|---|---|---|---|---|
| fig | s02 · 0 to ok:1.7 | fig `tube` | a test tube; "a few drops : ?" becomes "a few drops : H^{+}" (green); "yellow CrO_4^{2−}" becomes "orange Cr_2O_7^{2−}" | none |
| 1 | s02 · ok:1.25 | write, wrap, blue | The yellow chromate ion changes to the orange dichromate ion when the solution is acidified : | none |
| 2 | s03 · 0.3 | write, blue | 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O | none |
| 3 | s03 · 1.4 | write, wrap, blue | ∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution. | none |
| 4 | s03 · 2.45 | write, green | Answer : (D) HCl solution | **[1]** |

Total marks on the copy: **1** (the question's mark is 1). There are 4 lines, inside the 3 to 6 allowed for 1 mark. The screenshot `10_1-1-s03.png` shows lines 1 and 2 rendering cleanly: subscripts, charges and the arrow are all correct, and no raw `_`, `^` or `{` shows.

## 2. Model answer line, compared with the copy

| Model answer line (teachers' bank) | On the copy? | Note |
|---|---|---|
| Answer : (D) HCl solution | Yes, line 4, green, [1] | The wording is identical. The bank prints it first; the guide (section 2, MCQ) puts it last, after the ask. That follows the guide. |
| Solution : | Not written | This is only a label. The guide's MCQ layout leaves it out, and it carries no mark. Correct. |
| The yellow chromate ion changes to the orange dichromate ion when the solution is acidified : | Yes, line 1 | Identical, including " :". Wrap is on, as the guide says. |
| 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O | Yes, line 2 | Identical, with the true minus U+2212 and the arrow U+2192. It is 29 characters as rendered, so it does not need to break. |
| ∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution. | Yes, line 3 | Identical, wrap on. |

- **Order:** the teachers' order is kept, with the answer line moved last as the guide says.
- **Extra lines:** none. Nothing on the copy goes beyond the question.
- **Missing lines:** no mark-earning line is missing.

## 3. Format against the chemistry guide

- MCQ, 1 mark: the copy follows the guide's layout exactly: deciding sentence, then equation, then "∴ …", then "Answer : (D) full text". The single mark sits on the answer line. Pass.
- Formulas and charges: `CrO_4^{2−}`, `Cr_2O_7^{2−}`, `H^{+}`, `H_2O` all have subscripts and braced charges, with the true minus sign. Pass.
- Arrow: → is used, never "=" or "->". Pass.
- The marked line is 25 characters, within the 40-character limit. The unmarked long sentences carry `wrap`. Pass.
- The answer line is green and gives the option letter and the option's full text. Pass.
- Colours are written as words on the copy and drawn in the figure, as the guide says for a colour clue. Chromate is yellow and dichromate is orange, which matches reviewer list item 8. Pass.

## 4. Numbers and facts (recomputed in Python)

- Atoms: left side Cr 2, O 8, H 2; right side Cr 2, O 7 + 1 = 8, H 2. **Balanced.**
- Charge: left side 2 × (−2) + 2 × (+1) = −2; right side −2. **Balanced.**
- Marks: 1 on the copy, and the question is worth 1. **They add up.**
- Facts:
  - Potassium chromate is yellow (CrO_4^{2−}). Correct.
  - Acid turns it into orange dichromate (NCERT 4.5, "the chromates and dichromates are interconvertible in aqueous solution depending upon pH"). Correct.
  - HCl is the only acid among the four options. Correct.
  - NaHCO_3 and NaOH solutions are basic. Correct.
- Word cards:
  - K_2CrO_4 gives K^{+} and CrO_4^{2−}. Correct.
  - "qualitative analysis" is defined correctly.

## 5. The ask (s02, mcq + bet: "What did the few drops give?")

- **Not already on the board:** at the ask, the board shows only the question card, the tube with "?" and the yellow CrO_4^{2−}. The orange state and H^{+} appear only after the answer (`at: "ans"` and `ok:`). Reviewer list item 11: pass.
- **The right option** is "H^{+} ions : an acid". Right.
- **"OH^{−} ions : a base"** stands for options (A) NaHCO_3 and (C) NaOH. It is a real mistake and it is wrong. Its feedback ("In a base, chromate stays as it is, yellow") is correct.
- **"Its own colour : a dye"** stands for option (B), methyl orange, the name trap. It is a real mistake and it is wrong. **Its feedback states a false fact. See Problem 1.**
- **Deciding idea first:** the ask is on the deciding idea, not on the options, as `formats.md` says for an MCQ. With the one-ask limit for 1 mark, Sir writes the answer line after the student has found H^{+}. That is acceptable; it is not a fix.

## Problems

### Problem 1 (scene s02, ask option `dye`, wrong-answer `say[0]`): a wrong fact

The lesson currently says:

> "A few drops cannot colour a whole tube at once, and a name does not change the chemistry…"
>
> ("Kuch drops poori tube ko turant colour nahi karti…")

This is false. A few drops of an indicator such as methyl orange **do** colour a whole tube of solution at once; that is exactly how an indicator is used in titration. A chemistry teacher would object to this line.

The real reasons option (B) is wrong are these:

- Methyl orange does not react with the chromate ion, so the colour change cannot come from it.
- Potassium chromate solution is basic, and methyl orange is **yellow** above pH about 4.4. In this tube it would show yellow, not orange.

**Exact fix.** Replace the `dye` option's `say[0]` with:

- `hi`: "Methyl orange sirf ek indicator hai, wo chromate ion ko badalta nahi, aur is basic solution me wo khud yellow hi dikhta hai; yellow ion ke saath kya hua, wo dekho, phir socho."
- `dev`: "मिथाइल ऑरेंज सिर्फ़ एक इंडिकेटर है, वो क्रोमेट आयन को बदलता नहीं, और इस बेसिक सॉल्यूशन में वो ख़ुद यलो ही दिखता है, यलो आयन के साथ क्या हुआ, वो देखो, फिर सोचो।"
- `en`: "Methyl orange is only an indicator: it does not change the chromate ion, and in this basic solution it is itself yellow; look at what happened to the yellow ion, and think again."

This also matches the end line "methyl orange sirf ek indicator hai". Then rerun `validate.py`, `compare.py`, `build.py` and the three `test.js` runs. Only this wrong-answer branch changes, so the main-path length is unchanged.

## Notes (no fix needed)

- The copy reproduces the teachers' model answer word for word. Leaving out "Solution :" follows the guide's MCQ layout.
- The end card's NaOH what-if is spoken and shown on the end card, not written on the copy. It does not add anything to the exam copy.

Examiner verdict: FIX

1. s02, ask option `dye` (methyl orange), `say[0]`: remove the false claim that "a few drops cannot colour a whole tube at once". Replace it with the hi, dev and en text in Problem 1: methyl orange is only an indicator, it does not change the chromate ion, and in this basic solution it is itself yellow.
