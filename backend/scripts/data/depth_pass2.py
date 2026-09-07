"""Second-pass deep dives — cases, comparisons, PYQ angles for all subjects."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, trick

POLITY_DEPTH2: dict[str, list[dict]] = {
    "Historical Background": [
        h("Company → Crown: power transfer logic"),
        p("After 1857, Britain kept the administrative machine but changed the master: Company → Crown via Secretary of State. Indians entered councils slowly (1861–1892–1909) without real responsibility until dyarchy/provincial autonomy experiments."),
        bullets(
            [
                "Regulating Act = first parliamentary intervention in Company governance.",
                "Charter Act 1833 = legislative centralisation + GG of India.",
                "1858 = political responsibility to British Parliament through Secretary of State.",
            ]
        ),
    ],
    "Making of Constitution": [
        h("Why 26 January?"),
        p("26 Jan recalled the 1930 Purna Swaraj declaration. Adoption (26 Nov) and commencement (26 Jan) answer different questions — ceremony vs legal force."),
    ],
    "Salient Features": [
        h("Independent agencies as a salient feature"),
        bullets(
            [
                "ECI, CAG, UPSC, Finance Commission — constitutional insulation designs.",
                "Integrated election machinery; single audit language; All-India Services — unity tools.",
            ]
        ),
    ],
    "Preamble": [
        callout("Preamble helps interpretation when language is ambiguous, but it is not a freestanding justiciable right.", "info"),
    ],
    "Citizenship": [
        h("Overseas Indians — status ladder (conceptual)"),
        table(
            ["Status", "Political rights in India"],
            [
                ["Citizen", "Yes (subject to law)"],
                ["OCI", "No voting/contesting generally"],
                ["Foreigner", "No"],
            ],
        ),
    ],
    "Fundamental Rights": [
        h("Art 32 remedies — practical reading"),
        bullets(
            [
                "Move SC for FR enforcement; writs are tools, not the right itself.",
                "During Emergency, FR suspension rules changed historically; remember 44th shield for Arts 20–21.",
                "Art 35: Parliament powers to give effect to certain FR provisions.",
            ]
        ),
        learn_more(
            "Doctrine of eclipse / severability (Art 13)",
            "Law-student flavour, Prelims-occasional.",
            [
                p("Inconsistent pre-constitutional laws may be eclipsed; post-constitutional inconsistent laws void to extent of inconsistency. Severability saves valid parts if separable."),
            ],
        ),
    ],
    "DPSP": [
        callout("If a statement says DPSPs are enforceable in courts like FRs — False. If it says they are fundamental in governance under Art 37 — True.", "warning"),
    ],
    "Fundamental Duties": [
        p("Courts have referred to duties while upholding reasonable restrictions and environmental obligations — duties influence interpretation even when not directly actionable."),
    ],
    "Amendment of Constitution": [
        h("Political practice note"),
        p("Some changes happen by ordinary legislation or rules where Constitution allows (e.g., certain Schedule tweaks classified under simple majority in textbooks). Always check whether Art 368 applies."),
    ],
    "Basic Structure": [
        trick("Basic structure protects identity, not every preferred policy", "Parliament can still amend widely within the fence."),
    ],
    "Parliament": [
        h("Privileges (Art 105)"),
        bullets(
            [
                "Freedom of speech in Parliament; publications; other privileges as in UK House of Commons as of commencement (classic text) evolving by law/custom.",
                "Courts generally avoid interfering mid-proceedings; balance with FRs is nuanced.",
            ]
        ),
    ],
    "President": [
        h("Vacancy & succession cues"),
        bullets(
            [
                "VP acts as President in vacancy; Election within time limits under Constitution.",
                "Resignation addressed to VP; impeachment is political-constitutional, rare.",
            ]
        ),
    ],
    "Prime Minister": [
        p("In a coalition, PM's survival depends on floor arithmetic. Constitutional text is thin; political conventions are thick — Prelims still anchors on Art 75/78."),
    ],
    "Council of Ministers": [
        callout("Cabinet is the decision core; CoM is the wider team. Questions often swap the two — read carefully.", "warning"),
    ],
    "Judiciary": [
        h("Subordinate judiciary"),
        p("District judges appointment pathway involves Governor & HC (Art 233 family). Integrated system means SC precedents bind everyone (Art 141)."),
    ],
    "Federalism": [
        h("Competitive vs cooperative vs confrontational federalism"),
        bullets(
            [
                "Cooperative: GST Council, disaster response, centrally sponsored schemes.",
                "Competitive: states rival for investment.",
                "Confrontational: Governor–CM conflicts, contested reforms — analyse with articles not slogans.",
            ]
        ),
    ],
    "Emergency Provisions": [
        p("National Emergency can be for whole of India or part. President's Rule is state-specific. Financial Emergency is Union-wide finance crisis tool — unused so far."),
    ],
    "Constitutional Bodies": [
        h("Reporting lines"),
        table(
            ["Body", "Reports / accountable cue"],
            [
                ["CAG", "Reports to President/Governor → laid before legislatures"],
                ["UPSC", "Annual report to President → Parliament"],
                ["ECI", "Conducts elections; accountable via constitutional design & law"],
                ["FC", "Recommendations to President"],
            ],
        ),
    ],
}

HISTORY_DEPTH2: dict[str, list[dict]] = {
    "Ancient India": [
        h("Religion & society transitions"),
        bullets(
            [
                "Varna → jati complexity increases in later periods.",
                "Buddhism's rise/decline factors: patronage shifts, Brahmanical revival, monastic wealth critiques — multi-causal.",
                "Land grants (brahmadeya) reshape agrarian society into early medieval transition.",
            ]
        ),
        learn_more(
            "Ashokan edict geography",
            "Why scripts differ.",
            [
                p("Brahmi widely; Kharosthi in NW; Greek/Aramaic in Kandahar region finds — empire's linguistic pragmatism."),
            ],
        ),
    ],
    "Medieval India": [
        h("Economy & urbanisation"),
        bullets(
            [
                "Monetisation under Sultanate/Mughals; crafts; inland trade routes.",
                "Temple-centred economies in South; maritime trade on coasts.",
                "Zamindars/jagirdars as intermediaries — continuity into colonial land debates.",
            ]
        ),
    ],
    "Modern India": [
        h("Social reform deep hooks"),
        table(
            ["Reformer/movement", "Focus"],
            [
                ["Raja Ram Mohan Roy / Brahmo", "Sati, modern education, monotheism debates"],
                ["Dayanand / Arya Samaj", "Vedic authority; shuddhi; education"],
                ["Phule / Ambedkar streams", "Caste critique; education; representation"],
                ["Aligarh / Sir Syed", "Modern education among Muslims"],
                ["Narayana Guru / Periyar", "Social equality in South"],
            ],
        ),
        learn_more(
            "Peasant & tribal movements (sample)",
            "Don't memorise all; know pattern.",
            [
                p("Indigo, Deccan riots, Mappila, Champaran, Bardoli, tribal uprisings (Birsa, etc.) — land, tax, forest, missionary/landlord pressures. Link each to colonial political economy."),
            ],
        ),
    ],
    "Art and Culture": [
        h("Buddhism–art continuum"),
        bullets(
            [
                "Aniconic → anthropomorphic Buddha images (Gandhara/Mathura).",
                "Stupa symbolism: anda, harmika, chhatra, torana.",
                "Ajanta narrative Jataka paintings — living textbook.",
            ]
        ),
    ],
    "World History": [
        h("Decolonisation patterns"),
        p("After WWII, empires retreated under nationalist pressure, economic cost, and Cold War politics. India's 1947 was early; Africa's wave peaked 1960s. NAM tried to create agency between blocs."),
    ],
}

GEOGRAPHY_DEPTH2: dict[str, list[dict]] = {
    "Physical Geography": [
        h("Rocks ↔ resources link"),
        p("Igneous/metamorphic belts often host metallic minerals; sedimentary basins host coal/petroleum. Economic geography starts in physical geology."),
    ],
    "Indian Geography": [
        h("Peninsular drainage detail"),
        bullets(
            [
                "East-flowing: Mahanadi, Godavari, Krishna, Cauvery — Bay of Bengal.",
                "West-flowing: Narmada, Tapi — Arabian Sea via rifts.",
                "Water divides & catchment disputes — federal politics overlap.",
            ]
        ),
        learn_more(
            "Soils of India (expanded)",
            "Match crop suitability.",
            [
                table(
                    ["Soil", "Trait / crop cue"],
                    [
                        ["Alluvial", "Fertile plains — rice/wheat"],
                        ["Black", "Moisture retentive — cotton"],
                        ["Red/yellow", "Crystalline rocks — millets etc."],
                        ["Laterite", "Leached — cashew/plantation in places"],
                        ["Arid", "Sandy — irrigation dependent"],
                        ["Forest/mountain", "Humus — valley agriculture"],
                    ],
                )
            ],
        ),
    ],
    "World Geography": [
        callout("Always verify map options with relative location (east/west of a meridian, left/right bank).", "warning"),
    ],
    "Climate and Vegetation": [
        h("Rainfall variability"),
        p("Monsoon 'breaks' and 'active' spells; orographic enhancement on WG windward; rain-shadow on leeward. Agriculture calendars follow this pulse."),
    ],
    "Economic Geography": [
        h("Energy geography"),
        bullets(
            [
                "Coal belts vs renewable potential (solar in west/northwest; wind corridors).",
                "Hydropower in Himalaya/WG — geology + ecology trade-offs.",
                "Critical minerals for batteries — new map layer for Prelims.",
            ]
        ),
    ],
}

ECONOMY_DEPTH2: dict[str, list[dict]] = {
    "National Income": [
        h("Informal sector measurement problem"),
        p("A large informal economy means surveys, GST data, and formal payrolls miss slices of livelihood. Growth can look cleaner than lives feel — a Mains insight that also warns against over-precision in Prelims."),
    ],
    "Banking and Finance": [
        h("Financial markets map"),
        table(
            ["Market", "Regulator cue"],
            [
                ["Money market", "RBI heavy"],
                ["Government securities", "RBI/PD system"],
                ["Equities/commodities", "SEBI"],
                ["Insurance", "IRDAI"],
                ["Pensions", "PFRDA"],
            ],
        ),
    ],
    "Fiscal Policy": [
        learn_more(
            "Deficit quality",
            "Not all deficits are equal.",
            [
                p("Deficit for capital assets can raise future capacity; deficit for unproductive revenue spend is costlier. FRBM debates this quality, not only the number."),
            ],
        ),
    ],
    "Monetary Policy": [
        h("Liquidity toolbox extras"),
        bullets(
            [
                "SDF/MSF corridor around policy rate (as per contemporary framework language).",
                "CRR/SLR still structural; OMOs fine-tune.",
                "Forward guidance / stance (accommodative, neutral, withdrawal) appears in MPC statements.",
            ]
        ),
    ],
    "External Sector": [
        h("Trade policy vocabulary"),
        bullets(
            [
                "Tariff vs non-tariff barriers; rules of origin in FTAs.",
                "Current account vs capital account shocks — different medicine.",
                "Forex reserves: import cover & confidence buffer.",
            ]
        ),
    ],
}

ENVIRONMENT_DEPTH2: dict[str, list[dict]] = {
    "Ecology Basics": [
        h("Ecological succession example"),
        p("Bare rock → lichens/mosses → grasses → shrubs → forest (primary). Abandoned field → forest (secondary). Climax depends on climate; humans create plagio-climax via fire/grazing."),
    ],
    "Biodiversity": [
        h("In-situ vs ex-situ"),
        table(
            ["In-situ", "Ex-situ"],
            [
                ["Protected areas, sacred groves", "Zoos, seed banks, botanical gardens"],
                ["Conserves ecosystem processes", "Useful for critically endangered rescue"],
            ],
        ),
    ],
    "Climate Change": [
        h("Feedbacks"),
        bullets(
            [
                "Ice-albedo: warming melts ice → darker surface → more absorption → more warming.",
                "Permafrost carbon release risk.",
                "Forest dieback risk under heat/drought.",
            ]
        ),
    ],
    "Environmental Acts": [
        p("Public Trust Doctrine: State as trustee of natural resources for people — used in river/forest jurisprudence. Pair with Polluter Pays."),
    ],
    "Pollution": [
        h("Solid waste & plastics"),
        bullets(
            [
                "Segregation at source; landfill vs WtE debates.",
                "EPR for producers — circular economy policy tool.",
                "Microplastics — emerging science/CA theme.",
            ]
        ),
    ],
}

SCIENCE_DEPTH2: dict[str, list[dict]] = {
    "Physics": [
        callout("Prefer application questions (fibre optics, semiconductors, orbits) over formula drills.", "info"),
    ],
    "Chemistry": [
        h("Water chemistry"),
        p("Hardness (Ca/Mg); soft vs hard water; detergent pollution; fluoride/arsenic contamination in groundwater — geography×chemistry×health."),
    ],
    "Biology": [
        h("Human diseases — classification habit"),
        bullets(
            [
                "Pathogen type → transmission → prevention → vaccine availability.",
                "Lifestyle diseases vs infectious — both appear in schemes/CA.",
            ]
        ),
    ],
    "Space and Defence": [
        p("Remote sensing applications: agriculture, disaster, urban planning, defence ISR — link mission to use-case in one line."),
    ],
    "IT and Innovations": [
        h("Cybersecurity CIA triad"),
        bullets(
            [
                "Confidentiality, Integrity, Availability.",
                "Encryption protects confidentiality; hashing helps integrity; DDoS hits availability.",
            ]
        ),
    ],
}

CURRENT_AFFAIRS_DEPTH2: dict[str, list[dict]] = {
    "National": [
        h("Federal CA checklist"),
        bullets(
            [
                "Governor's role controversies → Articles 153–162 + Bommai spirit.",
                "State vs Centre schemes → Concurrent List / CSS design.",
                "Language & education debates → 8th Schedule / federal culture.",
            ]
        ),
    ],
    "International": [
        p("When a country is in news, note: location, regime type, India's interest (diaspora/energy/security), and relevant organisation membership."),
    ],
    "Economy": [
        trick("Every inflation print → open Monetary Policy notes; every deficit print → Fiscal Policy notes", "Build the reflex."),
    ],
    "Science and Technology": [
        callout("Ignore hype adjectives ('revolutionary'). Keep vehicle/orbit/objective.", "warning"),
    ],
    "Environment": [
        h("City pollution episode drill"),
        p("Identify pollutant (PM2.5?), meteorology (inversion?), sources (stubble/vehicles/industry), law (Air Act), agency (CPCB/CAQM if applicable), health impact. That is a complete answer frame."),
    ],
}
