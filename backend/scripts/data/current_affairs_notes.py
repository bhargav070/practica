"""Comprehensive Current Affairs framework notes for UPSC Prelims."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    diagram,
    h,
    learn_more,
    note,
    revise,
    story,
    table,
    trick,
)

CURRENT_AFFAIRS_NOTES = {
    "National": note(
        "National Current Affairs — How to Read India",
        "A durable framework for schemes, institutions, federal politics, and rights issues — so news becomes syllabus.",
        16,
        [
            story(
                "Current affairs is not a newspaper graveyard. It is static syllabus wearing today's date. Read every headline as a pointer back to Laxmikanth, Budget, or a map."
            ),
            h("What to track (national)"),
            bullets(
                [
                    "New Acts/Bills & Supreme Court constitutional holdings.",
                    "Flagship schemes: design, ministry, beneficiaries, funding pattern (Centre–State).",
                    "Constitutional/statutory body appointments & mandate changes.",
                    "Federal flashpoints: GST, Governors, catastrophic disaster response, language, borders.",
                    "Social sector: health (Ayushman), education, nutrition, women & child, inclusion.",
                ]
            ),
            table(
                ["Scheme / idea", "Static hook"],
                [
                    ["PM-KISAN", "Income support ↔ agriculture & fiscal federalism"],
                    ["Jal Jeevan Mission", "Water ↔ concurrent/state delivery"],
                    ["Ujjwala", "Energy access ↔ welfare targeting"],
                    ["ONORC", "PDS portability ↔ food security"],
                    ["Digital India / DPI", "Governance ↔ IT notes"],
                ],
            ),
            diagram(
                "CA processing loop",
                ["Headline", "Syllabus mapping", "Article/scheme note", "MCQ practice"],
            ),
            trick("Always ask: which Part/List/Body/Scheme?", "If you can't map it, you haven't learnt it yet."),
            callout("Use PIB / PRS / India Year Book as anchors; treat viral forwards as suspects.", "warning"),
            *revise(
                [
                    "Map news → syllabus",
                    "Scheme table method",
                    "Institutions before personalities",
                ]
            ),
        ],
    ),
    "International": note(
        "International Affairs — India's World",
        "Organisations, groupings, neighbourhood, and Indo-Pacific — Prelims-stable skeleton for changing news.",
        15,
        [
            story(
                "International CA is chess with flags. Learn the board (UN, IMF, WTO, regional clubs) before memorising each week's move."
            ),
            h("Organisations & HQs (stable)"),
            table(
                ["Body", "HQ / hook"],
                [
                    ["UN", "New York; ICJ at The Hague"],
                    ["WHO / UNHRC many offices", "Geneva ecosystem"],
                    ["UNESCO", "Paris"],
                    ["IMF / World Bank", "Washington, D.C."],
                    ["WTO", "Geneva — trade rules"],
                ],
            ),
            h("Groupings India cares about"),
            bullets(
                [
                    "QUAD — India, US, Japan, Australia — Indo-Pacific.",
                    "SCO, BRICS(+), G20 (India Presidency 2023 memory), I2U2, IORA.",
                    "Neighbourhood First / Act East — strategic doctrines in questions.",
                ]
            ),
            h("How Prelims asks IR"),
            bullets(
                [
                    "Match HQ–organisation; mandate one-liners.",
                    "Map places in news (straits, disputed regions) via geography.",
                    "Treaty vs initiative vs informal forum — don't mix legal status.",
                ]
            ),
            trick("ICJ ≠ New York", "World Court is at The Hague."),
            *revise(
                [
                    "HQ table",
                    "QUAD members",
                    "Forum vs treaty distinction",
                ]
            ),
        ],
    ),
    "Economy": note(
        "Economy Current Affairs — Budget to Markets",
        "A reading method for Budget, MPC, trade, and regulatory news tied to static economy notes.",
        14,
        [
            story(
                "Economy CA is a sequel: Chapter 1 was definitions (GDP, repo, CAD). Chapter 2 is this year's numbers and policy twists."
            ),
            h("Annual spine"),
            bullets(
                [
                    "Economic Survey → Union Budget → Finance Bill themes.",
                    "MPC minutes/stance; inflation prints (CPI).",
                    "Fiscal deficit path; capex push narratives.",
                    "Trade: FTA talks, WTO disputes, PLI scheme outcomes.",
                ]
            ),
            h("Map news to static"),
            table(
                ["News type", "Open which note"],
                [
                    ["Repo/inflation", "Monetary Policy"],
                    ["Deficit/GST/FC", "Fiscal Policy"],
                    ["FDI/FPI/rupee", "External Sector"],
                    ["Bank mergers/NPA", "Banking and Finance"],
                ],
            ),
            callout("Memorise frameworks, not every transient statistic — Prelims prefers concepts with a news costume.", "info"),
            *revise(
                [
                    "Survey–Budget cycle",
                    "News → chapter mapping",
                    "PLI / DPI / inclusion themes",
                ]
            ),
        ],
    ),
    "Science and Technology": note(
        "S&T Current Affairs — Missions & Methods",
        "How to convert ISRO launches, biotech, and digital policy news into Prelims marks.",
        13,
        [
            story(
                "S&T CA rewards the student who knows what a mission is for — orbit, payload, partner — not the student who only remembers the firework."
            ),
            h("Tracking template"),
            bullets(
                [
                    "Space: vehicle + orbit + objective + international partner.",
                    "Health: pathogen + vaccine platform + programme name.",
                    "Digital: policy (DPDP etc. themes) + DPI rails + cyber incidents.",
                    "Energy: nuclear/green hydrogen/semiconductors — strategic tech.",
                ]
            ),
            table(
                ["Theme", "Static home"],
                [
                    ["Chandrayaan/Aditya/Gaganyaan", "Space and Defence"],
                    ["mRNA/CRISPR", "Biology"],
                    ["UPI/AI/semiconductors", "IT and Innovations"],
                ],
            ),
            trick("Write a 3-line brief for every mission", "What / Why / Where (orbit)."),
            *revise(
                [
                    "Mission brief template",
                    "Map to Space/Bio/IT notes",
                    "Avoid random number hoarding",
                ]
            ),
        ],
    ),
    "Environment": note(
        "Environment Current Affairs — COP to Species",
        "Climate COPs, species in news, pollution episodes, and conservation verdicts — linked to static environment.",
        14,
        [
            story(
                "Environment CA is a wildlife corridor between newspapers and Shankar IAS notes: COP decisions migrate into species lists and city AQI spikes."
            ),
            h("Annual watchlist"),
            bullets(
                [
                    "UNFCCC COP outcomes; NDCs; climate finance fights.",
                    "New Ramsar sites; tiger estimates; species IUCN status changes.",
                    "Air pollution episodes; NGT orders; EIA controversies.",
                    "Plastic treaties / circular economy / EPR rules in news.",
                ]
            ),
            diagram(
                "Linking CA to static",
                ["COP headline", "UNFCCC/Paris notes", "India pledge notes", "MCQ"],
            ),
            learn_more(
                "LiFE & just transition",
                "Useful phrase cluster in recent papers.",
                [
                    bullets(
                        [
                            "LiFE: demand-side behavioural climate action.",
                            "Just transition: protect workers/communities while decarbonising.",
                        ]
                    )
                ],
            ),
            callout("When a species is in news, revise its habitat state + protection status + relevant Project.", "info"),
            *revise(
                [
                    "COP → Paris/UNFCCC map",
                    "Species → habitat/project map",
                    "AQI/NGT as applied pollution law",
                ]
            ),
        ],
    ),
}
