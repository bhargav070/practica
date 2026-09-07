"""Comprehensive Polity chapter notes for UPSC Prelims."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    chart,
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

POLITY_NOTES = {
    "Historical Background": note(
        "Historical Background — From Company to Crown to Constitution",
        "Every major colonial Act quietly rehearsed a piece of the future Republic. Read this as the origin story of Indian constitutional design.",
        18,
        [
            story(
                "Imagine the East India Company as a trading firm that slowly turned into a government. Parliament in London kept writing 'company memos' that became constitutional DNA — Governor-General, councils, elections, federal lists — until Indians wrote their own ending in 1950."
            ),
            h("Company rule: the first scaffolding"),
            table(
                ["Act", "Year", "What it introduced (exam core)"],
                [
                    ["Regulating Act", "1773", "Governor-General of Bengal + Council; Supreme Court at Calcutta; first centralising step"],
                    ["Pitt's India Act", "1784", "Board of Control; dual control (Crown + Company)"],
                    ["Charter Act", "1813", "Ended Company trade monopoly (except tea/China); education grant ₹1 lakh"],
                    ["Charter Act", "1833", "GG of Bengal → GG of India; centralised legislation; open civil service competition promised"],
                    ["Charter Act", "1853", "Separated legislative & executive functions of GG's council; open competition for ICS began"],
                ],
            ),
            trick("1773 → 1784 → 1833", "Regulating starts control; Pitt shares control; 1833 centralises India under one GG."),
            h("Crown rule after 1857"),
            timeline(
                [
                    ("1858", "GoI Act — Company ends; Secretary of State + India Council; Viceroy"),
                    ("1861", "Indian Councils Act — portfolio system; Indians nominated to legislative councils"),
                    ("1892", "Councils expanded; indirect election beginnings"),
                    ("1909", "Morley-Minto — separate electorates for Muslims"),
                    ("1919", "Montagu-Chelmsford — dyarchy in provinces; bicameralism at Centre"),
                    ("1935", "GoI Act — provincial autonomy; proposed All-India Federation; RBI; Federal Court"),
                    ("1947", "Indian Independence Act — two dominions; Constituent Assemblies sovereign"),
                ],
                "Constitutional milestones",
            ),
            h("What 1919 and 1935 really changed"),
            bullets(
                [
                    "1919 (Montford): Dyarchy in provinces — reserved subjects with Governor, transferred with ministers.",
                    "Central legislature became bicameral; response to Home Rule / nationalist pressure after WWI.",
                    "1935: Dyarchy abolished in provinces; provincial autonomy; dyarchy introduced at Centre (never fully worked).",
                    "1935 lists (Federal/Provincial/Concurrent) inspired Seventh Schedule; office of Governor retained.",
                    "Federal Court (1937) foreshadowed Supreme Court; RBI created under this era's financial architecture.",
                ]
            ),
            diagram(
                "Path to constitutional government",
                ["Company Raj", "Crown Raj", "Dominion (1947)", "Republic (1950)"],
            ),
            learn_more(
                "Separate electorates & communal award",
                "High-yield for modern history + polity overlap; open only if revising deeply.",
                [
                    p("1909 introduced communal electorates. 1932 Communal Award extended them; Poona Pact revised depressed classes representation between Gandhi and Ambedkar."),
                    callout("Prelims loves: Morley-Minto = separate electorates; Montford = dyarchy; 1935 = provincial autonomy.", "warning"),
                ],
            ),
            *revise(
                [
                    "1773 Regulating Act = GG of Bengal + SC Calcutta",
                    "1858 = Crown rule; 1919 dyarchy provinces; 1935 provincial autonomy",
                    "1935 Act = biggest single source of constitutional borrowing for structure",
                ]
            ),
        ],
    ),
    "Making of Constitution": note(
        "Making of the Constitution — Assembly, Drafting, Adoption",
        "How a war-weary subcontinent wrote the rulebook of a Republic — people, committees, dates, and debates that still appear in Prelims.",
        16,
        [
            story(
                "Picture a hall in New Delhi, December 1946: members elected indirectly from provincial assemblies, debating freedom while Partition storms gather. Over nearly three years they argue, draft, amend — and on 26 November 1949 they sign a promise to themselves."
            ),
            h("Constituent Assembly essentials"),
            bullets(
                [
                    "Constituted under Cabinet Mission Plan (1946); first sitting 9 December 1946.",
                    "Not elected by universal adult franchise; indirect election + princely nominees.",
                    "Muslim League initially boycotted; after Partition, Assembly for India continued.",
                    "Objective Resolution (Nehru, Dec 1946) later shaped the Preamble.",
                    "Dr. Rajendra Prasad — President of Assembly; B.R. Ambedkar — Drafting Committee Chair; B.N. Rau — Constitutional Adviser.",
                ]
            ),
            table(
                ["Committee", "Chair / note"],
                [
                    ["Drafting Committee", "B.R. Ambedkar"],
                    ["Union Powers / Union Constitution", "Jawaharlal Nehru (key committees)"],
                    ["Provincial Constitution", "Sardar Patel"],
                    ["Advisory Committee (FRs etc.)", "Sardar Patel"],
                    ["Flag Committee", "Rajendra Prasad"],
                ],
                "Key committees (exam-facing)",
            ),
            timeline(
                [
                    ("9 Dec 1946", "First meeting of Constituent Assembly"),
                    ("13 Dec 1946", "Objectives Resolution moved"),
                    ("29 Aug 1947", "Drafting Committee appointed"),
                    ("26 Nov 1949", "Constitution adopted (some articles earlier)"),
                    ("26 Jan 1950", "Constitution commenced — Republic Day"),
                ]
            ),
            h("Numbers that stick"),
            bullets(
                [
                    "Drafting Committee: 7 members (Ambedkar chair).",
                    "Assembly took about 2 years 11 months 18 days; 11 sessions.",
                    "Originally 395 Articles in 22 Parts and 8 Schedules (later expanded by amendments).",
                    "Constitution Day = 26 November; Republic Day = 26 January (chosen for 1930 Purna Swaraj anniversary).",
                ]
            ),
            trick("Adopted vs Commenced", "Adopted 26 Nov 1949; Commenced 26 Jan 1950. Never swap these in Prelims."),
            callout("Ambedkar called Article 32 the 'heart and soul' — but that belongs to FR notes; here remember his role as chief architect of the draft.", "info"),
            *revise(
                [
                    "Cabinet Mission → Assembly; Ambedkar Drafting Chair; Prasad President",
                    "Objectives Resolution → Preamble DNA",
                    "26 Nov 1949 adopt / 26 Jan 1950 commence",
                ]
            ),
        ],
    ),
    "Salient Features": note(
        "Salient Features — The Constitution's Personality",
        "Length, blend of rigidity/flexibility, parliamentary system, FRs, DPSPs, judicial review, quasi-federal design — the exam's favourite 'identity card' of the Constitution.",
        17,
        [
            story(
                "If the Constitution were a person, this chapter is its personality test: talkative (longest), practical (borrowed wisely), firm yet bendable (amendable with limits), and allergic to absolute power (checks everywhere)."
            ),
            h("Core features you must own"),
            bullets(
                [
                    "Lengthiest written constitution — detailed admin provisions, Schedules, borrowed ideas, size of India.",
                    "Drawn from many sources but uniquely Indian in synthesis.",
                    "Blend of rigidity and flexibility (Art 368 routes differ by subject).",
                    "Federal system with unitary bias (strong Centre, single Constitution, All-India Services, Emergency).",
                    "Parliamentary form of government (nominal head + real CoM responsible to Lok Sabha).",
                    "Fundamental Rights + Directive Principles + Fundamental Duties.",
                    "Independent integrated judiciary with judicial review.",
                    "Secular state; universal adult franchise; single citizenship; independent agencies (ECI, CAG, UPSC).",
                ]
            ),
            table(
                ["Borrowed feature", "Source (standard list)"],
                [
                    ["Parliamentary government, rule of law ideas", "UK"],
                    ["Fundamental Rights, judicial review, impeachment ideas", "USA"],
                    ["DPSP", "Ireland"],
                    ["Federation with strong Centre / concurrent list ideas", "Canada / Australia influences"],
                    ["Suspension of rights in Emergency (historical Weimar influence discussed in texts)", "Germany (Weimar) — often listed for Emergency"],
                    ["Procedure established by law (Art 21 original phrase)", "Japan"],
                    ["Republic / ideals in Preamble influence", "France (liberty, equality, fraternity phraseology)"],
                    ["Amendment procedure influence", "South Africa (often cited)"],
                ],
            ),
            trick("Quasi-federal one-liner", "Federal in normal times, unitary in Emergency — classic Prelims phrase."),
            diagram(
                "Power map (simplified)",
                ["People", "Constitution", "Organs (Legislature/Executive/Judiciary)"],
            ),
            learn_more(
                "Unitary bias — checklist",
                "Useful when a question lists federal vs unitary features.",
                [
                    bullets(
                        [
                            "Single Constitution; single citizenship",
                            "Strong Centre; residuary powers with Centre",
                            "Unequal Rajya Sabha representation",
                            "All-India Services; Emergency provisions",
                            "Parliament can legislate on State List in special cases (Arts 249, 250, 252, 253)",
                        ]
                    )
                ],
            ),
            *revise(
                [
                    "Longest written + quasi-federal + parliamentary + judicial review",
                    "Borrowings table is a perpetual PYQ farm",
                    "Blend of rigidity & flexibility via Art 368 routes",
                ]
            ),
        ],
    ),
    "Preamble": note(
        "Preamble — The Moral Compass of the Constitution",
        "Source of authority, nature of Indian state, and objectives — plus the 42nd Amendment and basic-structure link.",
        14,
        [
            story(
                "Think of the Preamble as the Constitution's opening monologue: who is speaking (We, the People), what India is (Sovereign Socialist Secular Democratic Republic), and what we promise each other (Justice, Liberty, Equality, Fraternity)."
            ),
            h("Text anatomy"),
            bullets(
                [
                    "Source: 'We, the people of India' → popular sovereignty.",
                    "Nature: Sovereign, Socialist, Secular, Democratic, Republic.",
                    "Objectives: Justice (social, economic, political); Liberty (thought, expression, belief, faith, worship); Equality (status and opportunity); Fraternity (dignity + unity and integrity of the Nation).",
                    "Date of adoption mentioned: 26 November 1949.",
                ]
            ),
            table(
                ["Keyword", "Exam meaning"],
                [
                    ["Sovereign", "External & internal freedom; not a dependency"],
                    ["Socialist", "Added 1976; aims at reducing inequality (not a rigid economic dogma in SC reading)"],
                    ["Secular", "Added 1976; equal respect / no state religion (SR Bommai: basic structure)"],
                    ["Democratic", "Government by people; adult franchise; responsible government"],
                    ["Republic", "Elected head of state (not hereditary monarch)"],
                ],
            ),
            timeline(
                [
                    ("1949", "Preamble adopted"),
                    ("1976", "42nd Amendment adds Socialist, Secular, Integrity"),
                    ("1973", "Kesavananda — Preamble is part of Constitution; basic structure born"),
                    ("1994", "SR Bommai — secularism as basic structure"),
                ]
            ),
            trick("JLEF", "Justice, Liberty, Equality, Fraternity — 'Just Laws Ensure Freedom'."),
            callout("Preamble is not directly enforceable as a right, but guides interpretation and is part of the Constitution.", "info"),
            learn_more(
                "Can the Preamble be amended?",
                "Short depth note for amendment + basic structure crossovers.",
                [
                    p("Yes, under Article 368, but subject to basic structure. 42nd Amendment did amend it. You cannot destroy the Constitution's identity via Preamble games."),
                ],
            ),
            *revise(
                [
                    "We the People = source; SSSDR = nature; JLEF = objectives",
                    "42nd Amendment additions; Kesavananda on Preamble",
                ]
            ),
        ],
    ),
    "Citizenship": note(
        "Citizenship — Part II & the Citizenship Act",
        "Single citizenship, constitutional transitional provisions (Arts 5–11), and statutory rules of acquisition and loss.",
        15,
        [
            story(
                "Unlike the USA's dual state-national citizenship idea, India chose one citizenship for one Republic — simpler for unity, sharper for rights that say 'citizen only'."
            ),
            h("Constitutional frame (Articles 5–11)"),
            bullets(
                [
                    "Part II deals with citizenship at the commencement of the Constitution and empowers Parliament.",
                    "Article 5–10: who became citizen at commencement (domicile + birth/residence rules of that moment).",
                    "Article 9: voluntary acquisition of foreign citizenship → ceases to be Indian citizen (constitutional statement for that context).",
                    "Article 11: Parliament may regulate citizenship by law → Citizenship Act, 1955 (as amended).",
                    "India provides single citizenship (no separate state citizenship).",
                ]
            ),
            h("Citizenship Act, 1955 — ways to acquire (core)"),
            table(
                ["Mode", "Idea"],
                [
                    ["By birth", "Rules amended over time (1986, 2003 etc.) — cut-off dates matter in detailed Qs"],
                    ["By descent", "Born outside India to Indian parent(s) with registration conditions"],
                    ["By registration", "Specified categories (e.g., persons of Indian origin) after conditions"],
                    ["By naturalisation", "Foreigners after residence & other qualifications"],
                    ["By incorporation of territory", "When new territory joins India"],
                ],
            ),
            h("Loss of citizenship (core)"),
            bullets(
                [
                    "Renunciation (voluntary).",
                    "Termination (acquiring foreign citizenship — dual citizenship not generally recognised).",
                    "Deprivation (by order of Central Government on grounds like fraud in obtaining citizenship).",
                ]
            ),
            callout("OCI is not dual citizenship. It is a statutory overseas citizenship-like status without political rights.", "warning"),
            trick("Citizen-only rights", "Art 15, 16, 19, 29, 30 — typically citizens; Art 14 & 21 — persons (citizens + foreigners)."),
            *revise(
                [
                    "Part II + Art 11 → Citizenship Act",
                    "Single citizenship; no dual citizenship generally",
                    "OCI ≠ dual citizenship / no voting rights",
                ]
            ),
        ],
    ),
    "Fundamental Rights": note(
        "Fundamental Rights — Part III (Articles 12–35)",
        "Justiciable guarantees against State power — six families of rights, writs, and the cases that expanded Article 21.",
        22,
        [
            story(
                "Part III is the citizen's shield. When power overreaches, Article 32 lets you knock on the Supreme Court's door — Ambedkar's 'heart and soul' — while High Courts wield Article 226 even more widely."
            ),
            h("State, law, and enforceability"),
            bullets(
                [
                    "Article 12 defines 'State' (Govt & Parliament of India, State govts & legislatures, local authorities, other authorities).",
                    "Article 13: laws inconsistent with FRs void; includes ordinances, notifications etc. in spirit of 'law'.",
                    "FRs are justiciable; available primarily against State (with evolving horizontal nuances in some areas).",
                    "Some rights: citizens only (e.g. Art 19); some: all persons (Art 14, 21).",
                ]
            ),
            h("Six categories"),
            table(
                ["Right", "Articles", "One-line core"],
                [
                    ["Equality", "14–18", "Equality before law; no discrimination; public employment; untouchability; titles"],
                    ["Freedom", "19–22", "Six freedoms; protection in conviction; life & liberty; safeguards in arrest"],
                    ["Against exploitation", "23–24", "No traffic/begar; no child labour in hazardous work"],
                    ["Freedom of religion", "25–28", "Conscience & practice; manage affairs; no tax for religion; education rules"],
                    ["Cultural & educational", "29–30", "Minorities' language/culture; minority educational institutions"],
                    ["Constitutional remedies", "32", "SC writs to enforce FRs"],
                ],
            ),
            chart("Memory weights (study time hint)", [("Art 14-18", 4), ("Art 19-22", 5), ("Art 32", 3), ("Writs", 4)]),
            h("Writs — five swords"),
            table(
                ["Writ", "Purpose"],
                [
                    ["Habeas Corpus", "Produce the person; against illegal detention"],
                    ["Mandamus", "Command public authority to do legal duty"],
                    ["Prohibition", "Stop lower court/tribunal from exceeding jurisdiction"],
                    ["Certiorari", "Quash order of lower court/tribunal"],
                    ["Quo Warranto", "Challenge usurper of public office"],
                ],
            ),
            trick("Art 32 vs 226", "32 only for FRs (SC). 226 for FRs + other purposes (HC) — wider."),
            h("Article 21 — the living article"),
            p("Original text protects life and personal liberty except by procedure established by law. Maneka Gandhi (1978) required the procedure to be fair, just and reasonable. Later expansions include dignity, privacy (Puttaswamy), livelihood, health, education linkages, clean environment, etc."),
            bullets(
                [
                    "Article 21A (86th Amendment): free & compulsory education ages 6–14.",
                    "Articles 20 & 21 cannot be suspended even during Emergency (44th Amendment safeguard).",
                    "Right to Property: removed from FRs by 44th Amendment; now Art 300A (constitutional legal right).",
                ]
            ),
            learn_more(
                "Reasonable restrictions under Article 19",
                "Open when practising statement traps on speech, assembly, movement.",
                [
                    p("Art 19(1) lists freedoms for citizens; 19(2)–(6) allow reasonable restrictions on grounds like sovereignty & integrity, security of State, public order, decency/morality, contempt of court, defamation, incitement to offence, interests of general public, etc. (ground depends on the freedom)."),
                    callout("Absolute freedom is almost never the Prelims answer.", "warning"),
                ],
            ),
            *revise(
                [
                    "12 State; 13 judicial review of laws; six FR groups",
                    "Writs table; 32 heart & soul; 226 wider",
                    "21 expanded; 21A education; property → 300A",
                ]
            ),
        ],
    ),
    "DPSP": note(
        "Directive Principles of State Policy — Part IV",
        "Non-justiciable goals of a welfare state — socialist, Gandhian, liberal — and their dance with Fundamental Rights.",
        16,
        [
            story(
                "If Fundamental Rights say 'the State shall not…', Directive Principles whisper 'the State shall try to…'. They are not court-enforced like FRs, yet Article 37 calls them fundamental in governance."
            ),
            h("Basics"),
            bullets(
                [
                    "Articles 36–51; borrowed from Irish Constitution.",
                    "Non-justiciable (not enforceable in courts) but fundamental in governance (Art 37).",
                    "Aim: social and economic democracy; welfare state.",
                    "Classified in textbooks as Socialist, Gandhian, Liberal-Intellectual.",
                ]
            ),
            table(
                ["Flavour", "Examples (Articles)"],
                [
                    ["Socialist", "Art 38 welfare; 39 equal pay / resources; 41 right to work; 42 maternity; 43 living wage"],
                    ["Gandhian", "Art 40 village panchayats; 43 cottage industries; 46 weaker sections; 47 prohibit intoxicants; 48 cow slaughter prohibition related agriculture"],
                    ["Liberal-intellectual", "Art 44 UCC; 45 early childhood care (after change); 48A environment; 49 monuments; 50 separation of judiciary; 51 international peace"],
                ],
            ),
            h("FR vs DPSP — the conflict story"),
            timeline(
                [
                    ("1951", "Champakam Dorairajan — FR prevail if conflict; 1st Amendment follows"),
                    ("1973+", "Kesavananda era — harmony & balance themes"),
                    ("1980", "Minerva Mills — balance between Part III & IV is basic structure idea"),
                ]
            ),
            trick("UCC address", "Uniform Civil Code = Article 44 (not 40, not 48)."),
            callout("42nd Amendment once gave DPSPs primacy language; Minerva Mills restored balance philosophy.", "info"),
            *revise(
                [
                    "Art 37 duty of State; non-justiciable",
                    "40 panchayats; 44 UCC; 48A environment; 51 international peace",
                    "Minerva Mills = harmony FR–DPSP",
                ]
            ),
        ],
    ),
    "Fundamental Duties": note(
        "Fundamental Duties — Article 51A",
        "Eleven civic obligations added by the 42nd Amendment — non-justiciable, but increasingly used in interpretation and statutes.",
        12,
        [
            story(
                "Rights without duties make a noisy democracy. In 1976, India wrote a short code of citizen responsibility — respect the Constitution, cherish freedom struggle ideals, protect the environment, educate children…"
            ),
            h("Origin & nature"),
            bullets(
                [
                    "Added by 42nd Amendment, 1976 on Swaran Singh Committee recommendation.",
                    "Originally 10 duties; 11th added by 86th Amendment, 2002 (parent/guardian duty to educate child 6–14).",
                    "Part IVA; Article 51A; apply to citizens.",
                    "Non-justiciable like DPSPs — but can guide laws and judicial interpretation.",
                ]
            ),
            h("The eleven duties (compressed for memory)"),
            numbers(
                [
                    "Abide by Constitution; respect National Flag & Anthem",
                    "Cherish noble ideals of freedom struggle",
                    "Uphold sovereignty, unity, integrity",
                    "Defend country; render national service when called",
                    "Promote harmony; renounce derogatory practices against women",
                    "Value composite culture",
                    "Protect natural environment; have compassion for living creatures",
                    "Develop scientific temper, humanism, reform spirit",
                    "Safeguard public property; abjure violence",
                    "Strive for excellence",
                    "Provide education opportunities to child (6–14) — parents/guardians",
                ]
            ),
            trick("10 + 1", "Remember 86th Amendment added the education duty — same amendment family as Art 21A."),
            *revise(
                [
                    "42nd adds duties; 86th adds 11th duty",
                    "Citizens only; non-justiciable",
                    "Environment + scientific temper + excellence are frequent PYQ themes",
                ]
            ),
        ],
    ),
    "Amendment of Constitution": note(
        "Amendment of the Constitution — Article 368",
        "How India changes its rulebook: simple majority, special majority, and special majority plus state ratification — all under basic-structure limits.",
        15,
        [
            story(
                "A living constitution must grow without forgetting who it is. Article 368 is the growth hormone; the basic structure doctrine is the DNA lock."
            ),
            h("Three formal ways (textbook classification)"),
            table(
                ["Type", "Procedure", "Examples (illustrative)"],
                [
                    ["Simple majority", "Like ordinary law (outside Art 368 label in some cases)", "Admission/creation of states, some Schedule changes, Quorum etc. (as classified in standard texts)"],
                    ["Special majority", "Art 368 — majority of total membership + 2/3 of members present & voting", "FRs, DPSPs, many provisions"],
                    ["Special majority + State ratification", "Half of state legislatures must ratify", "Federal provisions: election of President, Seventh Schedule, representation of states in Parliament, etc."],
                ],
            ),
            steps(
                [
                    "Bill introduced in either House (not jointly).",
                    "Must be passed by each House separately with required majority (no joint sitting for amendment bills).",
                    "If ratification needed, approach states.",
                    "President must give assent (24th Amendment made assent mandatory).",
                ],
                "Path of an amendment bill",
            ),
            callout("There is no joint sitting for constitutional amendment bills.", "warning"),
            trick("Federal lock", "If it touches Centre–State balance hard, expect ratification by half the states."),
            learn_more(
                "24th, 42nd, 44th — amendment politics",
                "Only if you are linking basic structure timeline.",
                [
                    bullets(
                        [
                            "24th Amendment: Parliament can amend any part; assent mandatory.",
                            "42nd Amendment: massive changes during Emergency era.",
                            "44th Amendment: undid several 42nd excesses; property right changes; Emergency safeguards.",
                        ]
                    )
                ],
            ),
            *revise(
                [
                    "Art 368 routes; no joint sitting",
                    "State ratification for federal clauses",
                    "Basic structure limits amending power",
                ]
            ),
        ],
    ),
    "Basic Structure": note(
        "Basic Structure Doctrine — The Identity Lock",
        "Kesavananda Bharati (1973): Parliament may amend, but not destroy the Constitution's basic identity.",
        14,
        [
            story(
                "In 1973, thirteen judges asked a terrifyingly simple question: can Parliament rewrite the Constitution so completely that it is no longer the same Constitution? Their answer built a fence called 'basic structure'."
            ),
            timeline(
                [
                    ("1951/55", "Shankari Prasad / Sajjan Singh — Parliament can amend FRs"),
                    ("1967", "Golaknath — FRs beyond amendatory reach (later overcome)"),
                    ("1971", "24th Amendment — asserts amending power"),
                    ("1973", "Kesavananda Bharati — basic structure doctrine"),
                    ("1975", "Indira Gandhi election case — applies doctrine"),
                    ("1980", "Minerva Mills — strengthens doctrine; FR–DPSP balance"),
                    ("1981+", "Waman Rao & later cases — doctrine continues"),
                ]
            ),
            h("Illustrative basic features (judge-made list evolves)"),
            bullets(
                [
                    "Supremacy of the Constitution",
                    "Republican and democratic form of government",
                    "Secular character",
                    "Separation of powers",
                    "Federal character",
                    "Unity and integrity of the nation",
                    "Judicial review; free & fair elections; rule of law; dignity/freedom themes in later holdings",
                ]
            ),
            trick("Not in the text", "Basic structure is judicial doctrine — you will not find a schedule titled 'Basic Structure'."),
            callout("Doctrine limits Art 368; it does not freeze all amendments — only unconstitutional destruction of identity.", "info"),
            *revise(
                [
                    "Kesavananda 1973 = birth",
                    "Minerva Mills = reinforcement",
                    "Examples: judicial review, secularism, democracy, federalism",
                ]
            ),
        ],
    ),
    "Parliament": note(
        "Parliament — Organisation, Process, Powers",
        "Lok Sabha, Rajya Sabha, law-making, Money Bills, devices of accountability — the engine room of Indian democracy.",
        20,
        [
            story(
                "Parliament is where public anger becomes questions, budgets become law, and governments survive or fall. Learn its rooms (Houses), clocks (sessions), and tools (motions) — Prelims loves the rulebook."
            ),
            h("Composition"),
            table(
                ["House", "Strength / tenure (core)"],
                [
                    ["Lok Sabha", "Max 552 (530 states + 20 UTs historically framed; Anglo-Indian nomination ended by 104th Amendment); normal term 5 years"],
                    ["Rajya Sabha", "Max 250 (238 states/UTs + 12 nominated); permanent House; 1/3 retire every 2 years; term 6 years"],
                ],
            ),
            h("Officers & sessions"),
            bullets(
                [
                    "Speaker/Deputy Speaker (LS); Chairman is Vice-President (RS); Deputy Chairman (RS).",
                    "Article 85: President summons; gap between sessions not more than 6 months.",
                    "Budget session, Monsoon, Winter — conventional, not constitutional names.",
                    "Quorum: one-tenth of total membership of the House (Art 100).",
                ]
            ),
            h("Legislative procedure (ordinary bill)"),
            steps(
                [
                    "Introduction in either House (minister or private member).",
                    "Readings, committee reference possible, clause-by-clause.",
                    "Pass in one House → other House.",
                    "Disagreement may lead to joint sitting (Art 108) for ordinary bills.",
                    "Presidential assent (absolute / suspensive / pocket veto nuances in texts).",
                ]
            ),
            h("Money Bill special rules"),
            bullets(
                [
                    "Article 110 definition (tax, borrowing, Consolidated Fund etc.).",
                    "Introduced only in Lok Sabha; President recommendation needed.",
                    "Speaker's certificate final.",
                    "Rajya Sabha: 14 days; can only recommend; cannot amend/reject finally.",
                    "No joint sitting for Money Bills.",
                ]
            ),
            trick("Money Bill trap", "RS cannot amend Money Bill; joint sitting ≠ Money Bill."),
            table(
                ["Device", "Use"],
                [
                    ["Question Hour", "First hour; starred/unstarred/short notice"],
                    ["Zero Hour", "Indian innovation; matters without prior notice"],
                    ["Adjournment motion", "Urgent public importance; LS"],
                    ["No-confidence", "Against CoM; only Lok Sabha"],
                    ["Privilege motion", "Breach of parliamentary privilege"],
                    ["Cut motions", "Budget demand reductions (policy/economy/token)"],
                ],
            ),
            learn_more(
                "Joint sitting trivia",
                "Rare procedure — good for odd Prelims facts.",
                [
                    p("Joint sittings have been rare (e.g., Dowry Prohibition, Banking Service Commission repeal, Prevention of Terrorism related historical instance in texts). Presided by Speaker."),
                ],
            ),
            *revise(
                [
                    "LS vs RS composition & Money Bill rules",
                    "Art 85 six-month rule; quorum 1/10",
                    "Art 108 joint sitting only ordinary bills",
                ]
            ),
        ],
    ),
    "President": note(
        "President — Constitutional Head of the Republic",
        "Election, impeachment, executive/legislative/judicial/emergency powers — nominal yet decisive at the margins.",
        18,
        [
            story(
                "The President is the lighthouse: not steering every wave, but marking the channel. In calm politics, Cabinet advice guides every turn; in storms — hung houses, ordinances, pardons, Emergencies — the lighthouse matters."
            ),
            h("Election & office"),
            bullets(
                [
                    "Article 52–62 family: election, term, impeachment, conditions.",
                    "Electoral college: elected MPs + elected MLAs of states (Art 54); nominated MPs don't vote; MLCs don't vote.",
                    "Proportional representation by single transferable vote; weighted votes of MLAs/MPs.",
                    "Term 5 years; eligible for re-election; impeachment under Art 61 for violation of Constitution.",
                ]
            ),
            h("Powers (map)"),
            table(
                ["Domain", "Key hooks"],
                [
                    ["Executive", "Appoints PM, ministers, governors, judges (process-bound), CAG, etc.; supreme command of defence forces"],
                    ["Legislative", "Summons/prorogues; addresses; nominates RS 12; ordinance Art 123; assent to bills"],
                    ["Financial", "Money Bill recommendation; Contingency Fund advances; Finance Commission"],
                    ["Judicial", "Pardon etc. Art 72 (pardons, reprieves, respites, remissions, commutations)"],
                    ["Emergency", "Arts 352, 356, 360 proclamations"],
                    ["Diplomatic", "International affairs; treaties (executive)"],
                ],
            ),
            diagram(
                "Ordinance path",
                ["Parliament not in session", "Cabinet advice", "Art 123 ordinance", "Must be laid; ceases without approval in time"],
            ),
            trick("Veto vocab", "Absolute veto (withhold), suspensive (return ordinary bill), pocket (no action). Money Bill: no return."),
            callout("42nd Amendment bound President to Cabinet advice; 44th allowed reconsideration once — then advice binds.", "info"),
            *revise(
                [
                    "Art 54 electoral college; Art 61 impeachment",
                    "Art 123 ordinances; Art 72 pardons",
                    "Advice binding with 44th nuance",
                ]
            ),
        ],
    ),
    "Prime Minister": note(
        "Prime Minister — Real Executive Pivot",
        "Appointment, functions, and the PM's role as link between President, Cabinet, and Parliament.",
        12,
        [
            story(
                "If the President is the lighthouse, the Prime Minister is the captain. Cabinets rise and fall with the captain's majority in the Lok Sabha."
            ),
            h("Appointment & position"),
            bullets(
                [
                    "Article 75: PM appointed by President; other ministers on PM's advice.",
                    "Normally leader of majority party/coalition in Lok Sabha; discretion in hung situations.",
                    "Head of government; chief of Council of Ministers; principal link to President.",
                    "Leader of the House in Lok Sabha when PM sits there (usual).",
                ]
            ),
            h("Functions"),
            bullets(
                [
                    "Recommends Council of Ministers; allocates & reshuffles portfolios.",
                    "Presides over Cabinet; guides policy & coordination.",
                    "Communicates CoM decisions / proposals to President (Art 78 duties).",
                    "Can advise dissolution of Lok Sabha.",
                    "Faces Parliament through collective responsibility.",
                ]
            ),
            trick("Art 78", "PM's duty to keep President informed — a quiet but important article."),
            callout("'Kitchen Cabinet' = informal inner advisers — not a constitutional body.", "info"),
            *revise(
                [
                    "PM = real executive; appointed by President",
                    "Portfolio allocation + Cabinet leadership + Art 78",
                    "Majority in Lok Sabha is political oxygen",
                ]
            ),
        ],
    ),
    "Council of Ministers": note(
        "Council of Ministers — Collective Responsibility",
        "Cabinet vs CoM, ranks of ministers, 91st Amendment size cap, and the confidence of the Lok Sabha.",
        13,
        [
            story(
                "Ministers are a team wearing one jersey: if the team loses the Lok Sabha's confidence, everyone leaves the field together — that is collective responsibility."
            ),
            h("Constitutional core"),
            bullets(
                [
                    "Article 74: CoM headed by PM to aid and advise President.",
                    "Article 75: appointment, collective responsibility to Lok Sabha, oath, salaries.",
                    "Minister must be MP; if not, must become within 6 months.",
                    "91st Amendment: CoM size ≤ 15% of Lok Sabha strength (states: ≤ 15% of Assembly).",
                ]
            ),
            table(
                ["Layer", "Role"],
                [
                    ["Cabinet", "Core decision-making body of senior ministers"],
                    ["Ministers of State", "May be independent charge or attached"],
                    ["Deputy Ministers", "Assist; no independent charge typically"],
                ],
            ),
            h("Collective vs individual responsibility"),
            bullets(
                [
                    "Collective: CoM responsible to Lok Sabha (Art 75(3)); no-confidence topples whole ministry.",
                    "Individual: a minister can be removed on PM advice; also responsible for portfolio.",
                    "Cabinet confidentiality & unanimity conventions support collective responsibility.",
                ]
            ),
            trick("15% rule", "91st Amendment — count CoM size against House strength; PM included."),
            *revise(
                [
                    "Art 74–75; collective responsibility to LS",
                    "6-month rule for non-MP ministers",
                    "91st Amendment size cap",
                ]
            ),
        ],
    ),
    "Judiciary": note(
        "Judiciary — Supreme Court, High Courts, Review",
        "Integrated judiciary, jurisdictions of the Supreme Court, writs, collegium, and judicial review as basic structure.",
        20,
        [
            story(
                "India built one judicial pyramid: Supreme Court at the peak, High Courts in states, district courts below — so that Union and State laws speak through one language of justice."
            ),
            h("Supreme Court — jurisdictions"),
            table(
                ["Jurisdiction", "Article / idea"],
                [
                    ["Original (federal disputes)", "Art 131"],
                    ["Writ (FRs)", "Art 32"],
                    ["Appellate", "Arts 132–134"],
                    ["Special Leave", "Art 136"],
                    ["Advisory", "Art 143"],
                    ["Law declared binding", "Art 141"],
                    ["Complete justice", "Art 142"],
                ],
            ),
            h("High Courts"),
            bullets(
                [
                    "Art 226 writs — wider than Art 32 (not only FRs).",
                    "Art 227 superintendence over subordinate courts.",
                    "Court of record; can punish contempt.",
                    "Appointment process involves collegium mechanism (judicially evolved).",
                ]
            ),
            diagram(
                "Integrated judiciary",
                ["Supreme Court", "High Courts", "District & Subordinate Courts"],
            ),
            h("Judicial review & activism themes"),
            bullets(
                [
                    "Judicial review: power to examine constitutionality of laws/executive action.",
                    "Part of basic structure (explicitly affirmed in multiple cases).",
                    "PIL: relaxed locus standi — access to justice innovation.",
                    "Collegium: Second & Third Judges Cases — judicial primacy in appointments (NJAC struck down in 2015).",
                ]
            ),
            trick("131 vs 136 vs 143", "131 federal original; 136 SLP discretion; 143 advice to President."),
            learn_more(
                "Removal of SC/HC judges",
                "Rare process — know the outline.",
                [
                    p("Proved misbehaviour or incapacity; address by each House with special majorities; Presidential order. Judges Inquiry Act framework for investigation."),
                ],
            ),
            *revise(
                [
                    "Jurisdiction table of SC",
                    "226 wider than 32",
                    "Judicial review = basic structure; collegium = judge-made",
                ]
            ),
        ],
    ),
    "Federalism": note(
        "Federalism — Union, States, and the Strong Centre",
        "Seventh Schedule, legislative/administrative/financial relations, and cooperative federalism in practice (GST Council).",
        18,
        [
            story(
                "India is a Union of States that must act as one nation in crisis and as many laboratories of democracy in calm. Federalism here is a negotiated dance — not a copy of the US compact."
            ),
            h("Constitutional design"),
            bullets(
                [
                    "Article 1: India is a Union of States.",
                    "Seventh Schedule: Union, State, Concurrent Lists; residuary with Centre (Art 248).",
                    "In Concurrent conflict, Union law prevails (Art 254) with Art 254(2) nuance for state law with Presidential assent.",
                    "Single Constitution, single citizenship, integrated judiciary — unitary strands.",
                ]
            ),
            h("Centre legislating on State List (hooks)"),
            table(
                ["Article", "When"],
                [
                    ["249", "Rajya Sabha resolution — national interest"],
                    ["250", "During National Emergency"],
                    ["252", "Two or more states consent"],
                    ["253", "International agreements"],
                    ["356 backdrop", "President's Rule — Parliament may legislate for state"],
                ],
            ),
            h("Administrative & financial relations (exam map)"),
            bullets(
                [
                    "Centre's directions to states (Arts 256–257); All-India Services (Art 312).",
                    "Grants (Art 275), Finance Commission (Art 280), GST Council (Art 279A) — cooperative fiscal federalism.",
                    "Inter-State Council (Art 263); Zonal Councils (statutory).",
                ]
            ),
            trick("Lists memory", "Defence/Foreign/Atomic → Union; Police/Public order → State; Criminal law/Education/Forests → Concurrent (examples)."),
            callout("GST Council is a constitutional body (101st Amendment) and a living example of cooperative federalism.", "info"),
            *revise(
                [
                    "Union of States; Seventh Schedule; residuary Centre",
                    "249/250/252/253 gateways",
                    "FC + GST Council = fiscal federalism",
                ]
            ),
        ],
    ),
    "Emergency Provisions": note(
        "Emergency Provisions — Articles 352, 356, 360",
        "National Emergency, President's Rule, Financial Emergency — grounds, effects, and 44th Amendment brakes.",
        17,
        [
            story(
                "Emergencies are the Constitution's fire alarms. Used wisely they protect the house; misused they can burn the furniture of liberty. After 1975–77, the 44th Amendment installed better alarms and locks."
            ),
            table(
                ["Type", "Article", "Ground / trigger"],
                [
                    ["National Emergency", "352", "War, external aggression, armed rebellion (44th changed from internal disturbance)"],
                    ["President's Rule", "356", "Failure of constitutional machinery in a state"],
                    ["Financial Emergency", "360", "Threat to financial stability/credit of India"],
                ],
            ),
            h("National Emergency — effects (core)"),
            bullets(
                [
                    "Centre can give directions; Parliament can legislate on State List.",
                    "Life of Lok Sabha can be extended (by one year at a time) during Emergency.",
                    "Art 19 rights automatically suspended when Emergency on war/external aggression grounds (textual scheme); 44th safeguards on Arts 20–21.",
                    "Approval by Parliament within one month (as amended); periodic renewals.",
                ]
            ),
            h("President's Rule — Bommai era"),
            bullets(
                [
                    "Proclamation on President’s satisfaction (aid & advice); usually Governor’s report.",
                    "State legislature may be dissolved or kept in suspended animation.",
                    "SR Bommai (1994): judicial review of proclamation; floor test emphasis; secularism basic structure.",
                ]
            ),
            trick("352 / 356 / 360", "Nation / State machinery / Money crisis — keep them unmixed."),
            callout("No Financial Emergency has been proclaimed so far.", "info"),
            learn_more(
                "44th Amendment safeguards (Emergency)",
                "High-yield depth.",
                [
                    bullets(
                        [
                            "Written Cabinet advice required for National Emergency.",
                            "'Armed rebellion' replaces 'internal disturbance'.",
                            "Arts 20 & 21 cannot be suspended.",
                            "Better parliamentary control timelines.",
                        ]
                    )
                ],
            ),
            *revise(
                [
                    "Three Emergencies table",
                    "44th Amendment brakes",
                    "Bommai = judicial review of 356",
                ]
            ),
        ],
    ),
    "Constitutional Bodies": note(
        "Constitutional Bodies — ECI, UPSC, CAG, Finance Commission & more",
        "Bodies born from the Constitution itself — independence design, articles, and Prelims-famous comparisons with statutory bodies.",
        18,
        [
            story(
                "Some referees are written into the Constitution so that governments cannot casually replace the rulebook mid-game: elections, audits, civil service recruitment, tax devolution."
            ),
            table(
                ["Body", "Article", "Core function"],
                [
                    ["Election Commission", "324", "Superintendence of elections to Parliament, State legislatures, President, VP"],
                    ["Union Public Service Commission", "315–323", "Recruitment & advice for All-India & Central Services"],
                    ["State PSC", "315–323", "State services recruitment/advice"],
                    ["Finance Commission", "280", "Tax devolution & grants recommendations"],
                    ["CAG", "148–151", "Audit of Union & State accounts; reports to legislatures"],
                    ["Attorney General", "76", "Chief legal advisor to Government of India"],
                    ["National Commissions for SC/ST/OBC", "338 / 338A / 338B", "Safeguards & monitoring (constitutional status)"],
                    ["GST Council", "279A", "GST rate/model decisions — cooperative federalism"],
                ],
            ),
            h("Independence design (patterns)"),
            bullets(
                [
                    "Security of tenure / removal like SC judge for some offices (e.g., CAG, CEC historically framed with safeguards).",
                    "Expenses charged on Consolidated Fund for certain bodies.",
                    "Bar on further government employment in some cases (CAG).",
                ]
            ),
            callout("NITI Aayog is NOT a constitutional body — it is an executive think tank that replaced Planning Commission.", "warning"),
            trick("Constitutional vs Statutory", "ECI/UPSC/CAG/FC = constitutional. NHRC, SEBI, TRAI, Lokpal = statutory (created by laws)."),
            diagram(
                "Where money & mandates meet",
                ["Parliament statutes / Constitution articles", "Independent bodies", "Reports to President/Parliament/States"],
            ),
            *revise(
                [
                    "324 ECI; 280 FC; 148 CAG; 315 UPSC",
                    "GST Council 279A",
                    "NITI Aayog ≠ constitutional",
                ]
            ),
        ],
    ),
}
