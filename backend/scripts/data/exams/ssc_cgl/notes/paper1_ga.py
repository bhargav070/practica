"""SSC CGL Paper 1 — General Awareness study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    h,
    learn_more,
    note,
    p,
    revise,
    story,
    table,
    timeline,
    trick,
)

PAPER1_GA_NOTES = {
    "Indian History": note(
        "Indian History — SSC CGL Essentials",
        "High-yield ancient, medieval, and modern anchors that recur in Tier-I GA.",
        18,
        [
            story(
                "SSC History is fact-dense but patterned: dynasties, reformers, Acts, and freedom-movement milestones. "
                "Build timelines and one-line identities (who / what / why asked) rather than essay narratives."
            ),
            h("Ancient India anchors"),
            bullets(
                [
                    "Indus Valley: urban planning, drainage, undeciphered script; sites Harappa, Mohenjo-daro, Lothal, Dholavira.",
                    "Vedic → Later Vedic: pastoral to agrarian; janapadas; varna elaboration.",
                    "Buddhism & Jainism (6th century BCE); Magadha rise; Mauryas — Ashoka's Dhamma & edicts.",
                    "Gupta age: classical literature/science markers; 'Golden Age' as cultural label, not social utopia.",
                    "South: Sangam literature; Cholas (later imperial phase) — naval & temple fame in medieval frame.",
                ]
            ),
            h("Medieval spine"),
            table(
                ["Theme", "SSC one-liners"],
                [
                    ["Delhi Sultanate", "Iltutmish (currency/statecraft), Alauddin markets, Muhammad bin Tughlaq experiments"],
                    ["Vijayanagara", "1336 foundation; Krishna Deva Raya; Talikota 1565"],
                    ["Mughals", "1526 Panipat; Akbar mansabdari & sulh-i-kul; Shah Jahan architecture; Aurangzeb Deccan"],
                    ["Bhakti–Sufi", "Kabir, Nanak, Chishti silsila — syncretic social spaces"],
                ],
            ),
            h("Modern & freedom movement"),
            timeline(
                [
                    ("1757", "Plassey — Company political foothold"),
                    ("1857", "Revolt — multiple centres; Bahadur Shah Zafar symbolic"),
                    ("1885", "Indian National Congress founded"),
                    ("1905", "Partition of Bengal; Swadeshi"),
                    ("1919", "Jallianwala; Rowlatt; Montagu–Chelmsford"),
                    ("1930", "Civil Disobedience; Dandi March"),
                    ("1942", "Quit India"),
                    ("1947", "Independence & Partition"),
                ]
            ),
            bullets(
                [
                    "Socio-religious reform: Brahmo Samaj, Arya Samaj, Aligarh movement, Jyotirao Phule, Narayana Guru.",
                    "Economic drain critique (Dadabhai Naoroji); moderate–extremist split; revolutionary strand.",
                    "Acts: Regulating Act 1773, Pitt's India Act 1784, Charter Acts, Government of India Acts 1919 & 1935.",
                ]
            ),
            trick(
                "Pair the person with the first",
                "SSC loves 'first' and 'founder' frames — keep a short list (first President of INC session, first woman President of INC, etc.).",
            ),
            *revise(
                [
                    "Harappan sites + Ashoka edicts",
                    "Sultanate & Mughal admin keywords",
                    "1857 → 1947 milestone timeline",
                ]
            ),
        ],
    ),
    "Geography": note(
        "Geography — Physical, Indian & World for SSC",
        "Landforms, climate, resources, and India map facts that feed Tier-I GA.",
        17,
        [
            story(
                "SSC Geography mixes school physical geography with India-specific lists: rivers, soils, crops, parks, and ports. "
                "Map visualisation beats rote paragraphs."
            ),
            h("Physical geography core"),
            bullets(
                [
                    "Earth motions: rotation (day/night), revolution (seasons); latitudes & longitudes; IST (82°30′ E).",
                    "Structure: crust–mantle–core; rocks: igneous, sedimentary, metamorphic.",
                    "Landforms: mountains, plateaus, plains; agents — river, wind, glacier, sea.",
                    "Atmosphere layers; weather vs climate; monsoon mechanism (basic).",
                ]
            ),
            h("India — physical & resources"),
            table(
                ["Theme", "High-yield facts"],
                [
                    ["Physiography", "Himalayas, Northern Plains, Peninsular Plateau, Coastal plains, Islands"],
                    ["Rivers", "Himalayan (perennial) vs Peninsular; east-flowing Godavari/Krishna/Cauvery; west Narmada/Tapi"],
                    ["Soils", "Alluvial, black (regur), red, laterite, arid — crop links"],
                    ["Crops", "Rice/wheat belts; cotton (black soil); tea (Assam/Hills); sugarcane"],
                    ["Minerals", "Coal/iron belts (Chotanagpur); petroleum basins; atomic minerals locations"],
                    ["Forests & parks", "Types by rainfall; famous National Parks/Tiger Reserves for static GK"],
                ],
            ),
            trick(
                "River–state–sea triangle",
                "For any major river Q, know origin region, states drained, and Bay of Bengal vs Arabian Sea outlet.",
            ),
            callout(
                "Tropic of Cancer passes through 8 Indian states — a perennial SSC favourite.",
                "info",
            ),
            learn_more(
                "World geography bites",
                "Continents, oceans, famous deserts, canals, and capitals appear in Static GK mix.",
                [
                    p(
                        "Keep a one-page list: longest rivers, largest deserts, important straits/canals (Suez, Panama), "
                        "and neighbouring countries of India with capitals."
                    ),
                ],
            ),
            *revise(
                [
                    "IST longitude; physiographic divisions",
                    "Major rivers east vs west flowing",
                    "Soil–crop and mineral belt pairs",
                ]
            ),
        ],
    ),
    "Indian Polity & Constitution": note(
        "Indian Polity & Constitution — SSC Must-Knows",
        "Preamble, Parts, Schedules, offices, and federal features asked in Tier-I.",
        20,
        [
            story(
                "Polity in SSC is precise: Article numbers for famous topics, who appoints whom, and which Schedule holds what. "
                "Accuracy beats lengthy political commentary."
            ),
            h("Constitution basics"),
            bullets(
                [
                    "Constituent Assembly: first sitting 9 Dec 1946; Constitution adopted 26 Nov 1949; commenced 26 Jan 1950.",
                    "Preamble: Sovereign, Socialist, Secular, Democratic, Republic; Justice, Liberty, Equality, Fraternity.",
                    "Borrowed features: know a short standard list (Parliamentary govt — UK; Fundamental Rights — USA, etc.).",
                    "Amendment: Article 368; basic structure doctrine (Kesavananda Bharati, 1973).",
                ]
            ),
            h("Parts & Schedules (exam table)"),
            table(
                ["Item", "Content cue"],
                [
                    ["Part III", "Fundamental Rights (Arts. 12–35)"],
                    ["Part IV", "Directive Principles (Arts. 36–51)"],
                    ["Part IV-A", "Fundamental Duties (Art. 51A)"],
                    ["5th Schedule", "Scheduled Areas & Tribes (other than 6th)"],
                    ["6th Schedule", "Tribal areas in Assam, Meghalaya, Tripura, Mizoram"],
                    ["7th Schedule", "Union, State, Concurrent Lists"],
                    ["8th Schedule", "Scheduled Languages"],
                    ["10th Schedule", "Anti-defection"],
                ],
            ),
            h("Union & State machinery"),
            bullets(
                [
                    "President: executive head; election by electoral college; impeachment Art. 61.",
                    "PM & Council of Ministers: collective responsibility to Lok Sabha.",
                    "Parliament: Lok Sabha, Rajya Sabha, President; Money Bills Art. 110.",
                    "Supreme Court: Art. 124+; judicial review; PIL evolution (conceptual).",
                    "Governor, CM, State legislature; Emergency provisions Arts. 352, 356, 360.",
                    "Election Commission, UPSC, CAG, Finance Commission — constitutional bodies vs statutory.",
                ]
            ),
            trick(
                "FR vs DPSP conflict memory",
                "FRs are justiciable; DPSPs are non-justiciable guidelines. Exam loves this contrast plus Art. 32 as 'heart and soul' (Ambedkar).",
            ),
            callout(
                "Fundamental Duties were added by the 42nd Amendment (1976) on Swaran Singh Committee recommendations.",
                "info",
            ),
            *revise(
                [
                    "Preamble keywords; 26 Nov / 26 Jan dates",
                    "Parts III, IV, IV-A; key Schedules 5–8, 10",
                    "President, Parliament, SC, Emergency articles",
                ]
            ),
        ],
    ),
    "Economy": note(
        "Economy — Basics for SSC CGL GA",
        "National income, money & banking, budget vocabulary, and Indian economy structure.",
        16,
        [
            story(
                "SSC Economy is terminology-heavy: GDP vs GNP, repo vs reverse repo, fiscal vs primary deficit. "
                "Know definitions cold; current numbers change — concepts do not."
            ),
            h("National income & sectors"),
            bullets(
                [
                    "GDP: value of final goods & services produced within domestic territory.",
                    "GNP ≈ GDP + net factor income from abroad.",
                    "Primary / secondary / tertiary sectors; formal vs informal employment cues.",
                    "Inflation: CPI vs WPI (know which basket idea); deflation/stagflation one-liners.",
                ]
            ),
            h("Money, banking & budget"),
            table(
                ["Term", "Meaning"],
                [
                    ["Repo rate", "RBI lends to banks against securities"],
                    ["Reverse repo", "RBI absorbs liquidity from banks"],
                    ["CRR / SLR", "Cash / liquid asset ratios banks must maintain"],
                    ["Fiscal deficit", "Borrowing need = expenditure − receipts (ex-borrowings)"],
                    ["Primary deficit", "Fiscal deficit − interest payments"],
                    ["Revenue deficit", "Revenue expenditure > revenue receipts"],
                ],
            ),
            bullets(
                [
                    "RBI: monetary policy; currency issuer; banker to government/banks.",
                    "Budget: Union Budget presented by Finance Minister; Finance Bill; Appropriation Bill.",
                    "Tax: direct vs indirect; GST as destination-based indirect tax (basic structure).",
                    "Planning legacy: Planning Commission → NITI Aayog (2015) — think tank, not Plan allocator.",
                ]
            ),
            trick(
                "Deficit ladder",
                "If interest is removed from fiscal deficit you get primary deficit — remember the subtraction direction.",
            ),
            *revise(
                [
                    "GDP vs GNP; CPI vs WPI idea",
                    "Repo, reverse repo, CRR, SLR",
                    "Fiscal / primary / revenue deficit",
                ]
            ),
        ],
    ),
    "General Science": note(
        "General Science — Physics, Chemistry, Biology Mix",
        "Everyday science and human body basics that dominate SSC Tier-I science questions.",
        17,
        [
            story(
                "SSC General Science is NCERT-flavoured: light, electricity, acids-bases, human systems, diseases, and environment links. "
                "Prefer crisp definitions and applications over derivations."
            ),
            h("Physics highlights"),
            bullets(
                [
                    "Motion, force, work, energy, power; SI units.",
                    "Light: reflection/refraction; mirrors & lenses; human eye defects (myopia/hypermetropia).",
                    "Electricity: current, voltage, resistance; Ohm's law; series/parallel intuition.",
                    "Heat: conduction, convection, radiation; temperature scales.",
                    "Sound: needs medium; ultrasonic uses; human hearing range ~20 Hz–20 kHz.",
                ]
            ),
            h("Chemistry highlights"),
            table(
                ["Topic", "SSC cue"],
                [
                    ["Atoms & molecules", "Atomic number, isotopes, valency"],
                    ["Acids–bases–salts", "pH scale; indicators; everyday examples"],
                    ["Metals & non-metals", "Reactivity cues; corrosion; alloys"],
                    ["Carbon compounds", "Fuels; polymers basics; soaps vs detergents idea"],
                    ["Daily chemistry", "Baking soda, washing soda, plaster of Paris, bleaching powder"],
                ],
            ),
            h("Biology highlights"),
            bullets(
                [
                    "Cell: prokaryote vs eukaryote; plant vs animal cell organelles.",
                    "Human systems: digestive, respiratory, circulatory, nervous, excretory — organ functions.",
                    "Vitamins & deficiency diseases; balanced diet.",
                    "Diseases: communicable vs non-communicable; vaccines; antibiotics target bacteria not viruses.",
                    "Plant physiology: photosynthesis, transpiration; ecology: food chain/web, ozone, greenhouse gases.",
                ]
            ),
            trick(
                "Deficiency table",
                "Vitamin A–night blindness, B1–beriberi, C–scurvy, D–rickets, Iodine–goitre — classic SSC matching.",
            ),
            *revise(
                [
                    "Lens defects & Ohm's law basics",
                    "pH and everyday chemicals",
                    "Vitamins, diseases, cell organelles",
                ]
            ),
        ],
    ),
    "Static GK": note(
        "Static GK — Lists That Win Marks",
        "Books, awards, organisations, sports, culture, and firsts — the memorisation layer of GA.",
        15,
        [
            story(
                "Static GK is a list sport. SSC recycles books-authors, national parks, classical dances, sports cups, and HQ of organisations. "
                "Maintain condensed sheets and revise weekly."
            ),
            h("Culture & heritage"),
            bullets(
                [
                    "Classical dances: Bharatanatyam, Kathak, Kathakali, Odissi, Kuchipudi, Manipuri, Mohiniyattam, Sattriya.",
                    "UNESCO World Heritage Sites in India — keep a rolling list of famous ones.",
                    "National symbols: animal, bird, flower, fruit, tree, river, anthem, emblem.",
                ]
            ),
            h("Institutions & awards"),
            table(
                ["Theme", "Examples to master"],
                [
                    ["Constitutional bodies", "ECI, UPSC, CAG, Finance Commission"],
                    ["International orgs", "UN organs, WHO, IMF, World Bank, WTO — HQ & heads habit"],
                    ["Awards", "Bharat Ratna, Padma; Nobel categories; Booker; major sports awards"],
                    ["Sports", "Cups/trophies; number of players; Olympic basics; venues of mega events"],
                    ["Books", "Famous autobiographies & political books repeatedly asked"],
                ],
            ),
            trick(
                "HQ pairing",
                "IMF & World Bank — Washington D.C.; WTO — Geneva; UNESCO — Paris; UNICEF — New York — drill these.",
            ),
            callout(
                "Static lists change slowly (new parks, new UNESCO sites) — update from reliable yearbooks before the exam window.",
                "warning",
            ),
            *revise(
                [
                    "Eight classical dances",
                    "Org HQs + major awards",
                    "National symbols + famous parks",
                ]
            ),
        ],
    ),
    "Current Affairs": note(
        "Current Affairs — How to Prepare for SSC",
        "A method for schemes, appointments, sports, and summits without drowning in noise.",
        14,
        [
            story(
                "SSC Current Affairs rewards breadth with short recall: scheme name + ministry + one purpose; person + post; "
                "tournament + winner. Last 8–12 months before the exam matter most."
            ),
            h("Coverage map"),
            table(
                ["Bucket", "What to capture"],
                [
                    ["Government schemes", "Name, launch year/context, ministry, beneficiary"],
                    ["Appointments", "Constitutional posts, chiefs of forces, new governors/CMs (as asked)"],
                    ["Economy CA", "Budget themes, CPI trends, major RBI actions (qualitative)"],
                    ["Science & space", "ISRO missions, vaccines, tech prizes"],
                    ["Sports & awards", "Winners of majors; national awards"],
                    ["International", "Summits hosted, India's MoUs, neighbouring geopolitics one-liners"],
                ],
            ),
            bullets(
                [
                    "Prefer monthly compilations + weekly revision MCQs over endless scrolling.",
                    "Make 1-line flash cards; revise names that repeat across newspapers.",
                    "Link CA to static: if a park is in news, revise its state; if a bank merger, revise regulator basics.",
                ]
            ),
            trick(
                "Scheme identity card",
                "For every scheme remember: full form (if any), ministry, and target group — three fields cover most MCQs.",
            ),
            *revise(
                [
                    "Last 8–12 months schemes & appointments",
                    "Sports winners + major summits",
                    "ISRO / science headlines with purpose line",
                ]
            ),
        ],
    ),
    "Computer Awareness Basics": note(
        "Computer Awareness Basics — Hardware, Software & Digits of Memory",
        "Tier-I friendly computer GK: generations, devices, memory units, OS/office basics, internet, and shortcuts that SSC still asks.",
        20,
        [
            story(
                "SSC computer awareness is not a B.Tech paper — it is vocabulary plus hierarchy: bit→byte→KB…, input vs output, system vs application software, and a few networking acronyms."
            ),
            h("Computer generations (one-liners)"),
            table(
                ["Generation", "Technology cue"],
                [
                    ["1st", "Vacuum tubes"],
                    ["2nd", "Transistors"],
                    ["3rd", "Integrated circuits"],
                    ["4th", "Microprocessors"],
                    ["5th", "AI / ULSI themes (as textbooks frame)"],
                ],
            ),
            h("Hardware map"),
            bullets(
                [
                    "Input: keyboard, mouse, scanner, mic; Output: monitor, printer, speaker.",
                    "CPU: ALU + CU + registers; speed in Hz/GHz.",
                    "Memory: primary (RAM, ROM/cache) vs secondary (HDD/SSD/USB).",
                    "Units: bit, nibble (4), byte (8), KB, MB, GB, TB (binary approximations in MCQs).",
                ]
            ),
            h("Software & OS"),
            bullets(
                [
                    "System software (OS, drivers) vs application software (Word, browsers).",
                    "OS roles: process, memory, file, device management; examples Windows/Linux/Android.",
                    "Programming language levels: machine → assembly → high-level.",
                ]
            ),
            h("MS Office & internet (exam slice)"),
            bullets(
                [
                    "Word/Excel/PowerPoint: file extensions, basic shortcut culture (Ctrl+C/V/X/Z/S).",
                    "Excel: cell, sheet, workbook; SUM/AVERAGE ideas.",
                    "Internet: browser, URL, HTTP/HTTPS, email, cloud storage concepts.",
                    "Network: LAN/MAN/WAN; modem/router; IP address idea.",
                    "Security: virus/malware, phishing, strong passwords, firewall basics.",
                ]
            ),
            trick(
                "RAM vs ROM",
                "RAM volatile working memory; ROM stores firmware — classic SSC pair.",
            ),
            *revise(
                [
                    "5 generations technology cues",
                    "Input/output/CPU/memory hierarchy",
                    "Bit→byte→KB…; RAM vs ROM",
                    "OS vs apps; LAN/WAN; HTTPS",
                ]
            ),
        ],
    ),
}
