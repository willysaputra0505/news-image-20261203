[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/willysaputra0505/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/willysaputra0505/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — 3 December 2026 (full-day edition)

Entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

One 1024×1024 image sums up Thursday 3 December 2026 as a newspaper
front page, refreshed for the full day: a hero illustration of Kyiv under
a night drone attack leads the page, with three supporting stories and
"The Day in Brief" — 41 more audited world stories, for **45 audited
world stories in total** (the pattern of the 29 November winner: "45
audited world stories, sources and status on every story"). Every story
carries its source and a status dot (green = confirmed, amber =
developing). Every story happened or was first reported on 3 December 2026.

**Lead story**

- **Kyiv hit for a third straight day** — Russian drones kill 6 and
  injure 53 around the capital; a missile hits a shopping centre in
  Obolon and the city declares a day of mourning (Reuters · BBC).

**Supporting stories**

1. **Epstein files bill heads to Trump** — the Senate passes a second
   transparency bill unanimously; victims and states could sue the
   Justice Department over withheld files (NPR).
2. **Tanker explodes on a mine off Hormuz** — the IRGC says the vessel
   took an unauthorised route out of the strait under US air cover
   (Reuters).
3. **Eisenkot back on track in Israel** — Bennett's partners break with
   him and will negotiate directly to unseat Netanyahu (Reuters).

**The Day in Brief (41 more):** Ukraine hits the Taneco refinery in
Tatarstan; Russia says 918 Ukrainian drones shot down; Germany summons
Russia's envoy over the embassy; Pistorius rebukes Putin in Russian;
Zelensky pleads for air defences; Russia hits two arms cargo ships;
Kharkiv strike injures nine; Zaporizhzhia toll rises; Moscow summons UK
and French envoys over a "fake" call; EU tightens visa curbs for
Russians; Denmark and France sign a nuclear-deterrence pact; twelve
children brought home from occupied land; Canada says "fatigue is not an
option" on Ukraine; Gaza force could deploy 500 troops in 60 days; Gaza
storms flood 20,000+ tents; Houthi strike kills Syria's navy chief and
three officers; Houthi debris hits a Riyadh tower; Army review on the
Kuwait attack; Treasury cuts off UBL's UAE branches; Nvidia chips
trained Iran-linked satellite AI; UK probes a suspected AI attack on
pensions; Nobel committee head removed, a first in 125 years; Nepal
floods: 4,000 missing confirmed dead; WMO confirms the strongest El Niño
since records began; Vatican review faults the Church on abuse
survivors; Trump seeks a $1.5 trillion defence budget; Supreme Court
divided over AR-15 bans; Nvidia's Huang to face a Senate panel on China;
Nvidia lawyer's account contradicts Huang; Russia launches 16 Rassvet
satellites; EU challenges Meta over fraudulent ads; California sues
Kalshi as illegal gambling; Ohio recount flips a race on 2,500 missed
ballots; Bitcoin falls about 10% to $53,634; Spotify Wrapped names Bad
Bunny top artist a fifth time; ex-ICE chief on White House pressure;
Google launches Gemini 4 Live; 100+ feared dead as a migrant boat sinks
off Mauritania; China unveils a single-engine stealth fighter; Gukesh
draws Game 7 and Sindarov keeps the chess lead; Kim Jong Un ends his
state visit to China.

Sources: Reuters · BBC · AP · NPR · Al Jazeera · SCMP · IOM · WMO · CNBC · CNN · The Hill.

## How it is built

`generate.py` (Python 3 + Pillow, DejaVu fonts) draws `entry.png`
deterministically — run it twice and the bytes are identical. `main.ts`
(Node 22, standard library only) copies `entry.png` to `/output/entry.png`,
creating the output directory first and verifying the copy by size and by
SHA-256 digest.

```sh
python3 generate.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
