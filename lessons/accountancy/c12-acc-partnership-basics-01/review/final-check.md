# Final check: c12-acc-partnership-basics-01 (1 mark, Assertion and Reason)

Checked 22 Dec 2026 by a fresh reviewer who neither wrote nor reviewed this lesson. Read: `lesson.json` (21 Dec 19:09), `question.json`, `review/ask-review-1.md`, `review/writer-notes.md`, the rules (teacher-review.md v2, figure-guide "Nothing covers anything", accountancy guide).
Screenshots are current: `index.html` built 22 Dec 11:08:43, after the shared `player.css` change (11:08:24); tests ran 11:08 to 11:10, all newer than `lesson.json`.

## Numbers

- `validate.py`: **PASS, 0 errors**, 1 warning (1 section; the warning itself says 2 are enough for a 1-mark question). Pattern T · sort · mcq · T, 17 clips.
- `test/360x640-wrong`, `test/390x844`, `test/1280x720` `report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figcut, tapWarnings all empty. The wrong-first run tapped a wrong sort plan, then the right one; wrong B, then right A.
- The question has no amounts (checked in Python: no ₹ figures in `question.json`), so nothing to recompute. Checked in Python instead: the card's four options are the paper's text, letters and order exactly; only (A) is keyed right, which matches the teachers' answer "(A)".
- Timing from `dur.json`, main path: intro 4.9 + s01 9.87 + s02 4.01 + praise 6.02 + s03 8.19 + praise 5.83 + s04 16.9 + end 9.52 = **65.2 s** (limit 75 s). First ask at about 18.8 s (limit 20). End 9.5 s (limit 10). 2 asks (1 mark allows 1 or 2), one of them choose-one.
- Word counts (spoken line): praise 13 and 12 words; nudges 14 to 16 words, every one ends "phir socho"; no sentence over 16 words. No Devanagari in any board item.

## The asks

| Scene | Kind | On the board / said before it opens | Verdict | Why |
|---|---|---|---|---|
| s02 | sort, 4 cards into "Charge against profit" / "Appropriation of profit" | Figure: Income → P&L A/c → Charges; Net profit → P&L Appropriation A/c → Partners (no items in either box). The two book definitions written. Hook/intro only pose "A partner's salary too?". | pass | No naive rule wins: "salary and interest are expenses" puts Partners' salary and Interest on capital in the wrong box; "anything paid to a partner is an appropriation" (the figure's arrow to Partners) puts rent and loan interest in the wrong box. Getting all four needs the chapter: the partner as owner, lender or landlord. Boxes use the book's terms. All four bins right (salary, interest on capital: appropriation; loan interest, rent: charge). The hint restates the test ("paid even in a loss?") without naming a card. Rent · Loan interest appears under Charges only after the sort. |
| s03 | mcq, the paper's own options (A)-(D) | Definitions; sort result (praise: "salary and interest on capital are appropriations"); question card with the A and R phrases underlined; Sir gives the method ("put because after A"), not the verdict. "Partners' salary" in the Appropriation box is still hidden. | pass | The paper's own 1-mark question; the guide's pattern for misconception-check (sort Charge / Appropriation, then the A/R ask). R being true rests on the student's own sort, not on anything Sir wrote. The deciding step (A) against (B), the link, is not on the board: Check A, Check R, Link and the figure item come only in s04. One right answer (A). Each wrong option is a real mistake (B: both true but no link; C: salary taken as a charge; D: both false), and each nudge points to the board without naming the letter. |

## The fixes from ask-review-1

1. Definitions first, then the sort with the book's terms as the boxes and 4 cards: **applied** (s01 writes both definitions; s02 bins and cards as asked).
2. Hook and intro pose the question rather than tell the answer: **applied** ("Partner ki salary bhi?"; hook "Is a partner's salary one too?").
3. The figure label "Partners' salary" in the Appropriation box moves after the MCQ: **applied** (`appitems` at s04 0.55).
4. Praise names the terms: **applied** ("Rent aur loan interest charge hain; salary aur interest on capital appropriation.", 13 words).
5. Status lines removed: **applied** (none in `lesson.json`).

The writer's open player issue (option D cut off at 360x640 after a wrong B then right A) is **gone** after this morning's player change: `360x640-wrong/14_after-s03.png` shows all four options, A green with a green letter badge and B red with a red badge; `hidden` is empty.

## Screens

Looked at both 360x640-wrong sheets and every ask and end screen singly (02, 04, 07, 08, 09, 14, 16, 17, 18), the 1280x720 sheet with 06, 07 and 12_end singly, and the 390x844 sheet.

- Nothing covers anything: the figure labels are clear of each other; "Rent · Loan interest" and "Partners' salary" each appear in space left free for them. Text that slides under the pinned figure is normal board scrolling.
- Nothing cut off: all four sort cards and both bins visible (02, 04); all four paper options fully visible before and after answering at 360x640 (09, 14).
- Tapping: the sort says "Tap a card, then its box"; cards and bins look like buttons; nothing else does.
- The figure is a clean flow chart (Income, P&L A/c, Appropriation A/c, Charges, Partners): no clip-art, no empty boxes.
- Exam copy (16, 17): Check A: correct; Check R: correct; Link: R explains A; Answer: (A) … with [1]. The end (18_end, 1280 12_end): the model-answer block holds "Answer: (A) Both A and R are correct and R is the correct explanation of A. ✓1, Marks 1 of 1", the complete exam answer for a 1-mark A/R. No end line cut at the right edge.
- No "draft" tag, no Devanagari.
- No `NN_end-answer.png` in this run. `18_end.png` already shows Sir's last line in the card, and 1280 `12_end.png` shows the settled "Question complete" card.

No screen faults.

## Small polish (does not mislead a student; not required)

- While the paper's MCQ is open at 360x640 (`09_0-2-ask.png`), the A and R statements sit under the card. They are one tap away through the header's question icon ("See the full question"); at 390x844 and 1280x720 a "Full question ▾" button shows above the card. This is how the shared player works, so the lesson passes check B5.
- `s02_w0` nudge 7.02 s and `s02_ok` praise 6.02 s are 0.02 s over the 7 s / 6 s guide. Inaudible; validate passes them.
- The end card "Both true? Read 'A because R' first." repeats remember item 3.

## Fixes

None.

Verdict: PASS
