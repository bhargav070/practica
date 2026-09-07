"""Comprehensive Science & Tech notes for UPSC Prelims."""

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

SCIENCE_NOTES = {
    "Physics": note(
        "Physics — Everyday Laws for Prelims",
        "Motion, light, electricity, space physics cues — conceptual, not engineering-heavy.",
        14,
        [
            story(
                "UPSC physics is the physics of headlines and household sense: why sky is blue-ish debates aside, why optical fibre works, why satellites stay up."
            ),
            h("Mechanics & energy"),
            bullets(
                [
                    "Newton's laws; force unit Newton; work-energy; power (Watt).",
                    "Escape velocity depends on planet mass/radius — not on the escaping object's mass.",
                    "g decreases with altitude; weightlessness in free fall/orbit contexts.",
                ]
            ),
            h("Light & waves"),
            bullets(
                [
                    "Reflection/refraction; total internal reflection → optical fibres.",
                    "Convex lens converges; concave diverges (standard).",
                    "Sound needs medium; light travels in vacuum; c ≈ 3×10^8 m/s.",
                ]
            ),
            h("Electricity & modern physics cues"),
            bullets(
                [
                    "Ohm's law V=IR; series/parallel intuition.",
                    "Nuclear fission vs fusion one-liners; radioactivity uses.",
                    "Semiconductor idea for electronics/CA overlap.",
                ]
            ),
            trick("TIR → fibre optics", "Exam loves applications more than derivations."),
            *revise(
                [
                    "Escape velocity independence from object mass",
                    "TIR applications",
                    "Sound vs light medium",
                ]
            ),
        ],
    ),
    "Chemistry": note(
        "Chemistry — Matter that Matters",
        "Atoms, bonds, acids-bases, everyday chemicals, and environment chemistry overlaps.",
        14,
        [
            story(
                "Chemistry in Prelims is vocabulary with consequences: pH of rain, isotopes in dating, catalysts in industry, greenhouse gases in air."
            ),
            h("Atomic basics"),
            bullets(
                [
                    "Atomic number = protons; isotopes = same Z different mass.",
                    "Allotropes: different forms of same element (diamond/graphite).",
                    "Ionic/covalent/metallic bonding intuition.",
                ]
            ),
            h("Acids, bases, salts (daily life table)"),
            table(
                ["Substance", "Composition cue"],
                [
                    ["Baking soda", "NaHCO3"],
                    ["Washing soda", "Na2CO3·10H2O"],
                    ["Bleaching powder", "CaOCl2"],
                    ["Plaster of Paris", "CaSO4·½H2O"],
                    ["Heavy water", "D2O"],
                ],
            ),
            h("Environment & energy chemistry"),
            bullets(
                [
                    "pH < 7 acidic; acid rain from SOx/NOx.",
                    "CNG mainly methane; green hydrogen narrative (CA).",
                    "Polymers, soaps vs detergents — occasional questions.",
                    "Noble gases: filled shells → low reactivity (with known exceptions).",
                ]
            ),
            trick("Graphite conducts; diamond generally does not", "Allotrope properties differ."),
            *revise(
                [
                    "Isotope vs allotrope",
                    "Daily chemicals table",
                    "Acid rain gases",
                ]
            ),
        ],
    ),
    "Biology": note(
        "Biology — Body, Bugs, and Biotech",
        "Cell, human physiology cues, diseases, immunity, genetics — NCERT-first.",
        16,
        [
            story(
                "Biology questions reward calm NCERT reading: mitochondria make ATP, vaccines train immunity, antibiotics don't defeat viruses."
            ),
            h("Cell & genetics"),
            bullets(
                [
                    "Organelles: mitochondria (powerhouse), ribosomes (protein), nucleus (DNA).",
                    "DNA/RNA; chromosomes; gene editing (CRISPR) as CA-linked concept.",
                    "Photosynthesis in chloroplasts; respiration.",
                ]
            ),
            h("Human body & health"),
            table(
                ["Topic", "Hook"],
                [
                    ["Insulin", "Pancreas; diabetes link"],
                    ["Haemoglobin", "Oxygen transport"],
                    ["Vitamins", "C–scurvy; D–bones; B12–anaemia themes"],
                    ["Blood groups", "ABO + Rh; transfusion basics"],
                ],
            ),
            h("Diseases & immunity"),
            bullets(
                [
                    "Bacteria vs viruses; antibiotics ≠ antivirals generally.",
                    "Vaccines: live attenuated / inactivated / mRNA platforms (COVID learning).",
                    "Vector diseases: malaria (Plasmodium–Anopheles), dengue (Aedes).",
                    "TB — Mycobacterium; COVID — SARS-CoV-2.",
                ]
            ),
            callout("Herd immunity reduces spread for contagious diseases — not a moral slogan, an epidemiological idea.", "info"),
            *revise(
                [
                    "Organelle functions",
                    "Vaccine vs antibiotic",
                    "Disease–cause matches",
                ]
            ),
        ],
    ),
    "Space and Defence": note(
        "Space & Defence — ISRO to Missiles",
        "Launch vehicles, missions, navigation, and defence tech cues common in Prelims.",
        16,
        [
            story(
                "India's sky story runs from Aryabhata to Chandrayaan soft landings — Prelims asks names, purposes, and orbits more than rocket equations."
            ),
            h("ISRO launch vehicles"),
            bullets(
                [
                    "PSLV — workhorse; polar/SSO missions.",
                    "GSLV / LVM3 — heavier lifts; GTO capability narratives.",
                    "SSLV — small satellite quick launches.",
                ]
            ),
            h("Flagship missions"),
            table(
                ["Mission", "Takeaway"],
                [
                    ["Chandrayaan-3", "2023 soft landing near lunar south pole"],
                    ["Aditya-L1", "Solar observatory at L1"],
                    ["Mangalyaan (MOM)", "Mars orbiter"],
                    ["Gaganyaan", "Human spaceflight programme"],
                    ["NISAR", "ISRO–NASA earth observation"],
                    ["NAVIC/IRNSS", "Regional navigation"],
                ],
            ),
            h("Orbits & defence cues"),
            bullets(
                [
                    "LEO vs GEO (~36,000 km geostationary) — GEO appears fixed over equator.",
                    "Cryogenic engines use liquefied gases (not solid propellant).",
                    "Defence: ballistic missiles, BMD efforts, dual-use space awareness — know themes, avoid classified trivia.",
                ]
            ),
            trick("GEO period = 24h class intuition", "Matches Earth's rotation — appears stationary."),
            *revise(
                [
                    "PSLV/GSLV/LVM3 roles",
                    "Chandrayaan-3 / Aditya-L1 / Gaganyaan",
                    "NAVIC = regional navigation",
                ]
            ),
        ],
    ),
    "IT and Innovations": note(
        "IT & Innovations — Digital Public Infrastructure",
        "Computers, networks, AI, cybersecurity, and India's DPI stack (Aadhaar–UPI–Account Aggregator).",
        15,
        [
            story(
                "India's digital story is not only apps — it is public rails: identity, payments, and consent-based data that other apps can ride."
            ),
            h("Computing literacy"),
            bullets(
                [
                    "CPU, memory, storage; software vs hardware.",
                    "Internet vs WWW; IP basics; cloud vs edge computing (latency).",
                    "AI/ML: pattern learning; generative AI — capability + risk narratives.",
                    "Blockchain: distributed ledger; not magic — trust architecture.",
                    "Quantum computing: qubits/superposition — conceptual awareness.",
                ]
            ),
            h("India Stack / DPI"),
            diagram(
                "DPI layers (simplified)",
                ["Identity (Aadhaar)", "Payments (UPI)", "Data empowerment (AA/consent)"],
            ),
            bullets(
                [
                    "UPI — real-time payments; BHIM in ecosystem.",
                    "DigiLocker — document wallet.",
                    "ONDC — open network for commerce.",
                    "Semiconductor mission — strategic manufacturing.",
                ]
            ),
            h("Cybersecurity hygiene"),
            bullets(
                [
                    "Phishing; MFA; encryption; HTTPS/TLS.",
                    "Firewalls & patching; never share OTPs.",
                ]
            ),
            callout("5G design goals: higher bandwidth, lower latency, massive device density — vs 4G.", "info"),
            *revise(
                [
                    "DPI: Aadhaar–UPI–data consent",
                    "AI/blockchain/quantum one-liners",
                    "Cyber hygiene basics",
                ]
            ),
        ],
    ),
}
