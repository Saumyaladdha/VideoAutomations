# Variety: what changes from lesson to lesson, and what never does

A student who watches ten lessons should feel ten different questions, not one template with new numbers. At the same time, the player, Sir and the habits he builds should feel familiar from the first lesson to the last. This guide says which is which.

The ledger `lessons/VARIETY.md` shows what every lesson has used, and what is least used. The planner reads it before planning, and `compare.py` (through `variety.py`) checks every lesson against the whole library.

## What stays the same in every lesson (on purpose)

| Fixed | Why |
|---|---|
| The player: look, controls, question screen, "Solve with Sir", end card | Students learn it once; a new layout every time would cost attention |
| Sir: one voice, Hinglish speech, everything on screen in English | He is the same teacher in every lesson |
| One continuous board, the figure pinned, part headings | The physics-coach model the lessons are built on |
| Teach before every ask; a bridge after every answer | The teaching method itself |
| Praise with a reason; a wrong answer gets a nudge that ends in "phir socho" (or "phir dekho", "ek baar aur socho") | His habit; students learn to try again |
| An exam write-up near the end, and 2–3 points to remember | PYQ lessons are about marks; *how* the write-up is done varies (below) |
| The physics: the mark steps, the numbers, the trap | The question decides them, not us |

## What must change (choose from the menus)

Every `lesson.json` declares its choices in `style` and gives every ask a `device` (see `schema.md`). Pick what fits the question best among the **least used** options in the ledger.

**Hook**: the idea on the question screen and in Sir's intro (`style.hook`)

| id | idea |
|---|---|
| trap | one step or one word decides the marks |
| common-mistake | most students write X; see why it is wrong |
| predict | guess the answer before solving |
| real-life | a real scene the question explains (a fuse, a rainbow, a magnifier) |
| surprise | a result that sounds wrong but is right ("adding a resistor lowers the resistance") |
| two-students | two answers disagree: who is right? |
| examiner | how the examiner splits the marks |
| speed | it can be done in three lines |

**Opening**: what happens right after "Solve with Sir" (`style.opening`)

| id | idea |
|---|---|
| read-and-mark | read the question, mark the givens |
| draw-first | sketch the set-up before any number |
| predict-first | the student guesses in the first scenes |
| work-backwards | start from what is asked |
| recall-first | a quick recall ask of the idea |
| wrong-answer-first | show a typical wrong solution; find the error |
| real-scene-first | start from the real-life picture |

**Skeleton**: the order of the parts (`style.skeleton`). Part titles are named for this question, not "Read … Write in exam" every time.

| id | parts |
|---|---|
| explain-then-solve | read, the idea, solve, write |
| predict-test | predict, test it, explain, solve, write |
| mistake-fix | a wrong answer, find the error, solve it right, write |
| backwards | what is asked, what we need, find it, write |
| explore-rule | play with the figure, spot the rule, apply it, write |
| two-ways | solve one way, check another way, write |
| build-up | the simplest case, add one thing, the real question, write |

**Exam write-up**: how the answer is written the exam way (`style.exam`)

| id | how |
|---|---|
| sir-dictates | Sir writes the exam lines with ticks |
| marks-table | the marks split is shown; the student picks the missing step |
| fill-the-gap | the student completes one line (tiles) |
| spot-missing-step | a sample answer misses a step: which one? (mcq) |
| student-orders | the student puts the lines in order (needs the new "order" ask: not built yet) |

**Ending**: what Sir leaves the student with (`style.ending`)

| id | idea |
|---|---|
| recap-trap | remember the trap |
| real-life-link | where you see this around you |
| what-if-challenge | a variant to try yourself ("what if A were 45°?") |
| next-topic-link | where this idea comes again |
| exam-tip | how to present it for full marks |

**Device**: the teaching move behind each ask (`ask.device`). The ask *kind* is the widget, and the device is what the student actually does with it. The same widget can carry different devices, so a slider can mean exploring, estimating first or "what if".

| device | what the student does | suits |
|---|---|---|
| next-step | chooses the next step | mcq, tiles |
| choose-formula | picks the law or formula | mcq, tiles |
| compute | does the calculation | tiles, mcq |
| spot-the-slip | catches a slip Sir makes on purpose | mcq, catch |
| trap-word | finds the word that decides the answer | catch |
| given-or-asked | sorts what is given from what is asked | catch, mcq |
| where-on-figure | taps the place on the figure | pick |
| predict-then-see | guesses, then Sir shows it | mcq, pick, slider |
| explore-by-moving | moves a value and watches | slider |
| estimate-first | estimates before calculating | slider, mcq, tiles |
| what-if | says what happens when one value changes | mcq, tiles, slider, pick |
| why | chooses the reason | mcq |
| units-or-sign | chooses the unit or the sign | mcq, tiles |
| compare-answers | judges two students' answers | two, mcq |
| be-the-examiner | marks a student's copy line by line | examine |
| order-the-copy | writes the exam answer by putting the lines in order | order |
| build-it | builds the set-up and sees the result live | circuit |
| confidence-bet | says how sure they are before the answer is checked | mcq with bet |
| quick-recall | answers fast true/false cards | lightning |

`next-step`, `choose-formula` and `compute` are **staples**: every numerical needs them, so they may repeat. The others are **special**. Spread them across lessons.

## Ask kinds: when each one fits

| kind | use it when | do not use it when |
|---|---|---|
| mcq | a decision with real-mistake options | the options are silly or the answer is obvious |
| tiles | a value, a unit, a short formula | a free-text answer is needed |
| pick | the answer is a *place*: a branch, a ray, a region, a point | the figure is only decoration |
| catch | the trap is a word in the question, or a slip on the board | there is no trap word or slip |
| slider | a quantity changes continuously AND moving it shows something a formula would not (minimum deviation, the image moving with the object, current against resistance, the critical angle) | it only re-checks a number already computed, or decorates; never as a habit |
| examine | a classic slip students make (forgot to flip, stopped at the wrong quantity, sign error): they find it in someone else's copy | the mistake is too obvious to need a hunt |
| order | the exam write-up has a real order (given → formula → values → answer with unit) | the lines could go in any order |
| sort | the question hides what is given and what is asked, or quantities belong in groups (vector / scalar, real / virtual) | there is only one thing to sort |
| estimate | the answer has a sensible range and a quick reason gets close (current, focal length, speed) | the number cannot be reasoned about before the formula |
| circuit | resistor combinations: series against parallel, "make the current X" | there is no choice of arrangement in the question |
| aim | prism deviation (and later lenses, critical angle): direct manipulation shows the rule | a simple slider says the same |
| two | two common wrong answers exist; best when the answer is "neither" or "both" | only one mistake is common |
| lightning | the end of a lesson: 3 to 5 key facts as true/false | in the middle of solving |
| mcq + bet | a formula or rule students half-remember: confidence matters | an easy check |

**Every lesson has its own signature.** At least one ask is a signature interaction (pick, catch, slider, examine, order, sort, estimate, circuit, aim, two, lightning or a bet), chosen because it teaches this question. Its set of signature kinds must differ from the last two lessons made, and in a chapter a signature kind never appears in two lessons in a row.

**Budgets across the whole library:**
- **slider, examine, order, sort, estimate, circuit, aim, two, lightning, bet:** each in at most 1 of every 3 lessons;
- **pick and catch:** in at most 1 of every 2;
- **every special device:** in at most half the lessons;
- **each hook:** at most 1 in 3;
- **each opening, skeleton, exam form and ending:** at most 1 in 2.

**Within one chapter:**
- a special kind (pick, catch, slider) never appears in two lessons in a row;
- a lesson never repeats another lesson's hook, opening, skeleton, exam form or ending. In a chapter of 6+ lessons this compares with the last 3.

**Words:**
- no praise opener twice in one lesson ("Sahi pakda!" twice was found in c10);
- no opener in more than half the lessons;
- at most one bare "X = ?" prompt per lesson. Otherwise say what is being decided ("Which law gives I?").

## What the scripts enforce

`compare.py` runs `variety.py` on every lesson.

**Errors** (the lesson must change):
- a choice is missing or not on a menu;
- within a chapter, the same hook, opening, skeleton, exam form or ending as another lesson;
- the same special kind as the chapter's previous lesson;
- a special kind far over its budget.

**Warnings** (the planner writes the reason in `plan.md`, and reviewers check it):
- the same choices as one of the last two lessons made;
- a choice over its budget;
- a device that does not suit its kind;
- repeated praise openers;
- more than one bare "X = ?" prompt;
- the same first and last part titles as a recent lesson.

## What we cannot do (the limits)

1. **Fourteen ask kinds** (mcq, tiles, pick, catch, slider, examine, order, sort, estimate, circuit, aim, two, lightning, and the bet on any mcq). Some are topic tools: `circuit` is for resistor combinations and `aim` for a prism. A new topic tool (a lens, a mirror, a graph to sketch) is new player work in `pipeline/player/asks.js`, plus a test in `pipeline/tests/all-asks/`.
2. **The physics fixes some things.** A numerical always ends with a calculation, and the mark steps come from the marking scheme. Those repeat by nature; we vary *how* the student reaches them.
3. **Fit beats variety.** If only one device really teaches the point (for example, the slider for minimum deviation), use it, keep it inside the budget elsewhere, and give the reason in `plan.md`. Never make the teaching worse just to be different.
4. **Big chapters.** The menus have 5–8 options each, so a chapter with many questions will reuse some. The rule then becomes "different from the chapter's last three".
5. **One teacher.** Sir's voice and his short Hinglish praise words ("Bilkul!", "Sahi pakda!") will recur; we limit them, we do not ban them.
6. **The two examples share one template** (both trap · read-and-mark · explain-then-solve · sir-dictates · recap-trap). They were made before this guide. Changing one means new voice lines and a new video.
