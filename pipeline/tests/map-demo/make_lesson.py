#!/usr/bin/env python3
"""Writes the small silent test lesson of the map demo (lesson.json) from the two figures made by make.sh:
the pins appear one by one on the map of India, then the student taps a place on the map marked A to E.

usage: python3 pipeline/tests/map-demo/make_lesson.py      then build and test it like any lesson:
       python3 pipeline/steps/step07_build/build.py pipeline/tests/map-demo
       node pipeline/steps/step08_test/test.js pipeline/tests/map-demo --wrong --size 360x640"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
fig = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read().strip()
S = lambda hi, en: {'hi': hi, 'dev': hi, 'en': en}
show = lambda at, *ids: {'type': 'show', 'ids': list(ids), 'at': at}

lesson = {
    'id': 'map-demo', 'class': 12, 'subject': 'History', 'chapter': 'Bricks, Beads and Bones', 'topic': 'Harappan sites on the map',
    'title': 'Harappan sites: mark them on the map', 'marks': 3, 'pattern': 'standard-diagram', 'format': 'diagram',
    'source': {'label': 'Practice question'},
    'style': {'hook': 'trap', 'opening': 'draw-first', 'skeleton': 'exam-copy', 'exam': 'copy-on-board', 'ending': 'exam-tip'},
    'question': {'text': 'On the outline map of India, mark and name three mature Harappan sites.'},
    'hook': {'title': 'Class 12 · Bricks, Beads and Bones · 3 marks', 'text': 'Two of the biggest Harappan cities are not in India today.'},
    'intro': [S('Map question hai, Harappan sites mark karni hain.', 'A map question: we mark the Harappan sites.'),
              S('Pehle river dekho, phir cities.', 'First the river, then the cities.')],
    'figures': {'harappa': fig('fig_harappa.svg'), 'letters': fig('fig_harappa_letters.svg')},
    'sections': [
        {'id': 'mark', 'title': 'Mark the sites', 'scenes': [
            {'id': 's01', 'title': 'The Indus', 'say': [S('Ye India ka outline map hai, aur ye Indus river.', 'This is the outline map of India, and this is the river Indus.'),
                                                       S('Indus ke paas Harappa, aur neeche Mohenjodaro.', 'Near the Indus is Harappa, and lower down, Mohenjodaro.'),
                                                       S('Dono aaj Pakistan me hain.', 'Both are in Pakistan today.')],
             'board': [{'type': 'fig', 'fig': 'harappa', 'size': 'l', 'mark': '3', 'at': 0}, show(0.5, 'riv_indus'), show(0.75, 'lab_riv_indus'),
                       show(1.2, 'pin_harappa'), show(1.35, 'lab_harappa'), show(1.6, 'pin_mohenjodaro'), show(1.75, 'lab_mohenjodaro'),
                       {'type': 'status', 'text': 'Harappa, Mohenjodaro: Pakistan today', 'tone': 'blue', 'at': 2.5}]},
            {'id': 's02', 'title': 'Sites in India', 'say': [S('Rajasthan me Kalibangan.', 'In Rajasthan, Kalibangan.'),
                                                             S('Gujarat me do sites, Kutch me Dholavira, aur Lothal.', 'Two sites in Gujarat: Dholavira in Kutch, and Lothal.')],
             'board': [show(0.3, 'pin_kalibangan'), show(0.5, 'lab_kalibangan'), show(1.3, 'pin_dholavira'), show(1.45, 'lab_dholavira'),
                       show(1.7, 'pin_lothal'), show(1.85, 'lab_lothal'), {'type': 'pulse', 'ids': ['pin_dholavira', 'pin_lothal'], 'at': 1.95}]}]},
        {'id': 'find', 'title': 'Find it on the map', 'scenes': [
            {'id': 's03', 'title': 'Which one is Lothal?', 'say': [S('Ab wahi map, par naam nahi, sirf letters.', 'Now the same map, but with letters, not names.'),
                                                                 S('Lothal dockyard ke liye famous hai, Gulf of Khambhat ke paas.', 'Lothal is famous for its dockyard, near the Gulf of Khambhat.'),
                                                                 S('Batao, Lothal kaun sa hai?', 'Tell me, which one is Lothal?')],
             'board': [{'type': 'fig', 'fig': 'letters', 'size': 'l', 'at': 0}, show(0.3, 'riv_indus'),
                       show(0.5, 'pin_harappa', 'lab_harappa', 'pin_mohenjodaro', 'lab_mohenjodaro', 'pin_lothal', 'lab_lothal', 'pin_kalibangan', 'lab_kalibangan', 'pin_dholavira', 'lab_dholavira'),
                       show('ok:0.6', 'name_lothal'), {'type': 'write', 'text': 'C = Lothal (Gujarat): the dockyard', 'color': 'green', 'at': 'ok:1.2'}],
             'ask': {'kind': 'pick', 'device': 'where-on-figure', 'prompt': 'Tap Lothal on the map', 'xp': 10,
                     'options': [{'v': 'dholavira', 't': 'E', 'say': [S('Ye Kutch ke andar hai, ye Dholavira hai.', 'This one is inside Kutch: it is Dholavira.'), S('Gulf of Khambhat dhoondo, phir socho.', 'Look for the Gulf of Khambhat; think again.')]},
                                 {'v': 'mohenjodaro', 't': 'B', 'say': [S('Ye Indus ke kinare hai, Sindh me.', 'This one is on the bank of the Indus, in Sindh.'), S('Dockyard samundar ke paas hoga, phir socho.', 'A dockyard will be near the sea; think again.')]},
                                 {'v': 'harappa', 't': 'A', 'say': [S('Ye Punjab me hai, samundar se bahut door.', 'This one is in Punjab, far from the sea.'), S('Dockyard samundar ke paas hoga, phir socho.', 'A dockyard will be near the sea; think again.')]},
                                 {'v': 'lothal', 't': 'C', 'ok': True, 'say': [S('Bilkul sahi!', 'Exactly right!'), S('Lothal Gujarat me hai, Gulf of Khambhat ke sire par, isliye wahan dockyard tha.', 'Lothal is in Gujarat, at the head of the Gulf of Khambhat, which is why it had a dockyard.')]}],
                     'hint': [S('Gujarat ka coast dekho, Kutch ke bahar.', 'Look at the coast of Gujarat, outside Kutch.')]}}]}],
    'remember': ['Harappa, Mohenjodaro: Pakistan', 'Kalibangan: Rajasthan', 'Dholavira, Lothal: Gujarat'],
    'words': [['dockyard', 'a place where ships are loaded and repaired', 'Lothal had one']],
    'end': {'title': 'Harappan sites on the map', 'card': 'Mark the dot, then write the name', 'say': [S('Dot lagao, phir naam likho.', 'Put the dot, then write the name.')]},
}
with open(os.path.join(HERE, 'lesson.json'), 'w', encoding='utf-8') as fh: json.dump(lesson, fh, ensure_ascii=False, indent=1)
print('wrote', os.path.join(HERE, 'lesson.json'))
