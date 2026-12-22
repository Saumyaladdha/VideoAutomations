#!/bin/sh
# Run from the project root (newFlow/physics). Makes fig_r3.svg: acetophenone -> benzoic acid (skeleton, no by-products).
# fig_post.py (round 1): crop, names at font 20, KMnO4 over and "drastic / oxidation" under the arrow at font 17.
pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CC(=O)c1ccccc1" "OC(=O)c1ccccc1" --over "KMnO4" --under "drastic oxidation" --label Acetophenone --label "Benzoic acid" --out lessons/chemistry/c12-chem-carbonyl-01/fig_r3.svg
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_post.py lessons/chemistry/c12-chem-carbonyl-01/fig_r3.svg --over "KMnO4" --under "drastic" --under "oxidation" --label "Acetophenone" --label "Benzoic acid"
# Colour pass: Acetophenone blue (1), benzoic acid orange (2), O crimson, reagents pink.
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_colour.py lessons/chemistry/c12-chem-carbonyl-01/fig_r3.svg m1=1 m2=2
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_cut.py lessons/chemistry/c12-chem-carbonyl-01/fig_r3.svg   # visual review v1 fix 3: break mark on the C(=O)-CH3 bond
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_gap.py lessons/chemistry/c12-chem-carbonyl-01/fig_r3.svg
