#!/bin/sh
# The world map for row 5 (Main areas). Run from the project root:  sh lessons/geography/c12-geo-primary-activities-01/fig_areas.sh
# Drawn by pipeline/tools/map.py from Natural Earth data (never by hand); it prints which country every pin fell in. India keeps its official boundary.
# Rules version 2 (21 December 2026): the map is now the ask. Sir names the first two regions of nomadic herding; the student taps the third.
# Orange pins with names (colour 2), the regions Sir names from the teachers' row 5:
#   North Africa          Tamanrasset, central Sahara, Algeria   22.79 N   5.53 E
#   Mongolia              the centre of the country              46.00 N 105.00 E
#   Central China         Lanzhou, near the centre of China      36.06 N 103.83 E
#   Tundra of Eurasia     Yamal Peninsula, Russia                70.00 N  70.00 E
#   Madagascar            the centre of the island               20.00 S  47.00 E   (shown after the answer)
# Orange pins A, B, C: the three choices of the pick ask ("the third area of nomadic herding"), all in the southern hemisphere:
#   A  Windhoek, Namibia = South-west Africa (the answer)        22.56 S  17.08 E
#   B  north-west Argentina (a ranching country)                 30.00 S  66.00 W
#   C  Western Australia (a ranching country)                    25.00 S 122.00 E
#   B and C are hidden after the answer, when Argentina and Australia are shaded as ranching countries.
# Crimson countries (colour 4): the five countries of commercial livestock rearing in row 5.
# Nothing covers anything (checked on the 366 px picture):
#   --bbox starts at 129 W, so one unit is wider and "Central China" fits to the right of its pin, over the sea. On the whole-world frame
#   the tool had to put that name left of or under its pin, across northern or eastern India. Alaska and Hawaii are outside this frame.
#   "Mongolia:above" keeps that name off the Central China pin, and "Tundra of Eurasia:left" keeps that name 6 px clear of "Mongolia". "B:left" keeps the letter away from the ring around Uruguay, and with B in
#   north-west Argentina the tool writes "Argentina" above the country, well clear of the ring (it touched the ring before).
# make_lesson.py reads fig_areas.svg into figures.areas.
set -e
D=lessons/geography/c12-geo-primary-activities-01
python3 pipeline/tools/map.py --bbox -129,-72,180,80 --focus all \
  --pins "A:22.56S,17.08E:2;B:30.0S,66.0W:2;C:25.0S,122.0E:2;North Africa:22.79,5.53:2;Mongolia:46.0,105.0:2;Central China:36.06,103.83:2;Tundra of Eurasia:70.0,70.0:2;Madagascar:20.0S,47.0E:2" \
  --countries "New Zealand:4,Australia:4,Argentina:4,Uruguay:4,USA:4" --shade --labels --pick "A,B,C" --max-height 240 --text 15 \
  --side "Madagascar:right;Mongolia:above;Central China:right;B:left;Tundra of Eurasia:left" --out $D/fig_areas.svg
# Final check (21 December 2026): two red specks of the USA were left on the last map: the Alaska panhandle, cut by the frame (the frame now
# starts at 129 W, east of it), and the western Aleutians, which lie east of 172 E and so fall beside Kamchatka. The step below drops the
# pieces of the USA shading that lie in the right half of the map (x over 200 units). Only the red shading of those islets goes; the land
# outline of the map is untouched, and nothing else in the file is changed.
python3 - $D/fig_areas.svg <<'PY'
import re, sys
p = sys.argv[1]; s = open(p).read()
m = re.search(r'<g data-p="c_usa"[^>]*>.*?</g>', s, re.S); assert m, 'no c_usa part'
def keep(d):
    subs = re.findall(r'M[^M]*', d); kept = [x for x in subs if float(re.match(r'M\s*(-?[\d.]+)', x).group(1)) <= 200]
    assert kept, 'the whole of the USA would go'
    return ''.join(kept), len(subs) - len(kept)
dropped = 0
def fix(mm):
    global dropped
    d, n = keep(mm.group(2)); dropped += n
    return mm.group(1) + d + mm.group(3)
g = re.sub(r'(<path[^>]* d=")([^"]*)(")', fix, m.group(0))
open(p, 'w').write(s[:m.start()] + g + s[m.end():])
print('USA shading: dropped', dropped, 'pieces east of the date-line side (western Aleutians)')
PY
shot() { node pipeline/tools/render_svg.js "$@" || node pipeline/tools/render_svg.js "$@" || node pipeline/tools/render_svg.js "$@"; }
shot $D/fig_areas.svg $D/fig_areas.png --width 366
