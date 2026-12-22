#!/usr/bin/env python3
"""Reshapes this lesson to rules version 2 (teachers' review, 21 December 2026): pipeline/rules/teacher-review.md.
Keeps the id, the question, the figure and the word cards of lesson.json; replaces the script (intro, sections, end).
Run from anywhere: python3 reshape_rules2.py   (it rewrites lesson.json beside it; running it twice gives the same file)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, 'lesson.json')
L = json.load(open(P, encoding='utf8'))
S = lambda hi, dev, en: {'hi': hi, 'dev': dev, 'en': en}

L['rules'] = 2
L['style'] = {'hook': 'predict', 'opening': 'predict-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'exam-tip'}
L['hook'] = {'title': 'Class 12 · Electric Charges and Fields · 1 mark', 'text': 'Lightning hits the car you are sitting in. Stay inside or get out? One mark rides on the reason.'}
L['intro'] = [
    S('Storm me lightning tumhari car par girti hai.', 'स्टॉर्म में लाइटनिंग तुम्हारी कार पर गिरती है।', 'In a storm, lightning strikes your car.'),
    S('Andar baithe raho, ya bahar bhaago?', 'अंदर बैठे रहो, या बाहर भागो?', 'Do you stay inside, or run out?'),
]
# the paper's wording of (B) is "but R is not the correct explanation of A" (ask review 1, fix 6). The bank prints no options
# for its Assertion–Reason questions; these four are the standard ones of the past-year papers.
L['question']['options'][1] = '(B) Both A and R are true but R is not the correct explanation of A.'
OPT = L['question']['options']          # the four standard options printed on the question card, (A) to (D)

# Order (ask review 1): the paper's four options come BEFORE anything on the board says "true"; the student makes all three
# decisions (A, R, the link) as in the exam. Then the strike and three statements that separate (A) from (B). The copy is the proof.
L['sections'] = [
 {'id': 'paper', 'title': 'Assertion and Reason', 'scenes': [
  {'id': 's01', 'title': 'Read A and R',
   'say': [
    S('Assertion: closed car ke andar baitha person safe hai.', 'असर्शन, क्लोज़्ड कार के अंदर बैठा पर्सन सेफ़ है।', 'Assertion: a person sitting inside a closed car is safe.'),
    S('Reason: closed conducting shell ke andar electrostatic field zero hota hai.', 'रीज़न, क्लोज़्ड कंडक्टिंग शेल के अंदर इलेक्ट्रोस्टैटिक फ़ील्ड ज़ीरो होता है।', 'Reason: the electrostatic field inside a closed conducting shell is zero.'),
   ],
   'board': [
    {'at': 0.15, 'type': 'write', 'wrap': True, 'size': 'sm', 'text': 'A: A person sitting inside a closed car is safe if lightning strikes the car.'},
    {'at': 1.15, 'type': 'write', 'wrap': True, 'size': 'sm', 'text': 'R: The electrostatic field inside a closed conducting shell is zero.'},
   ]},
  {'id': 's02', 'title': 'Which option?',
   'say': [
    S('Dono ko check karo: kaunsa option sahi hai?', 'दोनों को चेक करो, कौनसा ऑप्शन सही है?', 'Check both: which option is correct?'),
   ],
   'board': [],
   'ask': {'kind': 'mcq', 'paper': True, 'device': 'why', 'prompt': 'Which option is correct?', 'xp': 10,
    'options': [
     {'v': 'A', 't': OPT[0], 'ok': True, 'say': [
       S('Bilkul!', 'बिल्कुल!', 'Exactly!'),
       S('Andar field zero hai, isi wajah se person safe hai.', 'अंदर फ़ील्ड ज़ीरो है, इसी वजह से पर्सन सेफ़ है।', 'The field inside is zero, which is why the person is safe.')]},
     {'v': 'B', 't': OPT[1], 'say': [
       S('Dono true, ye sahi hai.', 'दोनों ट्रू, ये सही है।', 'Both are true, that is right.'),
       S('Par person safe kis wajah se hai, phir socho.', 'पर पर्सन सेफ़ किस वजह से है, फिर सोचो।', 'But ask why the person is safe; think again.')]},
     {'v': 'C', 't': OPT[2], 'say': [
       S('Closed conducting shell hai, andar charge nahi.', 'क्लोज़्ड कंडक्टिंग शेल है, अंदर चार्ज नहीं।', 'It is a closed conducting shell with no charge inside.'),
       S('Electrostatic shielding yaad karo, phir socho.', 'इलेक्ट्रोस्टैटिक शील्डिंग याद करो, फिर सोचो।', 'Recall electrostatic shielding; think again.')]},
     {'v': 'D', 't': OPT[3], 'say': [
       S('Car ki metal body conductor hai.', 'कार की मेटल बॉडी कंडक्टर है।', 'The metal body of the car is a conductor.'),
       S('Charge outer surface se ground me jaata hai, phir socho.', 'चार्ज आउटर सर्फ़ेस से ग्राउंड में जाता है, फिर सोचो।', 'The charge goes to the ground over the outer surface; think again.')]},
    ],
    'hint': [S("Pehle A check karo, phir R, phir 'A because R' padho.", 'पहले ए चेक करो, फिर आर, फिर ए बिकॉज़ आर पढ़ो।', "Check A first, then R, then read 'A because R'.")],
   }},
 ]},
 {'id': 'strike', 'title': 'The strike', 'scenes': [
  {'id': 's03', 'title': 'True or false?',
   'say': [
    S('Ab dekho, lightning car ki metal roof par giri.', 'अब देखो, लाइटनिंग कार की मेटल रूफ़ पर गिरी।', 'Now look, lightning has struck the metal roof of the car.'),
    S('Teen statements check karo: true ya false?', 'तीन स्टेटमेंट्स चेक करो, ट्रू या फ़ॉल्स?', 'Check three statements: true or false?'),
   ],
   'board': [
    {'at': 0, 'type': 'fig', 'fig': 'car'},
    {'at': 0, 'type': 'show', 'ids': ['cloud', 'road', 'car', 'person']},            # no rain: the streaks ran behind the labels (figure rule, 21 Dec 2026)
    {'at': 0.5, 'type': 'show', 'ids': ['bolt']},
    {'at': 0.9, 'type': 'status', 'text': 'roof → ? → ground', 'tone': 'amber'},
    {'at': 'ans', 'type': 'show', 'ids': ['flow']},
    {'at': 'ok:0.3', 'type': 'pulse', 'ids': ['flow']},
    {'at': 'ok:0.4', 'type': 'status', 'text': 'charge runs over the outer surface', 'tone': 'blue'},
   ],
   # three statements that need the chapter and separate option (A) from option (B): what really keeps the person safe
   'ask': {'kind': 'lightning', 'device': 'quick-recall', 'prompt': '3 statements. Tap True or False for each.', 'xp': 10,
    'cards': [
     {'t': 'The rubber tyres are what keep the person safe.', 'true': False},
     {'t': 'The charge flows only over the outer surface of the metal body.', 'true': True},
     {'t': 'The field inside is zero only if the car is earthed.', 'true': False},
    ],
    'ok_say': [
     S('Dekho, charge outer surface se ground me gaya: tyres ya earthing ka role nahi.', 'देखो, चार्ज आउटर सर्फ़ेस से ग्राउंड में गया, टायर्स या अर्थिंग का रोल नहीं।', 'See, the charge went to the ground over the outer surface: tyres and earthing play no part.')],
    'hint': [S('Metal conductor hai: charge usi par behta hai.', 'मेटल कंडक्टर है, चार्ज उसी पर बहता है।', 'Metal is a conductor: the charge flows on it.')],
   }},
 ]},
 {'id': 'copy', 'title': 'Check A, Check R, Link', 'scenes': [
  {'id': 's04', 'title': 'Write the answer',
   'say': [
    S('Ab copy me likho: car ki metal body ek closed conducting shell hai.', 'अब कॉपी में लिखो, कार की मेटल बॉडी एक क्लोज़्ड कंडक्टिंग शेल है।', 'Now write it in the copy: the metal body of the car is a closed conducting shell.'),
    S('Charge outer surface se ground me gaya, andar nahi aaya: A true.', 'चार्ज आउटर सर्फ़ेस से ग्राउंड में गया, अंदर नहीं आया, ए ट्रू।', 'The charge went over the outer surface to the ground and did not come inside: A is true.'),
    S('Aise shell ke andar field zero hota hai, electrostatic shielding: R bhi true.', 'ऐसे शेल के अंदर फ़ील्ड ज़ीरो होता है, इलेक्ट्रोस्टैटिक शील्डिंग, आर भी ट्रू।', 'Inside such a shell the field is zero, electrostatic shielding: R is true too.'),
    S('Person isi zero field ki wajah se safe hai, to R hi A ka reason hai.', 'पर्सन इसी ज़ीरो फ़ील्ड की वजह से सेफ़ है, तो आर ही ए का रीज़न है।', 'The person is safe because of this very zero field, so R is the reason for A.'),
    S('To answer: option A, dono true, aur R correct explanation hai.', 'तो आंसर, ऑप्शन ए, दोनों ट्रू, और आर करेक्ट एक्सप्लेनेशन है।', 'So the answer is option A: both A and R are true, and R is the correct explanation of A.'),
   ],
   'board': [
    {'at': 0.6, 'type': 'point', 'head': 'Check A: true', 'text': 'The metal body of the car is a **closed conducting shell**. The charge of the lightning flows over its **outer surface** to the ground and does not enter the inside.'},
    {'at': 2.3, 'type': 'point', 'head': 'Check R: true', 'text': 'For a closed conducting shell with **no charge inside**, the field everywhere inside is **zero** (**electrostatic shielding**).'},
    {'at': 3.05, 'type': 'write', 'text': "Both true? Now test 'A because R'", 'color': 'red', 'size': 'sm'},
    {'at': 3.5, 'type': 'point', 'head': 'Link: R explains A', 'text': 'The person is safe exactly because the field inside the shell is zero.'},
    {'at': 4.3, 'type': 'write', 'wrap': True, 'color': 'green', 'text': 'Answer: (A) Both A and R are true and R is the correct explanation of A', 'mark': '1'},
   ]},
 ]},
]
L['remember'] = ["Both true? Still test 'A because R'", "Write the letter and the option's words"]
L['end'] = {'title': 'Safe inside the car: option (A)', 'card': 'Full marks: the letter and its words.', 'answer': True,
 'say': [
  S("Yaad rakho: A aur R dono true hon, tab bhi 'A because R' padh kar dekho.", 'याद रखो, ए और आर दोनों ट्रू हों, तब भी ए बिकॉज़ आर पढ़ कर देखो।', "Remember: even when A and R are both true, read 'A because R' and check."),
  S('Aur letter ke saath option ke words bhi likho.', 'और लेटर के साथ ऑप्शन के वर्ड्स भी लिखो।', "And write the option's words along with the letter."),
 ], 'remember_at': [0.45, 1.4]}
json.dump(L, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('wrote', P)
