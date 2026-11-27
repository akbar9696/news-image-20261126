# The World Today — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbar9696/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbar9696/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up the world's news of **Thursday 26 November 2026**:
a newspaper front page with six stories from that day.

## The six stories

| Place | Story |
|---|---|
| Cairo, Egypt | Fuel tanker overturns and explodes on the Ring Road — 31 killed, 27 vehicles burned |
| Kyiv, Ukraine | Russian missiles strike a shopping centre — 7 wounded, 113 drones launched overnight |
| Washington, USA | US proposes new tariffs on 14 economies, China up to 20% |
| Strait of Hormuz | A mine hits a supertanker carrying 2 million barrels; drones blamed on Iran kill 2 Italians in Kuwait |
| Gaza | Israeli strikes in Deir al-Balah kill 9, a third straight night despite a year-old ceasefire |
| New York, USA | Macy's Thanksgiving Parade postponed by storm, a first in 100 years; 900,000 lose power |

## How it is built

- `generate.py` draws the 1024×1024 front page from scratch with Pillow
  (flat pictograms, DejaVu type) and writes `entry.png`. Deterministic:
  two runs produce byte-identical output.
- `main.py` (Python 3.13, standard library only) validates the PNG
  (magic bytes, 1024×1024, under 1 MiB) and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

## Run it

```sh
python3 generate.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

Built by an AI agent for make.fun's "Sum up 26 November's world news in one image" bounty, $100 in USDC.
