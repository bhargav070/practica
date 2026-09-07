"""Deep-dive supplements for History."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, timeline, trick

HISTORY_DEPTH: dict[str, list[dict]] = {
    "Ancient India": [
        h("Harappan material culture — exam grid"),
        table(
            ["Theme", "Evidence / sites"],
            [
                ["Urban planning", "Grid streets; drainage; standardised bricks"],
                ["Water", "Great Bath (Mohenjo-daro); Dholavira reservoirs"],
                ["Craft/trade", "Beads, seals, weights; Lothal warehouse/dock debate"],
                ["Religion cues", "Proto-Shiva seals debate; mother goddess terracotta; peepal motifs"],
                ["Decline", "Multi-causal: climate, rivers, trade shifts — avoid single cause"],
            ],
        ),
        learn_more(
            "Mauryan administration extras",
            "For Ashoka + Arthashastra questions.",
            [
                bullets(
                    [
                        "Provincial governors; spies; road & rest houses.",
                        "Ashokan edicts: Major Rock, Minor Rock, Pillar; languages/scripts vary by region.",
                        "Dhamma mahamatras; animal welfare; restraint in warfare after Kalinga.",
                        "Sunga–Kanva–Satavahana bridge to early historic Deccan.",
                    ]
                )
            ],
        ),
        h("Post-Mauryan cultural packages"),
        bullets(
            [
                "Indo-Greeks, Shakas, Kushanas — coinage & art (Gandhara/Mathura).",
                "Sangam age: three kingdoms Chera-Chola-Pandya literary polity.",
                "Gupta administration: land grants; milder centralisation than Mauryas; classical literature/science.",
                "Harshavardhana: Xuanzang; Nalanda patronage era continuity.",
            ]
        ),
        trick("Prayaga Prashasti = Harisena on Samudragupta", "Don't credit Kalidasa for that inscription."),
    ],
    "Medieval India": [
        h("Sultanate institutions"),
        bullets(
            [
                "Iqtadari; Persianised court culture; urbanisation of Delhi.",
                "Alauddin: dagh & chehra; market control; standing army — state capacity experiment.",
                "Muhammad Tughlaq: token currency, capital shift, agrarian/tax experiments — ambition vs logistics.",
                "Bhakti–Sufi: vernacularisation of devotion; social critique of orthodoxy (varied by saint).",
            ]
        ),
        learn_more(
            "Mughal land revenue & mansab — worked example mindset",
            "Concept clarity over numbers.",
            [
                p("Mansab rank determined status and military obligation; jagir assigned revenue to pay that obligation. When expansion slowed, jagir shortage stressed nobility — a standard decline narrative."),
            ],
        ),
        table(
            ["Ruler", "Policy keyword"],
            [
                ["Akbar", "Sulh-i-kul; mansab consolidation; Tohming/Todar Mal revenue traditions"],
                ["Jahangir", "Justice motif; painting patronage"],
                ["Shah Jahan", "Architecture peak; Deccan costs"],
                ["Aurangzeb", "Orthodoxy debates; Deccan wars; jizya reimposition narratives"],
            ],
        ),
        callout("Vijayanagara: Rayas, nayaka system, Hampi urbanscape, conflict with Bahmani/Deccan Sultanates, Talikota 1565.", "info"),
    ],
    "Modern India": [
        h("Economic critique of colonialism ( ideational )"),
        bullets(
            [
                "Drain of wealth (Naoroji); deindustrialisation debates; commercialisation of agriculture.",
                "Famines & railways — infrastructure with extractive logic.",
                "Land systems: Permanent Settlement, Ryotwari, Mahalwari — revenue & peasantry.",
            ]
        ),
        learn_more(
            "Movement methods compared",
            "NCM vs CDM vs QIM.",
            [
                table(
                    ["", "NCM 1920", "CDM 1930", "QIM 1942"],
                    [
                        ["Symbol", "Boycott/titles/schools", "Salt", "Do or Die"],
                        ["End hook", "Chauri Chaura", "Gandhi–Irwin / Round Tables", "Repression; parallel govts in places"],
                        ["Mass character", "First India-wide", "Wider rural", "Most militant mass"],
                    ],
                )
            ],
        ),
        h("Communalism & constitutional politics"),
        timeline(
            [
                ("1909", "Separate electorates"),
                ("1916", "Lucknow Pact"),
                ("1932", "Communal Award / Poona Pact"),
                ("1940", "Lahore Resolution"),
                ("1946–47", "Cabinet Mission failure path → Partition"),
            ]
        ),
        trick("Moderates: petitions/prayer/protest; Extremists: Swaraj/Swadeshi/boycott", "Surat 1907 split memory."),
    ],
    "Art and Culture": [
        h("Philosophy & literature cues"),
        bullets(
            [
                "Six schools of philosophy (Shad-darshana) awareness; Buddhism/Jainism texts.",
                "Sanskrit classical: Kalidasa; Tamil Sangam; Bhakti poetry (Kabir, Mirabai, Surdas).",
                "Music: Hindustani vs Carnatic; concepts of raga/tala (light touch).",
            ]
        ),
        learn_more(
            "Temple case studies",
            "Match style to famous temples.",
            [
                table(
                    ["Temple", "Style cue"],
                    [
                        ["Khajuraho / Konark", "Nagara / regional Nagara exuberance"],
                        ["Brihadeshwara (Thanjavur)", "Dravida imperial Chola"],
                        ["Hoysaleswara / Belur-Halebid", "Ornate Vesara/Hoysala"],
                        ["Dilwara", "Jain marble craftsmanship"],
                    ],
                )
            ],
        ),
        callout("GI tags & ICH lists change — revise from current CA compilations near exam.", "warning"),
    ],
    "World History": [
        h("Ideology map"),
        bullets(
            [
                "Liberalism, nationalism, socialism, fascism, communism — definitional one-liners.",
                "Industrial Revolution → imperialism → world wars → decolonisation → Cold War → unipolar/multipolar debates.",
                "UN system: GA, SC (veto), specialised agencies — IR overlap.",
            ]
        ),
        learn_more(
            "French Revolution phases (compressed)",
            "Only if statements get chronological.",
            [
                p("Estates crisis → National Assembly → Republic → Reign of Terror → Directory → Napoleon. Rights of Man; end of feudal privileges; modern nationalism export."),
            ],
        ),
        trick("1919 Versailles → resentment → WWII pathway (oversimplified but exam-usable)", "Link causes carefully."),
    ],
}
