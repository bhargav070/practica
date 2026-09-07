"""Deep-dive supplements for Science & Tech and Current Affairs."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, trick

SCIENCE_DEPTH: dict[str, list[dict]] = {
    "Physics": [
        h("Space physics for Prelims"),
        bullets(
            [
                "Gravity provides centripetal acceleration for orbits.",
                "GEO vs LEO vs polar SSO — mission design language.",
                "EM spectrum: radio → microwave → IR → visible → UV → X → gamma.",
                "Semiconductors: Si; doping; diodes/transistors as switches — IT bridge.",
            ]
        ),
        learn_more(
            "Nuclear one-liners",
            "Fission vs fusion.",
            [
                p("Fission splits heavy nuclei (power reactors); fusion joins light nuclei (sun; experimental reactors). Half-life concept for radioactivity."),
            ],
        ),
    ],
    "Chemistry": [
        h("Environmental chemistry bridge"),
        bullets(
            [
                "Greenhouse gases vs ozone-depleting substances — different problems.",
                "Catalytic converters; scrubbers — pollution control tech.",
                "Batteries/fuel cells/hydrogen — energy transition chemistry.",
            ]
        ),
        learn_more(
            "Carbon allotropes & nanomaterials awareness",
            "Occasional questions.",
            [
                p("Diamond, graphite, fullerene, graphene — property differences (hardness, conductivity). Nano = high surface area applications."),
            ],
        ),
    ],
    "Biology": [
        h("Biotechnology toolkit"),
        table(
            ["Tool", "Use"],
            [
                ["PCR", "Amplify DNA"],
                ["CRISPR", "Gene edit"],
                ["mRNA vaccine", "Instruct antigen production"],
                ["Monoclonal antibodies", "Therapeutics/diagnostics"],
                ["GM crops", "Trait insertion — regulation debates"],
            ],
        ),
        learn_more(
            "Immunity types",
            "Innate vs adaptive; active vs passive.",
            [
                bullets(
                    [
                        "Active: infection or vaccine → own antibodies/memory.",
                        "Passive: ready antibodies (maternal, antiserum).",
                        "Herd immunity threshold depends on contagiousness.",
                    ]
                )
            ],
        ),
        trick("Antibiotics ≠ antivirals", "Bacterial vs viral pathogens."),
    ],
    "Space and Defence": [
        h("Mission reading template (use always)"),
        bullets(
            [
                "Agency (ISRO/DRDO/partner).",
                "Vehicle & orbit.",
                "Payload objective (remote sensing/comms/science/human).",
                "Firsts / international cooperation.",
            ]
        ),
        learn_more(
            "NAVIC vs GPS",
            "Regional vs global.",
            [
                p("NAVIC/IRNSS serves regional coverage with Indian control — strategic autonomy theme. GPS is US global GNSS; others: GLONASS, Galileo, BeiDou."),
            ],
        ),
        callout("Human spaceflight (Gaganyaan): crew module, escape systems, training — track statuses via CA.", "info"),
    ],
    "IT and Innovations": [
        h("AI risk & governance themes"),
        bullets(
            [
                "Bias, privacy, deepfakes, labour displacement, dual-use.",
                "India: DPI + AI missions / compute narratives — map to policy documents in news.",
                "Cyber: CERT-In, data protection law themes (DPDP) — know existence & consent ideas.",
            ]
        ),
        learn_more(
            "India Stack mental model",
            "Identity → Payments → Data.",
            [
                table(
                    ["Layer", "Example"],
                    [
                        ["Identity", "Aadhaar"],
                        ["Payments", "UPI"],
                        ["Data empowerment", "Account Aggregator / consent artefacts"],
                        ["Documents", "DigiLocker"],
                        ["Commerce", "ONDC"],
                    ],
                )
            ],
        ),
        trick("Edge computing = process near source to cut latency", "Opposite of sending everything far to cloud."),
    ],
}

CURRENT_AFFAIRS_DEPTH: dict[str, list[dict]] = {
    "National": [
        h("Deep method: issue briefs"),
        bullets(
            [
                "For every major issue write: constitutional article / ministry / stakeholders / federal angle / SC case if any.",
                "Track: criminal law reforms, women's reservation implementation cues, data protection, telecom, energy transition.",
                "States in news: map + special provisions awareness without overclaiming.",
            ]
        ),
        learn_more(
            "Scheme evaluation questions",
            "Prelims increasingly conceptual.",
            [
                p("Ask: targeted vs universal; DBT; conditionalities; Centre–State fund share; grievance redress. That beats memorising every outlay."),
            ],
        ),
    ],
    "International": [
        h("India's strategic theatres"),
        table(
            ["Theatre", "Watch"],
            [
                ["Neighbourhood", "Borders, connectivity, water, refugees"],
                ["Indo-Pacific", "QUAD, maritime security, supply chains"],
                ["West Asia", "Energy, diaspora, conflict spillovers"],
                ["Multilateral", "UNSC reform, climate, trade, tech standards"],
            ],
        ),
        learn_more(
            "Treaty vs initiative",
            "Legal weight matters.",
            [
                p("Treaties/conventions bind differently from informal forums (QUAD) or summits (G20). MCQs exploit this confusion."),
            ],
        ),
    ],
    "Economy": [
        h("Reading the Budget like a Prelims student"),
        bullets(
            [
                "Fiscal deficit % of GDP; capex vs revenue; tax buoyancy narratives.",
                "New cess/surcharge; GST compensation history literacy.",
                "Public debt & FRBM glide path language.",
            ]
        ),
        callout("Pair every Budget headline with Fiscal Policy notes definitions.", "info"),
    ],
    "Science and Technology": [
        h("Deep CA capture template"),
        table(
            ["Field", "Capture"],
            [
                ["Space", "Vehicle, orbit, objective, partner"],
                ["Biotech", "Platform, disease, regulator"],
                ["Digital", "DPI layer, law, risk"],
                ["Energy", "Tech + minerals + geopolitics"],
            ],
        ),
        trick("3-line brief beats 30 screenshots", "What/Why/Where."),
    ],
    "Environment": [
        h("COP reading method"),
        bullets(
            [
                "Host city/year → agenda (mitigation, finance, loss&damage) → India's stance → link to NDC.",
                "Species news → habitat state → IUCN → WPA schedule/project.",
                "Pollution episode → pollutant → law (Air Act/EPA) → agency (CPCB/NGT).",
            ]
        ),
        learn_more(
            "Just transition & LiFE",
            "Phrase cluster.",
            [
                p("Just transition protects workers/communities in decarbonisation. LiFE pushes lifestyle/demand-side climate action. Both appear in speeches and MCQ statements."),
            ],
        ),
    ],
}
