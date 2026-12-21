# Visual-first review, round v1: c12-bst-nature-of-mgmt-03

Fresh reviewer (not the writer). Read: rules/visual-first.md, figure-guide.md, schema.md, subjects/business-studies/guide.md, lesson.json, question.json, plan.md, review.md, make_lesson.py / fig_mgmt.py and the five fig_*.svg. Ran validate.py (PASS, 0 warnings, 8.2 min with all branches) and read compare.json (4 variety warnings). Opened every contact sheet at 390x844, 360x640-wrong, 1280x720; all are newer than index.html (18:38, sheets 18:40 to 18:45), so no rerun was needed.

## What I checked

**Opening (visual-first §1).** After the intro, s01 shows only the question card and Sir says "Card dekho: explain the following, aur neeche teen headings". Then the s02 lightning blitz starts about 8 s in. So there is a playable moment within 10 s, and it differs from the two peers: 01 opens on a real scene plus `two`, 02 on a story picture plus `cell`. But nothing in the situation is drawn, and the first thing Sir does is half-read the card.

**Story and character (§0b).** There is no named person anywhere: "ek company", "ek manager", "ek bachcha", four faceless figures in fig_goal. Both peers carry a character through (CARO Tech's project manager; Sana and Mihir). This is the main reason this lesson still feels like dictation.

**Discovery (§0).** The predicts exist: lightning, s04 scattered arrows turning into united arrows, s08 on the day timeline. But only s04 and s08 have a real "see it happen" moment. s05 and s06 are pure dictation.

**Pace (§3).** Main-path speech is about 340 s (2.3 words/s on say, right-option say and ok_say), which is inside 330–500 s for 6 marks. There are 8 asks, at the top of the 5–8 range. Most gaps are 25–40 s. One gap is not: from the s04 answer to the s07 ask (s04 ok + s05 + s06 + s07 say) Sir talks for about 70 s with no student action. In that stretch s05 and s06 have Sir reading copy lines aloud in English ("Ab ek line aur: its success is judged…", the full list of five functions). Several ok-lines also read the whole English copy line ("Copy par likho: …") in s04, s07, s08, s09 and s11.

**Every idea has a visual (§2).**
- (i) has fig_goal, with the swap to united arrows, the 5,000-heater label and the success bar.
- (ii) has the five function boxes, the "together, again and again" loop and the manager's day timeline. These are good, and the colours stay the same in fig_world's dots.
- (iii) has the student's line struck through in red, the four-buildings figure and the India/Japan draw.
- The India/Japan draw shows nothing that differs except a caption: both boxes have identical dots.

**Correctness.** All three points are word for word the bank's model answer, split across point, write and indent lines with no word lost:
- (i) the point holds sentences 1 and 2; then "Its success…"; then the example in two lines.
- (ii) the point holds sentence 1; then "A manager performs… simultaneously…"; then the example in two lines.
- (iii) the point holds sentence 1; then "A school…"; then "The basic functions…" in two lines.

Each point carries mark 2 on its last line, for a total of 6. The facts check out:
- multi-dimensional = work, people and operations;
- dynamic function as the wrong option in s07;
- planning, staffing and controlling mapped to the manager's day.

No answer is given away before its ask: the loop, "= Controlling", the point text and the "2 marks" bracket all appear at `ans`/`ok`. One colour problem in s10, see fix 5.

**Screens.** No overflow, hidden or size-change entries in any of the three reports, and every ask was found. Nothing is cut off or overlapping. Two small readability problems:
- In fig_day, the 15 px labels under the timeline ("plans next month", "recruits staff", "checks output") are at the readable limit on 360x640.
- In s06, the hidden loop and timeline leave a large empty band between the boxes and the point.
fig_orgs (H 130) and fig_world (H 120) are below the 150 minimum height in figure-guide.

**Hinglish and props.** The Hinglish is natural, with one typo ("kat-te" in s09). No prop repeats in a row: lightning, pick, mcq, mcq, pick, mcq, sort, mcq. compare.json warns that pick appears in 2 of 3 chapter lessons, that where-on-figure is shared with peer 01, and that the sort carries the device predict-then-see, which does not suit it.

## Fixes

1. **s05, s06, s07 (the 70 s with no action, and the dictation).** Cut s06's say to one line ("Doosra point, continuous: ek series of functions."). Turn s06 into an `order` ask (device `order-the-copy`, or `next-step` if compare prefers): "Put the five functions in the book's order", with Plan, Organise, Staff, Direct, Control as 5 lines. Show each box c1…c5 as the student taps it. Keep the `point` and the "dukaan band nahi hoti" line as the ok_say. s07 then becomes the surprise: "Tumne ekdum neat line banayi, par kya manager sach me ek ke baad ek karta hai?" Its mcq stays. In s05, drop "Ab ek line aur: its success is judged by…" as speech. Say the why instead ("Season ke end me kaise pata chalega ki management successful thi? Kitne heaters bike, target ke against."), fill the success bar on that sentence, and let the board write the copy line.
2. **s02, s03 (keep asks at 8 and clear the pick and where-on-figure compare warnings).** Remove the s03 `pick`. Move its predict into the lightning: replace card 4 "Each point here carries 2 marks." (true) with "The printed heading alone earns the 2 marks." (false). Change ok_say line 1 to match, e.g. "Heading akele se do marks nahi milte, dekho kyun." s03 then has no ask: Sir builds fig_copy part by part (head, sent, ex) and shows `mk` with the "2 marks" bracket over the lines and example as the surprise. Move "the following matlab sirf yehi teen, isi order me" into s03's say. Gap from s02 to s04 is about 23 s, which is within the rule.
3. **s01 and the whole lesson (one character, §0b).** Give the story one named manager, e.g. "Meera, a sales manager whose company sells heaters". Change only the Hinglish say; the copy stays the teachers' words.
   - **s01:** "Meera ek company me manager hai, aur ye question uske kaam ke baare me hai: teen characteristics, chhe marks." Show fig_goal's four people and the target as the first picture (move fig_goal into section 1, or add a small opening figure with Meera and her team) instead of reading "explain the following".
   - **s04:** "Meera ki team me char log, sab apni direction me."
   - **s05:** "Meera ka target: 5,000 heaters is winter."
   - **s08:** "Meera ka ek din."
   - **s11:** "Meera India me, aur uski company ka ek manager Japan me."
4. **s04, s07, s08, s09, s11 ok-lines (dictation).** Stop reading the full English copy line aloud ("Copy par likho: a manager performs these functions simultaneously, not one after another and then stops."). Say only the scoring keyword and let the board write the line, e.g. "Copy par ye line jaati hai, aur keyword hai simultaneously." This saves about 25 s of main path, which pays for the new order ask.
5. **s10 (colour misleads the sort).** In fig_orgs, Firm is blue (s1), the same as the "Economic" bin, which gives that card away. School is green (s3), the same as the "Political" bin, which pulls it into the wrong box. Recolour all four buildings with one neutral pair (`s7 f7`, label `t7`). The icons (cross, flag, chimney, bell) and labels already tell them apart. Also change the sort's device from `predict-then-see` (compare warning). Use a device compare accepts for sort, or give the reason in plan.md.
6. **s10 and s11 figures.** In fig_mgmt.py:
   - Raise fig_orgs to viewBox height ≥ 150, putting the labels at y ≥ 130 with more air.
   - Raise fig_world to ≥ 150 and draw it with the palette classes (`ln`, `s1…s6`/`f1…f6`, `lb`, `t2`) instead of inline styles.
   - Make fig_world show "the way differs": the same five coloured dots for both managers, but in a different arrangement (a line for one, a circle for the other), labelled "same 5 functions" and "different way". This way the picture, not only the caption, carries the line.
7. **s09 Hinglish.** Change "yahin sabse zyada marks kat-te hain" to "yahin sabse zyada marks katte hain".

After the fixes, run validate.py, compare.py, build.py and the three test.js runs. Confirm that the asks stay at 8 or fewer, that no gap between student actions exceeds about 35 s, and that main-path speech stays at or under 500 s.

Visual verdict: FIX
