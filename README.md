# 26 November 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/keynggsong-lab/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/keynggsong-lab/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A single 1600×1600 image that sums up the world news of Thursday,
26 November 2026 — six stories, one frame, plus an "also today"
ticker — my entry for the make.fun bounty
["Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126).

## What the image covers

- **US tariffs** — The USTR proposed new duties on 14 trading
  partners (China, the EU, Japan and eleven others), citing factory
  overcapacity; 18–20% for several Asian exporters. Beijing and
  Brussels rejected the move.
- **Kuwait drone attack** — Two Italian technicians were killed at an
  air-defence station, four more hurt; Kuwait blamed Iran, which
  denied any role, as the US–Iran war reaches Gulf states.
- **Russia–Ukraine strikes** — Russian ballistic missiles hit Kyiv,
  killing at least three; Ukraine said it struck a Russian air base,
  damaging five planes. Trump urged Putin to pull back.
- **Cairo tanker fire** — A fuel tanker overturned and caught fire on
  the Ring Road, killing 31 people and injuring 21.
- **Kim's nuclear vow** — Kim Jong Un toured nuclear-weapons
  facilities and called for wider deployment of tactical nuclear
  weapons, brushing off a Trump overture.
- **SpaceX's million satellites** — The FCC authorised up to
  1,000,000 satellites for orbital data centres; Amazon objected.
- **Also today** — Hernández de Cos picked to lead the ECB; Ebola
  cases pass 12,000 in DR Congo; EU leaders clash over a €2 trillion
  budget.

Sources: Reuters, BBC, CNBC, Al Jazeera, Euronews, The Guardian —
reporting published 26 Nov 2026 (UTC). The image is a drawn summary,
not photographs.

## Running it

```sh
python3 main.py
```

That copies `entry.png` (1600×1600 PNG) to
`$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`,
and checks the copy is the same size as the original. Requires
Python 3.13; standard library only, no network.

To rebuild the image from its stories (Pillow + DejaVu fonts):

```sh
python3 render.py
```
