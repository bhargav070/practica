"""Deep-dive supplements for Geography."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, trick

GEOGRAPHY_DEPTH: dict[str, list[dict]] = {
    "Physical Geography": [
        h("Landform process pairs (drill)"),
        table(
            ["Landform", "Process"],
            [
                ["Ox-bow lake", "Fluvial meander cut-off"],
                ["Cirque / moraine", "Glacial"],
                ["Barchan", "Aeolian"],
                ["Stalactite", "Karst precipitation"],
                ["Delta vs estuary", "Sediment supply vs tidal dominance"],
            ],
        ),
        learn_more(
            "Atmosphere heat engine",
            "For monsoon/climate linkage.",
            [
                bullets(
                    [
                        "Unequal insolation → pressure belts → winds.",
                        "Coriolis deflects winds; ITCZ follows sun seasonally.",
                        "Latent heat of condensation fuels storms/monsoon bursts.",
                    ]
                )
            ],
        ),
        p("Ocean: salinity factors (evaporation, precip, rivers, ice); tides (sun-moon); currents redistribute heat."),
    ],
    "Indian Geography": [
        h("Himalayan divisions & passes"),
        bullets(
            [
                "Trans-Himalaya / Greater / Lesser / Shiwalik — structure questions.",
                "Passes: Nathu La, Bomdi La, Shipki La, Zoji La — match with states/UTs carefully.",
                "Syntaxial bends; seismic risk from ongoing collision.",
            ]
        ),
        learn_more(
            "Drainage anomalies & lakes",
            "Map-based favourites.",
            [
                table(
                    ["Lake", "Type/location cue"],
                    [
                        ["Wular", "J&K; tectonic/fluvial"],
                        ["Chilika", "Odisha lagoon"],
                        ["Loktak", "Manipur; phumdis"],
                        ["Sambhar", "Rajasthan saline"],
                        ["Vembanad", "Kerala backwater"],
                    ],
                )
            ],
        ),
        h("Natural disasters geography"),
        bullets(
            [
                "Earthquake zones; cyclone basins (Bay of Bengal > Arabian Sea frequency historically).",
                "Landslides in Himalaya/WG; floods in plains; drought in rain-shadow/arid belts.",
            ]
        ),
        trick("IST meridian 82°30'E near Allahabad/Prayagraj longitude", "Standard fact."),
    ],
    "World Geography": [
        h("Climate regions (Köppen intuition)"),
        bullets(
            [
                "Af rainforest; Aw savanna; BWh hot desert; Cs mediterranean; Dfc subarctic; ET tundra.",
                "Match vegetation to climate rather than memorising isolated place names.",
            ]
        ),
        learn_more(
            "Strategic geography for IR",
            "CA overlap.",
            [
                p("Chokepoints (Malacca, Hormuz, Bab-el-Mandeb, Suez, Panama) matter for energy & trade questions. Arctic routes emerging with ice melt narratives."),
            ],
        ),
    ],
    "Climate and Vegetation": [
        h("Indian seasons (traditional four)"),
        table(
            ["Season", "Marker"],
            [
                ["Winter", "NE trades; WD rain NW"],
                ["Summer", "Heating; loo; pre-monsoon storms"],
                ["SW monsoon", "June–Sep advance & breaks"],
                ["Retreating", "Oct–Nov; TN coast rains"],
            ],
        ),
        learn_more(
            "Jet streams & monsoon (standard textbook chain)",
            "Don't overcomplicate.",
            [
                p("Seasonal shift of subtropical jet and presence of tropical easterly jet appear in many explanations of monsoon onset/intensity. Treat as supporting mechanism with land-sea heating."),
            ],
        ),
        callout("El Niño / IOD / monsoon — probabilistic links; avoid 'always'.", "warning"),
    ],
    "Economic Geography": [
        h("Industrial location factors"),
        bullets(
            [
                "Raw material, power, labour, market, transport, policy (SEZ/industrial corridors).",
                "Iron & steel historically near coal/iron belts; modern plants may be port/coast based.",
                "IT/BPM clusters: skilled labour + connectivity + agglomeration (Bengaluru etc.).",
            ]
        ),
        learn_more(
            "Agriculture revolutions vocabulary",
            "Green / White / Blue / Evergreen.",
            [
                table(
                    ["Revolution", "Focus"],
                    [
                        ["Green", "Foodgrain HYV"],
                        ["White", "Milk"],
                        ["Blue", "Fisheries"],
                        ["Evergreen / protein / etc.", "Later slogans — know idea"],
                    ],
                )
            ],
        ),
        trick("Cotton–black soil; jute–delta; tea–hill slopes", "Safe match trio."),
    ],
}
