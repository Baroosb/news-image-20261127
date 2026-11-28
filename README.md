# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Baroosb/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Baroosb/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image that sums up the world's news of Friday 27 November 2026: a broadsheet front page, "The World in One Day", with a giant serif date, a stat strip and region counts. Three illustrated lead stories — the IAEA's push for a repair truce at the Zaporizhzhia nuclear plant, Black Friday opening a forecast $1 trillion holiday season, and Duterte's ICC trial set to open at The Hague — then eight cards (the dollar near a 22-month peak, Tokyo inflation at a 16-month high, SAP weighing 10,000 job cuts, Australia bowled out for 108 in the Brisbane T20, gold, UK car output, the Christchurch Test and New Zealand's final election count: a hung parliament) and a sixteen-story digest of the rest of the day, from Johannesburg's new mayor and a Kenyan cult leader's conviction to a bankrupt Norwegian airline and a breached US Air Force cloud. Twenty-seven stories, each carrying its source and a confidence badge (OFFICIAL / REPORTED / CLAIM) on the page itself, and a date-check box naming Thursday's stories that were kept off the page. The picture is drawn by a Pillow program from a fact-checked story list; `main.py` copies the finished `entry.png` (1024×1024) to the output, byte for byte, and verifies the copy by SHA-256.

Every story was checked against its originating wire report before the build: only events that happened, or were first reported, on Friday 27 November 2026 in some time zone made the page. Thursday's biggest reports — the Islamabad defence meeting, Guinea-Bissau's election delay and the US Thanksgiving storm — are named in the date-check box as excluded; they are not Friday's news.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=5hnf181h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
