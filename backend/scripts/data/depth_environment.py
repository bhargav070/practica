"""Deep-dive supplements for Environment."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, trick

ENVIRONMENT_DEPTH: dict[str, list[dict]] = {
    "Ecology Basics": [
        h("Cycles worth diagramming in mind"),
        bullets(
            [
                "Carbon cycle: photosynthesis/respiration; fossil fuels; oceans as sinks.",
                "Nitrogen cycle: fixation, nitrification, denitrification — bacteria starring roles.",
                "Phosphorus: more sedimentary; often limiting nutrient in freshwater → eutrophication link.",
                "Hydrological cycle: evaporation, condensation, precipitation, runoff, groundwater.",
            ]
        ),
        learn_more(
            "Productivity & biomes",
            "Extra ecology.",
            [
                p("Gross primary productivity vs net; coral reefs & estuaries often high productivity; open ocean lower per area. Mangroves = nursery & coastal defence."),
            ],
        ),
        trick("Energy pyramid upright always", "Number/biomass pyramids can invert in some systems."),
    ],
    "Biodiversity": [
        h("Threats (HIPPO-style memory)"),
        bullets(
            [
                "Habitat loss/fragmentation; Invasive species; Pollution; Population pressure; Overexploitation.",
                "Climate change as cross-cutting threat (coral bleaching, range shifts).",
            ]
        ),
        learn_more(
            "Wildlife Protection Act schedules — logic",
            "Don't memorise every species; know Schedule I = highest protection.",
            [
                p("Schedule I & Part II of Schedule II get highest protection historically in texts; vermin lists etc. evolve — verify if a question is year-specific."),
            ],
        ),
        table(
            ["Instrument", "India angle"],
            [
                ["Ramsar", "Wetland sites list grows via CA"],
                ["CITES", "Trade permits/appendices"],
                ["CBD / Kunming-Montreal", "30x30 style global biodiversity framework themes"],
                ["Project Tiger", "Tiger reserves; buffer/core ideas"],
            ],
        ),
    ],
    "Climate Change": [
        h("Science details Prelims likes"),
        bullets(
            [
                "Radiative forcing; albedo (ice-albedo feedback).",
                "Carbon fertilisation vs heat/drought stress on crops — nuanced agri impact.",
                "Mitigation: renewables, efficiency, afforestation, carbon markets debates.",
                "Adaptation: resilient infra, seeds, coastal protection, early warning.",
            ]
        ),
        learn_more(
            "India's climate diplomacy phrases",
            "Panchamrit / CBDR / climate justice.",
            [
                bullets(
                    [
                        "Common but differentiated responsibilities and respective capabilities.",
                        "Climate justice & equity in carbon space.",
                        "Net-zero 2070; non-fossil capacity goals in updated pledges (verify latest numbers before exam).",
                    ]
                )
            ],
        ),
        callout("Don't confuse weather (short-term) with climate (long-term patterns).", "info"),
    ],
    "Environmental Acts": [
        h("Institution map"),
        bullets(
            [
                "MoEFCC; CPCB/SPCBs under Water/Air Acts.",
                "NGT: circuit benches; civil cases; expert members.",
                "Forest rights vs conservation tensions — FRA 2006 awareness (statutory).",
            ]
        ),
        learn_more(
            "EIA logic",
            "Process over notification trivia.",
            [
                p("Screening → scoping → public consultation → appraisal → clearance/conditions → compliance. Know why public consultation matters; details of categories change."),
            ],
        ),
        trick("EPA 1986 = umbrella after Bhopal", "Links disaster → law."),
    ],
    "Pollution": [
        h("Air pollution chemistry cues"),
        table(
            ["Pollutant", "Concern"],
            [
                ["PM2.5", "Deep lung penetration"],
                ["NO2 / O3", "Urban smog chemistry"],
                ["SO2", "Acid rain / industrial"],
                ["CO", "Haemoglobin binding"],
                ["Fly ash", "Thermal plants — utilisation mandates themes"],
            ],
        ),
        learn_more(
            "Water pollution metrics",
            "BOD/COD/DO.",
            [
                p("High BOD → microbes consume oxygen → fish kills. Eutrophication from N/P. Heavy metals bioaccumulate."),
            ],
        ),
        callout("Waste hierarchy: reduce → reuse → recycle → recover → dispose.", "success"),
    ],
}
