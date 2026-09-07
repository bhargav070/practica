"""Full chapter notes for newly added UPSC Polity topics (Laxmikanth-complete coverage)."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    diagram,
    h,
    learn_more,
    note,
    numbers,
    p,
    revise,
    steps,
    story,
    table,
    timeline,
    trick,
)

POLITY_GAP_NOTES = {
    "Local Government": note(
        "Local Government — Panchayati Raj & Municipalities",
        "Part IX and IXA turn villages and cities into constitutional governments: structure, elections, finances, Schedules 11–12, and the federal politics of devolution.",
        28,
        [
            story(
                "A Gram Sabha under a banyan tree and a Municipal Corporation boardroom look different — but after the 73rd and 74th Amendments they share the same constitutional idea: democracy must reach the street where people live, not stop at the state capital."
            ),
            h("Why local government exists"),
            bullets(
                [
                    "Democratic decentralisation — decisions closer to citizens.",
                    "Efficient delivery of local public goods (water, sanitation, roads, primary services).",
                    "Political education and leadership pipeline from grassroots.",
                    "Article 40 (DPSP) already urged village panchayats; 73rd/74th gave hard constitutional teeth.",
                ]
            ),
            h("73rd Amendment (1992) — Panchayati Raj"),
            bullets(
                [
                    "Inserted Part IX (Arts 243–243O) and Eleventh Schedule (29 subjects).",
                    "Gram Sabha as foundation — persons registered in village electoral rolls.",
                    "Three-tier design in states above a population threshold: village, intermediate, district (small states may skip intermediate).",
                    "Direct elections to all seats at village level; chairpersons at intermediate/district often indirect as per state law.",
                    "Reservation for SCs/STs in proportion to population; not less than one-third seats for women (many states now 50%).",
                    "Five-year term; if dissolved, elections within six months.",
                    "State Election Commission (independent) conducts PRI elections.",
                    "State Finance Commission (every 5 years) recommends tax/grant sharing with PRIs.",
                    "District Planning Committee consolidates panchayat & municipality plans (Art 243ZD).",
                ]
            ),
            table(
                ["Body", "Typical level", "Core role"],
                [
                    ["Gram Sabha", "Village", "Approve plans, social audit ethos, identify beneficiaries"],
                    ["Gram Panchayat", "Village", "Execute local works & schemes"],
                    ["Panchayat Samiti / Block", "Intermediate", "Coordinate block development"],
                    ["Zila Parishad", "District", "District-level planning & oversight"],
                ],
                "Three-tier map",
            ),
            h("74th Amendment — Municipalities"),
            bullets(
                [
                    "Part IXA (Arts 243P–243ZG) and Twelfth Schedule (18 subjects).",
                    "Types: Nagar Panchayat (transitional), Municipal Council (smaller urban), Municipal Corporation (larger urban).",
                    "Ward Committees in larger municipalities.",
                    "Similar package: reservations, 5-year term, SEC elections, State FC, Metropolitan Planning Committee (Art 243ZE) for metros.",
                ]
            ),
            h("Eleventh vs Twelfth Schedule (memory)"),
            bullets(
                [
                    "11th Schedule (29): agriculture, land improvement, minor irrigation, animal husbandry, fisheries, social forestry, drinking water, poverty alleviation, education, health, roads, markets, welfare of weaker sections, public distribution, etc.",
                    "12th Schedule (18): urban planning, land use, roads/bridges, water supply, public health, fire services, urban forestry, slum improvement, amenities, burials, vital statistics, public amenities, regulation of slaughterhouses, etc.",
                ]
            ),
            h("PESA, 1996"),
            p(
                "Provisions of the Panchayats (Extension to Scheduled Areas) Act extends Part IX to Fifth Schedule areas with tribal self-rule safeguards: Gram Sabha centrality, control over minor forest produce, land alienation prevention, and customary modes of dispute resolution — high-yield Prelims topic."
            ),
            h("Finances & real-world frictions"),
            bullets(
                [
                    "Own taxes/fees + state grants + Central Finance Commission grants to local bodies.",
                    "Parallel bodies / line departments often bypass PRIs — a standing reform complaint.",
                    "Functional devolution varies widely by state; Constitution mandates structure more than uniform power.",
                    "Social audits (e.g., MGNREGA contexts) strengthen accountability where Gram Sabhas are active.",
                ]
            ),
            trick("SEC ≠ ECI", "State Election Commission runs local body polls; Election Commission of India runs Parliament/Assembly/President/VP."),
            callout("Prelims trap: Local government is a State subject, but Parts IX/IXA impose a constitutional floor of institutions, elections, and finance commissions.", "warning"),
            learn_more(
                "Committees that shaped PRIs",
                "Open when revising committee names.",
                [
                    table(
                        ["Committee", "Focus"],
                        [
                            ["Balwant Rai Mehta (1957)", "Democratic decentralisation; three-tier PR"],
                            ["Ashok Mehta (1977)", "Two-tier preference; political parties in PR"],
                            ["G.V.K. Rao (1985)", "District as pivot of planning"],
                            ["L.M. Singhvi (1986)", "Constitutional recognition of PRIs"],
                        ],
                    )
                ],
            ),
            *revise(
                [
                    "73rd → Part IX + 11th Schedule (29); 74th → Part IXA + 12th Schedule (18)",
                    "Gram Sabha foundation; SEC elections; State FC every 5 years",
                    "PESA for Scheduled Areas; DPC / MPC for planning",
                    "Women reservation ≥1/3 (many states 50%)",
                ]
            ),
        ],
    ),
    "State Executive": note(
        "State Executive — Governor, Chief Minister & Council of Ministers",
        "Part VI executive: constitutional head (Governor), real executive (CM + CoM), Advocate General, ordinances, and the politics of discretion.",
        26,
        [
            story(
                "At the state capital, two offices share one building's symbolism: the Governor who represents the constitutional order, and the Chief Minister who actually runs the government — until a hung Assembly or President's Rule makes their relationship the national headline."
            ),
            h("Governor (Arts 153–162)"),
            bullets(
                [
                    "Constitutional head of the State; executive power vested in Governor, exercised on aid and advice of CoM (except discretion).",
                    "Appointed by the President; holds office during pleasure of the President; usual term 5 years (not a fixed guarantee against removal).",
                    "Qualifications: citizen of India; 35 years of age; should not be MLA/MP (vacates seat if appointed).",
                    "Same person may be Governor of two or more states.",
                    "Oath before Chief Justice of the High Court (or senior-most judge).",
                    "Immunities similar in spirit to President for official acts; special protections in text.",
                ]
            ),
            h("Powers of the Governor"),
            table(
                ["Bucket", "What it covers"],
                [
                    ["Executive", "Appoints CM, ministers, Advocate General; nominates Anglo-Indian historically ended; makes rules; can seek information"],
                    ["Legislative", "Summons/prorogues/dissolves Assembly; addresses House; nominates to Council; assents/reserves/withholds bills; ordinances (Art 213)"],
                    ["Financial", "Causes budget to be laid; money bills need recommendation"],
                    ["Judicial", "Pardons/reprieves under Art 161 (state offences) — narrower than President's Art 72"],
                    ["Discretionary", "Hung House government formation; reserve bills; report under Art 356 contexts — heavily litigated"],
                ],
            ),
            h("Chief Minister & Council of Ministers"),
            bullets(
                [
                    "CM appointed by Governor — normally leader of majority in Assembly.",
                    "Other ministers appointed on CM's advice; collective responsibility to Legislative Assembly (Art 164(2)).",
                    "Individual responsibility for portfolio; resignation of CM usually sinks the ministry.",
                    "91st Amendment: CoM size capped (CM + 15% of Assembly strength; floor for small Assemblies).",
                    "Minister must become member of legislature within 6 months if not already.",
                    "Cabinet is the smaller political core inside the larger CoM — practice, not a separate constitutional office list.",
                    "Deputy CM is political practice, not a mandatory constitutional office.",
                ]
            ),
            h("Advocate General (Art 165)"),
            p("State analogue of Attorney General: qualified to be High Court judge; appointed by Governor; advises state government; right of audience in state courts; holds office during pleasure."),
            h("Ordinance power (Art 213)"),
            bullets(
                [
                    "When Legislature not in session; like temporary law.",
                    "Laid before Legislature; ceases if not approved in time / withdrawn.",
                    "Cannot bypass constitutional limits that bind ordinary legislation.",
                    "Compare with President's Art 123 — same logic, different territorial reach.",
                ]
            ),
            h("Discretion & Supreme Court guidance"),
            bullets(
                [
                    "Bommai, Nabam Rebia, and later floor-test jurisprudence cabin arbitrary dismissal of ministries.",
                    "Governor is not an alternate political centre — aid and advice is the default.",
                    "Reservation of bills for President (Art 200/201) is a Centre–State hinge.",
                ]
            ),
            trick("Art 161 vs Art 72", "Governor cannot pardon Court Martial sentences / Union law domains the way President can under Art 72."),
            callout("Pleasure doctrine for Governor ≠ five-year lock. Removal by Centre is political reality constrained by conventions and politics.", "warning"),
            *revise(
                [
                    "Governor: appointed by President; pleasure doctrine; dual-state possible",
                    "CM + CoM: collective responsibility to Assembly; size cap (91st)",
                    "Art 213 ordinances; Art 161 pardons (limited vs President)",
                    "Advocate General = state AG analogue",
                ]
            ),
        ],
    ),
    "State Legislature": note(
        "State Legislature — Assembly, Council & Law-Making",
        "Unicameral vs bicameral states, Money Bills, no joint sitting, Art 169 Councils, privileges, and budget control — the state's Parliament in miniature.",
        26,
        [
            story(
                "Think of the Vidhan Sabha as the state's Lok Sabha: it makes and breaks governments. Where a Vidhan Parishad exists, it is a revising chamber — useful, permanent, but never the equal of the Assembly on money or confidence."
            ),
            h("Composition (Art 168)"),
            bullets(
                [
                    "Every state has a Legislative Assembly; some also have a Legislative Council.",
                    "Assembly strength: related to population; maximum/minimum bands in Constitution; actual seats via Delimitation.",
                    "Council strength: not more than 1/3 of Assembly (and not less than 40) — with nuances for small states.",
                    "MLAs: direct election from territorial constituencies; some nominated categories historically limited.",
                    "MLCs: mixed electorate — local bodies, graduates, teachers, Assembly nominees, Governor nominees (Art 171 categories).",
                ]
            ),
            h("Creating / abolishing a Council (Art 169)"),
            steps(
                [
                    "State Assembly passes a resolution by special majority (not ordinary).",
                    "Parliament then enacts a law to create or abolish the Council.",
                    "Such law is not deemed a constitutional amendment under Art 368 — key Prelims point.",
                ]
            ),
            h("Duration & officers"),
            bullets(
                [
                    "Assembly: 5 years (extendable during Emergency as per rules that applied historically).",
                    "Council: permanent House; 1/3 retire every 2 years (like Rajya Sabha).",
                    "Speaker/Deputy Speaker of Assembly; Chairman/Deputy Chairman of Council.",
                    "Quorum typically one-tenth of total membership.",
                ]
            ),
            h("Legislative procedure differences vs Parliament"),
            table(
                ["Topic", "State rule to remember"],
                [
                    ["Money Bills", "Originate only in Assembly; Council can delay, not reject like LS primacy"],
                    ["Ordinary Bills", "Council can delay; ultimately Assembly prevails (no joint sitting)"],
                    ["Joint sitting", "No Art 108 equivalent for states"],
                    ["Governor's role", "Assent / withhold / reserve for President (Art 200)"],
                    ["Dissolution", "Only Assembly; Council is not dissolved"],
                ],
            ),
            h("Financial control"),
            bullets(
                [
                    "Annual financial statement; demands for grants; Appropriation; Finance Bill.",
                    "Cut motions express disapproval of expenditure.",
                    "Public Accounts / Estimates style committees (as constituted) scrutinise accounts & CAG reports.",
                ]
            ),
            h("Privileges & anti-defection"),
            bullets(
                [
                    "Privileges of state legislatures analogous to Parliament (Art 194).",
                    "Tenth Schedule anti-defection applies to MLAs/MLCs.",
                    "Disqualification decisions — Speaker/Chairman — with judicial review contours from SC.",
                ]
            ),
            trick("No joint sitting", "Deadlock in bicameral states is resolved by Assembly supremacy after delay — never a joint sitting."),
            callout("Art 169 law by Parliament after state resolution ≠ constitutional amendment. Easy trap.", "warning"),
            *revise(
                [
                    "Some states bicameral; Council via Art 169 (not Art 368 amendment)",
                    "Assembly confidence house; Council permanent; no joint sitting",
                    "Money Bills: Assembly primacy; Governor recommendation",
                    "Art 171 categories for MLC composition",
                ]
            ),
        ],
    ),
    "Centre-State Relations": note(
        "Centre–State Relations — Legislative, Administrative & Financial",
        "Seventh Schedule lists, residuary power, Arts 256–263, Finance Commission, GST Council, Emergencies, and the commissions that keep rewriting the federal bargain.",
        28,
        [
            story(
                "Indian federalism is a joint family house: rooms (states) have privacy, but the eldest (Union) holds the keys to defence, currency, and — in a crisis — the master switch called Emergency."
            ),
            h("Legislative relations"),
            bullets(
                [
                    "Art 245–255: territorial and subject-matter competence.",
                    "Seventh Schedule: Union List, State List, Concurrent List.",
                    "Residuary powers with Union (Art 248) — unlike classical US dual federalism.",
                    "Parliament can legislate on State List in national interest (Art 249), during Emergency (Art 250), by agreement of states (Art 252), for international treaties (Art 253).",
                    "Repugnancy on Concurrent List: Union law prevails (Art 254) with presidential assent route for state law in some cases.",
                ]
            ),
            table(
                ["List", "Illustrative subjects"],
                [
                    ["Union", "Defence, foreign affairs, atomic energy, currency, citizenship, railways, banking"],
                    ["State", "Police, public order, public health, agriculture, local government"],
                    ["Concurrent", "Criminal law/procedure, marriage, forests, education, economic & social planning"],
                ],
            ),
            h("Administrative relations"),
            bullets(
                [
                    "Art 256: states must comply with Union laws; Union may give directions.",
                    "Art 257: Union directions on communication routes / railway protection etc.",
                    "All-India Services (Art 312) — IAS/IPS/IFoS bind Centre and states in personnel.",
                    "Inter-State Council (Art 263) — recommendatory coordination body.",
                    "Zonal Councils — statutory (States Reorganisation Act), not Art 263 clones.",
                    "Full faith and credit (Art 261) across public acts/records/judicial proceedings.",
                ]
            ),
            h("Financial relations"),
            bullets(
                [
                    "Taxes: some levied by Centre & shared; some by states; GST dual model via Art 246A / 279A.",
                    "Finance Commission (Art 280) — tax devolution & grants; constitutional, every ~5 years.",
                    "Grants-in-aid (Art 275); discretionary grants (Art 282) debates.",
                    "GST Council — constitutional federal bargaining forum for indirect tax.",
                    "Borrowing: states need Centre's consent if indebted to Centre (Art 293 contours).",
                ]
            ),
            h("Emergency overlays"),
            bullets(
                [
                    "National Emergency: Centre can give directions; legislative competence expands.",
                    "President's Rule (Art 356): state executive/legislature can be assumed by Union — Bommai limits misuse.",
                    "Financial Emergency (Art 360): salary/money bill directions possible.",
                ]
            ),
            h("Reform commissions (names matter)"),
            table(
                ["Commission", "Theme"],
                [
                    ["Sarkaria", "Centre–State relations classic study"],
                    ["Punchhi", "Updated federal recommendations"],
                    ["Rajamannar (TN)", "State autonomy classic"],
                    ["NITI Aayog", "Cooperative/competitive federalism think-tank (non-constitutional) replacing Planning Commission"],
                ],
            ),
            trick("Residuary = Union", "If a brand-new subject appears (e.g., cyber in early debates historically), default instinct is Union residuary — confirm list placement."),
            callout("GST Council is constitutional (279A). NITI Aayog is not. Do not confuse the two.", "warning"),
            *revise(
                [
                    "Lists + residuary with Union; Art 254 repugnancy",
                    "Arts 256–257 directions; Art 263 Inter-State Council",
                    "Finance Commission vs GST Council vs NITI",
                    "Sarkaria/Punchhi; AIS under Art 312",
                ]
            ),
        ],
    ),
    "Elections": note(
        "Elections — Commission, Process, Law & Integrity",
        "Article 324 machinery, Representation of the People Acts, MCC, EVMs/VVPAT, delimitation, party symbols, and the basic-structure status of free and fair polls.",
        27,
        [
            story(
                "An election is a national trust exercise: millions of booths, one constitutional referee (the Election Commission), and a thick statute book that turns ballots into legitimacy."
            ),
            h("Election Commission (Art 324)"),
            bullets(
                [
                    "Superintendence, direction, control of elections to Parliament, state legislatures, President, Vice-President.",
                    "Multi-member body: CEC + ECs (number fixed by President).",
                    "Independence: tenure protections for CEC akin to SC judge removal standard; conditions of service protected.",
                    "Appointment framework has evolved via statute/judgments — watch current law for Prelims updates.",
                    "Regional Commissioners possible; secretariat assists.",
                ]
            ),
            h("Adult franchise & rolls"),
            bullets(
                [
                    "Art 326: elections to LS/Assemblies on adult suffrage; voting age 18 (61st Amendment).",
                    "Electoral rolls prepared constituency-wise; EPIC for identity; BLOs at ground level.",
                    "Qualifications/disqualifications: Constitution + RPA 1950/1951.",
                ]
            ),
            h("Conduct of elections"),
            table(
                ["Stage", "What happens"],
                [
                    ["Notification", "Election schedule announced"],
                    ["Nominations & scrutiny", "Candidate eligibility checked"],
                    ["Campaign", "MCC in force; expenditure limits; star campaigners"],
                    ["Polling", "EVM + VVPAT; postal ballots for notified categories"],
                    ["Counting & return", "Results; disputes via election petition in High Court"],
                ],
            ),
            h("Key instruments"),
            bullets(
                [
                    "Model Code of Conduct — guidelines for level playing field (not a statute, but enforceable via ECI powers).",
                    "Symbols Order — recognition of national/state parties; reserved symbols.",
                    "Delimitation Commission — readjust seats/boundaries (freeze history on LS seat numbers is a separate political-constitutional story).",
                    "NOTA — introduced after SC directions; does not elect a candidate.",
                    "VVPAT — voter-verifiable paper audit trail for EVM confidence.",
                ]
            ),
            h("Anti-defection & parties"),
            bullets(
                [
                    "Tenth Schedule — disqualification for defection; merger exceptions.",
                    "Party recognition by ECI based on poll performance criteria.",
                    "Inner-party democracy & funding transparency remain reform themes.",
                ]
            ),
            h("Disputes & offences"),
            bullets(
                [
                    "Election petitions for LS/Assembly — High Court; limited grounds; strict timelines.",
                    "Corrupt practices under RPA — bribery, undue influence, appeals to religion/caste in prohibited ways, etc.",
                    "Criminalisation debates: affidavit disclosure; disqualification on conviction thresholds.",
                ]
            ),
            trick("ECI ≠ SEC", "ECI: Parliament/Assembly/President/VP. SEC: Panchayats & Municipalities only."),
            callout("Free and fair elections are part of the basic structure discourse — democracy is not a disposable statute.", "info"),
            *revise(
                [
                    "Art 324 ECI; Art 326 adult suffrage (18 via 61st)",
                    "RPA + MCC + Symbols Order + Delimitation",
                    "EVM+VVPAT; NOTA; election petitions in HC",
                    "10th Schedule anti-defection",
                ]
            ),
        ],
    ),
    "Official Language": note(
        "Official Language — Union, States, Courts & Eighth Schedule",
        "Articles 343–351, Official Languages Act, Eighth Schedule languages, classical language status, and the politics of Hindi–English–mother tongue.",
        24,
        [
            story(
                "Language in the Constitution is a peace treaty: Hindi as the official language of the Union, English continuing by law, states free to choose, and a Schedule that lists India's linguistic dignity."
            ),
            h("Union official language (Art 343–344)"),
            bullets(
                [
                    "Hindi in Devanagari script is the official language of the Union; international form of Indian numerals.",
                    "English to continue for official purposes initially for 15 years from commencement — later extended by Official Languages Act, 1963 (as amended), so English continues alongside Hindi.",
                    "Art 344: Official Language Commission / Parliamentary committee architecture for progressive use of Hindi.",
                ]
            ),
            h("States & inter-governmental communication"),
            bullets(
                [
                    "Art 345: state legislature may adopt one or more languages as official language(s) of the state.",
                    "Art 346–347: inter-state / Union–state communication; special provisions for language spoken by a section of population.",
                    "Art 348: language of SC/HC and Bills/Acts — English as default authoritative text historically, with Hindi/other language authorisation routes.",
                    "Art 120 / 210: language of Parliament / state legislatures — Hindi or English with facilities.",
                ]
            ),
            h("Eighth Schedule"),
            bullets(
                [
                    "Lists recognised languages (originally 14; now 22 after additions).",
                    "Inclusion is symbolic/political recognition and linked to entitlements in language policy ecosystems.",
                    "English is NOT in the Eighth Schedule — yet used officially under law.",
                ]
            ),
            h("Special directives"),
            bullets(
                [
                    "Art 350: redress in language used in the Union/state.",
                    "Art 350A: mother-tongue instruction at primary stage for linguistic minority children.",
                    "Art 350B: Special Officer for linguistic minorities (Commissioner).",
                    "Art 351: Union duty to promote spread of Hindi and enrich it from other Indian languages (incl. Sanskrit vocabulary).",
                ]
            ),
            h("Classical language status"),
            p(
                "An executive cultural recognition (criteria-based) for languages with ancient heritage — distinct from Eighth Schedule listing. Prelims may ask which languages have classical status; verify latest list before the exam."
            ),
            h("Three-language formula & politics"),
            bullets(
                [
                    "Education policy tool for multilingual competence (Hindi, English, modern Indian language patterns vary by region).",
                    "Anti-Hindi agitations historically shaped the continuance of English.",
                    "Official Language Resolution 1968 — progressive Hindi use without imposing hardship.",
                ]
            ),
            trick("Schedule 8 ≠ official language automatically", "Being in Schedule 8 ≠ becoming Union official language. Union official language rules are Arts 343–344 + OLA."),
            callout("Authoritative texts of Central Acts in Hindi matter for legal certainty — translation is not casual.", "info"),
            *revise(
                [
                    "Art 343 Hindi; English continues via Official Languages Act",
                    "8th Schedule languages (count updates); English not listed",
                    "350A mother tongue; 350B Commissioner; 351 Hindi promotion",
                    "Art 348 courts/Acts language framework",
                ]
            ),
        ],
    ),
    "Non-Constitutional Bodies": note(
        "Non-Constitutional Bodies — Statutory, Executive & Regulators",
        "Bodies that run modern India without sitting in the original 1950 Parts: regulators, commissions, tribunals, and executive authorities — how they differ from constitutional bodies.",
        26,
        [
            story(
                "Beside the Constitution's named guardians (ECI, CAG, UPSC) stands a second city of institutions — SEBI, RBI, NHRC, NITI Aayog, CCI — created by Parliament or executive order to govern markets, rights, and policy."
            ),
            h("Typology (exam-critical)"),
            table(
                ["Type", "Created by", "Examples"],
                [
                    ["Constitutional", "Constitution text", "ECI, CAG, UPSC, Finance Commission, NHRC? (NHRC is statutory)"],
                    ["Statutory", "Act of Parliament/state", "SEBI, NHRC, CIC, Lokpal, NGT, TRAI, IRDAI, CCI"],
                    ["Executive", "Resolution / order", "NITI Aayog, Law Commission (typically), many advisory bodies"],
                    ["Judicial / tribunal", "Statute", "NGT, CAT, commercial courts ecosystems"],
                ],
            ),
            callout("NHRC is statutory (Protection of Human Rights Act), not a constitutional body like NCSC under Art 338. Classic trap.", "warning"),
            h("Economic regulators"),
            bullets(
                [
                    "RBI (RBI Act 1934) — monetary authority; banking regulation.",
                    "SEBI — capital markets.",
                    "IRDAI — insurance; PFRDA — pensions.",
                    "TRAI — telecom; CCI — competition law.",
                    "FSSAI — food safety standards.",
                    "UIDAI — Aadhaar ecosystem (statutory framework).",
                ]
            ),
            h("Rights & accountability institutions"),
            bullets(
                [
                    "NHRC / SHRCs — human rights.",
                    "Central Information Commission / SICs — RTI.",
                    "CVC — vigilance (statutory after CVC Act).",
                    "Lokpal / Lokayuktas — anti-corruption ombudsman model.",
                    "National Commissions for Women, Minorities, Backward Classes, Safai Karamcharis — mostly statutory (contrast NCSC/NCST constitutional).",
                ]
            ),
            h("Policy & planning"),
            bullets(
                [
                    "NITI Aayog (2015) replaced Planning Commission — cooperative federalism think-tank; not constitutional.",
                    "Law Commission — recommendatory law reform body.",
                    "National Development Council historically coordinated plans (executive era of Planning Commission).",
                ]
            ),
            h("Investigation & specialised agencies"),
            bullets(
                [
                    "CBI — DSPE Act + executive arrangements; consent & federal issues.",
                    "ED, NIA — statutory mandates for economic offences / terrorism investigation themes.",
                    "Special Investigation Teams — situational executive creations.",
                ]
            ),
            h("Tribunals & green governance"),
            bullets(
                [
                    "NGT — environmental disputes (statutory).",
                    "CAT — service matters.",
                    "Debate: tribunalisation vs High Court jurisdiction; SC scrutiny of appointments/independence.",
                ]
            ),
            trick("Constitutional vs statutory test", "Ask: is it named/created by the Constitution itself? If only by an Act → statutory."),
            learn_more(
                "Press Council & media ethics",
                "Optional depth.",
                [p("Press Council of India is a statutory media ethics body — not a censor board substitute.")],
            ),
            *revise(
                [
                    "Constitutional vs statutory vs executive — define with examples",
                    "NHRC statutory; NCSC/NCST constitutional",
                    "NITI ≠ Finance Commission; RBI/SEBI/CCI regulators",
                    "NGT/CAT tribunals; CBI legal basis debates",
                ]
            ),
        ],
    ),
    "Rights Issues and Governance": note(
        "Rights Issues & Governance — RTI, Welfare Rights, Ethics & Delivery",
        "From PIL and RTI to NFSA, RTE, disability/transgender rights, e-governance, and Second ARC ethics — the living edge of constitutionalism.",
        27,
        [
            story(
                "Rights on paper become real when a citizen can demand a ration card correction, a school seat, or an RTI reply — governance is the bridge between Part III promises and everyday dignity."
            ),
            h("Access to justice & PIL"),
            bullets(
                [
                    "PIL relaxed locus standi — courts as allies of the unrepresented.",
                    "Art 32 / 226 remain the constitutional highways.",
                    "Legal Services Authorities / Lok Adalats — free legal aid ethos (Art 39A spirit).",
                ]
            ),
            h("Transparency toolkit"),
            bullets(
                [
                    "RTI Act, 2005 — information as accountability; CIC/SIC appeals.",
                    "Exemptions (security, privacy, fiduciary) — balanced against disclosure.",
                    "Citizen's Charters — service standards & grievance time-limits.",
                    "CPGRAMS and state portals — digital grievance redress.",
                    "Whistleblower protection debates — exposing corruption safely.",
                ]
            ),
            h("Socio-economic rights statutes (high-yield)"),
            table(
                ["Law / framework", "Core promise"],
                [
                    ["RTE Act / Art 21A", "Education 6–14"],
                    ["NFSA", "Legal foodgrain entitlements"],
                    ["RPwD Act", "Disability rights & accessibility"],
                    ["Transgender Persons Act", "Identity, non-discrimination, welfare"],
                    ["Forest Rights Act", "Forest dwellers' rights"],
                    ["PEMSR / manual scavenging bans", "Dignity of sanitation workers"],
                    ["MGNREGA", "Demand-driven rural employment days"],
                ],
            ),
            h("e-Governance & Digital India"),
            bullets(
                [
                    "JAM trinity (Jan Dhan–Aadhaar–Mobile) + DBT to cut leakage.",
                    "UMANG, DigiLocker, MyGov — service & participation platforms.",
                    "ABDM / digital health — interoperable health data with consent themes.",
                    "e-Courts — judicial process digitisation.",
                    "Sevottam — public service delivery excellence model.",
                ]
            ),
            h("Ethics in governance (2nd ARC DNA)"),
            bullets(
                [
                    "Integrity, honesty, non-partisanship, accountability, transparency, responsiveness.",
                    "Code of ethics / conduct for civil services; conflict of interest rules.",
                    "Social audit — community oversight of schemes.",
                    "Gender budgeting — analysing budget impact on women/men.",
                ]
            ),
            h("Good governance principles"),
            numbers(
                [
                    "Participation & consensus orientation",
                    "Rule of law & human rights respect",
                    "Transparency & accountability",
                    "Equity, inclusiveness, effectiveness & efficiency",
                ]
            ),
            trick("FR vs statutory right", "Art 21A is FR; NFSA food entitlement is statutory. Both matter — different enforceability paths."),
            callout("Governance questions in Prelims often hide inside schemes + constitutional articles + ARC keywords.", "info"),
            *revise(
                [
                    "RTI + Citizen Charter + social audit",
                    "RTE/NFSA/RPwD/FRA/MGNREGA map",
                    "JAM–DBT; Digital India tools",
                    "2nd ARC ethics: integrity & accountability",
                ]
            ),
        ],
    ),
}
