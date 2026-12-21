#!/bin/sh
# The world map for row 5 (Main areas). Run from the project root:  sh lessons/geography/c12-geo-primary-activities-01/fig_areas.sh
# Drawn by pipeline/tools/map.py from Natural Earth data (never by hand); it prints which country every pin fell in.
# Orange pins (colour 2, Tenzin's colour in fig_cases): the areas of nomadic herding in the teachers' row 5, one pin a named area:
#   North Africa          Tamanrasset, central Sahara, Algeria   22.79 N   5.53 E
#   Mongolia              the centre of the country              46.00 N 105.00 E  (Natural Earth's own label point: 46.0 N 104.15 E)
#   Central China         Lanzhou, near the centre of China      36.06 N 103.83 E
#   Tundra of Eurasia     Yamal Peninsula, Russia                70.00 N  70.00 E
#   South-west Africa     Windhoek, Namibia                      22.56 S  17.08 E
#   Madagascar            the centre of the island               20.00 S  47.00 E  (Natural Earth's label point: 18.63 S 46.7 E)
# Crimson countries (colour 4, the cattle's colour in fig_cases): the five countries of commercial livestock rearing in row 5.
# --side (map check): left to itself the tool wrote "South-west Africa" to the upper left of its pin, across the Atlantic to the coast of Brazil.
#   "South-west Africa:below" keeps the name centred under its own pin in Namibia. "Madagascar:right" then keeps "Madagascar" beside its pin
#   (without it the tool sends that name far to the upper left with a leader across Africa). "Uruguay" moves to the left of its ring, with a leader.
#   "Central China" stays under its pin with a leader: to the right it leaves the frame, above it sits on the Mongolia pin, and to the left
#   it pushes "North Africa" out over the Atlantic.
# make_lesson.py reads fig_areas.svg into figures.areas.
set -e
D=lessons/geography/c12-geo-primary-activities-01
python3 pipeline/tools/map.py --bbox -180,-72,180,84 --focus all \
  --pins "North Africa:22.79,5.53:2;Mongolia:46.0,105.0:2;Central China:36.06,103.83:2;Tundra of Eurasia:70.0,70.0:2;South-west Africa:22.56S,17.08E:2;Madagascar:20.0S,47.0E:2" \
  --countries "New Zealand:4,Australia:4,Argentina:4,Uruguay:4,USA:4" --shade --labels --pick none --max-height 240 --text 15 \
  --side "South-west Africa:below;Madagascar:right" --out $D/fig_areas.svg
shot() { node pipeline/tools/render_svg.js "$@" || node pipeline/tools/render_svg.js "$@" || node pipeline/tools/render_svg.js "$@"; }
shot $D/fig_areas.svg $D/fig_areas.png --width 366
