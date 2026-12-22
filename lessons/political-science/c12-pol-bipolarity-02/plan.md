# Plan: c12-pol-bipolarity-02

Political Science, Class 12, Chapter 1 (The End of Bipolarity). Teachers' bank Q3, 2 marks.
Pattern `opinion-or-evaluation`, format `points`, topic "Shock Therapy". Title on the header: "Shock Therapy: the best way?" (28 characters; it does not say which side wins).
Source label exactly as `question.json` gives it: "Competency-based question · teachers' bank" (no year is added).

The answer of record is the teachers' model answer, unchanged: the verdict sentence, then "Economic collapse:" and "Social hardship:", 1 mark each (CBSE's split for the same question is 1 + 1; analysis, section 9). The bank's label "Ans." is not written.

## 1. The copy on the board (planned first)

Five blocks, in the teachers' order and words. Nothing else is written on the board: no note, no red line, no sheet, no `given` block (format `points`: given "never").

| # | Block | Content (word for word from `question.json`) | Mark | Written in |
|---|---|---|---|---|
| 1 | `write` + `wrap` | No, Shock Therapy cannot be called the best way of transition, because it brought ruin to the economies | none | s03, at 0.3 |
| 2 | `write` + `wrap` + `indent` | and disaster upon the people of the region. | none | s03, at 0.75 |
| 3 | `point`, n `1.` | head: `Economic collapse:` · text: The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’. | (on block 4) | s05, at 0.5 |
| 4 | `write` + `wrap` | The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989. | **1** | s05, at 2.2 |
| 5 | `point`, n `2.` | head: `Social hardship:` · text: The old system of social welfare was destroyed, government subsidies were withdrawn and large sections of people were pushed into poverty. A gradual change would have been better. | **1** | s06, at 0.5 |

Marks 1 + 1 = 2. The verdict lines carry no mark. Lengths (checked in Python against `question.json`; joined back, the pieces are the bank's text character for character): 103 and 43 of 110; point 1 text 124 of 200; its wrapped line 97 of 110; point 2 text 179 of 200. The mark of point 1 sits on block 4, and nothing may come between blocks 3 and 4 (no `heading`, no plain `write`), or the subject check stops counting point 1 as a marked point. Curly single quote marks around ‘the largest garage sale in history’; "ruble"; "Russia’s" with a curly apostrophe.

## 2. Marks table

| Mark step | Marks | Who | How |
|---|---|---|---|
| The verdict: Yes or No (the final answer of the question; the line students skip) | 0 | **student** | ask A, `two`: Meera says Yes, Kabir says No, the third option is "Both". Sir then writes the verdict sentence in the teachers' words |
| Point 1, the reason about the economy | 1 | **student** chooses it; Sir writes it | ask B, `mcq`: which pair of reasons earns both marks. Sir dictates the heading and both sentences |
| Point 2, the reason about the people | 1 | **student** chooses it; Sir writes it | the same ask B (the right pair holds one fact of each kind). Sir dictates the heading and the sentences |
| The sentences, the quoted phrase, the two years | (inside each mark) | Sir | dictated; asking them would test memory of wording (guide, reviewer's list 13) |

Both mark-carrying decisions (2 of 2 marks) and the final answer are the student's. Two asks: the most a 2-mark lesson may have (`exam-first.md`, which wins over the "3 to 7 asks" of `lesson-rules.md`).

## 3. The question card

- `question.text`, exactly as the bank prints it (the missing articles are the bank's), with three marked pieces. Each piece occurs once; with the marks removed the text equals `question.json` (checked in Python):

```
[[ask|Can Shock Therapy be called the best way]] to make transition from authoritarian socialist system to liberal capitalist system [[when|after the disintegration of Soviet Union]]? [[cmd|Explain.]]
```

| Key | Words | Style | When |
|---|---|---|---|
| `when` | after the disintegration of Soviet Union | `underline` | s01, at 0.4 |
| `ask` | Can Shock Therapy be called the best way | `highlight` | s01, at 2.5 |
| `cmd` | Explain. | `underline` | s01, at 3.3 |

- Never `circle`. All three marks are made in s01: the card belongs to section 1 and has scrolled away by section 2, so in ask B Sir says the words "after the disintegration" aloud instead of marking them again.
- No source passage, no options, no figure. The card is short: it is read inside s01, not in a scene of its own.

## 4. Scenes

Three sections, six scenes, two asks (scenes 2 and 4). Word caps per scene are in section 7.

| Section | Scene | Tell / ask | What Sir explains or demonstrates | Written on the board | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · Best way, or not? | s01 Read the question | tell | (0) Reads the question in short: after the disintegration of the Soviet Union, the transition from the socialist system to the capitalist system. (1) One sentence of story, neutral: after December 1991 (said in full), countries like Russia made this switch in one go, and that sudden switch was called Shock Therapy. Nothing about how it turned out. (2) Pays off the hook: the student who lost the marks wrote only this, what Shock Therapy was; but the question says "Can it be called the best way": it wants a judgement, and a judgement begins with Yes or No. (3) And the last word, "Explain.": the judgement needs reasons. (4 sentences) | `question` card at 0; `underline` on `when` at 0.4; `highlight` on `ask` at 2.5; `underline` on `cmd` at 3.3. Nothing of the copy | none | | The trap is named at the read step, as `exam-first.md` asks: a definition in place of a judgement (analysis, mistake 1) |
| 1 · Best way, or not? | s02 Two students take a side | **ask A** | Bridge (next step): "Ab side lene ki baari." (0) Two students have taken a side, Meera and Kabir. (1) Each has written a verdict and one reason: read both. (2) Last sentence is the question: who has judged Shock Therapy correctly? Sir does not say what a "best way" is judged by: that is the discovery, and it comes in the right-answer line | `students` at 0.5: **Meera**: "Yes, it can." / "It brought private ownership" / "and free trade at once." · **Kabir**: "No, it cannot." / "Its results: ruin for the" / "economies and the people." (every line 30 characters or fewer) | `two`, device `compare-answers`. Prompt: "Who has judged Shock Therapy correctly?" | Meera: mistake 2, what Shock Therapy planned taken as proof that it worked; nudge: she has listed what it set out to do; what did the 1990s actually bring? · **Kabir ✓** (position 2) · Both: mistake 3, no side taken; nudge: writing both sides feels safe, but "Can it be called" wants one side; which one? Hint: the plan is one thing, the result another; which of the two decides "best way"? | The verdict is the final answer and the line students skip or get wrong. Two real wrong answers exist beside the right one (Yes from the features; both sides), which is exactly when `two` fits, and "Both" is itself a real mistake here, not a filler. Right-answer line (2 entries): praise; Meera listed the plan, Kabir looked at the result, and "best way" is decided by the result |
| 2 · The verdict line | s03 Write the verdict | tell | Bridge (bank and point ahead): "To Kabir ka faisla hi copy ki pehli line hai, exam ki language me likho." (0) Dictates the sentence: No, Shock Therapy cannot be called the best way of transition, because it brought ruin to the economies and disaster upon the people of the region. (1) This line has no mark of its own; both marks are on the reasons. (2 sentences) | copy block 1 at 0.3; block 2 at 0.75 | none | | |
| 2 · The verdict line | s04 Which two reasons | **ask B** | Bridge (next step, then a caution): (0) Now "Explain.": 2 marks, so two reasons, 1 mark each. (1) But any two true facts do not earn both marks. (2) Last sentence is the question: which pair earns both marks? Sir does not say "one of each kind" and does not name the economy or the people here; the verdict line just written, with "the economies" and "the people" in it, is on the board for the student who looks | nothing new before the answer | `mcq`, device `why`. Prompt: "Which pair of reasons earns both marks?" | "Industries sold cheap + ‘the largest garage sale in history’": mistake 5, one fact written twice; nudge: both are true, but are they two different things or one sale under two names? · "A stagnant Soviet economy + Gorbachev’s reforms": mistake 6, the wrong period; nudge: both belong to the years before December 1991; the question says "after the disintegration" · **"The ruble fell sharply + people pushed into poverty" ✓** (position 3). Hint: the verdict names two things, the economies and the people; which pair touches both? | Both marks ride on choosing two reasons of two different kinds from the right period. The wrong pairs are the two copies students really hand in. Right-answer line (2 or 3 entries): praise; the ruble is the economy's side and poverty is the people's side, so each half of the verdict gets its own reason and its own mark |
| 3 · One reason for each mark | s05 Point 1 | tell | Bridge (next step): "To pehla reason economy ka." (0) Dictates the form: number 1, heading "Economic collapse", colon; the large state-controlled industries were sold at throwaway prices. (1) That sale was called ‘the largest garage sale in history’: write the phrase inside single quote marks. (2) Then the line the student chose: the value of the ruble fell sharply, and Russia's real GDP in 1999 was below what it was in 1989 (years said in full). (3) Caution, in one short sentence: do not turn the years around; 1999 is below 1989, and only then is it proof of collapse (mistake 7). (4 sentences) | `point` 1. at 0.5 (heading and first sentence appear together); copy block 4 with mark 1 at 2.2 | none | | |
| 3 · One reason for each mark | s06 Point 2 | tell | Bridge (next step): "Ab doosra reason logon ka." (0) Number 2, heading "Social hardship", colon. (1) The old system of social welfare was destroyed, government subsidies were withdrawn and large sections of people were pushed into poverty. (2) The last sentence is the answer's closing judgement: a gradual change would have been better. Sir adds no example to it (analysis, note 2). (3 sentences) | `point` 2. with mark 1 at 0.5 | none | | |
| End | what-if-challenge | | (0) "Dekha, faisla bhi tumhara tha aur dono reasons bhi tumne chune." (1) Remember: when the question says "Can it be called", the first word is Yes or No. (2) And two marks need two reasons of two kinds: one of the economy, one of the people. (3) The challenge, left open: if the question were "Explain any two consequences of Shock Therapy", would the copy still begin with "No"? Try it yourself. Sir does not answer it. (4 sentences) | End title: "A verdict, then two reasons". `remember`: (1) "‘Can … be called’: Yes or No comes first" · (2) "Two reasons of two kinds: economy, people". `remember_at`: [1.4, 2.4]. `end.card`: "What if: ‘Explain any two consequences’?" with `card_at` 3.3 | | | |

**Question screen (hook `surprise`).** Hook card title: "Class 12 · The End of Bipolarity · 2 marks". Hook card text: "Every line true, and still no marks. It happens in this question. See why, then write the answer that gets both." Intro, two sentences: an odd thing first: in this question a student wrote only correct lines about Shock Therapy and still lost both marks; "ghabrao mat", why that happened and how full marks come, "chalo saath me dekhte hain". The intro says nothing about which side is right.

## 5. Explain before ask

- **Ask A (s02):** in s01 Sir has told what Shock Therapy was (one neutral sentence), marked the claim "Can … be called the best way" and said that a judgement begins with Yes or No. In s02 he puts two finished judgements on the board and asks which one holds. What stays hidden until the answer: the word "No" in Sir's own voice, any line that says Shock Therapy failed, and the rule "judge by the result, not by the plan", which the student works out from the two copies and Sir confirms in the right-answer line. The verdict appears before the answer only inside Kabir's copy, as one of the choices, in a `students` block (never in the copy).
- **Ask B (s04):** the verdict line is on the board, written a scene earlier; Sir has said that "Explain." and 2 marks mean two reasons of 1 mark each, and has warned that not every pair of true facts earns both. The student applies it to three pairs. The headings "Economic collapse:" and "Social hardship:" and blocks 3 to 5 are not on the board yet, and no option uses a heading's words.
- **Bridges:** s02 moves from "Yes or No" to who took which side; s03 banks Kabir's verdict and turns it into the exam line; s04 points ahead to "Explain." with a caution; s05 and s06 take the two reasons in the order of the right pair; the end counts what the student did.

## 6. Variety

| Choice | Value | Reason |
|---|---|---|
| `style.hook` | `surprise` | Assigned. Round 1 (content fix 2): the hook no longer tells the "true lines, still no marks" story that -03 also tells. Hook text: "You know what Shock Therapy was. This question does not ask that. Your answer’s first word decides both marks."; intro: "Is answer ka pehla word hi decide karta hai ki marks milenge ya nahi." / "Wo word kya hoga, aaj tum khud decide karoge." No "ghabrao mat" or "chalo saath me dekhte hain" (both in -03). It does not give the verdict away |
| `style.opening` | `given-first` | The fixed exam-first value. This format has no Given block; the first scene reads the question and marks what is asked |
| `style.skeleton` | `exam-copy` | Fixed. Part titles are named for this question: "Best way, or not?", "The verdict line", "One reason for each mark" (no other lesson has these first and last titles) |
| `style.exam` | `copy-on-board` | Fixed: the marks appear on the two points as they are written |
| `style.ending` | `what-if-challenge` | Assigned. It fits: the same facts under "Explain any two consequences" need no verdict line, so the variant tests whether the student reads the command word (a real past-year wording: `data/pyq-bank`, "Explain any two consequences of Shock Therapy."; no year is quoted). Ledger: 2 of 9 |
| Ask A device | `compare-answers` (`two`) | Kept after round 1 (content fix 3). The guide names `two` for this very question; here two students judge two opposite verdicts (Yes / No / Both), while -03 s03 is an `mcq` that judges which of two points scores. Different kind, different decision (a side, not a point), different names. compare.py still warns that both lessons carry the device label `compare-answers`; that warning is accepted on this ground. `mcq` + `bet` was the alternative; switching would leave the lesson without the guide's named interaction |
| Ask B device | `why` (`mcq`) | The student chooses the reasons for the verdict. Ledger: 2 of 9 |

- **Special interaction: `two`** (the first choice given to this lesson). It truly fits: the guide names it for this very question, and two wrong verdicts are common beside the right one. The planned pair differs from the guide's example (one who defines, one who judges) on purpose: the definition trap is named by Sir at the read step, where the hook is paid off, and the two students carry the choice the student must make, Yes or No, with "Both" as the fence-sitter's answer. So the final answer is the student's. `bet`, the second choice, is not used: one special interaction per lesson. `order`, `tiles`, `sort` and `examine` are left to the other two lessons; ask B is a plain `mcq` although the analysis prefers a `sort` there, because `sort` was given to another lesson. No slider, no figure.
- **Budget:** `two` is in 2 of 9 lessons (a Class 10 and a Class 12 Physics lesson); this makes 3 of 10, inside 1 in 3.
- **Kinds and positions:** `two`, `mcq` at scenes 2 and 4 of 6. Right option at positions 2 and 3.
- **Against the chapter's other lessons** (planned at the same moment; no `plan.md` or `lesson.json` exists yet): `c12-pol-bipolarity-01` is the 1-mark time-order MCQ (format `mcq`), `c12-pol-bipolarity-03` the 6-mark "Examine any three reasons" on India and Russia. They were given other hooks and endings and the interactions order, tiles, sort and examine. This lesson alone has `two`, the surprise hook and the what-if ending; it opens on a student who lost marks, has no years to arrange and no opening or closing line on the copy. Its topic is "Shock Therapy", theirs are the time line of the disintegration and Indo-Russian relations.
- **Names and praise:** Meera and Kabir (the two Physics lessons with `two` use Riya and Aman). Two different praise openers, neither from the six most used in the ledger: for example "Sahi faisla!" (ask A) and "Bahut khoob!" (ask B; round 1: "Wah!" is already in -03, compare.py warned), each its own sentence entry.
- The writer runs `python3 pipeline/steps/step05_validate/compare.py` after the first draft; that run is the check.

## 7. Length

Caps per part, in spoken words of `hi`: intro 28 · s01 65 · s02 28 + right-answer line 24 · s03 32 · s04 30 + right-answer line 26 · s05 48 · s06 38 · end 45. Total 364 words, about 158 s at 2.3 words per second: inside 80 to 165 s for 2 marks (379 words is the limit; `validate.py` fails above 185 s). No scene is over 85 words; each ask scene has 3 sentences and ends on the question. Sir does not read the copy lines in English one after another: he says each in Hinglish as it is written, keeping the scoring terms, the quoted phrase and the years as they are. If the draft passes 165 s, cut in this order: the caution sentence in s04 (the question then follows the bridge directly), sentence 0 of the end, the second half of s03's last sentence.

## 8. Figures and tables

None. The copy is a verdict and two headed points; nothing is computed or drawn (analysis, section 8). No time line: the two years are a comparison, not a sequence.

## 9. Notes for the writer

1. **Nothing may give the verdict away before ask A:** not the title, the hook card, the intro, s01, a section title or a word card. Sir's story sentence in s01 stops at what Shock Therapy was. The words "ruin", "failed", "collapse", "disaster" are not spoken or shown by Sir before the right-answer line of ask A (Kabir's copy is the only place they appear).
2. **Word cards** (analysis, section 10: Shock Therapy, transition, authoritarian socialist system, liberal capitalist system): plain meanings only, with no judgement in them and none of the words of ask B's right option.
3. **Ask B options:** the quoted phrase keeps its single curly quote marks inside the option. The right option uses the teachers' facts ("fell sharply", "pushed into poverty"). The two Soviet facts in the wrong option are NCERT's ("The Soviet economy was faltering in the late 1970s and became stagnant."; Gorbachev "sought to reform this system"; checked in NCERT's chapter PDF); the option says "Soviet", never "Russia", because it is before December 1991. Lengths 60, 47 and 51 characters: check at 360×640 that the three rows fit the card.
4. **Do not write the pair rule on the board** before ask B (no `write` such as "one of the economy, one of the people"), and do not add a `heading` or a plain `write` anywhere in section 3: the copy there is exactly blocks 3, 4 and 5.
5. **Years in speech:** said in full ("December unnees sau ikyaanve", "unnees sau ninyaanve", "unnees sau navaasi"); in `dev` spelt out, no digits. "Russia" is right for both 1999 and 1989 here: it is NCERT's own sentence (analysis, section 9).
6. **Sir takes no side of his own.** The verdict is NCERT's assessment and the teachers' answer; he says "NCERT ke hisaab se" once if a sentence needs it, and adds no fact outside the teachers' answer: no World Bank and IMF, no 90 per cent, no vouchers, no inflation, no China.
7. **Speech:** "last word", "last line" (not "aakhri"); "prove" (not "sabit"); "yahin par marks kat-te hain" if the phrase is used; every wrong-answer line and the hint name the mistake without the answer, and each wrong-answer line ends "phir socho."; a praise word is its own sentence entry.
8. **The length note** (the teachers' answer is 97 words against CBSE's 50 to 60): nothing is cut from the copy. Sir's sentence in s03, that the marks sit on the two reasons, is the only remark on it.
9. **Timing:** 8 of the 9 timed board items are mid-sentence (the question card at 0 is the exception). A `point` is one block, so each is placed on the sentence in which Sir says its heading.

## Rules version 2 (21 December 2026)

- 2 marks: budget 120 s, exactly 2 asks: `tiles` (the first word: Yes / No / It was) and `two` (Meera or Kabir).
- The `two` ask was rebuilt for the outsider test: Meera's two reasons are problems of the Soviet system before 1991 (shortages of consumer goods, rise of nationalism); Kabir's are results of Shock Therapy (the ruble fell, the old welfare system destroyed). The student must tell causes of the collapse from results of Shock Therapy.
- After ask review 1: the first ask is now an `mcq`, "Which opening line fits this question?" (the verdict with its reason; the wrong lines are the aim written as a result, a true fact from before 1991, and a false GDP fact). Because only one of two asks may be choose-one, the second ask became an `examine`: Meera's four reasons, tick only the results of Shock Therapy (lines 1 and 3 are causes of the disintegration). Same knowledge as the Meera or Kabir ask the review passed. The long sentence of s05 is split; years are digits in `hi`.
- After the final check: the verdict line carries `"answer": true` and is split at the comma, so the end Model answer starts with it; Meera is introduced ("A student, Meera, …"); the examine prompt says what both buttons mean; the nudge for option A says it was the plan and that the best way is judged by its result.
