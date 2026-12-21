#!/usr/bin/env python3
"""Writes lesson.json for the explainer demo: one assertion-reason question (1 mark) taught the way an animated explainer video
tells it: a hook, the story of a named student (Riya in her car when a storm starts) told over a scene that builds and moves,
a prediction, a tap on the picture, one daily-life analogy beside the real thing, the exam copy written as the result of what
the student found, the option, and a short recap with a memory hook in green (pipeline/rules/visual-first.md, 0 and 0b).

usage: python3 pipeline/tests/explainer-demo/make_lesson.py
The figures come from fig_storm.py (the story scene, carried through the whole lesson) and fig_recap.py (the end card),
which draw them with the scene kit (pipeline/tools/scene.py).
The copy on the board is the teachers' model answer, word for word (asserted below). Standard library only."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fig_storm, fig_recap


def s(hi, dev, en):
    return {'hi': hi, 'dev': dev, 'en': en}


# ---- the question and the teachers' answer (teachers' bank: Physics, Class 12, Electric Charges and Fields, 1 mark)
QUESTION = ('Assertion (A): A person sitting inside a closed car is safe if lightning strikes the car.\n'
            'Reason (R): The electrostatic field inside a closed conducting shell is zero.')
OPTIONS = ['(A) Both A and R are true and R is the correct explanation of A.',
           '(B) Both A and R are true and R is not the correct explanation of A.',
           '(C) A is true but R is false.',
           '(D) Both A and R are false.']
TEACHERS = ['Check A: The metal body of the car is a closed conducting shell. The charge of the lightning flows over its outer surface to the ground and does not enter the inside. So A is true.',
            'Check R: For a closed conducting shell with no charge inside, the field everywhere inside is zero (electrostatic shielding). So R is true.',
            'Link: The person is safe exactly because the field inside the shell is zero. So R correctly explains A.',
            'Answer: (A)']

QTEXT = ('Assertion (A): A person sitting inside a [[car|closed car]] [[safe|is safe]] if [[strike|lightning strikes]] the car.\n'
         'Reason (R): The electrostatic field inside a [[shell|closed conducting shell]] [[zero|is zero]].')
assert re.sub(r'\[\[[^|\]]+\|([^\]]*)\]\]', r'\1', QTEXT) == QUESTION                    # the teachers' question, unchanged

# the copy: (heading, text); bold only marks the keywords
COPY = [('Check A:', 'The metal body of the car is a **closed conducting shell**. The charge of the lightning flows over its **outer surface** to the ground and does not enter the inside. So A is true.'),
        ('Check R:', 'For a closed conducting shell with **no charge inside**, the field everywhere inside is **zero** (**electrostatic shielding**). So R is true.'),
        ('Link:', 'The person is safe exactly because the field inside the shell is zero. So R correctly explains A.')]
ANSWER = 'Answer: ' + OPTIONS[0]
for (head, text), line in zip(COPY, TEACHERS):
    assert head + ' ' + text.replace('**', '') == line, line                              # word for word
assert ANSWER.startswith(TEACHERS[3]) and len(ANSWER) <= 110
HOOK_LINE = 'Metal car = steel tiffin: safe inside'
KEY_LINE = 'Electrostatic shielding: E = 0 inside'
assert len(HOOK_LINE) <= 44 and len(KEY_LINE) <= 44

STORM = fig_storm.build()
RECAP = fig_recap.build()

L = {
    'id': 'explainer-demo', 'class': 12, 'subject': 'Physics', 'chapter': 'Electric Charges and Fields',
    'topic': 'Electrostatic shielding', 'title': 'Riya, a car and a lightning bolt', 'marks': 1,
    'pattern': 'misconception-check', 'format': 'assertion-reason',
    'source': {'label': 'Practice question'},
    'style': {'hook': 'surprise', 'opening': 'predict-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'real-life-link'},
    'question': {'text': QTEXT, 'options': OPTIONS},
    'hook': {'title': 'Class 12 · Electric Charges and Fields · 1 mark',
             'text': "Lightning hits Riya's car, and she does not feel a thing. How?"},
    'intro': [
        s('Socho, lightning car par gire, aur andar baithi ladki ko kuch na ho!',
          'सोचो, लाइटनिंग कार पर गिरे, और अंदर बैठी लड़की को कुछ न हो!',
          'Imagine lightning striking a car, and the girl sitting inside not being hurt at all!'),
        s('Chalo, Riya ki story se samajhte hain.',
          'चलो, रिया की स्टोरी से समझते हैं।',
          "Come, let us understand it through Riya's story."),
    ],
    'figures': {'storm': STORM, 'recap': RECAP},
    'sections': [
        # ---------------------------------------------------------------- 1 · the story, the prediction, the tap, the analogy
        {'id': 'story', 'title': 'Riya in the storm', 'scenes': [
            {'id': 's01', 'title': 'Riya on the highway',
             'say': [
                 s('Ye Riya hai, highway par car chala rahi hai.',
                   'ये रिया है, हाइवे पर कार चला रही है।',
                   'This is Riya, driving her car on the highway.'),
                 s('Achanak storm aa jaata hai, tez baarish ke saath.',
                   'अचानक स्टॉर्म आ जाता है, तेज़ बारिश के साथ।',
                   'Suddenly a storm arrives, with heavy rain.'),
                 s('Tabhi lightning directly uski car par girti hai!',
                   'तभी लाइटनिंग डायरेक्टली उसकी कार पर गिरती है!',
                   'Just then, lightning strikes her car directly!'),
             ],
             'board': [
                 {'at': 0, 'type': 'fig', 'fig': 'storm', 'size': 'l'},
                 {'at': 0, 'type': 'show', 'ids': ['car', 'riya_s']},
                 {'at': 0.5, 'type': 'show', 'ids': ['tag']},
                 {'at': 1.15, 'type': 'show', 'ids': ['cloud']},
                 {'at': 1.5, 'type': 'show', 'ids': ['rain']},
                 {'at': 1.75, 'type': 'swap', 'hide': ['riya_s', 'tag'], 'show': ['riya_w']},
                 {'at': 2.4, 'type': 'show', 'ids': ['bolt']},
                 {'at': 2.55, 'type': 'pulse', 'ids': ['car']},
                 {'at': 2.75, 'type': 'status', 'text': 'Lightning strikes the car!', 'tone': 'amber'},
             ]},
            {'id': 's02', 'title': 'Guess first',
             'say': [
                 s('Tumhe kya lagta hai, Riya safe hai ya danger me?',
                   'तुम्हें क्या लगता है, रिया सेफ़ है या डेंजर में?',
                   'What do you think: is Riya safe, or in danger?'),
             ],
             'board': [
                 {'at': 0.25, 'type': 'show', 'ids': ['think']},
                 {'at': 0.6, 'type': 'pulse', 'ids': ['riya_w']},
                 {'at': 'ok:1.3', 'type': 'status', 'text': 'Riya is safe. But why?', 'tone': 'blue'},
             ],
             'ask': {'kind': 'mcq', 'device': 'predict-then-see', 'prompt': 'Lightning has hit the car. Is Riya safe?', 'xp': 10,
                     'options': [
                         {'v': 'danger', 't': 'In danger', 'say': [
                             s('Darr lagna natural hai, par car ki body metal ki hai.',
                               'डर लगना नैचुरल है, पर कार की बॉडी मेटल की है।',
                               'Being scared is natural, but the body of the car is metal.'),
                             s('Charge ke paas ek easy path hai, phir socho.',
                               'चार्ज के पास एक ईज़ी पाथ है, फिर सोचो।',
                               'The charge has an easy path; think again.')]},
                         {'v': 'safe', 't': 'Safe', 'ok': True, 'say': [
                             s('Sahi socha!', 'सही सोचा!', 'Good thinking!'),
                             s('Par kyun safe hai, ye abhi dekhte hain.',
                               'पर क्यों सेफ़ है, ये अभी देखते हैं।',
                               'But why she is safe, we will see right now.')]},
                     ]}},
            {'id': 's03', 'title': 'Where does the charge go?',
             'say': [
                 s('Lightning ka charge ground tak jaayega.',
                   'लाइटनिंग का चार्ज ग्राउंड तक जाएगा।',
                   'The charge of the lightning will go to the ground.'),
                 s('Par kis path se, body ke upar se ya cabin ke andar se?',
                   'पर किस पाथ से, बॉडी के ऊपर से या केबिन के अंदर से?',
                   'But along which path: over the body, or through the cabin?'),
             ],
             'board': [
                 {'at': 0, 'type': 'hide', 'ids': ['think']},
                 {'at': 0.3, 'type': 'pulse', 'ids': ['bolt']},
                 {'at': 0.7, 'type': 'status', 'text': 'Roof → ? → ground', 'tone': 'amber'},
                 {'at': 1.3, 'type': 'show', 'ids': ['pathA']},
                 {'at': 1.65, 'type': 'show', 'ids': ['pathB']},
                 {'at': 'ans', 'type': 'swap', 'hide': ['pathA', 'pathB'], 'show': ['flow']},
                 {'at': 'ok:1.3', 'type': 'show', 'ids': ['lab_charge']},
                 {'at': 'ok:1.5', 'type': 'status', 'text': 'Charge runs over the outer surface', 'tone': 'amber'},
                 {'at': 'ok:2.3', 'type': 'show', 'ids': ['e0']},
                 {'at': 'ok:2.5', 'type': 'swap', 'hide': ['riya_w'], 'show': ['riya_h']},
                 {'at': 'ok:2.7', 'type': 'status', 'text': 'E = 0 inside the cabin', 'tone': 'green'},
             ],
             'ask': {'kind': 'pick', 'device': 'where-on-figure', 'prompt': 'Which path does the charge take to the ground?', 'xp': 15,
                     'options': [
                         {'v': 'cabin', 't': 'Through the cabin', 'say': [
                             s('Cabin me hawa hai, aur hawa charge ke liye bahut difficult path hai.',
                               'केबिन में हवा है, और हवा चार्ज के लिए बहुत डिफ़िकल्ट पाथ है।',
                               'The cabin is full of air, and air is a very difficult path for charge.'),
                             s('Charge easy path dhundhta hai, phir socho.',
                               'चार्ज ईज़ी पाथ ढूँढता है, फिर सोचो।',
                               'Charge looks for the easy path; think again.')]},
                         {'v': 'body', 't': 'Over the metal body', 'ok': True, 'say': [
                             s('Bilkul!', 'बिल्कुल!', 'Exactly!'),
                             s('Metal body conductor hai, charge uski outer surface se ground me chala jaata hai.',
                               'मेटल बॉडी कंडक्टर है, चार्ज उसकी आउटर सर्फ़ेस से ग्राउंड में चला जाता है।',
                               'The metal body is a conductor, so the charge flows over its outer surface into the ground.'),
                             s('Andar kuch nahi aata, cabin me field zero hai.',
                               'अंदर कुछ नहीं आता, केबिन में फ़ील्ड ज़ीरो है।',
                               'Nothing comes inside, so the field in the cabin is zero.')]},
                     ],
                     'hint': [s('Socho, charge metal me easily chalta hai ya hawa me?',
                                'सोचो, चार्ज मेटल में ईज़िली चलता है या हवा में?',
                                'Think: does charge move easily through metal, or through air?')]}},
            {'id': 's04', 'title': 'Like a steel tiffin',
             'say': [
                 s('Ye tumhare steel tiffin jaisa hai.',
                   'ये तुम्हारे स्टील टिफ़िन जैसा है।',
                   'This is just like your steel tiffin box.'),
                 s('Bahar kuch bhi ho, andar khana safe rehta hai.',
                   'बाहर कुछ भी हो, अंदर खाना सेफ़ रहता है।',
                   'Whatever happens outside, the food inside stays safe.'),
                 s('Isi ko electrostatic shielding kehte hain.',
                   'इसी को इलेक्ट्रोस्टैटिक शील्डिंग कहते हैं।',
                   'This is what we call electrostatic shielding.'),
             ],
             'board': [
                 {'at': 0.35, 'type': 'show', 'ids': ['tiffin']},
                 {'at': 1.15, 'type': 'pulse', 'ids': ['flow']},
                 {'at': 1.55, 'type': 'pulse', 'ids': ['riya_h']},
                 {'at': 1.7, 'type': 'status', 'text': 'Metal shell around, safe inside', 'tone': 'green'},
                 {'at': 2.3, 'type': 'write', 'text': KEY_LINE, 'color': 'blue'},
             ]},
        ]},
        # ---------------------------------------------------------------- 2 · the same story as the exam prints it, and the copy
        # the story scene is carried over (the same figure, smaller) and stays pinned; Sir marks the deciding phrases on the card
        # and points at the same thing in the picture; then the copy is written as the result
        {'id': 'exam', 'title': 'The same story in the exam', 'scenes': [
            {'id': 's05', 'title': 'Read the card',
             'say': [
                 s('Ab exam ka question dekho, yahi story hai.',
                   'अब एग्ज़ाम का क्वेश्चन देखो, यही स्टोरी है।',
                   'Now look at the exam question: it is this same story.'),
                 s('Closed car hi closed conducting shell hai, aur safe yaani andar field zero.',
                   'क्लोज़्ड कार ही क्लोज़्ड कंडक्टिंग शेल है, और सेफ़ यानी अंदर फ़ील्ड ज़ीरो।',
                   'The closed car is the closed conducting shell, and safe means the field inside is zero.'),
             ],
             'board': [
                 {'at': 0, 'type': 'fig', 'fig': 'storm', 'size': 's'},
                 {'at': 0.15, 'type': 'question', 'label': 'Practice question', 'sub': '1 mark'},
                 {'at': 0.7, 'type': 'mark', 'target': 'strike', 'style': 'highlight'},
                 {'at': 1.08, 'type': 'mark', 'target': 'car', 'style': 'underline'},
                 {'at': 1.15, 'type': 'pulse', 'ids': ['car']},
                 {'at': 1.3, 'type': 'mark', 'target': 'shell', 'style': 'underline'},
                 {'at': 1.62, 'type': 'mark', 'target': 'safe', 'style': 'highlight'},
                 {'at': 1.7, 'type': 'pulse', 'ids': ['riya_h']},
                 {'at': 1.85, 'type': 'mark', 'target': 'zero', 'style': 'highlight'},
                 {'at': 1.92, 'type': 'pulse', 'ids': ['e0']},
             ]},
            {'id': 's06', 'title': 'Check A, check R',
             'say': [
                 s('Charge outer surface se ground me gaya, to A true.',
                   'चार्ज आउटर सर्फ़ेस से ग्राउंड में गया, तो ए ट्रू।',
                   'The charge went over the outer surface to the ground, so A is true.'),
                 s('Andar field zero hai, yahi shielding hai, to R bhi true.',
                   'अंदर फ़ील्ड ज़ीरो है, यही शील्डिंग है, तो आर भी ट्रू।',
                   'The field inside is zero, this is shielding, so R is true as well.'),
             ],
             'board': [
                 {'at': 0.1, 'type': 'heading', 'text': 'Write what you found'},
                 {'at': 0.3, 'type': 'pulse', 'ids': ['flow']},
                 {'at': 0.45, 'type': 'point', 'head': COPY[0][0], 'text': COPY[0][1]},
                 {'at': 1.15, 'type': 'pulse', 'ids': ['e0']},
                 {'at': 1.4, 'type': 'point', 'head': COPY[1][0], 'text': COPY[1][1]},
             ]},
            {'id': 's07', 'title': 'Does R explain A?',
             'say': [
                 s('Ab batao, kya R hi A ka sahi reason hai?',
                   'अब बताओ, क्या आर ही ए का सही रीज़न है?',
                   'Now tell me: is R the correct reason for A?'),
             ],
             'board': [
                 {'at': 0.35, 'type': 'pulse', 'ids': ['riya_h']},
                 {'at': 'ok:1.15', 'type': 'point', 'head': COPY[2][0], 'text': COPY[2][1]},
                 {'at': 'ok:1.7', 'type': 'write', 'wrap': True, 'color': 'green', 'text': ANSWER, 'mark': '1'},
             ],
             'ask': {'kind': 'mcq', 'device': 'why', 'prompt': 'Both are true. Does R explain A?', 'xp': 10,
                     'options': [
                         {'v': 'A', 't': '(A) R explains A', 'ok': True, 'say': [
                             s('Shabash!', 'शाबाश!', 'Well done!'),
                             s('Riya isi zero field ki wajah se safe hai, to answer option A.',
                               'रिया इसी ज़ीरो फ़ील्ड की वजह से सेफ़ है, तो आंसर ऑप्शन ए।',
                               'Riya is safe because of this very zero field, so the answer is option A.')]},
                         {'v': 'B', 't': '(B) It does not', 'say': [
                             s('Tum shayad rubber tyres ko reason maan rahe ho.',
                               'तुम शायद रबर टायर्स को रीज़न मान रहे हो।',
                               'Perhaps you are taking the rubber tyres as the reason.'),
                             s('Par jo lightning poora aasmaan paar kar aayi, use small tyres nahi rok sakte, phir socho.',
                               'पर जो लाइटनिंग पूरा आसमान पार कर आई, उसे स्मॉल टायर्स नहीं रोक सकते, फिर सोचो।',
                               'But lightning that has crossed the whole sky cannot be stopped by small tyres; think again.')]},
                     ]}},
            {'id': 's08', 'title': 'The storm passes',
             'say': [
                 s('Yaad rakho, car ek bada steel tiffin hai, Riya andar safe hai.',
                   'याद रखो, कार एक बड़ा स्टील टिफ़िन है, रिया अंदर सेफ़ है।',
                   'Remember: the car is one big steel tiffin, and Riya is safe inside.'),
             ],
             'board': [
                 {'at': 0.12, 'type': 'swap', 'hide': ['cloud', 'rain', 'bolt', 'flow', 'lab_charge'], 'show': ['sunny']},
                 {'at': 0.45, 'type': 'pulse', 'ids': ['tiffin']},
                 {'at': 0.55, 'type': 'write', 'text': HOOK_LINE, 'color': 'green'},
             ]},
        ]},
    ],
    'remember': ['A closed metal car is a conducting shell', 'Charge outside, E = 0 inside: shielding', 'In the exam: (A) and its full sentence'],
    'words': [
        ['conducting shell', 'a hollow body of metal, closed on all sides', "the car's metal body around Riya"],
        ['electrostatic shielding', 'a closed metal shell keeps outside charges from making a field inside it', 'why the cabin has no field'],
        ['outer surface', 'the outside face of a conductor, where its extra charge sits', 'the path the lightning takes to the ground'],
    ],
    'end': {'title': 'Car = steel tiffin: option (A)', 'figure': 'recap', 'card': 'Write (A) with its full sentence.',
            'say': [
                s('Closed metal body yaani closed conducting shell, charge bahar, andar field zero.',
                  'क्लोज़्ड मेटल बॉडी यानी क्लोज़्ड कंडक्टिंग शेल, चार्ज बाहर, अंदर फ़ील्ड ज़ीरो।',
                  'A closed metal body is a closed conducting shell: charge outside, zero field inside.'),
                s('Copy me option A ke saath poora sentence likhna.',
                  'कॉपी में ऑप्शन ए के साथ पूरा सेंटेंस लिखना।',
                  'In the copy, write option A along with its full sentence.'),
            ],
            'remember_at': [0.3, 0.7, 1.5]},
}


def main_path(L):
    """Seconds of speech a student hears when every answer is right (the validator's own measure: words of hi / 2.3)."""
    w = lambda say: len(' '.join(x.get('hi', '') for x in say or []).split())
    n = w(L['intro']) + w(L['end']['say'])
    for sec in L['sections']:
        for sc in sec['scenes']:
            a = sc.get('ask') or {}
            n += w(sc.get('say')) + w(a.get('ok_say') or next((o.get('say') for o in a.get('options', []) if o.get('ok')), None))
    return n, n / 2.3


if __name__ == '__main__':
    json.dump(L, open(os.path.join(HERE, 'lesson.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    words, secs = main_path(L)
    asks = [sc['ask']['kind'] for sec in L['sections'] for sc in sec['scenes'] if sc.get('ask')]
    print(f'wrote lesson.json · main path {words} words = {secs:.0f} s of speech · {len(asks)} asks ({", ".join(asks)})')
