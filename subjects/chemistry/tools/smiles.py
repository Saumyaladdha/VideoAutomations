#!/usr/bin/env python3
"""Chemistry: draw organic structures from SMILES as a board figure (an <svg> for lesson.json "figures").

usage (run with the tools environment):
  pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CCO"                                   one structure
  pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "c1ccccc1O" --label Phenol              with its name under it
  pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CCO" "C=C" --over "conc. H2SO4" --under "443 K" --label Ethanol --label Ethene
        a reaction row: structures joined by arrows; --over / --under are written on the arrow (give them once per arrow, in order)
  add --out file.svg to write a file instead of printing; --check "CCO" prints the formula and molar mass so the structure can be verified.

Each structure is a group with data-p="m1", "m2", …, each arrow data-p="a1", …, each name data-p="n1", …: the lesson can show them one by one
("show" items). Bonds are drawn in the board's ink; hetero-atoms keep the usual colours. Needs RDKit: pipeline/.venv (see pipeline/tools/README.md)."""
import re, sys
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D

INK = '#1B2A4E'

def draw(smiles, size=150):
    m = Chem.MolFromSmiles(smiles)
    if m is None: sys.exit(f'not a valid SMILES: {smiles}')
    n = m.GetNumHeavyAtoms(); w = h = max(90, min(230, 60 + 17 * n)) if size is None else size
    d = rdMolDraw2D.MolDraw2DSVG(w, h); o = d.drawOptions(); o.clearBackground = False; o.bondLineWidth = 2; o.padding = 0.12; o.fixedBondLength = 24; o.minFontSize = 20; o.maxFontSize = 26   # atom labels readable at phone width (a 600-wide row shrinks to about 340 px)
    rdMolDraw2D.PrepareAndDrawMolecule(d, m); d.FinishDrawing(); s = d.GetDrawingText()
    body = re.sub(r'^.*?<svg[^>]*>', '', s, flags=re.S).replace('</svg>', '')
    body = re.sub(r'<rect[^>]*/>', '', body).replace('#000000', INK).replace("xml:space='preserve'", '')
    return body.strip(), w, h, m

def main():
    a = sys.argv[1:]; pos, labels, over, under, out, check = [], [], [], [], None, False; i = 0
    while i < len(a):
        if a[i] == '--label': labels.append(a[i + 1]); i += 2
        elif a[i] == '--over': over.append(a[i + 1]); i += 2
        elif a[i] == '--under': under.append(a[i + 1]); i += 2
        elif a[i] == '--out': out = a[i + 1]; i += 2
        elif a[i] == '--check': check = True; i += 1
        else: pos.append(a[i]); i += 1
    if not pos: sys.exit(__doc__)
    if check:
        for s in pos:
            m = Chem.MolFromSmiles(s); print(s, '→', rdMolDescriptors.CalcMolFormula(m), f'· M = {Descriptors.MolWt(m):.2f} g/mol' if m else 'INVALID')
        return
    parts, x, H = [], 6, 0; mols = [draw(s, None) for s in pos]; H = max(h for _, _, h, _ in mols); esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
    sub = lambda t: re.sub(r'(?<=[A-Za-z)])(\d+)', r'<tspan dy="4" font-size="12">\1</tspan><tspan dy="-4"></tspan>', esc(t))
    for k, (body, w, h, m) in enumerate(mols):
        if k:
            ax = x + 6; aw = 78; mid = H / 2
            parts.append(f'<g data-p="a{k}"><path d="M{ax} {mid}H{ax + aw - 8}" stroke="{INK}" stroke-width="2" fill="none"/><path d="M{ax + aw} {mid}l-10 -5v10z" fill="{INK}"/>'
                         + (f'<text x="{ax + aw / 2}" y="{mid - 7}" text-anchor="middle" font-size="16" fill="#D7332F" font-family="Outfit,sans-serif">{sub(over[k - 1])}</text>' if k - 1 < len(over) and over[k - 1] else '')
                         + (f'<text x="{ax + aw / 2}" y="{mid + 21}" text-anchor="middle" font-size="16" fill="#D7332F" font-family="Outfit,sans-serif">{sub(under[k - 1])}</text>' if k - 1 < len(under) and under[k - 1] else '') + '</g>')
            x = ax + aw + 6
        parts.append(f'<g data-p="m{k + 1}" transform="translate({x} {(H - h) / 2:.1f})">{body}</g>')
        if k < len(labels) and labels[k]: parts.append(f'<text data-p="n{k + 1}" x="{x + w / 2:.1f}" y="{H + 20}" text-anchor="middle" font-size="18" fill="{INK}" font-family="Outfit,sans-serif">{esc(labels[k])}</text>')
        x += w
    W, Ht = x + 6, H + (28 if labels else 4)
    svg = f'<svg viewBox="0 0 {W} {Ht:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(" to ".join(labels) or "Structure")}">' + ''.join(parts) + '</svg>'
    if out: open(out, 'w', encoding='utf8').write(svg); print(f'wrote {out} · {W} × {Ht:.0f} · parts: ' + ', '.join(re.findall(r'data-p="(\w+)"', svg)))
    else: print(svg)

if __name__ == '__main__': main()
