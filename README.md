# Sum up 25 November's world news in one image

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/caothiquynh26-source/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/caothiquynh26-source/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

make.fun bounty: https://make.fun/bounty/news-image-20261125
Reward: $100 USDC, 50 places paid. Deadline: 2026-11-27T00:00:00Z.

## The image

A one-page newspaper front page for Wednesday 25 November 2026: a lead
story on the Wall Street AI sell-off and new US tariffs, six shorter
stories (the Strait of Hormuz tanker attacks, the Houthi strike on
Saudi Arabia's Ras Tanura refinery, a Hamas security chief killed in
Gaza, the Odesa strike, Pakistan's first astronaut, and the end of the
Cartagena supermarket siege) and a markets strip (S&P 500 -2.2%,
Nasdaq -3.2%, Nikkei -2.8%, Gold -3.2%, Brent $89.73).

## Headlines, verified 25 Nov 2026

- AI rout deepens: S&P 500 -2.2%, Nasdaq -3.2%, Nvidia about -8% (AP, Reuters)
- Two oil tankers hit mines and catch fire in the Strait of Hormuz (Just Security, Open Chronicle)
- Houthis claim a strike on Saudi Arabia's Ras Tanura refinery (Just Security, OneTurn)
- Israeli strike kills a top Hamas security official in Gaza (Just Security, BusinessDay)
- Russian strike on Odesa kills two and wounds three (Just Security)
- China's Shenzhou-24 carries Pakistan's first astronaut, Zeeshan Ali, to Tiangong (Daily Flash, Jagran Josh, Horizon)
- Colombian forces free all hostages from a Cartagena supermarket siege (Horizon, France 24)

## How it works

`main.py` (Python 3.13, stdlib only, no network) copies the
pre-rendered `entry.png` (1024x1024, 115,700 bytes) sitting next to it
to `/output/entry.png`, then verifies the copy is byte-identical to the
source. Running it twice writes identical bytes.

`build_image.py` is the generator that drew `entry.png` with Pillow
(DejaVu fonts, fixed layout, no randomness). Re-running it
reproduces the same image bytes (sha256
`cb673280439d29d20dd914249deece9387e180991e3d0a27d3d4065f5e6bb3b7`).

## Run it

```sh
python3 main.py        # writes /output/entry.png
```

Headlines were verified against Just Security Early Edition, AP,
Reuters, Horizon and France 24 reporting from 25 Nov 2026.
