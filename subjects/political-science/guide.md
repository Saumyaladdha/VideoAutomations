# Political Science (CBSE Class 12): guide

**Maps are built (2026-12-17).** `python3 pipeline/tools/map.py` draws an accurate outline map (India with its official boundary, South Asia, the world, a continent or any box) with pins, letters, rivers and shaded countries; each pin is a part that appears when Sir names the place and can be tapped in a `pick` ask. How: `pipeline/rules/figure-guide.md`, section Maps. Use a map whenever the answer names places (sites, regions, countries, blocs), even when the question is not a map question. Limits: countries only (no Indian states), present-day borders, a region can only be a pin or a whole country. Lines below that say maps are "not built" are older than this note.

The paper: 80 marks, 30 questions. A: 12 MCQs of 1 mark. B: 6 of 2 marks. C: 5 of 4 marks. D: 3 of 4 marks (cartoon, passage, map). E: 4 of 6 marks. Words: 2 marks 50 to 60, 4 marks 100 to 120, 6 marks 170 to 180. The teachers' bank holds one chapter (The End of Bipolarity), six questions, 16 marks. Every answer in section 2 is copied from it.

## 1. Who Sir is here

- Sir tells politics as a short story: who did what, why, and what it led to ("Gorbachev sirf reform chahte the, par result kuch aur nikla"). Then he dictates the copy: "number likho, heading likho, colon lagao".
- He says every year in full, uses NCERT's words for the scoring terms and reads the command word first: explain, examine, "any three", "Can it be called".
- He never gives his own opinion on a party, a leader or a present-day event, never adds facts NCERT does not have, and on Partition, the Emergency, Kashmir, Punjab and Ayodhya uses only NCERT's sentences.

## 2. How a full-marks answer looks

The bank prints only the total marks. The split below is CBSE's for the same questions (`data/pyq-bank`): 2 marks = 1 + 1; 6 marks = 2 + 2 + 2 (four points: 1½ each); map = 1 per republic. No scheme marks an opening or closing line. The bank's label "Ans." is not written.

| Type in the bank | Marks | Format | The copy, in order | Marks sit on |
|---|---|---|---|---|
| Time-order MCQ (Q1) | 1 | `mcq` | each event with its year, oldest first; answer line | the answer line |
| Two statements (Q2) | 1 | `assertion-reason` | Statement I: true or false; Statement II; one reason; answer line | the answer line |
| Judgement, "Can … be called …?" (Q3) | 2 | `points` | the verdict sentence; 2 points | each point: 1 |
| Reasons, "any two" (Q4) | 2 | `points` | no opening line; 2 points | each point: 1 |
| Map with clues (Q5) | 4 | not built | serial number, letter, name | each line: 1 |
| Long answer, "Examine any three" (Q6) | 6 | `points` | opening sentence; 3 points; closing sentence | each point: 2 |

Each row below is one board item. A `point` holds a heading of 48 characters and a body of 200; `write wrap` holds 110. A bank point runs to 50 words, so a long one is split: the first sentence in the `point`, the rest as wrapped lines, **the mark on the last line**. The teachers' words are never cut or changed.

**Q1, 1 mark.** The bank's reason line becomes one event a line, with the question's serial number in front (our addition: the order then reads straight into the option).

```
write             (ii) Socialist Revolution in Russia (1917)
write wrap        (i) Gorbachev became General Secretary (1985)
write wrap        (iii) fall of the Berlin Wall (November 1989)
write wrap        (iv) disintegration of the USSR (December 1991)
write green       Answer: (B) (ii), (i), (iii), (iv)   [mark 1]
```

With an `order` ask, a `slots` block (title "Oldest first") replaces the four lines: the student taps the events, shown without years, and Sir adds `1917 → 1985 → November 1989 → December 1991` at `"ok:…"`.

**Q2, 1 mark.** Each verdict line is written after the student judges that statement (`"at": "ans"`). No Link step.

```
write             Statement I: true
write             Statement II: true
write wrap        Gorbachev wanted only to reform the system, but his policies set off demands and expectations
write wrap indent that nobody could control, and the USSR finally disintegrated.
write wrap green  Answer: (A) Both Statement I and Statement II are true.   [mark 1]
```

**Q3, 2 marks.** The first word is the verdict. The phrase in single quotes keeps its quote marks.

```
write wrap        No, Shock Therapy cannot be called the best way of transition, because it brought ruin to the economies
write wrap indent and disaster upon the people of the region.
point 1.          head: Economic collapse:
                  text: The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’.
write wrap        The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989.   [mark 1]
point 2.          head: Social hardship:   [mark 1]
                  text: The old system of social welfare was destroyed, government subsidies were withdrawn and large sections of people were pushed into poverty. A gradual change would have been better.
```

**Q4, 2 marks ("Explain any two reasons").** No verdict line: the first point starts the copy. Each point is a cause and what it led to.

```
point 1.          head: Rise in people’s expectations:
                  text: Once the people began to enjoy freedom under Gorbachev’s reforms, they demanded much more.
write wrap        Some felt that he was too slow, while the members of the Communist Party felt that he was moving too fast.
write wrap        He lost support on all sides.   [mark 1]
point 2.          head: Rise of nationalism:   [mark 1]
                  text: The desire for sovereignty grew in republics such as Russia, the Baltic republics, Ukraine and Georgia. This proved to be the final and most immediate cause of the disintegration of the USSR.
```

**Q5, 4 marks (map; not built).** Four `write` lines, 1 mark each: `(i) D – Tajikistan`, `(ii) B – Ukraine`, `(iii) A – Lithuania`, `(iv) C – Azerbaijan`.

**Q6, 6 marks.** Opening line, three points, closing line: 184 words. Points 2 and 3 say who gains.

```
write wrap        India has maintained good relations with all the post-communist countries,
write wrap indent but its strongest relations are with Russia. The main reasons are:
point 1.          head: Shared vision of a multipolar world:
                  text: Both countries want a world order in which several powers co-exist, security is collective, conflicts are settled through negotiation,
write wrap        every country has an independent foreign policy, and bodies like the UN are strengthened and democratised.   [mark 2]
point 2.          head: Strategic and political cooperation:
                  text: More than 80 bilateral agreements have been signed between India and Russia as part of the Indo-Russian Strategic Agreement of 2001.
write wrap        India benefits on issues like Kashmir, energy supplies, sharing information on international terrorism,
write wrap indent access to Central Asia and balancing its relations with China.   [mark 2]
point 3.          head: Cooperation in defence, energy and science:
                  text: Russia benefits because India is one of the largest markets for its arms, and the Indian military gets most of its hardware from Russia.
write wrap        Russia is important for India’s oil needs and nuclear energy plans,
write wrap indent and it helped India’s space industry by giving the cryogenic rocket when India needed it.   [mark 2]
write wrap        Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative.
```

Not in the bank (follow CBSE's schemes): the 4-mark answer (four points of 1 mark, or two of 2), the passage, the cartoon, Assertion and Reason, "distinguish".

## 3. Screen rules

| Thing | Rule | How it is written |
|---|---|---|
| Years and dates | The full year. Month and year as NCERT: no "th", no comma, no apostrophe in decades | `1985`, `November 1989`, `25 June 1975`, `the 1990s` |
| Numbers | As the book says them, with their hedge. Never sharpened | `More than 80 bilateral agreements` |
| Fractions, symbols | Fractions in words; `auto_fractions` is off, so `9/11` stays as typed. No units or formulas; an arrow only in a chain of years or causes | `two-thirds majority`, `1917 → 1985` |
| Names of people | NCERT spelling, full name at first use | Mikhail Gorbachev, Boris Yeltsin |
| Places and bodies | NCERT spelling. Short names in capitals, no dots. "USSR" or "Soviet Union" before December 1991, "Russia" after | USSR, UN, US, EU, ASEAN, SAARC, NAM; Nagorno-Karabakh, Tajikistan |
| Scoring terms, spelling | NCERT's words; British spelling. Bold only inside a `write` line, once | `**multipolar**`, Shock Therapy, privatisation, defence, ruble |
| Quoted phrases and slogans | Single quote marks, typed in the text | `‘the largest garage sale in history’`, `‘Garibi Hatao’` |
| Heading of a point | `point.head`: 2 to 6 words ending in a colon. Never a sentence | `"head": "Rise of nationalism:"` |
| Numbering | `point.n`: `1.` `2.` `3.` for points; `(i)` to `(iv)` for clues and events; `(A)` to `(D)` for options, as printed | `"n": "1."` |
| Body, verdict, opening, closing | Body: `point.text` (200 characters), the rest as `write` + `wrap` lines. Verdict, opening and closing lines: `write` + `wrap`, no mark | `No, Shock Therapy cannot be called …` |
| Answer line (MCQ, statements) | "Answer:", the letter in brackets, the option's full text. Green, with the mark; `wrap` over 40 characters | `Answer: (B) (ii), (i), (iii), (iv)` |
| Events to arrange; two statements | `question.parts`, one each, label first; the choices in `options`. On the copy an event is followed by its year in brackets | `(iii) fall of the Berlin Wall (November 1989)` |
| Passage | `question.source.text`; parts in `parts`, MCQ parts in `subs`. Words lifted from it go in `point.quote`; the board adds the quote marks | `"quote": "pushed large sections of the people into poverty"` |
| "Distinguish"; match the lists | `table` with `"kind": "compare"`: Basis, then the two things, one row per mark. A match answer is a two-column `table` | `["Basis", "Unipolar World", "Multipolar World"]` |
| Command word on the question card | A marked piece with `underline`; `highlight` for what is asked. Never `circle` | see below |

Marked pieces: `Examine [[n|any three]] reasons … [[when|after the disintegration]] of the Soviet Union.` Never a `given` block. A wrong year or verdict shown on purpose goes in a `copy` or `students` block or a red line, never in the copy.

## 4. Pattern by pattern

Shares are of 2,002 past-year questions (`data/pyq-bank/patterns.json`). Never `slider`, `circuit`, `aim`: nothing here changes by a number. A 1-mark lesson may have two asks.

**direct-fact: 39.4%** (263 at 1 mark, 194 at 2, 215 at 4, 116 at 6). Format `mcq` at 1 mark; `points` above ("mention any two", "support with four examples").
- Student: the deciding fact first (`mcq` or `tiles` on a year), then the option. A time-order MCQ (about 30 questions): an `order` ask on the events before the options are shown.
- Trap: the look-alike option (Slovenia for a Baltic republic; the Berlin Wall before Gorbachev).
- Cut: the story of the chapter.

**definition-or-statement: 31.4%** (207 at 2 marks, 197 at 4, 202 at 6). Format `points`.
- Student: a `sort` of facts under the headings before the points are written; an `mcq` for a heading; an `examine` on a copy with headings but no sentences.
- Trap: points from the neighbouring list (causes for consequences); one long paragraph; a heading with nothing under it.
- Cut: an opening definition; a point beyond "any two".

**conceptual-reasoning: 10.7%** (95 at 2 marks, 56 at 4, 59 at 6). Format `points`. Q4 and Q6 of the bank.
- Student: a `catch` on the word that turns the question ("not", "after the disintegration", "any three"); a `sort` ("India benefits" or "Russia benefits"); an `order` of cause and effect.
- Trap: describing the reforms when the question asks why they failed; a fourth reason.
- Cut: background before the first point.

**opinion-or-evaluation: 4.6%** (33 at 2 marks, 29 at 4, 29 at 6; 35 are competency-based). Format `points`. Q3 of the bank.
- Student: the verdict first (`mcq` with `bet`: Yes or No), then the two headings; `two` students, one who defines Shock Therapy and one who judges it.
- Trap: no verdict; a definition in place of a judgement.
- Cut: the other side of the debate, unless the question says "how far".

**compare-or-differentiate: 4.2%** (26 at 1 mark, 26 at 2, 17 at 4, 15 at 6). Format `table`, kind compare; the time-order and match MCQs filed here are `mcq`.
- Student: a `sort` of statements into the two columns; an `mcq` for one cell.
- Trap: a basis filled on one side only; two paragraphs.
- Cut: definitions before the table.

**misconception-check: 4.0%** (71 of 80 at 1 mark: 37 Assertion and Reason, 12 two statements). Format `assertion-reason`. Q2 of the bank.
- Student: true or false on each statement (`mcq`, the second with `bet`); for Assertion and Reason a third ask: does R explain A?
- Trap: a strong phrase that sounds false ("neither he nor anyone else"); R true but not the reason for A.
- Cut: the Link step for two statements.

**source-analysis: 2.3%** (46, all 4 marks). Format `case`. A passage from NCERT, or a cartoon, with three or four parts.
- Student: a `catch` on the line of the passage that answers a part; one ask per part at most.
- Trap: answering from memory when the passage says it; no part labels.
- Cut: reading the passage aloud in full.

**identify-from-case: 2.1%** (39 of 42 at 4 marks; 14 are maps). Format `case`. A picture, a passage or map clues.
- Student: names the country, leader or event from the clue (`mcq`), then the reason.
- Trap: the clue names another country (Armenia in the Nagorno-Karabakh clue; the answer is Azerbaijan).
- Not yet: maps and cartoons (section 6).

**situation-application: 0.7%** (14). Format `points`: "suggest two measures", "an example from your daily life". Student: a `sort` of examples by what they show. Trap: a slogan with no measure.

**graph-or-data-interpretation: 0.1%** (3). Format `case`: Plan outlays, seats won. Quote the figure read, then what it shows.

**what-if-prediction: 0.1%** (3). Format `points`: one consequence a point. The student predicts first (`mcq` with `bet`).

Not found here: derivations, numericals, standard diagrams, procedures.

## 5. Chapter by chapter

In brackets: past-year questions in `data/pyq-bank`. Chapters 1 to 7 are Contemporary World Politics; 8 to 15 are Politics in India since Independence.

| Chapter | Ideas asked | Usual trap | The board needs | Hook |
|---|---|---|---|---|
| 1. The End of Bipolarity (166) | Soviet system; Gorbachev's reforms; why the USSR broke up; Shock Therapy; India and Russia | Describing where a judgement is asked; the Wall built (1961) for broken (1989) | Time line with a broken axis; points; map (not yet) | Fifteen republics, one December |
| 2. Contemporary Centres of Power (138) | EU's influence; ASEAN's founders, pillars, ‘ASEAN Way’; China's reforms; Japan; South Korea | EU's economic, political and military influence mixed; ASEAN's five founders | `sort` under three headings; compare table | One currency, many countries: is the EU a country? |
| 3. Contemporary South Asia (164) | Democracy in Pakistan, Bangladesh, Nepal; Sri Lanka's conflict; India's neighbours; SAARC | Another country's facts | `sort` by country; time line; map (not yet) | Each neighbour took its own road to democracy |
| 4. International Organisations (135) | UN organs and agencies; veto; Security Council reform; India's claim | An agency named as an organ; criteria for new members | Table (organ, agency); points | One "no" stops the whole Council |
| 5. Security in the Contemporary World (125) | Traditional, non-traditional; human security; new threats; India's strategy | The two lists mixed; narrow and broad human security swapped | Two-box `sort`; compare table | Is a virus a security threat? |
| 6. Environment and Natural Resources (128) | Earth Summit 1992; global commons; ‘common but differentiated responsibilities’; India's stand | North's and South's views swapped | Compare table (North, South) | Who owns Antarctica? |
| 7. Globalisation (136) | Causes; political, economic, cultural consequences; resistance | Only economic effects; a cause given as a consequence | `sort` into three consequences | Blue jeans with a khadi kurta |
| 8. Challenges of Nation-Building (111) | Three challenges; Partition; princely states; reorganisation of States | State and event mismatched (Hyderabad, Manipur, Junagadh) | Points; time line; map (not yet) | 565 princely states, one country |
| 9. Era of One-Party Dominance (128) | First general election; why the Congress dominated; opposition parties | Party and ideology mismatched | Compare table; points | ‘The biggest gamble in history’ |
| 10. Politics of Planned Development (80) | Planning Commission; First and Second Plans; Green Revolution; NITI Aayog | Aims of the two Plans swapped | Compare table; bar graph with printed data | Dams first, or factories first? |
| 11. India's External Relations (140) | Non-alignment; wars of 1962, 1965, 1971; nuclear policy | War years; Tashkent (1966) for Shimla (1972) | Time line; points | Friends with both blocs, member of neither |
| 12. Challenges to and Restoration of the Congress System (133) | 1967 elections; defections; the 1969 split; 1971 | The two Congress factions mixed; slogan and leader | Time line; compare table | ‘Aya Ram, Gaya Ram’ |
| 13. The Crisis of Democratic Order (126) | Background; the Emergency of 1975; lessons; 1977 elections | Causes written as consequences | `sort`: before, during, after | The night the newspapers lost their electricity |
| 14. Regional Aspirations (131) | Jammu and Kashmir; Punjab; the North-East; lessons | Accord and region mismatched; autonomy for secession | `sort` by region; map (not yet) | From rebel leader to Chief Minister |
| 15. Recent Developments in Indian Politics (161) | Mandal; 1991 reforms; coalitions; a new consensus | Alliances and years | Time line; table of coalitions | After 1989, no party won a majority alone for 25 years |

## 6. Figures

Most lessons need no figure. When one helps, it is an SVG computed in Python (`pipeline/rules/figure-guide.md`).

| Figure | How it is made | Limit |
|---|---|---|
| Time line (time-order MCQs, wars, coalitions) | A script places each year on a 400 px axis. Each event is a part (`data-p`), shown as it is placed; `data-pick` makes it tappable | To scale, 1985, 1989 and 1991 fall within about 30 px. Break the axis with a zigzag; stagger the labels; five events at most |
| Cause chain (reform → expectations → nationalism) | No figure: `row` items, or one `write` line with arrows | Four links at most |
| Two sides (India gains, Russia gains; North, South) | No figure: a compare `table`, or a `sort` ask | |
| Bar graph (Plan outlays, seats won) | Computed from the numbers printed in the question; every bar labelled | Never estimate a bar from a picture |
| Outline map with letters (Section D, Q5) | **Not built.** Needs correct borders, lettered pins, tap targets | No map lessons yet |
| Cartoon, photograph, flag, logo | **Cannot be shown.** CBSE's pictures are not in our bank; a cartoon must not be redrawn from memory | Skip these questions |

## 7. Reviewer's list

1. **A year is wrong.** Check each against the bank and NCERT: 1917, 1985, November 1989, December 1991, 1999 and 1989, 2001.
2. **No verdict.** A "Can … be called", "Do you agree", "How far" answer opens with Yes, No or "I agree".
3. **A point with no heading, or a heading that is a sentence.** 2 to 6 words, a colon; the body under it.
4. **The wrong count.** "Any two" means two points, "any three" three.
5. **Marks not as CBSE gives them.** 1 per point at 2 marks, 2 per point at 6 marks with three points; none on opening, verdict or closing lines.
6. **The teachers' sentences reworded or shortened** to fit a block. Split them; never cut them.
7. **An MCQ answered by a letter alone.** A time-order answer carries the full string: (B) (ii), (i), (iii), (iv).
8. **A Link step for two statements**, or none for Assertion and Reason.
9. **The turn of the question missed:** reforms described when "why could they not save" is asked; a definition for "best way?"; pre-1991 facts for "after the disintegration".
10. **"Russia" for the USSR** before December 1991; "UNO"; dots in USSR.
11. **A quoted phrase without quote marks,** or changed: ‘the largest garage sale in history’.
12. **A number sharpened or softened:** "80" for "More than 80"; the bank's "one of the largest markets for its arms" silently swapped for NCERT's "second largest" (report it instead).
13. **An ask that tests memory of wording,** or shows the years before asking for the order.
14. **Sir takes a side** on a party, a leader or a present-day dispute.
15. **A map or cartoon question made into a lesson,** or a source that says more than "teachers' bank".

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

What the Political Science teacher said, and what it means here:
- "Glitch in the 3rd question. The Dashboard is not working properly." The third lesson (India and Russia, 6 marks) had 8 asks, four of them panels: mark each line of a copy, tap the figure, tap words in the question, sort cards. **A lesson keeps at most one panel-style ask**, and only where it earns a mark; its prompt names exactly what to tap. Marking a copy shows a tick and a cross on every line. A long answer is mostly points written in the examiner's format, with asks on the heading and the fact of each point.
