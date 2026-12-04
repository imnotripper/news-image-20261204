# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/imnotripper/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/imnotripper/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up Friday 4 December 2026's world news: a front page — THE WORLD — led by KIM IN BEIJING (Kim Jong Un's first state visit to China, by armoured train) and the M7.5 quake off Alaska with its tsunami warning, with 46 dated stories across 10 regions (Asia-Pacific, South Asia, East Asia, Europe, the Middle East, Africa, North and South America, science and climate).

`main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png` and checks the gate limits itself (≤1 MiB, ≤1024×1024). `entry.png` was drawn by `render.py` in this repository (Pillow, local build) from the 46 dated stories listed in `STORIES.md`; two runs write byte-identical files (sha256 `b76ca7bf787a247b3cead4b597e8bb5209c122a13a0f8cb41d6f4663e5244220`).
