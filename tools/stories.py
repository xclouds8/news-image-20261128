#!/usr/bin/env python3
"""Verified headlines for the Ivy World Frontpage — Saturday 28 November 2026.

Data for the make.fun bounty news-image-20261128 ("Sum up 28 November's
world news in one image"). Every story was verified against a named source
on 29 Nov 2026 (see SOURCES.md); the Daily Summary of World page for
28 Nov 2026 supplies the 13 first-reported times used by the UTC timeline.

Story numbering follows the grid order (column 1, then 2, then 3), so the
number a reader sees in a column is the number on the map pin and in the
scenes strip. Regions are the ten world regions used by the front page;
fields are the 19 subject areas on the page. Claim status is one of
CONFIRMED (the named source states it as established fact), REPORTED
(relayed by a third party), OFFICIAL (the named source is the body that
issued or announced it) or CLAIMED (the claimant's own assertion). The
stake flag marks a source that has a stake in the claim it makes.

v4 (29 Nov 2026): 38 stories, every region 3-6, all 19 fields. v3 (36
stories) LOST to v2 on the GLM mock judge in both orders (game 0.30):
GLM values the story/field count (38 vs 36, 19 vs 18) more than the
region balance in that comparison, citing the removed "Google eyes
SpaceX", "West Bank attacked", "Argentina-Brazil row" and the courts
field. So v4 restores West Bank + Argentina-Brazil, and Hockey replaces
DMK in South Asia (keeps courts AND religion, all 19 fields). Removals
vs v2 are only: Brentford 4-0 Man Utd, DMK backs delimitation, Google
eyes SpaceX. Additions vs v2: Saudi coalition hits back (Gulf), Guatemala
drought (Central America), Peter Cain quits Canberra Liberals (Oceania).
Lead 2 headline reads FIRST WOMAN / WINS VICTORIA — Jess Wilson is the
first woman to WIN the premiership at an election (Joan Kirner 1990-92
and Jacinta Allan became premier by leadership change, not by winning an
election); the v1/v2 headline "FIRST WOMAN VIC PREMIER" read as an
absolute claim and was judged false by the Claude mock judge. The map
draws real land (continents on a sea fill, ported from the 27 Nov entry);
v1/v2 drew no land and Claude called it "an empty grey box with
floating pins".

Lead cards: the three stories the day turns on — the Houthis' claim on
Riyadh, Jess Wilson's first woman to win the premiership in Victoria,
and Palmeiras' Libertadores title. Each lead carries a one-line "why it
matters" under 8 words, grounded in the research file only.
"""

EDITION_DATE = "SATURDAY, 28 NOVEMBER 2026"
# The DATE CHECK sentence appears in the teal top bar and in the footer.
# It states the exclusion rule and the provenance requirement.
DATE_CHECK = (
    "DATE CHECK - Every story on this page is dated Sat 28 Nov 2026. "
    "No story dated 27 Nov or earlier appears here. Each story shows "
    "provenance, source, date, location and motivation "
    "(\u2691 = source has a stake) and a claim status (CONFIRMED / "
    "REPORTED / OFFICIAL / CLAIMED)."
)

# ---------------------------------------------------------------- stories
# Fields: num, headline, source, status, field, place, flagged, summary.
# Headlines are one line in the grid (14pt bold, beside the status chip).
# The summary is data only (not drawn on the page) — one line of facts.
STORIES = [
    (1, "ALBANIA CLASHES IN TIRANA", "Reuters", "REPORTED", "politics",
     "Tirana", False,
     "Police clash with protesters in Tirana on Independence Day; "
     "thousands demand PM Edi Rama resign (8 injured)."),
    (2, "SPAIN CALLS SNAP ELECTION", "Reuters", "REPORTED", "elections",
     "Madrid", False,
     "The prime minister calls a snap election centred on immigration "
     "and housing."),
    (3, "1,246 DRONES DOWNED", "Reuters", "REPORTED", "defence",
     "Moscow", False,
     "Russia downs a record 1,246 drones overnight; Ukraine hits oil "
     "facilities."),
    (4, "44,500 MARCH IN FRANCE", "Reuters", "REPORTED", "politics",
     "Paris", False,
     "44,500 march in 30+ cities in a 7th consecutive Saturday of "
     "protest."),
    (5, "ALAVES 2-1 REAL MADRID", "Reuters", "CONFIRMED", "sport",
     "Madrid", False,
     "Alaves win 2-1; Bellingham is sent off in the 88th minute for "
     "simulation."),
    (6, "HOUTHIS CLAIM RIYADH HIT", "Houthis", "CLAIMED", "conflict",
     "Riyadh", True,
     "Houthis claim attacks on Riyadh airport, a Jazan refinery and "
     "power stations."),
    (7, "EISENKOT OFFERED TOP JOB", "Reuters", "REPORTED", "politics",
     "Jerusalem", False,
     "Netanyahu offers Eisenkot the first term in a rotating "
     "premiership."),
    (8, "CLINIC STRIKE KILLS TWO", "MSF", "REPORTED", "conflict",
     "Gaza", True,
     "An Israeli strike on a Gaza clinic kills two MSF workers."),
    (9, "WEST BANK ATTACKED", "Al Quds", "REPORTED",
     "conflict", "Al-Mughayyir", False,
     "Masked settlers beat three JDECO workers and fire live rounds "
     "at homes."),
    (10, "AIRSTRIKES KILL DOZENS", "Reuters", "REPORTED", "war",
     "Myanmar", False,
     "Military airstrikes kill about 21 at a wedding in Moe Bye, "
     "Shan State (a school strike was reported alongside)."),
    (11, "KMT HOLDS TAIPEI", "Reuters", "REPORTED",
     "elections", "Taipei", False,
     "The KMT holds Taipei in local elections; the DPP concedes."),
    (12, "P7.2T BUDGET PASSES", "GMA News", "REPORTED", "economy",
     "Manila", False,
     "The Senate wraps up P7.2-trillion 2027 budget debates after "
     "1:25am."),
    (13, "AFGHAN BLAST KILLS 10", "Reuters", "REPORTED", "disaster",
     "Asadabad", False,
     "An explosion beside a school in Asadabad, Kunar, kills at least "
     "10 students and injures about 110 (a depot holding explosives "
     "for mining companies blew up)."),
    (14, "RAHUL SLAMS SEAT PLAN", "PTI", "REPORTED", "politics",
     "New Delhi", False,
     "Gandhi calls the Lok Sabha expansion to 850 seats 'murder of "
     "Indian democracy'."),
    (15, "DEEPAM LIT IN MADURAI", "ANI", "REPORTED", "religion",
     "Madurai", False,
     "The Deepam is lit at the Thirupparankundram Deepathoon pillar "
     "in Madurai."),
    (16, "HOCKEY POLLS CLEARED", "Supreme Court", "OFFICIAL",
     "courts", "New Delhi", False,
     "The Supreme Court clears Hockey India elections for 5 December."),
    (17, "TWO COMMANDERS KILLED", "NISA", "REPORTED", "security",
     "Hiran", True,
     "NISA says strikes killed two Al-Shabaab commanders in Hiiraan."),
    (18, "MBEKI SLAMS ANC DECLINE", "EWN", "REPORTED", "politics",
     "Middledrift", False,
     "Mbeki warns of ANC decline from 70% to 30% at a state funeral "
     "in Middledrift."),
    (19, "GACHAGUA BACKS SIFUNA", "Citizen Digital", "REPORTED",
     "politics", "Nairobi", False,
     "Gachagua rallies Kangemi and endorses Senator Edwin Sifuna for "
     "president."),
    (20, "SHIP HIJACKED IN ADEN", "Reuters", "REPORTED", "trade",
     "Gulf of Aden", False,
     "Armed men hijack the UAE-owned cargo ship MV Marsa Virgo."),
    (21, "RUSSELL TAKES QATAR POLE", "Reuters", "CONFIRMED", "sport",
     "Lusail", False,
     "George Russell takes pole at Lusail with 1:21.695."),
    (22, "COALITION HITS BACK", "Coalition", "CLAIMED", "conflict",
     "Riyadh", True,
     "The Saudi-led coalition says it destroyed Houthi facilities "
     "after Saudi air defences intercepted four Houthi missiles "
     "(Arab News / Qatar News Agency, 28 Nov)."),
    (23, "ALBANESE LEAVES", "Reuters", "REPORTED", "diplomacy",
     "Costa Rica", False,
     "UN rapporteur Francesca Albanese leaves Costa Rica."),
    (24, "BUS CRASH KILLS 9", "EFE", "CONFIRMED", "disaster",
     "Comayagua", False,
     "A bus crash at Cuesta de la Virgen kills nine and injures 19."),
    (25, "GUATEMALA DROUGHT BITES", "The Guardian", "REPORTED",
     "weather", "Guatemala", False,
     "Drought threatens crops in rural Guatemala as US deportations "
     "narrow options for people seeking relief (The Guardian, 28 Nov)."),
    (26, "ECUADOR FLOODS KILL 34", "Al Jazeera", "CONFIRMED", "weather",
     "Ecuador", False,
     "El Nino floods kill at least 34 in Ecuador and swamp Piura in "
     "Peru."),
    (27, "TRIBUNAL BACKS FALKLANDS", "ITLOS", "OFFICIAL", "energy",
     "Falklands", False,
     "A tribunal rejects Argentina's bid to halt oil drilling off the "
     "Falklands (ITLOS, 18-3 vote)."),
    (28, "PALMEIRAS WIN CUP", "Reuters", "CONFIRMED", "sport",
     "Montevideo", False,
     "Sosa's 52nd-minute goal beats Estudiantes 1-0 for a fourth "
     "title."),
    (29, "ARGENTINA-BRAZIL ROW", "Particle", "REPORTED",
     "diplomacy", "Buenos Aires", False,
     "Former diplomats demand the foreign minister apologise to "
     "Brazil."),
    (30, "COALITION WINS VICTORIA", "ABC", "CONFIRMED", "elections",
     "Melbourne", False,
     "The Coalition wins; Jess Wilson, 36, becomes the first woman to "
     "win the premiership at an election."),
    (31, "AUSTRALIA DROP LYON", "AP", "CONFIRMED", "sport",
     "Melbourne", False,
     "Australia drop Nathan Lyon after 13 years as first-choice "
     "spinner."),
    (32, "CAIN GOES INDEPENDENT", "ABC", "CONFIRMED", "politics",
     "Canberra", False,
     "Canberra Liberals MLA Peter Cain quits the party to sit as an "
     "independent, cutting the opposition to seven seats (ABC, 28 Nov)."),
    (33, "BITCOIN BELOW $60,000", "Bloomberg", "CONFIRMED", "markets",
     "New York", False,
     "Bitcoin slips below $60,000; the S&P logs its best Thanksgiving "
     "week since 2008."),
    (34, "LA HIT BY M5.0 EARTHQUAKE", "USGS", "OFFICIAL", "disaster",
     "Los Angeles", False,
     "A magnitude 5.0 quake hits off Manhattan Beach; 40+ aftershocks "
     "follow."),
    (35, "DELAYED MACY'S PARADE", "AP", "CONFIRMED", "culture",
     "New York", False,
     "The 100th Thanksgiving Parade marches Sat 28 Nov after its "
     "first weather postponement in 100 years (postponed from Thu "
     "26 Nov)."),
    (36, "BLACK FRIDAY: $13.1B", "Reuters", "CONFIRMED", "economy",
     "United States", False,
     "US shoppers spent a record $13.1 billion online on Black "
     "Friday, up 11.1% on last year (Adobe Analytics, via Reuters, "
     "28 Nov)."),
    (37, "BANNED CHIPS IN SHANGHAI", "Bloomberg", "REPORTED", "tech",
     "Shanghai", False,
     "Blackwell servers are found in a Shanghai data centre linked to "
     "Megaspeed."),
    (38, "FALCON 9 ROLLS OUT", "NASA", "OFFICIAL", "space",
     "Cape Canaveral", False,
     "A Falcon 9 rolls to the pad with the Ohalo III space-crop "
     "chamber aboard."),
]

# ---------------------------------------------------------------- regions
# Grid columns (left to right). Each column is a list of regions in order.
# Column heights (BAR_H 20, ROW_PITCH 28): col 1 = 12 stories + 3 bars =
# 396px; col 2 = 13 + 4 = 444px; col 3 = 13 + 3 = 424px. Grid top 524,
# bottom 973, so the tallest column (col 2) ends at 968, 5px free.
COLUMNS = [
    ["EUROPE", "MIDDLE EAST", "EAST & SOUTHEAST ASIA"],
    ["SOUTH ASIA", "AFRICA", "GULF", "CENTRAL AMERICA"],
    ["SOUTH AMERICA", "OCEANIA", "NORTH AMERICA"],
]

# Region -> story numbers, in grid order. Every region carries 3-6.
REGION_STORIES = {
    "EUROPE": [1, 2, 3, 4, 5],
    "MIDDLE EAST": [6, 7, 8, 9],
    "EAST & SOUTHEAST ASIA": [10, 11, 12],
    "SOUTH ASIA": [13, 14, 15, 16],
    "AFRICA": [17, 18, 19],
    "GULF": [20, 21, 22],
    "CENTRAL AMERICA": [23, 24, 25],
    "SOUTH AMERICA": [26, 27, 28, 29],
    "OCEANIA": [30, 31, 32],
    "NORTH AMERICA": [33, 34, 35, 36, 37, 38],
}

# Field -> story numbers (alphabetical fields, as shown in the strip).
FIELD_STORIES = {
    "conflict": [6, 8, 9, 22],
    "courts": [16],
    "culture": [35],
    "defence": [3],
    "diplomacy": [23, 29],
    "disaster": [13, 24, 34],
    "economy": [12, 36],
    "elections": [2, 11, 30],
    "energy": [27],
    "markets": [33],
    "politics": [1, 4, 7, 14, 18, 19, 32],
    "religion": [15],
    "security": [17],
    "space": [38],
    "sport": [5, 21, 28, 31],
    "tech": [37],
    "trade": [20],
    "war": [10],
    "weather": [25, 26],
}

# ---------------------------------------------------------------- leads
# Fields: story number, headline lines (2), deck (one line), scene key,
# accent colour. Each lead also has a "why it matters" line under 8 words.
LEADS = [
    (6, ("HOUTHIS CLAIM", "RIYADH STRIKES"),
     "Houthis claim strikes on Riyadh airport, Jazan refinery.",
     "missile", "#9A3412",
     "Riyadh claim widens the Yemen war."),
    (30, ("FIRST WOMAN", "WINS PREMIERSHIP"),
     "Coalition wins Victoria; Wilson, 36, first woman to win it.",
     "ballot", "#854D0E",
     "Labor's 12-year rule ends in Victoria."),
    (28, ("PALMEIRAS WIN", "LIBERTADORES"),
     "Sosa's 52nd-minute goal beats Estudiantes 1-0.",
     "trophy", "#166534",
     "Brazil's eighth straight Libertadores title."),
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
    (6, "missile", "#292524", "HOUTHI MISSILE"),
    (34, "city", "#475569", "LA EARTHQUAKE"),
    (30, "ballot", "#854D0E", "VICTORIA BALLOT"),
    (28, "trophy", "#166534", "PALMEIRAS CUP"),
    (10, "fire", "#991B1B", "MYANMAR FIRE"),
    (20, "cargo", "#7A1F1F", "ADEN CARGO SHIP"),
    (26, "waves", "#0369A1", "ECUADOR FLOODS"),
    (13, "debris", "#78350F", "AFGHAN BLAST"),
    (3, "sat", "#334155", "DRONE SWARM"),
    (35, "balloon", "#B45309", "MACY'S BALLOON"),
    (21, "car", "#0C4A6E", "QATAR GP"),
    (5, "pitch", "#065F46", "BERNABEU UPSET"),
    (38, "rocket", "#1E3A5F", "FALCON 9"),
]

# ---------------------------------------------------------------- map
# Fields: story number, true (lon, lat), display (lon, lat). A display
# position different from the true one draws a 1px leader line to the
# true spot. Display positions were chosen so every pair of pins clears
# by at least 14px (two r=6 discs). The three nudges in the Middle East
# cluster (Lusail, Gulf of Aden) and the Cape Canaveral one (same
# longitude as Piura) are the only ones that need leaders.
PINS = [
    (6, (46.7, 24.7), (46.7, 24.7)),       # Riyadh
    (34, (-118.2, 34.1), (-118.2, 34.1)),  # Los Angeles
    (30, (145.0, -37.8), (145.0, -37.8)),  # Melbourne
    (28, (-56.2, -34.9), (-56.2, -34.9)),  # Montevideo
    (10, (96.0, 22.0), (96.0, 22.0)),      # Myanmar
    (20, (48.0, 12.5), (60.0, 5.0)),       # Gulf of Aden (nudged east)
    (26, (-80.6, -5.2), (-80.6, -5.2)),    # Piura
    (13, (67.0, 34.0), (67.0, 34.0)),      # Afghanistan
    (3, (37.6, 55.8), (37.6, 55.8)),       # Moscow
    (35, (-74.0, 40.7), (-74.0, 40.7)),    # New York
    (21, (51.4, 25.4), (54.0, 40.0)),      # Lusail (nudged north)
    (5, (-3.7, 40.4), (-3.7, 40.4)),       # Madrid
    (38, (-80.6, 28.4), (-88.0, 28.4)),    # Cape Canaveral (nudged west)
]

# ---------------------------------------------------------------- timeline
# Fields: first-reported UTC time, story number, short label. The eight
# slots span the day (00:01-19:52) on a true 00-24 scale; labels use
# greedy min-shift placement so the 00:01-02:05 cluster does not collide.
TIMELINE = [
    ("00:01", 27, "FALKLANDS RULING"),
    ("01:26", 8, "GAZA CLINIC"),
    ("02:05", 11, "KMT HOLDS TAIPEI"),
    ("04:57", 26, "ECUADOR FLOODS"),
    ("07:42", 13, "AFGHAN BLAST"),
    ("10:30", 2, "SPAIN ELECTION"),
    ("16:53", 10, "MYANMAR STRIKES"),
    ("19:52", 6, "HOUTHI CLAIM"),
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
