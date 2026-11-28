# The World in One Day — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b6-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b6-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

A one-page newspaper front page summing up the world's news of
**Friday 27 November 2026** — 38 stories across 6 regions, drawn
as 15 illustrated scenes plus a dotted world map with numbered pins.
Every fact is dated to 27 November 2026 unless the page says otherwise;
stories from earlier days appear only in the DATE CHECK box, never as
that day's news.

## The day in three headlines

1. **Russia fires 155 drones at Ukraine in one night** — 83 jet-powered
   Shaheds; 110 shot down, 27 sites hit; power and rail struck in
   9 regions; Kyiv halts power exports.
2. **China stocks jump 4.2%** — the biggest one-day rally in two years.
3. **New Zealand parliament hangs at 65–65** — the official count
   leaves neither bloc able to govern (66 needed); Opportunity's
   7 seats make it kingmaker.

Below the heroes: the EU summit ending with no budget deal and no
€45bn Ukraine loan, Hormuz tension lifting Brent to $97.71, the
Mecca defence pact, Ebola passing 12,000 cases in Congo, Nvidia's
Blackwell chips found in China, the Thanksgiving storm cutting power
to ~1m Americans, a mystery drone over Latvia, Ukraine's strike back
at Yefremov, 2,000 migrants reaching the Canary Islands, the Crimea
blackout, the Houthi strike on the Aramco refinery at Jazan
(Thu 26 Nov) and the Gaza strikes that killed 10 (Thu 26 Nov) —
plus 23 more stories in the ALSO column.

## How to read it

- **Strip of 6 numbers** under the date: 155 drones · €45bn loan
  blocked · 24/27 backed the loan · +4.2% China stocks ·
  5,904 Ebola deaths · ~1m without power.
- **Region bar** counts every story: Europe 21 · Asia-Pacific 8 ·
  Middle East 4 · Americas 3 · Africa 1 · Tech 1.
- **THE DAY IN UTC** traces the day from the overnight drone launch
  to the BBC airing the Zelenskyy interview in the evening.
- **Pin numbers on the map match story numbers** on the page.
- **DATE CHECK** (red box) lists stories deliberately left out because
  they are not 27 November news — the IRGC Hormuz mine claim
  (25–26 Nov), the Australia–Solomon pact (25 Nov), UK energy prices
  +26% (25 Nov), NATO AWACS (23 Nov), the COP31 collapse (22 Nov)
  and the postponed Macy's parade (25 Nov) — plus what has not
  happened yet: the COP31 final vote and the EU budget summit
  of 17–18 December.
- **HOW SURE** explains the badges on every story: OFFICIAL means an
  authority said it, C means 2+ outlets confirmed it, R means one
  outlet reported it, CL means one side claimed it, unverified.

## How it is built

- `gen.py` — draws `entry.png` (1024×1024, PIL) at build time, and
  asserts the layout rules as it renders: the date is the largest
  text on the page, every card carries a drawn scene of at least
  40% of its height, the map is dotted tan (never a green schematic),
  every pin sits on the city it names, and the page holds 38 stories.
- `main.py` — standard library only; copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR`. No network, no third-party packages.
- `entry.png` — the rendered front page.

Run it:

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.
