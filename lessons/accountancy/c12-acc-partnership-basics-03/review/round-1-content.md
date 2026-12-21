# Content review · round 1 · c12-acc-partnership-basics-03

Reviewer: content-reviewer (fresh agent, not the writer). Round 1: there is no `review.md` and no earlier round, so there is nothing to carry over.

Read: `review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/accountancy/guide.md` (§1, §7), `question.json` (bank Q6 model answer and both answer tables), `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json` (0 errors, 0 warnings), `compare.json` (0 errors, 0 warnings, peers 01 and 02), `test/*/report.json`, contact sheet `test/360x640-wrong/sheet5.png`.

## 1. Re-solve (Python, exact fractions)

| Item | Recomputed | Board | Voice (hi and dev) |
|---|---|---|---|
| Loan interest 1,00,000 × 6/100 × 6/12 | 3,000 | ✓ | teen hazaar ✓ |
| Net profit 3,23,000 − 3,000 | 3,20,000 [½] | ✓ | teen lakh bees hazaar ✓ |
| Interest on capital 48,000 / 32,000 / 16,000, total | 96,000 | ✓ | adtaalis, battis, solah, chhiyaanve ✓ |
| Aarav's average period, end of month (11 + 0) ÷ 2 | 5½ months | ✓ | saadhe paanch ✓ |
| Interest on drawings: Aarav 1,20,000 × 6% × 5.5/12; Kabir 40,000 × 6% × 6/12 | 3,300; 1,200 [½]; total 4,500 | ✓ (total not written: fix 5) | ✓ |
| Salary 3,000 × 12; commission 5% of 3,20,000 | 36,000; 16,000 | ✓ | ✓ |
| Divisible profit 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 | 1,76,500 | ✓ | ✓ |
| Shares 2 : 2 : 1 | 70,600 / 70,600 / 35,300 | ✓ | ✓ |
| Appropriation A/c totals | 3,24,500 = 3,24,500 [3] | ✓ | ✓ |
| Capital A/cs credit totals | 7,18,600 / 5,18,600 / 2,87,300 | ✓ | ✓ |
| Balance c/d | 5,95,300 / 4,77,400 / 2,87,300 [2] | ✓ | ✓ |
| Marks | ½ + ½ + 3 + 2 = 6, on the bank's lines | ✓ | |

Distractors: s04 ₹ 6,000 (full year) ✓, ₹ 4,000 (8% for 6 months) ✓. s06 6 (middle) → ₹ 3,600, 6½ (beginning) → ₹ 3,900, 12 → ₹ 7,200 ✓. s08 ₹ 3,23,000 → ₹ 16,150 ✓; **₹ 1,92,500 = 3,20,000 + 4,500 − 96,000 − 36,000** (correct arithmetic, but see fix 4). s13 5,98,300 (= 5,95,300 + 3,000 loan interest) ✓, 6,01,900 (= 7,18,600 − 1,20,000 + 3,300) ✓.

All figures agree with the teachers' model answer. Every spoken amount in `dev` matches the board.

## 2. Checklist

### Blocking: correctness

- ✓ Final answer matches `question.json` (both accounts, all 14 + 8 rows, totals, closing balances).
- ✓ Every number on the board and in the voice is correct (table above).
- ✗ **Each wrong option is a real mistake and its feedback names it without giving the answer.** The options are real mistakes, but two nudges hand over the rule that picks the right option:
  - s08, option "₹ 3,23,000: the profit given", sentence 1: "…jabki Profit and Loss Account har charge pehle hi nikaal deta hai." With the right option labelled "after loan interest", this is the answer. (Fix 1.)
  - s09, option "Leave it out", sentence 1: "…firm ko jo mila, wo bhi to firm ke profit ka hissa hai." Part of profit means add: this is the answer to "add or deduct?". (Fix 2.)
- n/a Figures (none; accounts are blocks).
- ✓ Every part covered: both accounts asked are built and marked; the four working notes follow the bank.

### Blocking: the student's experience

- ✓ No ask has its answer on the board beforehand: s04 formula line appears `at: ans`; s06 "Average period" `at: ans`; s08 commission line `at: ans`; s09 divisible-profit line `at: ans` and account a1 opens only in s10; s13 dr2 and the totals are held until after the ask (checked on 360×640, frames 67 to 71).
- ✓ Sir explains before each ask (s03 teaches "loan is not capital" and "where the deed is silent, the Act speaks" before the two copies; s06 explains first and last withdrawal before the average). No ask follows another without a bridge (s08 → s09 bridge: "Ab divisible profit…").
- ✓ The student does the deciding steps: loan treatment, loan interest, average period, commission base, side of interest on drawings, closing balance (the final figure is the student's, before the totals give it away, guide §7 item 12).
- ✓ Nothing on screen is Devanagari.
- ✓ Readable at the three sizes: `report.json` shows no overflow, hidden or size changes; the 360×640 Appropriation and Capital Accounts sheet is legible (detail is the screen reviewer's).
- ✓ Nothing vanishes; accounts are held and revealed row by row.
- ✓ All three test runs finished, no errors.
- ✓ No invented year or paper: source "Competency-based question · teachers' bank"; Section 13(d), Indian Partnership Act, 1932 is as the bank writes it.

### Accountancy reviewer's list (guide §7)

1. ✓ Both accounts tally; recomputed.
2. ✓ "To" / "By" correct; Appropriation A/c has title and period. Capital Accounts have no period line: the bank's page has none (analysis note 2), accepted.
3. ✓ No charge inside the Appropriation A/c; loan interest is not in the Capital A/c.
4. ✓ 6% only for the loan where the deed is silent; deed rates used elsewhere.
5. ✓ 5½ months spoken and written alike.
6. n/a (profit covers all appropriations).
7. ✓ Commission on ₹ 3,20,000, the P&L figure.
8. n/a.
9. ✓ Indian commas, "2 : 2 : 1" with spaces, "A/c". Row wording without "A/c" follows the bank's page (analysis note 2), accepted.
10. ✓ Marks add to 6 and sit where the bank puts them.
11. ✗ (minor) Working Note 3 has no total line, yet Sir says "total saadhe chaar hazaar" and the ₹ 4,500 is carried into s09 and the account. (Fix 5.)
12. ✓ No amount given away twice; the closing-balance ask comes before the totals.
13. ✓ No ask on plain addition or narration.
14. ✓ Capital Accounts use the `partners` account block, not an 8-column table.
15. ✓ Spoken figures match the board.

### Important: quality

- ✗ **A spoken and on-screen claim is not true.** The hook card ("One line of the question decides every figure in both"), intro sentence 2 ("dono accounts ka har figure question ki ek hi line par tika hai") and end sentence 1 ("dono ka har figure ek hi line se nikla") say every figure depends on the loan line. Interest on capital (₹ 96,000), salary (₹ 36,000), interest on drawings (₹ 4,500), the opening capitals and the drawings do not. A commerce teacher would object to this. (Fix 3.)
- ✗ **A distractor pre-decides the next ask.** s08's "₹ 1,92,500: after interest, salary" already contains "+ ₹ 4,500" (interest on drawings added), so it settles s09 before s09 asks it, and the figure doesn't match its own label. (Fix 4.)
- ✗ What Sir says is on the board: s07 sentence 2, "total saadhe chaar hazaar", isn't written. Working Note 2 writes its total ("Total ₹ 96,000"); Working Note 3 doesn't. (Fix 5.) Everything else is written on the word. Over 40% of timed items are mid-sentence.
- ✓ Hinglish sounds like a teacher ("paisa udhaar diya hai, bilkul ek outsider ki tarah", "Hisaab pakka!"). Everyday English words are used (end, last, average, equal, add, deduct). One clumsy line: s05 sentence 0 has "ab" twice. (Fix 6, nit.)
- ✓ Each ask ends its scene; prompts are one short line; options are short.
- ✓ Praise is a word plus the reason. Every wrong nudge ends "phir socho" and has its own line.
- ✓ Ask kinds: two, mcq, tiles, mcq, mcq, tiles (6, inside the profile's 4 to 6). No kind repeats back to back except mcq. The correct option moves: 3rd, 2nd, 1st, 3rd, 2nd, 3rd.
- ✓ Bridges: s04 "To…" (bank and point ahead), s05 "Ab…" (next step), s07 "Ab…" (recall: same 1st October), s08 "Ab…" (next step), s09 "Ab…" (next step), s10 "To…", s13 "Ab…", s14 "To…".
- ✓ The trap is named at the read (s02: "is silent", "before"). It is told once in red (s03 praise line) and confirmed in the green check (s14).
- ✓ The copy is the board, in the bank's order, with marks beside the lines.
- ✓ Length: main path ≈ 1,175 words ≈ 511 s at the validator's 2.3 words/s. That is inside the profile's 330 to 520 s for 6 marks, but at the top. The fixes below must not add net words to the main path.

### Important: variety

- ✓ `compare.json`: no errors, no warnings.
- ✓ `style` (hook examiner, ending next-topic-link) and the ask devices are honest.
- ✓ The special interaction `two` fits: the two common wrong treatments of one line, and the answer is "neither". No slider, pick or catch is used by habit. Part titles are named for this question.
- ✓ The hook, opening, closing and real-life link differ from lessons 01 (surprise, real-life-link) and 02 (two-students hook, what-if-challenge). Lesson 02's hook also shows two students. Here the two students are an ask on a different mistake, with other names. The plan justifies this and I accept it.
- ✓ The explanation device is chosen for this question.

## Content verdict: FIX

1. **[Blocking] s08, wrong option "₹ 3,23,000: the profit given": the nudge gives the answer.** Replace sentence 1 with:
   - hi: "Tumne question ka diya hua profit hi le liya, par wo kis account ka figure hai?"
   - dev: "तुमने क्वेश्चन का दिया हुआ प्रॉफ़िट ही ले लिया, पर वो किस अकाउंट का फ़िगर है?"
   - en: "You took the profit the question gives, but which account's figure is it?"

   Keep sentence 2 ("Deed ke words dobara padho, phir socho.").
2. **[Blocking] s09, wrong option "Leave it out": the nudge gives the answer.** Replace both sentences with one:
   - hi: "Tumne ise sirf Capital Accounts ka item maana, par firm ke liye ye expense hai ya income, phir socho."
   - dev: "तुमने इसे सिर्फ़ कैपिटल अकाउंट्स का आइटम माना, पर फ़र्म के लिए ये एक्सपेंस है या इनकम, फिर सोचो।"
   - en: "You treated it only as a Capital Account item, but is it an expense or an income for the firm: think again."
3. **[Important] The "every figure" claim is false; correct it in three places and keep the word count about the same.**
   - `hook.text`: "The examiner gives ½ + ½ for the working notes and 5 marks for two accounts. One line of the question moves the profit, the commission and every share."
   - Intro sentence 2:
     - hi: "Aur net profit, commission, har share aur closing balance, sab question ki ek hi line par tike hain, chalo use saath me dhoondhte hain."
     - dev: "और नेट प्रॉफ़िट, कमीशन, हर शेयर और क्लोज़िंग बैलेंस, सब क्वेश्चन की एक ही लाइन पर टिके हैं, चलो उसे साथ में ढूँढते हैं।"
     - en: "And the net profit, the commission, every share and the closing balances all rest on one line of the question; let us find it together."
   - End sentence 1:
     - hi: "Dekha, 6 me se 5 marks do accounts par the, aur net profit se closing balance tak sab ek hi line se nikla."
     - dev: "देखा, सिक्स में से फ़ाइव मार्क्स दो अकाउंट्स पर थे, और नेट प्रॉफ़िट से क्लोज़िंग बैलेंस तक, सब एक ही लाइन से निकला।"
     - en: "You saw it: 5 of the 6 marks were on two accounts, and everything from the net profit to the closing balance came from one line."
4. **[Important] s08, distractor "₹ 1,92,500: after interest, salary" includes + ₹ 4,500 interest on drawings, which settles ask s09 in advance.** Change it to "₹ 1,88,000: after interest, salary" (3,20,000 − 96,000 − 36,000 = 1,88,000, checked). The nudge has no figure, so it stays. Also update the analysis or plan note: 5% of ₹ 1,88,000 = ₹ 9,400.
5. **[Important] s07: write what Sir says.** Add a write item after the "= ₹ 1,200" [½] line, at 2.75 (on "total saadhe chaar hazaar"): `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500` (blue, 36 characters, no mark). It matches Working Note 2's "Total ₹ 96,000" and gives the ₹ 4,500 that s09 and account a1 use.
6. **[Nit] s05 sentence 0 has "ab" twice.** Change it to:
   - hi: "To net profit ready hai, ab deed ke clauses ek-ek karke."
   - dev: "तो नेट प्रॉफ़िट रेडी है, अब डीड के क्लॉज़ेज़ एक एक करके।"

   The en line stays.

After the fixes, rerun `validate.py`, `compare.py`, `build.py` and the three tests. The main path is already ≈ 511 s against 520 s, so fixes 1 to 3 must not lengthen it (fixes 1 and 2 are off the main path).
