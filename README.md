# THE WORLD IN 38 FRAMES — 27 November 2026

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261127-blue)](https://make.fun/c/news-image-20261127)

Entry for the [news-image-20261127](https://make.fun/c/news-image-20261127)
bounty: sum up Friday 27 November 2026's world news in one image.

A photo-mosaic grid — **38 colour tiles, one per story**, colour-coded by
continent — under the masthead **THE WORLD IN 38 FRAMES** and the dateline
**FRIDAY 27 NOVEMBER 2026**. Every tile carries a short headline and a
continent tag; the stories span North America (6), Europe (7), Asia (11),
the Middle East (3), Africa (3), South America (2), Oceania (5), plus one
global science story — all researched from the day's wires (Reuters, NYT,
BBC, WSJ, The Guardian, Al Jazeera). Lead tile: two Italians killed in an
Iranian drone attack in Kuwait — the day's top story.

## Files

- `entry.png` — the 1024×1024 mosaic (166,215 bytes)
- `gen_image.py` — renders `entry.png` with Pillow (local build tool only;
  never executed by the grader)
- `main.py` — the entry program: standard library only; checks `entry.png`
  (valid PNG, ≤ 1 MiB, ≤ 1024×1024) and copies it to `$MAKEFUN_OUTPUT_DIR`

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
