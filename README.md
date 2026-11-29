# World News Poster: Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/vansouthrace/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/vansouthrace/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image that sums up the world news of **Sunday, 29 November 2026**,
built for the [make.fun bounty](https://make.fun/c/news-image-20261129)
"Sum up 29 November's world news in one image" ($100 pot, 1st $20).

## The image

A newspaper-style poster, drawn programmatically with Pillow
(`render.py`, no borrowed photos): a big date header and six panels,
one per story, each with a simple drawn illustration and a short headline.

| Panel | Story |
|-------|-------|
| Spain | Snap general election: 38.7m voters decide 350 seats |
| Taiwan | KMT wins local polls; nuclear referendum passes with 62% yes |
| Afghanistan | School blast in Kunar kills 10, hurts 110, most of them children |
| California, USA | Magnitude 5.0 quake off the coast, felt across Los Angeles |
| Israel | Netanyahu offers rival Eisenkot first turn as PM in a unity deal |
| Sport | Spain beat Great Britain 2-0 to reach the Davis Cup final |

Sources: Reuters, BBC, The New York Times, The Hindu. All six stories
were first reported on 29 November 2026 (in time zones ahead of UTC, or
as overnight developments reported that morning); nothing in the image
is from an earlier day, and nothing is invented or hyped.

## How it works

`main.ts` (Node 22, stdlib only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (default `/output`). The image itself is rendered
by `render.py` and shipped in the repo, so the program runs with no
network and writes the same bytes on every run.

```sh
python3 render.py          # regenerate entry.png (1024x1024, <= 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
