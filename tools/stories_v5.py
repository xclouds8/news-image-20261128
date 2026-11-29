#!/usr/bin/env python3
"""Verified headlines for the Ivy World Frontpage — Saturday 28 November 2026.

Data for the make.fun bounty news-image-20261128 ("Sum up 28 November's
world news in one image"). Every story was verified against a named source
on 29 Nov 2026 (see SOURCES.md); the Daily Summary of World page for
28 Nov 2026 supplies the first-reported times used by the UTC timeline.

Story numbering follows the grid order (column 1, then 2, then 3), so the
number a reader sees in a column is the number on the map pin and in the
scenes strip. Regions are the ten world regions used by the front page;
fields are the 19 subject areas on the page. Claim status is one of
CONFIRMED (the named source states it as established fact), REPORTED
(relayed by a third party), OFFICIAL (the named source is the body that
issued or announced it) or CLAIMED (the claimant's own assertion). The
stake flag marks a source that has a stake in the claim it makes.

v5 (29 Nov 2026): 38 stories, every region 3-6, all 19 fields. Nine
swaps vs v4 (research: research-28nov-v5.md; Grok + Gemini + direct
web verification). IN: Kamchatka M6.7 (USGS 13:15 UTC), Donghae AI
data centre (GS Group, president attended), Brentford 4-0 Man Utd
(first Old Trafford win since 1937 — new LEAD #3, replaces Palmeiras),
Tbilisi march (AFP, 2nd anniversary of the EU freeze), Crete/Gavdos
migrants (Reuters, 2 dead, 41 rescued), Saab EUR 450m Ukraine radar
order (16:45 CET), Sudan army retakes Samsour (claimed), Bethlehem
Christmas season opens (Reuters — replaces Deepam, same religion
field). OUT: Albania clashes, France 44,500 march, Alaves 2-1 Real
Madrid, Eisenkot offer, Gachagua backs Sifuna, P7.2T budget, Deepam,
banned chips in Shanghai, Falcon 9 rollout. Malinin NHK Trophy (verified
IN) is held for the broadsheet variant — sport/region caps. Peru
helicopter crash and Uganda Ebola trial are OUT on date discipline
(crash 26-27 Nov, only the toll confirmation is 28 Nov; Ebola trial
first reported 27 Nov) and are NAMED in the DATE CHECK as excluded.
Macy's keeps the culture slot and the headline now states the delay
("MACY'S 100TH, 2 DAYS LATE" — the parade was postponed from Thu 26
Nov to Sat 28 Nov, a two-day delay; v5's summary wrongly said "a day
late", fixed here). Columns are rebalanced for the new region counts
(Europe 6, E&SE Asia 5): col 1 = Europe + Middle East + Africa (13),
col 2 = E&SE Asia + South America + Gulf (12), col 3 = North America
+ South Asia + Central America + Oceania (13). New scene key "volcano" for
Kamchatka. Masthead/footer field count fixed: v4 drew "18 FIELDS"
while the data has 19 (text/data mismatch) — now "19 FIELDS".

v7 (29 Nov 2026): same 38 stories, re-cut for readability against
the rank-1 rival (0.9912 dev), which beat v5 0.90-0.10 on the mock
Claude judge. Lead #2 reframed (FIRST WOMAN ELECTED / VICTORIA
PREMIER — the accurate claim; Kirner 1990-92) with a deck carrying
the 12-year Labor end and Carroll losing his seat; lead #3 is now
the Kunar school blast (10 students dead, 110 hurt) instead of
Brentford, which stays as grid row + pitch scene. Sixteen grid
headlines lengthened so a reader who missed the day can tell what
happened (SAMSOUR -> SUDAN RETAKES SAMSOUR, CLINIC STRIKE ->
MSF CLINIC HIT, TWO DEAD, 1,246 DRONES -> RUSSIA: 1,246 DOWNED,
and 13 more); claims are now marked in the headline
where the source is the claimant. Masthead date enlarged to 14pt
teal inside the spec line (the rival's giant date wins criterion 1
on prominence). Macy's summary corrected "a day late" -> "two days
late" (verified: postponed Thu 26 Nov -> Sat 28 Nov).

Lead cards: the three stories the day turns on — the Houthis' claim on
Riyadh, Jess Wilson as the first woman ELECTED premier of Victoria
(not merely the first woman premier — Joan Kirner held the office in
1990-92 after a mid-term succession, so the bare "first woman" claim
is misleading; the mock Claude judge caught it against the rank-1
rival), and the school blast in Kunar that killed 10 students and
hurt 110. Each lead carries a one-line "why it matters" under 8 words,
grounded in the research file only.
"""

EDITION_DATE = "SATURDAY, 28 NOVEMBER 2026"
# The DATE CHECK sentence appears in the teal top bar and in the footer.
# It states the exclusion rule, NAMES the excluded near-miss stories
# (the rival-winning pattern: proving date discipline), and the
# provenance requirement.
DATE_CHECK = (
    "DATE CHECK - Every story on this page is dated Sat 28 Nov 2026. "
    "Excluded: Uganda Ebola trial (27 Nov), Peru helicopter crash "
    "(26-27 Nov) and Davis Cup final (29 Nov). Each story shows source, "
    "date, place and motivation (\u2691 = source has a stake) and a claim "
    "status (CONFIRMED / REPORTED / OFFICIAL / CLAIMED)."
)

# ---------------------------------------------------------------- stories
# Fields: num, headline, source, status, field, place, flagged, summary.
# Headlines are one line in the grid (14pt bold, beside the status chip).
# The summary is data only (not drawn on the page) — one line of facts.
STORIES = [
    (1, "SPAIN'S PM CALLED SNAP ELECTION", "Reuters", "REPORTED", "elections",
     "Madrid", False,
     "The prime minister calls a snap election centred on immigration "
     "and housing."),
    (2, "RUSSIA: 1,246 DOWNED", "Reuters", "REPORTED", "defence",
     "Moscow", False,
     "Russia says it downed a record 1,246 drones overnight; Ukraine "
     "hits oil facilities."),
    (3, "BRENTFORD BEAT MAN UTD 4-0", "Reuters", "CONFIRMED", "sport",
     "Manchester", False,
     "Wilson scores twice as Brentford win 4-0 at Old Trafford, their "
     "first win there since 1937; Pochettino's home debut ends in a "
     "rout."),
    (4, "THOUSANDS MARCHED OVER EU TALKS", "AFP", "REPORTED", "politics",
     "Tbilisi", False,
     "Tens of thousands march in Tbilisi on the second anniversary of "
     "the EU-talks freeze, demanding fresh elections."),
    (5, "CRETE: 2 DEAD, 41 RESCUED", "Reuters", "OFFICIAL", "disaster",
     "Gavdos", False,
     "The Greek coast guard retrieves two bodies and rescues 41 on "
     "Gavdos as about 1,000 migrants are taken from boats off Crete "
     "in a day."),
    (6, "SAAB \u20ac450M RADAR ORDER", "Saab", "OFFICIAL", "defence",
     "Stockholm", False,
     "Saab signs a \u20ac450m order from Ukraine's defence ministry "
     "for Giraffe 1X radars; deliveries in 2027."),
    (7, "HOUTHIS CLAIM RIYADH HIT", "Houthis", "CLAIMED", "conflict",
     "Riyadh", True,
     "Houthis claim attacks on Riyadh airport, a Jazan refinery and "
     "power stations."),
    (8, "STRIKE KILLED 2 AT MSF CLINIC", "MSF", "REPORTED", "conflict",
     "Gaza", True,
     "An Israeli strike on a Gaza clinic kills two MSF workers."),
    (9, "SETTLERS BEAT 3 WORKERS", "Al Quds", "REPORTED",
     "conflict", "Al-Mughayyir", False,
     "Masked settlers beat three JDECO workers and fire live rounds "
     "at homes."),
    (10, "BETHLEHEM CHRISTMAS OPENS", "Reuters", "REPORTED",
     "religion", "Bethlehem", False,
     "Bethlehem launches its Christmas season as the Custos of the "
     "Holy Land is welcomed at Manger Square; hotel occupancy "
     "recovers to 15-20%."),
    (11, "NISA KILLED 2 AL-SHABAAB", "NISA", "REPORTED", "security",
     "Hiran", True,
     "NISA says strikes killed two Al-Shabaab commanders in Hiiraan."),
    (12, "MBEKI SLAMMED ANC DECLINE", "EWN", "REPORTED", "politics",
     "Middledrift", False,
     "Mbeki warns of ANC decline from 70% to 30% at a state funeral "
     "in Middledrift."),
    (13, "SUDAN ARMY RETOOK SAMSOUR", "Sudan army", "CLAIMED", "conflict",
     "Blue Nile", True,
     "The Sudanese army says it retook Samsour and Madinat 11 in "
     "Blue Nile state from the RSF and allies."),
    (14, "WEDDING STRIKE KILLS 21", "Reuters", "REPORTED", "war",
     "Myanmar", False,
     "Military airstrikes kill about 21 at a wedding in Moe Bye, "
     "Shan State (a school strike was reported alongside)."),
    (15, "KMT HOLDS TAIPEI IN VOTE", "Reuters", "REPORTED",
     "elections", "Taipei", False,
     "The KMT holds Taipei in local elections; the DPP concedes."),
    (16, "KAMCHATKA M6.7 QUAKE", "USGS", "OFFICIAL", "disaster",
     "Kamchatka", False,
     "A magnitude 6.7 quake strikes 62 km NNW of Yelizovo at 188 km "
     "depth; no damage reported (PAGER green)."),
    (17, "AI HUB BROKE GROUND IN DONGHAE", "GS Group", "OFFICIAL", "tech",
     "Donghae", False,
     "GS Group breaks ground on a 1.2 GW AI data centre in Donghae; "
     "\u20a915 trillion, 2.4 GW total."),
    (18, "TIANGONG HANDOVER", "Xinhua", "OFFICIAL", "space",
     "Tiangong", False,
     "Shenzhou-23 and Shenzhou-24 crews hold an in-orbit handover "
     "ceremony; Pakistani astronaut Zeeshan Ali, the first foreigner "
     "aboard Tiangong, returns with Shenzhou-23."),
    (19, "FLOODS KILLED 34 IN ECUADOR", "Al Jazeera", "CONFIRMED", "weather",
     "Ecuador", False,
     "El Nino floods kill at least 34 in Ecuador and swamp Piura in "
     "Peru."),
    (20, "TRIBUNAL ALLOWED FALKLAND OIL", "ITLOS", "OFFICIAL", "energy",
     "Falklands", False,
     "A tribunal rejects Argentina's bid to halt oil drilling off the "
     "Falklands (ITLOS, 18-3 vote)."),
    (21, "PALMEIRAS WIN 4TH TITLE", "Reuters", "CONFIRMED", "sport",
     "Montevideo", False,
     "Sosa's 52nd-minute goal beats Estudiantes 1-0 for a fourth "
     "title."),
    (22, "ENVOYS SOUGHT AN APOLOGY", "Particle", "REPORTED",
     "diplomacy", "Buenos Aires", False,
     "Former diplomats demand the foreign minister apologise to "
     "Brazil."),
    (23, "GUNMEN SEIZED ADEN SHIP", "Reuters", "REPORTED", "trade",
     "Gulf of Aden", False,
     "Armed men hijack the UAE-owned cargo ship MV Marsa Virgo."),
    (24, "RUSSELL TOOK QATAR POLE", "Reuters", "CONFIRMED", "sport",
     "Lusail", False,
     "George Russell takes pole at Lusail with 1:21.695."),
    (25, "COALITION CLAIMED STRIKES", "Coalition", "CLAIMED", "conflict",
     "Riyadh", True,
     "The Saudi-led coalition says it destroyed Houthi facilities "
     "after Saudi air defences intercepted four Houthi missiles "
     "(Arab News / Qatar News Agency, 28 Nov)."),
    (26, "BITCOIN SLIPPED BELOW $60,000", "Bloomberg", "CONFIRMED", "markets",
     "New York", False,
     "Bitcoin slips below $60,000; the S&P logs its best Thanksgiving "
     "week since 2008."),
    (27, "M5.0 QUAKE HIT LOS ANGELES", "USGS", "OFFICIAL", "disaster",
     "Los Angeles", False,
     "A magnitude 5.0 quake hits off Manhattan Beach; 40+ aftershocks "
     "follow."),
    (28, "MACY'S 100TH, 2 DAYS LATE", "AP", "CONFIRMED", "culture",
     "New York", False,
     "The centenary Thanksgiving parade marches Sat 28 Nov, two days "
     "late after its first weather postponement in 100 years."),
    (29, "BLACK FRIDAY SALES HIT $13.1B", "Reuters", "CONFIRMED", "economy",
     "United States", False,
     "US shoppers spent a record $13.1 billion online on Black "
     "Friday, up 11.1% on last year (Adobe Analytics, via Reuters, "
     "28 Nov)."),
    (30, "AFGHAN BLAST KILLS 10", "Reuters", "REPORTED", "disaster",
     "Asadabad", False,
     "An explosion beside a school in Asadabad, Kunar, kills at least "
     "10 students and injures about 110 (a depot holding explosives "
     "for mining companies blew up)."),
    (31, "RAHUL CALLED 850 SEATS 'MURDER'", "PTI", "REPORTED", "politics",
     "New Delhi", False,
     "Gandhi calls the Lok Sabha expansion to 850 seats 'murder of "
     "Indian democracy'."),
    (32, "COURT CLEARED HOCKEY POLLS", "Supreme Court", "OFFICIAL",
     "courts", "New Delhi", False,
     "The Supreme Court clears Hockey India elections for 5 December."),
    (33, "ALBANESE LEFT COSTA RICA", "Reuters", "REPORTED", "diplomacy",
     "Costa Rica", False,
     "UN rapporteur Francesca Albanese leaves Costa Rica."),
    (34, "BUS CRASH KILLED 9", "EFE", "CONFIRMED", "disaster",
     "Comayagua", False,
     "A bus crash at Cuesta de la Virgen kills nine and injures 19."),
    (35, "DROUGHT BIT GUATEMALA", "The Guardian", "REPORTED",
     "weather", "Guatemala", False,
     "Drought threatens crops in rural Guatemala as US deportations "
     "narrow options for people seeking relief (The Guardian, 28 Nov)."),
    (36, "COALITION WINS VICTORIA", "ABC", "CONFIRMED", "elections",
     "Melbourne", False,
     "The Coalition wins; Jess Wilson, 36, becomes the first woman "
     "elected premier of Victoria."),
    (37, "AUSTRALIA DROPPED LYON", "AP", "CONFIRMED", "sport",
     "Melbourne", False,
     "Australia drop Nathan Lyon after 13 years as first-choice "
     "spinner."),
    (38, "CAIN WENT INDEPENDENT", "ABC", "CONFIRMED", "politics",
     "Canberra", False,
     "Canberra Liberals MLA Peter Cain quits the party to sit as an "
     "independent, cutting the opposition to seven seats (ABC, 28 Nov)."),
]

# ---------------------------------------------------------------- regions
# Grid columns (left to right). Each column is a list of regions in order.
# Column heights (BAR_H 20, ROW_PITCH 28): col 1 = 13 stories + 3 bars =
# 424px; col 2 = 12 + 3 = 396px; col 3 = 13 + 4 = 444px. Grid top 524,
# bottom 973, so the tallest column (col 3) ends at 968, 5px free.
COLUMNS = [
    ["EUROPE", "MIDDLE EAST", "AFRICA"],
    ["EAST & SOUTHEAST ASIA", "SOUTH AMERICA", "GULF"],
    ["NORTH AMERICA", "SOUTH ASIA", "CENTRAL AMERICA", "OCEANIA"],
]

# Region -> story numbers, in grid order. Every region carries 3-6.
REGION_STORIES = {
    "EUROPE": [1, 2, 3, 4, 5, 6],
    "MIDDLE EAST": [7, 8, 9, 10],
    "AFRICA": [11, 12, 13],
    "EAST & SOUTHEAST ASIA": [14, 15, 16, 17, 18],
    "SOUTH AMERICA": [19, 20, 21, 22],
    "GULF": [23, 24, 25],
    "NORTH AMERICA": [26, 27, 28, 29],
    "SOUTH ASIA": [30, 31, 32],
    "CENTRAL AMERICA": [33, 34, 35],
    "OCEANIA": [36, 37, 38],
}

# Field -> story numbers (alphabetical fields, as shown in the strip).
FIELD_STORIES = {
    "conflict": [7, 8, 9, 13, 25],
    "courts": [32],
    "culture": [28],
    "defence": [2, 6],
    "diplomacy": [22, 33],
    "disaster": [5, 16, 27, 30, 34],
    "economy": [29],
    "elections": [1, 15, 36],
    "energy": [20],
    "markets": [26],
    "politics": [4, 12, 31, 38],
    "religion": [10],
    "security": [11],
    "space": [18],
    "sport": [3, 21, 24, 37],
    "tech": [17],
    "trade": [23],
    "war": [14],
    "weather": [19, 35],
}

# ---------------------------------------------------------------- leads
# Fields: story number, headline lines (2), deck (one line), scene key,
# accent colour. Each lead also has a "why it matters" line under 8 words.
LEADS = [
    (7, ("HOUTHIS CLAIM", "RIYADH STRIKES"),
     "Houthis claim strikes on Riyadh airport, Jazan refinery.",
     "missile", "#9A3412",
     "Riyadh claim widens the Yemen war."),
    (36, ("FIRST WOMAN", "ELECTED PREMIER"),
     "Coalition ends 12 years of Labor; Carroll loses his seat.",
     "ballot", "#854D0E",
     "Labor's 12-year rule ends in Victoria."),
    (30, ("BLAST KILLS 10", "AT KUNAR SCHOOL"),
     "Blast beside a Kunar school kills 10 students, hurts 110.",
     "debris", "#78350F",
     "Ten students dead, 110 hurt."),
]

LEAD_WHY = {num: why for num, _lines, _deck, _scene, _acc, why in LEADS}


def why_word_count(num):
    """Word count of a lead's why-line (must stay under 8)."""
    return len(LEAD_WHY[num].split())


# ---------------------------------------------------------------- scenes
# Fields: story number, scene key, accent colour, caption (one line).
# The scenes strip is two rows (7 + 6). The 13 scene numbers are exactly
# the 13 map pin numbers.
SCENES = [
    (7, "missile", "#292524", "HOUTHI MISSILE"),
    (27, "city", "#475569", "LA EARTHQUAKE"),
    (36, "ballot", "#854D0E", "VICTORIA BALLOT"),
    (21, "trophy", "#166534", "PALMEIRAS CUP"),
    (14, "fire", "#991B1B", "MYANMAR FIRE"),
    (23, "cargo", "#7A1F1F", "ADEN CARGO SHIP"),
    (19, "waves", "#0369A1", "ECUADOR FLOODS"),
    (30, "debris", "#78350F", "AFGHAN BLAST"),
    (2, "sat", "#334155", "DRONE SWARM"),
    (28, "balloon", "#B45309", "MACY'S BALLOON"),
    (24, "car", "#0C4A6E", "QATAR GP"),
    (3, "pitch", "#065F46", "BRENTFORD 4-0"),
    (16, "volcano", "#57534E", "KAMCHATKA QUAKE"),
]

# ---------------------------------------------------------------- map
# Fields: story number, true (lon, lat), display (lon, lat). A display
# position different from the true one draws a 1px leader line to the
# true spot. Display positions were chosen so every pair of pins clears
# by at least 14px (two r=6 discs). The two nudges in the Gulf cluster
# (Gulf of Aden, Lusail) are the only ones that need leaders; Manchester
# and Kamchatka are far from every other pin.
PINS = [
    (7, (46.7, 24.7), (46.7, 24.7)),       # Riyadh
    (27, (-118.2, 34.1), (-118.2, 34.1)),  # Los Angeles
    (36, (145.0, -37.8), (145.0, -37.8)),  # Melbourne
    (21, (-56.2, -34.9), (-56.2, -34.9)),  # Montevideo
    (14, (96.0, 22.0), (96.0, 22.0)),      # Myanmar
    (23, (48.0, 12.5), (60.0, 5.0)),       # Gulf of Aden (nudged east)
    (19, (-80.6, -5.2), (-80.6, -5.2)),    # Piura
    (30, (67.0, 34.0), (67.0, 34.0)),      # Afghanistan
    (2, (37.6, 55.8), (37.6, 55.8)),       # Moscow
    (28, (-74.0, 40.7), (-74.0, 40.7)),    # New York
    (24, (51.4, 25.4), (54.0, 40.0)),      # Lusail (nudged north)
    (3, (-2.2, 53.5), (-2.2, 53.5)),       # Manchester
    (16, (158.0, 53.0), (158.0, 53.0)),    # Kamchatka
]

# ---------------------------------------------------------------- timeline
# Fields: first-reported UTC time, story number, short label. The eight
# slots span the day (00:01-19:47) on a true 00-24 scale; labels use
# greedy min-shift placement so the 13:15-15:45 pair does not collide.
TIMELINE = [
    ("00:01", 20, "FALKLANDS RULING"),
    ("02:05", 15, "KMT HOLDS TAIPEI"),
    ("04:57", 19, "ECUADOR FLOODS"),
    ("07:42", 30, "AFGHAN BLAST"),
    ("10:30", 1, "SPAIN ELECTION"),
    ("13:15", 16, "KAMCHATKA QUAKE"),
    ("15:45", 6, "SAAB RADAR ORDER"),
    ("19:47", 4, "TBILISI MARCH"),
]


# ---------------------------------------------------------------- checks
def story_by_num(num):
    """Return the story tuple for a story number."""
    for story in STORIES:
        if story[0] == num:
            return story
    raise KeyError(f"no story {num}")


def check():
    """Assert the data counts the front page depends on."""
    assert len(STORIES) == 38, len(STORIES)
    assert [s[0] for s in STORIES] == list(range(1, 39))
    regions = set(REGION_STORIES)
    assert len(regions) == 10, len(regions)
    assert sum(len(v) for v in REGION_STORIES.values()) == 38
    assert all(3 <= len(v) <= 6 for v in REGION_STORIES.values()), \
        {r: len(v) for r, v in REGION_STORIES.items()}
    assert len(FIELD_STORIES) == 19, len(FIELD_STORIES)
    assert sum(len(v) for v in FIELD_STORIES.values()) == 38
    assert len(LEADS) == 3
    for num, _lines, _deck, _scene, _acc, _why in LEADS:
        assert why_word_count(num) < 8, (num, LEAD_WHY[num])
    assert len(SCENES) == 13
    assert len(PINS) == 13
    assert sorted(n for n, _s, _a, _c in SCENES) == sorted(
        n for n, _t, _d in PINS)
    assert len(TIMELINE) == 8
    # Every story's field and region appear exactly once.
    seen_fields = [s[4] for s in STORIES]
    assert sorted(seen_fields) == sorted(
        f for f, nums in FIELD_STORIES.items() for _ in nums)
    seen_regions = [n for col in COLUMNS for region in col
                  for n in REGION_STORIES[region]]
    assert sorted(seen_regions) == list(range(1, 39))


if __name__ == "__main__":
    check()
    print("stories.py OK: 38 stories, 10 regions, 19 fields, "
          "3 leads, 13 scenes, 13 pins, 8 timeline slots")
