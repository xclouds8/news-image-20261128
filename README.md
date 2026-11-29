# Ivy World Frontpage — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/xclouds8/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/xclouds8/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for the make.fun bounty **news-image-20261128** — "Sum up 28 November's
world news in one image". [See the bounty page](https://make.fun/bounty/news-image-20261128).

- Account: [@xcloudss](https://make.fun/u/xcloudss)
- Reward: $100 USDC total, 50 paid places, $20 for 1st place
- Entries close: 30 Nov 2026, 07:00 WIB (2026-11-30T00:00:00Z)
- Entry image: `world-news-28-nov-2026.png` (1024×1024 PNG, 185,539 bytes,
  SHA-256 `fab1808db5159561fa840df5d89fc4598c2a8a750ae82bfe6fe962bfff4f2a59`)
  — v12 broadsheet (29 Nov 2026): same 38 stories as v11, with all 27
  ALSO ON headlines rewritten as past-tense outcome sentences and a
  status legend on the map label line — 11 lead cards in 4 rows,
  key-numbers strip, pinned world map with
  11 pins, compact ALSO ON list for the other 27 stories. Two new scene
  keys (radar for the Saab order, server for the Donghae AI hub).
  v5 (29 Nov 2026): 38 stories, every region 3–6, all 19 fields; nine
  story swaps vs v4 (Kamchatka M6.7, Donghae AI hub, Brentford 4-0 as new
  lead #3, Tbilisi march, Crete migrants, Saab €450m radar order, Samsour
  retaken, Bethlehem Christmas in; Albania, France march, Alaves, Eisenkot,
  Gachagua, P7.2T budget, Deepam, Shanghai chips, Falcon 9 out); DATE CHECK
  now names the excluded near-miss stories (Uganda Ebola trial, Peru
  helicopter crash); masthead/footer field counts fixed 18 → 19. v4
  (29 Nov 2026): 38 stories, every region 3–6, all 19 fields; v3
  (36 stories) lost to v2 on both mock judges (GLM 0.30, Claude 0.40)
  for reduced breadth, so West Bank + Argentina–Brazil are back and
  Hockey replaces DMK in South Asia (keeps courts, all 19 fields).
  Lead 2 headline now reads FIRST WOMAN / WINS PREMIERSHIP — names the
  office and is accurate (Claude called v3's "WINS VICTORIA" ambiguous
  and v2's "VIC PREMIER" factually wrong). Map land and region balance
  from v3 are kept. v3: lead 2 headline FIRST WOMAN / WINS VICTORIA;
  the map draws real land (continents on a sea fill, ported from the
  27 Nov entry); new stories: Saudi coalition hits back, Guatemala
  drought, Peter Cain quits Canberra Liberals. v2: Macy's headline
  DELAYED; Black Friday $13.1B replaces the college-football score;
  Afghan blast pinned to Asadabad. v1: full-day UTC timeline
  (00:01–19:52), three new drawn scenes (trophy, pitch, car), wire set
  gains Bloomberg / EFE / ANI / Particle, lead source lines drop the
  redundant " · no stake" suffix when they would overflow.
- Entrypoint: `main.py` — run `python3 main.py` (standard library only);
  it copies the image to `/output/entry.png` (falls back to `./output/`).

## The front page

One newspaper front page, **38 numbered stories in 10 regions and 19 fields**,
every story with a named source, a place, a date **and** a claim status (CONFIRMED / REPORTED /
OFFICIAL / CLAIMED), a UTC timeline on a true 00–24 scale, 13 drawn scenes in two rows (7+6),
3 large lead cards with two-line 26pt headlines, a pinned world map whose 13 numbered pins are exactly the 13 scene numbers, and a DATE CHECK
footer that states the exclusion of earlier-day events. Every source line
carries provenance ("1st-hand" for a named source, "via {outlet}" for a wire
relay) and "no stake" where the source has no stake in the claim; the DATE
CHECK states that each story shows provenance, source, date, location and
motivation.

**Lead:** the Houthis claim strikes on Riyadh airport, a Jazan refinery and
power stations; Jess Wilson becomes Victoria's first woman premier;
Palmeiras win the Libertadores.

**Europe (5):** Albania clashes in Tirana; Spain calls a snap election;
Russia downs a record 1,246 drones; 44,500 march in France; Alavés
stun Real Madrid 2-1.

**Middle East (4):** Houthis claim Riyadh strikes; Netanyahu offers
Eisenkot the top job; a Gaza clinic strike kills two MSF workers;
masked settlers attack workers in the West Bank.

**East & Southeast Asia (3):** Myanmar strikes kill dozens; the KMT holds
Taipei; the Philippines Senate passes a P7.2-trillion budget.

**South Asia (4):** an Afghan blast kills 10 pupils; Rahul Gandhi slams the
850-seat plan; the Deepam is lit in Madurai; the Supreme Court clears
Hockey India elections.

**Africa (3):** Somalia says strikes killed two commanders; Mbeki warns the
ANC at a funeral; Gachagua endorses Sifuna.

**Gulf (3):** a ship is hijacked in the Gulf of Aden; Russell takes Qatar
pole; the Saudi-led coalition hits back at the Houthis.

**Central America (3):** Albanese leaves Costa Rica; a Honduras bus crash
kills 9; drought bites in Guatemala.

**South America (4):** floods kill 34 in Ecuador; a tribunal backs
Falklands oil; Palmeiras win the Libertadores; former diplomats demand
an apology in the Argentina–Brazil row.

**Oceania (3):** the Coalition wins Victoria; Australia drop Lyon;
Peter Cain quits the Canberra Liberals.

**North America (6):** Bitcoin slips below $60,000; a M5.0 quake shakes Los
Angeles; the 100th Macy's parade marches (delayed by weather); Black
Friday online sales hit a record $13.1B;
banned Blackwell chips surface in Shanghai; a
Falcon 9 rolls out for the ISS run.

## Verification

- Generator run twice writes identical bytes (SHA-256 above).
- `main.py` run twice writes an identical `/output/entry.png`.
- 38 stories, 10 regions, 19 fields, 11 lead cards, 27 also-on, 11 pins,
  8 timeline slots; also-on list bottom 932 of 934; closest map pins
  26.3px apart.
- Status: CONFIRMED 11, REPORTED 16, OFFICIAL 8, CLAIMED 3; flagged
  (source has a stake): 5.
- All 19 text contrast pairs pass (worst 5.38:1); readable at 512px and
  300px.
- Per-story evidence: see [SOURCES.md](SOURCES.md). Build log:
  `news-image-20261128-work/BUILD-REPORT.md` (in the coordinator's
  workspace, not this repo).
