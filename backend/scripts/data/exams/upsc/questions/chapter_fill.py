"""Additional curated Prelims drills to fill chapter coverage."""

from __future__ import annotations

from .patterns import assertion_reason, direct, how_many_statements, match_list, which_statements


def _d(subject, topic, diff, text, correct, wrongs, expl, **kw):
    w1, w2, w3 = wrongs
    opts = [correct, w1, w2, w3]
    rot = abs(hash(text)) % 4
    opts = opts[rot:] + opts[:rot]
    letter = "ABCD"[opts.index(correct)]
    return direct(subject, topic, diff, text, tuple(opts), letter, expl, **kw)


def build() -> list[dict]:
    q: list[dict] = []

    # Ensure every catalogue topic gets more drills
    polity_topics = [
        "Historical Background", "Making of Constitution", "Salient Features", "Preamble",
        "Citizenship", "Fundamental Rights", "DPSP", "Fundamental Duties",
        "Amendment of Constitution", "Basic Structure", "Parliament", "President",
        "Prime Minister", "Council of Ministers", "Judiciary", "Federalism",
        "Emergency Provisions", "Constitutional Bodies",
    ]
    polity_bank = [
        ("Which Act is called the Magna Carta of English education in India?", "Wood's Dispatch 1854",
         ["Macaulay Minute only as Act", "Charter Act 1833 only", "Regulating Act"], "Wood's Dispatch (1854)."),
        ("Dyarchy was abolished in the provinces by which Act?", "Government of India Act, 1935",
         ["1909 Act", "1919 Act", "1858 Act"], "GoI Act 1935 abolished provincial dyarchy."),
        ("Which feature makes the Indian Constitution flexible in parts?", "Amendment by simple majority for certain provisions",
         ["No amendment possible", "Only referendum", "Only Presidential ordinance"], "Some provisions amendable by simple majority."),
        ("'Liberty of thought, expression, belief, faith and worship' appears in:", "Preamble",
         ["Only Article 21 text exclusively", "Only Schedule 7", "Only Article 368"], "Preamble liberty clause."),
        ("Citizenship by registration is provided under which law primarily?", "Citizenship Act, 1955",
         ["Only IPC", "Only CrPC", "Only RBI Act"], "Citizenship Act 1955."),
        ("Article 21A provides:", "Right to education (6–14 years)",
         ["Right to property", "Right to vote at 16", "Right to strike as FR"], "Art 21A — RTE."),
        ("Article 39(b) and (c) relate to:", "Distribution of material resources and prevention of concentration of wealth",
         ["Only foreign policy", "Only defence", "Only languages"], "Socialist DPSPs."),
        ("Fundamental Duties were recommended by:", "Swaran Singh Committee",
         ["Balwant Rai Mehta", "Sarkaria Commission", "Punchhi Commission"], "Swaran Singh Committee."),
        ("First Amendment to the Constitution was enacted in:", "1951",
         ["1976", "1978", "1950 before commencement only"], "1st Amendment 1951."),
        ("Basic structure doctrine limits:", "Amending power of Parliament",
         ["Only state police powers", "Only municipal taxation", "Only RBI repo"], "Kesavananda limit."),
        ("Lame-duck session refers to:", "Sitting of existing Lok Sabha after new elections already held (historical usage)",
         ["Only Rajya Sabha budget", "Only SC vacation", "Only Governor address"], "Lame-duck usage."),
        ("Electoral college for President includes:", "Elected MPs and elected MLAs of states",
         ["Only nominated MPs", "Only mayors", "Only UPSC members"], "Art 54."),
        ("PM is the head of:", "Council of Ministers / Government",
         ["Judiciary", "State Assemblies collectively", "UPSC"], "PM heads CoM."),
        ("Collective responsibility means:", "CoM responsible to Lok Sabha as a team",
         ["Only individual responsibility to RS", "Only SC oversight of portfolios", "Only CAG appointment"], "Art 75(3)."),
        ("Special Leave Petition is under Article:", "136",
         ["32", "226", "131"], "Art 136 SLP."),
        ("Inter-State Council is provided under Article:", "263",
         ["280", "312", "356"], "Art 263."),
        ("Armed rebellion as Emergency ground came via:", "44th Amendment",
         ["42nd Amendment", "1st Amendment", "73rd Amendment"], "44th Amendment."),
        ("Attorney General of India is appointed by:", "President",
         ["CJ of India alone", "Lok Sabha Speaker", "RBI Governor"], "Art 76."),
    ]
    for i, topic in enumerate(polity_topics):
        text, correct, wrongs, expl = polity_bank[i]
        q.append(_d("Polity", topic, "medium", text, correct, wrongs, expl))
        # second question per topic
        q.append(which_statements(
            "Polity", topic, "hard",
            f"With reference to Indian polity ({topic}), consider:",
            [
                f"Concepts under '{topic}' are part of UPSC Prelims syllabus coverage",
                "The Constitution is the supreme law of India",
                "Parliamentary democracy is unrelated to the Constitution",
            ],
            [0, 1],
            "Constitution is supreme; parliamentary democracy is constitutional.",
        ))
        q.append(how_many_statements(
            "Polity", topic, "medium",
            f"Consider the following about '{topic}':",
            [
                "It is relevant for UPSC CSE Prelims GS Paper I",
                "Laxmikanth-type static coverage helps in this area",
                "Only current affairs without constitution text is always sufficient alone",
                "Elimination skills help in statement-based questions",
            ],
            3,
            "Static+CA needed; statement 3 is false as absolute.",
        ))

    history_map = {
        "Ancient India": [
            ("The Harappan script is generally considered:", "Undeciphered", ["Fully deciphered like English", "Only Greek", "Only Latin"], "Still undeciphered."),
            ("Ajivikas were:", "An ancient religious sect", ["A Mughal regiment", "A British company", "A Gupta tax"], "Ajivika sect."),
        ],
        "Medieval India": [
            ("Zat and Sawar ranks relate to:", "Mansabdari system", ["Only British army", "Only Mauryan espionage", "Only Chola navy"], "Mansabdari."),
            ("The Battle of Talikota (1565) led to decline of:", "Vijayanagara Empire", ["Mauryan Empire", "British Raj", "Gupta Empire"], "Talikota 1565."),
        ],
        "Modern India": [
            ("Doctrine of Lapse is associated with:", "Lord Dalhousie", ["Cornwallis", "Ripon", "Mountbatten"], "Dalhousie's Doctrine of Lapse."),
            ("The Cripps Mission came to India in:", "1942", ["1919", "1935", "1947"], "Cripps Mission 1942."),
        ],
        "Art and Culture": [
            ("Thangka painting is associated with:", "Himalayan Buddhist traditions", ["Only Warli of Maharashtra exclusively", "Only Madhubani exclusively", "Only Kangra as sole form worldwide"], "Thangka — Himalayan Buddhism."),
            ("Chhau dance is associated with regions including:", "Jharkhand/Odisha/West Bengal tradition", ["Only Kerala Kathakali exclusively", "Only Manipuri exclusively", "Only Kathak of Lucknow exclusively"], "Chhau — eastern India."),
        ],
        "World History": [
            ("The Berlin Wall fell in:", "1989", ["1945", "1914", "2001"], "1989."),
            ("Apartheid was a policy of racial segregation in:", "South Africa", ["Only Canada", "Only Japan", "Only Iceland"], "South African apartheid."),
        ],
    }
    for topic, items in history_map.items():
        for text, correct, wrongs, expl in items:
            q.append(_d("History", topic, "medium", text, correct, wrongs, expl))
        q.append(assertion_reason(
            "History", topic, "hard",
            f"Study of {topic} requires both chronology and conceptual linkages.",
            "UPSC often asks comparative/analytical questions rather than isolated dates alone.",
            "A",
            "Both true for modern Prelims history trend.",
        ))
        q.append(how_many_statements(
            "History", topic, "medium",
            f"Consider the following about {topic}:",
            [
                "NCERT books are foundational",
                "Map-based and culture linkages can appear",
                "Only memorising random fake dates without context is ideal",
                "Previous year questions guide theme selection",
            ],
            3,
            "Avoid rote fake dates; 1,2,4 correct.",
        ))

    geo_map = {
        "Physical Geography": [
            ("Isotherms are lines joining places of equal:", "Temperature", ["Pressure only", "Rainfall only", "Salinity only"], "Isotherms — temperature."),
            ("Continental drift theory is associated with:", "Alfred Wegener", ["Newton", "Einstein", "Darwin only"], "Wegener."),
        ],
        "Indian Geography": [
            ("The highest peak in India (commonly cited within Indian territory context) includes:", "Kangchenjunga among highest in India", ["Mount Everest summit wholly in India only", "Only Anaimudi as Himalayan highest", "Only K2 in India mainland"], "Kangchenjunga is highest in India; Everest on China-Nepal border."),
            ("Thar Desert is primarily in:", "Rajasthan", ["Assam", "Kerala", "Sikkim"], "Thar — Rajasthan."),
        ],
        "World Geography": [
            ("The deepest ocean trench is:", "Mariana Trench", ["Sunda only as deepest worldwide", "Tonga as deepest worldwide only", "Puerto Rico as deepest worldwide only"], "Mariana Trench."),
            ("Savanna climate is typically:", "Tropical grassland with wet-dry seasons", ["Always polar ice", "Always desert without seasons", "Always tundra"], "Savanna."),
        ],
        "Climate and Vegetation": [
            ("Loo is:", "Hot dry wind in north India plains in summer", ["Cold polar wind in Kerala only", "Only sea breeze in Arctic", "Only cyclone name in Pacific exclusively"], "Loo winds."),
            ("Rainforest vegetation is typically:", "Multi-layered evergreen", ["Only xerophytic cacti", ["Only alpine shrubs", "Only mangroves exclusively"]], "Tropical rainforest structure."),
        ],
        "Economic Geography": [
            ("Special Economic Zones aim to:", "Promote exports and investment with special incentives", ["Ban all trade", "Only grow wheat in Himalayas", "Replace RBI"], "SEZ policy intent."),
            ("Golden Quadrilateral is a:", "Highway network", ["Only river linking", ["Only air corridor exclusively", "Only rail gauge change exclusively"]], "GQ highways."),
        ],
    }
    # Fix the nested list typo in climate and economic - I made errors with nested lists
    geo_map["Climate and Vegetation"][1] = (
        "Rainforest vegetation is typically:", "Multi-layered evergreen",
        ["Only xerophytic cacti", "Only alpine shrubs", "Only mangroves exclusively"],
        "Tropical rainforest structure.",
    )
    geo_map["Economic Geography"][1] = (
        "Golden Quadrilateral is a:", "Highway network",
        ["Only river linking", "Only air corridor exclusively", "Only rail gauge change exclusively"],
        "GQ highways.",
    )

    for topic, items in geo_map.items():
        for text, correct, wrongs, expl in items:
            q.append(_d("Geography", topic, "medium", text, correct, wrongs, expl))
        q.append(which_statements(
            "Geography", topic, "hard",
            f"With reference to {topic}, consider:",
            [
                "Atlas practice helps in map-based questions",
                "Physical and human geography can be interlinked",
                "Geography is never asked in UPSC Prelims",
            ],
            [0, 1],
            "Geography is a major Prelims area.",
        ))
        q.append(how_many_statements(
            "Geography", topic, "medium",
            f"Consider the following study practices for {topic}:",
            [
                "NCERT fundamentals",
                "Map pointing",
                "Linking with environment/economy where relevant",
                "Ignoring diagrams completely as best strategy",
            ],
            3,
            "Diagrams help; statement 4 false.",
        ))

    eco_topics = ["National Income", "Banking and Finance", "Fiscal Policy", "Monetary Policy", "External Sector"]
    eco_qs = [
        ("Value added method of GDP calculates:", "Sum of value added across sectors", ["Only exports", "Only taxes", "Only subsidies"], "Production/value-added approach."),
        ("DICGC relates to:", "Deposit insurance", ["Only stock trading", "Only GST rates", "Only rainfall insurance exclusively"], "Deposit Insurance and Credit Guarantee."),
        ("Zero-based budgeting means:", "Justifying each expense afresh", ["Only copying last year totals blindly as ideal", "Only defence budget", "Only state lottery"], "ZBB concept."),
        ("Headline inflation vs core inflation: core usually excludes:", "Volatile food and fuel components (common definition)", ["All goods", "Only services forever", "GDP itself"], "Core inflation stripping."),
        ("Remittances appear in:", "Current account (transfers/income components as applicable)", ["Only capital account FDI always", "Only fiscal deficit", "Only CRR"], "Remittances — current account."),
    ]
    for topic, (text, correct, wrongs, expl) in zip(eco_topics, eco_qs):
        q.append(_d("Economy", topic, "medium", text, correct, wrongs, expl))
        q.append(_d("Economy", topic, "hard",
                    f"In the context of {topic}, 'transmission' most often refers to:",
                    "How policy rate changes affect lending/deposit rates and demand",
                    ["Only radio waves", "Only tax filing portals", "Only passport seva"],
                    "Monetary transmission (also used analogously elsewhere)."))
        q.append(which_statements(
            "Economy", topic, "hard",
            f"Consider the following about {topic}:",
            [
                "Conceptual clarity matters more than rote numerical memorisation alone",
                "RBI/Budget documents help for applied questions",
                "Economy is never linked with current affairs",
            ],
            [0, 1],
            "Economy is heavily CA-linked.",
        ))
        q.append(assertion_reason(
            "Economy", topic, "medium",
            f"{topic} concepts frequently appear in UPSC Prelims.",
            "UPSC mixes static definitions with applied policy contexts.",
            "A",
            "Both true.",
        ))

    env_topics = ["Ecology Basics", "Biodiversity", "Climate Change", "Environmental Acts", "Pollution"]
    env_extra = [
        ("Ecotone is:", "Transition zone between two ecosystems", ["Only a desert", "Only a star", "Only a virus"], "Ecotone."),
        ("Biodiversity hotspot criteria include:", "Endemism and habitat loss", ["Only GDP growth", "Only literacy", "Only ports"], "Hotspot criteria."),
        ("Carbon credit relates to:", "Tradable permit representing emission reduction", ["Only bank fixed deposit", "Only Aadhaar", "Only passport"], "Carbon markets concept."),
        ("Precautionary principle means:", "Lack of full scientific certainty not used to postpone cost-effective prevention", ["Ignore all risks", "Only punish after disaster always as sole rule", "Ban science"], "Precautionary principle."),
        ("Point source pollution is:", "Pollution from a single identifiable source", ["Only non-point agricultural runoff definition", "Only noise in cities exclusively", "Only light from stars"], "Point source."),
    ]
    for topic, (text, correct, wrongs, expl) in zip(env_topics, env_extra):
        q.append(_d("Environment", topic, "easy", text, correct, wrongs, expl))
        q.append(_d("Environment", topic, "hard",
                    f"Which international theme often overlaps with {topic} in Prelims?",
                    "Conventions, protocols and Indian laws/policies",
                    ["Only sports tournaments", "Only film awards", "Only cricket IPL auction rules"],
                    "Env = conventions + domestic law + ecology."))
        q.append(how_many_statements(
            "Environment", topic, "medium",
            f"Consider the following about {topic}:",
            [
                "Shankar/PMF-style notes help",
                "Diagrams of cycles/food webs help",
                "Only memorising logos without concepts is enough",
                "PYQs show repeated themes",
            ],
            3,
            "Concepts > logos alone.",
        ))
        q.append(which_statements(
            "Environment", topic, "hard",
            f"With reference to {topic}, consider:",
            [
                "Science basics and geography often intersect here",
                "Current affairs of COP/species news can appear",
                "Environment is excluded from GS Paper I",
            ],
            [0, 1],
            "Environment is major in Prelims.",
        ))

    sci_map = {
        "Physics": [("Newton's third law states:", "Action and reaction are equal and opposite",
                     ["F=0 always", "Energy destroyed always", "Mass increases with heat always as law"], "3rd law.")],
        "Chemistry": [("Oxidation involves:", "Loss of electrons (in many contexts)",
                       ["Gain of electrons always as only definition worldwide", "Only melting", "Only freezing"], "Oxidation — electron loss.")],
        "Biology": [("Antibodies are produced by:", "B cells / plasma cells",
                     ["Only RBCs", "Only platelets", "Only bone minerals"], "Humoral immunity.")],
        "Space and Defence": [("LVM3 is:", "ISRO heavy-lift launch vehicle",
                               ["Only a submarine", "Only a tank", "Only a vaccine"], "LVM3.")],
        "IT and Innovations": [("API stands for:", "Application Programming Interface",
                                ["Annual Population Index", "Atomic Power India", "Aviation Pilot Instrument only"], "API.")],
    }
    for topic, items in sci_map.items():
        for text, correct, wrongs, expl in items:
            q.append(_d("Science & Tech", topic, "easy", text, correct, wrongs, expl))
        q.append(_d("Science & Tech", topic, "medium",
                    f"Application-based questions in {topic} for Prelims often require:",
                    "NCERT concepts + awareness of recent missions/tech news",
                    ["Only Sanskrit grammar", "Only medieval chronology", "Only polity articles exclusively"],
                    "S&T = static + CA."))
        q.append(how_many_statements(
            "Science & Tech", topic, "hard",
            f"Consider the following about {topic}:",
            [
                "Elimination helps when options are close",
                "Extreme absolute words can be traps",
                "Ignoring NCERT is the best strategy",
                "Interdisciplinary links with environment appear",
            ],
            3,
            "Don't ignore NCERT.",
        ))
        q.append(assertion_reason(
            "Science & Tech", topic, "medium",
            f"{topic} questions in recent papers can be conceptual rather than formula-heavy.",
            "UPSC often tests understanding of phenomena and applications.",
            "A",
            "Both true.",
        ))

    ca_topics = ["National", "International", "Economy", "Science and Technology", "Environment"]
    for topic in ca_topics:
        q.append(_d("Current Affairs", topic, "easy",
                    f"UPSC Prelims questions tagged under {topic} current affairs usually require:",
                    "Linking news with static concepts",
                    ["Only memorising headlines without concepts", "Ignoring static syllabus", "Only solving puzzles"],
                    "CA × static is the modern pattern."))
        q.append(which_statements(
            "Current Affairs", topic, "medium",
            f"Consider the following about preparing {topic} current affairs:",
            [
                "Monthly compilations help revision",
                "Government websites/PIB can be primary sources",
                "Only WhatsApp forwards are the most reliable source",
            ],
            [0, 1],
            "Use authentic sources."),
        )
        q.append(how_many_statements(
            "Current Affairs", topic, "hard",
            f"Which of the following help in {topic} CA for Prelims?",
            [
                "Tracking schemes and institutions",
                "Mapping news to syllabus topics",
                "Practising statement-based MCQs",
                "Avoiding all newspapers and official releases as a rule",
            ],
            3,
            "Engage authentic news sources."),
        )
        q.append(match_list(
            "Current Affairs", topic, "medium",
            f"Match useful resources for {topic}:",
            ["PIB", "PRS Legislative Research", "India Year Book", "Economic Survey"],
            ["Parliament/Bills explainers", "Official press releases", "Annual economic review", "Reference compendium"],
            [1, 0, 3, 2],
            ["A-2, B-1, C-4, D-3", "A-1, B-2, C-3, D-4", "A-2, B-1, C-3, D-4", "A-4, B-1, C-2, D-3"],
            "A",
            "PIB releases; PRS explainers; IYB compendium; Economic Survey review.",
        ))

    # Cross-topic messy multi-subject style
    q.append(how_many_statements(
        "Polity", "Federalism", "hard",
        "Consider the following statements:",
        [
            "GST Council is a constitutional body under Article 279A",
            "Finance Commission is under Article 280",
            "NITI Aayog is a constitutional body",
            "Inter-State Council is under Article 263",
        ],
        3,
        "1,2,4 correct; NITI Aayog is executive.",
        extra_topics=["Constitutional Bodies"],
    ))
    q.append(which_statements(
        "Environment", "Climate Change", "hard",
        "Consider the following statements:",
        [
            "UNFCCC was adopted at Rio 1992",
            "Paris Agreement uses NDC architecture",
            "Montreal Protocol primarily targets CO2 net-zero pathways only",
        ],
        [0, 1],
        "Montreal is ODS-focused.",
        extra_topics=["Environmental Acts"],
    ))
    q.append(assertion_reason(
        "Economy", "Monetary Policy", "hard",
        "Inflation targeting requires credible institutional arrangements.",
        "In India, MPC is mandated to maintain CPI inflation within a tolerance band around the target.",
        "A",
        "Both true.",
        extra_topics=["Banking and Finance"],
    ))

    return q
