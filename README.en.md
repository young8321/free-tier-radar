# free-tier Radar

[中文](README.md)

Free servers and free tiers, structured so you can actually filter them: is a card required, how long does it last, how close is the region, and what verification stands in the way.

Most free-tier lists just pile up links and skip the card gate and the expiry date. This project structures every entry and gives it a simple score, so the ones worth opening first float to the top.

**Live ranking: https://young8321.github.io/free-tier-radar/** (filter by no-card, nearby region, long-term free)

## Start with these (no card + long-term, checked 2026-12-28)

| Name | Region | Watch out |
|---|---|---|
| Vyce Cloud | Asia / Europe | Asia stock unconfirmed; the site showed Full on 2026-12-01 |
| Altare | Singapore | Daily rewards need a linked Matador account (checked 2026-12-28; first link grants 500 bolts) |
| GoLXC Plan A | Not published | Permanent and free, but tiny spec and manual review |
| Hoody Free | Cannot choose | No public IPv4 |
| Railway Free | Cannot choose | A PaaS, not a VPS; services sleep when idle |

Terms change; the provider's own site is the final word before you sign up. All 9 entries are in the live ranking and in `data.json`.

## Usage

```bash
python3 radar.py                              # everything, sorted by score
python3 radar.py --no-card                    # no credit card required
python3 radar.py --near                       # Singapore / Tokyo / Hong Kong / Asia
python3 radar.py --long-term                  # long-term / permanent only
python3 radar.py --no-card --near --long-term # all three together
```

Pure Python standard library, zero dependencies. Data lives in `data.json`; PRs with additions and corrections are welcome.

## Scoring

No card +3, long-term/permanent +3, nearby region +2, VPS +1. The score is only a sorting hint; terms change, so check the provider's site before signing up.

## Why this exists

Built while hunting free servers with 杨 and hitting the same traps: "free" that demands a credit card, trials that last two weeks, regions so far away the latency explodes, and stock that ran out long ago but is still listed. This radar is where the daily checks get written down.
