# Figures that cover their own labels (check C13)

Made on 21 December 2026 with `node pipeline/steps/step08_test/test.js <lesson> --wrong --size 360x640 --out <scratch folder>` on every lesson that declares `"rules": 2` (31 lessons, the two new bank lessons included). The lessons' own `test/` folders were not touched. The lessons were being edited by their workers at the same time, so this is a picture of one hour, not a final state: the test itself (`figure=N` in its last line) is the record that counts.

What the check looks for is described in `pipeline/steps/step08_test/README.md`; the rule is in `pipeline/rules/figure-guide.md`, "Nothing covers anything".

## Lessons that failed it

| Lesson | Figure | Label | Covered by | State when last run |
|---|---|---|---|---|
| business-studies/c12-bst-nature-of-mgmt-01 | project | "1" (month box) | the background of the "EFFECTIVE ✓" stamp (part `stE`, 90% opaque, so the number showed through) | fixed by its worker at 17:05 (both stamps now have their own space); passes, `figure=0` |
| business-studies/c12-bst-nature-of-mgmt-01 | project | "2", "3" (month boxes) | the words "EFFECTIVE ✓" of the stamp (part `stE`) | same |
| business-studies/c12-bst-nature-of-mgmt-01 | project | "6" (month box) | the white circle of the tick (part `flag`) | same. Under the final check this one is a note, not a failure: the number is painted over completely and cannot be seen |
| economics/c12-eco-national-income-02 | split | "?" (firm Y's bar) | the bar "sold at home: 700" (part `yhome`) drawn over it | passes, `figure=0`. Under the final check this is a note at most: the "?" is hidden completely by the solid bar. Hiding the "?" part when the bar appears is cleaner |

The other 29 lessons had no figure finding: all of Physics, Chemistry, Maths, Biology, Accountancy, History, Geography and Political Science, Business Studies 02 and 03, Economics 01 and 03, and the two bank lessons (bio-biotech-principles-01, chem-electrochemistry-01).

So at the time of writing no reshaped lesson fails C13.

## What the check does not see (look at the screens for these)

- A stamp or badge over a shape that has no text. In the Business Studies figure the "NOT EFFICIENT ✗" stamp sat on the budget box; no label was under it, so the check said nothing about it. Its worker moved it as well.
- A figure that looks childish or says nothing (clip-art people, an empty box).
- Labels closer than 6 px that do not overlap.

## Seen in passing in the same runs (not figure findings)

- The fourth option of the paper's own MCQ card is cut off at the bottom at 360×640 (the card needs a scroll): accountancy/c12-acc-partnership-basics-01, biology/c12-bio-molecular-basis-01, chemistry/c12-chem-d-block-01, economics/c12-eco-national-income-01. Accountancy 01 and Biology molecular-basis still showed it in the second run.
- accountancy/c12-acc-partnership-basics-02: the line "Total due ₹ 1,50,000, profit only ₹ 90,0…" was cut off at the bottom in the first run; clean in the second.
- A check on tappable phrases (catch asks) that someone added to `test.js` during this hour failed business-studies 01 (s02), history colonialism-countryside-01 (s04) and history kinship-caste-class-01 (s01b): "does not look like a button", "tap area under 44 px". Business Studies 01 passed again in the second run.
