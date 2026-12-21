# Analysis: c12-hist-colonialism-countryside-01

History, Class 12 · Chapter 9, Colonialism and the Countryside · 4 marks (1 + 1 + 2) · teachers' bank Q5, source-based, "Deeds of hire"

**Status: clear to plan.** The question is not ambiguous and is inside the syllabus. The teachers' model answer has **no error**: the sum, every phrase lifted from the source and both outside facts were checked (part 9). The copy below is the teachers' answer, word for word, in their order. `question.json` equals the bank's page (`data/sme-cbq/pages/history/p036.png`) in the source, the three parts and the five answer lines.

Four notes (none is an error, nothing is changed):

1. **The bank cut two sentences out of NCERT's source box, and the answer leans on both.** The source is NCERT's Source 9, "Deeds of hire" (Themes in Indian History Part III, Theme Nine, page 253, Reprint 2026-27). The bank's first "..." stands for "He now had to pay for the animals which had originally belonged to him." Its second "..." stands for "In cases of conflict, these deeds could be enforced through the court." So in this question:
   - the answer to (5.1) ("the same carts and bullocks that the peasant had once owned") is no longer printed in the passage. The student has to work it out from the deed's own words, "I have sold to you ... my two carriages" and "the very same";
   - the last clause of (5.3) (II), "such deeds could be enforced through the court", is a fact of the chapter, not of the passage. Sir must never say that the passage says it.
2. **The third "..." and the last line.** NCERT's linking sentence ends "in November 1873, from the records of the Deccan Riots Commission:". The bank cut these words and printed them as the italic last line, "From the records of the Deccan Riots Commission". The fourth "..." (after "four bullocks") is NCERT's own cut. All four stay on the card, with the bracket in "(this)".
3. **"carts" in the answer, "carriages" in the deed.** The answer to (5.1) says "carts and bullocks"; the deed says "carriages". Both words are in the box (the narration says "carts"). The answer keeps the bank's "carts"; a quote from the deed keeps "carriages".
4. **Marks.** The bank prints (1), (1), (2). Part (5.2) asks two things for its one mark, so its two sentences are one block with one mark. Part (5.3) has two points, (I) and (II); 1 + 1 is **our sample split** (guide section 2) and the screen says so once.

## 1. Pattern and format

- **Pattern: `source-analysis`** (group: Interpretation). A printed passage with three sub-parts, 1 + 1 + 2: the paper's source-based section. `question.json` marks it so. Inside it, (5.1) is a reading of one quoted phrase, (5.2) is the bank's only sum plus a reason taken from the passage, and (5.3) is a "how could this be used" part that needs the chapter as well as the passage.
- **Format: `case`** (guide section 2, row "Source-based"; section 4, row `source-analysis`). The copy is, for each part, its label and then its point or points. No `given` block (profile: `case.given = never`). The source sits in `question.source` (`title`, `text`, `from`), the three parts in `question.parts`.
- **Why it is competency-based.** The concept is how debt and the new written deeds tied the ryot to the moneylender: the deed was "legally enforceable" and its clauses were the moneylender's. The situation is one peasant's own deed of November 1873, in the first person. The student is not asked what the chapter says. The student must read three phrases of a legal paper as evidence: what "the very same" reveals, what "Rupees four a month" adds up to, and what a clause about receipts would do in the hands of a moneylender who, the chapter says, refused to give receipts. Part (5.3) cannot be answered from memory alone or from the passage alone.
- **Length:** 4 marks, so 200 to 320 s on the main path and 3 to 4 asks (`formats.md`; the History profile changes only the 1-mark row). The guide's rule for this type: one ask a part.

## 2. Answer

- **(5.1)** They reveal how helpless debt had made the peasant, who now had to pay hire for the same carts and bullocks that the peasant had once owned.
- **(5.2)** The peasant would pay Rs 48 in a year. Refusing was not possible, because the peasant could not continue to cultivate the land without animals.
- **(5.3)** (I) The peasant had agreed not to claim that the hire was paid if there was no receipt, so even a real payment could be denied. (II) Ryots complained that moneylenders refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court.

## 3. The copy, line by line

Each sentence of the bank becomes a `point`: `head` and `text` read together give the bank's sentence, word for word (checked in part 9).

| # | Block | `n` | `head` | `text` | Mark |
|---|---|---|---|---|---|
| 1 | `point` | (5.1) | They reveal how helpless debt had made the peasant, | who now had to pay hire for the same carts and bullocks that the peasant had once owned. | **1** |
| 2 | `write` small (rough work) | | `4 × 12 = 48` | | none |
| 3 | `point` | (5.2) | The peasant would pay Rs 48 in a year. | Refusing was not possible, because the peasant could not continue to cultivate the land without animals. | **1** |
| 4 | `heading` (optional signpost) | | (5.3) From the source, then from the chapter | | none |
| 5 | `point` | (5.3) (I) | The peasant had agreed not to claim | that the hire was paid if there was no receipt, so even a real payment could be denied. | **1** (sample split) |
| 6 | `point` | (II) | Ryots complained that moneylenders | refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court. | **1** (sample split) |

Marks: 1 + 1 + (1 + 1) = 4, the question's marks.

Notes for the planner and the writer:

- **Heads.** Row 1 is split at its first comma: 51 characters, over the usual 48 but inside the limit of 56, and it holds the scoring word "helpless". Row 3's head is the bank's whole first sentence (38 characters). Rows 5 and 6 have no early comma (the first sentence of row 6 is 60 characters), so they are split just before the verb phrase, as the guide's sample does ("Al-Biruni's account" / "was deeply influenced ..."): 35 and 34 characters. Texts are 88, 104, 87 and 123 characters, inside 200.
- **Row 3 is one block.** Part (5.2) carries one mark for the sum and the reason together. The bank does not split it and neither does the copy. The mark's tick should come after the second sentence is on the board, not after "Rs 48".
- **Row 2** is the guide's rough line for the one sum of the bank (section 3, "Rough work"). It is small, carries no mark and comes just before row 3. The copy line itself says "Rs 48 in a year".
- **Money and numbers.** "Rs 48" on the copy (a space, no dot, no ₹). "Rupees four a month" stays in words wherever the deed is quoted: it is the source's own wording. Never "Rs 4 per month" on screen as if the source said it.
- **`quote` (optional, one at most).** The guide allows a `quote` for a clue the student has just found when the bank's sentence paraphrases it. Two rows qualify: row 3 (the passage says "without animals he could not continue to cultivate") and row 5 (the deed says "In the absence of a receipt I shall not contend that the hire had been paid"). Row 5 gains more: by then the source card has scrolled away, and "contend" is the hard word. Each must be copied exactly as above; `quote` adds its own marks.
- **The answer is 103 words** in four blocks. It is long for a phone. The heading in row 4 gives (5.3) its own screen; it is a signpost, and it also names the trap of that part.
- **Word limits.** The bank's answers are 27, 25 and 51 words for 1, 1 and 2 marks. Nothing is added to them: no date, no Limitation Law, no cotton boom.
- **Voice.** "chaar rupaye mahina", "adtalis rupaye saal ke". November 1873 is said only when Sir reads the linking line of the source. The years 1859 and 1875 are not in this question and are not said.

## 4. Concepts

1. **Debt took away the peasant's means of work, and need brought the peasant back to the moneylender.** This is the narration of the source itself: unable to repay, the peasant gave over "land, carts, and animals"; "But without animals he could not continue to cultivate. So he took land on rent and animals on hire." Parts (5.1) and (5.2) rest on this alone.
2. **The written deed was a tool in the moneylender's hands.** NCERT, section 3.6, page 254: in the petitions that the Deccan Riots Commission collected, ryots described how moneylenders "refused to give receipts when loans were repaid, entered fictitious figures in bonds, acquired the peasants' harvest at low prices, and ultimately took over peasants' property". "Deeds and bonds appeared as symbols of the new oppressive system"; a deed counted because it was "legally enforceable". NCERT's own source box adds: "In cases of conflict, these deeds could be enforced through the court." Source 8, "A ryot petitions" (page 252), has the same complaint in a ryot's words: "They also refuse to pass us any receipts for the produce so removed by them." Part (5.3) rests on this.

What the student must already know: a ryot is a peasant; a receipt is the written proof of a payment; hire is money paid to use something that belongs to another; twelve months make a year.

Cut (true, in the chapter, not asked): the cotton boom and the American Civil War, the revenue demand in the Bombay Deccan, the Limitation Law of 1859, the revolt at Supa in 1875, the report of 1878, the Permanent Settlement.

## 5. The trap

There is one in each part. The one that costs the most is in (5.3).

- **(5.3): “Answer with the help of the complaints that ryots made against moneylenders.”** These words send the student out of the passage. No complaint of the ryots is printed in the box: the words "refused to give receipts" and "enforced through the court" are not in it (checked in part 9). A student who only explains the clause "In the absence of a receipt I shall not contend that the hire had been paid" has written point (I) twice and earns 1 of 2. The guide names this trap for the whole type: "staying inside the passage in the 2-mark part".
- **(5.2): “How much hire would the peasant pay in one year under this deed ? Why could the peasant not simply refuse to take the animals on hire ?”** Two questions, one mark. The sum is hidden twice: the deed gives the rate in words, "Rupees four a month", and the question asks for "one year". A student writes "Rs 48" and stops, or gives a reason from outside ("the moneylender forced him") when the passage has it in its third sentence: "without animals he could not continue to cultivate".
- **(5.1): “the very same two carriages and four bullocks”.** The words that carry the answer are "the very same", not the count. The question asks for "the condition of the peasant", so a list of the property (two carriages, four bullocks) earns nothing. The link is one line above in the deed: "I have sold to you ... my two carriages". Sold, then hired back: the same things, now another's.

## 6. Real mistakes

Each is a wrong answer a student writes, with what it produces. They are the wrong options.

| # | Part | The mistake | What the student writes | Result |
|---|---|---|---|---|
| 1 | (5.2) | copies the rate as the answer; does not see "a month" against "one year" | "The peasant would pay Rs 4." | wrong amount |
| 2 | (5.2) | multiplies by the things hired: four bullocks, or two carriages, or all six | "Rs 192 in a year" (4 × 12 × 4), "Rs 96" (4 × 12 × 2), "Rs 288" (4 × 12 × 6) | wrong amount. "the hire thereof at Rupees four a month" is one hire for the whole lot |
| 3 | (5.2) | answers the first question only, or gives a reason that is not in the passage | "Rs 48." and nothing more; or "because the moneylender forced the peasant" / "because the deed was signed" | the reason is missing or is not from the source: the mark is not secure |
| 4 | (5.1) | describes the property, not the condition | "They reveal that the peasant had two carriages and four bullocks" or "that the peasant was rich enough to own carriages" | 0: the phrase is repeated, "the very same" is not read |
| 5 | (5.3) | stays inside the passage | point (I) in two different wordings; no complaint of the ryots | 1 of 2 |
| 6 | (5.3) | brings a true complaint that is not about receipts | "moneylenders forced the ryot to sign a new bond every three years"; "the interest was more than the principal"; "they acquired the harvest at low prices" | a fact of the chapter, but it does not answer "the condition about receipts": point (II) is lost |
| 7 | (5.3) | reads the clause as a protection: "obtain a receipt in your own handwriting" sounds like the peasant's right | "The moneylender had to give a receipt, so the peasant was safe" | 0 for (I): the last sentence of the deed puts the whole burden on the peasant, and the receipt is in the moneylender's handwriting |

A smaller one, for a wrong option only: "Rs 8" (4 × 2, November and December 1873), from reading "one year" as the calendar year of the deed.

## 7. Where marks are won or lost

Lines that deserve a student ask, in order of what they are worth. The guide allows one ask a part; `formats.md` allows 3 to 4 at 4 marks.

1. **(5.3) (II), the outside fact: must be an ask.** It is the trap of the question and the second mark of the 2-mark part. The guide's kind for it is `mcq` (a bet fits): "Which complaint of the ryots fits this condition ?" Right: moneylenders refused to give receipts. Wrong options are mistake 6, all real complaints from NCERT page 254, so each nudge can say "true, but is it about receipts ?" Before the ask, Sir must make the student see that the passage has no complaint in it. A `sort` ("In the source box" / "Only in the chapter") on the four ideas of (5.3) does the same job as a signature interaction: the clause about receipts and "in your own handwriting" go in the first box; "moneylenders refused to give receipts" and "deeds could be enforced through the court" go in the second. Use one of the two, not both.
2. **(5.2), the sum: the final value is the student's** (`exam-first.md`). Either a `catch` on the source for the words that give the rate ("Rupees four a month"; the wrong taps are other phrases of the deed, such as "my two carriages having iron axles" and "the very same two carriages and four bullocks"), after which Sir writes `4 × 12 = 48`; or an `mcq` on the amount with Rs 4, Rs 192 and Rs 96 as the wrong options (mistakes 1 and 2). The `catch` suits the question's own difficulty: the figure is written in words inside a long passage.
3. **(5.2), the reason.** A `catch` in the first paragraph of the source: "without animals he could not continue to cultivate". Wrong taps: "He had to sign a deed of hire", "these animals and carts did not belong to him", "on account of the debt due to you". If the planner keeps one ask for (5.2), choose between 2 and 3 by variety: the other one is written by Sir with the phrase underlined.
4. **(5.1).** The phrase "the very same two carriages and four bullocks" is already quoted in the part, so it must not be the thing to find. The decision is whose carriages they were before. A `catch` for the words that show it ("I have sold to you" or "my two carriages having iron axles"), or an `mcq` on what "the very same" reveals with mistake 4 as the wrong options.
5. **(5.3) (I), the meaning of the clause** (mistake 7): whom does "In the absence of a receipt I shall not contend ..." protect ? Worth an ask only if (5.3) is given two; otherwise Sir explains "contend" and writes the point.

Never ask: the date of the deed, the meaning of "appurtenances", the name of the commission, the year of the riots or of the Limitation Law (not in the question), or any phrase the part itself already prints.

An `examine` also fits this question (a student's copy of (5.3) that stays inside the passage: mistake 5), as does a `two` (one student answers (5.2) with "Rs 4" and an outside reason, the other with Rs 48 and the passage's reason).

## 8. Figures and tables

**No figure and no table.** `figure_needs` and `answer_tables` are empty. Nothing is drawn: no peasant, no cart, no bullock, no timeline (the one date, November 1873, teaches nothing by its position).

**The source box** is the only thing shown besides the copy. It is `question.source`:
- `title`: "Deeds of hire"
- `text`: the 174 words of `question.json`, in three paragraphs joined by `\n` (the narration; the linking line; the deed in the first person), with all four "..." and the bracket "(this)". Hyphens with spaces in "possessions - land, carts, and animals - to", as the bank prints (NCERT has dashes).
- `from`: "From the records of the Deccan Riots Commission" (the italic last line).

Clue phrases to wrap as `[[key|words]]` in `source.text` (each is word for word in the source; checked in part 9):

| Key | Words | Used for |
|---|---|---|
| `need` | without animals he could not continue to cultivate | the reason of (5.2) |
| `notown` | these animals and carts did not belong to him | a wrong tap; Sir's reading |
| `sign` | He had to sign a deed of hire | a wrong tap for the reason of (5.2) |
| `debt` | on account of the debt due to you | a wrong tap; why the sale was made |
| `sold` | I have sold to you | (5.1): sold first |
| `my` | my two carriages having iron axles | (5.1): once the peasant's own |
| `same` | the very same two carriages and four bullocks | (5.1): the phrase the part quotes; `highlight` |
| `rate` | Rupees four a month | the sum of (5.2) |
| `hand` | obtain a receipt in your own handwriting | (5.3): the receipt is the moneylender's to write |
| `rcpt` | In the absence of a receipt I shall not contend that the hire had been paid | (5.3) (I) |

Marks are `underline` for clues and `highlight` for the words that say what is asked; never `circle` (these phrases wrap).

What must NOT be visible, or said, before which ask:
- "48", "Rs 48" and `4 × 12 = 48`: not before the ask on the sum of (5.2). Sir does not say "adtalis" earlier, and the hook must not say it.
- "once owned" / "his own bullocks": not before the ask on (5.1). The guide's hook for this chapter ("Rs four a month for his own bullocks") gives away both (5.1) and the rate; if the planner uses it, the asks on those two lines must move to another decision.
- "refused to give receipts" and "enforced through the court": not on the board and not in Sir's words before the ask on (5.3) (II).
- The underline on `need`: not before the ask on the reason of (5.2), if that is the ask chosen.
- Each `point` is written only after its own ask is answered.

Screen cautions for the planner (the question was picked because it is hard to show):
- The card is taller than a 360 × 640 board. It starts at its top and each `mark` moves the view to the phrase. A clue must be marked while the card is in view, before the copy line that uses it is written (reviewer's list, item 14).
- `{"type": "question", "only": k}` shows one sub-question only for `subs` (`pipeline/player/runtime.js`, `qHTML`); History writes its parts in `question.parts`. A later `question` item therefore brings back the whole card, source included. Plan the `catch` asks with that in mind, and let the screen-reviewer see the card at 360 pixels early.
- When the card has scrolled away, the clue's words come back in the copy through the bank's own sentence, or through one `quote`.

## 9. Checks

**Sources.**
- The bank: `data/sme-cbq/pages/history/p036.png` (read as an image) and `data/sme-cbq/pages/history/text.txt`, lines 1259 to 1290; the same text in `data/sme-cbq/raw/history.md`.
- NCERT: Themes in Indian History Part III, Theme Nine "Colonialism and the Countryside", the official PDF `https://ncert.nic.in/textbook/pdf/lehs301.pdf` (Reprint 2026-27), text taken out with PyMuPDF. `pipeline/tools/ncert.py` has no History book. Source 9 "Deeds of hire" is on page 253, section 3.6 "The experience of injustice" on pages 252 to 254, Source 8 "A ryot petitions" on page 252.
- A past-year paper in `data/pyq-bank/text/history-ch09.txt` (Q. 102) prints the same source in full, with both sentences that the bank cut.

| What was checked | Against | Result |
|---|---|---|
| Rs 48 in a year | Python: 4 × 12 | 48 |
| "Rupees four a month" is one hire for the whole lot | the deed: "I shall pay every month the hire thereof at Rupees four a month" | so no multiplying by carriages or bullocks |
| The bank's source, in the five pieces between its "..." | NCERT page 253 | each piece is word for word in NCERT |
| The two cut sentences | NCERT page 253 | in NCERT, not in the bank's box |
| "who now had to pay hire for the same carts and bullocks that the peasant had once owned" | the deed: "I have sold to you ... my two carriages ... and four bullocks ... I have taken from you on hire ... the very same"; NCERT's cut sentence: "He now had to pay for the animals which had originally belonged to him." | correct |
| "could not continue to cultivate the land without animals" | the source: "But without animals he could not continue to cultivate." | correct, from the passage |
| "had agreed not to claim that the hire was paid if there was no receipt" | the deed: "In the absence of a receipt I shall not contend that the hire had been paid." | correct reading |
| "Ryots complained that moneylenders refused to give receipts." | NCERT page 254: "In petitions that the Deccan Riots Commission collected, ryots described ... how moneylenders ... refused to give receipts when loans were repaid"; Source 8: "They also refuse to pass us any receipts" | correct, from the chapter |
| "such deeds could be enforced through the court" | NCERT page 253: "In cases of conflict, these deeds could be enforced through the court." | correct, from the chapter |
| "The peasant could thus be asked to pay again" | an inference from the two facts above; the bank writes "could" | a careful word: keep "could" |
| The wrong options of mistake 6 | NCERT pages 253 and 254: "forcing the ryot to sign a new bond every three years"; "charged over Rs 2,000 as interest on a loan of Rs 100"; "acquired the peasants' harvest at low prices" | all three are real complaints, and none is about receipts |
| November 1873 | NCERT: "a deed that a peasant signed in November 1873" | correct |
| Chapter number 9 | NCERT: "THEME NINE" | correct |
| `head` + `text` of every point | `question.json` → `model_answer` | equal, word for word |
| Marks | 1 + 1 + (1 + 1) | 4 |

**Code** (run from the project root; the argument is the text of the NCERT PDF):

```python
import json, re, sys
q = json.load(open("lessons/history/c12-hist-colonialism-countryside-01/question.json"))
src = q["question"]["source"]["text"]
ncert = open(sys.argv[1]).read()

def norm(s):
    s = s.replace("–", "-").replace("—", "-").replace("…", "...")
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()

N = norm(ncert)

# 1. the sum
rate, months = 4, 12
print("1. hire in one year =", rate, "x", months, "=", rate * months, "-> Rs", rate * months)
for name, val in [("monthly rate read as the year's hire", 4),
                  ("4 x 12 x 2 carriages", 4 * 12 * 2),
                  ("4 x 12 x 4 bullocks", 4 * 12 * 4),
                  ("4 x 12 x 6 (2 carriages + 4 bullocks)", 4 * 12 * 6),
                  ("November and December 1873 only, 4 x 2", 4 * 2)]:
    print("   wrong:", name, "= Rs", val)

# 2. the source of the bank against NCERT, piece by piece (pieces are what lies between the bank's '...')
pieces = [norm(p) for p in re.split(r"\.\.\.", src.replace("\n", " ")) if p.strip()]
print("2. source: words =", len(src.replace("\n", " ").split()), "| '...' cuts =", src.count("..."), "| paragraphs =", len(src.split("\n")))
for i, p in enumerate(pieces):
    print("   piece", i + 1, "in NCERT word for word:", p in N, "|", p[:46] + " ... " + p[-30:])

# 3. what the bank cut, and NCERT's own cut
cut = ["He now had to pay for the animals which had originally belonged to him.",
       "In cases of conflict, these deeds could be enforced through the court.",
       ", from the records of the Deccan Riots Commission:"]
for c in cut:
    print("3. cut sentence in NCERT:", norm(c) in N, "| in the bank's source:", norm(c) in norm(src), "|", c)
print("   NCERT's own cut after 'four bullocks':", "four bullocks ... I have taken" in N)

# 4. phrases the questions and answers lift from the source
for ph in ["the very same two carriages and four bullocks", "Rupees four a month",
           "In the absence of a receipt I shall not contend that the hire had been paid",
           "without animals he could not continue to cultivate", "my two carriages having iron axles",
           "I have sold to you", "obtain a receipt in your own handwriting", "November 1873",
           "these animals and carts did not belong to him"]:
    print("4. in source:", ph in src, "| in NCERT:", norm(ph) in N, "|", ph)

# 5. outside facts of (5.3) against NCERT's running text
for ph in ["they refused to give receipts when loans were repaid",
           "They also refuse to pass us any receipts for the produce so removed by them",
           "In cases of conflict, these deeds could be enforced through the court",
           "In petitions that the Deccan Riots Commission collected, ryots described",
           "forcing the ryot to sign a new bond every three years",
           "charged over Rs 2,000 as interest on a loan of Rs 100",
           "acquired the peasants' harvest at low prices",
           "entered fictitious figures in bonds",
           "In 1859 the British passed a Limitation Law",
           "ryots complained of the injustice of such exactions"]:
    print("5. NCERT has:", norm(ph) in N, "|", ph)
for ph in ["refused to give receipts", "enforced through the court", "Limitation", "three years", "interest"]:
    print("   in the bank's source box:", ph in src, "|", ph)

# 6. model answer against the bank's text file
bank = norm(open("data/sme-cbq/pages/history/text.txt").read().replace("​", ""))
for m in q["model_answer"]:
    line = re.sub(r"^\(5\.\d\)\s*", "", m["line"])
    line = re.sub(r"^\((I|II)\)\s*", "", line)
    print("6. bank has the line:", norm(line) in bank, "| mark:", m.get("mark", "-"), "|", line[:60])
marks = [1, 1, 1, 1]
print("   marks 1 + 1 + (1 + 1) =", sum(marks), "| question marks =", q["marks"])

# 7. the copy: head + text gives the bank's sentence; head lengths
copy = [("(5.1)", "They reveal how helpless debt had made the peasant,",
         "who now had to pay hire for the same carts and bullocks that the peasant had once owned.",
         q["model_answer"][0]["line"][6:]),
        ("(5.2)", "The peasant would pay Rs 48 in a year.",
         "Refusing was not possible, because the peasant could not continue to cultivate the land without animals.",
         q["model_answer"][1]["line"][6:] + " " + q["model_answer"][2]["line"]),
        ("(5.3) (I)", "The peasant had agreed not to claim",
         "that the hire was paid if there was no receipt, so even a real payment could be denied.",
         q["model_answer"][3]["line"][10:]),
        ("(II)", "Ryots complained that moneylenders",
         "refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court.",
         q["model_answer"][4]["line"][5:])]
total = 0
for n, head, text, want in copy:
    joined = head + " " + text
    total += len(joined.split())
    print("7.", n, "| head", len(head), "chars | text", len(text), "chars | words", len(joined.split()), "| equals the bank's answer:", joined == want)
print("   words in the whole answer:", total)
print("   rough line:", "4 × 12 = 48", "| chars:", len("4 × 12 = 48"))
```

**Run and output:**

```
$ python3 c9_checks.py <text of lehs301.pdf>
1. hire in one year = 4 x 12 = 48 -> Rs 48
   wrong: monthly rate read as the year's hire = Rs 4
   wrong: 4 x 12 x 2 carriages = Rs 96
   wrong: 4 x 12 x 4 bullocks = Rs 192
   wrong: 4 x 12 x 6 (2 carriages + 4 bullocks) = Rs 288
   wrong: November and December 1873 only, 4 x 2 = Rs 8
2. source: words = 174 | '...' cuts = 4 | paragraphs = 3
   piece 1 in NCERT word for word: True | When debts mounted the peasant was unable to p ... d on rent and animals on hire.
   piece 2 in NCERT word for word: True | He had to sign a deed of hire stating very cle ... d carts did not belong to him.
   piece 3 in NCERT word for word: True | The following is the text of a deed that a pea ... easant signed in November 1873
   piece 4 in NCERT word for word: True | I have sold to you, on account of the debt due ... ppurtenances and four bullocks
   piece 5 in NCERT word for word: True | I have taken from you on hire under (this) dee ... d that the hire had been paid.
3. cut sentence in NCERT: True | in the bank's source: False | He now had to pay for the animals which had originally belonged to him.
3. cut sentence in NCERT: True | in the bank's source: False | In cases of conflict, these deeds could be enforced through the court.
3. cut sentence in NCERT: True | in the bank's source: False | , from the records of the Deccan Riots Commission:
   NCERT's own cut after 'four bullocks': True
4. in source: True | in NCERT: True | the very same two carriages and four bullocks
4. in source: True | in NCERT: True | Rupees four a month
4. in source: True | in NCERT: True | In the absence of a receipt I shall not contend that the hire had been paid
4. in source: True | in NCERT: True | without animals he could not continue to cultivate
4. in source: True | in NCERT: True | my two carriages having iron axles
4. in source: True | in NCERT: True | I have sold to you
4. in source: True | in NCERT: True | obtain a receipt in your own handwriting
4. in source: True | in NCERT: True | November 1873
4. in source: True | in NCERT: True | these animals and carts did not belong to him
5. NCERT has: True | they refused to give receipts when loans were repaid
5. NCERT has: True | They also refuse to pass us any receipts for the produce so removed by them
5. NCERT has: True | In cases of conflict, these deeds could be enforced through the court
5. NCERT has: True | In petitions that the Deccan Riots Commission collected, ryots described
5. NCERT has: True | forcing the ryot to sign a new bond every three years
5. NCERT has: True | charged over Rs 2,000 as interest on a loan of Rs 100
5. NCERT has: True | acquired the peasants' harvest at low prices
5. NCERT has: True | entered fictitious figures in bonds
5. NCERT has: True | In 1859 the British passed a Limitation Law
5. NCERT has: True | ryots complained of the injustice of such exactions
   in the bank's source box: False | refused to give receipts
   in the bank's source box: False | enforced through the court
   in the bank's source box: False | Limitation
   in the bank's source box: False | three years
   in the bank's source box: False | interest
6. bank has the line: True | mark: 1 | They reveal how helpless debt had made the peasant, who now 
6. bank has the line: True | mark: - | The peasant would pay Rs 48 in a year.
6. bank has the line: True | mark: 1 | Refusing was not possible, because the peasant could not con
6. bank has the line: True | mark: - | The peasant had agreed not to claim that the hire was paid i
6. bank has the line: True | mark: 2 | Ryots complained that moneylenders refused to give receipts.
   marks 1 + 1 + (1 + 1) = 4 | question marks = 4
7. (5.1) | head 51 chars | text 88 chars | words 27 | equals the bank's answer: True
7. (5.2) | head 38 chars | text 104 chars | words 25 | equals the bank's answer: True
7. (5.3) (I) | head 35 chars | text 87 chars | words 25 | equals the bank's answer: True
7. (II) | head 34 chars | text 123 chars | words 26 | equals the bank's answer: True
   words in the whole answer: 103
   rough line: 4 × 12 = 48 | chars: 11
```

## 10. Words a student may not know

| Word | Meaning | Use in this question |
|---|---|---|
| deed | a signed legal paper that records an agreement | the peasant signed one in November 1873; it could be enforced through the court |
| hire | money paid to use a thing that belongs to someone else | the peasant pays hire for carriages and bullocks that were once the peasant's own |
| deed of hire | the paper by which things are taken on hire | it states "very clearly" that the animals and carts did not belong to the peasant |
| ryot | a peasant; the way the term raiyat was spelt in British records (NCERT) | part (5.3): "the complaints that ryots made" |
| moneylender | a person who lends money and takes interest on it | the "you" of the deed; holds the carriages, the bullocks and the receipts |
| possessions | the things a person owns | "land, carts, and animals", all given over for the debt |
| on account of | because of | "on account of the debt due to you": the sale was made to pay the debt |
| carriages having iron axles | carts; the axle is the rod on which the wheels turn | the two carts that were sold and hired back |
| appurtenances | the fittings that belong to a thing and go with it | the fittings of the carriages, sold with them |
| bullocks | oxen used to plough and to pull carts | four of them; without animals the peasant "could not continue to cultivate" |
| thereof | of that | "the hire thereof": the hire of the carriages and bullocks together |
| receipt | a written note that says a payment has been received | the moneylender writes it; with no receipt the payment does not count |
| in the absence of | when there is no | "In the absence of a receipt": if no receipt was given |
| contend | to claim, to argue | "I shall not contend that the hire had been paid": I will not claim that I paid |
| enforced | made to be obeyed by law | the court could make the peasant keep the deed |
| Deccan Riots Commission | the commission of enquiry set up to look into the causes of the riots in the Deccan; it collected the ryots' petitions (NCERT) | the deed comes "From the records" of this commission |
