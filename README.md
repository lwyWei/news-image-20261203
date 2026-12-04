# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lwyWei/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lwyWei/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

The World — 3 December 2026: a one-page newspaper front page that sums up Thursday 3 December 2026 in a single 1024×1024 image. A tanker explodes on a mine leaving the Strait of Hormuz, a Russian strike hits a Kyiv shopping centre, Eisenkot's bid to unseat Netanyahu is back on track, the Nobel Peace Prize panel chief is removed, the UN confirms the strongest El Niño on record, and Nvidia's Jensen Huang faces the US Senate — plus the day's briefs, from the Denmark–France nuclear pact to the Epstein files vote.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the finished front page, `entry.png`, into the output folder. Run it twice and the two copies are byte-identical.

## The stories on the page

All six main stories are events of 3 December 2026, or were first reported that day:

1. **Tanker explodes on a mine leaving Hormuz** — Iran's Revolutionary Guard navy says an oil tanker exploded and caught fire after striking a sea mine on the strait's "unauthorised southern route", leaving covertly under US military aircraft cover. The third tanker mined near Hormuz in under a week.
2. **Russian strike hits Kyiv shopping centre** — at least four people killed in the Obolon district, mayor Vitali Klitschko confirms; drones killed at least six more around the capital and injured 53.
3. **Eisenkot back on track to unseat Netanyahu** — allied lawmakers defy their party leader's refusal of a coalition that depends on Israel's main Arab factions.
4. **Nobel Peace Prize panel chief removed** — Jørgen Watne Frydnes is removed by Norway's governing Labour party, two years into his chairmanship.
5. **El Niño now the strongest on record** — the UN's World Meteorological Organization confirms this year's El Niño is the strongest since records began in the 1950s, and is near-certain to persist through March 2027.
6. **Nvidia chief Huang grilled by US Senate** — Jensen Huang testifies publicly before the Senate Banking Committee over the company's China ties and AI chips; US stocks finish mixed after the hearing.

In brief: Denmark's Frederiksen meets Macron to sign a nuclear deterrence pact; the Senate votes unanimously to compel release of the Epstein files; the Supreme Court signals scepticism of state AR-15 bans; Houthi missile debris hits a Riyadh office tower, injuring four; Nepal declares nearly 4,000 missing since August's floods legally dead; India's Parliament passes the delimitation package.

## How it works

The front page was laid out as a single HTML page (Georgia serif, broadsheet rules, one drawn tanker-and-mine motif), screenshotted at 1600×1600, and downscaled to 1024×1024 with PIL's LANCZOS filter. `entry.png` is 662,775 bytes — inside the 1 MiB limit. The image is checked by eye at 1024×1024 before it ships. The screenshot was taken with a small CDP helper driving the machine's headless Chromium; the render source is not part of the entry.

## Test it

```sh
mkdir -p /tmp/out1 /tmp/out2
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.png /tmp/out2/entry.png entry.png
```

The three hashes match, and the output file is readable by everyone (mode 0644).

## Limitations

Dates on the page follow the competition's rule: events that happened, or were first reported, on 3 December 2026 in any time zone. The Nepal flood declaration and the German embassy damage were reported in the 3 December morning editions; the Supreme Court arguments and the Senate's Epstein-files vote are dated to the day's reporting.

---

<sub>Entered on [make.fun](https://make.fun/?ref=08qhw512&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
