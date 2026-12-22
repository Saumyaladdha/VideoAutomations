#!/usr/bin/env python3
"""Writes lesson.json for c12-bio-inheritance-01, reshaped for rules version 2 (teachers' review, 21 December 2026).
4 marks: at most 210 s of voice, 4 asks, the first within 20 s. Every ask is a step the marking scheme rewards:
(a) which fact is the evidence, (b) the X-linked test, (c) the genotypes (sort), (c) the 2/3 trap. No ask can be answered
from the screen alone (the outsider test, rules v2 R7): Sir gives the rule only after the student has answered.
The figures come from fig_pedigree.svg, fig_xtest.svg and fig_two3.svg (fig_*.py); the last two were simplified (no faces).
usage: python3 lessons/biology/c12-bio-inheritance-01/make_lesson.py"""
import json, os, re
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(name): return open(os.path.join(HERE, f'fig_{name}.svg')).read().strip()

# the pedigree: no tap spots any more (no pick ask in this lesson), so the tap areas and their attributes go
PED = fig('pedigree')
PED = re.sub(r'<rect x="\d+" y="\d+" width="52" height="52" fill="transparent"/>', '', PED)
PED = re.sub(r' data-pick="[^"]+"', '', PED)
assert 'data-pick' not in PED and 'transparent' not in PED

# ---------------- the numbers of part (c), checked here: Aa × Aa
CROSS = [a + b for a in 'Aa' for b in 'Aa']                                   # AA, Aa, aA, aa
GEN = [''.join(sorted(g)) for g in CROSS]                                     # AA, Aa, Aa, aa
assert sorted(GEN) == ['AA', 'Aa', 'Aa', 'aa']
P_AFFECTED = Fraction(GEN.count('aa'), len(GEN)); assert P_AFFECTED == Fraction(1, 4) and float(P_AFFECTED) * 100 == 25
UNAFF = [g for g in GEN if g != 'aa']
P_CARRIER = Fraction(UNAFF.count('Aa'), len(UNAFF)); assert P_CARRIER == Fraction(2, 3) and len(UNAFF) == 3
# affected children whose parents are both unaffected: II-2 (I-1, I-2) and III-1 (II-3, II-4)
AFFECTED = {'II-2': ('I-1', 'I-2'), 'III-1': ('II-3', 'II-4')}; FILLED = set(AFFECTED)
assert sum(1 for c, ps in AFFECTED.items() if not set(ps) & FILLED) == 2

# ---------------- section 1: the question card
s01 = {"id": "s01", "title": "What it asks", "say": [
    S("Marks answer ke nahi, pedigree se evidence dene ke hain.",
      "मार्क्स आंसर के नहीं, पेडिग्री से एविडेंस देने के हैं।",
      "The marks are not for the answer but for giving the evidence from the pedigree."),
], "board": [
    {"at": 0, "type": "question"},
    {"at": 0.1, "type": "mark", "target": "ar", "style": "highlight"},
    {"at": 0.5, "type": "mark", "target": "ev", "style": "highlight"},
    {"at": 0.8, "type": "mark", "target": "just", "style": "highlight"},
]}

# ---------------- part (a). Ask 1 (within 20 s): the student chooses the fact that proves "recessive".
# Sir does not state the rule first (the outsider test, rules v2 R7); each wrong option is a real mistake:
# "rare, so recessive", and the fact that belongs to part (b).
s02 = {"id": "s02", "title": "Find the evidence", "say": [
    S("Part (a): recessive ka evidence chahiye.",
      "पार्ट ए, रिसेसिव का एविडेंस चाहिए।",
      "Part (a): we need the evidence for recessive."),
    S("Pedigree ka kaunsa fact ye prove karta hai?",
      "पेडिग्री का कौनसा फ़ैक्ट ये प्रूव करता है?",
      "Which fact from the pedigree proves it?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.4, "type": "pulse", "ids": ["legend"]},
    {"at": "ans", "type": "pulse", "ids": ["II-2", "I-1", "I-2"]},
    {"at": "ok:1.1", "type": "write", "text": "If dominant: one parent would be affected", "color": "blue", "size": "sm"},
], "ask": {"kind": "mcq", "device": "why", "prompt": "Which fact proves the disorder is recessive? Tap one of the 3.", "xp": 10,
    "options": [
        {"v": "rare", "t": "Only 2 of 8 are affected", "say": [
            S("Dominant trait bhi rare ho sakta hai; affected child ke upar wali generation dekho, phir socho.",
              "डॉमिनेंट ट्रेट भी रेयर हो सकता है, अफ़ेक्टेड चाइल्ड के ऊपर वाली जनरेशन देखो, फिर सोचो।",
              "A dominant trait can be rare too; look at the generation above an affected child, think again."),
        ]},
        {"v": "parents", "t": "II-2 affected, parents are not", "ok": True, "say": [
            S("Ekdum sahi!", "एकदम सही!", "Exactly right!"),
            S("Dominant hota, to II-2 ka ek parent zaroor affected hota.",
              "डॉमिनेंट होता, तो टू टू का एक पेरेंट ज़रूर अफ़ेक्टेड होता।",
              "Were it dominant, one parent of II-2 would certainly be affected."),
        ]},
        {"v": "sexes", "t": "A son and a daughter affected", "say": [
            S("Ye fact part (b) ka hai; yahan affected child ke upar wali generation dekho, phir socho.",
              "ये फ़ैक्ट पार्ट बी का है, यहाँ अफ़ेक्टेड चाइल्ड के ऊपर वाली जनरेशन देखो, फिर सोचो।",
              "That fact belongs to part (b); here look at the generation above an affected child, think again."),
        ]},
    ],
    "hint": [
        S("Affected child ke parents ke symbols dekho.",
          "अफ़ेक्टेड चाइल्ड के पेरेंट्स के सिंबल्स देखो।",
          "Look at the symbols of an affected child's parents."),
    ]}}

s03 = {"id": "s03", "title": "Write (a)", "say": [
    S("III-1 me bhi yahi pattern hai: dono parents unaffected.",
      "थ्री वन में भी यही पैटर्न है, दोनों पेरेंट्स अनअफ़ेक्टेड।",
      "III-1 shows the same pattern: both parents are unaffected."),
    S("Aise unaffected parents carriers hote hain.",
      "ऐसे अनअफ़ेक्टेड पेरेंट्स कैरियर्स होते हैं।",
      "Such unaffected parents are carriers."),
    S("To (a) me likho Recessive, aur evidence me logon ke naam.",
      "तो पार्ट ए में लिखो रिसेसिव, और एविडेंस में लोगों के नाम।",
      "So in (a) write Recessive, and name the people in the evidence."),
], "board": [
    {"at": 0.3, "type": "pulse", "ids": ["III-1"]},
    {"at": 0.65, "type": "pulse", "ids": ["II-3", "II-4"]},
    {"at": 2.3, "type": "point", "n": "(a)", "head": "Recessive", "mark": "1",
     "text": "II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected. So the parents must be carriers."},
]}

# ---------------- part (b). Ask 2: the X-linked test on the family. The rule (a daughter gets her father's only X) is not said
# or drawn before the ask: it is what the student must bring. It is drawn and written after the answer.
s04 = {"id": "s04", "title": "Test X-linked", "say": [
    S("Part (b): maan lo gene X chromosome par hai.",
      "पार्ट बी, मान लो जीन एक्स क्रोमोसोम पर है।",
      "Part (b): suppose the gene is on the X chromosome."),
    S("Tab affected daughter II-2 ke kis relative ko affected hona hi padta?",
      "तब अफ़ेक्टेड डॉटर टू टू के, किस रिलेटिव को अफ़ेक्टेड होना ही पड़ता?",
      "Then which relative of the affected daughter II-2 would have to be affected?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.5, "type": "status", "text": "Test: suppose the recessive gene is on X", "tone": "amber"},
    {"at": 1.3, "type": "pulse", "ids": ["II-2"]},
    {"at": "ans", "type": "show", "ids": ["ring-II-2", "ring-I-1"]},
    {"at": "ok:1.5", "type": "status", "text": "If X-linked: father I-1 would be affected", "tone": "amber"},
], "ask": {"kind": "tiles", "device": "what-if", "prompt": "Gene on X: which relative of II-2 must be affected? Tap one of the 3.", "xp": 10,
    "options": [
        {"v": "mother", "t": "mother", "say": [
            S("Mother do X se carrier reh sakti hai; ek hi X kiske paas hai, phir socho.",
              "मदर दो एक्स से कैरियर रह सकती है, एक ही एक्स किसके पास है, फिर सोचो।",
              "With two X chromosomes a mother can stay a carrier; who has only one X, think again."),
        ]},
        {"v": "father", "t": "father", "ok": True, "say": [
            S("Shabaash!", "शाबाश!", "Well done!"),
            S("II-2 ka ek X father se aaya, to I-1 affected hote.",
              "टू टू का एक एक्स फ़ादर से आया, तो वन वन अफ़ेक्टेड होते।",
              "One X of II-2 came from her father, so I-1 would be affected."),
        ]},
        {"v": "brother", "t": "brother", "say": [
            S("Brother ko father se Y milta hai, X nahi; II-2 ke parents dekho, phir socho.",
              "ब्रदर को फ़ादर से वाई मिलता है, एक्स नहीं, टू टू के पेरेंट्स देखो, फिर सोचो।",
              "A brother gets a Y from the father, not an X; look at II-2's parents, think again."),
        ]},
    ],
    "hint": [
        S("Daughter ke dono X kis kis se aate hain?",
          "डॉटर के दोनों एक्स, किस किस से आते हैं?",
          "From whom do a daughter's two X chromosomes come?"),
    ]}}

s05 = {"id": "s05", "title": "Write (b)", "say": [
    S("Daughter ko ek X hamesha father se milta hai.",
      "डॉटर को एक एक्स, हमेशा फ़ादर से मिलता है।",
      "A daughter always gets one X from her father."),
    S("Par pedigree me I-1 unaffected hain, to gene X par nahi.",
      "पर पेडिग्री में वन वन अनअफ़ेक्टेड हैं, तो जीन एक्स पर नहीं।",
      "But in the pedigree I-1 is unaffected, so the gene is not on the X."),
    S("To (b) me likho Autosomal, aur X-linked wala reason bhi.",
      "तो पार्ट बी में लिखो ऑटोसोमल, और एक्स लिंक्ड वाला रीज़न भी।",
      "So in (b) write Autosomal, and the X-linked reason too."),
], "board": [
    {"at": 0.15, "type": "draw", "fig": "xtest", "caption": "A daughter always gets her father's only X"},
    {"at": 1.3, "type": "pulse", "ids": ["I-1"]},
    {"at": 1.6, "type": "status", "text": "I-1 is unaffected, so not X-linked", "tone": "green"},
    {"at": 2.3, "type": "point", "n": "(b)", "head": "Autosomal", "mark": "1",
     "text": "The affected daughter II-2 has an unaffected father (I-1). In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected."},
]}

# Once the genotypes are written on the pedigree (after the sort) no person is pulsed any more: a pulsing symbol grows with its
# number and would touch the genotype written under it (nothing in a figure covers anything else).
# ---------------- part (c). Ask 3: the genotypes, sorted by the student (the lesson's one panel ask).
# No genotype is on the pedigree before the sort; Sir gives only the symbols A and a.
s06 = {"id": "s06", "title": "The genotypes", "say": [
    S("Part (c) me pehle genotypes chahiye.",
      "पार्ट सी में पहले जीनोटाइप्स चाहिए।",
      "Part (c) first wants the genotypes."),
    S("A normal allele hai, small a thalassemia allele.",
      "कैपिटल ए नॉर्मल अलील है, स्मॉल ए थैलेसीमिया अलील।",
      "A is the normal allele, a is the thalassemia allele."),
    S("Family ke har person ka genotype kya hoga?",
      "फ़ैमिली के हर पर्सन का जीनोटाइप क्या होगा?",
      "What is the genotype of each person of the family?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.02, "type": "hide", "ids": ["ring-II-2", "ring-I-1"]},
    {"at": 1.2, "type": "status", "text": "A = normal allele · a = thalassemia allele", "tone": "blue"},
    {"at": "ans", "type": "show", "ids": ["g-I-1", "g-I-2", "g-II-2", "g-II-3", "g-II-4", "g-III-1", "g-II-1"]},
], "ask": {"kind": "sort", "device": "next-step", "prompt": "Put each person in the box of their genotype", "xp": 10,
    "bins": ["aa", "Aa", "AA or Aa"],
    "cards": [
        {"t": "II-3", "bin": 1, "say": [
            S("II-3 unaffected hai, par uska son III-1 affected hai, phir socho.",
              "टू थ्री अनअफ़ेक्टेड है, पर उसका सन थ्री वन अफ़ेक्टेड है, फिर सोचो।",
              "II-3 is unaffected, but his son III-1 is affected, think again."),
        ]},
        {"t": "III-1", "bin": 0, "say": [
            S("III-1 pedigree me filled square hai, yaani affected, phir socho.",
              "थ्री वन पेडिग्री में फ़िल्ड स्क्वेयर है, यानी अफ़ेक्टेड, फिर सोचो।",
              "III-1 is a filled square in the pedigree, that is, affected, think again."),
        ]},
        {"t": "I-1", "bin": 1, "say": [
            S("I-1 unaffected hai, par uski daughter II-2 affected hai, phir socho.",
              "वन वन अनअफ़ेक्टेड है, पर उसकी डॉटर टू टू अफ़ेक्टेड है, फिर सोचो।",
              "I-1 is unaffected, but his daughter II-2 is affected, think again."),
        ]},
        {"t": "II-1", "bin": 2, "say": [
            S("II-1 ka koi affected child nahi dikhta; kya ek hi genotype pakka hai, phir socho.",
              "टू वन का कोई अफ़ेक्टेड चाइल्ड नहीं दिखता, क्या एक ही जीनोटाइप पक्का है, फिर सोचो।",
              "No affected child of II-1 is shown; is one genotype really certain, think again."),
        ]},
        {"t": "II-4", "bin": 1, "say": [
            S("II-4 ke son III-1 ko ek a usi se mila, phir socho.",
              "टू फ़ोर के सन थ्री वन को, एक स्मॉल ए उसी से मिला, फिर सोचो।",
              "II-4's son III-1 got one a from her, think again."),
        ]},
    ],
    "ok_say": [
        S("Badhiya!", "बढ़िया!", "Good!"),
        S("Jo carrier hai wo heterozygous hai, aur affected homozygous recessive.",
          "जो कैरियर है वो हेटेरोज़ाइगस है, और अफ़ेक्टेड होमोज़ाइगस रिसेसिव।",
          "A carrier is heterozygous (Aa), and an affected person is homozygous recessive (aa)."),
    ],
    "hint": [
        S("Affected child ke unaffected parents carriers hote hain.",
          "अफ़ेक्टेड चाइल्ड के अनअफ़ेक्टेड पेरेंट्स, कैरियर्स होते हैं।",
          "The unaffected parents of an affected child are carriers."),
    ]}}

s07 = {"id": "s07", "title": "Write the genotypes", "say": [
    S("Copy me teeno genotypes ek line me, reason bracket me.",
      "कॉपी में तीनों जीनोटाइप्स एक लाइन में, रीज़न ब्रैकेट में।",
      "In the copy, all three genotypes in one line, the reason in a bracket."),
], "board": [
    {"at": 0.3, "type": "point", "n": "(c)", "head": "I-1 = Aa; II-3 = Aa; II-4 = Aa", "mark": "1",
     "text": "(both are unaffected but have an affected son, III-1 = aa)"},
]}

# the cross, written by Sir row by row: the easy half mark, no ask
s08 = {"id": "s08", "title": "The next child", "say": [
    S("Ab next child: II-3 cross II-4, yaani carrier cross carrier.",
      "अब नेक्स्ट चाइल्ड, टू थ्री क्रॉस टू फ़ोर, यानी कैरियर क्रॉस कैरियर।",
      "Now the next child: II-3 × II-4, that is, carrier × carrier."),
    S("Har parent ke gametes A aur a; square me chaar combinations.",
      "हर पेरेंट के गैमीट्स कैपिटल ए और स्मॉल ए, स्क्वेयर में चार कॉम्बिनेशन्स।",
      "Each parent's gametes are A and a; the square has four combinations."),
    S("Ratio: 1 AA, 2 Aa, 1 aa.",
      "रेशियो, वन कैपिटल ए कैपिटल ए, टू कैपिटल ए स्मॉल ए, वन स्मॉल ए स्मॉल ए।",
      "The ratio: 1 AA : 2 Aa : 1 aa."),
    S("Affected sirf aa hai, to chance 1/4, yaani 25 percent.",
      "अफ़ेक्टेड सिर्फ़ स्मॉल ए स्मॉल ए है, तो चांस वन बाय फ़ोर, यानी ट्वेंटी फ़ाइव परसेंट।",
      "Only aa is affected, so the chance is 1/4, that is 25 per cent."),
], "board": [
    {"at": 0, "type": "heading", "text": "The next child of II-3 and II-4"},
    {"at": 0.6, "type": "table", "id": "px", "title": "II-3 (Aa) × II-4 (Aa)", "cols": ["Gametes", "A", "a"], "hold": True,
     "rows": [["A", GEN[0], GEN[1]], ["a", GEN[2], GEN[3]]], "foot": "AA, Aa: unaffected · aa: affected"},
    {"at": 1.3, "type": "reveal", "ref": "px", "rows": [0]},
    {"at": 1.65, "type": "reveal", "ref": "px", "rows": [1]},
    {"at": 2.4, "type": "write", "wrap": True, "color": "green", "mark": "½",
     "text": "Aa × Aa → 1 AA : 2 Aa : 1 aa, so the probability of an affected child = {%d/%d} (25%%)." % (P_AFFECTED.numerator, P_AFFECTED.denominator)},
    {"at": 3.3, "type": "status", "text": "aa: 1 cell of 4", "tone": "red"},
]}

# Ask 4: the trap of the question. The square on the board gives 2 of 4; the student must drop the aa cell himself
s09 = {"id": "s09", "title": "Is II-1 a carrier?", "say": [
    S("Ab II-1: wo bhi do carriers ka child hai, wahi square.",
      "अब टू वन, वो भी दो कैरियर्स का चाइल्ड है, वही स्क्वेयर।",
      "Now II-1: he too is a child of two carriers, the same square."),
    S("To II-1 ke carrier hone ka chance kitna hai?",
      "तो टू वन के कैरियर होने का चांस कितना है?",
      "So what is the chance that II-1 is a carrier?"),
], "board": [
    {"at": 0, "type": "heading", "text": "Is II-1 a carrier?"},
    {"at": 0.75, "type": "status", "text": "I-1 × I-2 is also Aa × Aa", "tone": "blue"},
    {"at": "ok:1.3", "type": "status", "text": "II-1 is not aa: count 3 cells, not 4", "tone": "red"},
], "ask": {"kind": "mcq", "device": "compute", "prompt": "The probability that II-1 is a carrier is… Tap one of the 4.", "xp": 10,
    "options": [
        {"v": "third", "t": "{1/3}", "say": [
            S("Teen cells sahi hain; square me carrier genotype kaunsa hai, phir socho.",
              "तीन सेल्स सही हैं, स्क्वेयर में कैरियर जीनोटाइप कौनसा है, फिर सोचो।",
              "Three cells is right; which genotype in the square is the carrier, think again."),
        ]},
        {"v": "half", "t": "{1/2}", "say": [
            S("Kya chaaron cells II-1 ke liye possible hain, pedigree me uska symbol dekho, phir socho.",
              "क्या चारों सेल्स टू वन के लिए पॉसिबल हैं, पेडिग्री में उसका सिंबल देखो, फिर सोचो।",
              "Check whether all four cells are possible for II-1: look at his symbol in the pedigree, think again."),
        ]},
        {"v": "two3", "t": "{2/3}", "ok": True, "say": [
            S("Zabardast!", "ज़बरदस्त!", "Excellent!"),
            S("II-1 unaffected hai, to aa cell count nahi hota.",
              "टू वन अनअफ़ेक्टेड है, तो स्मॉल ए स्मॉल ए सेल काउंट नहीं होता।",
              "II-1 is unaffected, so the aa cell is not counted."),
        ]},
        {"v": "three4", "t": "{3/4}", "say": [
            S("Ye unaffected hone ka chance hai; pedigree me II-1 pehle se unaffected hai, phir socho.",
              "ये अनअफ़ेक्टेड होने का चांस है, पेडिग्री में टू वन पहले से अनअफ़ेक्टेड है, फिर सोचो।",
              "That is the chance of being unaffected; in the pedigree II-1 is already unaffected, think again."),
        ]},
    ],
    "hint": [
        S("Pedigree me II-1 ka symbol dekho: kya wo aa ho sakta hai?",
          "पेडिग्री में टू वन का सिंबल देखो, क्या वो स्मॉल ए स्मॉल ए हो सकता है?",
          "Look at II-1's symbol in the pedigree: can he be aa?"),
    ]}}

s10 = {"id": "s10", "title": "Why 2/3", "say": [
    S("Square me dekho: aa cell cut gaya, teen cells bache.",
      "स्क्वेयर में देखो, स्मॉल ए स्मॉल ए सेल कट गया, तीन सेल्स बचे।",
      "Look at the square: the aa cell is struck out, three cells remain."),
    S("Unme do carriers hain, to chance 2/3; reason ke saath likho.",
      "उनमें दो कैरियर्स हैं, तो चांस टू बाय थ्री, रीज़न के साथ लिखो।",
      "Two of them are carriers, so the chance is 2/3; write it with the reason."),
], "board": [
    {"at": 0, "type": "fig", "fig": "two3", "size": "l"},
    {"at": 0.05, "type": "show", "ids": ["c00", "c01", "c10", "c11"]},
    {"at": 0.45, "type": "show", "ids": ["cut"]},
    {"at": 0.6, "type": "show", "ids": ["why"]},
    {"at": 0.8, "type": "show", "ids": ["left"]},
    {"at": 1.4, "type": "show", "ids": ["ans"]},
    {"at": 1.55, "type": "write", "wrap": True, "color": "green", "mark": "½",
     "text": "II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross; probability of being a carrier = {%d/%d}." % (P_CARRIER.numerator, P_CARRIER.denominator)},
]}

L = {
    "id": "c12-bio-inheritance-01", "rules": 2, "class": 12, "subject": "Biology", "chapter": "Principles of Inheritance and Variation",
    "topic": "Pedigree analysis", "title": "Reading a thalassemia pedigree", "marks": 4,
    "pattern": "graph-or-data-interpretation", "format": "case",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "surprise", "opening": "work-backwards", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
    "question": {
        "text": "Thalassemia is an [[ar|autosome-linked recessive]] blood disease in which reduced synthesis of α or β globin chains leads to formation of abnormal haemoglobin and anaemia. The pedigree below shows the inheritance of this disorder in a family.",
        "parts": ["(a) Is the disorder dominant or recessive? Give [[ev|one evidence from the pedigree]]. [1]",
                  "(b) Is it autosomal or X-linked? [[just|Justify using the pedigree]]. [1]",
                  "(c) Write the genotypes of I-1, II-3 and II-4. What is the probability that the [[next|next child]] of II-3 and II-4 will be affected? What is the probability that [[car|II-1 is a carrier]]? [2]"],
        "figure": "pedigree"},
    "hook": {"title": "Class 12 · Inheritance and Variation · 4 marks",
             "text": "The stem already says autosomal and recessive. The 4 marks are for proving it from the pedigree."},
    "intro": [
        S("Is question ke stem me answer likha hai: autosomal recessive.",
          "इस क्वेश्चन के स्टेम में आंसर लिखा है, ऑटोसोमल रिसेसिव।",
          "The stem of this question already gives the answer: autosomal recessive."),
    ],
    "parts": [
        {"key": "a", "label": "(a)", "title": "Dominant or recessive", "marks": 1},
        {"key": "b", "label": "(b)", "title": "Autosomal or X-linked", "marks": 1},
        {"key": "c", "label": "(c)", "title": "Genotypes and two chances", "marks": 2,
         "carry": ["From (a): parents of II-2, III-1 = carriers"],
         "say": [S("Part (a) se: II-2 aur III-1 ke parents carriers hain.",
                   "पार्ट ए से, टू टू और थ्री वन के पेरेंट्स कैरियर्स हैं।",
                   "From part (a): the parents of II-2 and of III-1 are carriers.")]},
    ],
    "figures": {"pedigree": PED, "xtest": fig('xtest'), "two3": fig('two3')},
    "sections": [
        {"id": "case", "title": "The family", "scenes": [s01]},
        {"id": "a", "part": "a", "title": "(a) Dominant or recessive?", "scenes": [s02, s03]},
        {"id": "b", "part": "b", "title": "(b) Autosomal or X-linked?", "scenes": [s04, s05]},
        {"id": "c1", "part": "c", "title": "(c) Genotypes and the next child", "scenes": [s06, s07, s08, s09]},
        {"id": "c3", "part": "c", "title": "(c) Why 2/3", "scenes": [s10]},
    ],
    "remember": ["Unaffected child of Aa × Aa: carrier = {2/3}, not {1/2}", "Evidence means people: II-2, I-1, I-2"],
    "words": [
        ["Thalassemia", "An inherited blood disease in which one of the globin chains of haemoglobin is made at a reduced rate.", "The disorder traced in this family."],
        ["Pedigree", "A family tree that shows who has a trait, generation by generation.", "The figure of this question: three generations, eight people."],
        ["Affected / unaffected", "Shows the disorder (filled symbol) / does not show it (open symbol).", "The legend under the pedigree shows both symbols."],
        ["I-1, II-3", "How a person is named in a pedigree: the generation in Roman numerals, then the number from the left.", "II-2 is the second person of generation II."],
        ["Autosome", "Any chromosome other than the sex chromosomes X and Y.", "Part (b) asks whether the gene is on an autosome or on the X."],
        ["X-linked", "The gene lies on the X chromosome, so its inheritance differs in sons and daughters.", "Part (b) tests this idea on the family."],
        ["Recessive", "An allele that shows only when both copies are the recessive one.", "The stem calls thalassemia recessive; part (a) asks for the evidence."],
        ["Carrier", "An unaffected person who has one copy of the recessive allele and can pass it on (heterozygous).", "Part (c) asks the chance that one unaffected son is a carrier."],
        ["Genotype", "The pair of alleles a person has for a gene, such as AA, Aa or aa.", "Part (c) asks the genotypes of I-1, II-3 and II-4."],
    ],
    "end": {"title": "One square, two chances", "answer": True,
            "card": "Unaffected child of Aa × Aa: 3 cells, not 4",
            "say": [
                S("Yaad rakho: unaffected child ka carrier chance 2/3 hai, 1/2 nahi.",
                  "याद रखो, अनअफ़ेक्टेड चाइल्ड का कैरियर चांस टू बाय थ्री है, वन बाय टू नहीं।",
                  "Remember: for an unaffected child, the carrier chance is 2/3, not 1/2."),
                S("Evidence me logon ke naam likho.",
                  "एविडेंस में लोगों के नाम लिखो।",
                  "In the evidence, write the people's names."),
            ],
            "remember_at": [0.5, 1.4]},
}

if __name__ == '__main__':
    out = os.path.join(HERE, 'lesson.json')
    json.dump(L, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', os.path.relpath(out))
