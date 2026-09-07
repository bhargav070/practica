"""Comprehensive Geography notes for UPSC Prelims."""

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
    timeline,
    trick,
)

GEOGRAPHY_NOTES = {
    "Physical Geography": note(
        "Physical Geography — Earth Systems",
        "Interior, tectonics, landforms, atmosphere, and oceans — the physics of the planet Prelims expects.",
        20,
        [
            story(
                "Physical geography is the planet's operating system: heat engine (sun), puzzle pieces (plates), conveyor belts (winds & currents), and sculptors (rivers, ice, wind)."
            ),
            h("Earth's interior & rocks"),
            bullets(
                [
                    "Crust–Mantle–Core; Moho discontinuity (crust–mantle).",
                    "Lithosphere over asthenosphere — plate motion stage.",
                    "Igneous (cooling magma/lava), sedimentary (deposition), metamorphic (heat/pressure).",
                ]
            ),
            h("Plate tectonics"),
            table(
                ["Boundary", "Result examples"],
                [
                    ["Divergent", "Mid-ocean ridges; rift valleys"],
                    ["Convergent", "Trenches, fold mountains, volcanism"],
                    ["Transform", "Lateral faults (e.g., San Andreas type)"],
                ],
            ),
            diagram("Earthquake vocabulary", ["Focus (hypocentre)", "Seismic waves", "Epicentre on surface"]),
            h("Geomorphic agents"),
            bullets(
                [
                    "Fluvial: V-valleys, meanders, ox-bow, deltas, floodplains.",
                    "Glacial: U-valleys, moraines, fjords.",
                    "Aeolian: barchans, loess, deflation.",
                    "Karst: sinkholes, caves, stalactites/stalagmites.",
                ]
            ),
            h("Atmosphere (exam layers)"),
            table(
                ["Layer", "Why it matters"],
                [
                    ["Troposphere", "Weather; temperature generally falls with height"],
                    ["Stratosphere", "Ozone layer; temperature rises with height"],
                    ["Mesosphere", "Meteors burn"],
                    ["Thermosphere/Ionosphere", "Radio communication; auroras"],
                ],
            ),
            trick("Energy flows one way; nutrients cycle", "Classic ecology–geography overlap trap."),
            learn_more(
                "Climatic controls snapshot",
                "Open if climate questions confuse you.",
                [
                    bullets(
                        [
                            "Latitude, altitude, distance from sea, ocean currents, winds, relief aspect.",
                            "Köppen classification uses temperature & precipitation regimes.",
                        ]
                    )
                ],
            ),
            *revise(
                [
                    "Moho; plate boundaries; rock types",
                    "Landform–agent pairs",
                    "Troposphere weather; stratospheric ozone",
                ]
            ),
        ],
    ),
    "Indian Geography": note(
        "Indian Geography — Physiography to Drainage",
        "Himalayas to coasts: structure, rivers, soils, natural vegetation, and resources map.",
        22,
        [
            story(
                "India is a physical anthology: young fold mountains, an old plateau, a gifted plain, and a coastline that taught trade before textbooks existed."
            ),
            h("Physiographic divisions"),
            bullets(
                [
                    "The Himalayas (young fold; still rising — Indian–Eurasian convergence).",
                    "Northern Plains — alluvial; intensive agriculture.",
                    "Peninsular Plateau — ancient; Deccan Trap volcanics.",
                    "Indian Desert; Coastal plains; Islands (Andaman–Nicobar tectonic; Lakshadweep coral).",
                ]
            ),
            h("Drainage"),
            table(
                ["System", "Notes"],
                [
                    ["Himalayan rivers", "Perennial; erosional youth in mountains; large plains"],
                    ["Peninsular rivers", "More rain-fed; Godavari largest peninsular; Narmada–Tapi rift west-flowing"],
                    ["Ganga–Brahmaputra", "Largest delta; Sundarbans"],
                ],
            ),
            trick("West-flowing exceptions", "Narmada & Tapi (and a few smaller) — don't say all peninsular rivers go east."),
            h("Climate essentials"),
            bullets(
                [
                    "Tropical monsoon; seasonal reversal of winds.",
                    "SW monsoon (June–Sep) dominant; NE / retreating monsoon important for TN coast.",
                    "Western Disturbances — winter rain/snow NW India.",
                    "El Niño can weaken monsoon in some years (probabilistic, not absolute).",
                ]
            ),
            h("Soils & natural vegetation (map cues)"),
            bullets(
                [
                    "Alluvial, black (cotton), red/yellow, laterite, arid, forest soils.",
                    "Evergreen (WG/NE), deciduous, thorn, montane, mangrove (Sundarbans).",
                ]
            ),
            callout("Tropic of Cancer passes through 8 Indian states — a perennial factual.", "info"),
            *revise(
                [
                    "Physiographic divisions",
                    "Himalayan vs peninsular drainage",
                    "Monsoon mechanisms + WD + NE monsoon",
                ]
            ),
        ],
    ),
    "World Geography": note(
        "World Geography — Places with Purpose",
        "Continents, oceans, chokepoints, deserts, and mountain chains that appear in map-based Prelims questions.",
        14,
        [
            story(
                "World geography in UPSC is strategic literacy: who sits on which strait, which desert blocks which wind, which mountain feeds which river politics."
            ),
            h("Oceans & chokepoints"),
            table(
                ["Feature", "Link"],
                [
                    ["Pacific", "Largest ocean; Ring of Fire"],
                    ["Suez", "Mediterranean ↔ Red Sea"],
                    ["Panama", "Atlantic ↔ Pacific"],
                    ["Malacca", "Indian Ocean ↔ South China Sea trade"],
                    ["Hormuz / Bab-el-Mandeb", "Energy chokepoints"],
                    ["Gibraltar", "Mediterranean ↔ Atlantic (Europe–Africa)"],
                ],
            ),
            h("Major mountain & river cues"),
            bullets(
                [
                    "Andes (S. America), Rockies (N. America), Alps (Europe), Himalaya (Asia).",
                    "Nile (longest traditional), Amazon (largest discharge), Yangtze, Mississippi.",
                    "Great Lakes; Caspian (largest lake by many measures — inland sea debates).",
                ]
            ),
            h("Deserts"),
            bullets(
                [
                    "Sahara (Africa), Gobi (Asia), Atacama (S. America — hyper-arid), Great Victoria (Australia), Arabian.",
                ]
            ),
            trick("Match carefully", "Gibraltar ≠ Americas; Malacca ≠ Mediterranean."),
            *revise(
                [
                    "Chokepoint table",
                    "Mountain–continent pairs",
                    "Desert–continent pairs",
                ]
            ),
        ],
    ),
    "Climate and Vegetation": note(
        "Climate & Vegetation — Patterns of Life",
        "Climate controls, biomes, Indian monsoon details, and vegetation belts.",
        16,
        [
            story(
                "Climate writes the first draft of vegetation; soil and humans edit it. Learn the draft before the edits."
            ),
            h("Global climate ideas"),
            bullets(
                [
                    "Hadley/Ferrel/Polar cell intuition; ITCZ shift drives monsoon narratives.",
                    "Ocean currents redistribute heat (e.g., Gulf Stream; Humboldt cold current & deserts).",
                    "Biomes: equatorial rainforest, savanna, desert, mediterranean, taiga, tundra.",
                ]
            ),
            h("Indian monsoon — mechanism checklist"),
            bullets(
                [
                    "Differential heating of land & sea.",
                    "Tibetan plateau heating & pressure dynamics.",
                    "Jet streams (subtropical westerly / easterly tropical) in standard explanations.",
                    "Orography: windward Western Ghats rainfall.",
                ]
            ),
            diagram(
                "Seasonal story",
                ["Summer heating", "Low over land", "SW monsoon inflow", "Rain & agriculture"],
            ),
            table(
                ["Vegetation (India)", "Where"],
                [
                    ["Tropical evergreen", "Heavy rainfall WG & NE"],
                    ["Deciduous", "Large parts of peninsula"],
                    ["Thorn/scrub", "Rajasthan / dry areas"],
                    ["Montane", "Himalayan altitudinal zonation"],
                    ["Mangrove", "Sundarbans & coastal deltas"],
                ],
            ),
            callout("Mango showers / blossom showers — pre-monsoon rainfall in south India.", "info"),
            *revise(
                [
                    "ITCZ & monsoon drivers",
                    "Biome/vegetation table",
                    "WG orography & mangroves",
                ]
            ),
        ],
    ),
    "Economic Geography": note(
        "Economic Geography — Resources, Agriculture, Industry",
        "Where India grows, digs, manufactures, and connects — with map sense for Prelims.",
        16,
        [
            story(
                "Economic geography asks: why this crop here, why this steel plant there, why this port thrives? Location is an argument, not an accident."
            ),
            h("Agriculture patterns"),
            table(
                ["Crop", "Locational cue"],
                [
                    ["Rice", "High rainfall / irrigation plains"],
                    ["Wheat", "Green Revolution belts — Punjab/Haryana/WP"],
                    ["Cotton", "Black soil / rain or irrigation"],
                    ["Jute", "Hot moist deltaic — WB/Assam belt"],
                    ["Tea", "Assam & hills; well-drained slopes"],
                    ["Coffee", "WG — Karnataka dominance"],
                ],
            ),
            h("Minerals & energy (associative map)"),
            bullets(
                [
                    "Chota Nagpur belt — coal & iron ore narratives.",
                    "Odisha — iron ore, bauxite significance.",
                    "Kerala beach sands — monazite.",
                    "Petroleum — Mumbai High, Assam, Rajasthan basins (illustrative).",
                ]
            ),
            h("Industry & transport"),
            bullets(
                [
                    "Iron & steel: public sector townships (Bhilai, Rourkela, Durgapur, Bokaro) — classic matches.",
                    "SEZs & industrial corridors — policy geography.",
                    "Golden Quadrilateral — Delhi–Mumbai–Chennai–Kolkata highways.",
                    "Ports: major ports on both coasts; hinterland connectivity.",
                ]
            ),
            trick("Black soil → cotton", "Still one of the safest match pairs in Prelims."),
            *revise(
                [
                    "Crop–region table",
                    "Steel plant matches",
                    "GQ + mineral belts",
                ]
            ),
        ],
    ),
}
