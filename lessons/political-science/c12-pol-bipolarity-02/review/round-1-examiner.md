# Round 1: examiner, c12-pol-bipolarity-02

Question (teachers' bank, Chapter 1, Q3, 2 marks): Can Shock Therapy be called the best way to make transition from authoritarian socialist system to liberal capitalist system after the disintegration of Soviet Union? Explain.

Read: question.json, lesson.json, script.md, subjects/political-science/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, the bank source (data/sme-cbq/raw/cbqs.md line 5174 to 5179), test/*/report.json and the 390x844 screen of s05.

## The copy as the board shows it at the end

| Scene | Block | Text | Mark |
|---|---|---|---|
| s01 | question card | "Can Shock Therapy be called the best way" highlighted; "after the disintegration of Soviet Union" and "Explain." underlined | - |
| s03 | write wrap | No, Shock Therapy cannot be called the best way of transition, because it brought ruin to the economies | - |
| s03 | write wrap indent | and disaster upon the people of the region. | - |
| s05 | point 1. | head: Economic collapse: / text: The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’. The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989. (222 characters, one block) | 1 |
| s06 | point 2. | head: Social hardship: / text: The old system of social welfare was destroyed, government subsidies were withdrawn and large sections of people were pushed into poverty. A gradual change would have been better. (179 characters) | 1 |

Total on the copy: 1 + 1 = 2 = the question's marks.

## Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| Verdict: "No, Shock Therapy cannot be called the best way of transition, because it brought ruin to the economies and disaster upon the people of the region." | Yes, s03, word for word (joined s03 lines == bank line, checked in Python) | First word is the verdict (guide 7.2). No mark on it, as CBSE gives none (guide 2). "Ans." correctly left out. |
| 1. Economic collapse: industries at throwaway prices, ‘the largest garage sale in history’, ruble, real GDP 1999 below 1989 | Yes, s05, word for word, single quote marks kept | Mark 1. Layout differs from the guide: see fix 1. |
| 2. Social hardship: welfare destroyed, subsidies withdrawn, people into poverty; "A gradual change would have been better." | Yes, s06, word for word | Mark 1. Closing judgement kept inside the point, as in the bank and guide. Body 179 characters: fits one block. |

- Order: verdict, point 1, point 2: same as the bank.
- Nothing on the copy that the question did not ask for: no definition of Shock Therapy, no pre-1991 facts, no third point.
- Headings: 2 words each, end in a colon, numbered "1." "2." (guide 3, 7.3).
- Count: two points for 2 marks, 1 each (guide 7.4, 7.5).

## Facts and numbers

- Years on the copy: 1999 and 1989 (guide 7.1 list); the copy says 1999 was below 1989, as the bank says. No other number on the copy. Speech in s01 and s04 uses December 1991, correct.
- ‘the largest garage sale in history’: typed with single quote marks, unchanged (guide 7.11).
- "Russia" used only for after 1991 (the GDP line): correct (guide 7.10). "Soviet Union" in the question and speech for the pre-1991 system: correct.
- British spelling, NCERT terms: privatisation not used; ruble, Shock Therapy correct.
- Python check: s03 lines joined == model_answer[0] (without "Ans."); s05 text == model_answer[1].text; s06 text == model_answer[2].text; marks sum 2.0. All True.

## Asks

- s02 (`two`, Meera / Kabir / Both): right answer Kabir ("No, it cannot. Its results: ruin for the economies and the people") matches the bank's verdict. Meera (Yes, describing what Shock Therapy set out to do) is the guide's named trap: a definition in place of a judgement. "Both" is a real hedge students write; "can it be called" wants one side. The verdict is not yet on the board when asked. Fine.
- s04 (`mcq`, which pair earns both marks): right answer "The ruble fell sharply + people pushed into poverty" covers the economy and the people, as the two points do. Wrong 1 "Industries sold cheap + ‘the largest garage sale in history’" is one idea twice (both inside point 1): a real mistake. Wrong 2 "A stagnant Soviet economy + Gorbachev’s reforms" is pre-1991, the "after the disintegration" trap (guide 7.9). Points not yet on the board when asked. Fine.

## Screens

No overflow, hidden or error at 360x640, 390x844, 1280x720 (report.json). The 222-character point 1 shows whole at 390x844 (five lines).

## Problems

1. **s05: point 1 body is 222 characters in one `point` block; the guide sets 200 and scripts this very question split.** Guide section 2 (Q3) and section 3 ("Body: `point.text` (200 characters), the rest as `write` + `wrap` lines ... the mark on the last line"). It renders without overflow now, and the teachers' words are intact, so no mark is lost; but the copy does not follow the subject's layout, and Sir's s05 line "Phir tumhari line: ruble sharply gira ..." announces "your line" (the sentence the student chose in s04) while it is not a line of its own.
   Exact fix in s05 `board`:
   - point item: keep `"n": "1."`, `"head": "Economic collapse:"`; set `"text": "The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’."` and remove its `"mark"`.
   - add after it: `{"at": <time of say[2], e.g. 2.15>, "type": "write", "wrap": true, "text": "The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989.", "mark": "1"}`.
   - Then rerun validate.py, compare.py, build.py and the three test.js runs.

Nothing else: every mark-earning line is present, word for word, in the teachers' order, and the marks add to 2.

Examiner verdict: FIX

1. s05: split point 1 as guide section 2 (Q3) shows: first sentence (ending ‘…garage sale in history’.) in the `point` with no mark; second sentence ("The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989.") as a `write` + `wrap` line timed to say[2], carrying `"mark": "1"`. Teachers' words unchanged.
