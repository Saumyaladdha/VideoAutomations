# Round 2: final review, c12-pol-bipolarity-02 (Shock Therapy: the best way?)

Reviewer: fresh final reviewer (did not write or fix the lesson).
Read: step09_review/README.md, agents examiner / content-reviewer / screen-reviewer, subjects/political-science/guide.md sections 2, 3, 7, question.json, lesson.json, script.md (regenerated 18:29, matches lesson.json), review/round-1-examiner.md, round-1-content.md, round-1-screen.md, review.md (Changes made, round 1), the bank source data/sme-cbq/raw/cbqs.md lines 5173 to 5179.

## 1. Round-1 fixes: did they land?

| Fix | Asked by | In lesson.json now | Landed? |
|---|---|---|---|
| s05 split point 1: first sentence in the `point` (no mark), ruble/GDP sentence as `write` + `wrap` with mark 1, timed into say[2] | E1 = C1 = S1 | point "1." / "Economic collapse:" / 124-character first sentence, no mark; `write wrap` at 2.15 (say[2], "Phir tumhari line: ruble sharply gira…") with `mark: "1"`, 97 characters | Yes |
| Hook and intro no longer repeat -03's frame | C2 | hook "You know what Shock Therapy was. This question does not ask that. Your answer’s first word decides both marks."; intro "Is answer ka pehla word…" / "Wo word kya hoga, aaj tum khud decide karoge."; s01 say[2] "Jo bas likhta hai ki Shock Therapy kya thi, uske marks yahin kat jaate hain." | Yes |
| `compare-answers` overlap with -03 justified in plan.md §6 | C3 | kept `two` (guide names it; judges two verdicts, -03 judges which point scores); compare.py still warns twice, accepted | Yes (refusal with a reason; a variety warning, not a FIX ground) |
| s04 say[1] wording | C4 | "Par koi bhi do sach facts likh do, to dono marks nahi milte." (dev, en match) | Yes |
| s02 timing: students at 0.1, "Dono copies dhyaan se padho." added | C5 | both present; at 360×640 `10_0-1-s02` Kabir's copy is still being written while Sir is on his first sentence, and by `11_ask-s02` both copies are complete above the ask card | Yes |
| s04 praise opener of its own | C6 | "Bahut khoob!" as its own entry (not "Wah!", which compare.py flagged as used in -03) | Yes (good reason) |
| s06 point 2 timing | S2 | `at: 1.0` (written during say[1], the body) | Yes |
| s01 blank board | S3 | red line "Only defined Shock Therapy: 0 of 2" at 2.1, `wrap: true`; red, so not part of the copy (guide §3) | Yes |
| "Earlier boards" pill over the first line | S, shared player | not a lesson fix; already in pipeline/KNOWN-ISSUES.md line 18 | n/a (player) |

## 2. Checks run

- `validate.py c12-pol-bipolarity-02`: PASS, 0 errors, 0 warnings, pattern T A:two T A:mcq T T, 16 voice clips.
- `compare.py c12-pol-bipolarity-02`: PASS, 0 errors, 2 warnings (the accepted `compare-answers` overlap with -03).
- Freshness: index.html 18:24:59; sheets 1280×720 18:26, 390×844 18:27, 360×640-wrong 18:29: all newer. No rebuild needed.
- report.json, all three: finished, errors [], overflow [], hidden [], sizeChanges []; asks found at s02 and s04 (360 run taps the wrong option first at both).
- Main path: 369 spoken words (intro + scenes + right-answer lines + end), about 160 s at 2.3 words/s: within the 165 s budget for 2 marks.

### Contact sheets (all 8 opened: 390×844 sheet0 to 2, 360×640-wrong sheet0 to 2, 1280×720 sheet0 to 1; single screens 1280 `09_ask-s02`, `18_2-0-s05`)

- s01: question card whole at every size; `when` and `cmd` underlines, `ask` highlight on the right words; red line sits under the card, one line, no wrap at 360 / 390 / 1280.
- s02: Meera and Kabir both complete before the ask card (360 `11_ask-s02`, 390 `11_ask-s02`, 1280 `09_ask-s02`); options on one row; card covers nothing being asked about.
- s03: verdict in the guide's two `write` lines, indent shown.
- s04: board holds only the verdict when asked (no reason visible); options wrap to two lines cleanly at 360; red cross and green tick fit.
- s05: point 1 (head + first sentence) then the ruble/GDP line appears separately with "✓ 1" on its last line (390 `20` → `21`, 360 `26` → `27`, 1280 `18`); nothing cut off.
- s06: point 2 whole with "✓ 1", closing sentence inside it; fits at 360.
- End: title and both `remember` lines fit; end card does not cover them.
- No Devanagari anywhere on screen. No answer visible before its ask. The only overlap seen is the shared "Earlier boards" pill during the s03 glide (360 `16_1-0-s03`, transition frame), already a known player issue.

## 3. The copy, marked again

| Scene | Block | Text | Mark |
|---|---|---|---|
| s03 | write wrap | No, Shock Therapy cannot be called the best way of transition, because it brought ruin to the economies | - |
| s03 | write wrap indent | and disaster upon the people of the region. | - |
| s05 | point 1. | Economic collapse: / The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’. | - |
| s05 | write wrap | The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989. | 1 |
| s06 | point 2. | Social hardship: / The old system of social welfare was destroyed, government subsidies were withdrawn and large sections of people were pushed into poverty. A gradual change would have been better. | 1 |

| Model answer line | On the copy? | Note |
|---|---|---|
| Ans. No, Shock Therapy cannot be called the best way of transition, … people of the region. | Yes, s03 | joined == bank line without "Ans." (Python True); verdict first (guide 7.2); no mark on it (7.5) |
| 1. Economic collapse: … ‘the largest garage sale in history’. The value of the ruble … 1989. | Yes, s05 | point text + write line == bank text (Python True); split as guide §2 Q3, mark on the last line; quote marks kept (7.11) |
| 2. Social hardship: … A gradual change would have been better. | Yes, s06 | == bank text (Python True); 179 characters, one block; mark 1 |

- Order verdict → 1 → 2 as the bank. Headings 2 words + colon. Two points for "Explain" at 2 marks (1 + 1).
- Marks recomputed: [1, 1], sum 2 = question marks.
- Numbers and years: 1999 and 1989 on the copy (bank and NCERT: Russia's real GDP in 1999 below 1989; direction correct); December 1991 in voice only (s01, s04 wrong-option nudge), correct. "Russia" only for the post-1991 GDP line; "Soviet" for the pre-1991 system (7.10).
- Question card with markers removed == question.json text (Python True).
- Asks: s02 right = Kabir (No; results for economies and people), Meera = definition/plan trap, Both = hedge on a "can it be called" question; s04 right = ruble + poverty (economy + people), wrong A = one idea twice (both inside point 1), wrong B = pre-1991 causes (turn "after the disintegration", 7.9). Nothing asked is on the board before its ask.

## Remaining problems

None that meets a FIX ground. Notes only (no change needed):
- compare.py's two `compare-answers` warnings remain, justified in plan.md §6 (variety, not a fact, mark or screen issue).
- "Earlier boards" pill overlap during glides: shared player, KNOWN-ISSUES.md line 18.

Final verdict: PASS (0 fixes)
