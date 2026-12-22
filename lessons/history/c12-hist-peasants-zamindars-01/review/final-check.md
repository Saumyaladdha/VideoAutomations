# Final check: c12-hist-peasants-zamindars-01 (History, 1 mark, Assertion and Reason)

Checked on 21 December 2026: `lesson.json` (17:53), `index.html` (18:34), screenshots of 18:34 to 18:35 (made after the last change to the lesson). Independent reviewer; nothing was edited except this file.

## Every ask

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | sort: 3 cards into True / False | The question card with the paper's four options; the figure shows only "Village" and the arrow "desert"; wavy underlines on the two halves of (R) and on "ineffective". Sir has said: two statements on desertion; the Reason has two halves, the Assertion one claim; "recall the chapter: is each true or false?" | pass | Nothing on the screen says which statement is true. The student needs the chapter: uncultivated land was relatively easy to get, there was competition over labour, so desertion was effective. This is the two checks the copy needs, and the trap ((R) true, (A) false). The key is right: both (R) cards True, (A) False, then Ans. D. |

Other checks on the ask:
- Prompt "Put each of the 3 statements under True or False." says what to do and how many; the card adds "Tap a card, then its box".
- Praise 14 words, word and reason. Nudges 11 to 14 words, each ends "phir socho". No sentence over 16 words.
- Sir's Hinglish uses the paper's words (village, desertion, uncultivated land, cultivation, labour, compromise).
- Facts against `question.json`: the three board points are the teachers' sentences word for word; "Ans. D. (A) is false, but (R) is true." with 1 mark; Sir names the option by letter and words; (R) is said to be why (A) fails.
- Hook, intro, headings and the figure before the ask do not name the answer. The line "So desertion was effective" and the two green boxes appear only after the answer.

Earlier review (`ask-review-1.md`):
1. Prompt: applied word for word.
2. Cards carry (R), (R), (A): applied, in shorter words than asked ("(R) Easy land", "(R) Labour competition", "(A) Desertion ineffective"). "Labour in demand" is gone. Accepted; see polish 1.
3. "gaon" to "village", "kheti" to "cultivation": applied.

## Every screen

Looked at: all 15 screens of `test/360x640-wrong/` (both sheets, and `05_ask-s02.png`, `13_0-2-end.png`, `14_end.png` singly), the 12 of `test/1280x720/` (sheet, and `05_ask-s02.png`, `11_end.png` singly; this size shows the same phone frame in the middle of the page), the 12 of `test/390x844/` (sheet).

No screen fault found.
- Nothing covers anything; no line is cut off at the right edge; all three cards and both boxes are fully visible at 360x640 (`05_ask-s02.png`).
- Only the boxes and cards look tappable. The underlined phrases in the question are wavy underlines, not buttons.
- The figure is a plain flow diagram (village, arrow, two boxes, one result line). No people, no empty box.
- When the ask opens at 360x640 the question card is behind the answer card; the question is one tap away (page icon), and the cards name (R) and (A).
- The part ends with "Ans. D. (A) is false, but (R) is true. ✓ 1" (`390x844/10_0-2-end.png`); the end screen shows the model answer block with "Marks: 1 of 1" (`14_end.png`). Complete for a 1-mark option answer.
- No "draft" tag, no Devanagari on any screen.

## The numbers

- `validate.py`: PASS, 0 errors, 1 warning (1 section; allowed for 1 mark). Voice 45 s of 75 s, 1 ask (1 or 2 allowed), first ask at 17 s, longest talk 28 s.
- `test/360x640-wrong`, `test/390x844`, `test/1280x720` `report.json`: finished true; errors, overflow, hidden, sizeChanges, figure all empty. Wrong-first run: wrong plan, then right plan, 5 XP.

## Polish (does not block)

1. Card wording, s02: "(R) Easy land" is loose English. Use "(R) Land easy to get" and "(R) Competition over labour" (the paper's words); "(A) Desertion ineffective" stays. Screen text only, no voice change. There is room: the card has free space below the three cards at 360x640.
2. Figure, the small labels "Excessive revenue demand" and "Panchayat: no compromise" are about 10 px high at 360 wide (`13_0-2-end.png`): readable, but the smallest text in the lesson. One size up if the layout allows.

Verdict: PASS
