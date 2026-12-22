#!/usr/bin/env python3
"""Writes lesson.json for c12-bio-health-disease-01, reshaped for rules version 2 (teachers' review, 21 December 2026).
2 marks: at most 120 s of voice, 2 asks, the first within 20 s. The teacher's fault report on this lesson ("a wrong guess of the
number of chains was called correct") is answered by removing the guess. After the ask review of the same day (review/ask-review-1.md)
both asks need the chapter: the student taps where the antigen binds, then marks a student's part (b) as the examiner.
The Y comes from fig_antibody.svg (fig_antibody.py); its old tap areas are replaced by three ringed spots at the ends of the pointers.
usage: python3 lessons/biology/c12-bio-health-disease-01/make_lesson.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
RAW = open(os.path.join(HERE, 'fig_antibody.svg')).read().strip()

def question_copy(svg):
    """The figure of the question card: the chains and the pointers P, Q, R only (no names, no tap spots)."""
    out = re.sub(r'<g data-p="(nL|nH|nS)">.*?</g>', '', svg)
    out = re.sub(r'<g data-pick="[a-z]+">.*?</g>', '', out)
    assert 'chain<' not in out and 'site<' not in out and 'data-pick' not in out
    return out

def lesson_copy(svg):
    """The figure of the lesson: the old wide tap areas go (their boxes overlapped). The three tap spots sit where the pointers P, Q
    and R end on the drawing, not on the letters: the player draws a ring with a centre dot on every spot (48 px, rules v2 R4), and a
    ring on a letter hid the letter. Each letter now stays readable beside its ring (at least 44 px from the ring's centre at 360 wide)."""
    out = re.sub(r'<g data-pick="[a-z]+">.*?</g>', '', svg)
    assert 'data-pick' not in out and out.endswith('</svg>')
    ends = {k: tuple(map(float, re.search(rf'<g data-p="p{k}" data-on><path d="M[\d.]+ [\d.]+L([\d.]+) ([\d.]+)"', out).groups())) for k in 'PQR'}
    lets = {k: tuple(map(float, re.search(rf'<text x="([\d.]+)" y="([\d.]+)"[^>]*>{k}</text>', out).groups())) for k in 'PQR'}
    for k in 'PQR':                                  # the letter is clear of its ring: ring radius 24 px at 336 px for 400 units
        d = ((ends[k][0] - lets[k][0]) ** 2 + (ends[k][1] - lets[k][1]) ** 2) ** 0.5 * 336 / 400
        assert d >= 24 + 12, (k, d)
    spots = ''.join(f'<circle data-pick="{k}" cx="{ends[k][0]}" cy="{ends[k][1]}" r="10" fill="transparent"/>' for k in 'PQR')
    return out[:-len('</svg>')] + spots + '</svg>'

# ---------------- section 1: what the two parts ask (one sentence; the phrases are highlighted as Sir says them)
s01 = {"id": "s01", "title": "What it asks", "say": [
    S("Part (a) me P aur Q ke naam; part (b) me R, symbol aur cells.",
      "पार्ट ए में पी और क्यू के नाम, पार्ट बी में आर, सिंबल और सेल्स।",
      "Part (a) wants the names of P and Q; part (b) wants R, the symbol and the cells."),
], "board": [
    {"at": 0, "type": "question"},
    {"at": 0.25, "type": "mark", "target": "pq", "style": "highlight"},
    {"at": 0.6, "type": "mark", "target": "reg", "style": "highlight"},
    {"at": 0.75, "type": "mark", "target": "sym", "style": "highlight"},
    {"at": 0.9, "type": "mark", "target": "cells", "style": "highlight"},
]}

# ---------------- ask 1, within 20 s, before any name is on the board: where does the antigen bind? (ask review 1, fix 1)
# Nothing on the screen tells an outsider: P is on a stem, Q on the side of an arm, R at the tip. The name of R follows from the reason.
s02 = {"id": "s02", "title": "Where the antigen binds", "say": [
    S("Antibody ka kaam antigen se bind karna hai.",
      "एंटीबॉडी का काम एंटीजन से बाइंड करना है।",
      "An antibody's job is to bind to an antigen."),
    S("Is Y par antigen kahan bind hoga: P, Q ya R?",
      "इस वाई पर एंटीजन कहाँ बाइंड होगा, पी, क्यू या आर?",
      "Where on this Y will the antigen bind: P, Q or R?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "antibody"},
    {"at": "ans", "type": "show", "ids": ["nS"]},
    {"at": "ok:1.2", "type": "status", "text": "R: the antigen binds at the tip of the arm", "tone": "green"},
], "ask": {"kind": "pick", "device": "where-on-figure", "prompt": "An antigen binds to this antibody. Tap where it binds: P, Q or R.", "xp": 10,
    "options": [
        {"v": "P", "t": "P", "say": [
            S("P stem ki ek chain par hai; antigen stem par bind nahi hota, phir socho.",
              "पी स्टेम की एक चेन पर है, एंटीजन स्टेम पर बाइंड नहीं होता, फिर सोचो।",
              "P is on a chain of the stem; the antigen does not bind to the stem, think again."),
        ]},
        {"v": "Q", "t": "Q", "say": [
            S("Q arm ki side wali chain par hai; binding site side par nahi, phir socho.",
              "क्यू आर्म की साइड वाली चेन पर है, बाइंडिंग साइट साइड पर नहीं, फिर सोचो।",
              "Q is on the chain along the side of the arm; the binding site is not on the side, think again."),
        ]},
        {"v": "R", "t": "R", "ok": True, "say": [
            S("Sahi pehchana!", "सही पहचाना!", "Rightly spotted!"),
            S("Antigen arm ki tip par bind hota hai: antigen-binding site.",
              "एंटीजन आर्म की टिप पर बाइंड होता है, एंटीजन बाइंडिंग साइट।",
              "The antigen binds at the tip of the arm: the antigen-binding site."),
        ]},
    ],
    "hint": [
        S("NCERT ka antibody figure yaad karo: antigen kis position par judta hai?",
          "एनसीईआरटी का एंटीबॉडी फ़िगर याद करो: एंटीजन किस पोज़ीशन पर जुड़ता है?",
          "Recall NCERT's antibody figure: where does the antigen attach?"),
    ]}}

# ---------------- part (a): Sir writes it himself, in NCERT's words ("two small called light chains and two longer called heavy chains")
s03 = {"id": "s03", "title": "Write (a)", "say": [
    S("Ab part (a): NCERT ke words me, do small chains light chains hain.",
      "अब पार्ट ए, एन सी ई आर टी के वर्ड्स में, दो स्मॉल चेन्स लाइट चेन्स हैं।",
      "Now part (a): in NCERT's words, the two small chains are light chains."),
    S("Aur do longer chains heavy chains hain.",
      "और दो लॉन्गर चेन्स हेवी चेन्स हैं।",
      "And the two longer chains are heavy chains."),
    S("P longer chain par hai, Q small chain par.",
      "पी लॉन्गर चेन पर है, क्यू स्मॉल चेन पर।",
      "P is on a longer chain, Q on a small chain."),
], "board": [
    {"at": 0, "type": "fig", "fig": "antibody"},
    {"at": 0.02, "type": "show", "ids": ["nS"]},
    {"at": 0.6, "type": "pulse", "ids": ["lightL", "lightR"]},
    {"at": 0.85, "type": "show", "ids": ["nL"]},
    {"at": 1.3, "type": "pulse", "ids": ["heavyL", "heavyR"]},
    {"at": 1.6, "type": "show", "ids": ["nH"]},
    {"at": 1.8, "type": "status", "text": "Small chains: light · longer chains: heavy", "tone": "blue"},
    {"at": 2.3, "type": "write", "text": "(a) P – Heavy chain; Q – Light chain.", "color": "green", "mark": "1"},
]}

# ---------------- part (b): ask 2, the student is the examiner of a part (b) (ask review 1, fix 2). The symbol and the cells are
# where the mark of (b) is lost; neither is on the board before the ask.
s04 = {"id": "s04", "title": "Check a student's (b)", "say": [
    S("Part (b) me teen cheezein hain: R, symbol aur cells.",
      "पार्ट बी में तीन चीज़ें हैं, आर, सिंबल और सेल्स।",
      "Part (b) has three things: R, the symbol and the cells."),
    S("Ek student ne part (b) aise likha hai.",
      "एक स्टूडेंट ने पार्ट बी ऐसे लिखा है।",
      "A student has written part (b) like this."),
    S("Examiner bano: kaunsi line sahi hai, kaunsi galat?",
      "एग्ज़ामिनर बनो, कौनसी लाइन सही है, कौनसी ग़लत?",
      "Be the examiner: which line is right, and which is wrong?"),
], "board": [
    {"at": 0, "type": "fig", "fig": "antibody", "size": "s"},   # the small size: the three lines to mark must all stay visible above the card at 360x640
    {"at": 0.02, "type": "show", "ids": ["nL", "nH", "nS"]},
    {"at": 1.2, "type": "copy", "lines": ["R – Antigen-binding site", "Symbol: HL", "Produced by T-lymphocytes"]},
], "ask": {"kind": "examine", "device": "be-the-examiner", "prompt": "Mark each line of the answer ✓ or ✗", "xp": 10,
    "lines": [
        {"ok": True, "say": [
            S("Figure par R ka label padho, aur line se milao, phir socho.",
              "फ़िगर पर आर का लेबल पढ़ो, और लाइन से मिलाओ, फिर सोचो।",
              "Read R's label on the figure and compare it with the line, think again."),
        ]},
        {"ok": False, "say": [
            S("Figure par heavy aur light chains count karo, phir socho.",
              "फ़िगर पर हेवी और लाइट चेन्स काउंट करो, फिर सोचो।",
              "Count the heavy and the light chains on the figure, think again."),
        ]},
        {"ok": False, "say": [
            S("Antibodies kaun se lymphocytes secrete karte hain, B ya T, phir socho.",
              "एंटीबॉडीज़ कौन से लिम्फ़ोसाइट्स सीक्रीट करते हैं, बी या टी, फिर सोचो।",
              "Which lymphocytes secrete antibodies, B or T, think again."),
        ]},
    ],
    "ok_say": [
        S("Bilkul!", "बिल्कुल!", "Exactly!"),
        S("Symbol H two L two hai, aur cells B-lymphocytes.",
          "सिंबल एच टू एल टू है, और सेल्स बी लिम्फ़ोसाइट्स।",
          "The symbol is H₂L₂, and the cells are B-lymphocytes."),
    ],
    "hint": [
        S("Har line ko NCERT ke words se milao: sahi hai ya galat?",
          "हर लाइन को एनसीईआरटी के वर्ड्स से मिलाओ: सही है या ग़लत?",
          "Compare each line with NCERT's words: right or wrong?"),
    ]}}

# part (b) as three points, each with its marks (ask review 1, fix 4). The teachers give 1 mark for the whole of (b); R ½, the symbol and the cells together ½ (final check: CBSE gives no quarter marks); the symbol line carries "answer": True so it stays in the end model answer.
s05 = {"id": "s05", "title": "Write (b) in three points", "say": [
    S("Ab sahi part (b): pehle R, antigen-binding site.",
      "अब सही पार्ट बी, पहले आर, एंटीजन बाइंडिंग साइट।",
      "Now the correct part (b): first R, the antigen-binding site."),
    S("Figure par do heavy aur do light chains hain, isliye H two L two.",
      "फ़िगर पर दो हेवी और दो लाइट चेन्स हैं, इसलिए एच टू एल टू।",
      "The figure has two heavy and two light chains, so H₂L₂."),
    S("Antibodies B-lymphocytes banate hain; T-lymphocytes sirf help karte hain.",
      "एंटीबॉडीज़ बी लिम्फ़ोसाइट्स बनाते हैं, टी लिम्फ़ोसाइट्स सिर्फ़ हेल्प करते हैं।",
      "B-lymphocytes produce antibodies; T-lymphocytes only help."),
    S("Teeno points likhoge, tabhi poora mark milega.",
      "तीनों पॉइंट्स लिखोगे, तभी पूरा मार्क मिलेगा।",
      "Write all three points; only then do you get the full mark."),
], "board": [
    {"at": 0.4, "type": "write", "text": "(b) R – Antigen-binding site.", "color": "green", "mark": "½"},
    {"at": 1.15, "type": "pulse", "ids": ["heavyL", "heavyR"]},
    {"at": 1.35, "type": "pulse", "ids": ["lightL", "lightR"]},
    {"at": 1.5, "type": "status", "text": "2 heavy (H) + 2 light (L) chains", "tone": "green"},
    {"at": 1.6, "type": "write", "wrap": True, "color": "green", "answer": True,
     "text": "The molecule has two heavy and two light chains, so it is represented as H_2L_2."},
    {"at": 2.2, "type": "write", "wrap": True, "text": "Antibodies are produced by B-lymphocytes.", "color": "green", "mark": "½"},
    {"at": 2.7, "type": "write", "text": "Not T-lymphocytes: they only help B-cells", "color": "red", "size": "sm"},
]}

L = {
    "id": "c12-bio-health-disease-01", "rules": 2, "class": 12, "subject": "Biology", "chapter": "Human Health and Disease",
    "pattern": "standard-diagram", "format": "diagram", "topic": "Structure of an antibody molecule",
    "title": "Antibody: name P, Q and R", "marks": 2,
    "source": {"label": "Competency-based question · teachers' bank"},
    "style": {"hook": "common-mistake", "opening": "read-and-mark", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"},
    "question": {
        "text": "The figure given below shows the structure of an antibody molecule.",
        "parts": ["(a) Identify the parts labelled [[pq|P and Q]]. [1]",
                  "(b) Name the [[reg|region R]]. Write the [[sym|symbolic representation]] of this molecule and name the [[cells|cells that produce it]]. [1]"],
        "figure": "antibody_q"},
    "hook": {"title": "Class 12 · Human Health and Disease · 2 marks",
             "text": "Part (b) asks three things for one mark. Most students write only one of them."},
    "intro": [
        S("Antibody ke is diagram me marks sirf sahi naam ke hain.",
          "एंटीबॉडी के इस डायग्राम में, मार्क्स सिर्फ़ सही नाम के हैं।",
          "In this diagram of an antibody, the marks are only for the right names."),
    ],
    "parts": [
        {"key": "a", "label": "(a)", "title": "P and Q", "marks": 1},
        {"key": "b", "label": "(b)", "title": "R, the symbol and the cells", "marks": 1,
         "carry": ["From (a): P – Heavy chain; Q – Light chain"],
         "say": [S("Part (a) se: longer chains heavy chains hain, small chains light chains.",
                   "पार्ट ए से, लॉन्गर चेन्स हेवी चेन्स हैं, स्मॉल चेन्स लाइट चेन्स।",
                   "From part (a): the longer chains are heavy chains, the small chains are light chains.")]},
    ],
    "figures": {"antibody": lesson_copy(RAW), "antibody_q": question_copy(RAW)},
    "sections": [
        {"id": "ask", "title": "What it asks", "scenes": [s01]},
        {"id": "bind", "title": "Where the antigen binds", "scenes": [s02]},
        {"id": "pq", "title": "(a) P and Q on the Y", "part": "a", "scenes": [s03]},
        {"id": "r", "title": "(b) R, the symbol, the cells", "part": "b", "scenes": [s04, s05]},
    ],
    "remember": ["R is a region: the antigen-binding site", "(b) asks three things: R, H_2L_2, B-lymphocytes"],
    "words": [
        ["antibody", "A protein the body makes to bind a particular antigen and help fight it.", "The Y-shaped molecule in the question's figure."],
        ["antigen", "A foreign substance, such as part of a pathogen, that the body's immune system responds to.", "The antibody binds to it."],
        ["peptide chain", "A chain of amino acids joined together.", "The antibody is built from four of them."],
        ["symbolic representation", "A short symbol that shows what a molecule is made of.", "Part (b) asks for it for the antibody."],
    ],
    "end": {"title": "Antibody: names, symbol and cells", "answer": True,
            "say": [
                S("Yaad rakho: R chain nahi, region hai, antigen-binding site.",
                  "याद रखो, आर चेन नहीं, रीजन है, एंटीजन बाइंडिंग साइट।",
                  "Remember: R is not a chain but a region, the antigen-binding site."),
                S("Aur part (b) me symbol aur cells likhna mat bhoolna.",
                  "और पार्ट बी में सिंबल और सेल्स लिखना मत भूलना।",
                  "And in part (b), do not forget to write the symbol and the cells."),
            ],
            "remember_at": [0.35, 1.3]},
}

if __name__ == '__main__':
    out = os.path.join(HERE, 'lesson.json')
    json.dump(L, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', os.path.relpath(out))
