# Writer notes

## 2026-12-21 (writer, after ask-review-1)

Checked every fix of `review/ask-review-1.md` on disk; all five were already in (previous writer). Nothing in `lesson.json` changed in this round.
1. s01 states the two book terms first; s02 sorts 4 cards (Partners' salary, Partner's loan interest, Rent to a partner, Interest on capital) into "Charge against profit" / "Appropriation of profit". In.
2. Hook and intro pose the question ("Partner ki salary bhi?"), they do not tell it. In.
3. Figure part `appitems` ("Partners' salary" in the Appropriation A/c box) shows in s04, after the paper's MCQ. In.
4. Praise uses the terms (11 words). In.
5. The two status lines are gone. In.

Voice: all 17 clips current; speech check 17 of 17 pass. Rebuilt and retested (19:27).
Open (shared player): at 360x640, after a wrong B then the right A, option D of the paper's A/R card is cut off at the bottom
(test `hidden`: "card: D…"). Both marked options wrap to 4 lines (the ✓/✗ icon narrows them); the bubble is a fixed 62 px and
the xl card is capped at 77% of the frame (`player.css`, phone `[data-sz="xl"]`). The paper's options cannot be reworded and the
prompt is one line already, so the lesson has no lever left. Same fault in c12-eco-national-income-01.

Tests 21:00-22:45: after the rebuild at 20:30 (player change of 19:44) every screen test on the machine stalled mid-clip ("did not reach the end", ~920 s) under heavy load (load 15-30, 85 MB RAM free), in every subject. Last clean passes: see the report to the coordinator. Rerun: zsh scratchpad/retest.sh c12-acc-partnership-basics-01 when the machine is quiet.
