#!/usr/bin/env python3
"""Joins the agents' markings (marked/*.jsonl) to the parsed questions -> out/data/<subject>-chNN.json (one per chapter, for the page),
out/<subject>.json (one per subject, the full list) and out/summary.json (counts for the overview).
usage: python3 tools/merge.py"""
import json, os, glob, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT, 'out', 'data'), exist_ok=True)
marks = {}
for f in glob.glob(os.path.join(ROOT, 'marked', '*.jsonl')):
    for ln in open(f, encoding='utf8'):
        if ln.strip():
            try: r = json.loads(ln); marks[r['id']] = r
            except Exception: pass
final = {}
for f in glob.glob(os.path.join(ROOT, 'final', '*.jsonl')):
    for ln in open(f, encoding='utf8'):
        if ln.strip():
            try: r = json.loads(ln); final[r['id']] = r
            except Exception: pass
# the first reader's "partly" is settled by the second look: every question ends as yes or no ("pending" until its second look is in)
for i, m in marks.items():
    m['first'] = m['cbq']
    f = final.get(i)
    if f and f.get('cbq') in ('yes', 'no'): m['cbq'] = f['cbq']; m['why'] = f['why']
    elif m['cbq'] == 'partly': m['cbq'] = 'pending'
idx = json.load(open(os.path.join(ROOT, 'index.json'))); summary = {'subjects': []}; bysub = collections.OrderedDict()
C = collections.Counter
for it in idx:
    d = json.load(open(os.path.join(ROOT, 'parsed', f"{it['slug']}-ch{it['ch']:02d}.json"), encoding='utf8')); qs = []
    for q in d['questions']:
        m = marks.get(q['id'])
        rec = {'id': q['id'], 'n': q['n'], 'page': q['page'], 'section': q['section_name'], 'marks': q['marks'], 'year': q['year'], 'set': q['set'], 'also': q['also'],
               'question': q['question'], 'solution': q['solution']}
        if m: rec.update({k: m[k] for k in ('cbq', 'why', 'form', 'nature', 'nature2', 'skill', 'context', 'topic', 'first')})
        qs.append(rec)
    done = [q for q in qs if 'cbq' in q]
    ch = {'subject': it['subject'], 'slug': it['slug'], 'ch': it['ch'], 'chapter': it['chapter'], 'source': d['source'], 'total': len(qs), 'marked': len(done),
          'cbq': dict(C(q['cbq'] for q in done)), 'nature': dict(C(q['nature'] for q in done)), 'nature_yes': dict(C(q['nature'] for q in done if q['cbq'] == 'yes')),
          'form': dict(C(q['form'] for q in done)), 'form_yes': dict(C(q['form'] for q in done if q['cbq'] == 'yes')), 'skill': dict(C(q['skill'] for q in done)),
          'context_yes': dict(C(q['context'] for q in done if q['cbq'] == 'yes')), 'marks_yes': dict(C(str(q['marks']) for q in done if q['cbq'] == 'yes')), 'marks_all': dict(C(str(q['marks']) for q in done))}
    bysub.setdefault(it['slug'], {'subject': it['subject'], 'slug': it['slug'], 'chapters': [], 'all': [], 'page': []})
    bysub[it['slug']]['page'].append({**{k: ch[k] for k in ('subject', 'slug', 'ch', 'chapter', 'source', 'total', 'marked')}, 'questions': qs}); bysub[it['slug']]['chapters'].append(ch); bysub[it['slug']]['all'] += [dict(q, ch=it['ch'], chapter=it['chapter']) for q in qs]
for slug, s in bysub.items():
    # one data file per subject for the page (the page reads it when a chapter of that subject is opened)
    json.dump({'subject': s['subject'], 'slug': slug, 'chapters': s['page']}, open(os.path.join(ROOT, 'out', 'data', slug + '.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'subject': s['subject'], 'questions': s['all']}, open(os.path.join(ROOT, 'out', slug + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    cbqonly = [q for q in s['all'] if q.get('cbq') == 'yes']
    json.dump({'subject': s['subject'], 'what': 'questions marked competency-based (cbq = yes)', 'count': len(cbqonly), 'questions': cbqonly}, open(os.path.join(ROOT, 'out', slug + '-cbq.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    tot = lambda key: dict(sum((C(c[key]) for c in s['chapters']), C()))
    summary['subjects'].append({'subject': s['subject'], 'slug': slug, 'total': sum(c['total'] for c in s['chapters']), 'marked': sum(c['marked'] for c in s['chapters']),
                                'cbq': tot('cbq'), 'nature': tot('nature'), 'nature_yes': tot('nature_yes'), 'form': tot('form'), 'form_yes': tot('form_yes'), 'skill': tot('skill'),
                                'context_yes': tot('context_yes'), 'marks_yes': tot('marks_yes'), 'marks_all': tot('marks_all'), 'chapters': s['chapters']})
json.dump(summary, open(os.path.join(ROOT, 'out', 'summary.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
for s in summary['subjects']:
    c = s['cbq']; print(f"{s['subject']:18} total {s['total']:5}  marked {s['marked']:5}  CBQ {c.get('yes', 0):5}  not {c.get('no', 0):5}  pending {c.get('pending', 0):5}")
