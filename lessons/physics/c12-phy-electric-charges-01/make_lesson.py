#!/usr/bin/env python3
"""Writes lesson.json for c12-phy-electric-charges-01 (Assertion-Reason, 1 mark: lightning and a closed car).
usage: python3 lessons/physics/c12-phy-electric-charges-01/make_lesson.py
The figure comes from fig_car.svg (made and checked by fig_car.py). The copy on the board is the teachers' model answer,
word for word (asserted below against question.json). Standard library only."""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(HERE, 'question.json'), encoding='utf8'))
SVG = open(os.path.join(HERE, 'fig_car.svg'), encoding='utf8').read().strip()


def s(hi, dev, en):
    return {'hi': hi, 'dev': dev, 'en': en}


# ---- the copy: the teachers' sentences, their order
CHECK_A = 'The metal body of the car is a **closed conducting shell**. The charge of the lightning flows over its **outer surface** to the ground and does not enter the inside.'
CHECK_R = 'For a closed conducting shell with **no charge inside**, the field everywhere inside is **zero** (**electrostatic shielding**).'
LINK = 'The person is safe exactly because the field inside the shell is zero.'
OPTIONS = ['(A) Both A and R are true and R is the correct explanation of A.',
           '(B) Both A and R are true and R is not the correct explanation of A.',
           '(C) A is true but R is false.',
           '(D) Both A and R are false.']
ANSWER = 'Answer: ' + OPTIONS[0].rstrip('.')
TRAP = "Even if both are true: test 'A because R'"

bank = ' '.join(re.sub(r'\*\*', '', l['line']) for l in Q['model_answer'])
for t in (CHECK_A, CHECK_R, LINK):
    assert t.replace('**', '') in bank, t                     # word for word from the bank
assert Q['model_answer'][-1]['line'].replace('*', '') == 'Answer: (A)' and Q['model_answer'][-1]['mark'] == '1'
assert len(TRAP) <= 44 and len(ANSWER) <= 110

QTEXT = ('Assertion (A): A person sitting inside a [[car|closed car]] [[safe|is safe]] if [[strike|lightning strikes]] the car.\n'
         'Reason (R): The [[field|electrostatic field]] inside a [[shell|closed conducting shell]] [[zero|is zero]].')
assert re.sub(r'\[\[[^|\]]+\|([^\]]*)\]\]', r'\1', QTEXT) == Q['question']['text']      # the teachers' question, unchanged

SCENE = ['cloud', 'rain', 'road', 'car', 'person', 'bolt', 'flow']        # the storm as it stands after section 1

L = {
    'id': 'c12-phy-electric-charges-01', 'class': 12, 'subject': 'Physics', 'chapter': 'Electric Charges and Fields',
    'topic': 'Electrostatic shielding', 'title': 'Lightning and a closed car', 'marks': 1,
    'pattern': 'misconception-check', 'format': 'assertion-reason',
    'source': {'label': Q['source_text']},
    'style': {'hook': 'real-life', 'opening': 'real-scene-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'exam-tip'},
    'question': {'text': QTEXT, 'options': OPTIONS},
    'hook': {'title': 'Class 12 · Electric Charges and Fields · 1 mark',
             'text': 'A thunderstorm, and you are in a car. Stay inside or get out? This 1-mark question decides.'},
    'intro': [
        s('Toofan me tum car ke andar ho: safe ho ya nahi?',
          'तूफ़ान में तुम कार के अंदर हो, सेफ़ हो या नहीं?',
          'You are inside a car in a storm: are you safe or not?'),
        s('Ek mark ka question, chalo dekhein.',
          'एक मार्क का क्वेश्चन, चलो देखें।',
          "It is a one-mark question; let's look."),
    ],
    'figures': {'car': SVG},
    'sections': [
        {'id': 'storm', 'title': 'The storm', 'scenes': [
            # the opening: the storm drawn part by part while Sir tells it as a story (the card comes in section 2: with the
            # picture pinned above it, the card and its four options do not fit a phone's board)
            {'id': 's01', 'title': 'The storm',
             'say': [
                 s('Dekho, tez baarish hai, aur ek closed car road par khadi hai.',
                   'देखो, तेज़ बारिश है, और एक क्लोज़्ड कार रोड पर खड़ी है।',
                   'Look, it is raining hard, and a closed car is standing on the road.'),
                 s('Andar Aman baitha hai, aur achanak lightning car ki roof par girti hai.',
                   'अंदर अमन बैठा है, और अचानक लाइटनिंग कार की रूफ़ पर गिरती है।',
                   'Aman is sitting inside, and suddenly lightning strikes the roof of the car.'),
             ],
             'board': [
                 {'at': 0, 'type': 'fig', 'fig': 'car'},
                 {'at': 0.1, 'type': 'show', 'ids': ['cloud']},
                 {'at': 0.3, 'type': 'show', 'ids': ['rain']},
                 {'at': 0.55, 'type': 'show', 'ids': ['road']},
                 {'at': 0.7, 'type': 'show', 'ids': ['car']},
                 {'at': 1.25, 'type': 'show', 'ids': ['person']},
                 {'at': 1.7, 'type': 'show', 'ids': ['bolt']},
                 {'at': 1.85, 'type': 'status', 'text': 'lightning hits the roof', 'tone': 'amber'},
             ]},
            # a lightning round on the picture: three true/false claims about where the charge goes; the answer draws it
            {'id': 's02', 'title': 'Where the charge goes',
             'say': [
                 s('Lightning ka charge ab ground tak jaayega, par kis raaste se?',
                   'लाइटनिंग का चार्ज अब ग्राउंड तक जाएगा, पर किस रास्ते से?',
                   'The charge of the lightning will now go to the ground, but by which path?'),
             ],
             'board': [
                 {'at': 0.3, 'type': 'pulse', 'ids': ['bolt']},
                 {'at': 0.6, 'type': 'status', 'text': 'roof → ? → ground', 'tone': 'amber'},
                 {'at': 'ok:1.25', 'type': 'show', 'ids': ['flow']},
                 {'at': 'ok:1.45', 'type': 'pulse', 'ids': ['flow']},
                 {'at': 'ok:1.7', 'type': 'status', 'text': 'charge runs over the outer surface', 'tone': 'blue'},
             ],
             'ask': {'kind': 'lightning', 'device': 'quick-recall', 'prompt': 'Lightning round: true or false?', 'xp': 10, 'seconds': 20,
                     'cards': [
                         {'t': 'The charge goes through the person.', 'true': False},
                         {'t': 'The rubber tyres stop the charge.', 'true': False},
                         {'t': 'The charge runs over the metal body.', 'true': True},
                     ],
                     'ok_say': [
                         s('Sahi!', 'सही!', 'Right!'),
                         s('Tyres nahi rokte: itna bada charge unke upar se kood kar ground me jaata hai, metal body ki outer surface par daudte hue.',
                           'टायर्स नहीं रोकते, इतना बड़ा चार्ज उनके ऊपर से कूदकर ग्राउंड में जाता है, मेटल बॉडी की आउटर सरफ़ेस पर दौड़ते हुए।',
                           'The tyres do not stop it: so big a charge jumps past them into the ground, running over the outer surface of the metal body.'),
                     ]}},
        ]},
        {'id': 'checka', 'title': 'Check A: the card', 'scenes': [
            # the card: the story's deciding phrases light up as Sir says them; then a quick tap on the physics name of the
            # body; the answer writes Check A
            {'id': 's03', 'title': 'Name it in R',
             'say': [
                 s('Card par ye teen phrases dekho: closed car, lightning, safe.',
                   'कार्ड पर ये तीन फ़्रेज़ेस देखो, क्लोज़्ड कार, लाइटनिंग, सेफ़।',
                   'On the card, look at these three phrases: closed car, lightning, safe.'),
                 s('R me is metal body ka physics naam kya likha hai?',
                   'आर में इस मेटल बॉडी का फ़िज़िक्स नाम क्या लिखा है?',
                   'What physics name does R give this metal body?'),
             ],
             'board': [
                 {'at': 0, 'type': 'question', 'label': 'Competency-based question', 'sub': '1 mark'},
                 {'at': 0.35, 'type': 'mark', 'target': 'car', 'style': 'underline'},
                 {'at': 0.6, 'type': 'mark', 'target': 'strike', 'style': 'highlight'},
                 {'at': 0.9, 'type': 'mark', 'target': 'safe', 'style': 'highlight'},
                 {'at': 'ans', 'type': 'mark', 'target': 'shell', 'style': 'underline'},
                 {'at': 'ok:1.6', 'type': 'point', 'head': 'Check A: true', 'text': CHECK_A},
             ],
             'ask': {'kind': 'catch', 'device': 'trap-word', 'prompt': "Which words in R name the car's metal body?", 'xp': 10,
                     'options': [
                         {'v': 'field', 't': 'electrostatic field', 'say': [
                             s("'Electrostatic field' to wo quantity hai jiski value R bata raha hai, kisi body ka naam nahi.",
                               'इलेक्ट्रोस्टैटिक फ़ील्ड तो वो क्वांटिटी है, जिसकी वैल्यू आर बता रहा है, किसी बॉडी का नाम नहीं।',
                               "'Electrostatic field' is the quantity whose value R is giving, not the name of a body."),
                             s('Body ka naam dhundho, phir socho.', 'बॉडी का नाम ढूँढो, फिर सोचो।', 'Look for the name of the body; think again.'),
                         ]},
                         {'v': 'shell', 't': 'closed conducting shell', 'ok': True, 'say': [
                             s('Sahi pakda!', 'सही पकड़ा!', 'Well caught!'),
                             s('Closed metal body hi closed conducting shell hai, aur charge andar nahi aata, isliye A true hai.',
                               'क्लोज़्ड मेटल बॉडी ही क्लोज़्ड कंडक्टिंग शेल है, और चार्ज अंदर नहीं आता, इसलिए ए ट्रू है।',
                               'The closed metal body is a closed conducting shell, and the charge does not come inside, so A is true.'),
                         ]},
                         {'v': 'zero', 't': 'is zero', 'say': [
                             s("'Is zero' to field ki value hai, yaani R ka claim.",
                               'इज़ ज़ीरो तो फ़ील्ड की वैल्यू है, यानी आर का क्लेम।',
                               "'Is zero' is the value of the field, that is, R's claim."),
                             s('Hume body ka naam chahiye, value nahi, phir socho.',
                               'हमें बॉडी का नाम चाहिए, वैल्यू नहीं, फिर सोचो।',
                               'We need the name of the body, not a value; think again.'),
                         ]},
                     ],
                     'hint': [s('Metal me charge flow kar sakta hai, aise material ke liye jo word hai, use R me dhundho.',
                                'मेटल में चार्ज फ़्लो कर सकता है, ऐसे मटीरियल के लिए जो वर्ड है, उसे आर में ढूँढो।',
                                'Charge can flow in a metal; look in R for the word used for such a material.')]}},
        ]},
        {'id': 'checkr', 'title': 'Check R and the Link', 'scenes': [
            # the mark-earning decision; the answer turns the inside green and writes E = 0
            {'id': 's04', 'title': 'Field inside, then the option',
             'say': [
                 s('Ab andar dekho: charge bahar hi bahar nikal gaya, andar ek bhi charge nahi, band steel ki lift jaisa, jahan phone ka signal bhi nahi aata.',
                   'अब अंदर देखो, चार्ज बाहर ही बाहर निकल गया, अंदर एक भी चार्ज नहीं, बंद स्टील की लिफ़्ट जैसा, जहाँ फ़ोन का सिग्नल भी नहीं आता।',
                   'Now look inside: the charge went away along the outside, not one charge is inside, like a closed steel lift, where even the phone signal does not reach.'),
                 s("Dono true lagein, to bhi 'A because R' test karo: kaunsa option?",
                   'दोनों ट्रू लगें, तो भी ए बिकॉज़ आर टेस्ट करो, कौनसा ऑप्शन?',
                   "Even if both look true, test 'A because R': which option?"),
             ],
             'board': [
                 {'at': 0, 'type': 'fig', 'fig': 'car', 'size': 's'},
                 {'at': 0, 'type': 'show', 'ids': SCENE},
                 {'at': 0.15, 'type': 'pulse', 'ids': ['person']},
                 {'at': 0.35, 'type': 'status', 'text': 'no charge inside the shell', 'tone': 'blue'},
                 {'at': 0.6, 'type': 'show', 'ids': ['lift']},
                 {'at': 1.4, 'type': 'write', 'text': TRAP, 'color': 'red', 'size': 'sm'},
                 {'at': 'ok:1.6', 'type': 'show', 'ids': ['safe', 'e0']},
                 {'at': 'ok:1.75', 'type': 'status', 'text': 'E = 0 inside: shielded', 'tone': 'green'},
             ],
             'ask': {'kind': 'mcq', 'device': 'why', 'prompt': 'Which option is correct?', 'xp': 10,
                     'options': [
                         {'v': 'A', 't': '(A) Both true, R explains A', 'ok': True, 'say': [
                             s('Bilkul!', 'बिल्कुल!', 'Exactly!'),
                             s('Andar charge nahi, to har point par field zero hai.',
                               'अंदर चार्ज नहीं, तो हर पॉइंट पर फ़ील्ड ज़ीरो है।',
                               'With no charge inside, the field is zero at every point inside.'),
                         ]},
                         {'v': 'B', 't': '(B) Both true, R does not explain A', 'say': [
                             s('Tum shayad Aman ki safety ka koi aur reason maan rahe ho.',
                               'तुम शायद अमन की सेफ़्टी का कोई और रीज़न मान रहे हो।',
                               "Perhaps you are taking some other reason for Aman's safety."),
                             s('Par tyres to charge ko rok hi nahi sakte the, ye lightning round me dekha.',
                               'पर टायर्स तो चार्ज को रोक ही नहीं सकते थे, ये लाइटनिंग राउंड में देखा।',
                               'But the tyres could not stop the charge; we saw that in the lightning round.'),
                             s("'A because R' ek baar aur padho, phir socho.",
                               'ए बिकॉज़ आर एक बार और पढ़ो, फिर सोचो।',
                               "Read 'A because R' once more and think again."),
                         ]},
                         {'v': 'C', 't': '(C) A true, R false', 'say': [
                             s('Tumne R ko false maana, shayad ye sochkar ki charged car ke andar field hona hi chahiye.',
                               'तुमने आर को फ़ॉल्स माना, शायद ये सोचकर कि चार्ज्ड कार के अंदर फ़ील्ड होना ही चाहिए।',
                               'You took R as false, perhaps thinking that a charged car must have a field inside.'),
                             s('Figure me dekho charge kahan hai, outer surface par ya andar, phir socho.',
                               'फ़िगर में देखो चार्ज कहाँ है, आउटर सरफ़ेस पर या अंदर, फिर सोचो।',
                               'Look at the figure to see where the charge is, on the outer surface or inside, and think again.'),
                         ]},
                         {'v': 'D', 't': '(D) Both false', 'say': [
                             s('Metal conductor hai, isliye tumhe laga ki charge person tak pahunch jaayega.',
                               'मेटल कंडक्टर है, इसलिए तुम्हें लगा कि चार्ज पर्सन तक पहुँच जाएगा।',
                               'Metal is a conductor, so you felt the charge would reach the person.'),
                             s('Par Check A board par likha hai, charge outer surface se nikal gaya tha, phir socho.',
                               'पर चेक ए बोर्ड पर लिखा है, चार्ज आउटर सरफ़ेस से निकल गया था, फिर सोचो।',
                               'But Check A is on the board: the charge left along the outer surface; think again.'),
                         ]},
                     ],
                     'hint': [s('Ek sentence banao, person safe hai because shell ke andar field zero hai, aur dekho ye sahi padhta hai ya nahi.',
                                'एक सेंटेंस बनाओ, पर्सन सेफ़ है बिकॉज़ शेल के अंदर फ़ील्ड ज़ीरो है, और देखो ये सही पढ़ता है या नहीं।',
                                "Make one sentence, 'the person is safe because the field inside the shell is zero', and see whether it reads true.")]}},
            # the copy of Check R, the Link and the answer: no ask, so no card covers the board; the picture glows with each idea
            {'id': 's05', 'title': 'Write the answer',
             'say': [
                 s('To yahi electrostatic shielding hai, isliye R true hai.',
                   'तो यही इलेक्ट्रोस्टैटिक शील्डिंग है, इसलिए आर ट्रू है।',
                   'So this is electrostatic shielding, and therefore R is true.'),
                 s('Aman isi zero field se safe hai, to R hi A ka reason hai.',
                   'अमन इसी ज़ीरो फ़ील्ड से सेफ़ है, तो आर ही ए का रीज़न है।',
                   'Aman is safe because of this very zero field, so R is the reason for A.'),
                 s('To answer option A: dono true, aur R correct explanation.',
                   'तो आंसर, ऑप्शन ए, दोनों ट्रू, और आर करेक्ट एक्सप्लेनेशन।',
                   'So the answer is option A: both are true, and R is the correct explanation.'),
             ],
             'board': [
                 {'at': 0.2, 'type': 'pulse', 'ids': ['e0']},
                 {'at': 0.35, 'type': 'point', 'head': 'Check R: true', 'text': CHECK_R},
                 {'at': 1.15, 'type': 'pulse', 'ids': ['person', 'safe']},
                 {'at': 1.3, 'type': 'point', 'head': 'Link: R explains A', 'text': LINK},
                 {'at': 2.3, 'type': 'write', 'wrap': True, 'color': 'green', 'text': ANSWER, 'mark': '1'},
             ]},
        ]},
    ],
    'remember': ['Closed metal body = closed conducting shell', "Test the Link: read 'A because R'", "Write the letter and the option's words"],
    'words': [
        ['Assertion', 'A statement that is claimed to be true.', 'Here: what A says about the person in the car.'],
        ['Reason', 'A second statement, offered as the cause of the first.', 'Here: what R says about the field.'],
        ['correct explanation', "R is why A happens: 'A because R' reads true.", 'It decides between options (A) and (B).'],
        ['electrostatic field', 'The electric field of charges at rest.', 'R gives its value.'],
        ['lightning', 'A very large electric discharge between a cloud and the ground.', 'Here it strikes the car.'],
    ],
    'end': {
        'title': 'Safe inside the car: option (A)',
        'card': 'Full marks: the letter and its words.',
        'say': [
            s('Yaad rakho, closed metal body yaani closed conducting shell.',
              'याद रखो, क्लोज़्ड मेटल बॉडी, यानी क्लोज़्ड कंडक्टिंग शेल।',
              'Remember: a closed metal body is a closed conducting shell.'),
            s("Link ke liye 'A because R' padho.",
              'लिंक के लिए, ए बिकॉज़ आर पढ़ो।',
              "To test the Link, read 'A because R'."),
            s('Aur exam me letter ke saath option ke words bhi likho.',
              'और एग्ज़ाम में लेटर के साथ, ऑप्शन के वर्ड्स भी लिखो।',
              "And in the exam write the option's words along with the letter."),
        ],
        'remember_at': [0.4, 1.3, 2.4],
    },
}

# ---- checks before writing
main = [x for x in L['intro']] + [x for x in L['end']['say']]
for sec in L['sections']:
    for sc in sec['scenes']:
        main += sc['say']
        if sc.get('ask'): main += sc['ask'].get('ok_say') or next(o['say'] for o in sc['ask']['options'] if o.get('ok'))
words = sum(len(x['hi'].split()) for x in main)
assert words <= 230, words                                   # 100 s at 2.3 words a second
marks = [it['mark'] for sec in L['sections'] for sc in sec['scenes'] for it in sc['board'] if it.get('mark')]
assert marks == ['1']
for w in L['words']:                                         # no word card may give the catch or a verdict away
    assert not re.search(r'conducting shell|shielding|a shell\b', ' '.join(w)), w
json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'wrote lesson.json · main path {words} words, about {round(words / 2.3)} s')
