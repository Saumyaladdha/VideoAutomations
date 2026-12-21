#!/usr/bin/env python3
"""Writes lessons/<subject>/<id>/script.md: the whole lesson as a readable script (for reviewers, teachers and managers).
usage: python3 pipeline/steps/step09_review/export_script.py <lesson id or folder>
For every scene: what Sir says (Hinglish, with the English subtitle under it), what appears on the board and when, and the ask with each answer's feedback."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shared'))   # pipeline/shared: common.py, subjects.py
from common import lesson_dir, load, clips, join

def board_line(it):
    t = it.get('type'); at = it.get('at'); g = it.get
    when = f'sentence {at}' if isinstance(at, (int, float)) else {'ans': 'on the right answer', 'end': 'after the scene'}.get(at, 'during the praise ' + str(at)[3:] if isinstance(at, str) and at.startswith('ok:') else str(at))
    rows = [r.get('cells') if isinstance(r, dict) else r for r in g('rows') or []] if t == 'table' else []
    W = {   # one function per board item, so a field of one type never trips another
        'question': lambda: 'question card', 'given': lambda: 'Given: ' + '; '.join(g('given', [])) + ' | Asked: ' + '; '.join(g('asked', [])), 'fig': lambda: f'figure "{g("fig")}"',
        'write': lambda: f'writes "{g("text")}"' + (' (wraps)' if g('wrap') else '') + (f' (indent {g("indent")})' if g('indent') else ''), 'row': lambda: f'row "{g("label")}: {g("text")}"', 'note': lambda: f'note "{g("title")}"',
        'heading': lambda: f'heading "{g("text")}"', 'sheet': lambda: 'exam sheet: ' + ' / '.join(r[0] for r in g('rows', [])), 'stamp': lambda: f'stamp "{g("text")}"',
        'mark': lambda: f'{g("style")} "{g("target")}" in the question', 'show': lambda: 'figure shows ' + ', '.join(g('ids', [])), 'hide': lambda: 'figure hides ' + ', '.join(g('ids', [])),
        'swap': lambda: f'figure swaps {g("hide")} → {g("show")}', 'pulse': lambda: 'pulses ' + ', '.join(g('ids', [])), 'status': lambda: f'status line "{g("text")}"',
        'strike': lambda: f'strikes out "{g("ref")}"', 'tick': lambda: f'ticks "{g("ref")}"', 'sheetrow': lambda: f'writes exam row {g("n")}',
        'copy': lambda: f'{g("who") or "a student"}’s answer: ' + ' / '.join(g('lines', [])),
        'students': lambda: 'two answers: ' + ' | '.join(f'{x.get("name")}: ' + ' / '.join(x.get('lines', [])) for x in g('students', [])),
        'slots': lambda: f'an empty exam sheet with {g("n")} rows', 'circuit': lambda: f'a live circuit: {g("V")} V, resistors {g("R")}', 'prism': lambda: f'a live prism: A = {g("A")}°, n = {g("n")}, ray at i = {g("i")}°',
        'point': lambda: f'point {g("n") or ""} **{g("head")}**' + (f' · quote “{g("quote")}”' if g('quote') else '') + (f' · {g("text")}' if g('text') else ''),
        'reveal': lambda: f'writes into "{g("ref")}": ' + ', '.join(str(x) for x in (g('rows') or g('parts') or [])),
        'table': lambda: f'table "{g("id") or g("title") or ""}"' + (' (rows wait for reveal)' if g('hold') else '') + (f': {g("title")}' if g('title') else '') + '\n' + '\n'.join(
            ['    | ' + ' | '.join(str(c) for c in (g('cols') or [])) + ' |'] * bool(g('cols')) + [f'    | {i}: ' + ' | '.join(str(c) for c in r) + ' |' for i, r in enumerate(rows)]),
        'journal': lambda: f'journal "{g("id") or ""}"' + (' (entries wait for reveal)' if g('hold') else '') + '\n' + '\n'.join(
            f'    entry {i} · {e.get("date", "")}: ' + ' ; '.join((x.get('t', '') + (f' Dr. {x["dr"]}' if x.get('dr') is not None else f' Cr. {x.get("cr")}')) for x in e.get('lines', [])) + f' ({e.get("narration", "")})' for i, e in enumerate(g('entries', []))),
        'account': lambda: f'account "{g("id") or ""}": {g("title")} {g("period") or ""}' + (' (pieces wait for reveal)' if g('hold') else '') + '\n' + '\n'.join(
            [f'    dr{i}: {x[0]} … {x[1]}' for i, x in enumerate(g('dr', []))] + [f'    cr{i}: {x[0]} … {x[1]}' for i, x in enumerate(g('cr', []))] + [f'    total: {g("total")}']),
    }
    try: what = W[t]() if t in W else None
    except Exception: what = None
    if what is None: what = str(t) + ' ' + json.dumps({k: v for k, v in it.items() if k not in ('type', 'at', '_k')}, ensure_ascii=False)[:400]
    if g('mark') and t != 'mark': what += f'  **[{g("mark")}]**'
    return f'- *{when}* — {what}'

def qtext(q):
    """The question card as text: source, text, table, parts, options."""
    un = lambda t: re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', str(t or '')); out = []
    if q.get('source'): out += [f'> **{un(q["source"].get("title"))}**', '> ' + un(q['source'].get('text')).replace('\n', '\n> '), f'> _{q["source"].get("from", "")}_', '']
    if q.get('text'): out += [un(q['text']), '']
    if q.get('table'): out += ['| ' + ' | '.join(map(un, q['table'].get('cols') or [])) + ' |'] + ['| ' + ' | '.join(map(un, r)) + ' |' for r in q['table'].get('rows') or []] + ['']
    out += [un(p) for p in q.get('parts') or []]
    for x in q.get('subs') or []: out += [un(x.get('text'))] + ['   ' + un(o) for o in x.get('options') or []]
    out += [un(o) for o in q.get('options') or []]
    return '\n'.join(out)

def say_block(say, indent=''):
    return ''.join(f'{indent}> **{s.get("hi")}**  \n{indent}> _{s.get("en")}_\n' for s in say or [])

def main():
    d = lesson_dir(sys.argv[1]); L = load(os.path.join(d, 'lesson.json')); dur = load(os.path.join(d, 'dur.json'), {})
    src = L.get('source') or {}
    md = [f'# {L.get("title")}', '', f'Class {L.get("class")} · {L.get("chapter")} · {L.get("marks")} marks · {src.get("label") or " ".join(str(src.get(k)) for k in ("board", "year", "paper", "qno") if src.get(k))}', '',
          f'Subject: {L.get("subject")} · pattern: {L.get("pattern")} · format: {L.get("format") or "numerical"}', '',
          '## Question', '', qtext(L.get('question') or {}), '', f'**Hook on the question screen:** {(L.get("hook") or {}).get("text", "")}', '',
          '## Intro (question screen)', '', say_block(L.get('intro'))]
    total = sum(dur.values()) if dur else 0
    for i, sec in enumerate(L.get('sections', []), 1):
        md += [f'## {i}. {sec.get("title")}', '']
        for sc in sec.get('scenes', []):
            md += [f'### {sc["id"]} · {sc.get("title", "")}' + (f'  ({dur[sc["id"]]:.0f} s)' if sc['id'] in dur else ''), '', say_block(sc.get('say'))]
            if sc.get('board'): md += ['**Board**', ''] + [board_line(it) for it in sc['board']] + ['']
            a = sc.get('ask')
            if a:
                md += [f'**Ask ({a.get("kind")}):** {a.get("prompt")}', '']
                if a.get('kind') == 'slider':
                    md += ['States: ' + ' → '.join(s.get('label', '') + (' **(goal)**' if s.get('goal') else '') for s in a.get('states', [])), '']
                    if a.get('ok_say'): md += ['- **On reaching the goal:**', say_block(a['ok_say'], '  ')]
                if a.get('bet'): md += ['_The student also says how sure they are (Sure ×2 · Think so ×1 · Guessing ×½ XP)._', '']
                if a.get('kind') == 'examine':
                    md += [f'- line {i + 1}: {"✓ right" if l.get("ok") else "✗ wrong"}' + ('' if not l.get('say') else '\n' + say_block(l['say'], '  ')) for i, l in enumerate(a.get('lines', []))]
                if a.get('kind') == 'order':
                    md += [f'{i + 1}. **{l.get("t")}**' + ('' if not l.get('say') else '\n' + say_block(l['say'], '   ')) for i, l in enumerate(a.get('lines', []))]
                if a.get('kind') == 'sort':
                    bins = a.get('bins') or ['Given', 'To find']; md += [f'- **{c.get("t")}** → {bins[c.get("bin", 0)]}' + ('' if not c.get('say') else '\n' + say_block(c['say'], '  ')) for c in a.get('cards', [])]
                if a.get('kind') == 'estimate':
                    md += [f'Number line {a.get("min")}–{a.get("max")} {a.get("unit", "")}, answer **{a.get("answer")}** (close = within {a.get("close")})', '']
                    if a.get('far_say'): md += ['- **If the guess was far off:**', say_block(a['far_say'], '  ')]
                if a.get('kind') in ('circuit', 'aim'): md += [f'Goal: {a.get("goal")}', '']
                if a.get('kind') == 'lightning': md += [f'- {"True" if c.get("true") else "False"}: {c.get("t")}' for c in a.get('cards', [])]
                if a.get('kind') != 'slider' and a.get('ok_say'): md += ['- **When done:**', say_block(a['ok_say'], '  ')]
                if a.get('sure_say'): md += ['- **Sure, but wrong:**', say_block(a['sure_say'], '  ')]
                for o in a.get('options', []):
                    md += [f'- {"✅" if o.get("ok") else "❌"} **{o.get("t")}**', say_block(o.get('say'), '  ')]
                if a.get('hint'): md += ['- **Hint (if idle):**', say_block(a['hint'], '  ')]
                md.append('')
    md += ['## End', '', say_block((L.get('end') or {}).get('say')), '**Remember:** ' + ' · '.join(L.get('remember', [])), '']
    if L.get('words'): md += ['## Word cards', ''] + [f'- **{w[0]}** — {w[1]} _{w[2]}_' for w in L['words']] + ['']
    if total: md += [f'_Total voice: {total / 60:.1f} minutes in {len(dur)} clips._', '']
    open(os.path.join(d, 'script.md'), 'w', encoding='utf8').write('\n'.join(md))
    print('wrote', os.path.join(d, 'script.md'))

if __name__ == '__main__': main()
