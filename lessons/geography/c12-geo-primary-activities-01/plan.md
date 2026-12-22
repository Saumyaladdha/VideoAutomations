# Plan: c12-geo-primary-activities-01

Geography, CBSE Class 12 · Chapter 4 Primary Activities (NCERT *Fundamentals of Human Geography*, Ch 4) · 5 marks (1 a row, five rows) · teachers' bank Q4, page 2 · pattern `compare-or-differentiate` · format `table` · topic "Nomadic herding and commercial livestock rearing"

**Answer of record:** the teachers' model answer, word for word (the analysis found no error; "natural pastures" is the teachers' own summary and stays).

**In one line:** the student names both cases (two `mcq`s, which write the naming line), Sir writes the Purpose row, the student sorts six word-for-word phrases of the next three rows into the two columns (`sort`: the special interaction), Sir writes those rows, and the student completes the last row, Main areas (`mcq`). The copy is the bank's naming line plus one **stacked** compare table, one `reveal` and one mark a row.

## 1. Marks table

| Mark step | Mark | The decision behind it | Who |
|---|---|---|---|
| Naming line (Case 1, Case 2) | none (bank's note: "Five points of comparison, 1 mark each") | Case 1 is a type, not a movement (nomadic herding, not transhumance); Case 2 is a ranch, not a dairy | **student**: ask 1 (`mcq`), ask 2 (`mcq`) |
| Row 0 Purpose | 1 | follows straight from the two names and the case words ("food, clothing and shelter"; "sent to other countries") | Sir, told (the bank of the two naming asks) |
| Row 1 Movement | 1 | "in search of pastures and water" against "only moved from one fenced parcel" (the "moved" bait) | **student**: ask 3 (`sort`) |
| Row 2 Capital and method | 1 | "carried on by tradition" against "run on a scientific basis" | **student**: ask 3 (`sort`) |
| Row 3 Animals | 1 | "A wide variety of animals" against "only one type of animal is reared" (not "sheep" against "cattle") | **student**: ask 3 (`sort`) |
| Row 4 Main areas | 1 | which NCERT list is the commercial side (not the grain lands, not the dairy lands) | **student**: ask 4 (`mcq`) |

Four of the five marks, the last row, and both names are the student's. Marks on the copy: 1 + 1 + 1 + 1 + 1 = 5.

## 2. The copy on the board (fixed: do not reword)

| # | Block | Text | Mark | Written |
|---|---|---|---|---|
| L1 | `write`, `wrap` | `Case 1 shows **nomadic herding (pastoral nomadism)**` | | s02 `"ok:0.6"` |
| L2 | `write`, `wrap`, `indent: 1` | `and Case 2 shows **commercial livestock rearing (ranching)**.` | | s03 `"ok:0.6"` |
| T | `table`, `"kind": "compare"`, **`"stack": true`**, `"id": "t1"`, `"hold": true` | cols `["Basis", "Nomadic herding", "Commercial livestock rearing"]`; rows = `answer_tables[0].rows`, all ten cells exactly as in `question.json` | on the rows | s04 at about 1.4 |
| R0 | `reveal t1 [0]` Purpose | (cells as in the bank) | `"1"` | s04 at about 3.5 (Sir) |
| R1 | `reveal t1 [1]` Movement | | `"1"` | s06 sentence 1 |
| R2 | `reveal t1 [2]` Capital and method | | `"1"` | s06 sentence 2 |
| R3 | `reveal t1 [3]` Animals | | `"1"` | s06 sentence 3 |
| R4 | `reveal t1 [4]` Main areas | | `"1"` | s07 `"ok:0.6"` |

- L1 + " " + L2 equals the bank's naming line exactly (106 characters; the two names bold, bold once, here only). Splitting it lets each half appear when the student has named that case. No mark on L1 or L2.
- **Why the stacked table (decided from the 360×640 sheets).** I looked at `pipeline/tests/all-blocks/test/360x640/sheet0.png` and `02_2-1-s07.png` / `03_2-1-end.png`. In the plain three-column compare table (the "Number of cells / Chromosome number" table) each side column is about a third of 330 px, about 14 handwritten characters a line: this question's cells (64 to 113 characters) would run 6 to 10 lines each and a single row would fill the screen. The stacked layout (`"stack": true`, built and tested in `all-blocks`) puts the Basis as a band across the table and the two sides under it at half width, about 22 characters a line: the longest cell (113) takes about 6 lines, so one row is about 150 px and two to three rows fit on a phone screen. The validator allows 190 characters a cell in a stacked compare table, so no cell is shortened. The stacked header shows the two type names; the "Basis" heading itself is not printed (the band carries each basis word, in bold-style UI type). One table, not five small ones: the exam copy has one table, and the `reveal` keeps the newest row on screen.
- `"size": "sm"` is not needed with `stack` (the guide's `sm` advice was for the three-column layout); the writer may add it only if the 360×640 test shows a row taller than the board.
- No `heading` inside the table (a held table is one block). Section 2 holds the table from its head to row 4; nothing is written between the table and its reveals except Sir's asks.
- No Given block (`profile.json`: `table.given = never`), no sheet, no figure, no sixth basis, no introduction or conclusion.

## 3. The question card

```json
"question": {
  "source": {
    "title": "Read the given cases and answer the question that follows:",
    "text": "Case 1: Tenzin's family [[c1move|moves with its sheep]] [[c1season|from the plains to the mountain pastures in summers and returns in winters]]. The animals give the family [[c1needs|food, clothing and shelter]].\nCase 2: Peter rears [[c2one|only cattle]] on a [[c2perm|permanent farm]]. The farm is divided into [[c2fence|fenced parcels]] and its meat is packed and [[c2export|sent to other countries]]."
  },
  "text": "[[typ|Identify the types of animal rearing]] shown in Case 1 and Case 2. [[five|Compare them on the basis of any five points]]."
}
```

Words exactly as `question.json` (only the `[[key|…]]` markup is added). `source` of the lesson: `{"label": "Competency-based question · teachers' bank"}`; no year.

| Piece | Marked by | Style | When |
|---|---|---|---|
| `typ` Identify the types of animal rearing | Sir | highlight | s01, as he reads the ask |
| `five` Compare them on the basis of any five points | Sir | highlight | s01, same sentence, later |
| `c1season` from the plains … returns in winters | Sir | underline | s02 set-up, as he tells Tenzin's summers and winters |
| `c1needs` food, clothing and shelter | Sir | underline | s02 set-up |
| `c1move` moves with its sheep | Sir | underline | s02 set-up |
| `c2one` only cattle, `c2perm` permanent farm | Sir | underline | s03 set-up (the tempting pieces: "dairy?") |
| `c2fence` fenced parcels, `c2export` sent to other countries | Sir | underline | s03 `"ok:0.3"` and `"ok:0.5"` (the deciding pieces, after the answer) |

Never `circle`. The underlines in s02 and s03 are Sir's demonstration before an `mcq`; none of them names a type.

## 4. Scenes

Two sections. Seven scenes; four asks (5 marks: 3 to 5 asks).

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · `name` "Two cases, two types" | s01 Read the cases | tell (6 sentences) | Tenzin's family and Peter's farm as a two-line story. The question asks two things: first name both types, then compare on five points. NCERT's key idea: animal rearing is practised "either at the subsistence or at the commercial level", so each case is one of the two levels. Five points means five rows, each row one basis with both sides. | `question` at 0 · highlight `typ` at 4.3 · highlight `five` at 4.7 | none | | Reading and the two levels are the method for the whole answer. No type is named yet. |
| | s02 Case 1 | **ask 1** (4 sentences) | Tenzin's family goes up to the mountain pastures in summer and comes down in winter (underline `c1season`); the animals give them food, clothing and shelter: nothing is sold (underline `c1needs`); the family moves with its sheep (underline `c1move`). That is the subsistence level, life moving with the animals. "Question type poochta hai: Case 1 me kaunsa type hai?" | underlines as listed · **L1** at `"ok:0.6"` | `mcq`, device `choose-formula`. Prompt: "Which type of animal rearing is Case 1?" | (A) `Transhumance`: names the movement, not the type (mistake 1, the trap) · (B) `Shifting cultivation`: only the word "subsistence" is common; that is crop farming (mistake 4) · (C) `Nomadic herding (pastoral nomadism)` ✓ | The whole table depends on this name. The summers-and-winters phrase is NCERT's transhumance almost word for word, so the trap bites exactly here. |
| | s03 Case 2 | **ask 2** (4 sentences) | Bridge (bank and point ahead): one column has its name; now the other. "Only cattle" and "permanent farm" (underline `c2one`, `c2perm`) make many students write dairy. Recall, one line: in NCERT dairy farming is the rearing of milch animals for milk; mixed farming grows crops and rears animals together. "Agla sentence padho, wahi decide karega: Peter kya bechta hai, aur kahan?" | underlines as listed · underline `c2fence` at `"ok:0.3"`, `c2export` at `"ok:0.5"` · **L2** at `"ok:0.6"` | `mcq`, device `next-step`. Prompt: "Only cattle on a permanent farm: which type is it?" | (A) `Dairy farming`: read "cattle" and "farm", missed meat and export (mistake 2) · (B) `Commercial livestock rearing (ranching)` ✓ · (C) `Mixed farming`: Peter grows no crop (mistake 3) | The right column of the table depends on this name. The deciding words are in the second sentence of the case, which students skip. |
| 2 · `table` "Five bases, one row each" | s04 Draw the table, Purpose | tell (4 sentences) | Bridge (next step): with both names on the copy, the comparison is a table, never two paragraphs: one basis, both sides, one row, one mark (mistakes 8 and 9). The head carries the two names. First basis, Purpose: Tenzin's animals feed, clothe and shelter the family; Peter's meat goes to world markets. One sentence while the row is written; no cell read aloud. | **T** at 1.4 · **R0** (mark 1) at 3.5 | none | | Purpose is the two names said again with the case's words (the analysis: not asked). Sir models one complete row so the student sees what a row is before filling three. |
| | s05 Three bases | **ask 3** (5 sentences) | Bridge (next step): the next three bases are Movement, Capital and method, and Animals; each has one textbook phrase on each side. The test from s01: for the family's own needs, moving with the animals, the old way, or for sale, on one fixed place, with money and planning? Caution: decide by the deciding words, not by one word that looks familiar. "Batao, har phrase kis column me jaayega?" | nothing written before the answer (rows 1 to 3 are held) | **`sort`**, device `predict-then-see`. Prompt: "Which column does each phrase go in?" Bins: `["Nomadic herding", "Commercial livestock rearing"]` | cards (word for word from the cells), in this order: 0 `only moved from one fenced parcel` → bin 1 (bait: "moved", mistake 6) · 1 `carried on by tradition` → bin 0 · 2 `only one type of animal is reared` → bin 1 · 3 `in search of pastures and water` → bin 0 · 4 `run on a scientific basis` → bin 1 · 5 `A wide variety of animals` → bin 0 | The pattern's own interaction (guide section 4: "a `sort` puts statements under X or Y"). Three marks are won or lost on the side of a sentence. "moved" pulls card 0 to the nomadic side, and "sheep/cattle" thinking pulls the Animals pair; the student has to read "fenced", "tradition", "scientific", "variety", "only one type". |
| | s06 Write the three rows | tell (5 sentences) | One sentence a row while it is written: Movement: herders go with the livestock to find pastures and water, ranch animals only move between fenced parcels. Capital and method: tradition and natural pastures against an organised, capital intensive, scientific business. Animals: a wide variety in different regions against only one type on a ranch. Then the hook's payoff: sheep and cattle appear in both cells, so "sheep against cattle" earns nothing. | **R1** (mark 1) at 1.5 · **R2** (mark 1) at 2.5 · **R3** (mark 1) at 3.5 | none | Sir writes the full teachers' sentences the student has just placed; the sheep line names mistake 5 at the moment it bites. |
| | s07 Main areas | **ask 4** (4 sentences) | Bridge (bank and point ahead): four rows, four marks; the last basis is Main areas. On this row only NCERT's own places count. Sir says the nomadic side in his words: a core belt from North Africa to Mongolia and Central China, the tundra region of Eurasia, and small areas in South-west Africa and Madagascar. Caution: the same chapter has other lists, for grain farming and for dairy farming, and students mix them. "Commercial livestock rearing ke column me kaunsi list jaayegi?" | **R4** (mark 1) at `"ok:0.6"` | `mcq`, device `next-step`. Prompt: "Which list completes the commercial side?" | (A) `New Zealand, Australia, Argentina, Uruguay and United States of America` ✓ · (B) `Canadian and American Prairies, Pampas of Argentina, Velds of South Africa and Australian Downs`: NCERT's extensive commercial grain lands (mistake 7) · (C) `North Western Europe, Canada, South Eastern Australia, New Zealand and Tasmania`: NCERT's dairy regions (mistake 7) | The last mark and the last row are the student's. Both wrong lists are real NCERT lists from the same chapter, and each shares a country with the right one (Argentina; New Zealand), so the student must know the whole list. |

**Right-answer lines** (praise word, then the reason; one sentence per entry; no opener twice in the lesson):
- s02 "Sahi socha!" · Tenzin ki family jaanwaron ke saath chalti hai aur unhi par jeeti hai: nomadic herding, NCERT ka doosra naam pastoral nomadism (L1). · Plains se mountain pastures aur wapas, is movement ka naam transhumance hai: wo movement ka naam hai, type ka nahi, isliye copy par type likhte hain.
- s03 "Kya baat hai!" · Fenced parcels matlab ek permanent ranch, aur meat dusre countries ko export: ye commercial livestock rearing hai, yaani ranching (L2). · Ab copy par dono naam hain, aur poori table inhi do columns par khadi hogi.
- s05 "Kamaal kar diya!" · Fence aur scientific basis ranch ki pehchaan hain, aur tradition, variety aur pastures ki khoj nomadic herders ki. · Ab ye teen rows copy par likhte hain.
- s07 "Ekdum perfect!" · NCERT commercial livestock rearing ke liye yahi paanch countries ginata hai (R4). · Paanch bases, paanch rows, aur paanch marks poore.

**Nudges** (name the mistake, end "phir socho." / "phir dekho.", never give the answer):
- s02 (A) Transhumance: ye shabd ek movement ka naam hai; question "types of animal rearing" poochta hai, phir socho.
- s02 (B) Shifting cultivation: wo fasal ki kheti hai, jungle saaf karke; Tenzin ki family ke paas khet hai ya jaanwar? phir dekho.
- s03 (A) Dairy farming: dairy doodh ke liye hoti hai; case me Peter kya pack karke bhejta hai? phir dekho.
- s03 (C) Mixed farming: mixed farming me fasal aur jaanwar dono hote hain; Peter ke farm par koi fasal hai? phir socho.
- s05 card 0: "moved" dekh ke nomadic socha? Fence kahan lagti hai, ek permanent jagah par ya chalte raaste par? phir socho.
- s05 card 1: tradition matlab peedhiyon se chala aa raha tareeka; kya paisa aur plan wala business aise chalta hai? phir socho.
- s05 card 2: "only one type" ek specialisation hai; specialise kaun karta hai, jo bechne ke liye paalta hai ya jo khud ke liye? phir socho.
- s05 card 3: ranch par ghaas aur paani fence ke andar hi hai; dhoondhne kaun nikalta hai? phir socho.
- s05 card 4: science lagane me paisa aur plan lagta hai; kis type me capital zyada hai? phir socho.
- s05 card 5: Peter ke case me "only cattle" likha hai; variety kis side milegi? phir socho.
- s05 hint: "Har phrase ka deciding word dhoondho: fence, tradition, science, variety."
- s07 (B): ye NCERT ki grain farming ki grasslands hain, gehun ki kheti ki; ranching ke countries kaunse hain? phir socho.
- s07 (C): ye NCERT ke dairy regions hain, doodh wale jaanwaron ke; ranching ki list alag hai, phir socho.

**Bridges** (each next scene opens with "Ab…" or "To…"):
- s02 → s03: "Ab ek column ka naam mil gaya; doosre case me ek chhota sa trap hai." (bank and point ahead)
- s03 → s04: "To dono naam copy par aa gaye; ab compare, aur compare ka matlab table." (next step)
- s04 → s05: "Ab agle teen bases tum khud bharoge, Sir sirf test bata dete hain." (next step)
- s06 → s07: "Ab chaar rows, chaar marks; bas ek basis baaki hai." (bank and point ahead)
- s07 → end: "Dekha, dono naam aur chaar rows tumne khud decide kiye." then the recap.

## 5. Hook, intro and end

- **Title** (header, ≤ 32): `Tenzin's sheep, Peter's ranch` (29).
- **Hook** (`common-mistake`): card title "Class 12 · Primary Activities · 5 marks"; text: "Tenzin keeps sheep and Peter keeps cattle. Most students write exactly that in the Animals row, and the row earns nothing. Try it yourself first!" (It names a mistake without giving any ask's answer: the sort decides "variety" against "only one type", and the naming asks are untouched.)
- **Intro** (2 sentences, reassuring, no "Aaj hum padhenge"): "Ghabrao mat, do chhote cases hain aur ek table." "Bas dhyan rakhna, yahan galti jaanwaron me nahi, unke tareeke me hoti hai: chalo saath me dekhte hain."
- **End** (`recap-trap`), title "The traps, once more". Sir says three sentences; each point is written as he says it (`remember_at`, one per sentence):
  1. `Name the type, not the movement` (31)
  2. `One basis, both sides, one row` (30)
  3. `Sheep and cattle sit on both sides` (34)
  - `end.card` (with `card_at` in the last sentence): `Transhumance is a movement, not a type` (38).
- **Word cards** (from the analysis, section 10, only those that give no answer away): herders, livestock, pastures, hides and skin, capital intensive, scientific basis, tundra. **No cards** for pastoral nomadism, ranch, fenced parcel, specialised activity or transhumance: each would put the answer of ask 1, 2 or 3 on screen.

## 6. Explain-before-ask

- **Ask 1 (mcq, Case 1):** Sir has given NCERT's two levels (subsistence or commercial), told Tenzin's story and underlined the three clue phrases, and said the family uses, not sells. Not visible: any type name, L1, the word "transhumance" (it is only an option).
- **Ask 2 (mcq, Case 2):** Sir has underlined the tempting pieces, recalled in one line what dairy and mixed farming are, and sent the student to the second sentence ("what does Peter sell, and where?"). Not visible: L2, any underline on "fenced parcels" or "sent to other countries", the table.
- **Ask 3 (sort):** Sir has drawn the head (both names) and modelled a full row (Purpose), named the three remaining bases, and given the test (own needs, moving, old way against for sale, one fixed place, money and planning). Not visible: rows 1 to 3 (held). The Purpose row, already written, contains none of the six card phrases.
- **Ask 4 (mcq, Main areas):** Sir has said the nomadic side of the row in his words and warned that the chapter's grain and dairy lists get mixed in. Not visible: row 4 (held), any of the three lists on the board.
- **Never asked:** a story detail (Tenzin, Peter, sheep), a basis word (Sir writes them), the Purpose row, an opinion, anything on a map.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `common-mistake` | assigned; 3 of 25 in the refreshed ledger (2026-12-16), second least used. It fits: mistake 5 (sheep against cattle) is the most common way this exact table loses a mark, and it spoils no ask |
| opening | `given-first` | fixed for exam-first lessons (no Given block in Geography; the first scene reads the cases) |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `recap-trap` | assigned; 5 of 25 (inside the 1-in-2 budget). It fits: every mark here is lost to a trap (type for movement, a sentence on the wrong side, the animals, a neighbour's list), so the close is the traps |
| ask 1 | `mcq` · `choose-formula` | staple device: picks the concept that applies |
| ask 2 | `mcq` · `next-step` | staple |
| ask 3 | **`sort`** · `predict-then-see` | the special interaction; the student places, then Sir writes the rows. sort 6 of 25, inside its 1-in-3 budget |
| ask 4 | `mcq` · `next-step` | staple; the final row is the student's |

- **Special interaction: `sort`, as assigned and the first choice.** It is the guide's interaction for this pattern, and the copy is literally two columns to be filled. `examine` (the fallback) would show a whole wrong copy: on a 5-row table with 100-character cells it would be the longest card in the lesson and would repeat what the sort and the hook already catch. No slider, pick, bet, catch or estimate: left to the other two Geography lessons.
- **Sort cards are deciding phrases, not whole cells.** Each card is a contiguous, word-for-word piece of a teachers' cell (23 to 33 characters). Every earlier `sort` in the library used cards of 15 to 29 characters; whole cells (64 to 113 characters) would make the six chips and the two boxes taller than a 360×640 screen. The full sentences go on the copy in s06, unchanged.
- **Kinds and positions:** tell, mcq, mcq, tell, sort, tell, mcq (scenes s01 to s07). No non-mcq kind twice in a row. Correct position: ask 1 third (C), ask 2 second (B), ask 4 first (A).
- **Against the subject's other lessons:** `c12-geo-human-settlements-01` (plan written) uses hook `trap`, ending `exam-tip`, asks mcq · catch · mcq; this lesson shares none of its hook, ending or special kind, and its asks sit at different positions (s02, s03, s05, s07 against s02, s03, s04 with a different kind order). `c12-geo-world-population-01` had no plan when this was written; it was given pick or bet first. All three are different chapters, so the chapter rules do not apply.
- **Library warning to expect:** the last lesson in the ledger, `c12-pol-bipolarity-03`, also has `sort` as its signature, so `compare.py` may warn "same signature set as one of the last two lessons". Reason to keep it: fit beats variety (`variety.md`, limit 3); the comparison table is the one place in Geography where a two-bin sort is the exam task itself, and sort stays inside its budget. The two Geography lessons planned beside this one carry catch and pick/bet, so the library's next lessons differ.
- **Praise openers:** "Sahi socha!", "Kya baat hai!", "Kamaal kar diya!", "Ekdum perfect!"; none twice. Avoid "Shabaash!" and "Bilkul!" (most used in the ledger) and "Zabardast!", "Ye hui na baat!", "Bahut khoob!" (the sibling Geography lesson).
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

5 marks: 290 to 440 s on the main path, 3 to 5 asks (`formats.md`). Aim near 330 s.

| Part | Sentences | Words (Hinglish), at most |
|---|---|---|
| intro | 2 | 30 |
| s01 | 6 | 85 |
| s02 + right-answer line | 4 + 2 | 60 + 40 |
| s03 + right-answer line | 4 + 2 | 60 + 35 |
| s04 | 4 | 60 |
| s05 + right-answer line | 5 + 2 | 75 + 30 |
| s06 | 5 | 85 |
| s07 + right-answer line | 4 + 2 | 70 + 30 |
| end | 3 | 45 |
| **Total** | 45 | **about 755 words: about 330 s** at 2.3 words a second |

About 5.5 minutes of voice; with four asks (one a six-card sort), about 6.5 minutes of video. If a draft runs over, cut from s01 (the story) and s04 first, never a line of the copy. Sir never reads a cell aloud in full (guide section 7, item 14).

## 9. Notes for the writer

- **Table JSON:** `{"type": "table", "kind": "compare", "stack": true, "id": "t1", "hold": true, "cols": ["Basis", "Nomadic herding", "Commercial livestock rearing"], "rows": <answer_tables[0].rows exactly>}`; then five `reveal` items, each `"mark": "1"`. Check the ten cells against `question.json` in Python (character for character).
- **Screen check at 360×640, 390×844 and 1280×720:** (1) after each reveal, the whole new row (band + both cells) is on screen; (2) the sort sheet with six chips and two boxes fits without covering its prompt; (3) ask 4's three long options (73 to 96 characters) fit full width. In the all-blocks 360×640 shots a red diagonal line crosses the first row of the stacked test table (`03_2-1-end.png`); it seems to come from another item of that test lesson, but confirm no stray line crosses this lesson's table.
- **Spoken nomadic areas in s07** must be NCERT's places only (North Africa, Arabian peninsula, Mongolia and Central China; tundra region of Eurasia; South-west Africa, Madagascar); no "dry" or "cold" description that NCERT does not give.
- **Distractor lists in ask 4** are NCERT's own words (analysis section 9): grain "the Canadian and American Prairies, the Pampas of Argentina, the Velds of South Africa, the Australian Downs"; dairy "North Western Europe … Canada … South Eastern Australia, New Zealand and Tasmania". Check both strings against the NCERT text before writing.
- **Transhumance** is said once, in the s02 praise line, and is never on the copy (it appears on screen only as option A of ask 1 and in `end.card`).
- On screen: British spelling (organised, specialised), no "etc.", no arrows, no `%`. Place names as the bank: South-west Africa, United States of America.
- Figures: none (`figure_needs` is empty; the table fills the screen; maps are not built).

## Needs (from the writer, 2026-12-16)

- **`sort` with six cards does not fit the phone card.** At 360×640 the sort sheet shows the prompt, two bins (each at least 92 px) and then room for only one row of chips; with six deciding phrases (23 to 33 characters, one chip a line) the chips below the first are cut off at the card's bottom edge, and `test.js --wrong --size 360x640` fails ("card: carried on by tradition"). Shorter chips do not help: even four 15-character chips need two rows. The player needs a sort sheet that fits more than two chips at 360×640 (smaller bins, or a scrolling chip pool that the test accepts).
- **Used instead (nearest correct block):** an `examine` ask on a `copy` (device `be-the-examiner`) in its own section "Which side?" (s04): Kabir lists the same six word-for-word phrases for the nomadic herding column; the student marks each ✓ or ✗ (wrong: "only moved from one fenced parcel" (the "moved" bait), "run on a scientific basis", "only one type of animal is reared"). Each line has its own nudge (the plan's card nudges), so the decision and the mistakes are the plan's. The copy is in its own section so the held table's rows, revealed later, never push it off the screen; the table section follows (s05 Purpose by Sir, s06 the three rows, s07 Main areas ask). This also gives three sections.
- **Copy timing:** the `copy` is written in the ask sentence (`at` 3.3). Written earlier, the pen of each copy line ends about 22 px past the line's box until the ask card opens, and `test.js` reports "too wide" for every copy line (a player issue of `.cpl .hw`, flex: 1).
- **Shorter option texts on phones:** ask 1 option C is "Nomadic herding" and ask 2 option B is "Commercial livestock rearing" (prompts "Case 1 shows which type?" and "Case 2 shows which type?"): the longer forms pushed option C below the card's edge at 360×640. The full names, with "(pastoral nomadism)" and "(ranching)", are written on the copy in L1 and L2.
- **compare.py note:** the device menu in `variety.md` lists no device for `sort`; with `examine` the device is `be-the-examiner`, and compare passes with no warnings.

## Needs (round 1 review, 2026-12-16)

- **[player] Header of a held `stack` compare table jumps when the first row is revealed.** With every body row hidden, the two headings take auto widths (about 35/65); the first `reveal` snaps them to 50/50 and "COMMERCIAL LIVESTOCK REARING" wraps to two lines (360 `37`→`38`, 390 `27`→`28` after the round-1 rebuild). Suggested shared fix: `.tb.stkd table{table-layout:fixed;width:100%} .tb.stkd th{width:50%}` in `pipeline/player/blocks.css`, plus an all-blocks case. Not changed here: the writer may not edit `pipeline/`.
- **[player] A one-cell `reveal` for stacked compare tables** (e.g. `"cells": [[4,1]]`) would let the known side of a row be written before the ask about the other side. Used instead: the nomadic Main areas list is said in the right-answer reply as the whole row is revealed (`ok:1.0`).
- **[player] Row ticks of a `stack` compare table** gather in one strip at the table's foot instead of beside each basis band.
- **[guide] `subjects/geography/guide.md` §3** still says "A stacked layout for long cells is not built yet"; `schema.md` now documents `"stack": true`.

## Reshaped for rules version 2 (21 December 2026)

The teachers' review (`pipeline/rules/teacher-review.md`) sets 5 marks = at most 240 s of voice and 4 asks, the first within 20 s.

- **Before:** 319 s of recorded voice, 7 asks (examine, mcq, mcq, sort, cell, mcq, tiles), the first after 43 s, one talk of 75 s.
- **Now:** about 100 s by the word count, 4 asks (mcq, tiles, two, pick), the first at about 17 s, no talk over 35 s.
- **Cut:** Rohan's three-line copy to examine; the two separate naming asks (now one); the sort of phrases ("scientific basis",
  "by tradition": the side is plain from the words); the cell ask; the list mcq for row 5; the tiles on Riya's repeated basis
  (the repeated basis could be spotted from the wording alone). Rows 1 and 2 are written by Sir, with their marks.
- **Every ask needs the chapter (the outsider test):**
  1. mcq, the two names: transhumance is the seasonal movement, not the type; factory farming and dairy farming are the chapter's other cattle types.
  2. tiles, row 3, asked cold (ask review 1): ranching is *capital* intensive, not land (a ranch is huge) and not labour (the mix-up with
     intensive subsistence farming). "Fences, packing, export" is said and written only after the answer, as the reason.
  3. two, row 4: Rohan writes "sheep against cattle" (what the cases say), Meera "a wide variety against only one type" (what the chapter says).
  4. pick on the map, row 5: Sir names the first two regions of nomadic herding; the student taps the third among A, B, C
     (South-west Africa; Argentina and Australia are the ranching countries students mix it with).
- **Figures:** `fig_cases` was redrawn without clip-art (no tent, stick figure, sheep, cows, ship): two rows of boxes and arrows in the
  question's own words, showing what moves in each case; the two names have their own free space at the right of each heading.
  `fig_areas` (map.py): three lettered pins for the ask; the frame now starts at 130 W so that "Central China" fits to the right of its pin
  (on the whole-world frame that name lay across India); "Argentina" no longer touches the ring around Uruguay. India keeps its official boundary.
- **Taps:** each card says what to tap ("Tap one pair", "Tap the word", "Tap a name", "Tap A, B or C on the map").
- The ending is a what-if for the student to think over (Peter selling milk: dairy farming), not a recap of the whole table.

### After the final check (21 Dec 2026)

Applied the four fixes of `review/final-check.md`; no ask was changed.

1. End lines short enough to fit: "Name the type: transhumance is only a movement", "Animals row: wide variety against one type".
2. Both tables carry the case in the column heads: "Nomadic herding (Case 1)", "Commercial livestock rearing (Case 2)", so the model answer on the end card says which case is which.
3. s06: the line under the map reads "Named pins: areas of nomadic herding"; pins B and C leave the map half a second after the right answer (not in s07).
4. s05: the two students' rows are on the board from the first word, so Meera's row is complete when the ask opens.

Polish: the last map no longer shows the two red specks (the frame starts at 129° W, and `fig_areas.sh` drops the two pieces of the USA shading that lie west of the date line, the western Aleutians). The s04 "labour" nudge now ends "Peter ke farm par kya-kya laga hai, phir socho." (one clip, `s04_w0`, recorded again).
