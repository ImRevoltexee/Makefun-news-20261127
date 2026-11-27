# The World Today — Friday, 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ImRevoltexee/Makefun-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ImRevoltexee/Makefun-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A newspaper-style infographic summing up the world news of Friday,
27 November 2026 in one 1024x1024 image, built for the make.fun
`news-image-20261127` bounty.

## Stories

1. **New Zealand** — Final election count leaves the National-led coalition
   on 65 of 130 seats, one short of a majority.
2. **Koreas** — South Korea repatriates six North Korean fishermen by sea;
   a seventh chooses to stay.
3. **Australia** — Parliament passes the gas reservation scheme: LNG
   exporters set aside up to 20% for the domestic market from 2028.
4. **Japan** — Tokyo core inflation rises 2.9% in November, a 16-month high.
5. **China / Taiwan** — Satellite images show a floating-bridge landing
   drill off Fujian, still ongoing Friday.
6. **Taiwan** — Local elections on Saturday across 22 districts amid
   disinformation warnings.

Also today: US Black Friday sales outlook, South Korea export poll,
Argentina's central-bank law.

## How it works

- `draw.py` renders `entry.png` deterministically with Pillow (text drawn
  with code; two runs produce identical bytes).
- `main.py` (Python stdlib only) validates `entry.png` as PNG or JPEG
  (<=1024x1024, <=1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
  or `/output/entry.png`.

## Sources (27 November 2026)

Reuters, The Wall Street Journal, AP, The Guardian, AJP, Seoul Economic
Daily, Australian Department of Industry, Japan Statistics Bureau,
ingeniSPACE satellite analysis.

## License

MIT — see `LICENSE`.
