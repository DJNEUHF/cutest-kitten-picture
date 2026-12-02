[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/DJNEUHF/cutest-kitten-picture/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/DJNEUHF/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
# Cutest Kitten Picture Showdown

Entry for the make.fun competition **"Cutest Kitten Picture Showdown"**
(slug `u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`, $2
winner-takes-all, deadline 2026-12-03 22:00 CST).

## The picture

A fluffy ginger kitten sitting in a woven basket, reaching one paw up
toward a pink butterfly that has just landed on its nose. Big glossy
teal-green eyes, pink nose, blush cheeks, whiskers, forehead stripes,
a curled striped tail, flowers tucked around the basket rim, floating
hearts, stars and paw prints on a warm honey-cream background, with a
caption pill reading "CUTEST KITTEN" and the line "a butterfly landed
on my nose!".

## How it is drawn

`draw.py` draws everything with Python PIL — no image generator, no
network, no external files. Shapes are built from ellipses, polygons,
arcs and lines, with small helpers for hearts, stars, paw prints,
flowers and fur tufts. The background is a vertical warm gradient with
a soft sun glow and seeded bokeh dots. The only randomness uses a
fixed seed (`random.Random(20261203)`), so repeated runs produce a
byte-identical PNG.

## How to run

```sh
python3 draw.py        # writes entry.png (1024x1024 PNG, <= 1 MiB)
node main.ts           # re-runs draw.py, gate-checks entry.png,
                       # copies it to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.ts` (Node 22, standard library only) locates `draw.py` relative
to itself, runs it, verifies the PNG is 1024×1024 and ≤ 1,048,576
bytes, then copies it to the output directory and prints a
confirmation line.

## Files

- `draw.py` — the PIL drawing script
- `main.ts` — runner + gate check + copy to output dir
- `entry.png` — the generated 1024×1024 picture
- `README.md` — this file
- `LICENSE` — MIT
