#!/usr/bin/env python3
"""Writes lesson.json for c12-math-vectors-01 (Chapter 10, Case Based Q3, part (iii) (a) of the teachers' bank).
The copy on the board is the teachers' model answer (question.json -> model_answer), in their order and words,
plus the closing "Hence, …" sentence the Mathematics guide asks for (plan.md, section 2).
The figure "route" is made by fig_route.py (fig_route.svg); this script puts it into "figures".
Visual rework: the lesson opens with two students disagreeing on the drone's route (Riya: flag A, Kabir: flag B) as a guess-first bet,
and the student acts every 20 to 30 seconds (mcq + bet, examine, cell, mcq).
usage: python3 lessons/maths/c12-math-vectors-01/make_lesson.py"""
import json, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- the numbers of the answer, checked before anything is written
p, q = (1, 2, -1), (4, -1, 5)
two_q = tuple(2 * x for x in q)
num = tuple(a + b for a, b in zip(two_q, p))
r = tuple(F(x, 3) for x in num)
assert two_q == (8, -2, 10) and num == (9, 0, 9) and r == (3, 0, 3)
assert tuple(a - b for a, b in zip(r, p)) == tuple(2 * (a - b) for a, b in zip(q, r))      # PR = 2 RQ: R is the 2:1 point
assert tuple(F(2 * a + b, 3) for a, b in zip(p, q)) == (2, 1, 1)                             # Aman's line 3 and flag A: the 1:2 point (the end challenge)
assert num == (9, 0, 9) and [k for k, x in enumerate(num) if x == 0] == [1]                  # the cell ask: only the j cap column sums to 0
assert tuple(F(x, 3) for x in num) == (3, 0, 3) and tuple(x // 3 for x in num) != (3, 3, 3)    # the mcq: 3i+3j+3k is a slip
assert tuple(F(x, 3) for x in (9, -4, 9)) == (3, F(-4, 3), 3)                                # the sign-slip option


def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}


P_VEC = "\\hat{i}+2\\hat{j}−\\hat{k}"
Q_VEC = "4\\hat{i}−\\hat{j}+5\\hat{k}"
ANS = "3\\hat{i}+3\\hat{k}"

question = {
    "text": "A drone starts from a point P and flies in a straight line to a point Q. With respect to its control station at the origin, "
            "the position vectors of P and Q are [[p|" + P_VEC + "]] and [[q|" + Q_VEC + "]] respectively. "
            "Checkpoints are to be marked on the line PQ using the section formula.\nBased on the above information, answer the following questions :",
    "parts": ["(iii) (a) Find the [[ask|position vector of the point R]] which divides PQ [[int|internally]] in the ratio [[ratio|2:1]]."],
}

intro = [
    S("Drone ke route par checkpoint R kahan hai?",
      "ड्रोन के रूट पर चेकपॉइंट आर कहाँ है?",
      "Where is checkpoint R on the drone's route?"),
    S("Riya aur Kabir me jhagda ho gaya hai: pehle tum faisla karo, phir 2 marks ki copy.",
      "रिया और कबीर में झगड़ा हो गया है, पहले तुम फ़ैसला करो, फिर टू मार्क्स की कॉपी।",
      "Riya and Kabir have got into an argument: first you decide, then the 2-mark copy."),
]

s01 = {
    "id": "s01", "title": "The drone’s route",
    "say": [
        S("Drone P se straight Q tak udta hai, aur control station origin par hai.",
          "ड्रोन पी से स्ट्रेट क्यू तक उड़ता है, और कंट्रोल स्टेशन ओरिजिन पर है।",
          "The drone flies straight from P to Q, and the control station is at the origin."),
        S("Checkpoint R, PQ ko internally 2:1 me baantega.",
          "चेकपॉइंट आर, पी क्यू को इंटर्नली टू इज़ टू वन में बाँटेगा।",
          "Checkpoint R will divide PQ internally in 2:1."),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0, "type": "question", "label": "Case-based · teachers' bank"},
        {"at": 0.08, "type": "show", "ids": ["drone"]},
        {"at": 0.12, "type": "show", "ids": ["P"]},
        {"at": 0.22, "type": "mark", "target": "p", "style": "underline"},
        {"at": 0.3, "type": "show", "ids": ["seg"]},
        {"at": 0.42, "type": "show", "ids": ["Q"]},
        {"at": 0.48, "type": "mark", "target": "q", "style": "underline"},
        {"at": 0.75, "type": "show", "ids": ["O"]},
        {"at": 1.12, "type": "mark", "target": "ask", "style": "highlight"},
        {"at": 1.55, "type": "mark", "target": "int", "style": "underline"},
        {"at": 1.72, "type": "mark", "target": "ratio", "style": "circle"},
        {"at": 1.86, "type": "show", "ids": ["flagA"]},
        {"at": 1.94, "type": "show", "ids": ["flagB"]},
    ],
}

s02 = {
    "id": "s02", "title": "Who is right?",
    "say": [
        S("Riya kehti hai flag A, Kabir kehta hai flag B: kaun sahi hai, aur tum kitne sure ho?",
          "रिया कहती है फ़्लैग ए, कबीर कहता है फ़्लैग बी, कौन सही है, और तुम कितने श्योर हो?",
          "Riya says flag A, Kabir says flag B: who is right, and how sure are you?"),
    ],
    "board": [
        {"at": 0.12, "type": "show", "ids": ["riya"]},
        {"at": 0.3, "type": "show", "ids": ["kabir"]},
        {"at": 0.6, "type": "pulse", "ids": ["flagA", "flagB"]},
        {"at": "ok:2.05", "type": "swap", "hide": ["flagA", "flagB", "riya", "kabir"], "show": ["cuts", "R"]},
        {"at": "ok:2.3", "type": "show", "ids": ["two"]},
        {"at": "ok:2.6", "type": "show", "ids": ["one"]},
    ],
    # The opening game is "two students disagree" played as a guess-first bet: determinants-01 opens with a pick on its
    # figure and integrals-01 (reworked at the same time) with a `two` ask, so this lesson opens with mcq + bet.
    "ask": {
        "kind": "mcq", "bet": True, "device": "confidence-bet", "prompt": "Who is right, Riya or Kabir?", "xp": 10,
        "options": [
            {"v": "riya", "t": "Riya: the 2 comes first, so R is near P (flag A)", "say": [
                S("Flag A par PR aur RQ gino, kaunsa part bada hai, phir socho.",
                  "फ़्लैग ए पर पी आर और आर क्यू गिनो, कौनसा पार्ट बड़ा है, फिर सोचो।",
                  "At flag A, count PR and RQ: which part is bigger; think again.")]},
            {"v": "kabir", "t": "Kabir: PR = 2 parts, RQ = 1 part (flag B)", "ok": True, "say": [
                S("Kabir jeet gaya!", "कबीर जीत गया!", "Kabir wins!"),
                S("Zyaadatar log Riya jaisa sochte hain: 2 pehle aaya, to R P ke paas, par baat opposite hai!",
                  "ज़्यादातर लोग रिया जैसा सोचते हैं, टू पहले आया, तो आर पी के पास, पर बात ऑपोज़िट है!",
                  "Most people think like Riya: the 2 came first, so R is near P, but it is the opposite!"),
                S("B par PR 2 parts hai aur RQ 1 part, isliye R, Q ke zyada paas hai.",
                  "बी पर पी आर टू पार्ट्स है और आर क्यू वन पार्ट, इसलिए आर, क्यू के ज़्यादा पास है।",
                  "At B, PR is 2 parts and RQ is 1 part, so R is closer to Q."),
            ]},
            {"v": "both", "t": "Both", "say": [
                S("Dono ek saath sahi nahi ho sakte, R ek hi point hai, phir socho.",
                  "दोनों एक साथ सही नहीं हो सकते, आर एक ही पॉइंट है, फिर सोचो।",
                  "Both cannot be right at once, since R is a single point; think again.")]},
        ],
        "sure_say": [S("Bilkul pakka the, to ek baar route par dhyan se dekho.",
                       "बिल्कुल पक्का थे, तो एक बार रूट पर ध्यान से देखो।",
                       "You were completely sure, so look at the route carefully once more.")],
        "hint": [S("P se chalo: pehle PR gino, phir RQ.",
                   "पी से चलो, पहले पी आर गिनो, फिर आर क्यू।",
                   "Start from P: count PR first, then RQ.")],
    },
}

s03 = {
    "id": "s03", "title": "Name the vectors",
    "say": [
        S("Station se P tak ka arrow vector p hai, aur Q tak ka arrow vector q.",
          "स्टेशन से पी तक का एरो वेक्टर पी है, और क्यू तक का एरो वेक्टर क्यू।",
          "The arrow from the station to P is vector p, and the arrow to Q is vector q."),
        S("Copy ki pehli line me inhe naam do.",
          "कॉपी की पहली लाइन में इन्हें नाम दो।",
          "Name them in the first line of the copy."),
    ],
    "board": [
        {"at": 0.35, "type": "show", "ids": ["arrP"]},
        {"at": 0.8, "type": "show", "ids": ["arrQ"]},
        {"at": 1.3, "type": "write", "color": "blue",
         "text": "Let \\vec{p} = " + P_VEC + " and \\vec{q} = " + Q_VEC + "."},
    ],
}

s04 = {
    "id": "s04", "title": "Aman’s answer",
    "say": [
        S("Aman ne yahi question section formula se kiya.",
          "अमन ने यही क्वेश्चन सेक्शन फ़ॉर्मूला से किया।",
          "Aman did this very question with the section formula."),
        S("Ab tum examiner ho: kaunsi line sahi, kaunsi galat?",
          "अब तुम एग्ज़ामिनर हो, कौनसी लाइन सही, कौनसी ग़लत?",
          "Now you are the examiner: which line is right, and which is wrong?"),
    ],
    "board": [
        {"at": 0, "type": "fig", "fig": "route"},
        {"at": 0.02, "type": "show", "ids": ["O", "seg", "P", "Q", "drone", "cuts", "R", "two", "one", "arrP", "arrQ"]},
        {"at": 0.55, "type": "copy", "who": "Aman",
         "lines": ["\\vec{r} = {m\\vec{q}+n\\vec{p}/m+n}", "m : n = PR : RQ = 2 : 1", "\\vec{r} = {2\\vec{p}+1⋅\\vec{q}/2+1}"]},
        {"at": "ok:1.45", "type": "show", "ids": ["w2"]},
        {"at": "ok:1.92", "type": "status", "text": "R is nearer Q: Q’s vector takes the 2", "tone": "green"},
        {"at": "ok:1.78", "type": "show", "ids": ["w1"]},
    ],
    "ask": {
        "kind": "examine", "device": "be-the-examiner", "prompt": "Mark each line of Aman’s answer", "xp": 15,
        "lines": [
            {"ok": True, "say": [
                S("Line 1 ko figure se milao: R jis end ke zyada close hai, bada number kis vector ko milna chahiye, phir socho.",
                  "लाइन वन को फ़िगर से मिलाओ, आर जिस एंड के ज़्यादा क्लोज़ है, बड़ा नंबर किस वेक्टर को मिलना चाहिए, फिर सोचो।",
                  "Check line 1 against the figure: R is closer to one end, so which vector should get the bigger number; think again.")]},
            {"ok": True, "say": [
                S("PQ ko 2:1 me divide karna matlab pehle PR, phir RQ, phir dekho.",
                  "पी क्यू को टू इज़ टू वन में डिवाइड करना मतलब पहले पी आर, फिर आर क्यू, फिर देखो।",
                  "Dividing PQ in 2:1 means PR first, then RQ; look again.")]},
            {"ok": False, "say": [
                S("Line 3 me 2 kis vector par laga hai, aur line 1 me m kis par tha, phir dekho.",
                  "लाइन थ्री में टू किस वेक्टर पर लगा है, और लाइन वन में एम किस पर था, फिर देखो।",
                  "In line 3, which vector carries the 2, and which one carried m in line 1; look again.")]},
        ],
        "ok_say": [
            S("Wah, sharp examiner!", "वाह, शार्प एग्ज़ामिनर!", "Wow, a sharp examiner!"),
            S("R, Q ke paas hai, isliye 2 vector q ko milta hai, aur 1 vector p ko.",
              "आर, क्यू के पास है, इसलिए टू वेक्टर क्यू को मिलता है, और वन वेक्टर पी को।",
              "R is near Q, so the 2 goes to vector q, and the 1 to vector p."),
        ],
        "hint": [S("Figure dekho: R kis end ke zyada close hai?",
                   "फ़िगर देखो, आर किस एंड के ज़्यादा क्लोज़ है?",
                   "Look at the figure: which end is R closer to?")],
    },
}

s05 = {
    "id": "s05", "title": "Formula, then values",
    "say": [
        S("To copy me sahi line likho.",
          "तो कॉपी में सही लाइन लिखो।",
          "So write the right line in the copy."),
        S("Equal to, 2 vector q plus 1 into vector p, by 2 plus 1; internally hai, isliye upar aur neeche dono plus.",
          "इक्वल टू, टू वेक्टर क्यू प्लस वन इनटू वेक्टर पी, बाय टू प्लस वन, इंटरनली है, इसलिए ऊपर और नीचे दोनों प्लस।",
          "Equals 2 vector q plus 1 into vector p, by 2 plus 1; it is internal, so plus both above and below."),
        S("Ab values rakho, aur neeche 3.",
          "अब वैल्यूज़ रखो, और नीचे थ्री।",
          "Now put in the values, and 3 below."),
    ],
    "board": [
        {"at": 0, "type": "heading", "text": "(iii) (a)"},
        {"at": 0.45, "type": "write", "wrap": True, "color": "blue",
         "text": "Position vector of R, dividing PQ internally in the ratio 2:1,"},
        {"at": 1.1, "type": "write", "indent": 1, "color": "blue", "mark": "1",
         "text": "= {2\\vec{q}+1⋅\\vec{p}/2+1}"},
        {"at": 1.3, "type": "pulse", "ids": ["w2", "w1"]},
        {"at": 2.3, "type": "write", "indent": 1, "color": "blue",
         "text": "= {(8\\hat{i}−2\\hat{j}+10\\hat{k})+(" + P_VEC + ")/3}"},
    ],
}

s06 = {
    "id": "s06", "title": "Add the columns",
    "say": [
        S("Column by column jodo.",
          "कॉलम बाय कॉलम जोड़ो।",
          "Add column by column."),
        S("Kaunse column ka sum zero banta hai?",
          "कौनसे कॉलम का सम ज़ीरो बनता है?",
          "Which column's sum comes to zero?"),
    ],
    "board": [
        {"at": "ok:1.5", "type": "write", "indent": 1, "color": "blue", "text": "= {9\\hat{i}+0\\hat{j}+9\\hat{k}/3}"},
    ],
    "ask": {
        "kind": "cell", "device": "where-in-grid", "prompt": "Which sum is 0? Tap its cell.", "xp": 10,
        "rows": 3, "cols": 3, "bracket": "none", "ok": [3, 2], "value": "0",
        "rowh": ["2\\vec{q}", "\\vec{p}", "Sum"], "colh": ["\\hat{i}", "\\hat{j}", "\\hat{k}"],
        "fill": {"1,1": "8", "1,2": "−2", "1,3": "10", "2,1": "1", "2,2": "2", "2,3": "−1"},
        "wrong": [
            {"cell": [3, 1], "say": [S("8 plus 1 zero nahi hota, phir socho.",
                                       "एट प्लस वन ज़ीरो नहीं होता, फिर सोचो।",
                                       "8 plus 1 is not zero; think again.")]},
            {"cell": [3, 3], "say": [S("10 minus 1 zero nahi hota, phir socho.",
                                       "टेन माइनस वन ज़ीरो नहीं होता, फिर सोचो।",
                                       "10 minus 1 is not zero; think again.")]},
        ],
        "ok_say": [
            S("Sahi, minus 2 plus 2, zero!", "सही, माइनस टू प्लस टू, ज़ीरो!", "Right, minus 2 plus 2 is zero!"),
            S("Baaki do: 8 plus 1, 9, aur 10 minus 1, 9.",
              "बाकी दो, एट प्लस वन, नाइन, और टेन माइनस वन, नाइन।",
              "The other two: 8 plus 1 is 9, and 10 minus 1 is 9."),
        ],
        "hint": [S("Har column ke do numbers unke signs ke saath jodo.",
                   "हर कॉलम के दो नंबर्स उनके साइन्स के साथ जोड़ो।",
                   "Add the two numbers of each column, with their signs.")],
    },
}

s07 = {
    "id": "s07", "title": "Divide by 3",
    "say": [
        S("Ab neeche ka 3 bacha hai: R ka position vector kya hai?",
          "अब नीचे का थ्री बचा है, आर का पोज़िशन वेक्टर क्या है?",
          "Now the 3 below is left: what is the position vector of R?"),
    ],
    "board": [
        {"at": "ok:2.4", "type": "write", "indent": 1, "color": "green", "text": "= " + ANS},
    ],
    "ask": {
        "kind": "mcq", "device": "next-step", "prompt": "What is the position vector of R?", "xp": 10,
        "options": [
            {"v": "nodiv", "t": "9\\hat{i}+9\\hat{k}", "say": [
                S("Ye sirf upar ka sum hai, neeche bhi kuch likha hai, phir socho.",
                  "ये सिर्फ़ ऊपर का सम है, नीचे भी कुछ लिखा है, फिर सोचो।",
                  "This is only the sum on top; something is written below as well, so think again.")]},
            {"v": "j3", "t": "3\\hat{i}+3\\hat{j}+3\\hat{k}", "say": [
                S("j cap ka sum zero tha, aur zero by 3 kitna hota hai, phir socho.",
                  "जे कैप का सम ज़ीरो था, और ज़ीरो बाय थ्री कितना होता है, फिर सोचो।",
                  "The j cap sum was zero, and what is zero by 3; think again.")]},
            {"v": "ok", "t": ANS, "ok": True, "say": [
                S("Perfect!", "परफ़ेक्ट!", "Perfect!"),
                S("9 by 3, 3; zero by 3, zero; 9 by 3, 3.",
                  "नाइन बाय थ्री, थ्री, ज़ीरो बाय थ्री, ज़ीरो, नाइन बाय थ्री, थ्री।",
                  "9 by 3 is 3; zero by 3 is zero; 9 by 3 is 3."),
                S("Zero j cap answer me nahi likhte.",
                  "ज़ीरो जे कैप आंसर में नहीं लिखते।",
                  "Zero j cap is not written in the answer."),
            ]},
        ],
        "hint": [S("Har component ko 3 se divide karo.",
                   "हर कंपोनेंट को थ्री से डिवाइड करो।",
                   "Divide each component by 3.")],
    },
}

s08 = {
    "id": "s08", "title": "The last line",
    "say": [
        S("Ab Hence line: R's position vector is 3 i cap plus 3 k cap.",
          "अब हेंस लाइन, आर्स पोज़िशन वेक्टर इज़, थ्री आई कैप प्लस थ्री के कैप।",
          "Now the Hence line: R's position vector is 3 i cap plus 3 k cap."),
        S("Station se R tak ka arrow yahi hai, aur doosra mark isi line par hai.",
          "स्टेशन से आर तक का एरो यही है, और दूसरा मार्क इसी लाइन पर है।",
          "This is the arrow from the station to R, and the second mark is on this very line."),
    ],
    "board": [
        {"at": 0.3, "type": "write", "color": "green", "mark": "1",
         "text": "Hence, R's position vector is " + ANS + "."},
        {"at": 1.25, "type": "show", "ids": ["ans"]},
    ],
}

end = {
    "title": "Checkpoint R: " + ANS,
    "card": "Try it: ratio 1:2. Where is R now?",
    "card_at": 3.4,
    "say": [
        S("Checkpoint R mil gaya, dono marks copy par hain.",
          "चेकपॉइंट आर मिल गया, दोनों मार्क्स कॉपी पर हैं।",
          "Checkpoint R is found, and both marks are on the copy."),
        S("Yaad rakho: m vector q ke saath, n vector p ke saath, neeche m plus n.",
          "याद रखो, एम वेक्टर क्यू के साथ, एन वेक्टर पी के साथ, नीचे एम प्लस एन।",
          "Remember: m goes with vector q, n with vector p, and m plus n below."),
        S("R jis end ke paas hai, bada number usi ke vector ko.",
          "आर जिस एंड के पास है, बड़ा नंबर उसी के वेक्टर को।",
          "The end R is near is the one whose vector gets the bigger number."),
        S("Ab khud try karo: ratio 1:2 ho, to R kahan hoga?",
          "अब ख़ुद ट्राई करो, रेशियो वन इज़ टू टू हो, तो आर कहाँ होगा?",
          "Now try it yourself: if the ratio were 1:2, where would R be?"),
        S("Clue: flag A yaad karo.",
          "क्लू, फ़्लैग ए याद करो।",
          "A clue: remember flag A."),
    ],
    "remember_at": [1.5, 2.5],
}

lesson = {
    "id": "c12-math-vectors-01",
    "class": 12,
    "subject": "Mathematics",
    "chapter": "Vector Algebra",
    "topic": "Section formula",
    "title": "Section formula: R at 2:1",
    "marks": 2,
    "pattern": "formula-numerical",
    "format": "numerical",
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "predict", "opening": "real-scene-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "what-if-challenge"},
    "question": question,
    "hook": {"title": "Class 12 · Vector Algebra · 2 marks",
             "text": "Riya says flag A, Kabir says flag B. Who found checkpoint R?"},
    "intro": intro,
    "figures": {"route": open(os.path.join(HERE, "fig_route.svg"), encoding="utf-8").read().strip()},
    "sections": [
        {"id": "route", "title": "Which flag is R?", "scenes": [s01, s02, s03]},
        {"id": "checkpoint", "title": "Checkpoint R", "scenes": [s04, s05, s06, s07, s08]},
    ],
    "remember": ["Internal m : n gives {m\\vec{q}+n\\vec{p}/m+n}", "R nearer Q: \\vec{q} takes the bigger number"],
    "words": [
        ["position vector", "The vector from the origin to a point.", "Here it runs from the control station to the drone's point."],
        ["with respect to", "Measured from that point.", "P and Q are measured from the control station, which is the origin."],
        ["divides internally", "The point lies on the segment, between its two ends.", "R lies on the path, between P and Q."],
        ["ratio 2:1", "The first part is 2 when the second part is 1.", "PR is 2 parts and RQ is 1 part, so PQ is 3 parts in all."],
        ["respectively", "In the same order.", "The first vector is for P and the second is for Q."],
    ],
    "end": end,
}

with open(os.path.join(HERE, "lesson.json"), "w", encoding="utf-8") as f:
    json.dump(lesson, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", os.path.join(HERE, "lesson.json"))
