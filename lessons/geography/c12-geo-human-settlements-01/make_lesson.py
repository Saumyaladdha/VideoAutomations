"""Writes lesson.json for c12-geo-human-settlements-01 (figures come from fig_settlements.py -> fig_level.svg, fig_ba.svg, fig_gr.svg).
Rules version 2 (teachers' review, 21 December 2026): 3 marks = at most 150 s of voice and 2 or 3 asks, one per part.
usage: python3 lessons/geography/c12-geo-human-settlements-01/make_lesson.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def S(hi, dev, en): return {"hi": hi, "dev": dev, "en": en}
def fig(n): return open(os.path.join(HERE, f'fig_{n}.svg')).read().strip()

# ---- every figure of the answer, checked against the table of the question
ROWS = [["1901", "1,827", "25,851.9", "10.84", "-"], ["1911", "1,815", "25,941.6", "10.29", "0.35"], ["1921", "1,949", "28,086.2", "11.18", "8.27"],
        ["1931", "2,072", "33,456.0", "11.99", "19.12"], ["1941", "2,250", "44,153.3", "13.86", "31.97"], ["1951", "2,843", "62,443.7", "17.29", "41.42"]]
Q = json.load(open(os.path.join(HERE, 'question.json')))
assert Q['question']['table']['rows'] == ROWS
num = lambda s: float(s.replace(',', ''))
assert round(num("17.29") - num("10.84"), 2) == 6.45                                   # 4.1
assert round(num("62,443.7") - num("25,851.9"), 1) == 36591.8                          # tile: the urban population column
t01, t11 = num("25,851.9") / 10.84 * 100, num("25,941.6") / 10.29 * 100; assert t11 / t01 > 1.05 > 1.0035   # 4.2 ask: the total population grew faster (about 5.7 %) than the urban population (0.35 %)
assert num("25,941.6") / 0.10295 / (num("25,851.9") / 0.10835) > 1.05                  # ... whatever the rounding of the two levels
assert round((17.29 - 10.84) / 10.84 * 100, 1) == 59.5                                 # tile: the per cent rise
assert num("25,941.6") > num("25,851.9") and round((num("25,941.6") - num("25,851.9")) / num("25,851.9") * 100, 2) == 0.35   # 4.2
g = [num(r[4]) for r in ROWS[1:]]; assert all(a < b for a, b in zip(g, g[1:]))         # 4.3: rose every decade

KEY = {1: 't', 2: 'p', 3: 'l', 4: 'g'}
def cell(r, c):
    v = ROWS[r][c]
    return v if c == 0 or v == '-' else f'[[{KEY[c]}{ROWS[r][0][2:]}|{v}]]'

L = {
 "id": "c12-geo-human-settlements-01", "class": 12, "subject": "Geography", "chapter": "Human Settlements",
 "topic": "Trends of urbanisation: reading the table", "title": "Twelve fewer towns in 1911", "marks": 3,
 "pattern": "graph-or-data-interpretation", "format": "case",
 "source": {"label": "Competency-based question · teachers' bank"},
 "rules": 2,
 "style": {"hook": "trap", "opening": "work-backwards", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"},
 "question": {
  "text": "Study the given table carefully and answer the questions that follow:",
  "table": {"title": "India - Trends of Urbanisation 1901-1951",
            "cols": ["Year", "Number of Towns/UAs", "Urban Popu\u00adlation (in Thou\u00adsands)", "% of Total Popu\u00adlation", "Decen\u00adnial Growth (%)"],
            "rows": [[cell(r, c) for c in range(5)] for r in range(6)]},
  "parts": [
   "4.1 By how many [[pp|percentage points]] did the [[lvl|level of urbanisation]] increase from 1901 to 1951? (1)",
   "4.2 Rohan says, \"[[ro|The number of towns decreased in 1911, so the urban population also decreased.]]\" Is he correct? Give a reason from the table. (1)",
   "4.3 What [[trd|trend]] is seen in the decennial growth of urban population after 1911? [[rsn|Give one reason]] for the growth of urban population. (1)"]},
 "hook": {"title": "Class 12 · Human Settlements · 3 marks",
          "text": "In 1911 India had twelve fewer towns. Did the urban population fall too? Three parts, one mark each, all from one table."},
 "intro": [
  S("Is table se teen marks nikalne hain.",
    "इस टेबल से तीन मार्क्स निकालने हैं।",
    "Three marks are to be taken from this table."),
 ],
 "parts": [
  {"key": "4.1", "label": "4.1", "title": "Level of urbanisation", "marks": 1},
  {"key": "4.2", "label": "4.2", "title": "Rohan's claim", "marks": 1, "say": [
   S("4.2 me Rohan ka claim table se check karna hai.",
     "फ़ोर पॉइंट टू में, रोहन का क्लेम टेबल से चेक करना है।",
     "In 4.2, Rohan's claim is to be checked against the table.")]},
  {"key": "4.3", "label": "4.3", "title": "Trend and a reason", "marks": 1, "say": [
   S("4.3 me trend aur ek reason likhna hai.",
     "फ़ोर पॉइंट थ्री में, ट्रेंड और एक रीज़न लिखना है।",
     "In 4.3, the trend and one reason are to be written.")]},
 ],
 "figures": {"level": fig('level'), "ba": fig('ba'), "gr": fig('gr')},
 "sections": [
  # ------------------------------------------------------------------ 4.1
  {"id": "level", "title": "4.1 Level of urbanisation", "part": "4.1", "scenes": [
   {"id": "s01", "title": "What 4.1 asks",
    "say": [
     S("4.1 level of urbanisation ka rise poochta hai, 1901 se 1951 tak.",
       "फ़ोर पॉइंट वन, लेवल ऑफ़ अर्बनाइज़ेशन का राइज़ पूछता है, उन्नीस सौ एक से उन्नीस सौ इक्यावन तक।",
       "4.1 asks for the rise in the level of urbanisation, from 1901 to 1951."),
    ],
    "board": [
     {"at": 0, "type": "question", "label": "Source-based question"},
     {"at": 0.25, "type": "mark", "target": "lvl", "style": "highlight"},
     {"at": 0.6, "type": "table", "id": "tq", "size": "sm", "title": "From the table: 1901 and 1951",
      "cols": ["Year", "Towns/UAs", "Urban population ('000)", "% of total population", "Decennial growth (%)"],
      "rows": [ROWS[0], ROWS[5]]},
    ]},
   {"id": "s02", "title": "The rise",
    "say": [
     S("To level kitne percentage points badha?",
       "तो लेवल कितने परसेंटेज पॉइंट्स बढ़ा?",
       "So by how many percentage points did the level rise?"),
    ],
    "board": [
     {"at": 0.5, "type": "mark", "target": "pp", "style": "underline"},
     {"at": "ok:0.4", "type": "write", "wrap": True, "size": "sm",
      "text": "Level of urbanisation = percentage of urban population to total population"},
    ],
    "ask": {"kind": "tiles", "device": "compute", "prompt": "By how many percentage points did the level rise? Tap a value.", "xp": 10,
     "options": [
      {"v": "ok", "t": "6.45", "ok": True, "say": [
        S("Perfect!", "परफ़ेक्ट!", "Perfect!"),
        S("Level, total population me urban population ka percentage hai.",
          "लेवल, टोटल पॉपुलेशन में अर्बन पॉपुलेशन का परसेंटेज है।",
          "The level is the percentage of urban population to total population.")]},
      {"v": "growth", "t": "41.42", "say": [
        S("Ye decennial growth ka column hai, level ka nahi.",
          "ये डिकेनियल ग्रोथ का कॉलम है, लेवल का नहीं।",
          "This is the decennial growth column, not the level."),
        S("Level kis population ka percentage hai, phir socho.",
          "लेवल किस पॉपुलेशन का परसेंटेज है, फिर सोचो।",
          "Think again: the level is a percentage of which population?")]},
      {"v": "pct", "t": "59.5", "say": [
        S("Tumne rise ko per cent me nikala hai.",
          "तुमने राइज़ को पर सेंट में निकाला है।",
          "You worked out the rise as a per cent."),
        S("Question percentage points maangta hai, phir socho.",
          "क्वेश्चन परसेंटेज पॉइंट्स माँगता है, फिर सोचो।",
          "The question asks for percentage points; think again.")]},
     ],
     "hint": [S("Level kis cheez ka percentage hai?",
               "लेवल किस चीज़ का परसेंटेज है?",
               "The level is a percentage of what?"),
              S("Us column ki do figures lo.",
               "उस कॉलम की दो फ़िगर्स लो।",
               "Take the two figures of that column.")]}},
   {"id": "s03", "title": "Write 4.1",
    "say": [
     S("Working likho: 17.29 minus 10.84, equal 6.45.",
       "वर्किंग लिखो, सत्रह पॉइंट दो नौ, माइनस दस पॉइंट आठ चार, इक्वल छह पॉइंट चार पाँच।",
       "Write the working: 17.29 minus 10.84 equals 6.45."),
     S("Unit percentage points hai, kyunki ye do percentages ka difference hai.",
       "यूनिट परसेंटेज पॉइंट्स है, क्योंकि ये दो परसेंटेजेज़ का डिफ़रेंस है।",
       "The unit is percentage points, because this is the difference of two percentages."),
     S("Yahan per cent likha, to mark gaya.",
       "यहाँ पर सेंट लिखा, तो मार्क गया।",
       "Write per cent here and the mark is gone."),
    ],
    "board": [
     {"at": 0.2, "type": "mark", "target": "l51", "style": "underline"},
     {"at": 0.45, "type": "mark", "target": "l01", "style": "underline"},
     {"at": 0.3, "type": "write", "wrap": True, "text": "Rise in level = 17.29 − 10.84 = 6.45 percentage points"},
     {"at": 1.2, "type": "draw", "fig": "level", "title": "1901 to 1951"},
     {"at": 2.1, "type": "write", "wrap": True, "color": "red", "text": "Not '6.45 per cent': two percentages differ by percentage points."},
     {"at": 2.7, "type": "point", "n": "4.1", "mark": "1",
      "text": "The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent)."},
    ]},
  ]},
  # ------------------------------------------------------------------ 4.2
  {"id": "rohan", "title": "4.2 Rohan's claim", "part": "4.2", "scenes": [
   {"id": "s04", "title": "Is Rohan correct?",
    "say": [
     S("Rohan kehta hai: towns decrease hue, so urban population bhi.",
       "रोहन कहता है, टाउन्स डिक्रीज़ हुए, सो अर्बन पॉपुलेशन भी।",
       "Rohan says: the towns decreased, so the urban population did too."),
     S("To kya Rohan correct hai?",
       "तो क्या रोहन करेक्ट है?",
       "So is Rohan correct?"),
    ],
    "board": [
     # final check, fix 1: before the ask only Rohan's claim and the question's own two rows; the figure is the proof, after the right answer
     {"at": 0, "type": "write", "wrap": True, "size": "sm",
      "text": "Rohan: the towns decreased in 1911, so the urban population also decreased."},
     {"at": 0.5, "type": "table", "id": "tq2", "size": "sm", "title": "From the table: 1901 and 1911",
      "cols": ["Year", "Towns/UAs", "Urban population ('000)", "% of total population", "Decennial growth (%)"],
      "rows": [ROWS[0], ROWS[1]]},
     {"at": "ans", "type": "fig", "fig": "ba", "size": "l"},
     {"at": "ok:0.3", "type": "show", "ids": ["tw", "pp", "lv"]},
    ],
    "ask": {"kind": "mcq", "device": "why", "prompt": "Is Rohan correct? Tap your verdict and the column that decides it.", "xp": 10,
     "options": [
      {"v": "towns", "t": "Yes, by the Towns/UAs column", "say": [
        S("Towns gire, ye sahi hai.",
          "टाउन्स गिरे, ये सही है।",
          "The towns did fall."),
        S("Par 'so' ke baad wala part bhi check karo, phir socho.",
          "पर सो के बाद वाला पार्ट भी चेक करो, फिर सोचो।",
          "But check the part after 'so' as well; think again.")]},
      {"v": "ok", "t": "No, by the Urban population column", "ok": True, "say": [
        S("Wah!", "वाह!", "Right!"),
        S("Claim urban population par hai, aur wo figure badhi hai.",
          "क्लेम अर्बन पॉपुलेशन पर है, और वो फ़िगर बढ़ी है।",
          "The claim is about the urban population, and that figure rose.")]},
      {"v": "level", "t": "Yes, by the % of total population column", "say": [
        S("Ye percentage ek share hai, total population ka.",
          "ये परसेंटेज एक शेयर है, टोटल पॉपुलेशन का।",
          "This percentage is a share of the total population."),
        S("Share gira, to kya people bhi kam hue, phir socho.",
          "शेयर गिरा, तो क्या पीपल भी कम हुए, फिर सोचो।",
          "Think again: the share fell, but did the people become fewer?")]},
     ],
     "hint": [S("Rohan ke claim ke do parts hain; table me dono check karo.",
               "रोहन के क्लेम के दो पार्ट्स हैं, टेबल में दोनों चेक करो।",
               "Rohan's claim has two parts; check both in the table.")]}},
   {"id": "s05", "title": "Write 4.2",
    "say": [
     S("Towns sach me kam hue, aur level bhi gira.",
       "टाउन्स सच में कम हुए, और लेवल भी गिरा।",
       "The towns did fall, and the level fell too."),
     S("Par level ek share hai; urban population khud badhi.",
       "पर लेवल एक शेयर है, अर्बन पॉपुलेशन ख़ुद बढ़ी।",
       "But the level is a share; the urban population itself rose."),
     S("Copy me verdict, phir dono figures unit ke saath.",
       "कॉपी में वर्डिक्ट, फिर दोनों फ़िगर्स यूनिट के साथ।",
       "In the copy: the verdict, then both figures with their unit."),
    ],
    "board": [
     {"at": 0.3, "type": "show", "ids": ["twd"]},
     {"at": 0.75, "type": "show", "ids": ["lvd"]},
     {"at": 1.6, "type": "show", "ids": ["ppu"]},
     {"at": 2.2, "type": "point", "n": "4.2", "mark": "1",
      "text": "No, he is not correct. The urban population increased slightly from 25,851.9 thousand in 1901 to 25,941.6 thousand in 1911, a growth of 0.35 per cent."},
     {"at": 2.8, "type": "write", "wrap": True, "size": "sm", "color": "blue",
      "text": "The level fell because the total population grew faster than the urban population."},
    ]},
  ]},
  # ------------------------------------------------------------------ 4.3
  {"id": "trend", "title": "4.3 Trend and a reason", "part": "4.3", "scenes": [
   {"id": "s06", "title": "Write 4.3",
    "say": [
     S("Bars me decennial growth dekho: har decade pehle se higher.",
       "बार्स में डिकेनियल ग्रोथ देखो, हर डिकेड पहले से हायर।",
       "Look at the decennial growth in the bars: every decade is higher than the one before."),
     S("To trend likho: increased continuously, pehli aur last figure ke saath.",
       "तो ट्रेंड लिखो, इनक्रीज़्ड कंटिन्यूअसली, पहली और लास्ट फ़िगर के साथ।",
       "So write the trend: increased continuously, with the first and the last figure."),
     S("Reason NCERT ka: enlargement of urban centres, aur emergence of new towns.",
       "रीज़न एन सी ई आर टी का, एनलार्जमेंट ऑफ़ अर्बन सेंटर्स, और इमर्जेंस ऑफ़ न्यू टाउन्स।",
       "The reason is NCERT's: enlargement of urban centres and emergence of new towns."),
     S("Trend aur reason dono likhe, tabhi mark poora.",
       "ट्रेंड और रीज़न दोनों लिखे, तभी मार्क पूरा।",
       "Only with both the trend and the reason is the mark complete."),
    ],
    "board": [
     {"at": 0, "type": "fig", "fig": "gr"},
     {"at": 0.15, "type": "show", "ids": ["g11"]},
     {"at": 0.3, "type": "show", "ids": ["g21"]},
     {"at": 0.45, "type": "show", "ids": ["g31"]},
     {"at": 0.6, "type": "show", "ids": ["g41"]},
     {"at": 0.75, "type": "show", "ids": ["g51"]},
     {"at": 1.2, "type": "show", "ids": ["tr"]},
     {"at": 1.4, "type": "point", "n": "4.3", "mark": "1",
      "text": "The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951. Enlargement of urban centres and emergence of new towns played a significant role in this growth."},
     {"at": 2.6, "type": "show", "ids": ["nt"]},
    ]},
  ]},
 ],
 "remember": ["Level of urbanisation: a share, not a count", "Two percentages differ by percentage points"],
 "words": [
  ["level of urbanisation", "The percentage of urban population to total population (NCERT).", "The measure asked in 4.1."],
  ["percentage points", "The unit for the difference between two percentages.", "4.1 asks the rise in these units."],
  ["decennial growth", "Growth over a period of ten years, as a percentage of the earlier figure.", "The last column: the figure against 1911 is the growth from 1901 to 1911."],
  ["in Thousands", "Each figure in the column is read with 'thousand' after it.", "25,851.9 means 25,851.9 thousand persons."],
  ["UAs", "Urban agglomerations.", "Counted with towns in the second column."],
  ["trend", "The direction in which the figures move over the years.", "4.3 asks the trend of decennial growth after 1911."],
 ],
 "end": {"title": "A share, not a count", "card": "The level is a share of the total population.", "answer": True,
  "say": [
   S("Yaad rakho, level of urbanisation ek share hai, count nahi.",
     "याद रखो, लेवल ऑफ़ अर्बनाइज़ेशन एक शेयर है, काउंट नहीं।",
     "Remember: the level of urbanisation is a share, not a count."),
   S("Aur do percentages ka difference percentage points me.",
     "और दो परसेंटेजेज़ का डिफ़रेंस, परसेंटेज पॉइंट्स में।",
     "And the difference of two percentages is in percentage points."),
  ],
  "remember_at": [0.5, 1.5]},
}
json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote lesson.json')
