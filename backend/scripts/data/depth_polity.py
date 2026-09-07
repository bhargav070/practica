"""Deep-dive supplements for Polity chapters (merged before Quick revision)."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, timeline, trick

POLITY_DEPTH: dict[str, list[dict]] = {
    "Historical Background": [
        h("Act-by-act traps UPSC loves"),
        table(
            ["Trap statement", "Correct position"],
            [
                ["1858 created Governor-General of Bengal", "1858 created Secretary of State; GG already existed, became Viceroy"],
                ["1909 introduced dyarchy", "Dyarchy = 1919; 1909 = separate electorates"],
                ["1935 gave complete independence", "Dominion path later; 1935 = provincial autonomy + proposed federation"],
                ["Simon Commission had Indian members", "All-British → 'Go Back Simon'"],
            ],
        ),
        learn_more(
            "Government of India Act 1935 — full exam map",
            "Open when revising federal features borrowed into 1950.",
            [
                bullets(
                    [
                        "All-India Federation (never fully implemented — princely states didn't join as envisaged).",
                        "Provincial autonomy; dyarchy abolished in provinces; dyarchy at Centre (not workable).",
                        "Bicameralism in six provinces; Federal Court; RBI already (1935 Act era).",
                        "Separate electorates continued; residuary powers with GG.",
                        "Abolished Council of India; expanded franchise still limited.",
                    ]
                ),
                p("Borrowed into Constitution: federal scheme idea, office of Governor, emergency ideas, Public Service Commissions, judiciary structure cues."),
            ],
        ),
        bullets(
            [
                "August Offer (1940), Cripps (1942), Wavell Plan, Cabinet Mission (1946) — link to Making of Constitution.",
                "Indian Independence Act 1947: lapse of paramountcy; two dominions; Constituent Assemblies become sovereign.",
            ],
            "Bridge to 1947",
        ),
    ],
    "Making of Constitution": [
        h("Composition & working details"),
        bullets(
            [
                "Total membership originally 389 (British India + princely states allocation); after Partition ~299 worked for India.",
                "Elections to Assembly: proportional representation by provincial assemblies.",
                "Eight major committees; Drafting Committee most examined in Prelims.",
                "Constitution came partly into force earlier (citizenship, elections, provisional Parliament provisions) — full commencement 26 Jan 1950.",
            ]
        ),
        learn_more(
            "Objectives Resolution — what it promised",
            "Useful for Preamble linkages.",
            [
                p("Declared India independent sovereign republic; justice social/economic/political; equality; minority safeguards; territorial integrity — later crystallised in Preamble language."),
            ],
        ),
        table(
            ["Person", "Role worth memorising"],
            [
                ["B.N. Rau", "Constitutional Adviser; prepared initial draft"],
                ["S.N. Mukherjee", "Chief Draftsman"],
                ["H.C. Mukherjee", "Vice-President of Assembly (often asked)"],
                ["Ambedkar", "Drafting Committee Chair — 'chief architect' label"],
            ],
        ),
    ],
    "Salient Features": [
        h("Federal vs unitary feature checklist"),
        table(
            ["Federal features", "Unitary / strong-Centre features"],
            [
                ["Two governments; division of powers", "Single Constitution; single citizenship"],
                ["Bicameralism; independent judiciary", "Strong Centre; residuary with Centre"],
                ["Rigid amendment for some parts", "Unequal RS representation; AIS; Emergency"],
            ],
        ),
        learn_more(
            "Parliamentary vs Presidential (India chose parliamentary)",
            "Comparison questions appear regularly.",
            [
                bullets(
                    [
                        "India: nominal + real executive; collective responsibility to LS.",
                        "USA: fixed tenure President; separation of powers sharper.",
                        "India also has judicial review (US-like) and federalism with unitary bias.",
                    ]
                )
            ],
        ),
        callout("Length reasons: historical detail, geographical size, single constitution for Centre & States, legalistic drafting.", "info"),
    ],
    "Preamble": [
        h("Keyword precision"),
        bullets(
            [
                "Justice: social, economic, political — not only legal justice.",
                "Liberty: thought, expression, belief, faith, worship — Art 19/25 family echoes.",
                "Equality: status and opportunity — Arts 14–18 echo.",
                "Fraternity: dignity of individual + unity and integrity of nation (integrity added 1976).",
            ]
        ),
        learn_more(
            "Berubari → Kesavananda on Preamble",
            "Case progression for doctrine lovers.",
            [
                p("Berubari (1960): Preamble not part of Constitution (older view). Kesavananda (1973): Preamble is part of Constitution and relevant to basic structure identity."),
            ],
        ),
        trick("Socialist & Secular", "Added by 42nd Amendment 1976 — also added 'unity and integrity' language to fraternity clause."),
    ],
    "Citizenship": [
        h("Citizen-only vs person rights (revision table)"),
        table(
            ["Typically citizens", "Persons (citizens + foreigners)"],
            [
                ["Art 15, 16, 19", "Art 14, 20, 21, 22"],
                ["Art 29, 30", "Art 25–28 broadly (with nuances)"],
            ],
        ),
        learn_more(
            "OCI / PIO / dual citizenship myths",
            "CA × polity overlap.",
            [
                bullets(
                    [
                        "India does not generally allow dual citizenship.",
                        "OCI is a statutory status — multiple entry lifelong visa-like benefits; no political rights.",
                        "Citizenship Amendment Act debates are statutory (Art 11 space) — read with constitutional equality themes carefully.",
                    ]
                )
            ],
        ),
        p("Domicile for Art 5 commencement questions is a classic trap — it referred to domicile in India territory at commencement, not modern state domicile politics."),
    ],
    "Fundamental Rights": [
        h("Article 14–18 depth"),
        bullets(
            [
                "Art 14: equality before law (UK) + equal protection (US) — reasonable classification allowed if intelligible differentia + rational nexus.",
                "Art 15: no discrimination on religion, race, caste, sex, place of birth; special provisions for women/children/backward classes evolve via amendments.",
                "Art 16: equality in public employment; reservation jurisprudence (creamy layer, quantifiable data, EWS 103rd Amendment — know existence).",
                "Art 17: untouchability abolished — absolute in spirit; offence punishable by law.",
                "Art 18: no titles (except military/academic); foreign titles need consent.",
            ]
        ),
        h("Article 19–22 depth"),
        bullets(
            [
                "Art 19(1)(a)–(g): speech, assembly, association, movement, residence, profession — citizens only.",
                "Reasonable restrictions are ground-specific; 'public order' ≠ 'law and order' in SC nuance sometimes tested.",
                "Art 20: ex post facto, double jeopardy, self-incrimination — available to persons; cannot be suspended in Emergency.",
                "Art 21: procedure must be fair (Maneka); privacy (Puttaswamy); many socio-economic readings.",
                "Art 21A: RTE 6–14; Art 22: safeguards in preventive detention & arrest (know structure).",
            ]
        ),
        learn_more(
            "Landmark FR cases (Prelims-facing)",
            "Open for case–doctrine matching.",
            [
                table(
                    ["Case", "Holding cue"],
                    [
                        ["A.K. Gopalan", "Early narrow reading of Art 21"],
                        ["Maneka Gandhi (1978)", "Fair, just, reasonable procedure"],
                        ["Kesavananda (1973)", "Basic structure (amendment context)"],
                        ["Minerva Mills (1980)", "FR–DPSP balance"],
                        ["SR Bommai (1994)", "Secularism; judicial review of 356"],
                        ["Puttaswamy (2017)", "Privacy as FR under 21"],
                        ["Indira Sawhney (1992)", "Reservation / creamy layer themes"],
                    ],
                )
            ],
        ),
        callout("Armed forces: Parliament may restrict FRs for forces (Art 33). Martial law provisions (Art 34) are rarely asked but exist.", "info"),
    ],
    "DPSP": [
        h("Article walk (high-yield)"),
        table(
            ["Article", "Directive"],
            [
                ["38", "Social order & minimise inequalities"],
                ["39", "Livelihood, equal pay, resources, child health"],
                ["39A", "Equal justice & free legal aid"],
                ["40", "Village panchayats"],
                ["41", "Right to work, education, public assistance"],
                ["42", "Just & humane work; maternity relief"],
                ["43 / 43A", "Living wage; worker participation"],
                ["44", "Uniform Civil Code"],
                ["45", "Early childhood care & education (post-86th change)"],
                ["46", "SC/ST/weaker sections educational-economic interests"],
                ["47", "Nutrition, standard of living, prohibit intoxicants"],
                ["48 / 48A", "Agriculture/animal husbandry; environment"],
                ["49", "Protect monuments"],
                ["50", "Separate judiciary from executive"],
                ["51", "International peace & just international order"],
            ],
        ),
        learn_more(
            "Which DPSPs became justiciable-ish via laws/FRs?",
            "Shows FR–DPSP synergy without claiming DPSPs are enforceable.",
            [
                bullets(
                    [
                        "Panchayats → 73rd Amendment (Part IX).",
                        "Education → Art 21A / RTE Act.",
                        "Environment → Art 21 readings + 48A/51A.",
                        "Legal aid → 39A + statutes/legal services authorities.",
                    ]
                )
            ],
        ),
    ],
    "Fundamental Duties": [
        h("Duties linked to other Parts"),
        bullets(
            [
                "Respect Constitution/Flag/Anthem ↔ sovereignty symbolism.",
                "Protect environment ↔ Art 48A DPSP + Art 21 jurisprudence.",
                "Scientific temper ↔ modernity & reform themes in questions.",
                "Education duty ↔ Art 21A pair (86th Amendment package).",
            ]
        ),
        learn_more(
            "Enforceability debate",
            "Short depth.",
            [
                p("Duties are non-justiciable, but Parliament can enforce via law (e.g., statutes on disrespect of national symbols). Courts may read duties while interpreting laws/FRs."),
            ],
        ),
        trick("Swaran Singh → 42nd → duties", "Same Emergency-era amendment cluster as Socialist/Secular in Preamble."),
    ],
    "Amendment of Constitution": [
        h("What needs state ratification? (illustrative)"),
        bullets(
            [
                "Election of President; extent of executive power Union/States.",
                "Supreme Court / High Courts design touching federal balance.",
                "Distribution of legislative powers; Seventh Schedule.",
                "Representation of states in Parliament.",
                "Article 368 itself.",
            ]
        ),
        learn_more(
            "Basic structure vs amendment power — one paragraph",
            "Keep this crystal clear.",
            [
                p("Parliament can amend any part under Art 368, including FRs, but cannot abrogate basic structure. Judicial review polices that line. This is the Kesavananda settlement."),
            ],
        ),
        callout("Amendment bill ≠ ordinary bill: no joint sitting; special majorities; mandatory assent.", "warning"),
    ],
    "Basic Structure": [
        h("How to use doctrine in MCQs"),
        bullets(
            [
                "If a statement says 'Parliament can destroy judicial review by amendment' → False.",
                "If it says 'basic structure is listed in Schedule X' → False.",
                "If it says 'Kesavananda propounded basic structure' → True.",
                "Secularism, free & fair elections, federalism, rule of law — commonly accepted features.",
            ]
        ),
        timeline(
            [
                ("1973", "Kesavananda — doctrine born"),
                ("1975", "Election case — applied to invalidate constitutional amendment bits"),
                ("1980", "Minerva Mills — limited clauses of 42nd; harmony FR/DPSP"),
                ("1994+", "Bommai etc. — secularism/democracy reinforced"),
            ]
        ),
    ],
    "Parliament": [
        h("Budget procedure (compressed)"),
        bullets(
            [
                "Presentation → general discussion → scrutiny by committees → voting on demands for grants (LS) → Appropriation Bill → Finance Bill.",
                "Guillotine: pending demands voted at end of allotted time.",
                "Cut motions only in Lok Sabha on demands.",
                "Vote on Account / special grants / excess grants — occasional Prelims vocab.",
            ]
        ),
        learn_more(
            "Rajya Sabha special powers",
            "Counter the myth that RS is powerless.",
            [
                bullets(
                    [
                        "Art 249: national interest State List legislation.",
                        "Art 312: All-India Services creation resolution.",
                        "Equal role in constitutional amendment & impeachment-type processes.",
                        "Cannot be dissolved; continuity of federal chamber.",
                    ]
                )
            ],
        ),
        table(
            ["Bill type", "Joint sitting?", "RS role"],
            [
                ["Ordinary", "Yes possible (Art 108)", "Full"],
                ["Money", "No", "Recommend only; 14 days"],
                ["Constitutional amendment", "No", "Must pass separately"],
                ["Financial (not Money)", "Yes possible", "Full (unlike Money Bill)"],
            ],
        ),
    ],
    "President": [
        h("Ordinance (Art 123) — limits"),
        bullets(
            [
                "Only when both Houses not in session (Parliament).",
                "Same force as Act; must be laid; ceases if not approved within 6 weeks of reassembly.",
                "Cannot create a permanent parallel legislature — judicial checks on re-promulgation abuse (Krishna Kumar Singh themes).",
                "Governor has Art 213 for states.",
            ]
        ),
        learn_more(
            "Pardon power Art 72 vs Governor Art 161",
            "Comparison favourite.",
            [
                table(
                    ["Point", "President", "Governor"],
                    [
                        ["Court-martial", "Yes", "No"],
                        ["Death sentence", "Yes", "Yes (with nuances in practice/advice)"],
                        ["Union law offences", "Yes", "Limited to state law domain"],
                    ],
                )
            ],
        ),
        p("Impeachment (Art 61): charge by either House; investigation by other House; 2/3 of total membership majorities — detailed majority rules are textbook-tested."),
    ],
    "Prime Minister": [
        h("PM vs President — who does what"),
        table(
            ["Function", "Real locus"],
            [
                ["Policy & appointments list", "PM/Cabinet advice"],
                ["Dissolution advice", "PM (political), President (formal)"],
                ["International negotiation lead", "PM/government"],
                ["Ceremonial headship", "President"],
            ],
        ),
        bullets(
            [
                "Coalition era: CM/PM coordination politics; Common Minimum Programme — political, not constitutional.",
                "Deputy PM is political practice, not a constitutional office requirement.",
            ]
        ),
    ],
    "Council of Ministers": [
        h("Cabinet committees & confidentiality"),
        bullets(
            [
                "Cabinet Committees (Political Affairs, Security, Economic Affairs, etc.) — extra-constitutional organisational devices.",
                "Collective responsibility requires confidentiality of Cabinet discussions.",
                "Minister can speak freely inside; publicly must defend Cabinet line or resign.",
            ]
        ),
        learn_more(
            "91st Amendment package",
            "Size cap + defection-linked disqualification themes.",
            [
                p("Capped CoM size; strengthened anti-defection related disqualification effects on ministerial berths — read with Tenth Schedule notes when revising Parliament."),
            ],
        ),
    ],
    "Judiciary": [
        h("Jurisdiction drills"),
        bullets(
            [
                "Art 131: Union–State / State–State legal rights disputes — original exclusive.",
                "Art 136: SLP — discretionary; very wide.",
                "Art 141: precedent binding on all courts.",
                "Art 142: complete justice — powerful but not a substitute for rewriting Constitution.",
                "Art 143: advisory; not binding like a decree, but authoritative guidance.",
            ]
        ),
        learn_more(
            "Judicial review sources",
            "Short map.",
            [
                bullets(
                    [
                        "Art 13 (FRs), constitutional ultra vires, basic structure review of amendments.",
                        "Writs 32/226; federal disputes 131.",
                        "Review is basic structure — cannot be ousted easily.",
                    ]
                )
            ],
        ),
        callout("Transfer of HC judges / collegium opacity debates are Mains-heavy; Prelims needs 'collegium is judge-made, NJAC struck down' one-liner.", "info"),
    ],
    "Federalism": [
        h("Legislative / administrative / financial — three drawers"),
        table(
            ["Drawer", "Key articles / ideas"],
            [
                ["Legislative", "245–255; Lists; 249–253 overrides"],
                ["Administrative", "256–263; directions; AIS; Inter-State Council"],
                ["Financial", "268–281; FC; GST 279A; grants; borrowing"],
            ],
        ),
        learn_more(
            "Sarkaria & Punchhi (awareness)",
            "Commissions on Centre–State relations.",
            [
                p("Sarkaria (1980s) and Punchhi recommended cooperative federalism practices — appointments of Governors, use of 356, etc. Know existence and thrust, not every recommendation."),
            ],
        ),
        trick("Residuary = Centre (Art 248 / Entry 97 Union List)", "Opposite of USA in textbook comparisons."),
    ],
    "Emergency Provisions": [
        h("Effects comparison sheet"),
        table(
            ["Aspect", "352", "356", "360"],
            [
                ["Who runs?", "Centre dominates states", "State executive assumed by President", "Financial directions / salary cuts possible"],
                ["Legislature", "Parliament can make state laws", "Parliament/state under President's authority", "Money bills subordination themes"],
                ["Rights impact", "Art 19 scheme; 20–21 protected", "No automatic FR suspension like 352", "No FR suspension like 352"],
            ],
        ),
        learn_more(
            "Bommai rules of thumb",
            "Must-know for 356.",
            [
                bullets(
                    [
                        "Proclamation justiciable.",
                        "Floor test preferred to decide majority.",
                        "Secularism part of basic structure — malafide 356 can fall.",
                        "Dissolution of Assembly not automatic first step.",
                    ]
                )
            ],
        ),
    ],
    "Constitutional Bodies": [
        h("Removal & composition cues"),
        table(
            ["Office", "Removal / composition cue"],
            [
                ["CEC/ECs", "CEC removal like SC judge; ECs on CEC recommendation (classic text)"],
                ["CAG", "Like SC judge; no further govt office"],
                ["UPSC members", "President; removal grounds in Constitution"],
                ["FC members", "Qualified persons; constituted every 5 years"],
                ["AG", "Holds office during President's pleasure; ineligible for voting in House but can participate"],
            ],
        ),
        learn_more(
            "Constitutional vs statutory vs executive — drill",
            "Highest ROI comparison.",
            [
                table(
                    ["Type", "Examples"],
                    [
                        ["Constitutional", "ECI, UPSC, CAG, FC, GST Council, NCSC/NCST"],
                        ["Statutory", "NHRC, Lokpal, SEBI, RBI (statutory corporation), NGT"],
                        ["Executive", "NITI Aayog, many missions/authorities by resolution"],
                    ],
                )
            ],
        ),
        callout("Finance Commission recommends; GST Council decides GST structure/rates — don't swap verbs.", "warning"),
    ],
}
