# Analysis: c12-pol-bipolarity-01

Political Science, Class 12 · Chapter 1, The End of Bipolarity · 1 mark · teachers' bank Q1 (MCQ: arrange four events in chronological order)

**Status: clear to plan.** The question is not ambiguous and is inside the syllabus. The teachers' model answer has **no error**: the option, the order and all four dates (1917, 1985, November 1989, December 1991) were checked against NCERT and worked out again in Python (part 9). Exactly one option matches the order, and it is the teachers' (B).

Three notes on wording and layout (none is an error; nothing in the teachers' words is changed):
- **The Wall is named two ways.** The question says "The Berlin Wall was broken by the people"; the teachers' reason line says "fall of the Berlin Wall". Both are NCERT's own words for the same event ("broken by the people on 9 November 1989", page 1; "Berlin Wall falls in November", page 6). The copy keeps the teachers' words.
- **The reason line shortens event (i)** to "Gorbachev became General Secretary". The full name and "of the Communist Party" stay on the question card; the copy keeps the teachers' short form, as the guide does.
- **Order of the two answer lines.** The bank prints the answer line first and the reason under it. The guide (section 2, Q1) writes the four events first and the answer line last, with the question's serial number in front of each event. The copy below follows the guide; the words are the teachers'. The label "Ans." is not written: the line starts "Answer:".

One note on the source: `question.json` says "Competency-based question · teachers' bank", and the bank's page (p135.png) prints no exam year. The past-year bank holds the same four events as `political-science-ch01-q019`, but with four different options (the right one there is (A)). The lesson shows only what `question.json` says, and uses only this question's options.

## 1. Pattern and format

- **Pattern: `direct-fact`** (group: Recall), as `question.json` marks it and as the guide files the time-order MCQ (section 4, first pattern). Each event is one dated fact; the answer is those four facts put in a line. It is not `compare-or-differentiate`: nothing is set against anything else. (The past-year bank's own label for these seven Soviet questions is "new:chronological-ordering", which is not one of the 16 patterns.)
- **Format: `mcq`** (guide section 2, row "Time-order MCQ (Q1)"). The copy is each event with its year, oldest first, then the answer line with the option's full text. No `given` block (profile: `mcq.given = never`).
- **What makes it competency-based, said plainly.** By `formats.md` a Recall question is not a competency-based one by its pattern, and the past-year bank marks the same four events "cbq: no" ("a memorised timeline"). NCERT's own exercise 2 (page 13) asks the order of three of these events. The teachers' bank still lists it under competency-based questions, and what it asks beyond one fact is this: the student must **hold four events of one story against each other** and then read that order into a string of roman numbers that looks like three others. The concept used is the chain of the chapter: the USSR is born (1917), Gorbachev comes to reform it (1985), the Soviet Union does not intervene in East Europe and the Wall is broken (November 1989), and "eventually the Soviet Union itself disintegrated" (December 1991). A student who knows the chain can place the events without remembering a single year. That is the use the lesson should teach; the years then confirm it.
- **Length:** 1 mark, so 45 to 100 s on the main path and 1 to 2 asks (`subjects/political-science/profile.json` → `length`), 3 to 6 lines on the copy.

## 2. Answer

**Answer: (B) (ii), (i), (iii), (iv)**

Socialist Revolution in Russia (1917); Gorbachev became General Secretary (1985); fall of the Berlin Wall (November 1989); disintegration of the USSR (December 1991).

## 3. The copy, line by line

The teachers' reason is one line with four years. On the board it is cut at its semicolons, one event a line, with the question's serial number in front (the guide's addition, so the order reads straight into the option). No word of the teachers is changed (checked in part 9).

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 | `write` | `(ii) Socialist Revolution in Russia (1917)` | none |
| 2 | `write wrap` | `(i) Gorbachev became General Secretary (1985)` | none |
| 3 | `write wrap` | `(iii) fall of the Berlin Wall (November 1989)` | none |
| 4 | `write wrap` | `(iv) disintegration of the USSR (December 1991)` | none |
| 5 | `write green` | `Answer: (B) (ii), (i), (iii), (iv)` | **1** |

Marks: 1 on the answer line = 1, the question's marks.

**The same copy with an `order` ask** (guide section 2, Q1): a `slots` block, title "Oldest first", n 4, takes the place of lines 1 to 4. The student taps the events, written **without years**; Sir then adds the years as one line at `"ok:…"`; the answer line follows.

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 to 4 | `slots` ("Oldest first", n 4) | `(ii) Socialist Revolution in Russia` · `(i) Gorbachev became General Secretary` · `(iii) fall of the Berlin Wall` · `(iv) disintegration of the USSR` | none |
| 4a | `write` | `1917 → 1985 → November 1989 → December 1991` | none |
| 5 | `write green` | `Answer: (B) (ii), (i), (iii), (iv)` | **1** |

Notes for the writer:
- Line 5 is 34 characters, inside the 40 of a marked line: no `wrap`. It carries the letter as printed and the option's full string, commas and brackets unchanged. Never the letter alone (reviewer's list, item 7).
- Line 1 is 42 characters (a plain `write` holds 44). Lines 2 to 4 are 45, 45 and 47, so they take `wrap`. The line of years is 43 characters.
- Years in full; "November 1989" and "December 1991" with no "th" and no comma. "USSR" with no dots. Nothing is bold: this copy has no scoring term apart from the years.
- In an examination hall only line 5 earns the mark. Lines 1 to 4 are the rough working that makes line 5 safe.
- NCERT gives closer dates (March 1985, 9 November 1989, 25 December 1991). The bank does not print them, so they do not go on the copy.

## 4. Concepts

1. **Chronological order** means oldest first. The work is to put four events of one chapter on one line of time.
2. **The chain of the chapter** (NCERT, Contemporary World Politics, Chapter 1):
   - The USSR "came into being after the socialist revolution in Russia in 1917" (page 2). Nothing else in the list can happen before the USSR exists.
   - "Mikhail Gorbachev, who had become General Secretary of the Communist Party of the Soviet Union in 1985, sought to reform this system" (page 3).
   - His decisions had effects nobody intended: people in East Europe protested, and "unlike in the past, the Soviet Union, under Gorbachev, did not intervene ... and the communist regimes collapsed one after another" (page 3). The Wall "was finally broken by the people on 9 November 1989" (page 1). So Gorbachev comes before the Wall.
   - The breaking of the Wall "was followed by" a chain of events, and "eventually the Soviet Union itself disintegrated" (page 1): "In December 1991 ... Russia, Ukraine and Belarus ... declared that the Soviet Union was disbanded" (page 3). So the Wall comes before the disintegration.

What the student must already know: that the USSR and the Soviet Union are the same state, that Gorbachev was its last leader, and that the Berlin Wall divided Berlin in the Cold War. Nothing else from the chapter is needed (no causes of disintegration, no Shock Therapy, no India and Russia: these are cut).

## 5. The trap

Two words in the question's own events, and one pair in the options.

> "(i) Mikhail Gorbachev **became** General Secretary of the Communist Party"
> "(iii) The Berlin Wall was **broken** by the people"

- "became": the event is the **start** of Gorbachev's time (1985), not its end. Students remember Gorbachev with the end of the USSR and place (i) next to (iv).
- "broken": the event is the fall of the Wall (November 1989), not its building (1961).

Either slip moves the Wall ahead of Gorbachev, and that is exactly option (C):

> "(B) (ii), (i), (iii), (iv)" and "(C) (ii), (iii), (i), (iv)"

Both start with (ii) and end with (iv). They differ only in the middle pair. The whole mark rests on one decision: **which came first, Gorbachev becoming General Secretary or the breaking of the Wall?** The first event alone removes (A) and (D); the last event removes only (A).

A second, smaller trap: the answer is a string of roman numbers. A student with the right order in the head can still tick (C) by reading "(ii), (i), (iii)" and "(ii), (iii), (i)" as the same.

## 6. Real mistakes

Each mistake was run as its own set of dates or its own rule in Python (part 9, block 5), so the option it gives is computed, not guessed. All three wrong options are covered.

| # | What the student thinks | What it produces |
|---|---|---|
| 1 | Reads "Berlin Wall" and uses the year it was **built** (1961), not the year it was broken (November 1989). | 1917, 1961, 1985, 1991 → **(C) (ii), (iii), (i), (iv)** |
| 2 | Remembers Gorbachev with the end of the USSR (he was its last leader) and places "became General Secretary" just before the disintegration, after the Wall. | **(C) (ii), (iii), (i), (iv)** |
| 3 | Writes the events in the order the chapter tells them: NCERT opens with the Wall (page 1), then the Soviet system and 1917 (page 2), then Gorbachev and December 1991 (page 3). The order of the pages is taken for the order of time. | **(D) (iii), (ii), (i), (iv)** |
| 4 | Thinks the Wall fell because the USSR had broken up, so puts (iv) before (iii), then looks only at the end of each option. Only (A) ends "(iv), (iii)", so it is ticked without checking its start, which has Gorbachev (1985) before the revolution (1917). | **(A) (i), (ii), (iv), (iii)** |
| 5 | Gets the order right but picks by the first and last numbers only: "(ii) first, (iv) last". Two options fit, and the wrong one is ticked. | **(C) (ii), (iii), (i), (iv)** |
| 6 | Arranges newest first: (iv), (iii), (i), (ii). No option matches; time is lost and the answer becomes a guess. | no option; a guess |
| 7 | Writes only the letter "(B)", or the order with no letter. If the letter and the string do not agree, or the letter is unclear, the mark is at risk. | the mark at risk on the answer line |

The same events come again and again: the past-year bank has 7 time-order questions on Soviet events (28 with the word "chronological" in the whole subject), each with wrong options built in these ways.

## 7. Where marks are won or lost

Only line 5 carries the mark, and the final answer is always the student's. Behind it stand four placements. Two are easy and one is the trap.

| Line | Decision | Ask? |
|---|---|---|
| 1. (ii) first | the USSR must exist before anything else in the list can happen | Easy. Part of the `order` ask, never an ask alone. |
| 2 and 3. (i) before (iii) | Gorbachev (1985) or the Wall (November 1989): which is earlier? | **Yes: the deciding idea.** Mistakes 1, 2 and 5 all land here. It separates (B) from (C). |
| 4. (iv) last | the disintegration is the end of the story | Easy. Part of the `order` ask. |
| 5. the answer line, 1 mark | reading the order into the right string, with letter and full text | **Yes: the student's.** It comes after the events are arranged, never as the first ask. |

What fits (the planner chooses; the profile allows 1 to 2 asks in 45 to 100 s):

- **First, the `order` ask on the four events** (guide section 4: "an `order` ask on the events before the options are shown"). The lines are the events without years. A nudge for a line tapped too early should give the cause, not the year, so no year is on the board before the order is made:
  - (i) tapped before (ii): Gorbachev led the Communist Party of the Soviet Union, and the USSR came into being only after the socialist revolution.
  - (iii) tapped before (i): the Wall could be broken because the Soviet Union, under Gorbachev, did not intervene. Gorbachev comes first.
  - (iv) tapped before (iii): the Wall's fall "was followed by" the chain of events; "eventually the Soviet Union itself disintegrated".
- **Then the option:** an `mcq` with the four options exactly as printed. Reasons for the wrong ones, from part 6: (C) mistakes 1, 2 and 5 (the middle pair is swapped: the Wall before Gorbachev); (D) mistake 3 (the Wall before 1917); (A) mistake 4 (Gorbachev before the revolution, and the disintegration before the Wall). A `bet` fits here.
- **If the lesson has only one ask**, it is the option. Sir first places (ii) and (iv) (the two easy ends) and puts the one question that decides it, Gorbachev or the Wall, before the options open.

Two cautions for the planner:
- After the `order` ask the right order stands on the board with its serial numbers. The option ask is then short, but it is still the student's: the final answer is always theirs, and the look-alike pair (B) and (C) is the second trap. Keep it quick (a `bet`, one line of praise), or the lesson runs past 100 s.
- An `order` ask takes taps one after another and cannot show the gaps (68, 4 and 2 years). The line of years at `"ok:…"`, or the optional time line (part 8), shows them after the answer.

Never asked: a year with no event; any year before the order ask; the meaning of "chronological"; the option before the events are arranged; anything already written on the board.

## 8. Figures and tables

- **Table: none.** `answer_tables` is empty. The copy is five lines.
- **Figure: optional**, a time line with a broken axis (`figure_needs`; guide section 6). It is not part of the exam copy. If the planner uses it, it is an SVG computed in Python (`pipeline/rules/figure-guide.md`), viewBox 400 wide, values below from part 9, block 7:
  - To scale it cannot be read: on an axis 340 px long the years fall at x = 0, 312.4, 330.8 and 340, so the last three sit within 27.6 px (32.4 px even if the axis takes the whole 400). The axis must be broken, and Sir must say so.
  - Suggested layout: 1917 alone at x = 40; a zigzag from x = 70 to x = 100 for the 68 years left out; then 1985 to 1992 at 34.29 px a year from x = 130 to x = 370. The events fall at x = 130.0 (1985), x = 295.7 (November 1989) and x = 367.1 (December 1991). Year ticks: 1985 at 130.0, 1986 at 164.3, 1987 at 198.6, 1988 at 232.9, 1989 at 267.1, 1990 at 301.4, 1991 at 335.7, 1992 at 370.0.
  - Four events, each a part (`data-p`) that appears as the student places it. Labels are the teachers' words with the year as the bank prints it; stagger them above and below the axis, and anchor the last label at its end so that it stays inside 400.
  - No map, no photograph of the Wall, no portrait.
- **Question card.** The question as printed in `question.text`, the four events in `question.parts`, the four options in `options`. Pieces to mark, `underline` for the command and `highlight` for what is asked, never `circle`:
  - `[[ord|chronological order]]`: what is asked
  - `[[opt|choose the correct option]]`: the command
  - in event (i), `[[bec|became]]`, and in event (iii), `[[brk|broken]]`: the two trap words, marked only after the student has arranged the events (or as the nudge), since marking them earlier gives the middle pair away
- **What must not be visible before an ask:**
  - Before the `order` ask: any year (on the board, in the figure, in a nudge), the events in their right order, and the four options (the guide: the order is made "before the options are shown").
  - Before the option ask: line 5, and no tick or colour on option (B).
  - At no time on the copy: 1961, or any other wrong year. A wrong year shown on purpose goes in a `copy` or `students` block or a red line (guide section 3).

## 9. Checks

**The order, the options, the mistakes, the copy and the time line** (Python, run from the project root):

```python
import json, re, itertools
q = json.load(open('lessons/political-science/c12-pol-bipolarity-01/question.json'))
EV = {'(i)': 'Mikhail Gorbachev became General Secretary of the Communist Party',
      '(ii)': 'Socialist Revolution in Russia',
      '(iii)': 'The Berlin Wall was broken by the people',
      '(iv)': 'Disintegration of the USSR'}
# when each event happened: (year, month); month 0 = the bank prints no month
WHEN = {'(i)': (1985, 0), '(ii)': (1917, 0), '(iii)': (1989, 11), '(iv)': (1991, 12)}

# 1. the question in question.json is the bank's, word for word
raw = open('data/sme-cbq/raw/cbqs.md').read()
assert q['question']['text'] in raw
for k, v in EV.items():
    assert f'{k} {v}' in q['question']['parts'] and f'{k} {v}' in raw, k
for o in q['question']['options']:
    assert o in raw, o
for m in q['model_answer']:
    assert m['line'] in raw, m['line']
print('1. question, 4 events, 4 options, 2 answer lines found word for word in the bank file: True')

# 2. the order worked out from the years
order = sorted(WHEN, key=lambda k: WHEN[k])
print('2. oldest first:', ', '.join(order), '|', ' -> '.join(str(WHEN[k][0]) for k in order))
opts = {o[:3]: re.findall(r'\((?:i|ii|iii|iv)\)', o[3:]) for o in q['question']['options']}
right = [L for L, seq in opts.items() if seq == order]
print('   options that equal this order:', right)
assert right == ['(B)']
assert q['model_answer'][0]['line'] == '**Ans. (B) (ii), (i), (iii), (iv)**'
print('   teachers\' answer (B) (ii), (i), (iii), (iv): matches')

# 3. every option: its years, and which pairs it puts the wrong way round
print('3. option by option')
for L, seq in opts.items():
    yrs = [WHEN[k][0] for k in seq]
    bad = [(a, b) for a, b in itertools.combinations(seq, 2) if WHEN[a] > WHEN[b]]
    print(f'   {L} {", ".join(seq):22s} {yrs}  pairs out of order: {len(bad)} {bad}')

# 4. elimination: what each position decides
print('4. first event  :', {L: s[0] for L, s in opts.items()}, '-> (ii) keeps', [L for L, s in opts.items() if s[0] == '(ii)'])
print('   last event   :', {L: s[3] for L, s in opts.items()}, '-> (iv) keeps', [L for L, s in opts.items() if s[3] == '(iv)'])
print('   middle pair  :', {L: s[1:3] for L, s in opts.items() if s[0] == '(ii)'})
print('   (B) and (C) differ only in positions', [i + 1 for i in range(4) if opts['(B)'][i] != opts['(C)'][i]])

# 5. the mistakes, each as a set of wrong dates or a wrong rule, and the order it gives
def pick(seq):
    hit = [L for L, s in opts.items() if s == seq]
    return hit[0] if hit else 'no option'
m1 = dict(WHEN); m1['(iii)'] = (1961, 0)                      # the Wall BUILT, not broken
s1 = sorted(m1, key=lambda k: m1[k]); print('5. M1 Wall = 1961 (built)        :', ', '.join(s1), '->', pick(s1))
m2 = dict(WHEN); m2['(i)'] = (1991, 11)                       # Gorbachev remembered with the end (resigned 25 December 1991)
s2 = sorted(m2, key=lambda k: m2[k]); print('   M2 Gorbachev next to the end  :', ', '.join(s2), '->', pick(s2))
page = {'(iii)': (1, 0), '(ii)': (2, 0), '(i)': (3, 1), '(iv)': (3, 2)}   # NCERT page, and place on the page
s3 = sorted(page, key=lambda k: page[k]); print('   M3 order of the chapter       :', ', '.join(s3), '->', pick(s3))
m4 = dict(WHEN); m4['(iii)'] = (1992, 0)                      # "the USSR broke up, so the Wall fell"
s4 = sorted(m4, key=lambda k: m4[k]); print('   M4 Wall after the break-up    :', ', '.join(s4), '->', pick(s4),
      '| options ending (iv), (iii):', [L for L, s in opts.items() if s[2:] == ['(iv)', '(iii)']])
s5 = order[::-1]; print('   M5 newest first               :', ', '.join(s5), '->', pick(s5))

# 6. the copy (guide, section 2, Q1)
copy = [('write',       '(ii) Socialist Revolution in Russia (1917)', None),
        ('write wrap',  '(i) Gorbachev became General Secretary (1985)', None),
        ('write wrap',  '(iii) fall of the Berlin Wall (November 1989)', None),
        ('write wrap',  '(iv) disintegration of the USSR (December 1991)', None),
        ('write green', 'Answer: (B) (ii), (i), (iii), (iv)', '1')]
reason = q['model_answer'][1]['line']
pieces = [p.strip().rstrip('.') for p in reason.split(';')]
print('6. the teachers\' reason line, cut at its semicolons:', pieces)
for (kind, text, mark), piece in zip(copy[:4], pieces):
    assert text.split(') ', 1)[1] == piece, (text, piece)
print('   each copy line = serial number + the teachers\' words, unchanged: True')
assert [t.split(' ')[0] for _, t, _ in copy[:4]] == order
assert copy[4][1] == 'Answer: ' + [o for o in q['question']['options'] if o.startswith('(B)')][0]
for kind, text, mark in copy:
    lim = 40 if mark else (110 if 'wrap' in kind else 44)
    print(f'   {len(text):3d} chars (limit {lim:3d}) | mark {mark or "-"} | {kind:11s} | {text}')
    assert len(text) <= lim
print('   marks on the copy:', sum(int(m) for *_, m in copy if m), '| question marks:', q['marks'])
chain = '1917 → 1985 → November 1989 → December 1991'
print('   line of years for the order ask:', chain, '|', len(chain), 'chars')

# 7. gaps, and the time line
ys = [WHEN[k][0] for k in order]
print('7. gaps in years:', [b - a for a, b in zip(ys, ys[1:])], '| whole span', ys[-1] - ys[0])
for W in (400, 340, 333):
    xs = [round((y - 1917) / 74 * W, 1) for y in ys]
    print(f'   to scale on an axis {W} px long: x = {xs} | 1985 to 1991 take {round(xs[-1] - xs[1], 1)} px')
def dec(k):
    y, m = WHEN[k]; return y + (m - 1) / 12 if m else y
X0, X1, Y0, Y1 = 130, 370, 1985, 1992            # right-hand piece of a broken axis
print('   broken axis: 1917 alone at x = 40; zigzag from x = 70 to 100; then', (X1 - X0) / (Y1 - Y0), 'px a year from 1985 (x = 130) to 1992 (x = 370)')
for k in order[1:]:
    print(f'     {k:5s} {dec(k):8.2f} -> x = {round(X0 + (dec(k) - Y0) * (X1 - X0) / (Y1 - Y0), 1)}')
print('     year ticks:', {y: round(X0 + (y - Y0) * (X1 - X0) / (Y1 - Y0), 1) for y in range(1985, 1993)})

# 8. the same four events in the past-year bank
py = json.load(open('data/pyq-bank/out/political-science.json'))['questions']
tm = [x for x in py if re.search('chronolog', x['question'], re.I)]
sv = [x for x in tm if re.search('Gorbachev|Berlin|Soviet|USSR|Russia', x['question'])]
print('8. past-year bank: time-order questions (word "chronological"):', len(tm), '| on Soviet events:', len(sv))
h = [x for x in py if x['id'] == 'political-science-ch01-q019'][0]
print('   ', h['id'], '| marks', h['marks'], '| form', h['form'], '| nature', h['nature'], '| cbq', h['cbq'])
print('    options there:', ' '.join(re.findall(r'\([A-D]\)\s+\([iv, ()]+\)', h['question'])))
print('    solution there:', ' '.join(h['solution'].split()))
```

Output:

```
1. question, 4 events, 4 options, 2 answer lines found word for word in the bank file: True
2. oldest first: (ii), (i), (iii), (iv) | 1917 -> 1985 -> 1989 -> 1991
   options that equal this order: ['(B)']
   teachers' answer (B) (ii), (i), (iii), (iv): matches
3. option by option
   (A) (i), (ii), (iv), (iii) [1985, 1917, 1991, 1989]  pairs out of order: 2 [('(i)', '(ii)'), ('(iv)', '(iii)')]
   (B) (ii), (i), (iii), (iv) [1917, 1985, 1989, 1991]  pairs out of order: 0 []
   (C) (ii), (iii), (i), (iv) [1917, 1989, 1985, 1991]  pairs out of order: 1 [('(iii)', '(i)')]
   (D) (iii), (ii), (i), (iv) [1989, 1917, 1985, 1991]  pairs out of order: 2 [('(iii)', '(ii)'), ('(iii)', '(i)')]
4. first event  : {'(A)': '(i)', '(B)': '(ii)', '(C)': '(ii)', '(D)': '(iii)'} -> (ii) keeps ['(B)', '(C)']
   last event   : {'(A)': '(iii)', '(B)': '(iv)', '(C)': '(iv)', '(D)': '(iv)'} -> (iv) keeps ['(B)', '(C)', '(D)']
   middle pair  : {'(B)': ['(i)', '(iii)'], '(C)': ['(iii)', '(i)']}
   (B) and (C) differ only in positions [2, 3]
5. M1 Wall = 1961 (built)        : (ii), (iii), (i), (iv) -> (C)
   M2 Gorbachev next to the end  : (ii), (iii), (i), (iv) -> (C)
   M3 order of the chapter       : (iii), (ii), (i), (iv) -> (D)
   M4 Wall after the break-up    : (ii), (i), (iv), (iii) -> no option | options ending (iv), (iii): ['(A)']
   M5 newest first               : (iv), (iii), (i), (ii) -> no option
6. the teachers' reason line, cut at its semicolons: ['Socialist Revolution in Russia (1917)', 'Gorbachev became General Secretary (1985)', 'fall of the Berlin Wall (November 1989)', 'disintegration of the USSR (December 1991)']
   each copy line = serial number + the teachers' words, unchanged: True
    42 chars (limit  44) | mark - | write       | (ii) Socialist Revolution in Russia (1917)
    45 chars (limit 110) | mark - | write wrap  | (i) Gorbachev became General Secretary (1985)
    45 chars (limit 110) | mark - | write wrap  | (iii) fall of the Berlin Wall (November 1989)
    47 chars (limit 110) | mark - | write wrap  | (iv) disintegration of the USSR (December 1991)
    34 chars (limit  40) | mark 1 | write green | Answer: (B) (ii), (i), (iii), (iv)
   marks on the copy: 1 | question marks: 1
   line of years for the order ask: 1917 → 1985 → November 1989 → December 1991 | 43 chars
7. gaps in years: [68, 4, 2] | whole span 74
   to scale on an axis 400 px long: x = [0.0, 367.6, 389.2, 400.0] | 1985 to 1991 take 32.4 px
   to scale on an axis 340 px long: x = [0.0, 312.4, 330.8, 340.0] | 1985 to 1991 take 27.6 px
   to scale on an axis 333 px long: x = [0.0, 306.0, 324.0, 333.0] | 1985 to 1991 take 27.0 px
   broken axis: 1917 alone at x = 40; zigzag from x = 70 to 100; then 34.285714285714285 px a year from 1985 (x = 130) to 1992 (x = 370)
     (i)    1985.00 -> x = 130.0
     (iii)  1989.83 -> x = 295.7
     (iv)   1991.92 -> x = 367.1
     year ticks: {1985: 130.0, 1986: 164.3, 1987: 198.6, 1988: 232.9, 1989: 267.1, 1990: 301.4, 1991: 335.7, 1992: 370.0}
8. past-year bank: time-order questions (word "chronological"): 28 | on Soviet events: 7
    political-science-ch01-q019 | marks 1 | form mcq | nature new:chronological-ordering | cbq no
    options there: (A)    (ii), (i), (iii), (iv) (B)    (i), (ii), (iii), (iv) (C)   (iv), (iii), (ii), (i) (D)    (iii), (ii), (iv), (i)
    solution there: Answer: 1 (A) (ii), (i), (iii), (iv) The Socialist Revolution in Russia took place in 1917, Gorbachev became General Secretary in 1985, the Berlin Wall fell in 1989 and the USSR disintegrated in 1991.
```

**Facts against NCERT.** `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the official textbook PDF was read: NCERT, Contemporary World Politics, Chapter 1, The End of Bipolarity, reprint 2026-27, `https://ncert.nic.in/textbook/pdf/leps101.pdf`, text taken out with PyMuPDF. The reading order of page 3 was checked from the positions of its text blocks.

| Line of the copy | NCERT's words | Page | Result |
|---|---|---|---|
| 1. Socialist Revolution in Russia (1917) | "The Union of Soviet Socialist Republics (USSR) came into being after the socialist revolution in Russia in 1917." Also, of Lenin: "leader of the Russian Revolution of 1917" | 2 | Correct |
| 2. Gorbachev became General Secretary (1985) | "Mikhail Gorbachev, who had become General Secretary of the Communist Party of the Soviet Union in 1985, sought to reform this system." Timeline: "1985 March: Mikhail Gorbachev elected as the General Secretary of the Communist Party of the Soviet Union" | 3, 6 | Correct |
| 3. fall of the Berlin Wall (November 1989) | "... was finally broken by the people on 9 November 1989." Timeline, under 1989 October: "Berlin Wall falls in November" | 1, 6 | Correct |
| 4. disintegration of the USSR (December 1991) | "In December 1991, under the leadership of Yeltsin, Russia, Ukraine and Belarus, three major republics of the USSR, declared that the Soviet Union was disbanded." Timeline: "1991 December 25: Gorbachev resigns as the President of the Soviet Union; the end of the Soviet Union" | 3, 6 | Correct |
| Gorbachev before the Wall (the deciding pair) | "Unlike in the past, the Soviet Union, under Gorbachev, did not intervene when the disturbances occurred, and the communist regimes collapsed one after another." | 3 | Correct: 1985 is before November 1989 |
| The Wall before the disintegration | "This dramatic event was followed by an equally dramatic and historic chain of events ... Eventually the Soviet Union itself disintegrated." | 1 | Correct: November 1989 is before December 1991 |
| Mistake 1: the Wall built | "Built in 1961 to separate East Berlin from West Berlin, this more than 150 kilometre long wall stood for 28 years" | 1 | 1961 is NCERT's year for the building |
| Mistake 3: the order of the chapter | The Wall on page 1, 1917 on page 2, Gorbachev (left column) and then December 1991 (right column) on page 3 | 1 to 3 | Gives option (D) |
| The question type in the textbook | Exercise 2: "Arrange the following in chronological order: a. Soviet invasion of Afghanistan b. Fall of the Berlin Wall c. Disintegration of the Soviet Union d. Russian Revolution" | 13 | Three of the four events are NCERT's own |

**Other checks.**
- The bank's page image `data/sme-cbq/pages/all-subjects/p135.png` was read: the question, the four events, the four options, "Ans. (B) (ii), (i), (iii), (iv)" and the reason line match `question.json`. No exam year is printed on the page.
- The past-year bank gives the same order for the same four events (`political-science-ch01-q019`), with other options. Syllabus: the chapter is in the 2026-27 textbook.
- `question.json` says about 30 past-year time-order questions, 7 on Soviet events. This check found 28 questions with the word "chronological" in the subject and 7 on Soviet events: the two agree.

## 10. Words a student may not know

Meanings are plain ones, or NCERT's own words where it gives them. No fact from outside the textbook.

| Word | Meaning in one line |
|---|---|
| Chronological order | In the order of time: the oldest event first, the latest last |
| Socialist Revolution in Russia | The revolution of 1917, after which the USSR came into being. NCERT also calls it the Russian Revolution |
| USSR | Union of Soviet Socialist Republics, also called the Soviet Union |
| Communist Party | The one party that ruled the Soviet Union; no other party or opposition was allowed |
| General Secretary | The head of the Communist Party of the Soviet Union. Gorbachev became General Secretary in 1985 |
| Berlin Wall | The wall built in 1961 to separate East Berlin from West Berlin; NCERT calls it the greatest symbol of the Cold War |
| Disintegration | Breaking up into parts: in December 1991 the Soviet Union was disbanded and its republics became separate countries |
