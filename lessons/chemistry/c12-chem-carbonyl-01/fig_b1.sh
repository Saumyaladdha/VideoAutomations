#!/bin/sh
# Run from the project root (newFlow/physics). Makes fig_b1.svg (visual rework): acetophenone -> the CI3 ketone,
# the before/after for "all three H of the CH3 are replaced by iodine" (drawn in the copy of scene s04, before the B ask).
# Iodoform itself is not drawn, so the B ask is not given away.
# Visual review v1 fix 4: no names under the structures (the A line above already names acetophenone) and "3 H → 3 I"
# under the arrow, so b1 is short (viewBox height <= 120) and stays visible above the B ask card at 360x640.
pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CC(=O)c1ccccc1" "IC(I)(I)C(=O)c1ccccc1" --over "I2, NaOH" --label Acetophenone --label "CI3 ketone" --out lessons/chemistry/c12-chem-carbonyl-01/fig_b1.svg
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_post.py lessons/chemistry/c12-chem-carbonyl-01/fig_b1.svg --over "I2, NaOH" --under "3 H → 3 I"
# Colour: acetophenone blue (1) as in r1 to r3; the iodinated ketone gold (7); O crimson; reagents pink.
python3 lessons/chemistry/c12-chem-carbonyl-01/fig_colour.py lessons/chemistry/c12-chem-carbonyl-01/fig_b1.svg m1=1 m2=7
