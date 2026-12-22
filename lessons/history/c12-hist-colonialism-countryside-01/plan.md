# Plan · c12-hist-colonialism-countryside-01

History, Class 12 · Chapter 9 Colonialism and the Countryside · 4 marks (1 + 1 + 2) · teachers' bank Q5, page 36, source-based "Deeds of hire"
Pattern `source-analysis` · format `case` · topic "Deeds and the ryot's debt" · title "A deed of hire, 1873" (20 characters)
Source label: "Competency-based question · teachers' bank". No exam year anywhere.
Answer of record: the teachers' model answer, word for word (the analysis found no error; the sum and every phrase were checked against NCERT p. 253 to 254).

**In one line:** Sir reads the box as a witness (who wrote this paper, for whom). The student decides what "the very same" reveals (5.1, `mcq`), catches in the box the line that says why the peasant could not refuse (5.2, `catch`: the special interaction), works out the year's hire (5.2, `mcq`), and chooses the chapter's complaint that turns the receipt clause against the peasant (5.3 (II), `mcq`). Sir tells (5.3) (I), the receipt clause, in the source's own words.

- **Figures:** none (analysis section 8; guide section 6). Nothing for the figure artist.
- **Special interaction:** `catch` on the question card, for the reason of (5.2). No bet, no `two`, no sort, order or lightning.
- **Length:** about 280 s of speech on the main path (4 marks: 200 to 320 s); 4 asks (3 to 4).

## 1. Marks table

The bank prints (1), (1), (2). The 1 + 1 inside (5.3) is our sample split: the board says "Sample split" once.

| Mark step | Marks | Who | How |
|---|---|---|---|
| (5.1) helpless: hire for the same carts and bullocks once owned | 1 | **Student** | Ask 1, `mcq` (what "the very same" reveals) |
| (5.2) Rs 48 in a year + the passage's reason (one block, one mark) | 1 | **Student** (both halves) | Ask 2, `catch` (the reason, on the card) · Ask 3, `mcq` (the year's hire) |
| (5.3) (I) the receipt clause: even a real payment could be denied | 1 | Sir | told: "contend" explained, the clause quoted under the point |
| (5.3) (II) ryots' complaint: moneylenders refused to give receipts; pay again; court | 1 | **Student** | Ask 4, `mcq` (which complaint fits the clause) |

The student decides 3 of the 4 mark steps, including the last line of the copy. Sir tells (I) because it is a plain reading of a clause he has to explain anyway ("contend"); the mark that is lost in (5.3) is (II), and that one is the student's.

## 2. The copy on the board

The analysis's copy (section 3), word for word. `head` + " " + `text` = the bank's sentence (checked in the analysis, part 9, block 7). No `given` block (profile: `case.given = never`). No green "Ans." line in a case.

| # | Block | `n` | `head` | `text` / `quote` | Mark | Scene · when |
|---|---|---|---|---|---|---|
| C1 | `point` | (5.1) | They reveal how helpless debt had made the peasant, | who now had to pay hire for the same carts and bullocks that the peasant had once owned. | **1** | s02 · `"ok:1.4"` |
| C2 | `write` `size: "sm"` (rough work, blue) | | `4 × 12 = 48` | | none | s04 · `"ok:0.5"` |
| C3 | `point` | (5.2) | The peasant would pay Rs 48 in a year. | Refusing was not possible, because the peasant could not continue to cultivate the land without animals. | **1** | s04 · `"ok:1.6"` |
| C4 | `write` `size: "sm"` | | `Sample split: (I) 1 + (II) 1` | | none | s05 · 0.6 |
| C5 | `point` | (5.3) (I) | The peasant had agreed not to claim | `quote`: In the absence of a receipt I shall not contend that the hire had been paid. · `text`: that the hire was paid if there was no receipt, so even a real payment could be denied. | **1** | s05 · 3.5 |
| C6 | `point` | (II) | Ryots complained that moneylenders | refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court. | **1** | s06 · `"ok:1.5"` |

Marks: 1 + 1 + 1 + 1 = 4.

- C3 is one block for both halves of (5.2): its tick comes with the reason, after both asks are answered (analysis section 3).
- C5 carries the one `quote` the guide allows: the clause the student needs is on a card that has scrolled away by then (analysis section 3, "`quote`"). The quote is the source's words exactly; the player adds the curly marks.
- Money: "Rs 48" on the copy; "Rupees four a month" only where the deed is quoted. Never "Rs 4 per month" on screen.
- "enforced through the court" is a fact of the chapter, not of the box (NCERT cut it from the source). Sir never says the passage says it.

## 3. The question card

`question.text`, `question.source` (`title` "Deeds of hire", `from` "From the records of the Deccan Riots Commission") and `question.parts` exactly as `question.json`, with these pieces. Checked in Python: with the markup removed, the text equals `question.json` (all four "...", the bracket "(this)", the spaced hyphens and the space before "?" kept); each piece occurs once.

```
"text" of source:
"When debts mounted the peasant was unable to pay back the loan to the moneylender. He had no option but to [[poss|give over all his possessions]] - land, carts, and animals - to the moneylender. But [[need|without animals he could not continue to cultivate]]. [[rent|So he took land on rent and animals on hire]]. ... [[sign|He had to sign a deed of hire]] stating very clearly that [[notown|these animals and carts did not belong to him]]. ...\nThe following is the text of a deed that a peasant signed in November 1873 ...\n[[sold|I have sold to you]], on account of the debt due to you, my two carriages having iron axles, with their appurtenances and four bullocks ... I have taken from you on hire under (this) deed [[same|the very same two carriages and four bullocks]]. I shall pay every month the hire thereof at [[rate|Rupees four a month]], and obtain a receipt in your own handwriting. [[rcpt|In the absence of a receipt I shall not contend that the hire had been paid]]."

"parts":
"(5.1) The deed uses the words “the very same two carriages and four bullocks”. What do these words reveal about [[cond|the condition of the peasant]] ? (1)"
"(5.2) How much hire would the peasant pay [[yr|in one year]] under this deed ? [[rfs|Why could the peasant not simply refuse to take the animals on hire]] ? (1)"
"(5.3) How could the condition about receipts be used against the peasant ? Answer with the help of [[cmp|the complaints that ryots made against moneylenders]]. (2)"
```

**The card is placed twice**: card 1 at the top of section 1 (the read), card 2 at the top of section 3 ((5.2), label "The deed, for (5.2)"). Reason: `mark` and `catch` work only on the card of the live section (`lastCard()`; `validate.py`: "catch needs the question card in the same section"), and the catch's line is in the first paragraph, which is on screen only when a card has just been placed (a tall card starts at its top). Section 2 ((5.1)) and section 4 ((5.3)) have no card: everything they need was marked on card 1 in the read, and C5 carries the clause as a `quote`. A third placing of a 174-word card on a phone is avoided on purpose.

| Piece | Card | Style | When | Never before |
|---|---|---|---|---|
| `sold` I have sold to you | 1 | underline | s01 · 3.3, as Sir reads the deed's first words | |
| `same` the very same two carriages and four bullocks | 1 | highlight (the phrase the part asks about) | s01 · 3.8 | |
| `rcpt` In the absence of a receipt … paid | 1 | underline | s01 · 4.5 | |
| `cond` the condition of the peasant | 1 | highlight | s01 · 5.3 | |
| `yr` in one year | 1 | highlight | s01 · 5.6 | |
| `cmp` the complaints that ryots made against moneylenders | 1 | highlight | s01 · 5.85 | |
| `poss` give over all his possessions | 2 | underline | s03 · 1.5 (moves the view to paragraph 1) | |
| `need` without animals he could not continue to cultivate | 2 | underline | s03 · `"ans"` (the student's tap) | Ask 2 |
| `rate` Rupees four a month | 2 | underline | s04 · 1.4 | |
| `rfs` Why could the peasant not simply refuse … | 2 | highlight | s03 · 0.6 | |
| `rent`, `sign`, `notown` | 2 | none: wrong taps of Ask 2 | | |

- Never `circle` (guide section 3). Card 2 starts clean: no mark on it gives an answer away.
- After Ask 2 nothing is written below card 2 until Ask 3 is answered, so the card stays the newest block and the mark on `rate` (paragraph 3) can still move the view.
- The 360 × 640 test must show paragraph 1 of card 2 on screen at Ask 2 (all four tap pieces are in it). If it does not, drop the mark on `rfs` (it pulls the view to the parts) before anything else.

## 4. Lesson parts

`"parts"`: `{"key": "5.1", "label": "(5.1)", "marks": 1}`, `{"key": "5.2", "label": "(5.2)", "marks": 1, "say": [ … ]}`, `{"key": "5.3", "label": "(5.3)", "marks": 2, "say": [ … ]}`. Section 1 (the read) has no `part`: it always plays, so card 1 with `sold`, `same` and `rcpt` marked is on the board whichever part is played alone. No `carry`: no part needs another's result. The `say` of 5.2 and 5.3 is one sentence that stands alone ("(5.2) me do sawaal hain aur mark ek." / "(5.3) do marks ka hai, aur question khud kehta hai ki ryots ki complaints ki help lo."), because their first scenes open with the bridge "Ab …".

## 5. Scenes

Four sections, six scenes: tell · ask · ask · ask · tell · ask. Sentence counts are targets; word counts are the writer's ceiling.

| Section | Scene | Tell / ask | What Sir explains or demonstrates | What is written on the board | Ask kind + prompt | Options (✓ / mistake each one catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| (question screen) | intro | tell | Hook `examiner`, two sentences, reassuring first: "Ghabrao mat, source lamba dikhta hai, par examiner ka hisaab simple hai: 1, 1 aur 2 marks." "Pehle do parts ka jawab box ke andar hai, aur last part ka ek mark box ke bahar, chapter se aata hai; chalo saath me dekhte hain." (~40 words) | Hook card: title "Class 12 · History · 4 marks" · text "Three parts, 1 + 1 + 2. The examiner keeps the last mark for a fact the source box never prints." | | | The examiner's split is the lesson's spine: the trap of the question (analysis section 5) is the split itself. Names the trap without giving any answer. |
| 1 · The deed, read as a witness (no part) | s01 Read | tell (6 sentences, ~105 words) | 0: who made this paper and for whom ("ek witness ki tarah padhenge: kisne likha, kiske liye?"). 1: the narration in one breath: debts mounted, land, carts, animals all went to the moneylender, then land on rent and animals on hire (he does NOT say why, and never "wahi" or "apne hi"). 2: the linking line: a deed of November 1873, in the peasant's own words, from the records of the Deccan Riots Commission; "paper moneylender ka, signature peasant ka". 3: reads the deed's two lines: "I have sold to you …" and "I have taken from you on hire … the very same two carriages and four bullocks". 4: "Aur last line: In the absence of a receipt …; (5.3) isi par khada hai." 5: the three parts in one sentence: the peasant's condition, one year's hire and one reason, the ryots' complaints. | `question` (card 1) at 0 · underline `sold` 3.3 · highlight `same` 3.8 · underline `rcpt` 4.5 · highlight `cond` 5.3, `yr` 5.6, `cmp` 5.85 | | | The guide's read: Sir never reads the whole 174 words aloud; he names the three blocks and marks the clues of all three parts while the card is in view (reviewer item 14). Longer than the usual 10 to 15 s read because the source is the question. |
| 2 · (5.1) "The very same" (part 5.1) | s02 What the phrase reveals | **ask 1** (3 sentences, ~55 words) | 0: "(5.1) ek phrase par hai, aur sawaal 'condition' poochh raha hai, cheezon ki list nahi." 1: puts the two underlined lines side by side: first "I have sold to you", then "on hire … the very same". 2: "To 'the very same' peasant ke baare me kya batata hai?" He never says "once owned", "apne hi" or "his own". | nothing before the ask · C1 at `"ok:1.4"` (mark 1) | `mcq` · device `next-step` · "What does “the very same” reveal about him?" (41 chars) | "He owned carts and bullocks, so he was well off": mistake 4 (reads the property as wealth) · **✓ "Debt made him helpless: he now hires what he once owned"** · "He still owns two carriages and four bullocks": misses "I have sold to you" (mistake 4, the list read as his) · "The moneylender gave him new carts to start again": misses "the very same" | The 1-mark part's decision is the link between "sold" and "the very same" and the word "helpless" (analysis section 7, point 4). The quoted phrase is already printed, so it is not the thing to find; the options test whether the student reads condition or property. ✓ in position 2. |
| 3 · (5.2) Two questions, one mark (part 5.2) | s03 The reason, from the box | **ask 2** (4 sentences, ~60 words) | Bridge (next step): "Ab (5.2): do sawaal, mark ek; pehle wo half jo bachche chhod dete hain, reason." 1: the caution: a 1-mark source part is answered from the box; "moneylender ne force kiya" from outside does not secure the mark. 1 (later): back to the narration: everything was given over for the debt. 2: "Phir bhi wo animals hire par lene se mana kyun nahi kar sakta tha?" 3: "Box ki kaunsi line ye batati hai?" | `question` (card 2, label "The deed, for (5.2)") at 0 · highlight `rfs` 0.6 · underline `poss` 1.5 · `need` underlined at `"ans"` · nothing written below the card | **`catch`** (special) · device `trap-word` · "Which words show why he could not refuse?" (41 chars) | taps, in list order: `sign` "He had to sign a deed of hire": mistake 3 (the paper as the compulsion; it is how, not why) · `rent` "So he took land on rent and animals on hire": what he did, not why · **✓ `need` "without animals he could not continue to cultivate"** · `notown` "these animals and carts did not belong to him": a clause of the deed, not a reason | The trap of (5.2) is a reason brought from outside (analysis sections 5 and 6, mistake 3), and the guide's ask for this pattern is a `catch` on the source for (x.2). All four pieces sit in paragraph 1, close together, so it is a real hunt among true lines of the box. Asked before the sum on purpose: card 2 has just been placed, so paragraph 1 is on screen; and the reason is the half students leave out. ✓ third in the list. |
| 3 · (5.2) | s04 The year's hire | **ask 3** (3 sentences, ~45 words) | Bridge (bank and point ahead): "Reason mil gaya, ise sentence ka doosra half maan lo; ab pehla half, hisaab." 1: the rate is in the deed, in words: "Rupees four a month", chaar rupaye mahina; "the hire thereof", poore set ka hire. 2: "Question 'in one year' poochh raha hai; saal bhar ka hire kitna?" He does not say "adtalis" or multiply. | underline `rate` 1.4 · C2 at `"ok:0.5"` · C3 at `"ok:1.6"` (mark 1) | `mcq` · device `compute` · "How much hire in one year?" (26 chars) | "Rs 4": mistake 1 (the monthly rate copied as the answer) · "Rs 192": mistake 2 (4 × 12 × 4 bullocks) · "Rs 288": mistake 2 (4 × 12 × 6, carriages and bullocks) · **✓ "Rs 48"** | The final value of the bank's only sum is the student's (exam-first). Every wrong option is a real slip, checked in Python (4, 192, 288; 48 = 4 × 12). Short options sit side by side. ✓ in position 4. Right say: "Zabardast! Chaar rupaye mahina, barah mahine: adtalis rupaye saal ke." "Rate poore set ka tha, har bullock ka alag nahi." "Aur box wala reason, sentence ka doosra half." |
| 4 · (5.3) From the source, then the chapter (part 5.3) | s05 Point (I): the receipt clause | tell (4 sentences, ~75 words) | Bridge (caution): "Ab (5.3), do marks: examiner ek point source se chahta hai aur ek chapter se." 1: the deed's own line: "obtain a receipt in your own handwriting": the receipt is written by the moneylender, not by the peasant. 2: the last line: "contend" means claim: with no receipt, the peasant agreed not to claim that the hire was paid. 3: "Yaani payment sach me hua ho, tab bhi deny ho sakta hai; ye pehla point." | C4 at 0.6 · C5 at 3.5 (mark 1) | | | (I) is a reading of a clause Sir must explain anyway (the word "contend", and whose handwriting the receipt is in: mistake 7). Telling it keeps the lesson at 4 asks and leaves the ask for the mark that is really lost, (II). The quote brings the clause back now that card 1 has scrolled away. |
| 4 · (5.3) | s06 Point (II): the chapter's complaint | **ask 4** (4 sentences, ~60 words) | Bridge (pre-empt a doubt): "Tum soch rahe hoge, doosra point bhi box me milega; par box me ryots ki ek bhi complaint chhapi nahi hai." 1: "Jo bachcha (I) ko hi dobara likh deta hai, use 2 me se 1 milta hai; yahin marks kat-te hain." 2: the Deccan Riots Commission collected the ryots' petitions, and they had many complaints against moneylenders. 3: "In me se kaunsi complaint is receipt wali shart ko peasant ke khilaaf hathiyaar banati hai?" He does not say "receipt dene se mana" before the answer. | nothing before the ask · C6 at `"ok:1.5"` (mark 1) | `mcq` · device `why` · "Which complaint of the ryots fits this clause?" (46 chars) | **✓ "Moneylenders refused to give receipts"** · "They forced a new bond every three years": mistake 6 (true, NCERT p. 253, not about receipts) · "Over Rs 2,000 interest on a loan of Rs 100": mistake 6 (true, NCERT p. 254) · "They acquired the harvest at low prices": mistake 6 (true, NCERT p. 254) | The trap of the whole question and the last mark (analysis sections 5 and 7, point 1). Every wrong option is a real complaint from the chapter, so each nudge can say "sach hai, chapter me hai, par receipt ki baat hai kya? phir socho" in its own words. ✓ in position 1. Right say: "Kamaal! Receipt di hi nahi, to shart ke hisaab se payment hua hi nahi maana jaayega; peasant se dobara maanga ja sakta tha." "Aur chapter ek baat aur batata hai, box nahi: aisi deeds court ke through enforce ho sakti thi." |
| (end) | end | tell (4 sentences, ~55 words) | Ending `real-life-link`: "Aaj bhi rent ya fees dete ho to receipt maangte ho: likha hua saboot hi payment ko payment banata hai." "1873 ke is peasant ke liye wo saboot moneylender ke haath me tha." Then the two remember points in order. | end title "Sold, then hired back" · remember 1 at 2.4 · remember 2 at 3.4 · `end.card` "No receipt, no proof of payment." (32 chars) at 1.5 | | | |

**Remember** (in the order Sir says them): "1-mark parts: the source's own words" (36) · "2-mark part: one source point, one chapter point" (48: the writer may shorten to "2-mark part: source point + chapter point", 40).

**Word cards** (`words`): hire, deed, contend, ryot, with meanings and uses from analysis section 10.

**Praise openers:** "Bahut khoob!" (A1), "Haan, yahi!" (A2), "Zabardast!" (A3), "Kamaal!" (A4); none twice, none of the ledger's top three ("Shabaash!", "Bilkul!", "Bahut badhiya!"). Every wrong option has its own nudge ending "phir socho." (or "phir dekho.").

**Voice:** "chaar rupaye mahina", "adtalis rupaye saal ke" (only after Ask 3), "November attharah sau tihattar" only in s01. No other year (not 1859, not 1875). Spoken names: ryot, Deccan Riots Commission.

## 6. Explain before every ask (and what must not be visible)

- **Ask 1 (s02).** Sir has read the deed's two lines with `sold` underlined and `same` highlighted, and has said that the part asks for a condition, not a list. Not visible or said: "once owned", "his own", "apne hi", "helpless", C1.
- **Ask 2 (s03).** Sir has given the rule for 1-mark source parts (the answer is in the box), highlighted the second question (`rfs`) and underlined `poss` in paragraph 1. Not visible or said: an underline on `need`, "cultivate", "kheti nahi kar sakta", C3.
- **Ask 3 (s04).** Sir has underlined `rate`, said it in Hindi words, called it the hire of the whole set ("the hire thereof"), and pointed to "in one year" (highlighted on card 1). Not visible or said: "48", "adtalis", `4 × 12`, C2, C3.
- **Ask 4 (s06).** Point (I) is on the board; Sir has said the box prints no complaint, named the cost (1 of 2), and named the Deccan Riots Commission's petitions as where the complaints come from. Not visible or said: "refused to give receipts", "court", C6.

## 7. Variety

| Choice | Value | Reason |
|---|---|---|
| hook | `examiner` | Assigned, and it fits: the 1 + 1 + 2 split, and where each mark must come from, is the trap of this question. 3 of 25 in the library, none in History. |
| opening | `given-first` | Fixed (exam-first); a case has no Given block, so the read with marks is the first scene. |
| skeleton | `exam-copy` | Fixed. |
| exam | `copy-on-board` | Fixed. |
| ending | `real-life-link` | Assigned, and it fits: a receipt is something every student asks for today; the deed shows what it meant to have none. 5 of 25 in the library, none in History. |

| Ask | Scene | Kind | Device |
|---|---|---|---|
| 1 | s02 | `mcq` | `next-step` (staple) |
| 2 | s03 | **`catch`** (special) | `trap-word` (2 of 25) |
| 3 | s04 | `mcq` | `compute` (staple) |
| 4 | s06 | `mcq` | `why` |

- **The special interaction is `catch`**, the first choice given, and the one the guide names for this pattern ("`catch` the clue phrase on the source for (x.1) or (x.2)"). It teaches the trap of (5.2): the reason must come from the box, and the box has four true lines close together, only one of which is a reason. It is not put on the sum ("Rupees four a month" is a reading check, which lesson-rules ban) nor on (5.1) (the phrase is printed in the part). `two` (the fallback) would fit less well: the analysis has one student with "Rs 4 and an outside reason", but that mixes two slips into one judgement. No `tiles`: History's profile and guide forbid them. No slider, bet, sort, order, lightning: left to the subject's other lessons.
- **Kinds and positions:** tell, mcq, catch, mcq, tell, mcq. No kind twice in a row except mcq. ✓ positions: 2, 3, 4, 1.
- **Against the other History lessons:** `c12-hist-peasants-zamindars-01` (1 mark, A–R: hook two-students, ending recap-trap, mcq + bet then mcq, no source box). `c12-hist-kinship-caste-class-01` (8 marks: hook speed, ending what-if-challenge, sort then four mcqs, no question-card asks). This lesson is the only one with a source box and the only one whose special ask is on the question card. All are in different chapters, so no chapter rule applies; hooks, endings and special kinds differ anyway.
- **Library budgets:** catch becomes 3 of 26 (budget 1 in 2); trap-word 3 of 26 (budget half). Within budget.
- The writer runs `python3 pipeline/steps/step05_validate/compare.py c12-hist-colonialism-countryside-01` after the first draft as the check.

## 8. Length

| Piece | Words (hi) |
|---|---|
| intro | ~40 |
| s01 read | ~105 |
| s02 + right say | ~55 + 35 |
| s03 + right say | ~60 + 35 |
| s04 + right say | ~45 + 45 |
| s05 | ~75 |
| s06 + right say | ~60 + 50 |
| end | ~55 |
| **total** | **~660 words ≈ 285 s** at 2.3 words a second |

Inside 200 to 320 s (fail above about 358 s). The writer keeps the main path under 700 words. Part (5.3) alone is about 185 words, about 80 s, inside a 2-mark part's limit.

## Writer's notes (step 4)

- The read (s01) was split into two tell scenes, `s01` (who wrote the paper: the narration and the linking line) and `s01b` (the deed's own lines and the marks on the three parts), because one scene of about 120 words tripped validate's "no break for over 30 s" warning. Same sentences, same marks, same order.
- Ask 3 has three options (Rs 4, Rs 48, Rs 192), not four: with four short options the player lays them out as a tall list, and the fourth ("Rs 48") was cut off under the answer card at 1280x720 and 360x640. Rs 288 (4 × 12 × 6) was the weakest slip and was dropped; the right option is now second.

## Needs

- The player puts short mcq options side by side only when there are at most three; four short options become a list whose last row is hidden under the card on small and wide screens (see the note above).

## Reshaped for rules version 2 (21 December 2026)

Rules: `pipeline/rules/teacher-review.md`. No History teacher has reviewed yet, so the common rules from the other subjects' teachers apply.

| | Before | After | Limit (4 marks) |
|---|---|---|---|
| Voice on the main path | 217 s recorded | 118 s by its words | 210 s |
| Asks | 6: pick, mcq, catch, mcq, examine, mcq | 4: mcq, catch, examine, mcq | 3 or 4 |
| First ask | 40 s | 18 s | 20 s |
| Longest talk | 48 s | 36 s | 45 s |

What was cut, and why:
- **The pick "Tap the man whose handwriting is on the receipt".** R7: a warm-up before the first part; it earned no mark. The first ask is now part (5.1) itself.
- **The mcq "How much hire in one year?"** Plain arithmetic is not asked (R7). Sir works it out and every step is written (R9): the rate in the source's words, "the hire thereof: one hire for the set", `4 × 12 = 48`, then "Rs 48 in a year" in the answer point.
- **The long read of the source.** Sir no longer reads the narration; two sentences set the deed (sold, then hired back) and the marks on the source show the phrases.
- **Praise and nudges.** Every line after a right answer is one sentence of 15 words at most, and the answer point with its mark is written as he says it. Every nudge is one sentence that points to a line of the deed or the figure and ends "phir socho" (R8).
- **The end** is two sentences (the 1-mark parts from the source's own words; the 2-mark part needs a chapter point). The end board shows the model answer, part by part, 4 of 4 marks (`"end": {"answer": true}`).

Kept: one ask a part, on the step that earns its mark: (5.1) what the words reveal (mcq), (5.2) the reason found in the source (catch), (5.3) (I) the receipt clause (the student marks Neha's three lines as the examiner), (5.3) (II) the complaint from the chapter (mcq). Two of four asks are choose-one, which the rule allows for four asks. The figures (before and after the deed, the year's hire, the receipt, the map of the Bombay Deccan) are unchanged.

## Second pass, same day: the outsider test, the figure rule, ask review 1

This section replaces what the section above says about the asks and the figures. The lesson is written by `reshape_r7.py` (sections, figures and the check that the four points are the bank's own sentences); `make_lesson.py` is the old generator and is not to be run.

| | First rules-2 version | Now | Limit (4 marks) |
|---|---|---|---|
| Voice on the main path | 118 s by its words | 82 s recorded, and 8 s for the end | 210 s |
| Asks | 4: mcq, catch, examine, mcq | 2: pick, mcq | 3 or 4; fewer when a further ask would fail the outsider test (R7) |
| First ask | 18 s | 19 s by its words (21 s recorded, to the end of the question) | 20 s |
| Longest talk | 36 s | 45 s | 45 s |

Ask review 1 (`review/ask-review-1.md`) failed all three asks of the version before this one: each could be answered by reading the source or the board. What was done, fix by fix:

1. **s06 (mcq, "why")**: every option is now a statement about receipts, so the word cannot decide. Right: "Moneylenders refused to give receipts". Wrong: "Receipts showed a smaller sum than was paid" (the chapter says fictitious figures were entered in bonds) and "Receipts were in a script the ryot could not read" (the chapter says ryots signed bonds without knowing what was in them). Checked against NCERT Theme 9 (Part III), the ryots' petitions to the Deccan Riots Commission.
2. **The pick "Who could enforce the deed?" is removed.** Sir writes the court sentence of point (II) himself.
3. **The map scene is cut** (it earned no mark and brought in 1875).
4. **The sort on (5.1) is removed.** Sir writes (5.1) and says why it earns the mark: it states the peasant's condition and does not repeat the quotation.
5. **New first ask: the year's hire**, before Sir sets it up. The reviewer asked for tiles; History's profile does not allow tiles (a validator error), so it is a **pick** on four boxes of the figure: Rs 48 (right), Rs 96 (Rs 4 for each carriage), Rs 192 (for each bullock), Rs 288 (for each of the six things). Each wrong value is a real misreading of "the hire thereof". Sir then writes "the hire thereof: one hire for the set" and `4 × 12 = 48`.
6. Not needed: the scenes whose Hindi words were to change are removed.

The two asks and what each needs: **s01b pick** needs the deed's clause read as one hire for the whole set (the student produces Rs 48; nothing is set up for them); **s06 mcq** needs the chapter (what the ryots' petitions said about receipts).

Figures (the figure rule): all four are plain boxes and lines drawn by `reshape_r7.py`, no people or icons, nothing over anything else, a result line with its own empty space until it is shown: `hire` (the two phrases of the deed, four amount boxes that can be tapped, the working), `same` (before the debt and after the deed), `year` (twelve months of Rs 4), `rcpt` (payment, receipt, and three lines: no receipt no claim, the ryots' complaint, the court). The map and the court figure are gone.
