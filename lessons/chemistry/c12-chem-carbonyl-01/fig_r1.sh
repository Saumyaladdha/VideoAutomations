#!/bin/sh
# Run from the project root (newFlow/physics). Makes fig_r1.svg: acetophenone -> its 2,4-dinitrophenylhydrazone.
# fig_post.py (round 1): crop, names at font 20 (product name on two lines), 2,4-DNP and H+ over a longer arrow.
pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CC(=O)c1ccccc1" "CC(=NNc1ccc(cc1[N+](=O)[O-])[N+](=O)[O-])c1ccccc1" --over "2,4-DNP" --label Acetophenone --label "Acetophenone 2,4-dinitrophenylhydrazone" --out lessons/chemistry/c12-chem-carbonyl-01/fig_r1.svg
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_post.py lessons/chemistry/c12-chem-carbonyl-01/fig_r1.svg --over "2,4-DNP" --over "H^{+}" --label "Acetophenone" --label "Acetophenone|2,4-dinitrophenylhydrazone"
# Colour pass: Acetophenone blue (1), the hydrazone purple (5), O crimson, N teal, reagents pink.
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_colour.py lessons/chemistry/c12-chem-carbonyl-01/fig_r1.svg m1=1 m2=5
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_gap.py lessons/chemistry/c12-chem-carbonyl-01/fig_r1.svg
