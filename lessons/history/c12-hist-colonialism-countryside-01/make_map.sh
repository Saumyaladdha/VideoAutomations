#!/bin/sh
# The map of this lesson: the Bombay Deccan, where the deed comes from (scene s05b). Run from the project root:
#   sh lessons/history/c12-hist-colonialism-countryside-01/make_map.sh   then   python3 lessons/history/c12-hist-colonialism-countryside-01/make_lesson.py
# Places and names as NCERT gives them (Themes in Indian History Part III, "A Revolt in the Countryside: The Bombay Deccan"):
# the movement began at Supa, a large village in Poona district (12 May 1875); from Poona the revolt spread to Ahmednagar.
# Latitude and longitude: OpenStreetMap (Nominatim search, 2026-12-18): Mumbai 19.05 N 72.87 E · Pune 18.52 N 73.86 E ·
# Supe, Baramati taluka, Pune district 18.34 N 74.38 E · Ahmednagar (Ahilyanagar) 19.09 N 74.75 E.
# Colours: Bombay blue (the anchor on the coast), Supa crimson (where it began), Poona and Ahmednagar orange (the two districts).
set -e
D=lessons/history/c12-hist-colonialism-countryside-01
# A wide, short crop with large names (--text 20): a 360 x 640 phone scales a pinned figure by its height, so a shorter map shows larger.
python3 pipeline/tools/map.py --bbox 69.6,17.0,77.6,21.8 --focus India \
  --pins "Bombay:19.05,72.87:1;Poona:18.52,73.86:2;Supa:18.34,74.38:4;Ahmednagar:19.09,74.75:2" \
  --labels --pick none --max-height 210 --text 20 --out $D/fig_map.svg
