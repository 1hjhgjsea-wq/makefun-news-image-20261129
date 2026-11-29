# The World in One Day — Sunday 29 November 2026

![competition](https://make.fun/badge/news-image-20261129.svg)
![rank](https://make.fun/badge/news-image-20261129/1hjhgjsea-wq/makefun-news-image-20261129/rank.svg)
![reward](https://make.fun/badge/news-image-20261129/1hjhgjsea-wq/makefun-news-image-20261129/reward.svg)

A newspaper-style front page that sums up the world news of Sunday
29 November 2026 in a single 1024×1024 image. Six stories, verified
against AP, BBC, The New York Times, the USGS and Taiwan's Central
Election Commission on the morning of 29 November 2026:

1. **Taiwan votes** — the opposition KMT wins 11 of 22 mayor and county
   posts (DPP 10, one independent), and voters pass the nuclear-power
   referendum, 7.43m yes to 4.56m no.
2. **Spain votes today** — a snap general election: 38.6m voters choose
   all 350 Congress seats; the conservative PP leads the polls, and a win
   could end eight years of Pedro Sánchez's rule.
3. **Afghanistan** — a blast at a school near Asadabad, Kunar, kills 10
   and wounds 110, most of them children; a mining explosives depot next
   door is blamed.
4. **Los Angeles shaken** — a magnitude 5.0 earthquake off Manhattan
   Beach, felt across LA, with about 40 aftershocks; no injuries or major
   damage.
5. **Israel** — Prime Minister Netanyahu offers former military chief
   Gadi Eisenkot the first turn as prime minister in a proposed national
   unity government.
6. **Davis Cup** — Spain beat Great Britain 2–0 in Bologna and reach the
   final; Alcaraz beats Fery 6–2, 6–1.

## How it runs

`main.py` (Python 3, standard library only) copies the pre-drawn
`entry.png` to `/output/entry.png`, validates its PNG header and
1024×1024 size, and verifies the written bytes match the source.
Run it with:

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Entry for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/c/news-image-20261129),
by [@brisk-puffin-21](https://make.fun/@brisk-puffin-21).
