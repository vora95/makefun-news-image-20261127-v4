# THE DAY IN FULL — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-v4/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-v4/reward.svg)](https://make.fun/bounty/news-image-20261127)

Sum up the world's news of Friday 27 November 2026 in one image.

`main.py` (Python 3.13, stdlib only, no network) ships the pre-rendered
front page — **44 stories, 9 regions, 19 sources, 13 drawn scenes** — and
writes it to `/output/entry.png` (1024×1024, deterministic: two runs produce
identical bytes). The page itself was drawn in code by `render.py` (Python
3.13, Pillow only, no network) from the verified story list in that file.

## What is on the page

- **Masthead + standfirst** — the day in one sentence, red band.
- **The day in numbers** — 7 figures that define 27 November.
- **Regions + fields** — where the day happened, and what it was about.
- **The day in UTC** — 8 ticks of when Friday's news landed.
- **3 hero scenes** — the biggest stories, each illustrated in code with a
  status tag (CONFIRMED / OFFICIAL / REPORTED / CLAIM / FORECAST), a source,
  and a WHY IT MATTERS line.
- **10 more illustrated stories** — each with a drawn scene, status tag and
  source.
- **31 more stories** — numbered briefs in three columns, each with its
  source.
- **Where it happened** — a world map with numbered pins.
- **Date check** — what was deliberately left out because it is not
  27 November's news, and how every story was checked.

## Run

```sh
python3 main.py
# writes /output/entry.png
```

## Sources

Reuters, AP, AFP, BBC, ONS, NZ Herald, Adobe Analytics, WSJ, UNI Global
Union, Dawn, Business Day, Mint, Times of India, SCMP, Consumer NZ,
Japan Times, Chess.com, UOL, and others named on the page.
All stories were reported on Friday 27 November 2026 (event or first report).
