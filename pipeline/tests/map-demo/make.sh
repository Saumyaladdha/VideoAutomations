#!/bin/sh
# The map demo: the five Harappan sites, three ways. Run from the project root:  sh pipeline/tests/map-demo/make.sh
# map.py prints where every pin fell (which country) and checks India's boundary; it exits non-zero if a check fails.
set -e
D=pipeline/tests/map-demo
SITES="Harappa:30.63,72.87;Mohenjodaro:27.33,68.14;Lothal:22.52,72.25;Kalibangan:29.47,74.13;Dholavira:23.89,70.21"

# 1. the whole of India with its neighbours, the names beside the pins, the Indus (pin it with "size": "l")
python3 pipeline/tools/map.py india --pins "$SITES" --labels --rivers Indus --out $D/fig_harappa.svg
# 2. the same places closer: any region with --bbox west,south,east,north; --focus keeps India in the land colour
python3 pipeline/tools/map.py --bbox 64.5,20.5,80,36.5 --focus India --pins "$SITES" --labels --rivers Indus --max-height 300 --out $D/fig_harappa_zoom.svg
# 3. for "identify the place marked A": letters instead of names; a pick ask takes 2 to 4 options, so --pick names the four pins that can be tapped
#    (options harappa, mohenjodaro, lothal, dholavira).
#    With --labels as well, the names are extra parts (name_lothal, …) to show after the answer
python3 pipeline/tools/map.py india --pins "$SITES" --letters --labels --rivers Indus --pick "Harappa,Mohenjodaro,Lothal,Dholavira" --out $D/fig_harappa_letters.svg

# look at them (render_svg.js waits for the web fonts and sometimes times out: it is tried up to three times)
shot() { node pipeline/tools/render_svg.js "$@" || node pipeline/tools/render_svg.js "$@" || node pipeline/tools/render_svg.js "$@"; }
for f in fig_harappa fig_harappa_zoom fig_harappa_letters; do shot $D/$f.svg $D/$f.png --width 360; done
shot $D/fig_harappa.svg $D/fig_harappa_start.png --width 360 --hide      # as it starts: the outline only
