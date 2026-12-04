[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/imnotripper/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/imnotripper/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# THE WORLD — Friday 4 December 2026 in one image

A 1024×1024 broadsheet front page summing up Friday 4 December 2026 in a
single picture: **35 stories from 10 regions**.

The lead story is Kim Jong Un wrapping up his first state visit to China —
a red-carpet welcome in Beijing, talks and tea with Xi Jinping, then a tour
of Tianjin before his armoured train carried him home. The second lead
covers the Ring of Fire: a magnitude 7.5 quake off Alaska's Aleutian Islands
that set off a tsunami warning (later lifted, no destructive waves), and a
magnitude 6.8 quake in southern Mexico. Eight regional panels below carry
the rest of the day — Kyiv, the Hormuz standoff, Venezuela, the US Senate's
Nvidia hearing, the Gaia Milky Way map, and the night's football — with the
dateline carried twice, under the masthead and in the footer.

## How it is made

- `render.py` — draws the whole front page with Pillow. Fixed layout,
  fixed strings, no network, no timestamps, no randomness, so re-running it
  produces a byte-identical `entry.png` (verified: two runs, same sha256).
  Fonts are the system Noto Serif / Noto Sans faces. Run it with
  `python3 render.py`.
- `main.py` — Python standard library only. It copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`) and self-checks
  the PNG magic bytes, the 1 MiB size limit, the 1024×1024 dimension limit,
  and that the copy is byte-identical to the source.

Every story line on the page was written for this entry and checked to read
in full — nothing is cut off mid-sentence.
