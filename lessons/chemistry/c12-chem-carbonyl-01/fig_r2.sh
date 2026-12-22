#!/bin/sh
# Run from the project root (newFlow/physics). Makes fig_r2.svg: acetophenone -> sodium benzoate (covalent -COONa).
# fig_post.py (round 1): crop, names at font 20, conditions at font 17 over a longer arrow.
pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CC(=O)c1ccccc1" "O=C(O[Na])c1ccccc1" --over "NaOH + I2" --label Acetophenone --label "Sodium benzoate" --out lessons/chemistry/c12-chem-carbonyl-01/fig_r2.svg
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_post.py lessons/chemistry/c12-chem-carbonyl-01/fig_r2.svg --over "NaOH + I2" --label "Acetophenone" --label "Sodium benzoate"
# Colour pass: Acetophenone blue (1), sodium benzoate green (3), O crimson, reagents pink.
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_colour.py lessons/chemistry/c12-chem-carbonyl-01/fig_r2.svg m1=1 m2=3
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_gap.py lessons/chemistry/c12-chem-carbonyl-01/fig_r2.svg
