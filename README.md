# news-image-20261126 — The World Today (v2)

A program that writes one 1024×1024 newspaper front page summing up the
world's news of **Thursday, 26 November 2026** — five stories, one image.

Entry for the make.fun competition:
[news-image-20261126](https://make.fun/c/news-image-20261126)

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Efendiiii/news-image-20261126-v2/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Efendiiii/news-image-20261126-v2/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## The five stories (all 26 November 2026)

1. **Weather / U.S. (lead)** — Thanksgiving storm cuts power to nearly a
   million homes; the Macy's parade is postponed for the first time in
   its 100-year history, moved to Saturday; 2,000 flights delayed.
2. **Disaster / Cairo** — Death toll from the fuel-tanker fire rises to 31.
3. **War / Kyiv** — Russian missiles hit a shopping centre, 7 wounded;
   113 drones overnight; Zelenskyy warns a new mass strike is coming.
4. **Trade / Washington** — U.S. proposes tariffs on 14 economies,
   China capped at 20%; hearing set for 25 January.
5. **War / Gaza** — Toll rises to 10 as strikes continue a third straight
   night despite the ceasefire.

## How it works

`main.py` is standard-library only: it copies the poster `entry.png`
(1024×1024, under 1 MiB) that ships in this repository to
`/output/entry.png`, then verifies the copy is a real PNG of the
expected size. The poster itself was drawn fresh for this day's news
with Pillow and DejaVu fonts — masthead, a big lead story with a storm
illustration, and four story cards with small pictograms.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

No network is used. Two runs write identical bytes.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=4fxfm1jz&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
