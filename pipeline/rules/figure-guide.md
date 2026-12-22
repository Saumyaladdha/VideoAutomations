# Figure guide

Figures are inline SVG strings in `lesson.json` → `figures`. The player pins a section's figure at the top of the section, hides its parts, and reveals them when Sir names them.

## Canvas

- `<svg viewBox="0 0 400 H" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="…">`
  - Always 400 wide.
  - H is between 150 and 240: wide and short figures leave room for the working.
  - A labelled diagram that is the answer itself (format `diagram`: the heart, a flower, a nephron) may be taller (up to about 420) and is pinned with `"size": "l"`, so its labels stay readable on a phone.
- Keep every label inside the viewBox with 8 px margin. On a small phone the figure is about 330 px wide, so the smallest text is 15 px.
- Generate geometry with a script (Python), not by hand, whenever it involves angles, rays or scale. See `lessons/physics/c12-prism-min-deviation-01/fig_prism.py`, which computes refraction through a prism, checks the physics and writes the figure into `lesson.json`.
- **Physically correct:**
  - Snell's law angles, lens and mirror ray rules, scale (state it), current directions, field lines.
  - The figure must agree with the numbers on the board.

## Parts

| Attribute | Meaning |
|---|---|
| `data-p="name"` | a part that `show` / `hide` / `swap` / `pulse` and slider states refer to. One element or a `<g>`. Several names separated by spaces are allowed. |
| `data-on` | the part is there from the start (e.g. the circuit's outline); otherwise it starts hidden |
| `data-pick="value"` | a tappable part for a `pick` ask (the option `v`). Give it a transparent `<rect>` so it is easy to tap. |

- **Build part by part in the order Sir names things:** container, then medium, then labels, then the object, then rays. Physics coach averages 13 reveals per figure.
- **For motion** (a ray tilting, an object sliding), draw each state as its own part (`st0`, `st1`, …) and use `swap` or a slider. Never jump to a new figure.

## Classes (styles provided by the player)

| Class | Use |
|---|---|
| `ln` (navy 2.6) · `ln thin` · `ln dash` | outlines, axes, normals |
| `ray` (red 3.2) · `ray dash` | light rays, current arrows; dashed for extensions |
| `arrow` | red arrowhead fill |
| `fill` (light blue) · `fill2` (glass/lens: light blue + navy edge) · `hi` (yellow highlight) | areas |
| `lb` (handwriting 19) · `lb sm` (15) · `lb b` / `lb r` / `lb g` | labels in blue / red / green |
| `mth` (italic serif) | math symbols on the figure (θ, i, r) |
| `good` / `bad` | green / red stroke override |
| `dr` (with `pathLength="1"`) | the part draws itself as a pen stroke when shown |
| `fd` | the part fades in (default) |
| `lq` | the part rises from the bottom (liquids) |

Example (a resistor branch that can be tapped):

```svg
<g data-p="r1" data-pick="b1">
  <path class="ln dr" pathLength="1" d="M180 30V70l8 5l-16 8l16 8l-16 8l16 8l-16 8l8 5V160"/>
  <rect x="158" y="34" width="44" height="122" fill="transparent"/>
  <text class="lb" x="194" y="101">4 Ω</text>
</g>
```

## Colour

A figure is in colour, the way a good teacher uses coloured chalk: it makes the parts easy to tell apart and easy to remember.

| Class | Gives | Use |
|---|---|---|
| `s1` … `s8` | the line in colour N | the outline of a part: a heavy chain, a chamber, a vessel, a curve of a graph |
| `f1` … `f8` | a soft fill of colour N | the inside of the same part |
| `t1` … `t8` | a label in colour N | the part's label, in the part's own colour |
| `bold` | a thicker line | the part Sir is teaching |

Colours: 1 blue, 2 orange, 3 green, 4 crimson, 5 purple, 6 teal, 7 gold, 8 pink. Write them together: `<path class="ln s1 f1" …>`, `<text class="lb t1" …>`.

Rules:
- **Every named part has its own colour**, and keeps it everywhere in the lesson: if the heavy chain is blue in the question figure, it is blue in the answer figure and its label is blue.
- **Two to five colours in one figure.** More is noise. Outlines that are only structure (axes, a container, a ground line) stay navy `ln`.
- **Colour never carries the meaning alone:** every coloured part also has its label or a line style, so a colour-blind student or a black-and-white print still reads it.
- **Do not give an answer away by colour:** if the student must find which part is the heavy chain, the colour must not match a colour already explained for "heavy chain" earlier in the lesson.
- Red (`ray`, `arrow`, `lb r`) stays for rays, current and the trap. Graph lines use `s1`/`s2`/`s3` with matching `t` labels; shaded regions use a soft `f` fill.
- NCERT pictures already have colour: our own layers on top (highlights, pointers) use the palette too.

## Effects

| Class | Gives | Use |
|---|---|---|
| `flow1` … `flow8` | an animated dashed line in colour N that runs along its path | blood (flow4 red oxygenated, flow1 blue deoxygenated), current, electrons, water, energy in a food chain: draw the path in the direction of flow |
| `dep` | a soft depth shadow | the main body of a drawing (the heart, a cell, a flower) so it stands off the board |
| `glow` | a soft yellow glow | the part Sir is teaching right now (show it with the part, hide it when he moves on) |

A figure may define its own gradients in `<defs>` (`linearGradient` / `radialGradient`, ids prefixed with the figure name, e.g. `heart-gL`) for a rounded, drawn-by-hand look on large bodies. Keep it light: one gradient per body, never on text.

## Never

- No `<script>`, no `on…=` attributes, no `<foreignObject>`, no outside links (the validator blocks them).
- No Devanagari in a figure.
- Do not draw the answer before it is asked: e.g. the lens shape before "which one is convex?", or the image before "where does the image form?".

## Three ways to make a figure (any subject)

| The figure | How | Check |
|---|---|---|
| Geometry and graphs: rays, circuits, field lines, curves, feasible regions, areas, Punnett squares, pedigrees, timelines, pyramids | a Python script in the lesson folder computes every coordinate and prints the SVG (`lessons/physics/c12-prism-min-deviation-01/fig_prism.py`) | the numbers on the figure equal the lesson's |
| Organic structures and reaction rows (Chemistry) | `pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py "CC(C)c1ccccc1" "Oc1ccccc1" --over "O2" --under "H+, H2O" --label Cumene --label Phenol --out fig.svg`: parts `m1`, `a1`, `n1`… appear one by one | `--check` prints formula and molar mass of each SMILES |
| A textbook diagram (Class 12 Biology, Physics, Chemistry) | `python3 pipeline/tools/ncert.py figures BIO12L 2` lists the chapter's printed figures; `… svg BIO12L 2 2.3 > fig.svg` gives an `<svg>` holding the picture. Add your own `data-p` parts on top: a highlight and a labelled pointer for each part Sir names, `data-pick` areas for a pick ask | the picture is NCERT's own, unaltered; labels the student must find are covered until the ask |

| The question's own picture (a photo, a cartoon, an advertisement, a map, a printed diagram) shown as it is | `pipeline/.venv/bin/python pipeline/tools/qimage.py pdf data/sme-cbq/raw/<subject>.pdf <page> --list`, then `… pdf <file> <page> <index> --out fig.svg`; or `… url <https link>`; or `… crop <page.png> x0 y0 x1 y1`. Put it in `question.figure` | it is the paper's own picture; a picture from a link is used only when its licence allows |

### Maps (History, Geography, Political Science)

`pipeline/tools/map.py` draws an accurate outline map from real boundary data (Natural Earth, public domain, kept in `data/maps/`) and puts places on it by latitude and longitude. Never draw a map by hand.

```
python3 pipeline/tools/map.py india --pins "Harappa:30.63,72.87;Mohenjodaro:27.33,68.14;Lothal:22.52,72.25" --labels --rivers Indus --out fig.svg
```

| Want | Write |
|---|---|
| The region | `india`, `south-asia`, `world`, `europe`, `asia`, `africa`, `west-asia`, `southeast-asia`, `north-america`, `south-america`, or any box: `--bbox west,south,east,north` (`--focus India` keeps India in the land colour) |
| Places | `--pins "Name:lat,lon;Name:lat,lon"` (latitude first; `23.5S,46.6W` for south and west). `--labels` writes the names |
| A name on the side you choose | `--side "Lothal:left;Harappa:above"` (`left`, `right`, `above` or `below`) keeps that pin's name right beside its pin on that side, with no leader line; with `--letters` it moves the letter. Use it only when the tool's own choice reads wrongly, such as a long name written across an ocean. All the checks still run: if the name does not fit there, the tool says what it sits on, so try another side |
| "Identify the place marked A" | `--letters` marks the named countries and the pins A, B, C. With `--labels` too, the names are extra hidden parts to show after the answer |
| Countries | `--countries "Russia,Ukraine"` outlines each one, `--shade` fills it; `"USSR=Russia+Ukraine+Belarus"` draws several as one |
| Rivers | `--rivers "Indus,Ganga"` (each its own part) or `--rivers` alone for the main rivers as one part |
| What a map holds | `… --list` prints the regions, and the countries and rivers inside this map |

- **India's boundary.** Every map is drawn from the India point-of-view file, which shows India as the Survey of India does: the whole of Jammu and Kashmir, Ladakh with Aksai Chin, and Arunachal Pradesh inside India. The tool checks this each time (Gilgit, Aksai Chin, Tawang and ten more places must fall inside India) and draws nothing if the check fails. Never bring in another boundary file, never trace a map from a picture, and never edit the outline path by hand.
- **Parts.** The outline is `outline` (`data-on`: there from the start). Everything else starts hidden and appears when Sir names it: `pin_<name>` and `lab_<name>` for each place (`pin_harappa`, `lab_harappa`), `riv_<name>` and `lab_riv_<name>` for a river, `c_<name>` and `lab_c_<name>` for a country. With `--letters`, `lab_…` is the letter and `name_<name>` / `name_c_<name>` the name. Show the pin, then its label: `{"type": "show", "ids": ["pin_harappa"]}`.
- **Pick asks.** Every pin and every named country can be tapped: `data-pick` is its name in small letters (`harappa`, `russia`), which is the option's `v`. A pick ask takes 2 to 4 options and every part that can be tapped must be one of them, so with more pins name the options: `--pick "Harappa,Lothal,Dholavira"`. Ask on the map with letters, not on the map that already shows the names.
- **Size.** A map of India is about as tall as it is wide: pin it with `"size": "l"`. A small phone then shows it narrower, so the tool makes the names and pins larger by itself. If two places are close, crop to the region with `--bbox`: a wide, short map shows largest.
- **Check.** The tool prints which country every pin fell in (Harappa and Mohenjodaro in Pakistan, Lothal in India): read it, a swapped latitude and longitude shows at once. It exits with an error if a pin is off the map or two names overlap. Then look at the PNG as for any figure.
- Countries only (no states or cities) and present-day boundaries. The boundaries of other countries are as Natural Earth gives them for India's point of view (`data/maps/README.md`): compare with the NCERT map before a lesson leans on one. Example: `pipeline/tests/map-demo/`.

Simple one-line reactions need no figure: write them on a board line with `\to{reagent}{condition}`.

Look at every figure before it goes into a lesson: `node pipeline/tools/render_svg.js fig.svg fig.png` (all parts shown; `--hide` shows it as it starts), then open the PNG.

### NCERT's own figures, in every subject (decided 22 December 2026)

The owner decided: **official NCERT pictures may be used in lessons, in every subject** (the heart, a cell, a circuit, a field
pattern, an apparatus, a map, a source, a photograph), taken from NCERT's own textbook files, with the page's own
"© NCERT" mark left in the picture. NCERT is also **the reference for how a figure is drawn**: the student has seen the
book's drawing and will draw it the same way in the exam.

| Case | What to do |
|---|---|
| A complex figure the student must recognise or label (Physics: the moving-coil galvanometer, a cyclotron, an AC generator, the Young's double-slit set-up, a p-n junction; Biology: the heart, the nephron, a flower, a DNA replication fork; Chemistry: the Daniell cell, a crystal lattice, an apparatus) | Use NCERT's own picture. Class 12 Physics, Chemistry, Biology: `python3 pipeline/tools/ncert.py figures PHY12L 4` lists the chapter's figures, `… svg PHY12L 4 4.13 > fig.svg` gives the `<svg>` (this reads the company's NCERT table and needs AWS read access). Every other book, and anyone without that access: the official chapter PDF (below). Add your own `data-p` parts on top: a highlight and a pointer for each part Sir names; cover a label the student must find until the ask. |
| A figure whose numbers or geometry the lesson works with (a ray diagram with these distances, a graph of this data, this circuit) | Draw it with a Python script (the first row of the table above), and draw it **the way NCERT draws it**: the same symbols, arrow style, labels and orientation as the book's figure. Open the NCERT figure next to yours before you finish, and name it in the script's first comment (`# after NCERT Physics Part 1, Fig. 9.12`). |
| A map in History, Geography or Political Science | The map itself always comes from `map.py` (accurate, India's official boundary, see "Maps" above), never a traced or scanned map. Use the NCERT map of that chapter (for example Class 12 History, Themes in Indian History, the maps of Harappan sites, the Mughal empire, or the Vijayanagara region) as the reference for which places, rivers and regions to show and what to call them. A printed source the question quotes (an inscription, a painting, a photograph in the History book) may be shown as NCERT prints it, through the chapter PDF. |
| A picture the question itself prints | `qimage.py` (the row above "Maps"): the paper's own picture, as it is. |

**The official chapter PDF (every class and subject).**
1. On https://ncert.nic.in/textbook.php choose the class, the subject and the book; each chapter has its own PDF. The file
   name says what it is: `l` = Class 12 (`k` = 11, `j` = 10), `e` = English medium, then the book's code, the part and the
   chapter (`kebo115.pdf` = Class 11 Biology, chapter 15). Save it outside the repository or in the lesson folder; do not
   commit whole textbooks.
2. `pipeline/.venv/bin/python pipeline/tools/ncert.py pdf <chapter.pdf> <page> page.png` saves the page as a picture: find
   the figure and read its box (in PDF points, x0,y0,x1,y1; the page is about 595 × 842).
3. `pipeline/.venv/bin/python pipeline/tools/ncert.py pdf <chapter.pdf> <page> "x0,y0,x1,y1" --max 640 --label "Figure 15.2 …" > fig.svg`
   gives the `<svg>` that holds just that box.
4. Render it (`node pipeline/tools/render_svg.js fig.svg fig.png`) and look: the picture sharp at 360 wide, the "© NCERT"
   mark still there, nothing else of the page in the box.

Never remove or cover the "© NCERT" mark, never redraw NCERT's picture and pass it off as ours, and never change what it
shows (a highlight or a pointer on top is fine). Note the figure's number and the book in `analysis.md` and in the
figure's label, so a teacher can find it in the book.

## Nothing covers anything (21 December 2026)

From the user, on the Business Studies lesson: an "EFFECTIVE ✓" stamp was drawn over the month boxes 1, 2 and 3 and hid their numbers; it "looks weird on screens". The screen test now fails a figure for this (check C13, `test.js`, `rep.figure`).

- A stamp, badge, tick or result label gets its own free space, reserved in the layout from the start. It never sits on another label, number or shape.
- A part that appears later must find its space empty before it appears. If it replaces something, hide the old part (`hide`) in the same step; do not paint over it.
- At least 6 px between any two labels at 360 wide. No label runs outside the figure.
- Class 12: no clip-art people or decorative icons. Every shape carries information from the question: a timeline, an amount, an account, a graph, an apparatus. An empty box is not allowed.
- What the test catches: a label covered by another part of the figure, two labels on top of each other, a label outside the figure. What it cannot judge, and you must look at: a stamp over a shape that has no text, a figure that looks childish, a shape that says nothing.
