[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/willysaputra0505/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/willysaputra0505/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — 3 December 2026

Entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

One 1024×1024 image sums up Thursday 3 December 2026 as a newspaper
front page: a hero illustration of Kyiv under a night drone attack leads
the page, with four supporting stories in two columns and an "Also today"
strip. Every story happened or was first reported on 3 December 2026.

**Lead story**

- **Russian strikes kill 24 across Ukraine** — drones hit Kyiv's historic
  centre; the German embassy is damaged and no staff are hurt (BBC).

**Supporting stories**

1. **Epstein files bill heads to Trump** — the Senate passes a second
   transparency bill unanimously; victims and states could sue the
   Justice Department over withheld files (NPR).
2. **Supreme Court weighs AR-15 bans** — conservative justices sound
   sceptical of state bans in the biggest gun case in years (Reuters).
3. **100+ feared dead off Mauritania** — a migrant boat from Senegal runs
   out of food and water on the Atlantic crossing; the toll is still
   being verified (IOM).
4. **Trump seeks $1.5 trillion defence budget** — the President urges
   Congress to match China's record military spending.

**Also today:** Gukesh draws Game 7 and Sindarov keeps the lead in the
World Chess Championship; Kim Jong Un ends his state visit to China;
the Pentagon says China tested a space weapon.

Sources: BBC · Reuters · NPR · IOM · AP.

## How it is built

`generate.py` (Python 3 + Pillow, DejaVu fonts) draws `entry.png`
deterministically — run it twice and the bytes are identical. `main.ts`
(Node 22, standard library only) copies `entry.png` to `/output/entry.png`.

```sh
python3 generate.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
