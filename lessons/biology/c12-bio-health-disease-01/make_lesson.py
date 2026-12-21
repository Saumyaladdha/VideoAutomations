#!/usr/bin/env python3
"""Writes lesson.json for c12-bio-health-disease-01 (figures read from fig_antibody.svg, fig_ncert74.svg and fig_army.svg).
Visual rework: guess first (estimate) checked on NCERT 7.4, the Y drawn part by part, H_2L_2 written after the count, a lightning round on R, the army picture for the cells.
usage: python3 lessons/biology/c12-bio-health-disease-01/make_lesson.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(n): return open(os.path.join(HERE, f'fig_{n}.svg')).read().strip()
def question_copy(svg):
    """The question screen shows a figure with every part visible (the player does not hide parts there),
    so the question card gets a copy with only the parts that are on from the start: no names, no tap areas."""
    out = re.sub(r'<g data-p="(nL|nH|nS)">.*?</g>', '', svg)
    out = re.sub(r'<g data-pick="[a-z]+">.*?</g>', '', out)
    assert 'chain<' not in out and 'site<' not in out and 'data-pick' not in out
    return out
def drawn_copy(svg):
    """Section 1 draws the Y part by part as Sir tells the story: the question copy, with the chains, bars, ticks and pointers
    hidden at the start (no data-on), so each "show" brings one in."""
    out = question_copy(svg)
    for k in ('bars', 'lightL', 'lightR', 'heavyL', 'heavyR', 'tickL', 'tickR', 'pP', 'pQ', 'pR'):
        out, n = re.subn(f'<g data-p="{k}" data-on>', f'<g data-p="{k}">', out); assert n == 1, k
    assert ' data-on' not in out
    return out

L = {
 "id": "c12-bio-health-disease-01", "class": 12, "subject": "Biology", "chapter": "Human Health and Disease",
 "pattern": "standard-diagram", "format": "diagram", "topic": "Structure of an antibody molecule",
 "title": "Antibody: name P, Q and R", "marks": 2,
 "source": {"label": "Competency-based question · teachers' bank"},
 "style": {"hook": "common-mistake", "opening": "draw-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"},
 "question": {
  "text": "The figure given below shows the structure of an [[ab|antibody molecule]].",
  "parts": ["(a) Identify the parts labelled [[pq|P and Q]]. [1]",
            "(b) Name the [[reg|region R]]. Write the [[sym|symbolic representation]] of this molecule and name the [[cells|cells that produce it]]. [1]"],
  "figure": "antibody_q"},
 "hook": {"title": "Class 12 · Human Health and Disease · 2 marks",
          "text": "P and Q are chains, so most students name R as a chain too. That is where the mark goes."},
 "intro": [
  S("Ghabrao mat, do marks ka ye diagram question ek game ki tarah karte hain.",
    "घबराओ मत, दो मार्क्स का ये डायग्राम क्वेश्चन, एक गेम की तरह करते हैं।",
    "Don't worry, let's do this two-mark diagram question like a little game."),
  S("P aur Q chains hain, to bachche R ko bhi chain likh dete hain, aur wahin mark kat-ta hai.",
    "पी और क्यू चेन्स हैं, तो बच्चे आर को भी चेन लिख देते हैं, और वहीं मार्क कटता है।",
    "P and Q are chains, so students write R as a chain too, and that is where the mark goes.")],
 "parts": [{"key": "a", "label": "(a)", "marks": 1}, {"key": "b", "label": "(b)", "marks": 1}],
 "figures": {"antibody": fig("antibody"), "antibody_q": question_copy(fig("antibody")), "antibody_draw": drawn_copy(fig("antibody")),
             "ncert74": fig("ncert74"), "army": fig("army")},
 "sections": [
  {"id": "guess", "title": "Your guess", "scenes": [
   {"id": "s01", "title": "The army",
    "say": [
     S("Riya ko cold hua: uski body me germ ghusa, to blood ne Y shape ke antibody molecules ki army bhej di.",
       "रिया को कोल्ड हुआ, उसकी बॉडी में जर्म घुसा, तो ब्लड ने वाई शेप के एंटीबॉडी मॉलिक्यूल्स की आर्मी भेज दी।",
       "Riya caught a cold: a germ got into her body, so her blood sent out an army of Y-shaped antibody molecules.")],
    "board": [
     {"at": 0, "type": "question"},
     {"at": 0, "type": "fig", "fig": "antibody_draw"},
     {"at": 0.4, "type": "show", "ids": ["heavyL", "heavyR"]},
     {"at": 0.48, "type": "show", "ids": ["bars"]},
     {"at": 0.6, "type": "show", "ids": ["lightL", "lightR", "tickL", "tickR"]},
     {"at": 0.8, "type": "mark", "target": "ab", "style": "underline"}]},
   {"id": "s02", "title": "Guess the chains",
    "say": [
     S("Ek guess lagao: ye ek Y kitni chains se bana hai?",
       "एक गेस लगाओ, ये एक वाई कितनी चेन्स से बना है?",
       "Take a guess: how many chains is this one Y made of?")],
    "board": [
     {"at": 0.3, "type": "status", "text": "Guess now, check it later", "tone": "amber"},
     {"at": "ok:1.45", "type": "mark", "target": "sym", "style": "highlight"}],
    "ask": {"kind": "estimate", "device": "estimate-first", "prompt": "How many chains make one Y?", "xp": 10,
     "min": 0, "max": 8, "step": 1, "unit": "", "answer": 4, "close": 0, "start": 1,
     "ok_say": [
      S("Wah, chaar hi hain!",
        "वाह, चार ही हैं!",
        "Wow, there are exactly four!"),
      S("Par kyun chaar, ye part (b) ka symbol likhte waqt gin ke check karenge.",
        "पर क्यों चार, ये पार्ट बी का सिंबल लिखते वक़्त गिन के चेक करेंगे।",
        "But why four: we will count and check it when we write the symbol in part (b).")],
     "far_say": [
      S("Answer chaar hai, dhyan se dekho, har arm me do chains saath chalti hain.",
        "आंसर चार है, ध्यान से देखो, हर आर्म में दो चेन्स साथ चलती हैं।",
        "The answer is four; look closely, two chains run together in each arm."),
      S("Par kyun chaar, ye part (b) ka symbol likhte waqt gin ke check karenge.",
        "पर क्यों चार, ये पार्ट बी का सिंबल लिखते वक़्त गिन के चेक करेंगे।",
        "But why four: we will count and check it when we write the symbol in part (b).")]}},
   {"id": "s03", "title": "What it asks",
    "say": [
     S("Ye pointers dekho: part (a) me P aur Q ke naam chahiye.",
       "ये पॉइंटर्स देखो, पार्ट ए में पी और क्यू के नाम चाहिए।",
       "Look at these pointers: part (a) wants the names of P and Q."),
     S("Part (b) me region R, aur saath me cells bhi, sab ek hi mark me.",
       "पार्ट बी में रीजन आर, और साथ में सेल्स भी, सब एक ही मार्क में।",
       "Part (b) has region R, and the cells along with it, all in one mark.")],
    "board": [
     {"at": 0.15, "type": "show", "ids": ["pP"]},
     {"at": 0.25, "type": "show", "ids": ["pQ"]},
     {"at": 0.75, "type": "mark", "target": "pq", "style": "highlight"},
     {"at": 1.2, "type": "show", "ids": ["pR"]},
     {"at": 1.3, "type": "mark", "target": "reg", "style": "highlight"},
     {"at": 1.55, "type": "mark", "target": "cells", "style": "highlight"}]}]},
  {"id": "pq", "title": "(a) P and Q on the Y", "part": "a", "scenes": [
   {"id": "s04", "title": "Which chain is which",
    "say": [
     S("Chaar me se do long hain, do small, aur NCERT inhe heavy aur light chain kehti hai.",
       "चार में से दो लॉन्ग हैं, दो स्मॉल, और एन सी ई आर टी इन्हें हेवी और लाइट चेन कहती है।",
       "Of the four, two are long and two are small, and NCERT calls them heavy and light chains."),
     S("P ka pointer ek chain par hai, Q ka doosri par, to batao, light chain kaun si hai?",
       "पी का पॉइंटर एक चेन पर है, क्यू का दूसरी पर, तो बताओ, लाइट चेन कौन सी है?",
       "P's pointer is on one chain and Q's on the other, so tell me: which one is a light chain?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "antibody"},
     {"at": 0.2, "type": "pulse", "ids": ["heavyL", "heavyR"]},
     {"at": 0.35, "type": "pulse", "ids": ["lightL", "lightR"]},
     {"at": 0.45, "type": "status", "text": "4 peptide chains: 2 long, 2 small", "tone": "blue"},
     {"at": 1.1, "type": "pulse", "ids": ["pP"]},
     {"at": 1.3, "type": "pulse", "ids": ["pQ"]},
     {"at": "ok:1.5", "type": "show", "ids": ["nL"]},
     {"at": "ok:1.85", "type": "show", "ids": ["nH"]},
     {"at": "ok:2.2", "type": "pulse", "ids": ["pQ"]},
     {"at": "ok:2.6", "type": "pulse", "ids": ["pP"]},
     {"at": "ok:2.75", "type": "write", "text": "(a) P – Heavy chain; Q – Light chain.", "color": "green", "mark": "1"}],
    "ask": {"kind": "pick", "device": "where-on-figure", "prompt": "Which one is a light chain?", "xp": 10,
     "options": [
      {"v": "heavy", "t": "a long chain", "say": [
        S("Ye chain stem se arm ki tip tak jaati hai, Y ki sabse long chain yahi hai.",
          "ये चेन स्टेम से आर्म की टिप तक जाती है, वाई की सबसे लॉन्ग चेन यही है।",
          "This chain runs from the stem to the tip of the arm; it is the longest chain of the Y."),
        S("Naam par dhyan do, light chain kaisi hogi, phir socho.",
          "नाम पर ध्यान दो, लाइट चेन कैसी होगी, फिर सोचो।",
          "Look at the name, think what a light chain would be like, and think again.")]},
      {"v": "light", "t": "a short chain", "ok": True, "say": [
        S("Sahi pehchana!",
          "सही पहचाना!",
          "Rightly spotted!"),
        S("NCERT ke words me, small chains light hain, longer chains heavy.",
          "एन सी ई आर टी के वर्ड्स में, स्मॉल चेन्स लाइट हैं, लॉन्गर चेन्स हेवी।",
          "In NCERT's words, the small chains are light and the longer chains are heavy."),
        S("To Q light chain hai, aur P heavy chain.",
          "तो क्यू लाइट चेन है, और पी हेवी चेन।",
          "So Q is a light chain, and P is a heavy chain.")]},
      {"v": "site", "t": "tip of an arm", "say": [
        S("Ye arm ki tip hai, yahan dono chains khatam hoti hain, ye khud chain nahi hai.",
          "ये आर्म की टिप है, यहाँ दोनों चेन्स ख़त्म होती हैं, ये ख़ुद चेन नहीं है।",
          "This is the tip of an arm, where both chains end; it is not a chain itself."),
        S("Poori chain dhoondho, phir socho.",
          "पूरी चेन ढूँढो, फिर सोचो।",
          "Find a whole chain, then think again.")]}],
     "hint": [S("Dono tarah ki chains ki length compare karo.",
                "दोनों तरह की चेन्स की लेंथ कंपेयर करो।",
                "Compare the lengths of the two kinds of chain.")]}},
   ]},
  {"id": "r", "title": "(b) R on the Y", "part": "b", "scenes": [
   {"id": "s05", "title": "R is a region",
    "say": [
     S("R par hi mark kat-ta hai: dekho, R ka pointer kisi chain ko nahi chhoota.",
       "आर पर ही मार्क कटता है, देखो, आर का पॉइंटर किसी चेन को नहीं छूता।",
       "R is where the mark is lost: look, R's pointer touches no chain."),
     S("To jaldi batao, R kya hai?",
       "तो जल्दी बताओ, आर क्या है?",
       "So tell me quickly: what is R?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "antibody"},
     {"at": 0.62, "type": "pulse", "ids": ["pR"]},
     {"at": 0.85, "type": "status", "text": "Pointer R touches no chain", "tone": "red"},
     {"at": 1.3, "type": "pulse", "ids": ["pR"]},
     {"at": "ok:0.3", "type": "pulse", "ids": ["pR"]},
     {"at": "ok:0.7", "type": "show", "ids": ["nS"]},
     {"at": "ok:1.5", "type": "write", "text": "(b) R – Antigen-binding site.", "color": "green"}],
    "ask": {"kind": "lightning", "device": "quick-recall", "prompt": "True or false? Look at R on the Y.", "seconds": 20, "xp": 10,
     "cards": [
      {"t": "R is a third chain.", "true": False},
      {"t": "R is the place at the arm's tip where the antigen fits.", "true": True},
      {"t": "R is formed by the tips of a heavy and a light chain.", "true": True}],
     "ok_say": [
      S("Dono chains ke tips jahan milte hain, wahi region antigen ko pakadta hai.",
        "दोनों चेन्स के टिप्स जहाँ मिलते हैं, वही रीजन एंटीजन को पकड़ता है।",
        "The region where the tips of the two chains meet is the one that holds the antigen."),
      S("To R hai antigen-binding site.",
        "तो आर है, एंटीजन बाइंडिंग साइट।",
        "So R is the antigen-binding site.")]}}]},
  {"id": "symbol", "title": "(b) Check your guess", "part": "b", "scenes": [
   {"id": "s06", "title": "Count the chains",
    "say": [
     S("Ab guess check karo, NCERT ki Figure 7.4 par, tips par antigen-binding site.",
       "अब गेस चेक करो, एन सी ई आर टी की फ़िगर सेवन पॉइंट फ़ोर पर, टिप्स पर एंटीजन बाइंडिंग साइट।",
       "Now check your guess on NCERT Figure 7.4, with the antigen-binding site at the tips."),
     S("Ye ek, do heavy chains, aur ye ek, do light chains, kul chaar.",
       "ये एक, दो हेवी चेन्स, और ये एक, दो लाइट चेन्स, कुल चार।",
       "Here are one, two heavy chains, and one, two light chains: four in all."),
     S("Heavy ka H, light ka L, dono do-do, to H two L two, yahi tumhara chaar wala guess hai.",
       "हेवी का एच, लाइट का एल, दोनों दो दो, तो एच टू एल टू, यही तुम्हारा चार वाला गेस है।",
       "H for heavy, L for light, two of each, so H two L two: this is your guess of four.")],
    "board": [
     {"at": 0, "type": "fig", "fig": "ncert74"},
     {"at": 0.8, "type": "show", "ids": ["tS"]},
     {"at": 1.1, "type": "show", "ids": ["h1"]},
     {"at": 1.18, "type": "show", "ids": ["h2"]},
     {"at": 1.3, "type": "show", "ids": ["tH"]},
     {"at": 1.55, "type": "show", "ids": ["l1"]},
     {"at": 1.63, "type": "show", "ids": ["l2"]},
     {"at": 1.75, "type": "show", "ids": ["tL"]},
     {"at": 1.9, "type": "status", "text": "Your guess: 4 = 2 heavy + 2 light ✓", "tone": "green"},
     {"at": 2.5, "type": "write", "text": "The molecule has two heavy and two light chains, so it is represented as H_2L_2.", "color": "green", "wrap": True}]}]},
  {"id": "cells", "title": "(b) The cells", "part": "b", "scenes": [
   {"id": "s07", "title": "Who makes it",
    "say": [
     S("Part (b) ki last cheez: Riya ke blood me ye army kaun bhejta hai?",
       "पार्ट बी की लास्ट चीज़, रिया के ब्लड में ये आर्मी कौन भेजता है?",
       "The last thing in part (b): who sends this army into Riya's blood?"),
     S("Pathogen aate hi ye cell proteins ki army blood me bhejta hai, yahi antibodies hain.",
       "पैथोजन आते ही ये सेल, प्रोटीन्स की आर्मी ब्लड में भेजता है, यही एंटीबॉडीज़ हैं।",
       "As soon as a pathogen comes, this cell sends an army of proteins into the blood; these are the antibodies."),
     S("To batao, kaun se cells?",
       "तो बताओ, कौन से सेल्स?",
       "So tell me: which cells?")],
    "board": [
     {"at": 0, "type": "fig", "fig": "army"},
     {"at": 0.75, "type": "show", "ids": ["cell", "cellq"]},
     {"at": 1.05, "type": "show", "ids": ["germ"]},
     {"at": 1.4, "type": "show", "ids": ["flow", "army1"]},
     {"at": 1.75, "type": "show", "ids": ["army2"]},
     {"at": "ok:1.25", "type": "swap", "hide": ["cellq"], "show": ["cellname"]},
     {"at": "ok:1.6", "type": "write", "text": "Antibodies are produced by B‑lymphocytes.", "color": "green", "wrap": True, "mark": "1"}],
    "ask": {"kind": "mcq", "device": "next-step", "prompt": "Which cells produce antibodies?", "xp": 10,
     "options": [
      {"v": "t", "t": "T-lymphocytes", "say": [
        S("T-cells is kaam me help zaroor karte hain, par antibodies khud secrete nahi karte.",
          "टी सेल्स इस काम में हेल्प ज़रूर करते हैं, पर एंटीबॉडीज़ ख़ुद सीक्रीट नहीं करते।",
          "T-cells do help in this work, but they do not secrete antibodies themselves."),
        S("Secrete kaun karta hai, phir socho.",
          "सीक्रीट कौन करता है, फिर सोचो।",
          "Think again about who secretes them.")]},
      {"v": "mac", "t": "Macrophages", "say": [
        S("Macrophages microbes ko phagocytose karke destroy karte hain, proteins ki army nahi banate.",
          "मैक्रोफ़ेजेज़ माइक्रोब्स को फ़ैगोसाइटोज़ करके डिस्ट्रॉय करते हैं, प्रोटीन्स की आर्मी नहीं बनाते।",
          "Macrophages phagocytose and destroy microbes; they do not make an army of proteins."),
        S("Army kaun bhejta hai, phir socho.",
          "आर्मी कौन भेजता है, फिर सोचो।",
          "Think again about who sends the army.")]},
      {"v": "b", "t": "B-lymphocytes", "ok": True, "say": [
        S("Shabaash, bilkul theek!",
          "शाबाश, बिल्कुल ठीक!",
          "Well done, exactly right!"),
        S("B-lymphocytes antibodies banate hain, T-cells sirf help karte hain.",
          "बी लिम्फ़ोसाइट्स एंटीबॉडीज़ बनाते हैं, टी सेल्स सिर्फ़ हेल्प करते हैं।",
          "B-lymphocytes make antibodies; T-cells only help."),
        S("Part (b) ki teeno cheezein copy par aa gayin, tabhi (b) ka poora ek mark, total do marks.",
          "पार्ट बी की तीनों चीज़ें कॉपी पर आ गईं, तभी बी का पूरा एक मार्क, टोटल दो मार्क्स।",
          "All three things of part (b) are on the copy; only then is (b)'s full one mark earned: two marks in all.")]},
      {"v": "mast", "t": "Mast cells", "say": [
        S("Mast cells allergy me histamine aur serotonin release karte hain, antibodies nahi.",
          "मास्ट सेल्स एलर्जी में हिस्टामीन और सेरोटोनिन रिलीज़ करते हैं, एंटीबॉडीज़ नहीं।",
          "Mast cells release histamine and serotonin in allergy, not antibodies."),
        S("To ye army kiski hai, phir socho.",
          "तो ये आर्मी किसकी है, फिर सोचो।",
          "Think again about whose army this is.")]}],
     "hint": [S("Ye lymphocytes ka kaam hai, aur lymphocytes do tarah ke hote hain.",
                "ये लिम्फ़ोसाइट्स का काम है, और लिम्फ़ोसाइट्स दो तरह के होते हैं।",
                "This is the work of lymphocytes, and lymphocytes are of two kinds.")]}}]}],
 "remember": ["Longer chain: heavy · small chain: light", "Tip of the arm: antigen-binding site", "H_2L_2, produced by B-lymphocytes"],
 "words": [
  ["antibody", "A protein the body makes to bind a particular antigen and help fight it.", "The Y-shaped molecule in the question's figure."],
  ["antigen", "A foreign substance, such as part of a pathogen, that the body's immune system responds to.", "The antibody binds to it."],
  ["peptide chain", "A chain of amino acids joined together.", "The antibody is built from four of them."],
  ["symbolic representation", "A short symbol that shows what a molecule is made of.", "Part (b) asks for it for the antibody."]],
 "end": {"title": "Antibody: names, symbol and cells", "card": "(b) asks three things: write all three",
  "card_at": 1.6,
  "say": [
   S("Shuru ka guess yaad hai, chaar chains, isiliye H two L two.",
     "शुरू का गेस याद है, चार चेन्स, इसलिए एच टू एल टू।",
     "Remember the first guess: four chains, so H two L two."),
   S("Exam tip: letter, dash, naam, aur part (b) ki teeno cheezein alag likho.",
     "एग्ज़ाम टिप, लेटर, डैश, नाम, और पार्ट बी की तीनों चीज़ें अलग लिखो।",
     "Exam tip: write the letter, a dash, then the name, and write all three things of part (b) separately."),
   S("Yaad rakho: longer chain heavy, small chain light, arm ki tip antigen-binding site, aur banate hain B-lymphocytes.",
     "याद रखो, लॉन्गर चेन हेवी, स्मॉल चेन लाइट, आर्म की टिप एंटीजन बाइंडिंग साइट, और बनाते हैं बी लिम्फ़ोसाइट्स।",
     "Remember: the longer chain is heavy, the small chain is light, the tip of the arm is the antigen-binding site, and B-lymphocytes make it.")],
  "remember_at": [2.3, 2.6, 2.9]}}

json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote lesson.json')
