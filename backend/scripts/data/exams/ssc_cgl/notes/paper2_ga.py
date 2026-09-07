"""SSC CGL Paper 2 — General Awareness study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    h,
    note,
    revise,
    story,
    table,
    trick,
)

PAPER2_GA_NOTES = {
    "Static GK Deep Dive": note(
        "Static GK Deep Dive — Expanded Lists",
        "Deeper culture, geography lists, organisations, and 'firsts' for Tier-II GA.",
        16,
        [
            story(
                "Paper 2 Static GK digs one layer deeper than Tier-I: more parks, more books, more HQ–head pairs, "
                "and art/culture specifics. Maintain expanded sheets, not new subjects."
            ),
            h("Culture depth"),
            bullets(
                [
                    "Classical dances + famous exponents; music gharanas cues.",
                    "GI tags and famous handicrafts/state pairs.",
                    "Important temples, monuments, and architectural styles (Nagara/Dravida/Vesara basics).",
                    "Major festivals linked to states/communities.",
                ]
            ),
            h("Institutions & miscellany"),
            table(
                ["Block", "Deep-dive focus"],
                [
                    ["Defence", "Commands, ranks, missiles names (static)"],
                    ["Science bodies", "ISRO/DRDO/CSIR labs locations"],
                    ["Sports", "Terminology, venues, trophies expanded"],
                    ["Books & authors", "Recent + classic political/literary"],
                    ["International", "Agencies, HQs, reports (Human Development etc.)"],
                ],
            ),
            trick(
                "State–capital–dance–festival quad",
                "For North-East and smaller states, keep a four-column sheet — SSC loves rare state matching.",
            ),
            callout(
                "Verify list updates (new GI tags, new UNESCO sites) close to the exam from reliable compilations.",
                "warning",
            ),
            *revise(
                [
                    "Exponents & GI tags",
                    "Defence + ISRO static names",
                    "Org HQs and flagship reports",
                ]
            ),
        ],
    ),
    "Science & Tech Awareness": note(
        "Science & Tech Awareness — Applied GA",
        "Space, defence tech, biotech, ICT, and environment-tech interfaces.",
        15,
        [
            story(
                "Science & Tech in Paper 2 GA blends static science with mission awareness: "
                "what a satellite does, vaccine platform type, or why a missile is in the news."
            ),
            h("Priority themes"),
            bullets(
                [
                    "Space: orbits (LEO/GEO idea), navigation (NavIC), recent ISRO mission purposes.",
                    "Defence: missile classes (ballistic/cruise) at one-line level; aircraft induction names.",
                    "Health: vaccine types (live attenuated, inactivated, mRNA conceptual), antibiotics vs antivirals.",
                    "ICT: 5G idea, cybersecurity basics, digital public infrastructure (UPI, Aadhaar) awareness.",
                    "Energy & environment tech: renewables, EVs, pollution indices (AQI idea).",
                ]
            ),
            h("How questions are framed"),
            table(
                ["Frame", "Prep response"],
                [
                    ["Mission–purpose", "One line on objective + agency"],
                    ["Technology–application", "Where used in daily/governance life"],
                    ["Disease–pathogen", "Virus/bacteria/protozoa match"],
                    ["Unit–quantity", "SI units still appear"],
                ],
            ),
            trick(
                "Agency ownership",
                "Link each headline tech to the correct Indian agency (ISRO, DRDO, ICMR, MeitY) — options often swap them.",
            ),
            *revise(
                [
                    "ISRO mission purpose lines",
                    "Vaccine & pathogen basics",
                    "DPI + cyber awareness one-liners",
                ]
            ),
        ],
    ),
    "Economy & Schemes": note(
        "Economy & Schemes — Policy Literacy for SSC",
        "Budget terms, banking regulation, and flagship scheme architecture.",
        16,
        [
            story(
                "Economy & Schemes questions reward structured memory: scheme = ministry + beneficiary + benefit type. "
                "Add budget and monetary-policy vocabulary for Paper 2 depth."
            ),
            h("Policy & banking"),
            bullets(
                [
                    "Monetary vs fiscal policy actors (RBI vs Government).",
                    "Inflation targeting idea; repo as signalling rate.",
                    "Financial inclusion: Jan Dhan, UPI, DBT conceptual chain.",
                    "Budget documents vocabulary: Finance Bill, Demand for Grants, major deficit measures.",
                ]
            ),
            h("Scheme study card"),
            table(
                ["Field", "Capture"],
                [
                    ["Name / full form", "Exact spelling"],
                    ["Ministry / nodal", "Who runs it"],
                    ["Launch context", "Year / budget announcement cue"],
                    ["Beneficiary", "Farmers, women, MSME, students…"],
                    ["Benefit", "Subsidy, insurance, pension, credit, DBT"],
                ],
            ),
            trick(
                "DBT & spillover",
                "Many schemes converge on Direct Benefit Transfer — knowing DBT + LPG/PAHAL history helps related MCQs.",
            ),
            callout(
                "Scheme details change — prioritise currently active flagship schemes from recent Budget and PIB-style summaries.",
                "warning",
            ),
            *revise(
                [
                    "Monetary vs fiscal actors",
                    "Five-field scheme cards",
                    "Deficit terms from Paper 1 Economy notes",
                ]
            ),
        ],
    ),
    "Current Affairs Deep Dive": note(
        "Current Affairs Deep Dive — Tier-II Breadth",
        "Longer recall window and multi-hop CA (person–post–event–place).",
        14,
        [
            story(
                "Paper 2 CA expects slightly deeper hooks: not only 'who won' but tournament + venue + scoreline type extras, "
                "and scheme + state pilot links. Still reject trivia without exam history."
            ),
            h("Depth checklist"),
            bullets(
                [
                    "Appointments: person, post, predecessor sometimes.",
                    "Summits: host, theme, India's role.",
                    "Sports: event, winner, runner-up, venue.",
                    "Reports/indices: publisher (UNDP, WEF, etc.) and India's relative cue if commonly asked.",
                    "State CA: national schemes with state-first implementations.",
                ]
            ),
            h("Revision operating system"),
            table(
                ["Cadence", "Action"],
                [
                    ["Daily", "10 headlines → 10 flash lines"],
                    ["Weekly", "30 MCQs + error log"],
                    ["Monthly", "Magazine/compilation revise"],
                    ["Pre-exam", "Last 4–6 weeks intensive"],
                ],
            ),
            trick(
                "Index–publisher pair",
                "HDI–UNDP, Global Gender Gap–WEF, Ease of Doing Business historically World Bank — publisher traps are common.",
            ),
            *revise(
                [
                    "Multi-hop CA cards (person–post–event)",
                    "Summit themes & hosts",
                    "Index publishers",
                ]
            ),
        ],
    ),
}
