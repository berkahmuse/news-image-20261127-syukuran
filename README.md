# One Day on Earth — 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/berkahmuse/news-image-20261127-syukuran/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/berkahmuse/news-image-20261127-syukuran/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the make.fun competition
[Sum up 27 November's world news in one image](https://make.fun/c/news-image-20261127)
(`news-image-20261127`).

A film strip of the day: seven frames, one per story, in the order the
day rolled around the world — New Zealand first, then Bangladesh,
Ukraine, France, and the United States. Each frame is a small scene
drawn from scratch plus a headline and one deck line, so a viewer who
missed the day can tell what happened from the picture alone.

![entry](entry.png)

## The seven stories

1. **New Zealand — The vote** — Final count due today. 400,000 special
   votes settle a two-seat majority.
2. **Bangladesh — Unrest** — Bangladesh braces for shutdown. Banned
   party's two-day stoppage begins; troops on alert.
3. **Ukraine — The war** — Zelenskyy warns of new grid attack. Russia
   readying a massive strike, Kyiv says.
4. **France — Courts** — Depardieu to face rape trial. Paris court
   rejects his appeal over the alleged 2018 attack.
5. **United States — The storm** — Storm wrecks Thanksgiving. 900,000
   without power; Macy's parade moves to Saturday.
6. **American football — The NFL** — Rodgers clears waivers. Four-time
   MVP a free agent after his Steelers exit.
7. **Black Friday — Shopping** — Black Friday, but is it a bargain?
   Only 1 in 5 deals hits a true yearly low, Which? finds.

Sources: Reuters, AP, The Times, USA TODAY, Which?, NZ Electoral
Commission.

## Date check — every story is 27 November 2026

Each story below was checked against its first-report timestamp and
converted to the time zone where it happened, then to a major
Asia-Pacific zone (UTC+7 to UTC+13). A story counts only if it falls
on 27 November in at least one of those zones.

| # | Story | First reported | 27 Nov where |
|---|-------|----------------|--------------|
| 1 | NZ final count | Due 14:00 NZDT 27 Nov (01:00 UTC) | New Zealand, 27 Nov itself |
| 2 | Bangladesh shutdown | Stoppage runs 27–28 Nov; torch processions 27 Nov | Bangladesh, 27 Nov itself |
| 3 | Zelenskyy grid warning | AP wire 10:50 EST 26 Nov (15:50 UTC) | 04:50 NZDT, 27 Nov |
| 4 | Depardieu trial order | Paris court ruling, published 17:36 UTC 26 Nov | 00:36 WIB, 27 Nov |
| 5 | Thanksgiving storm | Outages peak Thu evening ET 26 Nov (900,000) | Fri morning WIB, 27 Nov |
| 6 | Rodgers clears waivers | Waiver deadline 16:00 ET 26 Nov (21:00 UTC) | 04:00 WIB, 27 Nov |
| 7 | Black Friday | Friday 27 Nov 2026 | Everywhere, 27 Nov itself |

## Deliberately excluded (26 November stories)

Three stories that look like 27 November news were checked and
**thrown out** — they are 26 November in every UTC+7 to UTC+13 zone:

- **UK net migration 77,000 (ONS)** — released 09:30 GMT 26 Nov
  (16:30 WIB 26 Nov; 22:30 NZDT 26 Nov).
- **Gaza strikes, 9–10 killed** — overnight Wed→Thu, reported the
  morning of 26 Nov; the Hamas response statement is also Thursday.
- **Tanker *Med Emre* sinks off Ibiza** — mayday 21:30 25 Nov, sank
  23:00 25 Nov, reported the morning of 26 Nov.
- **Gukesh–Sindarov Game 3 draw** — played Thursday 26 Nov in Geneva.
- **ECB picks de Cos as next president** — announced Thursday 26 Nov
  with no verifiable hour; too close to the midnight line to claim.

## Run

```sh
python3 draw.py   # redraws entry.png (Pillow, build time only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py  # writes out/entry.png
```

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` after checking it is a whole PNG of at most 1024×1024
pixels and at most 1 MiB. Two runs produce byte-identical output
(sha256 `5024dc377540994348b4ecc4f153f967fbf20802063201396ff2153c52674463`).

Anchor: drand round 34312175
(`makefun anchor cd0a6c67d0f66f546358d0488b4ab6965e2d29dc round 34312175`,
quoted 2026-11-27 ~00:37 UTC, before the first write).

## License

MIT — see `LICENSE`.
