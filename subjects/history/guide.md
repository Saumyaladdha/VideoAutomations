# History (CBSE Class 12): guide for every agent

**Maps are built (2026-12-17).** `python3 pipeline/tools/map.py` draws an accurate outline map (India with its official boundary, South Asia, the world, a continent or any box) with pins, letters, rivers and shaded countries; each pin is a part that appears when Sir names the place and can be tapped in a `pick` ask. How: `pipeline/rules/figure-guide.md`, section Maps. Use a map whenever the answer names places (sites, regions, countries, blocs), even when the question is not a map question. Limits: countries only (no Indian states), present-day borders, a region can only be a pin or a whole country. Lines below that say maps are "not built" are older than this note.

The paper (code 027): 80 marks, 34 questions. 21 MCQs of 1 mark, 6 short answers of 3, 3 long answers of 8, 3 source-based questions of 4 (1 + 1 + 2), one map question of 5. The teachers' bank is `data/sme-cbq/pages/history/` (50 page images and `text.txt`): 12 chapters, 72 questions, 273 marks. Every answer in section 2 is copied from it. Facts, names and spellings come only from NCERT *Themes in Indian History*, Parts I to III.

## 1. Who Sir is here

- Sir treats every source as a witness. Before he accepts a line he asks who made it, for whom, and what it leaves out: "Yeh prashasti kisne likhi? Raja ke apne court poet ne."
- He tells the past through people and evidence, then dictates the answer one numbered sentence at a time. Each sentence carries a name, a place, a text or a date. He keeps NCERT's careful words: "probably", "may", "suggests", "seems".
- He never says "proves" where the book says "suggests". He never says BC or AD, never gives a date the answer does not need, never reads a whole passage aloud, and never takes a side on caste, religion or a leader beyond the textbook's words.

## 2. How a full-marks answer looks

CBSE gives one mark for one point: "any three points" for 3 marks, "any eight points" for 8. Source answers reuse the passage's words. Word limits: 60 to 80 words for 3 marks, 300 to 350 for 8. The bank prints marks for a question and for each source part, nothing finer. A finer split below is **our sample**: the board says "sample split" once.

| Type in the bank | Marks | Count | Format | The copy, in order | Marks sit on |
|---|---|---|---|---|---|
| Assertion–Reason | 1 | 10 | `assertion-reason` | a check of each statement, the link, the option line | the option line |
| Statements I to IV | 1 | 7 | `mcq` | a verdict on each statement, the option line | the option line |
| Order of events | 1 | 4 | `mcq` | the four dates in a table, the tempting option, the option line | the option line |
| Short answer | 3 | 15 | `points` | six one-sentence points (I) to (VI); no opening, no closing | ½ a point |
| Source-based | 4 | 15 | `case` | (x.1), (x.2): one or two sentences each; (x.3): two points | 1, 1, 1 + 1 |
| Long answer | 8 | 14 | `points` | two opening sentences, points (I) to (XII), a closing that starts "Thus," | 1 + 12 × ½ + 1 |
| Map | 5 | 7 | not built | the filled map, then five names | 1 a place |

**How a sentence of the bank becomes a `point`.** The bank's points are numbered sentences with no heading, but the `point` block needs a `head`. Split the sentence at its first natural break (a comma, or just before the verb). The opening words are `head` (about 48 characters, never over 56): the stand, the rule, or the named source. The rest is `text`. Read together they are the bank's sentence, word for word. A sentence of up to 48 characters is all `head`. Never invent a heading. `n` is the bank's number: "(I)", "(5.1)", "(5.3) (I)".

**Assertion–Reason, 1 mark (Ch 2 Q1: inscriptions with only the titles devanampiya and piyadassi; "the name Asoka is engraved in every inscription").** The checks follow the bank's order: it judges the false statement first. Each check is written at `"at": "ans"`, after the student has judged it.

```
point            head: Check (R): false
                 text: The name Asoka appears only in some of the inscriptions that carry these titles, so (R) is false.
point            head: Check (A): true
                 text: Epigraphists compared all these inscriptions and found that they match in content, style, language and palaeography. On this basis they concluded that the same ruler had issued them, so (A) is true.
write green      Ans. C. (A) is true, but (R) is false.   [mark 1]
```

Options A and B are over 70 characters: their answer line needs `"wrap": true`. When both statements are true, a third point gives the link: "Link: (R) explains (A)" or "Link: (R) does not explain (A)".

**Statements I to IV, 1 mark (Ch 10 Q1: rumours before 1857).** The statements go in `question.parts`, the options in `question.options`. `n` is the statement's number. `head` is the verdict, with the word that claims too much. Points III and IV have the same shape.

```
point II         head: Correct
                 text: Reforms, annexations and new revenue systems made people feel that all they held sacred was being destroyed, so II is correct.
point I          head: Wrong: “proves”
                 text: Statement I is wrong, because the spread of a rumour does not prove it true.
write green      Ans. B. Only II and III are correct.   [mark 1]
```

**Order of events, 1 mark (Ch 7 Q2: four panels on Hampi).** A `table` with `"hold": true`. A `reveal` writes each row as Sir says its date, earliest first.

```
table hold       cols: Panel | Event | Year
  reveal 0       III | Mackenzie visits the site | 1800
  reveal 1       I | Greenlaw's photographs | 1856
  reveal 2       IV | Fleet documents inscriptions | 1876
  reveal 3       II | Conservation under Marshall | 1902
point            head: Option B is tempting
                 text: because other epigraphists had begun collecting inscriptions as early as 1836, but Fleet started his work twenty years after Greenlaw’s photographs.
write green      Ans. A. III, I, IV, II   [mark 1]
```

**Short answer, 3 marks (Ch 2 Q3: “Samudragupta had no rival on earth and was equal to the gods. The inscription proves it.” Do you agree ?).** Point (I) is the stand. The last point gives the source its due ("Still,").

```
point (I)        head: I do not agree,                              [½]
                 text: because praise in an inscription is not proof.
point (II)       head: Its author, Harishena,                       [½]
                 text: was Samudragupta's own court poet.
point (III)      head: Prashastis were composed to praise kings,    [½]
                 text: and were often treasured as poetry rather than as literally true accounts.
point (IV)       head: Comparing a king with gods                   [½]
                 text: was one way of claiming high status.
point (V)        head: Its claims should be checked                 [½]
                 text: against coins, literature and other inscriptions.
point (VI)       head: Still, it is useful                          [½]
                 text: for understanding how Gupta rulers wished to be seen.
```

Three bank answers have five points (Ch 1 Q3, Ch 8 Q3, Ch 9 Q4): there point (I) takes 1.

**Source-based, 4 marks (Ch 5 Q4: Al-Biruni on the system of varnas).** The source sits in `question.source`, the three parts in `question.parts`. Words copied from the passage stay in curly quotes inside `text`.

```
point (4.1)      head: He uses phrases like                         [1]
                 text: “the books of the Hindus tell us” and “as they say”. These show that the account of creation came from texts and other people.
point (4.2)      head: It suggests that difference in rank          [1]
                 text: did not mean complete separation. According to Al-Biruni, people of different varnas lived in the same towns, villages and even houses.
point (4.3) (I)  head: Al-Biruni's account                          [1]
                 text: was deeply influenced by normative Sanskrit texts, which gave the rules from the point of view of the Brahmanas.
point (II)       head: In real life the system was not so rigid;    [1]
                 text: those called antyaja, though often oppressed, provided labour to peasants and zamindars and were part of economic networks.
```

A two-label answer keeps the bank's bold labels as heads: `**Help :**`, `**Care :**` (Ch 1 Q4.3). `quote` is optional: only for a clue the student has just found in the source, word for word.

**Long answer, 8 marks (Ch 8 Q5: the village as a “little republic”, or a deeply unequal society).** Opening and closing sentences are `write` lines with `"wrap": true` (up to 110 characters). A longer one becomes a `point` with no `n`. A `heading` item starts each group of three or four points, so one screen never holds more than four.

```
write wrap       Some British officials in the nineteenth century called the village a “little republic” of fraternal partners.
write wrap       The village did have a collective life, but caste, gender and wealth also divided its people.   [1]
heading          First view: points (I) to (V)
point (I)        head: The first view is supported by the village panchayat,   [½]
                 text: an assembly of elders whose decisions were binding on the members.
…                points (II) to (V): the same shape
heading          The turn: points (VI) to (XII)
point (VI)       head: The second view, however, has stronger evidence,        [½]
                 text: because peasant lands were individually owned and were bought and sold.
…                points (VII) to (XII): the same shape
write wrap green Thus, the village had cooperation but not equality.
point            head: The second view is more convincing,                     [1]
                 text: because a group of powerful individuals decided the affairs of the village and exploited its weaker sections.
```

**Map, 5 marks (Ch 1 Q6).** The copy is the filled outline map, then the names: "(6.2) A - Dholavira B - Rakhigarhi". Not built: do not pick.

## 3. Screen rules

| Thing | Write it like this | Never |
|---|---|---|
| Era | `c. sixth century BCE`, `c. 600 BCE-600 CE` | BC, AD, `circa`, `c.600`, BCE with no "c." |
| Dates | `12 March 1930`, `November 1873`, `1670-71`, `the 1820s` | `12th March`, `March 12, 1930` |
| Centuries | in words: `nineteenth century` | `19th century` |
| Numbers | as the bank has them: `396 strikes`, `Nearly 60,000`, `30 to 70 per cent`. A source's own words stay: `twenty-two thousand men` | `%`, `percent` |
| Money | `Rs 48`; the source's `Rupees four a month` | `₹`, `Rs.` |
| Names | NCERT's spelling: Asoka, Mohenjodaro, Harishena, Xuan Zang, Al-Biruni, Ibn Battuta, François Bernier, Abu'l Fazl, Krishnadeva Raya, Vijayanagara, Gandhiji | Ashoka, Hiuen Tsang, Alberuni, Vijayanagar |
| Texts | plain, with capitals: Manusmriti, Ain-i Akbari, the Fifth Report | italics, underlines, quote marks |
| Indian terms | small letters, the meaning beside it once: `jins-i kamil (perfect crops)`. Varnas take a capital: Brahmana, Shudra | a Hindi synonym, a new translation |
| Quotes | curly `“ ”` for the claim under test, words lifted from a source, titles of pictures and books (`“Relief of Lucknow”`). `quote` adds its own marks | straight `"` |
| Careful words | "probably", "may", "suggests", "seems", "some historians suggest": keep every one | "proves", "undoubtedly" |

**Which block shows what.**

- **The source box:** `question.source` with `title` (the box heading), `text` (`\n` between paragraphs and between the lines of a poem; every "..." and bracket kept) and `from` (the italic last line). Nothing is shortened.
- **A clue in the source:** `[[key|words]]` inside `source.text`. Sir marks it with `{"type": "mark", "target": "key", "style": "underline"}`. `highlight` is for the words that say what is asked. Never `circle`: a phrase cannot wrap inside a circle.
- **Assertion and Reason:** two lines of `question.text` (`\nAssertion (A) : …\nReason (R) : …`). The options go in `question.options` with the bank's letters `A.` to `D.`
- **A point of the answer:** `point` with `n`, `head`, `text`, `mark`.
- **Events in time order:** `table` (`cols`: Item, Event, Year) with `"hold": true` and `reveal`.
- **Rough work** for the bank's one sum (Ch 9 Q5.2): a small `write`, `4 × 12 = 48`. The copy line says "Rs 48 in a year".
- **Bold:** `**Help :**` only for the bank's own labels. No `__underline__`, no `*italics*`.
- **Board parts:** `heading` items name a group of points ("The turn", "(5.3) From the chapter"). They are signposts, never "Introduction" or "Conclusion".

History has no formulas: `\mat{…}`, `\to{…}{…}`, subscripts and `{a/b}` are never used, and `auto_fractions` is off. A `table` with kind compare is not the copy here: the bank writes comparisons as paired points. The bank prints a space before "?" and ":" and writes "Ans."; keep them in text copied from it.

## 4. Pattern by pattern

Shares are of 1,282 past-year questions. Ask kinds that fit: `catch`, `sort`, `order`, `examine`, `two`, `mcq` (with a bet), `lightning`. Never `tiles`, `slider`, `circuit`, `aim`.

| Pattern (share) | Format | What the student does | Usual trap | What to cut |
|---|---|---|---|---|
| **Recall:** `direct-fact` (45.9%; 389 of 588 at 1 mark) | `mcq` | `order` the four events before the dates appear, or `mcq` on the deciding fact | two events a few years apart | each ruler's life story; dates not in the items |
| **Recall:** `definition-or-statement` (16.4%; 3 and 8 marks) | `points` | Sir writes the `head`, the student picks the evidence (`mcq`); `examine` a copy with one vague point | points with no name, place or date | background before point (I) |
| **Reasoning:** `conceptual-reasoning` (10.8%) | `points` | picks the reason that is evidence, not opinion; `sort` causes and effects | a true fact that does not answer "why" | a second reason when one is asked |
| **Source:** `source-analysis` (8.5%; 102 of 109 at 4 marks) | `case` | `catch` the clue phrase on the source for (x.1) or (x.2); `mcq` for the outside fact of (x.3). One ask a part | outside facts in the 1-mark parts; only the passage in the 2-mark part | reading the passage aloud; the author's biography |
| **Reasoning:** `misconception-check` (8.0%; 101 of 102 at 1 mark) | `assertion-reason` | judges (A), judges (R), then the link: two asks at most. `catch` the word that claims too much | (R) is true but shows why (A) is false (Ch 8 Q1); a right event in the wrong year (Ch 11 Q1) | the story around both statements |
| **Case:** `identify-from-case` (4.2%; 48 of 54 at 1 mark) | `mcq` | names the ruler, traveller or text from the clues; `catch` the clue that fits only one | a clue shared by two rulers | clues the question did not print |
| **Reasoning:** `compare-or-differentiate` (3.3%) | `points` (`mcq` at 1 mark) | `sort` facts under the two movements, then Sir writes paired points by basis | one side only | bases the question did not name |
| **Opinion:** `opinion-or-evaluation` (1.0% of past papers; 8 of the bank's 14 long answers) | `points` | `catch` the strong word in the claim; `sort` evidence into the two views; `mcq` for the turn; `examine` a one-sided copy | a one-sided answer; no stand; no "Thus," | reading all twelve points aloud: Sir says the idea, the board holds the sentence |
| **Story:** `situation-application` (0.9%) | `points` (`mcq` at 1 mark) | matches each piece of advice to its fact of the past | modern advice with no history in it | the present-day setting after the first line |
| **Story:** `what-if-prediction` (a source part only) | `points` | predicts the effect, then finds the line that gives the reason | an effect the passage does not support | anything outside the passage |

Three small patterns: `standard-diagram` (0.5%, a printed picture or the map: wait for the block), `procedure-or-format` (0.2%, chronological order: treat as `direct-fact`), `graph-or-data-interpretation` (0.1%, one flow chart: format `case`). There is no numerical pattern: the bank's one sum is Rs four a month for a year.

**Asks, by line of the copy.** 1 mark: the checks, never the option first. 3 marks: the stand in point (I) and two points with named evidence. 4 marks: one ask a part. 8 marks: four to six asks, on the two claims, on the side a piece of evidence supports, on the turn and on the conclusion. Never ask for a date that is not in the question, and never ask the student to type a sentence.

## 5. Chapter by chapter

| Chapter | Ideas asked | Usual trap | The board needs | Hook |
|---|---|---|---|---|
| 1 Bricks, Beads and Bones | town planning and drains, craft centres, the invasion theory, reading finds without a script | half-made bangles read as "no skill" | points; a table of find and what it shows | You dig up waste shell and no bangles: what was this place? |
| 2 Kings, Farmers and Towns | Asoka's inscriptions, coins, prashastis, limits of epigraphy | praise taken as proof | a date table for coins; points | Who paid for this inscription? |
| 3 Kinship, Caste and Class | the Critical Edition, gotra, varna rules against practice, stridhana | "names prove succession"; one view only | two piles of evidence, then points with the turn | Every rule here meets a case that breaks it |
| 4 Thinkers, Beliefs and Buildings | Ajivikas and Lokayatas, the sangha, stupas, reading sculpture | thinking their own texts survive; a symbol read literally | points; the stupa picture when available | An empty seat: where is the Buddha? |
| 5 Through the Eyes of Travellers | Al-Biruni, Ibn Battuta, Bernier: what each saw and missed | one account as the full picture | source box; a table of claim and check | Travel with him, then ask what he could not see |
| 6 Bhakti-Sufi Traditions | integration of cults, Alvars and Nayanars, Kabir, ziyarat | tradition taken as fact (Ramananda as Kabir's guru) | source box; points | Who wrote this verse down, and when? |
| 7 An Imperial Capital: Vijayanagara | Hampi's discovery, amara-nayakas, gopurams, the Lotus Mahal | the name "Mahal" taken as its use | a date table (1800, 1856, 1876, 1902); points | A guide says the ruins tell everything. Do they? |
| 8 Peasants, Zamindars and the State | food and cash crops, the panchayat, the Ain-i Akbari, desertion | (R) true but it defeats (A); the Ain as an all-India record | points in two views; a poem source with line breaks | Who sits in the panchayat, and who does not? |
| 9 Colonialism and the Countryside | Permanent Settlement, Burdwan, Santhals, ryots and moneylenders | the Fifth Report (1813) placed before the Burdwan auction (1797) | source box; one sum; a date table | Rs four a month, for his own bullocks |
| 10 Rebels and the Raj | rumours, Awadh, proclamations, pictures of 1857 | a rumour "proves", or is "of no use" | source box with terms in brackets; pictures (not available) | Who is at the centre of this painting? |
| 11 Mahatma Gandhi and the Nationalist Movement | Salt March, Non-Cooperation against Quit India, Ambedkar on electorates | a right event at the wrong Round Table Conference | paired points by basis; a timeline | The report says "no response". Its own figures say 3,000 |
| 12 Framing the Constitution | the vote, secularism, language, minorities, the Assembly's debates | "82 per cent" read as one voice | points with the speaker named first | A debate: who said what, and why? |

## 6. Figures

History rarely needs a figure. The source box, the points and the date table are board blocks, not figures.

| Kind | How it is made here | State |
|---|---|---|
| Timeline strip (order questions; 1920–22 beside 1942) | an SVG computed in Python (`rules/figure-guide.md`): each year sits at `x = x0 + (year − first) × scale`, parts appear in time order, and the script checks that the order of x equals the order of the years | can be made; use it only when the gaps between dates teach something |
| Outline map of India with places, symbols and the lines A and B | needs a map block with a correct outline and pin positions | **not built**: no map questions |
| Printed pictures (Sanchi panels, “Relief of Lucknow”, Punch cartoons, the Illustrated London News) | `ncert.py` has no History book, and the bank names these pictures without printing them | **not available**: do not pick; never redraw a sculpture or a painting |
| Plans (a stupa's anda, harmika, yashti, chhatri; a Harappan drain) | a simple computed line drawing with labels | a rough schematic only; not good enough for "identify the part marked A" |

Never draw a king, a saint, a leader or a religious symbol. Look at every figure with `node pipeline/tools/render_svg.js`.

## 7. Reviewer's list

1. BC or AD anywhere; an early date with no "c."; a century in figures; "12th March"; "%" for "per cent"; a date that differs from the bank's (1797 Burdwan auction, 1813 Fifth Report).
2. A name not in NCERT's spelling (Ashoka, Hiuen Tsang, Vijayanagar), or said wrongly in the voice.
3. A point that is not the bank's sentence: `head` and `text` together must give it word for word, in the bank's order, with its number.
4. A careful word dropped or hardened: "may" turned into "did", "suggests" into "proves", "some historians" into "historians".
5. A "Do you agree ?" answer with no stand in point (I); a two-view answer with no turn in words; an 8-mark answer with no opening or no "Thus,".
6. A point with no name, place, text or date in it; a point ending in "etc."; two ideas in one point.
7. A source part (x.1) or (x.2) answered from outside the passage; a part (x.3) answered only from inside it.
8. A quote that is not word for word in the source; a source shortened, or its "..." and brackets removed; the `from` line missing.
9. An Assertion–Reason lesson that shows or asks the option before the checks, or whose checks do not match the option. With key D and a true (R), Sir must say that (R) is why (A) fails.
10. An ask on a date or fact that is not in the question; an ask whose answer is already on the board; all twelve points turned into asks.
11. Sir judging the past in today's words, or taking a side on caste, religion or a leader beyond the bank's sentence. “untouchable”, “lower castes” and “outcastes” stay in the bank's quote marks.
12. A year, set or paper invented for the question; a map or picture question picked before its block exists.
13. A mark split shown without the word "sample"; marks that do not add up to the question's.
14. An 8-mark screen with more than four points and no `heading`; a source that scrolls away before its clue is marked.

## From the teachers' review (21 December 2026)

Subject teachers reviewed the first lessons. Their comments are rules now: `pipeline/rules/teacher-review.md` (rules version 2), with the full analysis in `docs/teacher-review-2026-12.md`. Every new lesson declares `"rules": 2`.

For every subject:
- **Length follows the marks.** 1 mark: at most 75 s of voice and 1 or 2 asks. 6 marks: at most 300 s and 4 or 5 asks. The first ask comes within 20 s.
- **Every ask earns a mark** or is the trap of the question. No warm-up asks. At most one ask in three is choose-one.
- **Short feedback.** After a right answer: one word and the reason, 6 s at most. After a wrong answer: one nudge of 7 s at most that points to a place on the board.
- **Everything Sir works out is written.** Each part ends with its exam answer in points, with the marks.
- **The paper's own options and letters** when a part is an MCQ. Sir names an option by its words and its letter.
- **Class 12 register.** The student is 17, a few weeks from the board exam. No childish stories; the book's term first, in the book's words.
- **A clean screen:** the figure, the lines being written, one card.

No teacher has reviewed this subject yet. One lesson goes to a subject teacher before more are made (check C12).
