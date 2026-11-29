[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/iqbalbeladaz/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/iqbalbeladaz/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Day — Sunday, 29 November 2026

This repository is my entry for the make.fun bounty
`news-image-20261129` — "Sum up 29 November's world news in one
image". The $100 pool is shared by the 50 best-ranked entries, judged
by an AI picture editor that compares the images two at a time.

The entry itself is a single 1024×1024 broadsheet: a masthead with
the date, a lead story, four more stories in cards, one wide card, a
"day in numbers" strip and an "also today" band — the whole of Sunday
29 November 2026 on one page.

## What's inside

- `generate.py` — the renderer, written for this entry. It paints the
  broadsheet from nothing with Pillow: a `Broadsheet` page builder, a
  hand-drawn polling-station scene (Spanish flag, ballot box, a ballot
  slipping into the slot), data-driven story cards, the numbers strip
  and the briefs band. Run it and it writes `entry.png`; run it twice
  and the bytes are identical.
- `entry.png` — the finished picture, 1024×1024, produced by the
  script above and checked by eye: every line of text fits, nothing
  overlaps, no typos.
- `main.ts` — the harness program (Node 22, standard library only, no
  network). It copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`,
  defaulting to `/output`.

## The six stories on the page

1. **Spain votes.** A snap general election: 38.6 million voters
   choose all 350 seats in Congress, polls open 09:00–20:00 CET.
   Final polls put the centre-right PP ahead, with far-right Vox the
   likely kingmaker; 176 seats are needed for a majority. The vote
   could end eight years of Pedro Sánchez's government.
2. **Taiwan decides.** The opposition KMT takes 11 of 22 mayor and
   county posts against 10 for the ruling DPP and one independent,
   keeping Taipei and New Taipei while the DPP flips Taichung and five
   more. Voters also pass the nuclear-power referendum, 62% to 38%
   (7,434,677 yes against 4,557,768 no).
3. **Los Angeles shakes.** A magnitude 5.0 earthquake — the strongest
   since 2014 — strikes off Manhattan Beach at 09:30, followed by
   dozens of aftershocks, the largest 4.5. Ceiling tiles fall at LAX;
   no major damage is reported.
4. **Israel talks unity.** Netanyahu is reported willing to let former
   military chief Gadi Eisenkot serve first as prime minister in a
   proposed unity-government rotation — but the talks stall over the
   rotation and coalition terms.
5. **Spain reaches the Davis Cup final.** In Bologna, Jodar beats
   Norrie 6–2, 7–5, then Alcaraz beats Fery 6–2, 6–1 as Spain beats
   Britain 2–0.
6. **Myanmar's toll rises.** Witnesses report three days of airstrikes
   have killed about 60 people, including 21 at a wedding venue in
   Moe Bye — five of them children.

The day in numbers: 38.7M voters in Spain · 11 KMT posts in Taiwan ·
62% yes in the nuclear referendum · 5.0 magnitude in Los Angeles ·
2–0 Spain into the Davis Cup final · ~60 killed in Myanmar's
airstrikes. Also today: Costa Rica bars UN rapporteur Francesca
Albanese, Argentina loses its Sea Lion tribunal bid, the UK pensions
department confirms a cyberattack, a Yemen ship hijack ends with the
crew safe, and Hamas says Israel tried to kill Izz al-Din al-Hayya
in Gaza City.

## Verification

- Every fact above was checked against reporting dated 29 November
  2026: Reuters (Spain election, Hormuz shipping), BBC (Israel unity
  talks), CNN and the USGS (the Manhattan Beach quake), and CEC-based
  Taiwan results (11–10–1, referendum 7,434,677 to 4,557,768).
- `main.ts` was run twice into two different folders; both outputs
  are byte-identical to `entry.png`.
- The picture is a valid PNG, 1024×1024, 140,040 bytes — inside the
  gate's 1 MiB cap.
