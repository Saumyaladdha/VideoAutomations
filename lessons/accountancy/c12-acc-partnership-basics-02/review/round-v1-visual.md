# Visual review, round v1: c12-acc-partnership-basics-02

Reviewer: fresh visual reviewer (did not write the lesson). lesson.json was not edited.

## What I checked

- **Rules read:** visual-first.md, figure-guide.md, schema.md, subjects/accountancy/guide.md. Lesson files read: lesson.json (dumped scene by scene), question.json, review.md, fig_firm.py and the five SVGs. I rendered all five figures (render_svg.js) and the firm figure from sibling 03 and the flow figure from sibling 01.
- **validate.py:** PASS, 0 errors, 0 warnings, about 6.2 min of speech in all (every branch). Main path, counted from the right answers only: 613 words, about 267 s. The limit for 4 marks is 200 to 320 s, so this is OK.
- **compare.py:** PASS.
- **Screens:**
  - All three test runs are newer than index.html: index.html was built at 18:33 and the tests ran from 18:35 to 18:39.
  - Every report shows finished, 0 errors, 0 overflow, 0 hidden and 0 size changes.
  - I opened all the 390×844 sheets (4) and 360×640-wrong sheets (5), and the 1280×720 sheets (4). Nothing is cut off or overlapping, and the figures are readable at 360. The `due` figure's 15 px labels are the smallest, and they are still legible.
- **Opening:**
  - Within 10 s of the intro, the `firm` picture builds part by part as Sir tells the story: partners, capital bars, deed, cash box. Sir does not read the case. He tells it in three sentences and underlines ratio, capA, capB and rate, then highlights profit, as he names them. Good.
  - Then comes a role ask: "You keep the books: whose claim stands?" It is decided by looking at the bars. Good.
- **Different from the siblings:**
  - 01 opens with an examine and uses a P&L→Appropriation flow figure.
  - 03 opens with a GreenLeaf scene and a pick.
  - 02 opens with a role mcq.
  - The 02 and 03 opening pictures share the scene kit (people with capital bars) but are different scenes. This is acceptable.
- **Something to see for every main idea:**
  - (i): bars of due against profit, the limit line, two candidate splits, cross and tick.
  - (ii): the flow boxes.
  - (iii): profit, then full interest, then the remaining part split 2 : 1.
  - (iv): deed, empty cash box and loss, with the "interest?" arrow crossed out.
  - Colours are consistent throughout: Abha blue, Babita orange, profit green, deed and interest purple, remaining gold, red only for the short, the limit and the loss.
- **Figure correctness:** I recomputed every bar to scale.
  - firm: ₹ 10,00,000 is twice ₹ 5,00,000.
  - due: 1,50,000 → 300 px, 90,000 → 180 px, short 60,000 → 120 px. Rohan's bar is 60,000/30,000 and the 1 : 2 bar is 30,000/60,000.
  - big: 2,40,000 → 300 px, 1,50,000 → 187.5 px, remaining 90,000 → 112.5 px, split 75/37.5.
  - All match the board numbers.
- **No giveaways before an ask:**
  - The tick and cross on `due` come only at ok.
  - The `big` remaining piece is a plain dashed gold "Remaining" until the s09 answer (`split` at ok:2.3).
  - The flow's box2 and box3 come at ok.
  - The loss arrow's cross and "Nil" come at ok.
  - The word cards no longer name Babita.
- **Copy against question.json `model_answer`:**
  - (i): the two dues, "Total due … but the profit is only ₹ 90,000.", "…appropriation, so it cannot exceed the profit.", "Ratio of interest due = 1 : 2", "Abha = ₹ 90,000 × 1/3 = ₹ 30,000", "Answer: (D) ₹ 30,000" [1].
  - (ii): the entire ₹ 90,000 line, then "Answer: (C) Nil" [1].
  - (iii): the "full interest is allowed" line, Remaining = ₹ 90,000, Babita ₹ 30,000, "Answer: (B) ₹ 30,000" [1].
  - (iv): the only-out-of-profits line, then "Answer: (C) Nil" [1].
  - 1 + 1 + 1 + 1 = 4. Two model-answer clauses are spoken but not written: "(₹ 60,000 is her interest on capital…)" and "The loss is simply shared 2 : 1". The second is also a lightning card. Round 2 accepted both, and I do too.
- **Hinglish:** natural ("galle me profit", "Rohan ne ye limit pakdi"). Screen text is English, except for one player string (see the note below).
- **Props in a row:** asks are mcq, mcq+bet, order, tiles, mcq, lightning. Six asks is at the top of the 4 to 6 range for 4 marks.

## What fails: the student's hands are idle for about a minute, and the key idea of (i) is told

Timing of the main path at 2.3 words/s:

| Stretch | Words | About |
|---|---|---|
| intro + s01 + s02 say, until the first ask | 25 + 50 + 41 | 40 s after the intro (rule: 20–30 s) |
| s02 ok → s03 → s04 → s05 say, until the s05 ask | 18 + 32 + 40 + 40 | **56 s** with no interaction |
| s05 ok + s06 say, until the order ask | 48 + 25 | 32 s |
| s06 ok + s07 say, until the tiles ask | 24 + 7 | **13 s**: two asks almost back to back |
| s07 ok + s08 + s09 say | 30 + 25 + 20 | 33 s |
| s09 ok + s10 say | 46 + 31 | 33 s |

The 56 s stretch is exactly where the lesson's main idea sits: interest allowed cannot exceed the profit. visual-first §0 says the student predicts it first. Here Sir says it in s04 say[1], and the limit line just appears. The order ask in s06 sits 13 s before the tiles of s07 and is the easiest ask in the lesson, because "profit first" is obvious. Moving that ask slot to s04 evens out the rhythm, turns the key idea into a discovery, and keeps the lesson at 6 asks.

## Fixes

1. **s04: make the limit a predict-and-see pick (the most important fix).**
   - **In `fig_firm.py` (the `due` figure):** add two tappable parts:
     - `data-pick="p90"`: a transparent rect over the right end of the profit bar, about x 180–220, y 70–106;
     - `data-pick="p150"`: a transparent rect over the right end of the due bar, about x 300–340, y 18–52.
     
     Then regenerate with `--write`.
   - **s04 say**, two sentences:
     - hi "Dono ka due milakar dedh lakh hai, aur galle me profit sirf nabbe hazaar." / en "Together the dues come to ₹ 1,50,000, and the cash box holds only ₹ 90,000."
     - hi "Tum accountant ho: interest kahan tak de sakte ho, bar par tap karo." / en "You are the accountant: tap how far you can pay interest."
     
     Keep `prof` at 0.6 and the first write at 0.7.
   - **The ask:**
     - `{"kind": "pick", "device": "predict-then-see", "prompt": "Tap where the interest allowed must stop", options p90 (ok) and p150}`.
     - p150 say: "Dedh lakh due zaroor hai, par interest kis cheez me se diya jaata hai? Galle me kitna hai, phir socho."
     - p90 say: [0] "Sahi pakda! Interest on capital ek appropriation hai, profit me se hi diya jaata hai, isliye profit se zyada ho hi nahi sakta." [1] "To Tanvi ka pachaas hazaar nahi chalega."
     - Add a hint.
   - **Move to `ok` timings:** `short` at ok:0.3, `limit` at ok:0.5, the write "Interest on capital is an appropriation, so it cannot exceed the profit." at ok:0.7, and the `pulse` on `dueA` at ok:1.4.
   - **Delete** the old say[1] and say[2].

2. **s06: remove the `order` ask, so the lesson stays at 6 asks for 4 marks, and so the s04 pick does not land two asks 13 s apart.**
   - say[1] becomes one telling sentence while the boxes build: hi "Saal ke end me pehle profit se interest on capital jaata hai, aur jo bachta hai wahi 2 is to 1 me share hota hai." / en "At the year end, interest on capital comes out of the profit first, and only what is left is shared 2 : 1."
   - Show box1 at 1.15, box2 at 1.45 and box3 at 1.8.
   - Delete the `slots` item and the ask.
   - The tiles in s07 then follow about 15 s after the s05 ok, which keeps the rhythm.

3. **s05: shorten the right option's `say` (48 words, 21 s).** It re-explains what the bars and the copy already show. Make it two sentences:
   - hi "Kya baat hai! Short profit interest due ke ratio me bantta hai, pachaas hazaar is to ek lakh, yaani 1 is to 2." / en "Well done! A short profit is divided in the ratio of interest due, ₹ 50,000 : ₹ 1,00,000, that is 1 : 2."
   - hi "Abha ko nabbe hazaar ka one-third, tees hazaar: na Tanvi sahi, na Rohan, answer option D." / en "Abha gets one-third of ₹ 90,000, ₹ 30,000: neither Tanvi nor Rohan is right; the answer is option (D)."
   - Re-time the ok writes to these two sentences: cross ok:0.3, tick ok:0.6, "Ratio of interest due = 1 : 2" ok:0.8, "Abha = …" ok:1.3, Answer ok:1.85.

4. **s02: get to the first ask sooner (now about 40 s after the intro).** Delete say[0], "Ab tum is firm ke accountant ho.", because the intro already made the student the accountant. Shorten say[3] to hi "Tum kiski baat maanoge?" / en "Whose claim do you accept?". Shift the board `at` values down by one sentence (pulse abha 0.2, status 0.4, pulse babita/capB 1.2, status 1.4).

5. **s10 lightning, card 3:** "Abha gets a part of it, as in part (i)." has an unclear "it". Change it to "Abha gets a smaller interest, as in part (i)." (still false).

After the fixes: run validate.py, which must stay within 200–320 s main path and 6 asks, and must have no two kinds in a row (mcq, pick, mcq, tiles, mcq, lightning). Then run compare.py against 01 and 03, because 03 also uses a pick, at s02. Then run build.py and the three test.js runs, and check the s04 pick targets at 360×640.

**Note for the orchestrator (player, not this lesson):** the lightning ask shows Hinglish on screen. `pipeline/player/asks.js:208` writes "Nahi, ye galat hai." / "Nahi, ye sach hai." into the bubble (seen at 360×640, screens 50 and 51). The on-screen text should be English ("No, it's false." / "No, it's true."). Add it to `pipeline/KNOWN-ISSUES.md` or fix it in the shared player.

Visual verdict: FIX
