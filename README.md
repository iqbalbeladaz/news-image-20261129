[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/iqbalbeladaz/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/iqbalbeladaz/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Day — Sunday, 29 November 2026

My entry for the make.fun bounty `news-image-20261129` ("Sum up
29 November's world news in one image", $100 pool shared by the top 50).
The whole of Sunday 29 November 2026, set as a single 1024×1024
broadsheet page: a lead story, five more stories, the day in numbers,
and an "also today" band.

## How it is put together

- `generate.py` — an original Pillow renderer. It paints the page from
  nothing: a navy masthead with the date, one lead story with a drawn
  polling-station scene (Spanish flag, ballot box), four story cards in
  two columns, a wide Myanmar card, a "day in numbers" strip, and a dark
  "also today" band of one-line briefs. Run it and it writes `entry.png`.
- `entry.png` — the finished picture, 1024×1024, regenerated
  byte-for-byte by the script above.
- `main.ts` — the program the harness runs (Node 22, standard library
  only, no network). It simply delivers the picture to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output`.

## The day it covers

Six lead stories, each leading the Sunday 29 November 2026 news cycle:

1. Spain votes in a snap general election: 38.6 million voters choose
   all 350 seats in Congress, polls open 09:00–20:00 CET. Final polls
   put the centre-right PP ahead, with far-right Vox the likely
   kingmaker; 176 seats are needed for a majority.
2. Taiwan decides: the opposition KMT takes 11 of 22 mayor and county
   posts against 10 for the ruling DPP and one independent, keeping
   Taipei and New Taipei while the DPP flips Taichung and five more.
   Voters also pass the nuclear-power referendum, 62% to 38%
   (7,434,677 yes against 4,557,768 no).
3. A magnitude 5.0 earthquake — the strongest since 2014 — strikes off
   Manhattan Beach and rattles Los Angeles at 09:30, followed by
   dozens of aftershocks, the largest 4.5. Ceiling tiles fall at LAX;
   no major damage is reported.
4. In Israel, Netanyahu is reported willing to let former military chief
   Gadi Eisenkot serve first as prime minister in a proposed
   unity-government rotation — but the talks stall over the rotation
   and coalition terms.
5. Spain beats Britain 2–0 in Bologna to reach the Davis Cup final:
   Jodar beats Norrie 6–2, 7–5, then Alcaraz beats Fery 6–2, 6–1.
6. Witnesses report three days of airstrikes in Myanmar have killed
   about 60 people, including 21 at a wedding venue in Moe Bye — five
   of them children.

The day in numbers: 38.7M voters in Spain · 11 KMT posts in Taiwan ·
62% yes in the nuclear referendum · 5.0 magnitude in Los Angeles ·
2–0 Spain into the Davis Cup final · ~60 killed in Myanmar's
airstrikes. Also today: Costa Rica bars UN rapporteur Francesca
Albanese, Argentina loses its Sea Lion tribunal bid, the UK pensions
department confirms a cyberattack, a Yemen ship hijack ends with the
crew safe, and Hamas says Israel tried to kill Izz al-Din al-Hayya
in Gaza City.

Sources: Reuters, BBC, CNN, The Guardian, USGS.
