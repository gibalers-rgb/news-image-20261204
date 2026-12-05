# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/gibalers-rgb/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/gibalers-rgb/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**The World in One Day** — a single front-page image summing up the world news
of **Friday 4 December 2026**, built for make.fun's "Sum up 4 December's
world news in one image" bounty. Five real stories from that day, drawn as a
clean front page with a clear masthead date and short, legible captions, so a
viewer who missed the day can tell what happened from the image alone.

## The stories in the image

1. **DOJ subpoenas Nvidia** — the US Justice Department issues a subpoena in
   an alleged AI chip smuggling probe as CEO Jensen Huang is grilled by the
   Senate Banking Committee; senators say he endangered US national security.
   Sources: Reuters world news summary, 4 Dec 2026; Devdiscourse/Reuters.
2. **UAE quits the Sudan Quad** — the UAE withdraws from the four-nation group
   mediating Sudan's war with immediate effect, saying its vision of an
   immediate unconditional ceasefire lacked consensus; Sudan's government
   welcomes the exit. Sources: UAE Ministry of Foreign Affairs, 2 Dec 2026;
   AFP via Balitang Marino, 3 Dec 2026; PANA, 3 Dec 2026.
3. **UN seeks $2.8bn as famine threatens the Horn of Africa** — the UN appeals
   for $2.8 billion and warns the strongest El Niño on record is set to peak
   in December–January. Sources: Jagran Josh school assembly brief, 4 Dec 2026;
   PANA, 3 Dec 2026.
4. **India passes three bills on women's quota and delimitation** — Parliament
   passes the Constitution (132nd Amendment) Bill, the Delimitation Bill and
   the Union Territories Laws (Amendment) Bill; Rajya Sabha adjourns sine die.
   Sources: Jagran Josh, 4 Dec 2026; The Daily Jagran, 4 Dec 2026.
5. **Gaza winter storm kills a child** — a winter storm kills a five-year-old
   child and damages the shelters of about 5,000 displaced families.
   Source: Joy of Green global news digest, 4 Dec 2026.

Also noted in the footer: a magnitude 5.5 earthquake hits Turkey's Çorum
province; world chess champion D Gukesh draws Game 7 in Geneva; the Fort Hood
shooter's execution is set for 5 December.

Deliberately left out: the AI-assisted Riemann Hypothesis proof — the Clay
Institute story was published on 2 December, not the 4th — and the Kyiv
shopping-mall strike of 3 December, which was already the previous day's news.

## How the program works

`main.ts` (Node 22, standard library only) copies the image `entry.png` —
drawn programmatically with PIL (`draw.py`, flat vector-style panels and large
type, so every label stays sharp and legible) — byte for byte to
`/output/entry.png`. It takes no input, uses no network, and writes the same
bytes on every run. A failed validation is fatal: the program prints why and
exits 1 without copying, so a bad source can never silently produce an output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Layout

| File | What it holds |
| --- | --- |
| `main.ts` | The entrypoint: copies `entry.png` to `/output/entry.png` |
| `entry.png` | The front-page image, 1024×1024 px |
| `draw.py` | The program that drew `entry.png` (kept for transparency) |
| `LICENSE` | MIT |
| `.makefun/owner.json` | Claim file for the entrant's wallet |

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
