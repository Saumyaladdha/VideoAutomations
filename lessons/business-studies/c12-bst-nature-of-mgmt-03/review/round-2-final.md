# Final review, round 2: c12-bst-nature-of-mgmt-03

Business Studies, Class 12, Chapter 1. Teachers' bank Q6, 6 marks: "Explain the following characteristics of management" ((i) goal-oriented process, (ii) continuous process, (iii) all pervasive). Pattern `definition-or-statement`, format `points`.

One reviewer did all three jobs this round (examiner, content, screens). I did not write or fix this lesson. This file replaces the older `round-2-final.md` (16 Dec, 19:12). That file was written before the round-1 reviews were run again and the latest fixes were made.

Read: the step 9 guide; the examiner, content-reviewer and screen-reviewer briefs; the subject guide, sections 2, 3 and 7; `question.json`, `lesson.json` (17 Dec, 17:50) and `script.md` (17:58); the three round-1 reviews (examiner PASS, content FIX with 3 fixes, screen PASS); and `review.md`, both "Changes made (round 1)" blocks.

## 1. Did the round-1 fixes land?

The round-1 reviews that count are the re-run ones (16 Dec, 20:46 to 20:53). The content review asked for three fixes. The examiner and screen reviews asked for none.

| # | Fix (round-1 content) | Landed? | Where I checked |
|---|---|---|---|
| 1 | s01, sentence 3: Sir said the printed headings earn nothing | Yes | `lesson.json` s01 say[3]: "Headings print hain, phir bhi copy par har heading likhni hai, par zyada marks uske neeche ki explanation ke hain." The `dev` and `en` match. `script.md` line 34. The board timing is unchanged (underlines at 2.45 and 5.12). The subtitle shows it at `360x640-wrong/10` and `390x844/10` |
| 2 | s08, nudge of "No slip": "Line NCERT ki hi hai" was not accurate | Yes | The nudge's first sentence is now "Baat NCERT ki hi hai, par sahi baat galat heading ke neeche zero deti hai." Its `dev` is "बात एन सी ई आर टी की ही है, …". The second sentence is unchanged. `script.md` line 259 |
| 3 | s03, option `own` assumed every member is a man | Yes | The option is "To set a goal for each member" (29 characters). It fits on one line at 360×640, before and after the wrong tap (`360x640-wrong/25` to `30`). Its nudge ("Har member ka apna goal…") still makes sense |

The 12 fixes from the earlier round 1 (the s09 nudge, "continuous" taught as "baar baar", the s08 quoted line and prompt, the end opener, the scene titles, the shorter question-card tag, the new s10, the red struck slip, `__simultaneously__` and the one-line options) are all still in `lesson.json` and on screen.

## 2. Checks I ran

| Check | Result |
|---|---|
| `validate.py` | PASS: 0 errors, **1 warning** (new): "no picture in the opening (pipeline/rules/visual-first.md)". Pattern `T A:sort A:mcq T T A:mcq T A:mcq A:mcq T`, 5 asks, 29 clips, about 8.2 minutes of speech counting every branch. The writer's run at 17:50 showed 0 warnings. `visual-first.md` and the new check in `validate.py` were both added at 17:58, after this lesson was built. See the note below |
| `compare.py` | PASS: 0 errors, 1 warning (`predict-then-see` on a sort). It was accepted in `plan.md`, section 6, and is the same warning as in every earlier round |
| Freshness | `index.html` 17:50:09. Sheets: 390×844 at 17:52, 360×640-wrong at 17:55, 1280×720 at 17:58. All are newer than the build, so I did not need to rebuild. `test/` holds exactly the three runs. `script.md` (17:58) is newer than `lesson.json` |
| Test reports | All three finished with 0 errors, 0 overflow, 0 hidden and 0 size changes. 390×844 and 1280×720: 5 asks found, 53 screens, 50 XP. 360×640 `--wrong`: 10 taps (one wrong, then the right one, at every ask), 68 screens, 25 XP |
| Audio | Not recorded yet. The build note says "29 clips, 0 with audio", and the lesson has no `audio/` folder and no `dur.json`. This is as planned: voice is step 6, after review passes |

**Note on the new warning (no fix asked).** `visual-first.md` wants a picture of the situation within the first 10 seconds. The subject guide, section 6, says: "Most lessons here need no figure. Never add one for decoration: it is pinned at the top and takes room from the points." This is a pure recall question with no case and no people. A figure here would be a pipeline-wide redesign, not a fix to a wrong fact, a missing line, a broken screen or a given-away answer. I leave it to the user or `/audit-pipeline` to settle how `visual-first.md` and the subject guide's section 6 should fit together for Business Studies recall questions.

### Contact sheets

I opened all 16 sheets: 6 at 360×640 (wrong-first), 5 at 390×844 and 5 at 1280×720. The desktop sheets are small, so I also opened `1280x720/16_ask-s02.png` and `51_3-2-s10.png` at full size.

- **Cut off or overlapping:** nothing. The question card shows "COMPETENCY-BASED" and "6 MARKS" whole at all three sizes. Every point, line, option, sort pill and nudge stays inside its box at 360.
- **Headings:** each fits on one line at 360. The longest is "THREE HEADINGS, 6 MARKS · FOUR SCENES". In s03 and s08 the player shows only the part heading while the scene title is long (54 and 51 characters with the section). Nothing wraps.
- **Answer before its ask:** none. Point (i) appears only on the right answer (`360x640-wrong/29`). The "simultaneously" line appears only on the right answer (`44`). Point (iii) and the strike-out of the slip also wait for the right answer (`55`). "The basic functions are the same everywhere;" appears only after the s09 answer (`64`). The s09 heading, "India and Japan", gives nothing away.
- **The answer card:** it never covers what is being asked about. The red slip sits above the s08 card, and point (ii) sits above the s06 card.
- **Marks:** "✓ 2" sits level with the last line of each point (`360x640-wrong/34`, `47`, `66`; `390x844/28`, `39`, `51`; `1280x720/51`).
- **Devanagari on screen:** none. I also checked in Python: no Devanagari outside `dev`, and no Latin letter or digit inside `dev`.
- **Jumps:** none. Every line is still on the board after each card closes.

Some screens show passing effects or the shared player. None of them is a fault in this lesson:
- A few frames catch the board mid-glide or a line half-written (`360x640-wrong/33`, `57`, `65`; `390x844/27`, `38`, `45`, `50`). The next frame is always clean.
- At `1280x720/16`, with the sort card open, the round "1" of the heading is clipped a little by the top edge. This was already noted in round 1. `[player]`
- The `end` screenshot is taken before the summary finishes writing (KNOWN-ISSUES).
- The answer cards now show a keyboard and a mic button. This is a new player feature, and it fits at all sizes.

## 3. The board copy against the teachers' model answer

The copy as the board shows it at the end:

```
(i) Management is a goal-oriented process
    An organisation has a set of basic goals, which are the reason for its existence.
    Management unites the efforts of different individuals to achieve these goals.          (s03, on the answer)
    Its success is judged by how far the goals are achieved.                                (s04)
    Example: a company aiming to sell 5,000 heaters in winter
        plans, organises and directs all its efforts towards this target.               [2] (s04)

(ii) Management is a continuous process
    Management is a series of functions (planning, organising, staffing, directing and
    controlling) performed by all managers, again and again, as long as the organisation exists.   (s05)
    A manager performs these functions _simultaneously_, not one after another and then stops.     (s06, on the answer)
    Example: a manager may plan next month's production in the morning,
        recruit staff in the afternoon and check today's output in the evening.         [2] (s07)

(iii) Management is all pervasive
    [red, struck out, no mark: Management means management of work, people and operations.]       (s08)
    The activities of management are common to all organisations, whether economic,
    social or political, big or small, in any country.                                       (s08, on the answer)
    A school, a hospital, a political party and a business firm all need management.         (s09)
    The basic functions are the same everywhere;                                             (s09, on the answer)
        only the way they are carried out differs with culture and conditions.           [2] (s10)
```

| Model answer line | On the copy? | Note |
|---|---|---|
| (i) heading | Yes | The question's own words, label "(i)" |
| (i) basic goals; unites the efforts; success judged | Yes | Word for word |
| (i) Example: 5,000 heaters | Yes | Word for word |
| (i) 2 marks | Yes | On the last line |
| (ii) heading | Yes | Label "(ii)" |
| (ii) series of functions, again and again | Yes | Word for word; the five functions are in NCERT order |
| (ii) simultaneously, not one after another | Yes | Word for word; the scoring word is underlined |
| (ii) Example: the manager's day | Yes | Word for word |
| (ii) 2 marks | Yes | On the last line |
| (iii) heading | Yes | Label "(iii)" |
| (iii) common to all organisations | Yes | Word for word |
| (iii) school, hospital, political party, business firm | Yes | Word for word |
| (iii) functions the same; the way differs | Yes | Word for word, split at the semicolon |
| (iii) 2 marks | Yes | On the last line |

I rebuilt the copy in Python: each `point`, then the blue `write` lines up to the next point, leaving out the red slip and the `__` underline markers. For all three points, the label, the heading and the joined text equal `model_answer[k].n`, `.head` and `.text + " " + .then` exactly. Nothing on the copy goes beyond the question: there are three points, no introduction and no fourth point. The red line is another student's slip; it is struck out and carries no mark.

### Numbers, recomputed

- Marks: 2 + 2 + 2 = 6. This equals `question.marks` (6) and the sum of `parts[].marks` (6). Only the three last lines carry a mark: s04, s07 and s10.
- Words on the copy: 57 + 61 + 53 = 171 in the explanations, plus 14 in the headings, about 185 in all (CBSE's 6-mark length is about 200).
- Limits: point texts are 160, 175 and 130 characters (limit 200). `write` lines run from 44 to 92 (limit 110). Headings are 37, 34 and 27 (limit 48). Options run from 26 to 33 characters, and prompts from 48 to 64.
- "5,000 heaters" on the board matches "paanch hazaar" in the voice and the bank's figure. "Paanch functions" matches the five listed. "Teeno" in s07 means planning, staffing and controlling, which is right. "Chhe me se chhe" is 6 out of 6, which is right.
- XP: 5 asks × 10 = 50, which matches the 390×844 and 1280×720 reports.
- Main path: 838 words, about 364 s at 2.3 words a second. The 6-mark range is 330 to 500 s.

### Format against the guide

The copy matches the guide's Q6 block row for row. The spelling is British throughout. There is no `given` block, no "etc." and no money. Section 7: item 1, the headings are the question's terms. Item 4, the neighbour concept (multi-dimensional) appears only as the struck slip. Item 5, there are three points from the right list. Item 6, each heading has its explanation and an example or closing line. Item 11, the parts are in order and labelled.

### The asks

| Scene | Right answer | Wrong options | Already on the board? |
|---|---|---|---|
| s02 sort | Plans monthly and Hires every year go to Continuous; Tea stall needs it and Club needs it too go to All pervasive | The other box is the real mix-up | No |
| s03 mcq | To unite all efforts towards them (2nd) | A goal for each member (personal purposes); social objectives (another list). Both are wrong | No |
| s06 mcq | Simultaneously, all the time (3rd) | The book's order; dynamic function. Both are wrong | No |
| s08 mcq | It explains multi-dimensional (1st) | Group activity; "no slip". Both are wrong | No |
| s09 mcq | Functions same; the way differs (2nd) | The reverse; "nothing differs". Both are wrong | No |

Each ask has one right option, and its position varies. No nudge gives the answer away, and every wrong-answer nudge ends with "phir socho". The facts in the voice are correct: dynamic function, social objectives as an objective of management, the three dimensions of multi-dimensional, NCERT's India and Japan illustration, and the headings needing to be written.

## Remaining problems

None that needs a fix. One optional note: the new `visual-first.md` warning (no picture in the opening) disagrees with the subject guide's section 6 for a recall question. It is not a lesson fault under this step's FIX rules.

Final verdict: PASS
