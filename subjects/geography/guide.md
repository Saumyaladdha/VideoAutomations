# Geography (CBSE Class 12): guide

**Maps are built (2026-12-17).** `python3 pipeline/tools/map.py` draws an accurate outline map (India with its official boundary, South Asia, the world, a continent or any box) with pins, letters, rivers and shaded countries; each pin is a part that appears when Sir names the place and can be tapped in a `pick` ask. How: `pipeline/rules/figure-guide.md`, section Maps. Use a map whenever the answer names places (sites, regions, countries, blocs), even when the question is not a map question. Limits: countries only (no Indian states), present-day borders, a region can only be a pin or a whole country. Lines below that say maps are "not built" are older than this note.

The paper: 70 marks, 30 questions: 17 MCQs of 1 mark, 2 source-based of 3, 4 short of 3, 5 long of 5, 2 maps of 5. Only three marks exist: 1, 3 and 5. The teachers' bank holds 17 chapters and 102 questions (chapters 1 to 8 world, 9 to 17 India); almost every one is a small story. Every answer in section 2 is copied from it.

## 1. Who Sir is here

- Sir is a Geography teacher. He tells the case as a two-line story ("Tenzin ki family garmi me bhedein lekar pahaad par jaati hai"), stops at the clue words and asks which textbook idea they show.
- He dictates in NCERT's words: a short heading, one or two textbook sentences, then one sentence about the person or place of the case. He says numbers the Indian way and says "per cent".
- He never teaches the whole chapter, never adds a fact NCERT does not give, never "corrects" a textbook spelling, never points at a map that is not on the board, never ends a point with "etc."

## 2. How a full-marks answer looks

CBSE's marking (`pipeline/research/cbse-commerce-humanities.md`): one point, one mark; "distinguish" answers are a table; 3 marks is 80 to 100 words, 5 marks is 120 to 150. No marks for an introduction or a conclusion. The bank's rule for one point: **heading, then a textbook sentence, then a sentence that ties it to the case.** When the question says "any four", the teachers write five: the fifth is a spare with no mark.

| Type in the bank (how many) | Marks | Format | The copy, in order | Marks sit on |
|---|---|---|---|---|
| MCQ on a story or a list I to IV (33) | 1 | `mcq` | the reason; why the tempting option fails; the answer line | the answer line |
| MCQ with a table or the diagram (10) | 1 | `mcq` | the rule; the cells or the position it picks; the answer line | the answer line |
| Assertion-Reason (10) | 1 | `assertion-reason` | Check A; Check R; Link; the answer line | the answer line |
| Short answer (12) | 3 | `points` (`table` for Ch 10 Q6) | one direct line (the name, or "No, I do not agree with ..."); numbered points | 1 on the naming line + 1 a point, or 1 a point |
| Source-based: table, case or passage (4) | 3 | `case` | 4.1, 4.2, 4.3: one or two sentences each | 1 a sub-part |
| Long: points (14) | 5 | `points` | opening line; five headed points (a sixth spare) | 1 a point; the naming line when the note says so |
| Long: one per case (3) | 5 | `points` | opening line; "Site I - Solar energy" as heading, then the reason | 1 a site |
| Long: two views (3) | 5 | `points` | verdict; sub-heading; points 1 to 3; sub-heading; points 4 and 5 | 3 + 2 |
| Long: compare (5) | 5 | `table` | one line naming both; table Basis · X · Y | 1 a row (or 1 + 4) |
| Map (8) | 5 | not built | "E. Uruguay - area of commercial livestock rearing." | 1 a feature, any five of seven |

Below, each row is one board item. `write wrap` holds up to 110 characters; `indent` continues the line above. The bank prints "Ans." first; on the board the reason comes first, so the answer is not shown before the ask.

**MCQ, 1 mark (Ch 2 Q4).** The sum is one line: words = numbers = answer.

```
write wrap        Actual growth = Births − Deaths + In Migration − Out Migration
write             = 800 − 500 + 100 − 600 = −200
write wrap red    The figure of 300 is only the natural growth (Births − Deaths).
write wrap green  Ans. (A) A decrease of 200 persons   [mark 1]
```

**Assertion-Reason, 1 mark (Ch 13 Q2).** The Check lines restate the question; the Link and the answer line are the bank's words. Each point is written after the student has judged it (`"at": "ans"`).

```
point             head: Check A
                  text: Digboi is a field-based refinery and Barauni is a market-based refinery. A is **true**.
point             head: Check R
                  text: Oil extracted from the wells contains many impurities and cannot be used directly. R is **true**.
point             head: Link
                  text: The Reason tells us why crude oil needs to be refined. It does not explain why one refinery is located near the oil field and the other near the market.
write wrap green  Ans. (B) Both (A) and (R) are true, but (R) is not the correct explanation of (A).   [mark 1]
```

**Short answer, 3 marks (Ch 13 Q3).** The naming line carries its own mark: "(1 mark for the mineral belt + 1 mark for each reason)".

```
write wrap        The most suitable belt is the **North-Eastern Plateau Region**,
write wrap indent which covers Chhotanagpur, Odisha Plateau, West Bengal and parts of Chhattisgarh.   [mark 1]
point 1.          head: Variety of minerals   [mark 1]
                  text: This belt has a variety of minerals, viz. iron ore, coal, manganese, bauxite and mica. Manganese is an important raw material for the smelting of iron ore.
point 2.          head: Iron ore close to coal   [mark 1]
                  text: The iron ore mines occur in close proximity to the coal fields in this region, which adds to their advantage. Most of the iron and steel plants are located around the mines of Jharkhand.
```

**Source-based, 3 marks (Ch 10 Q4).** A sub-answer is the bank's sentence, not a headed point. The label opens the line. The subtraction is the student's ask; the bank writes no working line.

```
write wrap        4.1 The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent).   [mark 1]
write wrap        4.2 No, he is not correct.
write wrap indent The urban population increased slightly from 25,851.9 thousand in 1901
write wrap indent to 25,941.6 thousand in 1911, a growth of 0.35 per cent.   [mark 1]
write wrap        4.3 The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951.
write wrap indent Enlargement of urban centres and emergence of new towns played a significant role in this growth.   [mark 1]
```

**Long answer in points, 5 marks (Ch 4 Q5).** The opening line gives the choice and has no mark here. In "identify + any four" (Ch 4 Q3) the naming line carries 1 and four points 1 each.

```
write wrap        Sunita should take up **market gardening and horticulture**.
point 1.          head: High value crops   [mark 1]
                  text: It specialises in the cultivation of high value crops such as vegetables, fruits and flowers. These will give her a better income than wheat.
point 2. to 5.    Suitable for small farms · Urban market · Good transport links · Intensive use of land   [mark 1 each]
```

**One per case, 5 marks (Ch 13 Q5).** The heading pairs the site with its answer. A point over 200 characters is split: its last sentence becomes a `write wrap` line and takes the mark.

```
write wrap        The most suitable sources of energy for the five sites are:
point 1.          head: Site I - Solar energy
                  text: Sun rays tapped in photovoltaic cells can be converted into energy. Solar thermal technology is cost competitive, environment friendly and easy to construct.
write wrap        Gujarat and Rajasthan in the western part of India have greater potential for it.   [mark 1]
point 2. to 5.    Site II - Wind energy · Site III - Tidal and wave energy · Site IV - Geothermal energy · Site V - Bio-energy
```

**Two views, 5 marks (Ch 17 Q6).** Numbers run 1 to 5 through both sub-headings; marks 3 + 2.

```
write             Both the views are correct.
write             Arguments in support of Sunita:
point 1.          head: Spread of diseases   [mark 1]
                  text: Solid wastes create obnoxious smell and harbour flies and rodents, which act as carriers of diseases like typhoid, diphtheria, diarrhoea, malaria and cholera.
point 2. 3.       Frequent nuisance · Release of toxic gases   [mark 1 each]
write             Arguments in support of Imran:
point 4. 5.       Source of energy · Source of compost   [mark 1 each]
```

**Compare, 5 marks (Ch 11 Q5).** One line names both; then the table, held, one `reveal` a row. Here the marks are 1 + 4; a five-row table (Ch 4 Q4) is 1 a row and the naming line has none.

```
write wrap        Savita practises **dryland farming** and Bimal practises **wetland farming**.   [mark 1]
write wrap        Both are types of rainfed (*barani*) farming.
table compare     id t1, hold; cols: Basis | Dryland farming (Savita) | Wetland farming (Bimal)
  row 0           Rainfall | It is largely confined to regions having annual rainfall less than 75 cm. | Rainfall is in excess of the soil moisture requirement of plants during the rainy season.
  row 1           Crops | Hardy and drought resistant crops are grown, such as *ragi*, *bajra*, *moong*, gram and *guar*. | Water intensive crops are grown, such as rice, jute and sugarcane.
  rows 2, 3       Hazards · Practices followed
reveal t1 [0]     [mark 1], then one reveal a row
```

## 3. Screen rules

| Thing | Rule | How it is written |
|---|---|---|
| Percentages | In words on the copy. `%` stays only in a table heading the question printed | `17.29 per cent`, `33 per cent` |
| Difference of two percentages | Percentage points, never per cent | `6.45 percentage points` |
| Large numbers | Indian commas; a decimal keeps them. Four-digit counts and lengths take a comma; years and "per 1000" do not | `3,75,340`, `25,851.9 thousand`, `9,332 km`, `1901` |
| Units | A space before the unit. Density and rates as the bank writes them | `700 km`, `75 cm`, `600 m`, `1,029 persons per sq km`, `22.2 per 1000`, `Rs. crore` |
| Negative figures | The real minus sign | `−200`, `−0.47 per cent` |
| A sum | One line: words = numbers = answer with unit. No Given block, ever | `Natural increase = 37.2 − 15.0 = 22.2 per 1000` |
| Shares | In words. `auto_fractions` is off; never type `1/3` | `one-third`, `two-fifth`, `more than half` |
| Periods | As printed, with a hyphen | `2021-22`, `1911 - 1921`, `1950s and 1960s` |
| Place names | NCERT's spelling, never "corrected"; two names as the bank brackets them | see the list below |
| Local terms | Italics; the star works only after a space or a bracket, so a term in single quotes stays plain | `*bajra*`, `(*barani*)`, `'aus'`, `'red signal'` |
| The scoring term | NCERT's words, bold once, in the opening line | `**plantation agriculture**` |
| Heading of a point | `point.head`: the keyword only, up to 48 characters, no colon or full stop | `"head": "Arrests salt water intrusion"` |
| Numbering | `point.n` copies the bank and runs on under sub-headings | `"1."`, `"4.1"`, `"(iii)"`, `"A."` |
| Words of a passage | `point.quote`, or inside the sentence, word for word | `"quote": "not even a bicycle can pass"` |
| Answer line | "Ans.", the letter, the option's full text. Green, with the mark | `Ans. (C) 1971 - 1981` |
| Comparison | `table` with `"kind": "compare"`, columns Basis, X, Y; `hold` and one `reveal` per row | `["Basis", "Growth", "Development"]` |
| Data of the question | `question.table`, exactly as printed, at most 5 columns; cells Sir uses are marked pieces | `[[y51\|17.29]]` |
| Case or passage | `question.source` (`text`; the lead-in line as `title`); sub-questions in `parts` or `subs` | |

Names as NCERT and the bank write them: Hugli river (India book), river Hoogli (world book), Paradwip, Visakhapatnam (Vishakhapatnam once, in NCERT's Kolkata paragraph), Deendayal Port (Kandla), Cochin Port, Cochin (Kochi), Mormugao Port, New Mangalore Port, Mangaluru (Mangalore), Shyama Prasad Mookerjee, Kolkata Port, Nhava Sheva, Ballari, Prayagraj, Bengaluru, Odisha, Chhotanagpur, Mumbai High, Naharkatiya, Bharmaur, Ralegan Siddhi, Haryali, Neeru-Meeru, Arvary Pani Sansad, St. Petersburg, Vladivostok, Trans-Siberian, Trans-Canadian, Griffith Taylor, neodeterminism, possibilism, 'Beti Bachao - Beti Padhao'. Spelling is British: urbanisation, fertiliser, labour, harbour, centre, programme.

Limits of the board:
- A `point` holds 200 characters. Split a longer one at a sentence end, as in Ch 13 Q5. Never shorten the teachers' words.
- A compare cell holds about 60 characters; the bank's run to 170. Do not shorten them. Use `"size": "sm"`, reveal one row at a time, and start a new part (`heading`) after every two rows. A stacked layout for long cells is not built yet.
- The spare point of "any four" is the last `point`: no mark, no ask, one sentence from Sir.
- A question table has no title field yet: Sir says the title, and it is the last line of `question.text`, just above the table.

## 4. Pattern by pattern

Shares are of the 1,683 past-year questions (`data/pyq-bank/patterns.json`); the two recall patterns make 64.8%.

| Pattern (share) | Format | What the student does | Usual trap | What to cut |
|---|---|---|---|---|
| `direct-fact` (40.1%; 545 at 1 mark) | `mcq` | `catch` the two clue phrases on the card, then the option; `sort` for a list I to IV | A near twin: co-operative or collective farming, quaternary or quinary | The other three options' full theory |
| `definition-or-statement` (24.7%) | `points` | Gives the heading of two or three points (`mcq`, `tiles`); `order` for a sequence | A heading with no sentence; six points for five marks | An introduction, a conclusion |
| `conceptual-reasoning` (11.8%) | `points` | Decides the opening line; picks the reason that fits the case | A true textbook reason that does not answer this "why" | A second example |
| `misconception-check` (6.2%) | `assertion-reason` | Three calls: A, R, the link (an `mcq` with the bet) | Both true, no link (Ch 6 Q4, Ch 13 Q2) | Reading all four options aloud |
| `compare-or-differentiate` (5.6%) | `table` | Names both; a `sort` puts statements under X or Y; Sir writes the Basis column | Two rows on the same basis; a side left empty | A sixth basis |
| `standard-diagram` (2.9%) | `diagram` | Map items wait for the map block. Transition curve: `pick` a stage | A place named but not located | The whole lesson, until maps are built |
| `opinion-or-evaluation` (2.5%) | `points` | Chooses the verdict; `sort` arguments by speaker; `examine` a one-sided copy | Taking one side when both are right | Sir's own opinion |
| `graph-or-data-interpretation` (2.2%) | `case` | `catch` the cells on the table; does the sum (`tiles`, `estimate`); one ask a sub-part | Reading one column only: towns fell, people rose (Ch 10 Q4) | Rows the parts do not use |
| `source-analysis` (1.8%) | `case` | `catch` the words of the passage that answer each part | Answering from memory in place of the passage | Background on the place |
| `identify-from-case` (1.6%) | `case`; `mcq` at 1 mark | `catch` the clue words, then names the concept | Naming the neighbour concept | Features the case does not show |
| `situation-application` (0.5%; most of the bank) | `points` | Makes the choice (`mcq`, bet); `sort` matches each site or family to its answer; `two` judges a textbook-only answer against one tied to the case | A textbook point with no link to the case | Points the case cannot support |
| `formula-numerical` (bank only: 3) | `mcq` | `estimate` first, then the value on `tiles` | Natural growth (300) for actual growth (−200) | A Given block |
| `what-if-prediction` (sub-parts only) | `points` | Predicts the effect before Sir writes it | Stopping at the first effect | History of the canal |

## 5. Chapter by chapter

| Chapter | Ideas asked | Usual trap | The board needs | A hook that fits |
|---|---|---|---|---|
| 1 Human Geography: Nature and Scope | Determinism, possibilism, neodeterminism; sub-fields | Naturalisation and humanisation swapped | Points; a traffic-light sketch | A resort on a slope: stop or go? |
| 2 The World Population | Push and pull, density factors, growth, transition | Natural for actual growth; a fourth stage | The transition curve; a one-line sum | 800 births, yet the town shrank |
| 3 Human Development | HDI levels, pillars, approaches, growth and development | HPI data mixed with HDI data | The level table; a compare table | The town doubled. Did it develop? |
| 4 Primary Activities | Herding, farming types, co-operative and collective | Intensive for extensive; co-operative for collective | Compare tables; two-farm table | Two families, two ways with animals |
| 5 Secondary Activities | Location factors, classes of industry, high-tech, foot loose | Basic and consumer goods industries | One point a unit | Five factories, five addresses |
| 6 Tertiary and Quaternary Activities | Trade, periodic markets, service levels, tourism, outsourcing | Laundry is tertiary; a tax consultant is quaternary | A match table to examine | Who is the wholesaler here? |
| 7 Transport and Communication | Canals, Rhine and Volga, trans-continental railways, satellites | Ocean vessels reach Cologne, not Basel | Source table; compare table; a route strip | The cheaper ship takes the longer route |
| 8 International Trade | Bases of trade, dumping, WTO, port types | Packet station and port of call mixed | Points; a port sort | Two towns, one ferry, all day |
| 9 Population (India) | Density, growth phases, languages, adolescents and youth | Highest birth rate taken as highest natural increase | Rate table; an age line | Seventeen: adolescent, youth or both? |
| 10 Human Settlements | Rural types, town functions, urbanisation table, Smart Cities | "Fewer towns, so fewer urban people" | The 5-column table; a compare table | Twelve towns vanished in 1911 |
| 11 Land Resources and Agriculture | Land-use classes, common property, crops, problems | Fallow classes by years | A year bar; a compare table; points | One farmer, four idle plots |
| 12 Water Resources | Sector shares, watershed projects, recycling, rainwater harvesting | Domestic 9 above industrial 2 in surface water | A small share table; points | Salty wells and flooded streets |
| 13 Mineral and Energy Resources | Mineral belts, refineries, new energy sources, conservation | R true but not the explanation | One point a site | Five sites, five sources |
| 14 Planning and Sustainable Development | Planning types, hill areas, Indira Gandhi Canal, Bharmaur | Above 600 m and no tribal sub-plan | Two-view points; a four-area table | Grandfather and father, both right |
| 15 Transport and Communication (India) | Railway zones, waterways, Bharatmala, pipelines, satellites | Zone headquarters | A posting table; points | Gas for a factory: truck or pipe? |
| 16 International Trade (India) | Balance of trade, changing imports, major ports | Largest gap 2021-22; exports fell in 2016-17 | Trade table in Rs. crore; a compare table | Exports tripled; the gap grew |
| 17 Selected Issues and Problems | Pollution, urban waste, slums, wastelands | Wastelands by human action alone | A river strip; passage; two views | Waste: danger or resource? |

## 6. Figures

Geography is not in `ncert.py`. Every figure is an SVG computed by a Python script in the lesson folder (`rules/figure-guide.md`).

| Figure | How it is made | Check |
|---|---|---|
| Demographic transition curve (Ch 2, Ch 9) | Two curves over t from 0 to 1. Birth rate: 15.5 + 19.5 ÷ (1 + e^(18(t − 0.57))); death rate: 15 + 20 ÷ (1 + e^(17(t − 0.32))); a ripple of ± 0.7 where t is below 0.15 or above 0.85. The axis shows only 35 and 15. Birth rate solid, death rate dashed. Stage bands and stage names are separate parts, shown after the ask. Positions are dotted columns with `data-pick` | The script prints both rates at each position. For the bank's P, Q, R, S (t = 0.10, 0.33, 0.66, 0.94): 35.0 and 34.5; 34.7 and 24.2; 18.7 and 15.1; 15.5 and 15.0 |
| Graph from a table (urbanisation, trade, birth and death rates) | Line or bars computed from the question's own figures; the scale is written on the axis | Every plotted value equals the table |
| Scale line: ages 10-19 and 15-29, fallow by years, height 600 m | A number line with coloured bands; the item is a `data-pick` marker | Band ends equal the rule |
| Concept sketch: traffic light, clustered and dispersed houses, fenced ranch parcels, a rooftop tank | Simple shapes placed by the script, one part a named idea | Nothing on it gives the answer away |
| Order strip: town, fields, pilgrim centre, village on a river; Liverpool, Suez, Colombo | Boxes on a line in the right order. It shows order only, and Sir says so | The order matches the case |

Not built yet:
- **Maps.** Outline maps of India and the world with pins are not built. 8 of the bank's 102 questions and 245 of the 1,683 past-year questions wait for them. Never draw a coastline or a boundary by hand: a wrong outline of India is worse than no map.
- Flow maps, shaded maps, relief and any figure that needs true positions cannot be drawn well. NCERT's own figures and photographs cannot be fetched: redraw the idea, not the picture.

## 7. Reviewer's list

1. A map question was made into a lesson, or Sir points at a place with no figure.
2. A point is a heading alone, or has no sentence about the case.
3. The marks do not follow the bank's note: 1 + 2, 1 + 4, 3 + 2, or 1 a row. A point carries ½.
4. "Any four" is shown as exactly four, or the spare fifth carries a mark or an ask.
5. A comparison is in paragraphs, has no Basis column, repeats a basis, or its cells were shortened.
6. `%` on the copy, "per cent" for a difference of percentages, or "percent" as one word.
7. A figure differs from the question's table by a digit, lost its commas or its unit, or 25,851.9 thousand is read as 25,851.
8. A name is "corrected": Hooghly, Paradip, Bellary, Kandla alone. Or one name is spelt two ways in one lesson.
9. A fact is not NCERT's: a fourth stage of transition, census figures newer than the textbook's.
10. An MCQ or Assertion-Reason answer line has the letter without the full text, or the tempting option is not answered.
11. A source-based answer is written from memory, not from the passage or the cells. A sub-part label is missing.
12. A two-view answer takes one side, or its numbering restarts under the second sub-heading.
13. The curve of a diagram is wrong: the death rate falls after the birth rate, or the stage names show before the ask.
14. An ask tests recall of a figure (9,332 km) or asks an opinion, or Sir reads a table aloud cell by cell.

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
