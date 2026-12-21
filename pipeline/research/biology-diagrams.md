# Biology diagrams on the phone board

Research, 16 Dec 2026. Scratch files are in `/private/tmp/claude-501/s/360924955875/scratchpad/biodiag/` (written `S/` below).

## 1. Recommendation (ranked)

1. **Computed SVG (Python) for every schematic diagram.** This covers the replication fork, lac operon, transcription unit, pBR322 and rDNA, antibody, Punnett square, cross, pedigree, pyramids and growth curves. It is exact, needs no licence, and each part can be shown and tapped. It also beats NCERT's own versions: Figure 5.8 has no Okazaki fragment, and the text in Figure 5.14 is about 7 px on a phone.
2. **An openly licensed vector SVG, grouped into parts, for complex anatomy.** This covers the heart, nephron, neuron, eye, digestive system, plant cell and stoma. Prefer public domain or CC0, then CC BY, then CC BY-SA. Drop the source's labels and write our own in NCERT's words. In the trial an agent did this in about 3 minutes (3E).
3. **NCERT's PNG with covers and large labels for Class 12 anatomy.** This covers the flower L.S., ovule, embryo sac, seminiferous tubule and sperm. Use it only if the user confirms permission (Q1). It works, but the picture stays one piece: we can highlight, point and reveal labels, not build it part by part.
4. **Do not use** tracing, AI-generated diagrams, BioRender, or OpenStax without permission.

## 2. Sources

| Source | Licence (exact) | Attribution | Formats | Coverage |
|---|---|---|---|---|
| NCERT (our `ncert.py`) | Copyright NCERT: "Use of these online books as a part of digital content packages or software is also strictly prohibited" ([textbook.php](https://ncert.nic.in/textbook.php)) | needs permission | PNG | Class 12 only. 13 figures have no image |
| [Wikimedia Commons](https://commons.wikimedia.org) | per file (below) | author, licence, link | SVG | all the non-NCERT anatomy |
| [Bioicons](https://github.com/duerrsimon/bioicons) | per icon: CC BY 3.0 (1,376), CC BY 4.0 (885), CC0 (488), MIT, BSD, CC BY-SA (39) | "always cite the individual icons and their respective license" | SVG | 2,830 icons: CC0 heart, nephron and sperm; Servier heart, eye and antibody. No flower, ovule or embryo sac |
| [Servier Medical Art](https://smart.servier.com) | CC BY 4.0, commercial use allowed | credit Servier | PNG and PPTX (vector inside); SVG copies on Bioicons | 142 heart, 3 nephron, neural cells. Medical style, not exam line art |
| [NIH BioArt](https://bioart.niaid.nih.gov/terms) | "free for any use, including … commercial"; each entry is Public Domain or CC BY | for CC BY: "Illustration from NIAID NIH BioArt Source (bioart.niaid.nih.gov/bioart/###)" | per entry | microbes, immunity, lab |
| [Reactome icons](https://reactome.org/icon-lib) | CC BY 4.0 | "CSHL, OICR and EBI" | SVG, PNG | molecules, cells, antibody |
| OpenStax Biology 2e, A&P 2e | **now CC BY-NC-SA 4.0** ([preface](https://openstax.org/books/biology-2e/pages/preface)): "Commercial entities should contact OpenStax"; no LLM training | required | raster | good figures, but not usable commercially without permission |
| [BioRender](https://www.biorender.com/terms-of-service) | Industry plan only; no use "that allows others to download, extract, copy, or reuse BioRender Content" | n/a | n/a | do not use |

**Commons files, licences read from the Commons API:**
- **Heart:**
  - `Diagram_of_the_human_heart.svg`: CC BY-SA 3.0, Wapcaplet and Yaddah (used in trial 3E).
  - `Heart_diagram-en.svg`: CC BY-SA 3.0, ZooFari.
  - `Heart_numlabels.svg`: CC BY-SA 3.0, Wapcaplet.
  - Bioicons' CC0 heart shows two hearts and says "anterior vena cava": avoid.
- **Nephron:** `Nephron_illustration.svg` (CC0) and Bioicons `nephron_2d.svg` (CC0, clean line art: `S/nephron_cc0.png`).
- **Neuron:** `Complete_neuron_cell_diagram_en.svg` (public domain).
- **Digestive system:** `Digestive_system_diagram_en.svg` (public domain).
- **Plant cell:** `Plant_cell_structure-en.svg` (public domain).
- **Eye:** `Schematic_diagram_of_the_human_eye_en.svg` (CC BY-SA 3.0).
- **Stoma:** `Opening_and_Closing_of_Stoma.svg` (CC BY-SA 4.0).

Only the hearts were checked against NCERT's words.

**What CC BY-SA asks:**
- A credit line on the figure: author, licence, "modified".
- Our changed figure offered under the same licence.

Whether that reaches the whole lesson is a legal question (Q2).

## 3. Local trials (PNGs in `S/`)

**A. NCERT pictures as they are, at 366 px** (`f1_1_raw.png`, `f1_8_raw.png`, `f2_5_raw.png`).
- The art is clear; the printed labels are about 6 px tall and give the answer away.
- Figure 1.8 is three figures in one image.
- Figure 7.4 has a pointer line with no label.
- Each figure adds 290–390 KB to `lesson.json`. The grouped heart is 24 KB.

**B. Automatic label covers** (`f1_1_cov_hide.png`, `f1_1_cov_all.png`, `f2_5_cov_all.png`; script `S/scripts/cover_labels.py`).
- Apple Vision OCR (`ocrmac`) found every label box in about 1 s: 7 of 7 on the flower, 8 of 8 on the tubule.
- The white covers are clean, and the leader lines stay behind as "what goes here?" blanks.
- The OCR text is unreliable ("Style" came back as "Stylc:"). Take the words from the agent's list and use OCR only for the boxes.

**C. Cropping** (`f1_8_crop.png`, `f1_8_clip.png`).
- A viewBox crop leaks, because `player.css` line 598 has `.tank svg{overflow:visible}`. A `<clipPath>` fixes it.
- Fetch with `--max 1200` before cropping; a crop of the 640 px image is soft.

**D. Tracing** with vtracer 1.0 and a Python port of potrace (`f2_6_vt_binary.png`, `f2_6_potrace.png`, `f1_1_potrace.png`, `f1_1_vt_color.png`).
- The sperm (dark outlines) gives passable line art, but its labels become blobs and it is one path. The flower (pale outlines) falls apart. The colour trace gives 2,025 paths (711 KB) with no parts.
- A trace is still NCERT's drawing. Not worth it.

**E. Vector heart grouped into parts** (`heart_index.png`, `heart_parts_all.png`, `heart_parts_hide.png`, `heart_stage_chambers.png`; scripts `S/scripts/index_map2.js`, `S/scripts/build_heart.py`).
- The source has 65 shapes and no groups.
- Method: a script numbers every shape on a render (the index map); I mapped numbers to parts; a second script dropped the printed text and dotted lines (17 shapes). It tagged the other 48 in place with `data-p` (13 parts) and `data-pick` (the 6 chambers and vessels), and added our labels.
- Tagging in place keeps the paint order; the player shows every element sharing a part name (`runtime.js` line 66). It passes the validator.
- **Time:** about 3 minutes from download to checked render.
- **Pitfalls:**
  - `getBBox` ignores per-path transforms, so all 8 valve cusps reported one box. Use on-screen boxes.
  - The chambers are drawn to sit under the vessels, so showing "chambers first" looks cut open.
- **Reliable for an agent?** Yes, with the index map and a required look at the final render.

## 4. Building step by step

| | Vector source (grouped or computed) | Raster source (NCERT PNG) |
|---|---|---|
| Teacher-style build | Yes: each group appears as Sir names it. Follow the source's layering, or show a grey "ghost" first and colour parts in turn | No: the whole picture shows from the start |
| Labels | Ours, large, one per part | Cover the printed ones; write large ones on top |
| Tap target | The part itself | A transparent `<rect>` over the region |

## 5. Interactions for "draw and label"

1. **Reveal labels one by one** as Sir names them (exists).
2. **Blank leaders:** "which label goes on line 3?" (a pick; exists).
3. **Tap the part** named in a label (exists: `data-pick`).
4. **Tap a label chip, then the part** (new; safer than dragging on a phone).
5. **Build in drawing order:** outline, inside parts, labels, as on paper.
6. **Count the labels:** "three labels; the examiner wants four".
7. **Spot the swapped label:** tap the wrong one.
8. **Paper check:** the student draws on paper, then ticks off the parts he labelled.

## 6. What a CBSE examiner gives marks for

- **3-mark diagram:** "Draw a well labelled diagram of L.S of a pistil showing the passage of growing of pollen tube…" is marked "(Diagram =1 Mark) (Any four labellings ½ x 4 =2)" ([SQP 2019-20](https://cbseacademic.nic.in/web_material/SQP/ClassXII_2019_20/Biology_SQP.pdf), [MS](https://cbseacademic.nic.in/web_material/SQP/ClassXII_2019_20/Biology_MS.pdf)).
- **Antibody:** "Light chain (½ mark), Heavy Chain (½ Mark)" ([MS 2022-23](https://cbseacademic.nic.in/web_material/SQP/ClassXII_2022_23/Biology-MS.pdf)).
- **rDNA with BamHI, part of a 5-mark question:** "drawing and labelling (2)" ([MS 2025-26](https://cbseacademic.nic.in/web_material/SQP/ClassXII_2025_26/Biology-MS.pdf)).
- **General instruction:** "Wherever necessary, neat and properly labeled diagrams should be drawn" ([SQP 2025-26](https://cbseacademic.nic.in/web_material/SQP/ClassXII_2025_26/Biology-SQP.pdf)).
- **So:** labels earn two thirds (½ each; four for a 3-mark diagram), the drawing 1 mark. No title mark, but "neat" is asked. Drill the four most-asked labels in NCERT's words.

## 7. AI image generation

Not good enough for exam diagrams. Image models invent anatomy and garble labels: in February 2024 *Frontiers in Cell and Developmental Biology* retracted a paper whose Midjourney figures had labels such as "testtomcels" (DOI 10.3389/fcell.2024.1386861). Every figure would need a biologist's check, the output has no parts, and a teacher would reject invented anatomy. Decoration only. Not tested.

## 8. Open questions for the user

1. **NCERT:** the notice prohibits use "as a part of digital content packages or software". Do we have written permission (NCERT Publication Division, secy.ncert@nic.in), or legal advice that covers showing figures from our NCERT table? Until then, approach 3 is at risk.
2. **CC BY-SA:** may we release changed figures under CC BY-SA, with a credit line on each? Where should the credits go?
3. **OpenStax** is now CC BY-NC-SA. Should we ask for commercial permission, or avoid it?
4. **Teacher:** the required labels per diagram, in NCERT's words (superior vena cava, not anterior).
5. **Figure height:** the heart needs 400 × 260, but the guide allows at most 240. May anatomy figures be taller?

## 9. Decision table

| Diagram | Source | Drawn on the board | Student taps |
|---|---|---|---|
| Replication fork, transcription unit, lac operon, pBR322, rDNA | computed SVG | strands or gene boxes, then enzymes, then 5′→3′ arrows | leading or lagging strand, Okazaki fragment, operator, *ori* |
| Antibody | computed SVG | heavy chains, light chains, S–S bonds, binding sites | a chain, the binding site |
| Punnett square, cross | `table` block or computed SVG | gametes, then the cells fill | a cell, the ratio |
| Pedigree | computed SVG | one generation at a time | a person (II-2) |
| Pyramids, growth curves, species–area | computed SVG from the numbers | axes, then bars or curves | a bar, a curve, a phase |
| Flower L.S., pistil, ovule, embryo sac, seminiferous tubule, sperm | NCERT PNG with covers (if permitted), else CC0/PD vector or computed | picture, then highlight, pointer, label per part | transparent areas, blank leaders |
| Heart | Commons `Diagram_of_the_human_heart.svg` (CC BY-SA 3.0), grouped | wall and vessels, chambers, valves, flow arrows | a chamber, vessel or valve |
| Nephron | CC0 `Nephron_illustration.svg` or `nephron_2d.svg`, grouped | glomerulus, capsule, PCT, loop, DCT, duct | a segment |
| Neuron, digestive system, plant cell | Commons public-domain SVGs, grouped | in the order of flow | an organ or organelle |
| Eye, stoma | Commons CC BY-SA SVGs, or computed (a stoma is two guard cells) | outer layers, then inner parts | a part |
