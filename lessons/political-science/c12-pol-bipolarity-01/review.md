
## Changes made (round 1)

Examiner (review/round-1-examiner.md)
1. USSR word card, wrong fact. Applied, using the content reviewer's wording (content fix 3): `words[1][2]` is now "Event (iv) is its disintegration." The examiner's own text ("The revolution that led to it and its disintegration are two of the four events.") fixes the fact. But before Ask 1 it would still tell the student that (ii) comes first and (iv) last, which guide 7.13 and the content reviewer rule out. The wording used corrects the same fact and gives away no order.
2. "Gen. Secretary" changed to "General Secretary" in the slot. Tried and retested: 390x844 and 360x640 pass, but 1280x720 FAILS ("too wide: (i) Gorbachev became General Secretary"). The hand is larger there and the row is cut at "Secretar". `slots` rows cannot wrap (`.hw` is nowrap), so a cut-off copy line would be worse than the dotted short form. "Gen." stays, which is the content reviewer's fix 4. The limit is logged in pipeline/KNOWN-ISSUES.md and in plan.md under Needs. Restore "General" once slot rows can wrap.

Content (review/round-1-content.md)
1. s02 nudge for line (iii): changed to the two given sentences ("Wall tabhi gir sakti thi, jab East Europe par Soviet control dheela pada." / "Wo dheel jis event se aayi, wo pehle aayega, phir socho."). The ok_say reason is unchanged.
2. s03 nudge for (C): changed to "Dono ends copy se match karte hain, par mark chaaron numbers ka hai." / "Is option ke beech ke do numbers, copy ki row two aur row three se milao, phir socho."
3. USSR word card: applied as given (see examiner 1).
4. "Gen." kept and the slot-wrap limit added to pipeline/KNOWN-ISSUES.md (see examiner 2).
5. The predict hook now pays off in the (B) praise. validate needs one sentence per entry, so it is three entries: "Zabardast!" / "Guess C tha?" / "Wahi trap tha: B aur C sirf beech me alag hain, aur hamare order me event one, three se pehle hai."
6. s01 sentence 0 changed to "Command do hisson me hai: chronological order me arrange karo, aur correct option choose karo." The `ord`/`opt` marks were retimed to 0.32/0.78, where Sir says those words.
   The fixes took the main path to 235 words, over the 100 s target (validate warning), so it was trimmed to 228 words (99 s). Intro sentence 0 became "Pehle ek option mann me choose kar lo." In s01 sentence 1, "word hai became" became "became hai". In s02 sentence 1, "ho hi nahi" became "ho nahi". No fact or reason was cut.

Screen (review/round-1-screen.md)
1. Year chain split into two blue `write` lines: `1917 → 1985 → November 1989 →` at ok:2.2 and `December 1991` at ok:2.76, when Sir says "December". "December" and "1991" no longer split at 360x640; checked on the 360, 390 and 1280 sheets. A KNOWN-ISSUES entry suggests no-break spaces between a month and its year.
2. s03 scene title renamed. The suggested "Match all four" still wrapped the heading to two lines at 360 and 390 ("ARRANGE, THEN PICK THE OPTION · MATCH ALL FOUR"), so the title is now "Match". The heading is one line at 360 and the "option" repeat is gone.

Checks after the fixes: validate PASS (0 errors, 0 warnings, 15 clips) · compare PASS (0/0) · build OK · test.js 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (no overflow, hidden or size changes) · script.md exported. All three contact sheets checked by eye.

## Round 1
- Examiner: FIX: USSR word card stated a wrong fact ("its birth" as an event); "Gen. Secretary" shortens the bank's words (review/round-1-examiner.md)
- Content: FIX: (iii) nudge and (C) nudge gave the answer away, USSR card leaked first/last order, predict hook not paid off (review/round-1-content.md)
- Screens: FIX: "December" split from "1991" at 360x640; s03 heading repeated "the option" (review/round-1-screen.md)
Fixes for the writer:
1. USSR word card: correct the fact without leaking order.
2. s02 slot (i): restore "General Secretary" (or log the slots-wrap limit).
3. s02 (iii) nudge: rewrite so it does not hand over Gorbachev-before-Wall.
4. s03 (C) nudge: rewrite so it does not say "middle pair swapped".
5. s03 (B) praise: pay off the predict hook.
6. s02: split the year chain so "December 1991" stays whole at 360x640.
7. s03: rename the scene title "The option".
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed. The one refusal ("Gen." kept, because slot rows cannot wrap and "General" is cut at 1280x720) is justified and logged in KNOWN-ISSUES.md. validate PASS 0/0, compare PASS 0/0; three fresh test runs are clean, and every contact sheet was checked by eye. The copy matches the model answer and the order and option were recomputed: (B) (review/round-2-final.md)
Fixes for the writer: none. (Nit for later: restore "General Secretary" in s02 slot (i) once `slots` rows wrap. The video reviewer should check that the end card fits.)
Verdict: PASS

## Visual rework

Opening (visual-first.md section 1, "what would you do"): the student is the curator of a museum exhibition on the end of the USSR. Sir no longer reads the question: the intro sets the role ("Aaj tum ek museum ke curator ho"), and s01 draws the empty wall with hooks 1 to 4 and a crate with the four photos (i) to (iv), one by one, while Sir tells the job in two sentences and highlights "chronological order" and underlines "choose the correct option", then "became" and "broken" in s02. No other lesson of the chapter opens with a role, so this one is its own little game.

Pictures (new script `fig_wall.py`, standard library; `python3 fig_wall.py --write` puts both into lesson.json):
- `wall` (section 1, pinned): museum wall with four numbered hooks, a crate with four photos drawn as simple icons (a flag over a crowd, a leader at a podium, a broken brick wall, a round state in pieces; no portraits), each in its own colour (crimson, blue, orange, purple) with its roman number. After the pick a teal arrow "control loosens" runs from photo (i) to photo (iii). When the order is right the photos swap onto the hooks, oldest first, and each year (1917, 1985, November 1989, December 1991, from the teachers' answer line) is written under its photo as Sir says it: the timeline.
- `hung` (section 2, small): the finished wall for the option match; the end pair and then the middle pair (i), (iii) pulse when Sir warns that two options share their ends.
- Rendered and checked (all parts, start state, pick-time state); labels 18 to 20 units, readable at 360 px.

Interactions (3 asks, main path every 20 to 30 s): s02 `pick` (new, device where-on-figure): "Curator, which photo goes up first: Gorbachev or the Wall?" (the trap of the question, decided by tapping the photo; the Wall nudge is the reviewed round-1 nudge) · s03 `order` (kept: hang all four, the copy; reviewed nudges kept) · s04 `mcq` (kept: the option, the mark). Visual anchors: the hooks (oldest first), the arrow (why Gorbachev comes before the Wall), the years under the photos (timeline), the finished wall (match all four numbers).

Kept: the copy lines and the answer line `Answer: (B) (ii), (i), (iii), (iv)` with its 1 mark, the year chain, all reviewed nudges and hints, words, remember, the end. The s04 option praise no longer refers to a predicted option ("Guess C tha?" dropped with the old predict intro). s03 starts with the part heading "Hang all four" so the tall question card does not sit cut under the subtitles at 360x640.

Main path: before 228 words (about 99 s); after 225 words (about 98 s), within the 100 s limit for 1 mark.

Checks: validate PASS (0 errors, 1 warning: "3 asks for 1 marks (expected 1 to 2)" from the subject profile; kept on purpose, visual-first.md sets 2 to 3 asks for 1 mark and wins where the rules disagree) · compare PASS (0/0) · build OK (19 clips, no audio yet: the voice must be recorded again) · test.js 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS · 390x844 contact sheets checked by eye · script.md exported. Needs a fresh review round before voice.
Note: after this rework compare.py gives one warning: "pick asks are in 2 of 3 lessons (budget: 1 in 2)", because c12-pol-bipolarity-03 (reworked in parallel) also gained a pick. Here the pick is the opening's role decision on the photos. If one lesson must give it up, this s02 pick can become an `mcq` with `"bet": true` on the same two photos.

## Changes made (visual review)

Applied every fix of review/round-v1-visual.md to lesson.json (no generator script besides fig_wall.py, which needed no change).

1. **Year chain is now a `timeline`.** The two blue `write` items ("1917 → 1985 → November 1989 →", "December 1991") are gone. s03 has a `timeline` block `t1` (hold, "Oldest first, with years", at ok:1.25) with the bank's events word for word and the photo colours (1917 Socialist Revolution in Russia, crimson 4; 1985 Gorbachev became General Secretary, blue 1; November 1989 fall of the Berlin Wall, orange 2; December 1991 disintegration of the USSR, purple 5). `reveal` rows 0 to 3 at ok:1.3, 1.5, 1.72, 1.9, beside the `y-*` shows. The gaps "68 / 4 / 2 years later" are drawn by the block. No speech change.
2. **Empty crate hidden.** `crate` is added to the `hide` list of the s03 `swap` at ok:0.3; the after-s03 screens at 390x844, 360x640 and 1280x720 show no empty strip with (i) to (iv).
3. **"General Secretary" restored** in order line 2: "(i) Gorbachev became General Secretary". The slot row wraps cleanly at all three sizes (1280 and 360 after-s03 screens). The `slots` entry in pipeline/KNOWN-ISSUES.md is marked resolved.
4. **Hinglish.** intro[1] is now "Exhibition ka topic hai USSR ka end, aur wall abhi khaali hai."; s02 say[0] ends "…ya Berlin Wall ke tootne ki?" (dev and en updated). The `brk` underline moved to 0.85 and the `c-iii` pulse to 0.87. Net −1 word: main path about 224 words, about 98 s (limit 100 s).
5. **s03 nudge for line (iii)** now points at the arrow: "Upar wala arrow dekho: control kis photo se dheela hona shuru hua?" / "Wo photo Wall se pehle lagegi, phir socho." (dev and en added). The arrow is still visible during the order ask (it hides only at ok:0.3).

Checks: validate PASS (0 errors, 2 warnings), compare PASS (0 errors, 1 warning: pick in 2 of 3 lessons, accepted by the visual reviewer), build OK (19 clips, no audio yet), test.js PASS at 390x844 (asks 3), 360x640 --wrong (asks 6) and 1280x720 (asks 3), all with 0 errors, 0 overflow, 0 hidden, 0 size changes; export_script wrote script.md.

Warnings justified:
- "3 asks for 1 marks (expected 1 to 2)": visual-first.md allows 2 to 3 asks for 1 mark and wins over the older table.
- New: "the teachers' reason gives 1917, 1985, 1989, 1991: write each year on the board beside its event". The years ARE on the board beside their events, in the `timeline` block that visual-first 3b requires; subjects/political-science/checks.py rule 7 only reads `write`/`point` items and order lines, not `timeline` events. Not changed here (a shared subject file must not be edited for one lesson); the check should add timeline `year + label` to its copy text. Added to pipeline/KNOWN-ISSUES.md.

Voice: the changed lines (intro[1], s02 say[0], the s03 (iii) nudge) need recording again at the voice step.

## Visual rework check

Fresh checker (did not write or fix the lesson). Read review/round-v1-visual.md, "Changes made (visual review)", lesson.json, question.json; reran validate; looked at the 390x844 and 360x640-wrong sheets (both newer than index.html 18:28:34, so no retest needed; all three report.json files: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes).

- Fix 1 landed: s03 has `timeline` t1 "Oldest first, with years" with the bank's events and years (1917, 1985, November 1989, December 1991); the old arrow `write` items are gone. On screen (390 10_after-s03, 360 17_1-0-s04) the rows read cleanly with "4 years later / 2 years later" gaps.
- Fix 2 landed: `crate` is in the s03 swap `hide`; no empty (i)-(iv) strip after s03 at either size.
- Fix 3 landed: "Gen. Secretary" appears nowhere; "(i) Gorbachev became General Secretary" wraps cleanly.
- Fix 4 landed: intro[1] "Exhibition ka topic hai…", s02 say[0] "…ya Berlin Wall ke tootne ki?".
- Fix 5 landed: the (iii) nudge points at the arrow and ends "phir socho" (360 13_after-s03 shows it).
- Picture first: empty wall with hooks at 0 s, photos pop in; Sir gives the job in two sentences, does not read the question aloud.
- Student busy: pick, order, mcq (3 asks for 1 mark, allowed by visual-first).
- Copy and marks unchanged: green "Answer: (B) (ii), (i), (iii), (iv)" with 1 mark, matching the bank; years match the bank's second line.
- Nothing given away: years appear only at ok of the order ask, arrow only after the pick.
- validate: PASS, 0 errors, 2 warnings (ask count, accepted; years-beside-events check does not read `timeline` events, logged in KNOWN-ISSUES.md).
- Voice still to be recorded again for the three changed lines (voice step, not a fix).

Verdict: PASS

## Map added

**The map** (`fig_map.py` → `fig_map.svg`, in lesson.json as `figures.map`; `python3 fig_map.py --write` makes it again). Drawn by `pipeline/tools/map.py` from the Natural Earth data, nothing by hand: Europe from the North Sea to the Urals (`--bbox 4,39.8,60,62.6`, 400 × 210, names at 20 units so a small phone shows them large). The USSR is today's fifteen republics drawn as one area (crimson); East Europe is today's Poland, Czechia, Slovakia, Hungary, Romania and Bulgaria drawn as one (teal, the colour of the "control loosens" arrow on the wall); the Moscow pin is blue like Gorbachev's photo (i) and the Berlin pin orange like the Wall's photo (iii). Four colours.

**Coordinates:** Wikipedia (the REST summary of "Berlin" and of "Moscow", read 2026-12-18): Berlin 52.52 N, 13.405 E; Moscow 55.7558 N, 37.6178 E. map.py's printout: `pin_moscow … in Russia`, `pin_berlin … in Germany`, "all checks passed" (fig_map.py fails if a pin falls in another country).

**Where it appears:** s02, the first decision, the moment the answer first depends on a place ("East Europe par Soviet control dheela pada, tabhi Wall giri"). s02 is now its own section, "On the map", between the wall (s01) and the hooks (s03). The parts appear as Sir names them: the USSR as he says "Gorbachev ke General Secretary", the Moscow pin and name right after, the Berlin pin and name on "Berlin Wall". The pick is now a tap on the map: "Which goes up first? Tap Moscow (Gorbachev) or Berlin (the Wall)" (options `moscow`, correct, and `berlin`; the same reviewed praise, nudge and hint, word for word). In the praise the Moscow pin pulses on "Gorbachev ke reforms", East Europe fills in between the two pins on "East Europe par Soviet control", and the Berlin pin pulses on "tabhi Wall giri": the student sees that the Wall stood at the far edge of what Moscow controlled.

**What it replaced:** in s02, the tap on the two photos in the crate, the underlines on "became" and "broken" on the question card (the card is not on the map board; its words are unchanged, only the two `[[…]]` marks were taken off) and the pulses of photos (i) and (iii). The "control loosens" arrow on the wall is kept: it now appears in s03 as Sir asks "Kaunsa event kis event ke bina ho hi nahi sakta tha?" (it used to appear in the s02 praise), so the s03 nudge "Upar wala arrow dekho" still points at it. s03 pins the wall again (its state carries over) and its part heading "Hang all four" went, because the section title "The hooks" now does that job. Sections: 2 before, 4 now (wall, map, hooks, catalogue). Asks unchanged: pick, order, mcq.

**Limit to know about:** the tool draws present-day borders only, so East Germany cannot be shaded and the Berlin pin sits just outside the teal area, in today's Germany. A status line under the map says "East Berlin was in the Soviet bloc" when East Europe appears (NCERT: the Wall separated East Berlin from West Berlin; the East European countries were part of the Soviet bloc). A reviewer should check this against the NCERT map of the chapter before the video. On the wrong-first path the Berlin pin stays greyed after the wrong tap (player behaviour for a wrong option), so its pulse in the praise is faint there.

**Voice:** 0 clips changed. No sentence of Sir was changed, added or removed (36 sentences compared with the lesson before the map: all identical), so the 19 recorded clips stand. Main path still about 224 words, about 98 s (limit 100 s). Teachers' copy and marks word for word: the order lines, the timeline years and `Answer: (B) (ii), (i), (iii), (iv)` with 1 mark are untouched. Only screen text changed (the pick's prompt and its two option labels, two section titles, one status line).

**Checks:** validate PASS (0 errors, the same 2 accepted warnings) · compare PASS (0 errors, the same 1 warning: pick in 2 of 3 lessons; this is the same pick as before, now on the map) · build OK (19 clips, 19 with audio) · test.js PASS at 390x844 (asks 3), 360x640 --wrong (asks 6) and 1280x720 (asks 3), each 0 errors, 0 overflow, 0 hidden, 0 size changes · map looked at as a PNG (`fig_map.png`: every name readable, nothing overlapping, both pins in place) and on the 390x844, 360x640 and 1280x720 screens · script.md exported. No video has been recorded yet, so nothing needs recording again.

## Map check

Fresh checker (not the writer). lesson.json not edited.

**Places.** Reran `python3 fig_map.py` (it calls `pipeline/tools/map.py --bbox 4,39.8,60,62.6 …`): the new SVG is the same, character for character, as `figures.map` in lesson.json. map.py printed `pin_moscow 55.76 N 37.62 E … in Russia`, `pin_berlin 52.52 N 13.40 E … in Germany`, "all checks passed". My own values: Moscow 55.75 N, 37.62 E; Berlin 52.52 N, 13.40 E: both match, latitude first, nothing swapped. USSR = the fifteen republics (Russia, Ukraine, Belarus, Estonia, Latvia, Lithuania, Moldova, Georgia, Armenia, Azerbaijan, Kazakhstan, Uzbekistan, Turkmenistan, Kyrgyzstan, Tajikistan): the right fifteen, Kaliningrad inside the crimson area as it should be. East Europe = Poland, Czechia, Slovakia, Hungary, Romania, Bulgaria: all were in the Soviet bloc; Yugoslavia, Austria, Greece and Finland rightly left out. Names on the map: USSR, East Europe, Moscow, Berlin, spelled as NCERT spells them. India is not on this map; the tool's India boundary check still ran and passed; no path was drawn or edited by hand (the figure is map.py's output unchanged).

**When things appear.** s02 is the first place Sir's answer depends on a place. The outline is there at 0, the USSR area and name at 0.18 to 0.26 ("Gorbachev ke General Secretary…"), the Moscow pin and name at 0.40 to 0.46, the Berlin pin and name at 0.80 to 0.87 ("ya Berlin Wall…"). East Europe and the status line appear only in the praise (`ok:`), after the tap. Nothing on the map before the ask says which came first: no year, no arrow, both pins the same size. The pick has 2 options, `moscow` (ok) and `berlin`, and the SVG has exactly these two `data-pick` parts; Moscow (Gorbachev, 1985) before Berlin (the Wall, 1989) is right.

**Screens.** The three test runs (12:21 to 12:23) are newer than index.html (12:20), so not rerun; each report: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, the pick found and tapped on the map (wrong-first: berlin, then moscow). Looked at the contact sheets and at full screens 360x640 `03_ask-s02`, `08_1-0-ask` and 1280x720 `05_1-0-ask`: the map fills the board width, all four names are readable on the small phone, no name sits on another or on a pin, nothing is cut off, the status line sits clear under the map and above the ask card.

**Copy, marks, length.** question.json model_answer is untouched ((B) (ii), (i), (iii), (iv); 1917, 1985, November 1989, December 1991) and the board still writes exactly that with 1 mark on the answer line. validate.py: PASS, 0 errors, the same 2 warnings, about 3.0 min of speech in all 19 clips. Main path from dur.json (intro, s01, s02, s02_ok, s03, s03_ok, s04, s04_ok, end): 106.7 s against the 100 s limit for 1 mark, inside validate's 12% allowance (112 s); no clip changed with the map, so this is the same as before it (the "about 98 s" in "Map added" is the word estimate, not the recorded length).

**Notes, not fixes.**
1. Present-day borders: East Germany cannot be shaded, so the Berlin pin sits just outside the teal "East Europe" area, on its western edge, although Berlin lay well inside East Germany. The status line "East Berlin was in the Soviet bloc" says it in words, and that is NCERT's fact. Acceptable with the tool as it is; if map.py ever gets 1989 borders, shade East Germany here.
2. Sir's sentence in s02 never says "Moscow" or "USSR" (he says "Gorbachev ke General Secretary"); the parts appear on those words. Fine for the screen, and the voice is recorded, so left.
3. On the wrong-first path the Berlin pin stays faded after the wrong tap (player behaviour), so it is pale while East Europe appears beside it. Shared player, not this lesson.

No fixes.

Map verdict: PASS
