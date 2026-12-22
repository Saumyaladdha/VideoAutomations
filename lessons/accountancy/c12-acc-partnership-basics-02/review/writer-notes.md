# Writer notes

## 2026-12-21 (writer, after ask-review-1)

1. s02 pick removed (scene and its five clips gone); `fig_case.py` no longer draws the three tap boxes (figure `due` 400 × 130). Part (i) is now
   asked in s03 straight after the two dues, on the paper's own options. The red "only out of profit … only ₹ 90,000" line and
   "To poora nabbe hazaar interest me hi jaayega" moved to s04, after the answer.
2. Intro was already neutral ("Deed 10% interest on capital deti hai."); s03 says the dues as plain facts (no "par", no "kam").
3. s04 writes the book's words once: "Interest on capital is an appropriation of profit: it is allowed only out of profit.", then the limit,
   the ratio 1 : 2, the working and the answer (D).
   Nudge (A) ₹ 50,000 no longer states the limit (it points to the due and profit bars); praise of (D) names both steps.
4. Not needed (pick removed).
Consequence: with the pick gone all three asks were mcq and validate.py failed ("every ask is the same kind"). Part (iv), which the analysis
named as one of the three rules, now has its own ask: s08 `tiles` with the paper's four values in the paper's order (₹ 50,000 / ₹ 10,000 /
Nil / ₹ 16,667), each wrong tile a computed mistake (deed's 10% in a loss year; ₹ 30,000 × 1/3; ₹ 50,000 / 3). Sir says only the facts
before it (loss, the deed's 10%); the rule comes in s09 after the answer. Asks: mcq (i) paper, mcq (ii) paper, mcq (iii) paper, tiles (iv).
Voice recorded again: s03, s03_w0, s03_ok, s04, s08, s08_w0, s08_w1, s08_ok, s08_w3, s08_hint, s09 (11 clips); speech check 32 of 32.

Tests 21:00-22:45: after the rebuild at 20:30 (player change of 19:44) every screen test on the machine stalled mid-clip ("did not reach the end", ~920 s) under heavy load (load 15-30, 85 MB RAM free), in every subject. Last clean passes: see the report to the coordinator. Rerun: zsh scratchpad/retest.sh c12-acc-partnership-basics-02 when the machine is quiet.

## Final-check fixes, 22 December

Fix 1 (part (iv) has no extra ask). The tiles ask in s08 is removed, with its clips (s08_ok, s08_w0, s08_w1, s08_w3, s08_hint are no longer used).
s08's third sentence is now hi "Trap yahi hai: deed ka 10% dekh kar interest mat likh dena." en "The trap: do not write interest just because the deed
gives 10%." The board is unchanged (heading, question, mark, "Deed: interest on capital @ 10% p.a."); s09 (the rule, Answer (C) Nil, 1 mark) is unchanged.

Fix 2. s03, s05 and s06 (the paper's MCQs for parts (i), (ii), (iii)) already carried "paper": true. No ask was added or changed.

One more change, to keep the validator's 45 s rule: without the (iv) ask the talk from s06_ok to the end was 45 s by its words (43 s recorded).
The second sentence of the s06 praise lost two words: hi "Poora interest allowed; remaining nabbe hazaar me Babita ka one-third." en "Full interest
is allowed; of the remaining ₹ 90,000, Babita gets one-third." (was "Ab poora interest allowed hai; ..."). Its meaning is unchanged.

Numbers: no new option; the paper's options of (i)-(iv) are unchanged.
Voice recorded again: s08, s06_ok (2 clips, --cap 900). Speech check 27 of 27.
validate.py: PASS 0 errors, 1 warning (₹ 30,000 of s06 visible from s04's working) · pattern T A:mcq T A:mcq A:mcq T T T · 27 clips · longest talk 43 s.
Built 11:32; tests 390x844 PASS (21 screens), 360x640 --wrong PASS (31), 1280x720 PASS (21): errors, overflow, hidden, sizeChanges, figure all 0.
Screens looked at: s08 at 360 (question card, deed line, the trap sentence in the bubble, no ask card), s09, the end sheet (4 of 4 marks).
