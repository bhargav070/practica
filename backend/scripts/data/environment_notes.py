"""Comprehensive Environment notes for UPSC Prelims."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    diagram,
    h,
    learn_more,
    note,
    p,
    revise,
    story,
    table,
    trick,
)

ENVIRONMENT_NOTES = {
    "Ecology Basics": note(
        "Ecology Basics — How Living Systems Work",
        "Ecosystems, energy flow, nutrient cycles, succession, and species interactions — the grammar of environment questions.",
        16,
        [
            story(
                "Ecology is the science of relationships. A tiger is not just a tiger — it is a node that keeps a forest honest."
            ),
            h("Ecosystem essentials"),
            bullets(
                [
                    "Ecosystem = biotic + abiotic interacting system.",
                    "Producers (autotrophs), consumers, decomposers.",
                    "Food chain / food web; trophic levels.",
                    "Energy flow unidirectional; nutrients cycle.",
                    "Ecological pyramids: energy pyramid always upright.",
                ]
            ),
            diagram(
                "Energy vs nutrients",
                ["Sun", "Producers", "Consumers", "Decomposers → Nutrients back"],
            ),
            h("Species interactions"),
            table(
                ["Interaction", "Effect"],
                [
                    ["Mutualism", "Both benefit"],
                    ["Commensalism", "One benefits, other unaffected"],
                    ["Parasitism", "One benefits, other harmed"],
                    ["Amensalism", "One harmed, other unaffected"],
                    ["Competition", "Both harmed / limited"],
                ],
            ),
            h("Key concepts"),
            bullets(
                [
                    "Habitat vs niche; ecotone (transition zone); edge effect.",
                    "Keystone species; umbrella/flagship species (exam vocabulary).",
                    "Ecological succession: pioneer → climax.",
                    "Carrying capacity; bioaccumulation vs biomagnification.",
                ]
            ),
            trick("Bioaccumulation vs biomagnification", "Within organism build-up vs increase along food chain."),
            *revise(
                [
                    "Energy one-way; nutrients cycle",
                    "Interaction table",
                    "Keystone, ecotone, succession",
                ]
            ),
        ],
    ),
    "Biodiversity": note(
        "Biodiversity — Wealth of Life",
        "Levels of biodiversity, hotspots, protected areas, endangered species, and key conventions.",
        18,
        [
            story(
                "Biodiversity is life's insurance policy. Hotspots are where the insurance is richest — and most on fire."
            ),
            h("Levels & values"),
            bullets(
                [
                    "Genetic, species, ecosystem diversity.",
                    "India = mega-diverse country; biogeographic zones in standard texts.",
                    "Western Ghats, Himalaya, Indo-Burma, Sundaland (Nicobar) — hotspot narratives.",
                ]
            ),
            h("Protected Area network (India)"),
            table(
                ["Category", "Idea"],
                [
                    ["National Park", "Higher protection; no exploitation generally"],
                    ["Wildlife Sanctuary", "More flexible than NP"],
                    ["Conservation / Community Reserve", "Buffering & community roles under WPA"],
                    ["Biosphere Reserve", "Core–buffer–transition; UNESCO MAB link for many"],
                ],
            ),
            h("Flagship programmes & species cues"),
            bullets(
                [
                    "Project Tiger (1973), Project Elephant, Project Snow Leopard etc.",
                    "Gir — Asiatic lion; Kaziranga — one-horned rhino; river dolphins — Gangetic systems.",
                    "IUCN Red List categories — Prelims loves status + habitat pairs.",
                ]
            ),
            h("Conventions"),
            table(
                ["Instrument", "Focus"],
                [
                    ["CBD (1992 Rio)", "Conservation, sustainable use, benefit sharing"],
                    ["CITES", "Trade in endangered species"],
                    ["Ramsar", "Wetlands of international importance"],
                    ["CMS (Bonn)", "Migratory species"],
                ],
            ),
            callout("Invasive alien species can outcompete natives — a growing Prelims theme.", "warning"),
            *revise(
                [
                    "Hotspots + mega-diverse India",
                    "NP vs WLS vs Biosphere",
                    "CBD/CITES/Ramsar",
                ]
            ),
        ],
    ),
    "Climate Change": note(
        "Climate Change — Science & Diplomacy",
        "GHGs, mitigation/adaptation, UNFCCC architecture, Paris Agreement, and India's pledges.",
        18,
        [
            story(
                "Climate change is physics wearing a diplomatic suit. Know the physics (GHGs, GWP) and the suit (UNFCCC, NDCs, stocktake)."
            ),
            h("Science core"),
            bullets(
                [
                    "Greenhouse effect is natural; anthropogenic enhancement is the problem.",
                    "CO2 principal long-lived driver; methane potent with shorter lifetime; N2O; F-gases.",
                    "GWP compares warming impact relative to CO2.",
                    "Mitigation = cut emissions / enhance sinks; Adaptation = live with impacts; Loss & damage debates.",
                ]
            ),
            diagram(
                "Policy stack",
                ["UNFCCC 1992", "Kyoto 1997", "Paris 2015 NDCs", "Global Stocktake"],
            ),
            h("Paris Agreement essentials"),
            bullets(
                [
                    "Well below 2°C; pursue 1.5°C.",
                    "NDCs — nationally determined; ratchet mechanism via stocktake.",
                    "Climate finance & technology transfer — equity politics (CBDR-RC).",
                ]
            ),
            h("India — exam anchors"),
            bullets(
                [
                    "Updated NDCs; net-zero by 2070 announcement; Panchamrit themes in diplomacy.",
                    "LiFE — Lifestyle for Environment.",
                    "National Action Plan on Climate Change missions (know existence & broad themes).",
                    "Green Hydrogen Mission — industrial decarbonisation pathway.",
                ]
            ),
            trick("Montreal ≠ Paris", "Montreal = ozone (ODS); Paris = climate NDCs."),
            learn_more(
                "Ozone vs climate",
                "Only if statements mix the two.",
                [
                    p("ODS damaged ozone; some substitutes have high GWP — hence linkages. But treaties differ in primary goal."),
                ],
            ),
            *revise(
                [
                    "Mitigation vs adaptation",
                    "Paris NDC architecture",
                    "Montreal vs UNFCCC/Paris",
                ]
            ),
        ],
    ),
    "Environmental Acts": note(
        "Environmental Acts & Institutions — India's Legal Toolkit",
        "EPA, WPA, Forest laws, NGT, biodiversity law, and principles courts use.",
        15,
        [
            story(
                "Indian environmental law grew after disasters and awakenings — Bhopal hardened EPA; Chipko & silent valleys taught politics; NGT sped green justice."
            ),
            table(
                ["Law / body", "Year / hook"],
                [
                    ["Wildlife (Protection) Act", "1972 — schedules; highest protection Schedule I"],
                    ["Water Act", "1974"],
                    ["Forest (Conservation) Act", "1980 — forest diversion control"],
                    ["Air Act", "1981"],
                    ["Environment (Protection) Act", "1986 — umbrella"],
                    ["Biological Diversity Act", "2002 — NBA / benefit sharing"],
                    ["NGT Act", "2010 — specialised green tribunal"],
                ],
            ),
            h("Principles"),
            bullets(
                [
                    "Polluter Pays; Precautionary Principle; Sustainable Development; Public Trust Doctrine.",
                    "EIA process — environmental clearance architecture (notifications evolve — know concept).",
                    "CRZ — coastal regulation.",
                ]
            ),
            callout("NGT handles environmental civil cases swiftly relative to ordinary courts — know jurisdiction idea, not every notification.", "info"),
            *revise(
                [
                    "1972 WPA; 1980 FCA; 1986 EPA; 2010 NGT",
                    "Schedule I protection",
                    "Polluter Pays + Precautionary",
                ]
            ),
        ],
    ),
    "Pollution": note(
        "Pollution — Air, Water, Waste, Treaties",
        "Pollutants, AQI, eutrophication, wastes, and chemical conventions.",
        15,
        [
            story(
                "Pollution questions are practical: what enters lungs (PM2.5), what steals oxygen from rivers (BOD), what travels across borders (POPs, mercury, waste)."
            ),
            h("Air"),
            bullets(
                [
                    "PM2.5 / PM10; SOx; NOx; ozone (secondary); CO; Pb.",
                    "AQI communicates multiple pollutants on a public scale.",
                    "Photochemical smog: NOx + VOCs + sunlight.",
                    "Acid rain: SOx/NOx → acid deposition.",
                ]
            ),
            h("Water & land"),
            bullets(
                [
                    "BOD/COD indicate organic pollution load.",
                    "Eutrophication: nutrient overload → algal bloom → hypoxia.",
                    "Point vs non-point sources.",
                    "Bioremediation uses organisms to clean pollutants.",
                ]
            ),
            h("Waste & chemicals"),
            table(
                ["Treaty", "Focus"],
                [
                    ["Basel", "Hazardous waste movement"],
                    ["Stockholm", "POPs"],
                    ["Rotterdam", "PIC for certain chemicals"],
                    ["Minamata", "Mercury"],
                    ["MARPOL", "Ship-source marine pollution"],
                ],
            ),
            trick("E-waste ≠ biodegradable", "Contains metals & toxics — circular economy + EPR themes."),
            *revise(
                [
                    "PM2.5 & AQI",
                    "BOD & eutrophication",
                    "Basel/Stockholm/Minamata",
                ]
            ),
        ],
    ),
}
