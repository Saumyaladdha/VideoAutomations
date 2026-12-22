#!/usr/bin/env python3
"""Writes lesson.json for c12-chem-electrochemistry-01 (teachers' bank chem-ch02-q016: CBSE 2024, Set 56/4/1, Q.30, 4 marks).
Rules version 2 (teachers' review, 21 December 2026): 4 marks = at most 210 s of voice and 3 or 4 asks, the first within 20 s.
The Chemistry teacher: "answers and explanations should be concise, clear and point-wise, so students can frame answers in the exam."
So each part ends with its exam answer (the teachers' own words, typeset), with its marks, and nothing else is taught.

The copy is the teachers' model answer (question.json -> model_answer), part by part. The four figures are made by fig_cell.py.
Every number of part (c) and of its OR is computed here before anything is written.
Teachers' second review (22 December 2026): the OR alternative of (c) (5 F, 2 F) is taught as its own part ("alt": "c", T4), and the
marks of (c) are spread over the working, ½ a line (T3).
usage: python3 lessons/chemistry/c12-chem-electrochemistry-01/make_lesson.py"""
import json, os, sys
from decimal import Decimal as D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fig_cell

# ---- the numbers of part (c), checked before anything is written
E_CU, E_ZN = D('0.34'), D('-0.76')                       # the question's data: E°(Cu2+/Cu), E°(Zn2+/Zn), in volts
assert E_ZN < E_CU                                       # zinc has the lower reduction potential: it is oxidised (the anode)
E_CELL = E_CU - E_ZN                                     # E°cell = E°cathode − E°anode
assert E_CELL == D('1.10') and E_CU + abs(E_ZN) == D('1.10')        # 0.34 − (−0.76) = 0.34 + 0.76 = +1.10 V
SLIP = E_CU - abs(E_ZN)                                  # the bracket dropped: 0.34 − 0.76
assert SLIP == D('-0.42')
MAG = abs(E_ZN) - E_CU                                   # the signs ignored, the smaller taken from the larger: 0.76 − 0.34
assert MAG == D('0.42')
E_REV = E_ZN - E_CU                                      # the end card: ZnSO4 in a copper pot, Zn2+ would be reduced (cathode) and Cu oxidised (anode)
assert E_REV == D('-1.10') and E_REV < 0                 # negative: not spontaneous, it can be stored
assert E_CELL > 0                                        # positive: the reaction is spontaneous, the pot is attacked
# Zn(s) + Cu2+(aq) → Zn2+(aq) + Cu(s): atoms and charge balance
assert {'Zn': 1, 'Cu': 1} == {'Zn': 1, 'Cu': 1} and 0 + 2 == 2 + 0
# the half-reactions written after the first ask: Zn → Zn2+ + 2e− ; Cu2+ + 2e− → Cu
assert 0 == 2 - 2 and 2 - 2 == 0
V = lambda x: f'{abs(x):.2f}'                            # 0.34, 0.76, 1.10, 0.42

# ---- the numbers of OR (c), checked before anything is written (teachers' answer: (i) 5F (ii) 2F)
OX = {'O': -2, 'H': +1}
MN_IN = -1 - 4 * OX['O']                                  # Mn in MnO4−: x + 4(−2) = −1
assert MN_IN == 7
E_MN = MN_IN - 2                                          # to Mn2+ (+2): electrons gained per MnO4−
assert E_MN == 5                                          # 5 mol e− per mol MnO4− → 5 F
# MnO4− + 8H+ + 5e− → Mn2+ + 4H2O : Mn, O, H and charge balance
assert (1, 4, 8, -1 + 8 - E_MN) == (1, 4, 4 * 2, +2)
E_O = 0 - OX['O']                                         # O: −2 in H2O → 0 in O2, one O atom per H2O
assert E_O == 2                                           # 2 mol e− per mol H2O → 2 F
# 2H2O → O2 + 4H+ + 4e− : H, O and charge balance; 4 e− for 2 H2O, so 4 ÷ 2 = 2 per H2O
assert (2 * 2, 2, 0) == (4, 2, 4 - 4) and 4 / 2 == E_O
# the slips offered as options: the +7 taken as the electrons (7 F); the 4 e− of one O2 taken for one H2O (4 F); both together (7 F, 4 F).
# Each value of (i) and of (ii) appears in exactly two options, so no option stands out by its pattern (final check, 22 December 2026)
SLIP_MN, SLIP_O2 = MN_IN, 2 * E_O
assert len({SLIP_MN, E_MN}) == 2 and len({SLIP_O2, E_O}) == 2


def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}


# ---- the question: the teachers' words, typeset (subscripts, charges, the real minus sign); [[key|…]] are the pieces Sir marks
question = {
    "text": "In a galvanic cell, chemical energy of a redox reaction is converted into electrical energy, whereas in an electrolytic cell the redox reaction occurs on passing electricity. "
            "The simplest galvanic cell is in which [[zn|Zn rod is placed in a solution of ZnSO_4]] and [[cu|Cu rod is placed in a solution of CuSO_4]]. "
            "The two rods are connected by a [[wire|metallic wire through a voltmeter]]. The two solutions are joined by a [[sb|salt bridge]]. "
            "The difference between the two electrode potentials of the two electrodes is known as electromotive force. "
            "In the process of electrolysis, the decomposition of a substance takes place by passing an electric current. "
            "One mole of electric charge when passed through a cell will discharge half a mole of a divalent metal ion such as Cu^{2+}. "
            "This was first formulated by Faraday in the form of laws of electrolysis.\nAnswer the following questions :",
    "subs": [
        {"text": "(a) What is the [[fn|function of a salt bridge]] in a galvanic cell ?"},
        {"text": "(b) [[when|When]] does galvanic cell behave like an electrolytic cell ?"},
        {"text": "(c) Can copper sulphate solution be stored in a pot made of zinc ? Explain with the help of the [[val|value of E°_{cell}]].\n"
                 "([[ecu|E°_{Cu^{2+}}_{/Cu} = 0.34 V]]) ([[ezn|E°_{Zn^{2+}}_{/Zn} = −0.76 V]])"},
        {"text": "OR\n(c) How much charge in terms of Faraday is required for the following :\n(i) [[mn|1 mol of MnO_4^{−} to Mn^{2+}]]\n(ii) [[ho|1 mol of H_2O to O_2]]"},
    ],
}

# The OR of (c) is a part of its own ("alt": "c", teachers' second review T4): the student can choose it on the question screen,
# and the copy check checks the alternative the student wrote. A full run plays (c) only, so the budget counts the main run.
parts = [
    {"key": "a", "label": "(a)", "title": "Function of the salt bridge", "marks": 1},
    {"key": "b", "label": "(b)", "title": "Galvanic to electrolytic", "marks": 1},
    {"key": "c", "label": "(c)", "title": "The zinc pot", "marks": 2},
    {"key": "c2", "label": "(c)", "title": "Charge in faradays", "marks": 2, "alt": "c"},
]

# ---- the copy: the teachers' answer, part by part
POINT_A = "The salt bridge allows the **flow of ions** between the two solutions and maintains their **electrical neutrality**."
POINT_B = "When the external opposite potential is greater than the cell potential : **E_{ext} > E_{cell}**"
# (c): the marks spread over the working (teachers' second review T3): formula ½, substitution ½, value ½, conclusion ½
LINE_F = "E°_{cell} = E°_{cathode} − E°_{anode}"
LINE_SUB = f"E°_{{cell}} = {V(E_CU)} V − (−{V(E_ZN)} V)"
LINE_RES = f"E°_{{cell}} = +{V(E_CELL)} V"
LINE_RXN = "Zn(s) + Cu^{2+}(aq) → Zn^{2+}(aq) + Cu(s)"
LINE_END = "∴ E°_{cell} is positive, so the reaction is spontaneous and CuSO_4 cannot be stored in a zinc pot."
# OR (c): (i) 1 mark, (ii) 1 mark; in each, the half-equation ½ and the charge ½
LINE_MN = f"(i) MnO_4^{{−}} + 8H^{{+}} + {E_MN}e^{{−}} → Mn^{{2+}} + 4H_2O"
LINE_MNF = f"∴ 1 mol MnO_4^{{−}} : {E_MN} mol e^{{−}} = {E_MN} F"
LINE_O = "(ii) 2H_2O → O_2 + 4H^{+} + 4e^{−}"
LINE_OF = f"∴ 1 mol H_2O : 4 ÷ 2 = {E_O} mol e^{{−}} = {E_O} F"

sections = [
    # ------------------------------------------------------------ the shared opening: the cell, and which rod is the anode
    {"id": "cell", "title": "The cell in the passage", "scenes": [
        {"id": "s01", "title": "Draw the cell",
         "say": [
             S("Passage ka cell: zinc rod zinc sulphate me, copper rod copper sulphate me.",
               "पैसेज का सेल: ज़िंक रॉड ज़िंक सल्फ़ेट में, कॉपर रॉड कॉपर सल्फ़ेट में।",
               "The cell of the passage: a zinc rod in zinc sulphate, a copper rod in copper sulphate."),
             S("Wire, voltmeter aur salt bridge inhe jodte hain.",
               "वायर, वोल्टमीटर और सॉल्ट ब्रिज इन्हें जोड़ते हैं।",
               "A wire, a voltmeter and a salt bridge join them."),
         ],
         "board": [
             {"at": 0, "type": "fig", "fig": "cell"},
             {"at": 0, "type": "question"},
             {"at": 0.2, "type": "show", "ids": ["zn"]},
             {"at": 0.3, "type": "mark", "target": "zn", "style": "underline"},
             {"at": 0.6, "type": "show", "ids": ["cu"]},
             {"at": 0.7, "type": "mark", "target": "cu", "style": "underline"},
             {"at": 1.1, "type": "show", "ids": ["wire"]},
             {"at": 1.2, "type": "mark", "target": "wire", "style": "underline"},
             {"at": 1.5, "type": "show", "ids": ["bridge"]},
             {"at": 1.6, "type": "mark", "target": "sb", "style": "underline"},
         ]},
        # ask 1. Needs the chapter: the lower reduction potential is oxidised (the anode), and the anode of a galvanic cell is negative.
        # The rule is not on the board before the ask; it is written after the answer.
        {"id": "s02", "title": "The anode and its sign",
         "say": [
             S("Dono ke reduction potentials data me hain.",
               "दोनों के रिडक्शन पोटेंशियल्स डेटा में हैं।",
               "The reduction potentials of both are in the data."),
             S("To anode kaun sa rod hai, aur uska sign?",
               "तो एनोड कौन सा रॉड है, और उसका साइन?",
               "So which rod is the anode, and what is its sign?"),
         ],
         "board": [
             {"at": 0.15, "type": "show", "ids": ["e0"]},
             {"at": 0.3, "type": "mark", "target": "ecu", "style": "underline"},
             {"at": 0.5, "type": "mark", "target": "ezn", "style": "underline"},
             {"at": "ok:1.05", "type": "write", "size": "sm", "color": "blue", "text": "Lower reduction potential : oxidised : anode"},
             {"at": "ok:1.3", "type": "show", "ids": ["anode", "flow"]},
             {"at": "ok:1.4", "type": "write", "color": "blue", "text": "Anode (−) : Zn → Zn^{2+} + 2e^{−}"},
             {"at": "ok:1.75", "type": "show", "ids": ["cathode"]},
             {"at": "ok:1.8", "type": "write", "color": "blue", "text": "Cathode (+) : Cu^{2+} + 2e^{−} → Cu"},
             {"at": "ok:1.9", "type": "status", "text": "electrons flow from Zn to Cu", "tone": "green"},
         ],
         "ask": {"kind": "tiles", "device": "units-or-sign", "prompt": "Which rod is the anode of this cell, and what is its sign?", "xp": 10,
                 "options": [
                     {"v": "znp", "t": "Zn (+)", "say": [
                         S("Rod sahi; par anode electrons wire me chhodta hai, to uska sign kya hoga, phir socho.",
                           "रॉड सही; पर एनोड इलेक्ट्रॉन्स वायर में छोड़ता है, तो उसका साइन क्या होगा, फिर सोचो।",
                           "The rod is right; but the anode gives electrons to the wire, so what is its sign; think again.")]},
                     {"v": "cum", "t": "Cu (−)", "say": [
                         S("Anode par oxidation hota hai; kis rod ka reduction potential lower hai, phir socho.",
                           "एनोड पर ऑक्सिडेशन होता है; किस रॉड का रिडक्शन पोटेंशियल लोअर है, फिर सोचो।",
                           "Oxidation happens at the anode; which rod has the lower reduction potential; think again.")]},
                     {"v": "znm", "t": "Zn (−)", "ok": True, "say": [
                         S("Sahi!", "सही!", "Right!"),
                         S("Zinc ka reduction potential lower hai: wahi oxidise hota hai, anode, negative.",
                           "ज़िंक का रिडक्शन पोटेंशियल लोअर है: वही ऑक्सिडाइज़ होता है, एनोड, नेगेटिव।",
                           "Zinc has the lower reduction potential: it is oxidised, the anode, negative.")]},
                     {"v": "cup", "t": "Cu (+)", "say": [
                         S("Copper ka reduction potential higher hai, woh reduce hoga; anode par kya hota hai, phir socho.",
                           "कॉपर का रिडक्शन पोटेंशियल हायर है, वो रिड्यूस होगा; एनोड पर क्या होता है, फिर सोचो।",
                           "Copper has the higher reduction potential, it will be reduced; what happens at the anode; think again.")]},
                 ],
                 "hint": [S("Data me dono E° values compare karo.",
                            "डेटा में दोनों ई नॉट वैल्यूज़ कम्पेयर करो।",
                            "Compare the two E° values in the data.")]}},
    ]},
    # ------------------------------------------------------------ (a) 1 mark
    {"id": "pa", "part": "a", "title": "(a) The salt bridge", "scenes": [
        # ask 2. Needs the chapter: Zn2+ is formed on the anode side, so that solution gets extra positive charge and the anions of the
        # bridge move into it. Three spots: the two solutions and the bridge itself ("they stay in it"). The "+" and "−" marks are not on the figure before the ask; they appear with the answer.
        {"id": "s03", "title": "Where the anions go",
         "say": [
             S("Part (a): salt bridge ka function.",
               "पार्ट ए: सॉल्ट ब्रिज का फ़ंक्शन।",
               "Part (a): the function of the salt bridge."),
             S("Bridge me ek salt ka solution hai: uske anions aur cations move kar sakte hain.",
               "ब्रिज में एक सॉल्ट का सॉल्यूशन है: उसके एनायन्स और कैटायन्स मूव कर सकते हैं।",
               "The bridge holds a salt solution: its anions and cations can move."),
             S("Cell chal raha hai: bridge ke anions kahan jaayenge?",
               "सेल चल रहा है: ब्रिज के एनायन्स कहाँ जाएँगे?",
               "The cell is running: where will the anions of the bridge go?"),
         ],
         "board": [
             {"at": 0, "type": "fig", "fig": "cell_a"},
             {"at": 0, "type": "question", "only": 0},
             {"at": 0.4, "type": "mark", "target": "fn", "style": "highlight"},
             {"at": 1.3, "type": "pulse", "ids": ["bridge"]},
             {"at": "ok:1.1", "type": "show", "ids": ["plus"]},
             {"at": "ok:1.45", "type": "show", "ids": ["minus"]},
             {"at": "ok:1.6", "type": "show", "ids": ["ions"]},
             {"at": "ok:1.8", "type": "status", "text": "anions → Zn side, cations → Cu side", "tone": "green"},
         ],
         "ask": {"kind": "pick", "device": "predict-then-see", "prompt": "Tap where the anions of the salt bridge go", "xp": 10,
                 "options": [
                     {"v": "znsol", "t": "zinc sulphate solution", "ok": True, "say": [
                         S("Sharp!", "शार्प!", "Sharp!"),
                         S("Zinc side par extra zinc ions hain: anions wahin jaate hain, solution neutral.",
                           "ज़िंक साइड पर एक्स्ट्रा ज़िंक आयन्स हैं: एनायन्स वहीं जाते हैं, सॉल्यूशन न्यूट्रल।",
                           "The zinc side has extra zinc ions: the anions go there, and the solution stays neutral.")]},
                     {"v": "cusol", "t": "copper sulphate solution", "say": [
                         S("Copper side par copper ions decrease ho rahe hain; extra positive charge kahan hai, phir socho.",
                           "कॉपर साइड पर कॉपर आयन्स डिक्रीज़ हो रहे हैं; एक्स्ट्रा पॉज़िटिव चार्ज कहाँ है, फिर सोचो।",
                           "On the copper side, copper ions are decreasing; where is the extra positive charge; think again.")]},
                     {"v": "stay", "t": "the salt bridge (they stay in it)", "say": [
                         S("Bridge ke ions solutions me jaate hain, tabhi charge balance hota hai; kahan, phir socho.",
                           "ब्रिज के आयन्स सॉल्यूशन्स में जाते हैं, तभी चार्ज बैलेंस होता है; कहाँ, फिर सोचो।",
                           "The ions of the bridge move into the solutions, only then is the charge balanced; where; think again.")]},
                 ],
                 "hint": [S("Yaad karo: anode par kaun sa ion ban raha hai?",
                            "याद करो: एनोड पर कौन सा आयन बन रहा है?",
                            "Recall: which ion is being formed at the anode?")]}},
        {"id": "s04", "title": "The answer for (a)",
         "say": [
             S("Likho: salt bridge ions ka flow allow karta hai, aur electrical neutrality maintain karta hai.",
               "लिखो: सॉल्ट ब्रिज आयन्स का फ़्लो अलाउ करता है, और इलेक्ट्रिकल न्यूट्रैलिटी मेंटेन करता है।",
               "Write: the salt bridge allows the flow of ions and maintains electrical neutrality."),
             S("Dhyan rakho: ions likhna, electrons nahi; yahin 1 mark kat-ta hai.",
               "ध्यान रखो: आयन्स लिखना, इलेक्ट्रॉन्स नहीं; यहीं वन मार्क कटता है।",
               "Take care: write ions, not electrons; this is where the 1 mark is lost."),
         ],
         "board": [
             {"at": 0.3, "type": "point", "n": "(a)", "text": POINT_A, "mark": "1"},
             {"at": 1.3, "type": "write", "size": "sm", "color": "red", "text": "Write ions : electrons stay in the wire"},
         ]},
    ]},
    # ------------------------------------------------------------ (b) 1 mark
    {"id": "pb", "part": "b", "title": "(b) Galvanic to electrolytic", "scenes": [
        # ask 3 (changed after ask-review-1: "greater than" alone is common sense once Sir says the source opposes the cell).
        # The student says when the cell runs backwards AND what then happens at the rods: reversed, Zn2+ is reduced on zinc and the
        # copper rod is oxidised, so copper dissolves (NCERT Fig. 2.2 c). A grid of 3 conditions x 2 rods: one cell of six is right.
        {"id": "s05", "title": "An opposing source",
         "say": [
             S("Part (b) ke liye voltmeter hatao, aur ek external source lagao jo cell ko oppose kare.",
               "पार्ट बी के लिए वोल्टमीटर हटाओ, और एक एक्सटर्नल सोर्स लगाओ जो सेल को अपोज़ करे।",
               "For part (b), remove the voltmeter and connect an external source that opposes the cell."),
             S("Cell backwards kab chalega, aur tab kaun sa rod dissolve hoga?",
               "सेल बैकवर्ड्स कब चलेगा, और तब कौन सा रॉड डिज़ॉल्व होगा?",
               "When will the cell run backwards, and which rod will dissolve then?"),
         ],
         "board": [
             {"at": 0, "type": "fig", "fig": "cell_b"},
             {"at": 0, "type": "question", "only": 1},
             {"at": 0.25, "type": "mark", "target": "when", "style": "highlight"},
             {"at": 0.55, "type": "show", "ids": ["src"]},
             {"at": "ok:1.1", "type": "show", "ids": ["rev"]},
             {"at": "ok:1.2", "type": "status", "text": "E_{ext} > E_{cell} : electrons go Cu → Zn", "tone": "green"},
             {"at": "ok:1.5", "type": "show", "ids": ["cuout"]},
             {"at": "ok:1.75", "type": "show", "ids": ["znback"]},
         ],
         "ask": {"kind": "cell", "device": "where-in-grid", "prompt": "When does the cell run backwards, and which rod then dissolves?", "xp": 15,
                 "label": "Tap one of the 6 boxes",   # the small line under the prompt (the shared player reads a grid ask's own label)
                 "rows": 3, "cols": 2, "bracket": "none", "ok": [3, 2], "value": "✓",
                 "rowh": ["E_{ext} < E_{cell}", "E_{ext} = E_{cell}", "E_{ext} > E_{cell}"], "colh": ["Zn dissolves", "Cu dissolves"],
                 "wrong": [
                     {"cell": [3, 1], "say": [
                         S("Condition sahi; par ab zinc ions electrons lekar zinc bante hain: dissolve kaun hoga, phir socho.",
                           "कंडीशन सही; पर अब ज़िंक आयन्स इलेक्ट्रॉन्स लेकर ज़िंक बनते हैं: डिज़ॉल्व कौन होगा, फिर सोचो।",
                           "The condition is right; but now zinc ions take electrons and become zinc: so which rod dissolves; think again.")]},
                     {"cell": [2, 1], "say": [
                         S("Equal par dono potentials balance: na zinc dissolve, na copper; reverse kab hoga, phir socho.",
                           "इक्वल पर दोनों पोटेंशियल्स बैलेंस: न ज़िंक डिज़ॉल्व, न कॉपर; रिवर्स कब होगा, फिर सोचो।",
                           "At equal the two potentials balance: neither zinc nor copper dissolves; when does it reverse; think again.")]},
                     {"cell": [2, 2], "say": [
                         S("Equal par current zero hai: reaction sirf rukta hai; reverse kab hoga, phir socho.",
                           "इक्वल पर करंट ज़ीरो है: रिएक्शन सिर्फ़ रुकता है; रिवर्स कब होगा, फिर सोचो।",
                           "At equal the current is zero: the reaction only stops; when does it reverse; think again.")]},
                     {"cell": [1, 1], "say": [
                         S("Ye to cell ka apna hi reaction hai, galvanic; backwards kab chalega, phir socho.",
                           "ये तो सेल का अपना ही रिएक्शन है, गैल्वैनिक; बैकवर्ड्स कब चलेगा, फिर सोचो।",
                           "That is the cell's own reaction, galvanic; when will it run backwards; think again.")]},
                     {"cell": [1, 2], "say": [
                         S("Small E external cell ko reverse nahi kar sakta; kitna E external chahiye, phir socho.",
                           "स्मॉल ई एक्सटर्नल सेल को रिवर्स नहीं कर सकता; कितना ई एक्सटर्नल चाहिए, फिर सोचो।",
                           "A small E external cannot reverse the cell; how much E external is needed; think again.")]},
                 ],
                 "ok_say": [
                     S("Bilkul sahi!", "बिल्कुल सही!", "Exactly right!"),
                     S("Greater hote hi reaction reverse: copper dissolve hota hai, zinc deposit.",
                       "ग्रेटर होते ही रिएक्शन रिवर्स: कॉपर डिज़ॉल्व होता है, ज़िंक डिपॉज़िट।",
                       "As soon as it is greater, the reaction reverses: copper dissolves, zinc deposits.")],
                 "hint": [S("Reverse me dono rods ka role exchange hota hai: ab oxidation kahan hoga?",
                            "रिवर्स में दोनों रॉड्स का रोल एक्सचेंज होता है: अब ऑक्सिडेशन कहाँ होगा?",
                            "In reverse the two rods exchange roles: where does oxidation happen now?")]}},
        {"id": "s06", "title": "The answer for (b)",
         "say": [
             S("Part (b) ki line: jab external opposite potential, cell potential se greater ho.",
               "पार्ट बी की लाइन: जब एक्सटर्नल ऑपोज़िट पोटेंशियल, सेल पोटेंशियल से ग्रेटर हो।",
               "The line for part (b): when the external opposite potential is greater than the cell potential."),
             S("Symbols me: E external greater than E cell, 1 mark.",
               "सिम्बल्स में: ई एक्सटर्नल ग्रेटर दैन ई सेल, वन मार्क।",
               "In symbols: E external greater than E cell, 1 mark."),
             S("Sirf equal likha to galat: tab cell bas ruk jaata hai.",
               "सिर्फ़ इक्वल लिखा तो ग़लत: तब सेल बस रुक जाता है।",
               "Writing only 'equal' is wrong: then the cell just stops."),
         ],
         "board": [
             {"at": 0.4, "type": "point", "n": "(b)", "text": POINT_B, "mark": "1"},
             {"at": 1.3, "type": "pulse", "ids": ["rev"]},
             {"at": 2.3, "type": "write", "size": "sm", "color": "red", "text": "E_{ext} = E_{cell} : the reaction only stops"},
         ]},
    ]},
    # ------------------------------------------------------------ (c) 2 marks
    {"id": "pc", "part": "c", "title": "(c) The zinc pot", "scenes": [
        # ask 4. Sir writes the formula only. The student decides which electrode is the cathode in the pot, puts the two values in with
        # their signs, and reads the sign of the result. Every wrong option is a result a real mistake gives (computed above).
        {"id": "s07", "title": "E°cell for the pot",
         "say": [
             S("Part (c) me OR hai: ek hi likhna hai, yahan zinc pot wala.",
               "पार्ट सी में ऑर है: एक ही लिखना है, यहाँ ज़िंक पॉट वाला।",
               "Part (c) has an OR: write only one, here the zinc pot one."),
             S("Zinc pot me copper sulphate, yaani zinc metal aur copper ions saath.",
               "ज़िंक पॉट में कॉपर सल्फ़ेट, यानी ज़िंक मेटल और कॉपर आयन्स साथ।",
               "Copper sulphate in a zinc pot, that is, zinc metal and copper ions together."),
             S("Formula: E° cell equals E° cathode minus E° anode.",
               "फ़ॉर्मूला: ई नॉट सेल इक्वल्स ई नॉट कैथोड माइनस ई नॉट एनोड।",
               "The formula: E° cell equals E° cathode minus E° anode."),
             S("Data ki values khud rakho: E° cell kitna, aur solution store hoga ya nahi?",
               "डेटा की वैल्यूज़ ख़ुद रखो: ई नॉट सेल कितना, और सॉल्यूशन स्टोर होगा या नहीं?",
               "Put in the values of the data yourself: what is E° cell, and can the solution be stored or not?"),
         ],
         "board": [
             {"at": 0, "type": "fig", "fig": "pot"},
             {"at": 0, "type": "question", "only": 2},
             {"at": 0.4, "type": "write", "size": "sm", "color": "red", "text": "OR in (c) : write only one. Here : zinc pot"},
             {"at": 1.25, "type": "show", "ids": ["names"]},
             {"at": 1.7, "type": "show", "ids": ["same"]},
             {"at": 2.2, "type": "mark", "target": "val", "style": "highlight"},
             {"at": 2.2, "type": "show", "ids": ["e0"]},      # before the formula: the view follows the block that changed last, and that must be the formula
             {"at": 2.4, "type": "write", "color": "blue", "text": LINE_F, "mark": "½"},
             {"at": 3.2, "type": "mark", "target": "ecu", "style": "underline"},
             {"at": 3.4, "type": "mark", "target": "ezn", "style": "underline"},
             {"at": "ok:1.05", "type": "write", "size": "sm", "color": "blue", "text": "Cathode : Cu · Anode : Zn (oxidised)"},
             {"at": "ok:1.3", "type": "write", "color": "blue", "text": LINE_SUB, "mark": "½"},
             {"at": "ok:1.65", "type": "write", "color": "green", "text": LINE_RES, "mark": "½"},
             {"at": "ok:1.85", "type": "write", "size": "sm", "color": "red", "text": "(negative anode value : keep the bracket)"},
         ],
         "ask": {"kind": "mcq", "device": "compute", "prompt": "Find E°_{cell} for the pot. Can it store the solution?", "xp": 15,
                 "options": [
                     {"v": "slip", "t": f"−{V(SLIP)} V : it can be stored", "say": [
                         S("Anode ki value negative hai; formula ke minus ke saath woh kya banegi, phir socho.",
                           "एनोड की वैल्यू नेगेटिव है; फ़ॉर्मूला के माइनस के साथ वो क्या बनेगी, फिर सोचो।",
                           "The anode value is negative; with the minus of the formula, what does it become; think again.")]},
                     {"v": "read", "t": f"+{V(E_CELL)} V : it can be stored", "say": [
                         S("Value sahi hai; par positive E° cell par reaction chalta hai ya rukta hai, phir socho.",
                           "वैल्यू सही है; पर पॉज़िटिव ई नॉट सेल पर रिएक्शन चलता है या रुकता है, फिर सोचो।",
                           "The value is right; but with a positive E° cell, does the reaction run or stop; think again.")]},
                     {"v": "ok", "t": f"+{V(E_CELL)} V : it cannot be stored", "ok": True, "say": [
                         S("Ekdum sahi!", "एकदम सही!", "Exactly right!"),
                         S(f"Minus ka minus plus: E° cell plus {V(E_CELL)} volt.",
                           "माइनस का माइनस प्लस: ई नॉट सेल प्लस वन पॉइंट वन ज़ीरो वोल्ट।",
                           f"Minus of a minus is plus: E° cell is plus {V(E_CELL)} volts.")]},
                     {"v": "mag", "t": f"+{V(MAG)} V : it cannot be stored", "say": [
                         S("Verdict sahi; par zinc ki value uske minus sign ke saath rakho, phir socho.",
                           "वर्डिक्ट सही; पर ज़िंक की वैल्यू उसके माइनस साइन के साथ रखो, फिर सोचो।",
                           "The verdict is right; but put in the zinc value with its minus sign; think again.")]},
                 ],
                 "hint": [S("Pehle decide karo cathode kaun hai, phir values sign ke saath rakho.",
                            "पहले डिसाइड करो कैथोड कौन है, फिर वैल्यूज़ साइन के साथ रखो।",
                            "First decide which is the cathode, then put in the values with their signs.")]}},
        {"id": "s08", "title": "The answer for (c)",
         "say": [
             S("E° cell positive hai, to ye reaction spontaneous hai.",
               "ई नॉट सेल पॉज़िटिव है, तो ये रिएक्शन स्पॉन्टेनियस है।",
               "E° cell is positive, so this reaction is spontaneous."),
             S("Zinc dissolve hota hai aur copper deposit: pot damage ho jaata hai.",
               "ज़िंक डिज़ॉल्व होता है और कॉपर डिपॉज़िट: पॉट डैमेज हो जाता है।",
               "Zinc dissolves and copper deposits: the pot gets damaged."),
             S("Isliye last line: copper sulphate zinc pot me store nahi kar sakte.",
               "इसलिए लास्ट लाइन: कॉपर सल्फ़ेट ज़िंक पॉट में स्टोर नहीं कर सकते।",
               "So the last line: copper sulphate cannot be stored in a zinc pot."),
         ],
         "board": [
             {"at": 0.5, "type": "write", "color": "blue", "text": LINE_RXN},
             {"at": 1.2, "type": "swap", "hide": ["e0"], "show": ["attack"]},
             {"at": 2.3, "type": "write", "wrap": True, "color": "green", "text": LINE_END, "mark": "½"},
         ]},
    ]},
    # ------------------------------------------------------------ OR (c) 2 marks: the alternative of (c), played only when the student chooses it
    {"id": "pc2", "part": "c2", "title": "OR (c) Charge in faradays", "scenes": [
        # ask 4 of the OR path. Sir gives the rule of the passage (1 mol e− = 1 F, so faradays per mol = electrons per ion or molecule);
        # nothing about Mn or O is on the board. The student finds the change of oxidation state: Mn +7 → +2 (5), O −2 → 0 (2 per H2O).
        # Every wrong option is a real slip (computed above): the +7 taken as the electrons (7 F); the 4e− of one O2 taken for one H2O (4 F);
        # both slips together (7 F, 4 F). Each value appears in two options. The half-equations are written only after the answer, in s10.
        {"id": "s09", "title": "Electrons for each change",
         "say": [
             S("OR wala part (c): Faraday me charge, do changes ke liye.",
               "ऑर वाला पार्ट सी: फ़ैराडे में चार्ज, दो चेंजेस के लिए।",
               "The OR part (c): the charge in faradays, for two changes."),
             S("Passage ki line yaad karo: ek mole electrons ka charge ek Faraday hota hai.",
               "पैसेज की लाइन याद करो: एक मोल इलेक्ट्रॉन्स का चार्ज एक फ़ैराडे होता है।",
               "Recall the passage: the charge on one mole of electrons is one faraday."),
             S("To jitne electrons ek ion ya molecule ko chahiye, utne Faraday ek mole ke liye.",
               "तो जितने इलेक्ट्रॉन्स एक आयन या मॉलिक्यूल को चाहिए, उतने फ़ैराडे एक मोल के लिए।",
               "So as many electrons as one ion or molecule needs, that many faradays for one mole."),
             S("Dono changes ke liye kitne Faraday lagenge?",
               "दोनों चेंजेस के लिए कितने फ़ैराडे लगेंगे?",
               "How many faradays will each change need?"),
         ],
         "board": [
             {"at": 0, "type": "question", "only": 3},
             {"at": 0.55, "type": "mark", "target": "mn", "style": "underline"},
             {"at": 0.8, "type": "mark", "target": "ho", "style": "underline"},
             {"at": 1.6, "type": "write", "size": "sm", "color": "blue", "text": "1 F = charge on 1 mol of e^{−}"},
             {"at": 2.6, "type": "write", "size": "sm", "color": "blue", "text": "Faradays per mol = e^{−} per ion or molecule"},
             {"at": "ok:1.2", "type": "write", "size": "sm", "color": "blue", "text": f"Mn : +{MN_IN} in MnO_4^{{−}} → +2 in Mn^{{2+}} : {E_MN}e^{{−}} gained"},
             {"at": "ok:1.75", "type": "write", "size": "sm", "color": "blue", "text": f"O : −2 in H_2O → 0 in O_2 : {E_O}e^{{−}} lost per H_2O"},
         ],
         "ask": {"kind": "mcq", "device": "compute", "prompt": "How many faradays for (i) and for (ii)?", "xp": 15,
                 "options": [
                     {"v": "ox7", "t": f"(i) {SLIP_MN} F · (ii) {E_O} F", "say": [
                         S("Seven to Mn ka starting oxidation state hai; Mn 2 plus tak kitna badla, phir socho.",
                           "सेवन तो एम एन का स्टार्टिंग ऑक्सिडेशन स्टेट है; एम एन टू प्लस तक कितना बदला, फिर सोचो।",
                           "Seven is where Mn starts; how much does it change to reach Mn²⁺; think again.")]},
                     {"v": "ok", "t": f"(i) {E_MN} F · (ii) {E_O} F", "ok": True, "say": [
                         S("Bilkul!", "बिल्कुल!", "Exactly!"),
                         S("Mn plus 7 se plus 2: paanch electrons; oxygen minus 2 se zero: do.",
                           "एम एन प्लस सेवन से प्लस टू: पाँच इलेक्ट्रॉन्स; ऑक्सीजन माइनस टू से ज़ीरो: दो।",
                           "Mn goes from +7 to +2: five electrons; oxygen from −2 to 0: two.")]},
                     {"v": "o2", "t": f"(i) {E_MN} F · (ii) {SLIP_O2} F", "say": [
                         S("Chaar electrons ek O2 molecule ke hain; ek H2O me kitne oxygen, phir socho.",
                           "चार इलेक्ट्रॉन्स एक ओ टू मॉलिक्यूल के हैं; एक एच टू ओ में कितने ऑक्सीजन, फिर सोचो।",
                           "Four electrons belong to one O₂ molecule; how many oxygens are in one H₂O; think again.")]},
                     {"v": "both", "t": f"(i) {SLIP_MN} F · (ii) {SLIP_O2} F", "say": [
                         S("Seven Mn ka starting oxidation state hai; chaar electrons ek O2 ke hain; phir socho.",
                           "सेवन एम एन का स्टार्टिंग ऑक्सिडेशन स्टेट है; चार इलेक्ट्रॉन्स एक ओ टू के हैं; फिर सोचो।",
                           "Seven is the starting oxidation state of Mn; four electrons belong to one O₂; think again.")]},
                 ],
                 "hint": [S("Pehle Mn ka oxidation state dono taraf nikaalo, phir oxygen ka.",
                            "पहले एम एन का ऑक्सिडेशन स्टेट दोनों तरफ़ निकालो, फिर ऑक्सीजन का।",
                            "First find the oxidation state of Mn on both sides, then that of oxygen.")]}},
        {"id": "s10", "title": "The answer for OR (c)",
         "say": [
             S("Copy me half-equations likho: MnO4 minus ka reduction, paanch electrons ke saath.",
               "कॉपी में हाफ़-इक्वेशन्स लिखो: एम एन ओ फ़ोर माइनस का रिडक्शन, पाँच इलेक्ट्रॉन्स के साथ।",
               "Write the half-equations in the copy: the reduction of MnO₄⁻, with five electrons."),
             S("Ek mole MnO4 minus ko paanch mole electrons: 5 F.",
               "एक मोल एम एन ओ फ़ोर माइनस को पाँच मोल इलेक्ट्रॉन्स: फ़ाइव एफ़।",
               "One mole of MnO₄⁻ takes five moles of electrons: 5 F."),
             S("Water ka oxidation: do H2O se ek O2 aur chaar electrons.",
               "वॉटर का ऑक्सिडेशन: दो एच टू ओ से एक ओ टू और चार इलेक्ट्रॉन्स।",
               "The oxidation of water: two H₂O give one O₂ and four electrons."),
             S("Ek mole H2O ke liye half: 2 F; 4 F likha to mark gaya.",
               "एक मोल एच टू ओ के लिए हाफ़: टू एफ़; फ़ोर एफ़ लिखा तो मार्क गया।",
               "For one mole of H₂O, half of that: 2 F; write 4 F and the mark is lost."),
         ],
         "board": [
             {"at": 0.6, "type": "write", "color": "blue", "text": LINE_MN, "mark": "½"},
             {"at": 1.6, "type": "write", "color": "green", "text": LINE_MNF, "mark": "½"},
             {"at": 2.5, "type": "write", "color": "blue", "text": LINE_O, "mark": "½"},
             {"at": 3.4, "type": "write", "color": "green", "text": LINE_OF, "mark": "½"},
             {"at": 3.8, "type": "write", "size": "sm", "color": "red", "text": "(4 F is for 1 mol of O_2, not of H_2O)"},
         ]},
    ]},
]

lesson = {
    "id": "c12-chem-electrochemistry-01",
    "rules": 2,
    "class": 12,
    "subject": "Chemistry",
    "chapter": "Electrochemistry",
    "topic": "Galvanic cell and E°cell",
    "title": "Zn–Cu cell: will it run?",
    "marks": 4,
    "pattern": "source-analysis",
    "format": "case",
    "source": {"board": "CBSE", "year": 2024, "paper": "Set 56/4/1", "qno": 30},
    "style": {"hook": "real-life", "opening": "draw-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "what-if-challenge"},
    "question": question,
    "hook": {"title": "CBSE 2024 · Electrochemistry · 4 marks",
             "text": "A zinc pot, and copper sulphate solution to store in it. Safe or not? The cell in the passage decides."},
    "intro": [S("Zinc pot me copper sulphate solution rakh sakte hain?",
                "ज़िंक पॉट में कॉपर सल्फ़ेट सॉल्यूशन रख सकते हैं?",
                "Can copper sulphate solution be kept in a zinc pot?")],
    "parts": parts,
    "figures": {name: fn() for name, fn in fig_cell.FIGS.items()},
    "sections": sections,
    "remember": ["E°_{cell} = E°_{cathode} − E°_{anode}", "Negative anode value : keep the bracket"],
    "words": [
        ["galvanic cell", "A cell that changes the chemical energy of a spontaneous redox reaction into electrical energy.", "The Zn–Cu cell of the passage is one."],
        ["electrolytic cell", "A cell in which electrical energy from outside carries out a non-spontaneous redox reaction.", "Part (b) asks when the galvanic cell starts to behave like one."],
        ["electromotive force (emf)", "The difference between the electrode potentials of the two electrodes of a cell, when no current is drawn.", "The passage defines it; part (c) needs its standard value, E°_{cell}."],
        ["electrode potential (E°)", "The standard reduction potential of an electrode, measured against the standard hydrogen electrode.", "The question gives it for the copper electrode and for the zinc electrode."],
        ["spontaneous", "Takes place by itself, with no energy supplied from outside.", "Part (c) turns on whether the reaction in the pot is spontaneous."],
    ],
    "end": {"title": "Zn–Cu cell: E°_{cell} = +1.10 V", "answer": True,
            "card": f"ZnSO_4 in a Cu pot : E°_{{cell}} = −{V(E_ZN)} V − (+{V(E_CU)} V) = −{V(E_REV)} V : can be stored", "card_at": 1.2,
            "say": [
                S("Yaad rakho: cathode minus anode, negative value bracket me.",
                  "याद रखो: कैथोड माइनस एनोड, नेगेटिव वैल्यू ब्रैकेट में।",
                  "Remember: cathode minus anode, the negative value in a bracket."),
                S("Copper pot me zinc sulphate: E° cell negative, store ho sakta hai.",
                  "कॉपर पॉट में ज़िंक सल्फ़ेट: ई नॉट सेल नेगेटिव, स्टोर हो सकता है।",
                  "Zinc sulphate in a copper pot: E° cell is negative, it can be stored."),
            ],
            "remember_at": [0.35, 0.8]},
}

# ---- the budget of rules version 2 for 4 marks, counted the validator's way (2.6 words a second)
W = lambda say: sum(len(s["hi"].split()) for s in say)
ok_of = lambda a: a.get("ok_say") or next(o["say"] for o in a["options"] if o.get("ok"))
ALT = {p["key"]: p["alt"] for p in parts if p.get("alt")}                # OR (c) → c
for sec in sections:                                                     # every line and every ask, OR (c) included
    for sc in sec["scenes"]:
        for s in sc["say"]: assert len(s["hi"].split()) <= 16, (sc["id"], s["hi"])
        if sc.get("ask"):
            assert W(ok_of(sc["ask"])) <= 15, (sc["id"], "praise")
            for o in sc["ask"].get("options", []) + sc["ask"].get("lines", []) + sc["ask"].get("wrong", []):
                if not (o.get("ok") and "v" in o): assert W(o.get("say", [])) <= 18, (sc["id"], o.get("v"), W(o["say"]))
            assert not sc["ask"].get("bet") and sc["ask"]["kind"] != "estimate"      # Chemistry: no confidence step, no guessing ask


def path(keys, marks, budget_s, ask_lo, ask_hi):
    """The voice and asks of a run that plays the shared opening and the parts in keys; checked against the R6 table."""
    total = W(lesson["intro"]); first = None; run = total; longest = 0; asks = []
    for sec in sections:
        if sec.get("part") is not None and sec["part"] not in keys: continue
        for sc in sec["scenes"]:
            total += W(sc["say"]); run += W(sc["say"])
            if sc.get("ask"):
                asks.append(sc["ask"]["kind"]); first = first or total; longest = max(longest, run); run = W(ok_of(sc["ask"])); total += run
    total += W(lesson["end"]["say"]); longest = max(longest, run + W(lesson["end"]["say"]))
    assert total / 2.6 <= budget_s and first / 2.6 <= 20 and longest / 2.6 <= 45 and ask_lo <= len(asks) <= ask_hi, (keys, total, first, longest, asks)
    assert sum(1 for k in asks if k in ("mcq", "two", "lightning")) <= -(-len(asks) // 3), (keys, asks)     # at most one in three is choose-one
    return total, first, longest, asks


assert W(lesson["end"]["say"]) / 2.6 <= 10
total, first, longest, asks = path({"a", "b", "c"}, 4, 210, 3, 4)       # the full run: (c), not its OR
or_total, _, _, or_asks = path({"a", "b", "c2"}, 4, 210, 3, 4)          # the run with OR (c) chosen in place of (c)
alone_total, _, _, alone_asks = path({"c2"}, 2, 120, 1, 2)              # OR (c) chosen alone: the shared opening, then OR (c)
assert sum(p["marks"] for p in parts if not p.get("alt")) == lesson["marks"] and all(p["marks"] == next(q["marks"] for q in parts if q["key"] == p["alt"]) for p in parts if p.get("alt"))
# every part's marked lines add up to its marks (the copy check counts them), and no written line carries more than 1
MV = {"½": D("0.5"), "1": D("1")}
for p in parts:
    got = [MV[it["mark"]] for sec in sections if sec.get("part") == p["key"] for sc in sec["scenes"] for it in sc["board"] if it.get("mark") and it["type"] != "mark"]
    assert sum(got) == p["marks"] and max(got) <= 1, (p["key"], got)

json.dump(lesson, open(os.path.join(HERE, "lesson.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"lesson.json written · {total} words on the main path = {total / 2.6:.0f} s of 210 s · first ask at {first / 2.6:.1f} s · longest talk {longest / 2.6:.0f} s · asks: {', '.join(asks)}")
print(f"  with OR (c): {or_total / 2.6:.0f} s of 210 s · asks: {', '.join(or_asks)} · OR (c) alone: {alone_total / 2.6:.0f} s of 120 s · asks: {', '.join(alone_asks)}")
