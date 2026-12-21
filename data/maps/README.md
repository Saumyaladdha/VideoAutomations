# data/maps/: boundary data for the map tool

Used by `pipeline/tools/map.py` (outline maps with pins for History, Geography and Political Science). Every file here is made from **Natural Earth**, which is in the **public domain**: free for any use, commercial too, with no permission and no credit needed.

- Natural Earth: https://www.naturalearthdata.com · terms of use: https://www.naturalearthdata.com/about/terms-of-use/
- GeoJSON copies: https://github.com/nvkelso/natural-earth-vector (the licence file of that repository is kept here as `NATURAL-EARTH-LICENSE.md`)
- Licence line (from that file): "All versions of Natural Earth raster + vector map data found on this website are in the public domain. You may use the maps in any manner, including modifying the content and design, electronic dissemination, and offset printing. […] No permission is needed to use Natural Earth. Crediting the authors is unnecessary."
- **Fetched: 2026-12-17**, from one fixed commit of the repository: `ca96624a56bd078437bca8184e78163e5039ad19` (committed 2 June 2022; the repository's `VERSION` file reads `5.2.0-pre`).

## The three source files

| Source file (in `geojson/` of the repository) | What | Size | sha256 |
|---|---|---|---|
| `ne_10m_admin_0_countries_ind.geojson` | countries of the world, 1:10 million, **India point of view** | 13.2 MB | `3e67a5a6ddeff3247ca8400cd2514fd4a5ac6e5432823b25d610a7028597d45f` |
| `ne_10m_rivers_lake_centerlines.geojson` | rivers, 1:10 million | 7.3 MB | `bb854a900ecbd3b408df46d5e16e3e0f974ba55993f9d8b5c26e855273c0905a` |
| `ne_50m_rivers_lake_centerlines.geojson` | rivers, 1:50 million | 0.8 MB | `f286e0ce978fde999ca2d7a78c764be08542e19b63cded52b05c12d5173ccc51` |

Full address of each: `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/ca96624a56bd078437bca8184e78163e5039ad19/geojson/<file>`. The source files themselves are not kept in the project (too large); `tools/build.py` downloads them again.

Natural Earth publishes the countries file once per point of view. Only the 1:10 million file exists for India's point of view, so **every** countries file here, the world one too, is made from it. No file here comes from the default Natural Earth countries file.

## The files here

| File | Made from | Covers | Detail kept | Size |
|---|---|---|---|---|
| `countries_ind_world.geojson` | `ne_10m_admin_0_countries_ind` | the world, 248 countries and territories | 0.10° (for a map of the whole world) | 381 KB |
| `countries_ind_regional_asia.geojson` | same | the countries of Asia | 0.022° (for a continent or a region) | 319 KB |
| `countries_ind_regional_europe.geojson` | same | Europe (with Russia) | 0.022° | 284 KB |
| `countries_ind_regional_africa.geojson` | same | Africa | 0.022° | 148 KB |
| `countries_ind_regional_north_america.geojson` | same | North and Central America | 0.022° | 373 KB |
| `countries_ind_regional_south_america_oceania.geojson` | same | South America, Oceania, Antarctica, ocean islands | 0.022° | 329 KB |
| `countries_ind_south_asia.geojson` | same | 55° E to 103° E, 2° S to 42° N: India and everything around it, every island | 0.005° (about 500 m) | 282 KB |
| `rivers_world.geojson` | `ne_50m_rivers_lake_centerlines` | 342 named rivers of the world | 0.03° | 181 KB |
| `rivers_south_asia.geojson` | `ne_10m_rivers_lake_centerlines` | 98 named rivers inside the South Asia box | 0.005° | 198 KB |

Each file is ordinary GeoJSON and says in its own first line where it came from (`source`, `source_sha256`, `point_of_view`, `licence`, `fetched`, `tolerance_deg`). The five "regional" files are one data set cut by continent only to keep each file under 400 KB; `map.py` reads them together.

Properties kept for a country: `name`, `name_long`, `admin`, `a3` (Natural Earth's `ADM0_A3`), `sov`, `kind`, `continent`, `subregion`, `label` (Natural Earth's label point). For a river: `name` (as Natural Earth spells it, e.g. `Ganges`, `Godävari`, `Mahäna Nadï`; `map.py` understands Ganga, Godavari, Mahanadi, Kaveri and so on) and `scalerank`.

## What was done to the data

`tools/build.py` does all of it, with the Python standard library only:

1. keeps the few properties above and drops the rest;
2. rounds the coordinates (2 decimals, 3 in the South Asia files);
3. removes points that do not change the shape (Douglas-Peucker with the tolerance in the table). A border between two countries is simplified once and used for both, so neighbours still share exactly the same border points: no gaps and no overlaps;
4. in the world and regional files, drops islands smaller than about 250 km² (world) or 15 km² (regional), but never a country's largest piece; the South Asia file keeps every island;
5. cuts the South Asia files to their box;
6. a country too small to survive in a file (Vatican, Monaco, the Maldives in the world file, …) is kept as a tiny diamond at its own place, so it can still be found and marked.

Nothing is moved and no boundary is redrawn.

To build again: `python3 data/maps/tools/build.py` (downloads the three source files into `data/maps/_src/`, or give `--src <folder>` if you have them). It prints the sha256 of what it read; compare with the table above.

## India's boundary

The India point-of-view file shows India as the Survey of India does: the whole of Jammu and Kashmir, Ladakh with Aksai Chin, and Arunachal Pradesh are inside India, and Pakistan and China are drawn without those areas.

This is checked, not assumed. `tools/build.py` checks the source file and every file it writes, and `pipeline/tools/map.py` checks the file again every time it draws, and then checks its own drawing:

- must be **inside** India (13 places): Gilgit (35.92 N, 74.31 E), a point in Aksai Chin (35.0 N, 79.5 E), Tawang (27.59 N, 91.87 E), Muzaffarabad, Skardu, Hunza, the Shaksgam valley, Siachen, Leh, Demchok, Anini, Walong, Port Blair; and inside no other country;
- must be **outside** India (8 places): Lahore, Kathmandu, Lhasa, Dhaka, Kashgar, Mount Kailash, Thimphu, Colombo.

Result on 2026-12-17: the source file and all three sets (world, regional, South Asia) pass every one of the 21 tests. If a file fails, `build.py` writes nothing and `map.py` draws nothing (exit code 3). This was tried with the default Natural Earth countries file (`ne_50m_admin_0_countries`, not India's point of view): `map.py` refused it, naming Gilgit, Aksai Chin, Muzaffarabad, Skardu, Hunza, the Shaksgam valley, Siachen and Demchok.

**Never replace these files with the default Natural Earth countries file, or with any file from another source, without this check passing.**

## Known limits

- The boundaries of **other** countries are also as Natural Earth gives them for India's point of view. For example Crimea is drawn with Russia, and Palestine (West Bank and Gaza) is its own shape. Before a lesson leans on such a boundary, compare it with the NCERT map.
- Countries only: no states or union territories of India, and no cities. Natural Earth's states file has no India point-of-view version in the repository, so it is deliberately not used: a states map would need another checked source.
- Present-day boundaries only. A historical state (the USSR, British India) can only be put together from today's countries.
- Natural Earth is a small-scale data set. The South Asia file is good down to a map about 10° wide; a map of one district will look coarse. Outside South Asia the finest detail is 0.022° (about 2.5 km).
- Rivers are centre lines of the larger rivers only, and each river has the name Natural Earth gives each stretch (the upper Indus is `Shiquan`, the upper Brahmaputra `Yarlung` and `Dihang`; `map.py` joins these).
