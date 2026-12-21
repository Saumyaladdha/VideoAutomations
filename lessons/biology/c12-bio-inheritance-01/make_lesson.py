#!/usr/bin/env python3
"""Writes lesson.json for c12-bio-inheritance-01 (run from the project root). The pedigree SVG comes from fig_pedigree.svg (fig_pedigree.py)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
SVG = open(os.path.join(D, 'fig_pedigree.svg')).read().strip()
XTEST = open(os.path.join(D, 'fig_xtest.svg')).read().strip()   # visual rework: fig_xtest.py
TWO3 = open(os.path.join(D, 'fig_two3.svg')).read().strip()     # visual rework: fig_two3.py

def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}

question = {
    "text": "Thalassemia is an [[ar|autosome-linked recessive]] blood disease in which reduced synthesis of α or β globin chains leads to formation of abnormal haemoglobin and anaemia. The pedigree below shows the inheritance of this disorder in a family.",
    "parts": [
        "(a) Is the disorder dominant or recessive? Give [[ev|one evidence from the pedigree]]. [1]",
        "(b) Is it autosomal or X-linked? [[just|Justify using the pedigree]]. [1]",
        "(c) Write the genotypes of I-1, II-3 and II-4. What is the probability that the [[next|next child]] of II-3 and II-4 will be affected? What is the probability that [[car|II-1 is a carrier]]? [2]",
    ],
    "figure": "pedigree",
}

intro = [
    S("Ek family, teen generations, aur do bachche thalassemia se affected.",
      "एक फ़ैमिली, तीन जनरेशन्स, और दो बच्चे थैलेसीमिया से अफ़ेक्टेड।",
      "One family, three generations, and two children affected by thalassemia."),
    S("Interesting baat ye hai ki dono ke parents bilkul theek hain.",
      "इंटरेस्टिंग बात ये है, कि दोनों के पेरेंट्स बिल्कुल ठीक हैं।",
      "The interesting part: the parents of both children are perfectly healthy."),
    S("Chalo, iska raaz pedigree se nikalte hain.",
      "चलो, इसका राज़ पेडिग्री से निकालते हैं।",
      "Let's find the secret in the pedigree."),
]

# ---------------- section 1: the case, told as a story; the deciding phrases are highlighted as Sir says them (visual-first.md 1)
s01 = {"id": "s01", "title": "The case", "say": [
    S("Card me likha hai autosome-linked recessive, aur marks pedigree se evidence ke hain.",
      "कार्ड में लिखा है ऑटोसोम लिंक्ड रिसेसिव, और मार्क्स पेडिग्री से एविडेंस के हैं।",
      "The card says autosome-linked recessive, and the marks are for evidence from the pedigree."),
], "board": [
    {"at": 0, "type": "question"},
    {"at": 0.4, "type": "mark", "target": "ar", "style": "highlight"},
    {"at": 0.8, "type": "mark", "target": "ev", "style": "highlight"},
    {"at": 0.92, "type": "mark", "target": "just", "style": "highlight"},
]}

# ---------------- section 2: the opening game, a true/false blitz on the family (replaces Sir reading the pedigree aloud)
s02 = {"id": "s02", "title": "True or false?", "say": [
    S("Ab pedigree dekho, aur fatafat batao: ye baatein true hain ya false?",
      "अब पेडिग्री देखो, और फटाफट बताओ, ये बातें ट्रू हैं या फ़ॉल्स?",
      "Now look at the pedigree and quickly say: are these true or false?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.5, "type": "pulse", "ids": ["legend"]},
    {"at": "ok:1.3", "type": "status", "text": "Filled symbol = affected: II-2, III-1", "tone": "blue"},
    {"at": "ok:1.5", "type": "pulse", "ids": ["II-2", "III-1"]},
], "ask": {"kind": "lightning", "device": "quick-recall", "prompt": "True or false? Look at the pedigree.", "seconds": 20,
    "cards": [
        {"t": "A filled symbol means affected.", "true": True},
        {"t": "II-2 is an affected son.", "true": False},
        {"t": "Both parents of II-2 are unaffected.", "true": True},
        {"t": "III-1 is an affected male.", "true": True},
        {"t": "II-4 is a child of I-1 and I-2.", "true": False},
    ],
    "ok_say": [
        S("Zabardast!", "ज़बरदस्त!", "Brilliant!"),
        S("Do affected bachche, II-2 daughter aur III-1 son, aur dono ke parents unaffected: yahi is case ki chaabi hai.",
          "दो अफ़ेक्टेड बच्चे, टू टू डॉटर और थ्री वन सन, और दोनों के पेरेंट्स अनअफ़ेक्टेड, यही इस केस की चाबी है।",
          "Two affected children, II-2 a daughter and III-1 a son, and both have unaffected parents: that is the key to this case."),
    ]}}

s03 = {"id": "s03", "title": "The evidence for (a)", "say": [
    S("Ab (a): II-2 affected hai, par uske parents I-1 aur I-2 dono unaffected hain.",
      "अब ए, टू टू अफ़ेक्टेड है, पर उसके पेरेंट्स, वन वन और वन टू, दोनों अनअफ़ेक्टेड हैं।",
      "Now (a): II-2 is affected, but her parents I-1 and I-2 are both unaffected."),
    S("Dominant hota to ek parent affected hota.",
      "डॉमिनेंट होता, तो एक पेरेंट अफ़ेक्टेड होता।",
      "If it were dominant, one parent would be affected."),
    S("III-1 ke saath bhi yahi: uske parents II-3 aur II-4 bhi unaffected hain.",
      "थ्री वन के साथ भी यही, उसके पेरेंट्स, टू थ्री और टू फ़ोर भी अनअफ़ेक्टेड हैं।",
      "The same with III-1: his parents II-3 and II-4 are also unaffected."),
    S("Recessive disorder sirf aa me dikhta hai, to II-2 aa hai.",
      "रिसेसिव डिसऑर्डर सिर्फ़ स्मॉल ए स्मॉल ए में दिखता है, तो टू टू स्मॉल ए स्मॉल ए है।",
      "A recessive disorder shows only in aa, so II-2 is aa."),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.3, "type": "pulse", "ids": ["II-2"]},
    {"at": 0.65, "type": "pulse", "ids": ["I-1", "I-2"]},
    {"at": 1.3, "type": "status", "text": "If dominant: one parent would be affected", "tone": "blue"},
    {"at": 2.15, "type": "pulse", "ids": ["III-1"]},
    {"at": 2.5, "type": "pulse", "ids": ["II-3", "II-4"]},
    {"at": 2.8, "type": "point", "n": "(a)", "head": "Recessive", "mark": "1",
     "text": "II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected."},
    {"at": 3.8, "type": "show", "ids": ["g-II-2"]},   # visual review fix 1: III-1 waits for the sort in s06
]}

s04 = {"id": "s04", "title": "What are the parents?", "say": [
    S("To batao, II-2 aa hai, to uske unaffected parents I-1 aur I-2 ka genotype kya hoga?",
      "तो बताओ, टू टू स्मॉल ए स्मॉल ए है, तो उसके अनअफ़ेक्टेड पेरेंट्स, वन वन और वन टू का जीनोटाइप क्या होगा?",
      "So tell me: II-2 is aa, so what are the genotypes of her unaffected parents I-1 and I-2?"),
], "board": [
    {"at": 0.1, "type": "status", "text": "A = normal allele, a = thalassemia allele", "tone": "blue"},
    {"at": 0.55, "type": "status", "text": "II-2 = aa, parents unaffected", "tone": "blue"},
    {"at": 0.35, "type": "pulse", "ids": ["II-2"]},
    {"at": 0.7, "type": "pulse", "ids": ["I-1", "I-2"]},
    {"at": "ans", "type": "show", "ids": ["g-I-1", "g-I-2"]},
    {"at": "ok:2.45", "type": "write", "text": "So the parents must be carriers.", "color": "blue"},
], "ask": {"kind": "mcq", "device": "next-step", "prompt": "II-2 is aa. Her unaffected parents are…", "xp": 10,
    "options": [
        {"v": "AA", "t": "Both AA", "say": [
            S("Unaffected ka matlab hamesha AA nahi hota.", "अनअफ़ेक्टेड का मतलब हमेशा कैपिटल ए कैपिटल ए नहीं होता।", "Unaffected does not always mean AA."),
            S("Dono AA hote to II-2 ko small a kahan se milta, phir socho.", "दोनों कैपिटल ए कैपिटल ए होते, तो टू टू को स्मॉल ए कहाँ से मिलता, फिर सोचो।", "If both were AA, II-2 could not get an a from anyone; think again.")]},
        {"v": "Aa", "t": "Both Aa", "ok": True, "say": [
            S("Bahut badhiya!", "बहुत बढ़िया!", "Very good!"),
            S("II-2 ko ek small a har parent se mila, aur parents khud unaffected hain, to dono Aa hain.",
              "टू टू को एक स्मॉल ए हर पेरेंट से मिला, और पेरेंट्स खुद अनअफ़ेक्टेड हैं, तो दोनों कैपिटल ए स्मॉल ए हैं।",
              "II-2 got one a from each parent, and the parents themselves are unaffected, so both are Aa."),
            S("Aise unaffected log jo a allele aage de sakte hain, unhe carriers kehte hain.",
              "ऐसे अनअफ़ेक्टेड लोग, जो स्मॉल ए एलील आगे दे सकते हैं, उन्हें कैरियर्स कहते हैं।",
              "Such unaffected people, who can pass the a allele on, are called carriers.")]},
        {"v": "either", "t": "AA or Aa", "say": [
            S("Generally, unaffected person AA ya Aa ho sakta hai.", "जनरली, अनअफ़ेक्टेड पर्सन, कैपिटल ए कैपिटल ए, या कैपिटल ए स्मॉल ए हो सकता है।", "Generally, an unaffected person can be AA or Aa."),
            S("Par yahan unki beti aa hai, isse kya pakka hota hai, phir socho.", "पर यहाँ उनकी बेटी स्मॉल ए स्मॉल ए है, इससे क्या पक्का होता है, फिर सोचो।", "But here their daughter is aa, so think again about what that settles.")]},
    ],
    "hint": [S("II-2 ke dono small a alleles kahan se aaye honge?", "टू टू के दोनों स्मॉल ए एलील्स कहाँ से आए होंगे?", "Where must both of II-2's a alleles have come from?")]}}

# ---------------- section 3: (b)
s05 = {"id": "s05", "title": "Test X-linked", "say": [
    S("Part (b): maan lo gene X par hota.",
      "पार्ट बी, मान लो जीन एक्स पर होता।",
      "Part (b): suppose the gene were on the X."),
    S("Dekho, daughter ko ek X hamesha father se milta hai, kyunki father ke paas ek hi X hai.",
      "देखो, डॉटर को एक एक्स हमेशा फ़ादर से मिलता है, क्योंकि फ़ादर के पास एक ही एक्स है।",
      "Look, a daughter always gets one X from her father, because he has only one X."),
    S("To batao, X-linked recessive hota to is family ke kis parent ko affected hona hi padta?",
      "तो बताओ, एक्स लिंक्ड रिसेसिव होता, तो इस फ़ैमिली के किस पेरेंट को अफ़ेक्टेड होना ही पड़ता?",
      "So tell me: if it were X-linked recessive, which parent in this family would have to be affected?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.55, "type": "status", "text": "Test: suppose the recessive gene is on X", "tone": "amber"},
    {"at": 1.1, "type": "draw", "fig": "xtest", "caption": "A daughter always gets her father's only X"},
    {"at": 1.6, "type": "status", "text": "Daughter: one X always from the father", "tone": "blue"},
    {"at": 2.45, "type": "status", "text": "Which parent would have to be affected?", "tone": "amber"},
    {"at": "ans", "type": "show", "ids": ["ring-II-2", "ring-I-1"]},
    {"at": "ok:1.6", "type": "status", "text": "I-1 is unaffected, so not X-linked", "tone": "green"},
], "ask": {"kind": "pick", "device": "what-if", "prompt": "If X-linked recessive, who must be affected?", "xp": 10,
    "options": [
        {"v": "I-2", "t": "Mother I-2", "say": [
            S("Mother ke paas do X hote hain, ek normal X ho to wo sirf carrier rehti hai.", "मदर के पास दो एक्स होते हैं, एक नॉर्मल एक्स हो, तो वो सिर्फ़ कैरियर रहती है।", "A mother has two X chromosomes; with one normal X she stays only a carrier."),
            S("Daughter ka ek X pakka kis parent se aata hai, phir socho.", "डॉटर का एक एक्स पक्का किस पेरेंट से आता है, फिर सोचो।", "Think again about which parent surely gives the daughter one X.")]},
        {"v": "I-1", "t": "Father I-1", "ok": True, "say": [
            S("Bilkul!", "बिल्कुल!", "Exactly!"),
            S("II-2 affected daughter hai, to uska ek defective X father I-1 se aaya hota, aur wo khud affected hote.",
              "टू टू अफ़ेक्टेड डॉटर है, तो उसका एक डिफ़ेक्टिव एक्स, फ़ादर वन वन से आया होता, और वो खुद अफ़ेक्टेड होते।",
              "II-2 is an affected daughter, so one defective X would have come from her father I-1, and he would be affected himself."),
            S("Par I-1 unaffected hain, isliye gene autosome par hai.",
              "पर वन वन अनअफ़ेक्टेड हैं, इसलिए जीन ऑटोसोम पर है।",
              "But I-1 is unaffected, so the gene is on an autosome.")]},
        {"v": "II-3", "t": "Father II-3", "say": [
            S("II-3 apne son ko Y deta hai, X nahi, isliye III-1 ke liye uska affected hona zaroori nahi.", "टू थ्री अपने सन को वाई देता है, एक्स नहीं, इसलिए थ्री वन के लिए उसका अफ़ेक्टेड होना ज़रूरी नहीं।", "II-3 gives his son a Y, not an X, so III-1 does not need him to be affected."),
            S("Affected daughter kiski hai, phir dekho.", "अफ़ेक्टेड डॉटर किसकी है, फिर देखो।", "Look again at whose daughter is affected.")]},
        {"v": "II-4", "t": "Mother II-4", "say": [
            S("III-1 ko X mother se mila, par do X me se ek normal ho to mother carrier hi rahegi.", "थ्री वन को एक्स मदर से मिला, पर दो एक्स में से एक नॉर्मल हो, तो मदर कैरियर ही रहेगी।", "III-1 got his X from his mother, but if one of her two X chromosomes is normal she stays a carrier."),
            S("Affected daughter ke parents ko dekho, phir socho.", "अफ़ेक्टेड डॉटर के पेरेंट्स को देखो, फिर सोचो।", "Look at the parents of the affected daughter; think again.")]},
    ],
    "hint": [
        S("Daughter ko ek X kis parent se milta hi hai?", "डॉटर को एक एक्स किस पेरेंट से मिलता ही है?", "From which parent does a daughter always get one X?"),
        S("Us parent ko pedigree me dekho.", "उस पेरेंट को पेडिग्री में देखो।", "Look at that parent in the pedigree."),
    ]}}

s05b = {"id": "s05b", "title": "The copy", "say": [
    S("To copy me (b): Autosomal, kyunki affected daughter II-2 ke father I-1 unaffected hain.",
      "तो कॉपी में बी, ऑटोसोमल, क्योंकि अफ़ेक्टेड डॉटर टू टू के फ़ादर, वन वन, अनअफ़ेक्टेड हैं।",
      "So in the copy, (b): Autosomal, because the affected daughter II-2 has an unaffected father, I-1."),
    S("Phir reason: X-linked recessive me defective X father se aata, to father bhi affected hote.",
      "फिर रीज़न, एक्स लिंक्ड रिसेसिव में डिफ़ेक्टिव एक्स फ़ादर से आता, तो फ़ादर भी अफ़ेक्टेड होते।",
      "Then the reason: in X-linked recessive inheritance the defective X would come from the father, so he would be affected too."),
], "board": [
    {"at": 0.35, "type": "point", "n": "(b)", "head": "Autosomal", "mark": "1",
     "text": "The affected daughter II-2 has an unaffected father (I-1)."},
    {"at": 1.3, "type": "point", "head": "Not X-linked recessive",
     "text": "In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected."},
]}

# ---------------- section 4: (c) genotypes
s06 = {"id": "s06", "title": "Sort the family", "say": [
    S("Ab (c): teen genotypes; I-1 to tum (a) me hi nikaal chuke ho, Aa.",
      "अब सी, तीन जीनोटाइप्स, वन वन तो तुम ए में ही निकाल चुके हो, कैपिटल ए स्मॉल ए।",
      "Now (c): three genotypes; you already found I-1 in (a): Aa."),
    S("Yahi rule baaki family par lagao: kaun aa hai, kaun Aa, aur kaun abhi pakka nahi?",
      "यही रूल बाकी फ़ैमिली पर लगाओ, कौन स्मॉल ए स्मॉल ए है, कौन कैपिटल ए स्मॉल ए, और कौन अभी पक्का नहीं?",
      "Apply the same rule to the rest of the family: who is aa, who is Aa, and who is not settled yet?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},
    {"at": 0.02, "type": "hide", "ids": ["ring-II-2", "ring-I-1"]},
    {"at": 0.75, "type": "pulse", "ids": ["I-1"]},
    {"at": 1.45, "type": "pulse", "ids": ["II-3", "II-4"]},
    {"at": "ans", "type": "show", "ids": ["g-II-3", "g-II-4", "g-III-1", "g-III-2"]},
], "ask": {"kind": "sort", "device": "next-step", "prompt": "Sort them by genotype", "xp": 10,
    "bins": ["aa (affected)", "Aa (carrier)", "AA or Aa"],
    "cards": [
        {"t": "III-1", "bin": 0, "say": [S("III-1 filled square hai, yaani affected, phir socho.", "थ्री वन फ़िल्ड स्क्वेयर है, यानी अफ़ेक्टेड, फिर सोचो।", "III-1 is a filled square, that is affected; think again.")]},
        {"t": "II-3", "bin": 1, "say": [S("II-3 open square hai, yaani unaffected, wo aa nahi ho sakta, phir socho.", "टू थ्री ओपन स्क्वेयर है, यानी अनअफ़ेक्टेड, वो स्मॉल ए स्मॉल ए नहीं हो सकता, फिर सोचो।", "II-3 is an open square, that is unaffected, so he cannot be aa; think again.")]},
        {"t": "II-4", "bin": 1, "say": [S("II-4 open circle hai, unaffected, par uska son aa hai, phir socho.", "टू फ़ोर ओपन सर्कल है, अनअफ़ेक्टेड, पर उसका सन स्मॉल ए स्मॉल ए है, फिर सोचो।", "II-4 is an open circle, unaffected, but her son is aa; think again.")]},
        {"t": "III-2", "bin": 2, "say": [S("III-2 unaffected hai, par uske parents Aa × Aa hain: AA bhi ho sakti hai, phir socho.", "थ्री टू अनअफ़ेक्टेड है, पर उसके पेरेंट्स कैपिटल ए स्मॉल ए क्रॉस कैपिटल ए स्मॉल ए हैं, कैपिटल ए कैपिटल ए भी हो सकती है, फिर सोचो।", "III-2 is unaffected, but her parents are Aa × Aa: she could also be AA; think again.")]},
    ],
    "ok_say": [
        S("Sahi sort kiya!", "सही सॉर्ट किया!", "Sorted right!"),
        S("II-3 aur II-4 unaffected hain, par unka son III-1 aa hai, to dono Aa hain.",
          "टू थ्री और टू फ़ोर अनअफ़ेक्टेड हैं, पर उनका सन थ्री वन स्मॉल ए स्मॉल ए है, तो दोनों कैपिटल ए स्मॉल ए हैं।",
          "II-3 and II-4 are unaffected, but their son III-1 is aa, so both are Aa."),
        S("Aur III-2 unaffected hai, to AA ya Aa, abhi pakka nahi.",
          "और थ्री टू अनअफ़ेक्टेड है, तो कैपिटल ए कैपिटल ए, या कैपिटल ए स्मॉल ए, अभी पक्का नहीं।",
          "And III-2 is unaffected, so AA or Aa: not settled yet."),
    ],
    "hint": [S("Filled symbol aa hai; unaffected parent jiska bachcha aa hai, wo Aa hai.", "फ़िल्ड सिंबल स्मॉल ए स्मॉल ए है, अनअफ़ेक्टेड पेरेंट जिसका बच्चा स्मॉल ए स्मॉल ए है, वो कैपिटल ए स्मॉल ए है।", "A filled symbol is aa; an unaffected parent of an aa child is Aa."),
             S("Aur Aa cross Aa ka unaffected child AA ya Aa ho sakta hai.", "और कैपिटल ए स्मॉल ए क्रॉस कैपिटल ए स्मॉल ए का अनअफ़ेक्टेड चाइल्ड, कैपिटल ए कैपिटल ए, या कैपिटल ए स्मॉल ए हो सकता है।", "And an unaffected child of Aa × Aa can be AA or Aa.")]}}

s06b = {"id": "s06b", "title": "The copy", "say": [
    S("Copy me teeno genotypes ek line me likho.",
      "कॉपी में तीनों जीनोटाइप्स एक लाइन में लिखो।",
      "In the copy, write all three genotypes in one line."),
    S("Aur reason bracket me: dono unaffected hain, par unka son affected hai.",
      "और रीज़न ब्रैकेट में, दोनों अनअफ़ेक्टेड हैं, पर उनका सन अफ़ेक्टेड है।",
      "And the reason in a bracket: both are unaffected, but their son is affected."),
], "board": [
    {"at": 0.45, "type": "write", "text": "(c) I-1 = Aa; II-3 = Aa; II-4 = Aa", "color": "green", "mark": "1"},
    {"at": 1.3, "type": "write", "text": "(both are unaffected but have an affected son, III-1 = aa)", "wrap": True, "color": "blue"},
    {"at": 1.6, "type": "pulse", "ids": ["III-1"]},
]}

# ---------------- section 5: (c) two chances
s07 = {"id": "s07", "title": "The next child", "say": [
    S("Ab next child: har child ek fresh Aa cross Aa hai.",
      "अब नेक्स्ट चाइल्ड, हर चाइल्ड एक फ़्रेश, कैपिटल ए स्मॉल ए क्रॉस कैपिटल ए स्मॉल ए है।",
      "Now the next child: every child is a fresh Aa × Aa cross."),
    S("Punnett square banate hain: II-4 ke gametes A aur a upar, II-3 ke gametes left me.",
      "पनेट स्क्वेयर बनाते हैं, टू फ़ोर के गैमीट्स, कैपिटल ए और स्मॉल ए, ऊपर, टू थ्री के गैमीट्स, लेफ़्ट में।",
      "Let's make the Punnett square: II-4's gametes A and a along the top, II-3's gametes on the left."),
    S("Doosri row khud socho: next child affected hone ka chance?",
      "दूसरी रो खुद सोचो, नेक्स्ट चाइल्ड अफ़ेक्टेड होने का चांस?",
      "Work out the second row yourself: the chance that the next child is affected?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "pedigree"},   # visual review fix 3: full size, so II-1 reads at 360 in s08
    {"at": 0.25, "type": "pulse", "ids": ["II-3", "II-4"]},
    {"at": 0.75, "type": "status", "text": "Every child: a fresh cross of two carriers", "tone": "blue"},
    {"at": 1.05, "type": "table", "id": "px", "title": "Gametes: II-3 (Aa) left, II-4 (Aa) top", "hold": True,
     "rows": [["", "A", "a"], ["A", "AA", "Aa"], ["a", "Aa", "aa"]], "foot": "AA, Aa: unaffected · aa: affected"},
    {"at": 1.5, "type": "reveal", "ref": "px", "rows": [0]},
    {"at": 1.85, "type": "reveal", "ref": "px", "rows": [1]},
], "ask": {"kind": "tiles", "device": "compute", "prompt": "Chance that the next child is affected", "xp": 10,
    "options": [
        {"v": "q", "t": "1/4", "ok": True, "say": [
            S("Ekdum sahi!", "एकदम सही!", "Exactly right!"),
            S("Doosri row me Aa aur aa aate hain.", "दूसरी रो में, कैपिटल ए स्मॉल ए, और स्मॉल ए स्मॉल ए आते हैं।", "The second row gives Aa and aa."),
            S("Ratio hua 1 AA : 2 Aa : 1 aa.", "रेशियो हुआ, वन कैपिटल ए कैपिटल ए, टू कैपिटल ए स्मॉल ए, वन स्मॉल ए स्मॉल ए।", "The ratio is 1 AA : 2 Aa : 1 aa."),
            S("Affected sirf aa hai, chaar me se ek, yaani 1/4, matlab 25 percent.", "अफ़ेक्टेड सिर्फ़ स्मॉल ए स्मॉल ए है, चार में से एक, यानी वन बाय फ़ोर, मतलब ट्वेंटी फ़ाइव परसेंट।", "Only aa is affected, one out of four, that is 1/4, which means 25 percent.")]},
        {"v": "h", "t": "1/2", "say": [
            S("Aa wale cells carrier hain, affected nahi.", "कैपिटल ए स्मॉल ए वाले सेल्स कैरियर हैं, अफ़ेक्टेड नहीं।", "The Aa cells are carriers, not affected."),
            S("Affected kaun sa genotype hai, phir socho.", "अफ़ेक्टेड कौन सा जीनोटाइप है, फिर सोचो।", "Think again about which genotype is affected.")]},
        {"v": "t", "t": "3/4", "say": [
            S("Ye to unaffected child ka chance hai, poocha affected ka hai.", "ये तो अनअफ़ेक्टेड चाइल्ड का चांस है, पूछा अफ़ेक्टेड का है।", "That is the chance of an unaffected child; the question asks about an affected one."),
            S("Cells phir se count karo, phir dekho.", "सेल्स फिर से काउंट करो, फिर देखो।", "Count the cells again, and look again.")]},
    ]}}
s07["board"] += [
    {"at": "ok:1.3", "type": "reveal", "ref": "px", "rows": [2]},
    {"at": "ok:2.3", "type": "write", "text": "Aa × Aa → 1 AA : 2 Aa : 1 aa", "color": "blue"},
    {"at": "ok:3.6", "type": "write", "text": "So the probability of an affected child = {1/4} (25%)", "wrap": True, "color": "green", "mark": "½"},
]

s08 = {"id": "s08", "title": "II-1", "say": [
    S("Ab last chance: next child ka phenotype pata nahi tha, par II-1 pedigree me unaffected dikh raha hai.",
      "अब लास्ट चांस, नेक्स्ट चाइल्ड का फ़ीनोटाइप पता नहीं था, पर टू वन पेडिग्री में अनअफ़ेक्टेड दिख रहा है।",
      "Now the last chance: the next child's phenotype was not known, but II-1 is shown unaffected in the pedigree."),
    S("II-1 bhi I-1 aur I-2 ka child hai, yaani Aa cross Aa, to square wahi hai.",
      "टू वन भी, वन वन और वन टू का चाइल्ड है, यानी कैपिटल ए स्मॉल ए क्रॉस कैपिटल ए स्मॉल ए, तो स्क्वेयर वही है।",
      "II-1 is also a child of I-1 and I-2, that is Aa × Aa, so the square is the same."),
    S("To II-1 ke carrier hone ka chance kitna hai?",
      "तो टू वन के कैरियर होने का चांस कितना है?",
      "So what is the chance that II-1 is a carrier?"),
], "board": [
    {"at": 0.8, "type": "pulse", "ids": ["II-1"]},
    {"at": 1.25, "type": "pulse", "ids": ["I-1", "I-2"]},
    {"at": 1.8, "type": "status", "text": "I-1 × I-2 is Aa × Aa: AA, Aa, Aa, aa", "tone": "blue"},
    {"at": "ans", "type": "show", "ids": ["g-II-1"]},
    {"at": "ok:1.3", "type": "status", "text": "II-1 is not aa: count 3 cells, not 4", "tone": "red"},
], "ask": {"kind": "mcq", "bet": True, "device": "confidence-bet", "prompt": "Chance that II-1 is a carrier", "xp": 10,
    "sure_say": [S("Itne sure the, par yahin par sabse zyada bachchon ke marks kat-te hain.", "इतने श्योर थे, पर यहीं पर सबसे ज़्यादा बच्चों के मार्क्स कटते हैं।", "You were so sure, but this is exactly where most students lose marks.")],
    "options": [
        {"v": "third", "t": "{1/3}", "say": [
            S("Cells to sahi choose kiye.", "सेल्स तो सही चूज़ किए।", "You chose the right cells."),
            S("Par carrier kaun sa genotype hai, AA ya Aa, phir dekho.", "पर कैरियर कौन सा जीनोटाइप है, कैपिटल ए कैपिटल ए, या कैपिटल ए स्मॉल ए, फिर देखो।", "But look again at which genotype is the carrier, AA or Aa.")]},
        {"v": "half", "t": "{1/2}", "say": [
            S("Tumne chaaron cells count kiye.", "तुमने चारों सेल्स काउंट किए।", "You counted all four cells."),
            S("II-1 ko pedigree me dekho, kya chaaron cells uske liye possible hain, phir socho.", "टू वन को पेडिग्री में देखो, क्या चारों सेल्स उसके लिए पॉसिबल हैं, फिर सोचो।", "Look at II-1 in the pedigree and think again whether all four cells are possible for him.")]},
        {"v": "two3", "t": "{2/3}", "ok": True, "say": [
            S("Shabaash!", "शाबाश!", "Well done!"),
            S("II-1 open square hai, yaani unaffected, to aa wala cell uske liye ho hi nahi sakta.",
              "टू वन ओपन स्क्वेयर है, यानी अनअफ़ेक्टेड, तो स्मॉल ए स्मॉल ए वाला सेल, उसके लिए हो ही नहीं सकता।",
              "II-1 is an open square, that is unaffected, so the aa cell is not possible for him."),
            S("Bache teen cells, AA, Aa aur Aa, aur unme se do carrier hain, yaani 2/3.",
              "बचे तीन सेल्स, कैपिटल ए कैपिटल ए, कैपिटल ए स्मॉल ए, और कैपिटल ए स्मॉल ए, और उनमें से दो कैरियर हैं, यानी टू बाय थ्री।",
              "Three cells remain, AA, Aa and Aa, and two of them are carriers, that is 2/3.")]},
        {"v": "three4", "t": "{3/4}", "say": [
            S("Ye unaffected hone ka chance hai, aur II-1 unaffected hai ye to dikh hi raha hai.", "ये अनअफ़ेक्टेड होने का चांस है, और टू वन अनअफ़ेक्टेड है, ये तो दिख ही रहा है।", "That is the chance of being unaffected, and II-1 is clearly unaffected already."),
            S("Poocha carrier ka hai, phir socho.", "पूछा कैरियर का है, फिर सोचो।", "The question asks about a carrier; think again.")]},
    ],
    "hint": [S("Pedigree me II-1 ka symbol dekho, kya wo aa ho sakta hai?", "पेडिग्री में टू वन का सिंबल देखो, क्या वो स्मॉल ए स्मॉल ए हो सकता है?", "Look at II-1's symbol in the pedigree: can he be aa?")]}}

# screen fix 3: the last two copy lines are written in a scene of their own, with no card open
s08b = {"id": "s08b", "title": "Why 2/3", "say": [
    S("Dekho, aa wala cell kat gaya, kyunki II-1 unaffected hai; to Aa cross Aa se wo AA ya Aa hai.",
      "देखो, स्मॉल ए स्मॉल ए वाला सेल कट गया, क्योंकि टू वन अनअफ़ेक्टेड है, तो कैपिटल ए स्मॉल ए क्रॉस कैपिटल ए स्मॉल ए से, वो कैपिटल ए कैपिटल ए, या कैपिटल ए स्मॉल ए है।",
      "Look, the aa cell is struck out because II-1 is unaffected, so from an Aa × Aa cross he is AA or Aa."),
    S("Teen me se do carrier, yaani 2/3; ye last half mark hai.",
      "तीन में से दो कैरियर, यानी टू बाय थ्री, ये लास्ट हाफ़ मार्क है।",
      "Two of the three are carriers, that is 2/3; this is the last half mark."),
], "board": [
    {"at": 0, "type": "fig", "fig": "two3", "size": "l"},
    {"at": 0.05, "type": "show", "ids": ["c00", "c01", "c10", "c11"]},
    {"at": 0.25, "type": "show", "ids": ["cut"]},
    {"at": 0.4, "type": "show", "ids": ["why"]},
    {"at": 0.75, "type": "write", "text": "II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross", "wrap": True, "color": "blue"},
    {"at": 1.05, "type": "show", "ids": ["left"]},
    {"at": 1.3, "type": "show", "ids": ["ans"]},
    {"at": 1.45, "type": "write", "text": "Probability of being a carrier = {2/3}", "color": "green", "mark": "½"},
]}

sections = [
    {"id": "case", "title": "The case", "scenes": [s01]},
    {"id": "blitz", "title": "True or false?", "scenes": [s02]},
    {"id": "a", "part": "a", "title": "(a) Dominant or recessive?", "scenes": [s03, s04]},
    {"id": "b", "part": "b", "title": "(b) Autosomal or X-linked?", "scenes": [s05, s05b]},
    {"id": "c1", "part": "c", "title": "(c) Three genotypes", "scenes": [s06, s06b]},
    {"id": "c2", "part": "c", "title": "(c) Two chances", "scenes": [s07, s08]},
    {"id": "c3", "part": "c", "title": "(c) Why 2/3", "scenes": [s08b]},
]

end = {"title": "One square, two chances", "card": "Aa × Aa, unaffected? Count 3 cells, not 4.", "card_at": 2.75,
    "say": [
        S("To evidence me hamesha logon ke naam likho, jaise II-2, I-1 aur I-2.", "तो एविडेंस में हमेशा लोगों के नाम लिखो, जैसे टू टू, वन वन, और वन टू।", "So in the evidence, always write the people's names, such as II-2, I-1 and I-2."),
        S("Recessive disorder me affected daughter ke father unaffected hon, to wo X-linked nahi, autosomal hai.", "रिसेसिव डिसऑर्डर में अफ़ेक्टेड डॉटर के फ़ादर अनअफ़ेक्टेड हों, तो वो एक्स लिंक्ड नहीं, ऑटोसोमल है।", "In a recessive disorder, if an affected daughter has an unaffected father, it is not X-linked but autosomal."),
        S("Aur do carriers ka jo child unaffected dikh raha hai, uska carrier chance 2/3 hai, 1/2 nahi, yahin par marks kat-te hain.", "और दो कैरियर्स का जो चाइल्ड अनअफ़ेक्टेड दिख रहा है, उसका कैरियर चांस टू बाय थ्री है, वन बाय टू नहीं, यहीं पर मार्क्स कटते हैं।", "And for a child of two carriers who is known to be unaffected, the carrier chance is 2/3, not 1/2; this is exactly where marks are lost."),
    ], "remember_at": [0.5, 1.55, 2.4]}

L = {
    "id": "c12-bio-inheritance-01", "class": 12, "subject": "Biology", "chapter": "Principles of Inheritance and Variation",
    "topic": "Pedigree analysis", "title": "Reading a thalassemia pedigree", "marks": 4,
    "pattern": "graph-or-data-interpretation", "format": "case",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "surprise", "opening": "recall-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
    "question": question,
    "parts": [
        {"key": "a", "label": "(a)", "title": "Dominant or recessive", "marks": 1},
        {"key": "b", "label": "(b)", "title": "Autosomal or X-linked", "marks": 1},
        {"key": "c", "label": "(c)", "title": "Genotypes and two chances", "marks": 2,
         "carry": ["From (a): II-2 = aa, so I-1 = Aa, I-2 = Aa"],
         "say": [S("Part (a) se mila tha: II-2 aa hai, isliye uske unaffected parents I-1 aur I-2 dono Aa hain.",
                   "पार्ट ए से मिला था, टू टू स्मॉल ए स्मॉल ए है, इसलिए उसके अनअफ़ेक्टेड पेरेंट्स, वन वन और वन टू, दोनों कैपिटल ए स्मॉल ए हैं।",
                   "From part (a): II-2 is aa, so her unaffected parents I-1 and I-2 are both Aa.")]},
    ],
    "hook": {"title": "Class 12 · Inheritance and Variation · 4 marks", "text": "Two children have thalassemia, yet all their parents are healthy. How? Play the family tree with Sir."},
    "intro": intro,
    "figures": {"pedigree": SVG, "xtest": XTEST, "two3": TWO3},
    "sections": sections,
    "remember": ["Evidence means people: II-2, I-1, I-2", "Daughter aa, father unaffected: autosomal", "Unaffected child of Aa × Aa: carrier = {2/3}, not {1/2}"],
    "words": [
        ["Thalassemia", "An inherited blood disease in which one of the globin chains of haemoglobin is made at a reduced rate.", "The disorder traced in this family."],
        ["Pedigree", "A family tree that shows who has a trait, generation by generation.", "The figure of this question: three generations, eight people."],
        ["Affected / unaffected", "Shows the disorder (filled symbol) / does not show it (open symbol).", "II-2 and III-1 are the filled symbols here."],
        ["I-1, II-3", "How a person is named in a pedigree: the generation in Roman numerals, then the number from the left.", "II-2 is the second person of generation II."],
        ["Autosome", "Any chromosome other than the sex chromosomes X and Y.", "Part (b) asks whether the gene is on an autosome or on the X."],
        ["X-linked", "The gene lies on the X chromosome. A father gives his only X to every daughter.", "Part (b) tests this idea on the family."],
        ["Recessive", "An allele that shows only when both copies are the recessive one.", "The stem calls thalassemia recessive; part (a) asks for the evidence."],
        ["Carrier", "An unaffected person who has one copy of the recessive allele and can pass it on.", "Part (c) asks how likely II-1 is to be one."],
        ["Genotype", "The pair of alleles a person has for a gene, such as AA, Aa or aa.", "Part (c) asks the genotypes of I-1, II-3 and II-4."],
    ],
    "end": end,
}
json.dump(L, open(os.path.join(D, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote', os.path.join(D, 'lesson.json'))
