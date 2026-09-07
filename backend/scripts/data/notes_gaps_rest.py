"""Full notes for new UPSC chapters outside Polity."""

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

HISTORY_GAP_NOTES = {
    "Post-Independence India": note(
        "Post-Independence India — Nation-Building After 1947",
        "Integration, Constitution, planning, wars, Green Revolution, Emergency, liberalisation, and the making of contemporary India — Spectrum's second half for Prelims.",
        28,
        [
            story(
                "Midnight 1947 was not an ending — it was a construction site: borders to draw, princely states to join, refugees to house, a Constitution to finish, and a hungry nation to feed."
            ),
            h("Integration & reorganisation"),
            bullets(
                [
                    "Sardar Patel + V.P. Menon — instruments of accession; privy purses later abolished (26th Amendment context).",
                    "Hyderabad (Operation Polo), Junagadh, Kashmir — special accession stories.",
                    "States Reorganisation Act, 1956 — linguistic states after SRC; later creations (Bombay split, Northeast, etc.).",
                    "Goa liberation 1961; Sikkim joining 1975; newer states (2000, Telangana 2014).",
                ]
            ),
            h("Political & constitutional consolidation"),
            timeline(
                [
                    ("1950", "Republic; Constitution begins"),
                    ("1951–52", "First general elections — universal adult franchise"),
                    ("1951", "First Five Year Plan begins"),
                    ("1962/65/71", "Wars with China / Pakistan; Bangladesh liberation 1971"),
                    ("1975–77", "National Emergency — civil liberties crisis"),
                    ("1991", "Economic liberalisation (LPG)"),
                    ("2017", "GST major rollout era"),
                ]
            ),
            h("Economy & society"),
            bullets(
                [
                    "Planning Commission (1950) → mixed economy; Mahalanobis heavy industry tilt in 2nd Plan.",
                    "Green Revolution (late 1960s) — HYV wheat/rice, irrigation, fertilisers — food security leap with regional bias.",
                    "Bank nationalisation 1969; MRTP; licence-permit raj debates.",
                    "White Revolution / Operation Flood — dairy cooperatives.",
                    "1991 crisis → liberalisation, privatisation, globalisation; SEBI/markets deepen.",
                    "Poverty debates: committees, MPI, schemes from IRDP to MGNREGA to DBT.",
                ]
            ),
            h("Foreign policy arcs"),
            bullets(
                [
                    "Nehruvian non-alignment; Panchsheel (1954).",
                    "1971 Indo-Soviet Treaty; Bangladesh war.",
                    "Look East → Act East; Indo-Pacific framing.",
                    "Nuclear: Smiling Buddha 1974; Pokhran-II 1998; civil nuclear deals later.",
                ]
            ),
            h("Movements & democracy"),
            bullets(
                [
                    "JP movement; Emergency aftermath; Janata experiment.",
                    "Mandal Commission → OBC reservations politics (1990).",
                    "Chipko, Narmada, environmentalism; Right to Information movement → RTI 2005.",
                    "Coalition era federalism; economic reforms continuity with social rights statutes.",
                ]
            ),
            trick("SRC 1956", "States Reorganisation is 1956 — not 1947. Linguistic federalism is post-independence design."),
            callout("Prelims mixes static post-1947 facts with polity (Emergency, amendments) and economy (1991, GST).", "info"),
            *revise(
                [
                    "Patel integration; SRC 1956; Goa 1961",
                    "Plans from 1951; Green Revolution; bank nationalisation 1969",
                    "Emergency 1975; LPG 1991; Pokhran-II 1998",
                    "NAM/Panchsheel; Act East; RTI 2005",
                ]
            ),
        ],
    ),
}

GEOGRAPHY_GAP_NOTES = {
    "Oceanography": note(
        "Oceanography — Relief, Waves, Currents & Resources",
        "Ocean floor morphology, temperature-salinity, tides, waves, currents, El Niño, EEZ/UNCLOS, and India's blue economy — physical geography for Prelims.",
        26,
        [
            story(
                "The ocean is Earth's hidden topography: shelves like flooded plains, trenches like inverted mountains, and currents like conveyor belts that rearrange climate."
            ),
            h("Ocean floor relief"),
            table(
                ["Feature", "What it is"],
                [
                    ["Continental shelf", "Shallow submerged margin — rich fisheries & hydrocarbons"],
                    ["Continental slope / rise", "Steep descent then sediment apron"],
                    ["Abyssal plain", "Deep flat ocean floor"],
                    ["Mid-ocean ridge", "Divergent plate volcanism; new crust"],
                    ["Trench", "Convergent subduction; deepest (Mariana)"],
                    ["Seamount / guyot", "Underwater volcano / flat-topped seamount"],
                ],
            ),
            h("Temperature, salinity, density"),
            bullets(
                [
                    "Surface temperature varies with latitude, currents, and upwelling.",
                    "Salinity ~35 ppt average; higher in subtropics; lower near river mouths/poles.",
                    "Thermohaline circulation — density-driven deep global conveyor.",
                    "Upwelling brings cold nutrient-rich water — fisheries bloom.",
                ]
            ),
            h("Waves, tides, currents"),
            bullets(
                [
                    "Waves: wind energy; tsunami = seismic displacement (not wind).",
                    "Tides: gravitational Sun+Moon; spring (aligned) vs neap (quadrature).",
                    "Currents: warm (Gulf Stream) vs cold (Humboldt/Canary); drive climate & fog coasts.",
                    "Indian Ocean: monsoon-driven current reversal — unique seasonal signature.",
                ]
            ),
            h("Climate teleconnections"),
            bullets(
                [
                    "El Niño / La Niña — Pacific SST anomalies affecting monsoon & disasters.",
                    "IOD (Indian Ocean Dipole) — additional monsoon modulator.",
                    "Cyclones: warm SST + Coriolis; Bay of Bengal especially active.",
                ]
            ),
            h("UNCLOS & resources"),
            bullets(
                [
                    "Territorial sea, contiguous zone, EEZ (~200 nm), continental shelf rights.",
                    "EEZ: sovereign rights over resources, not full sovereignty like land.",
                    "Polymetallic nodules, energy, fisheries — blue economy agenda.",
                    "India: CRZ notifications for coastal regulation; island development sensitivity.",
                ]
            ),
            h("Coral & coasts"),
            bullets(
                [
                    "Coral reefs: tropical clear waters; bleaching from warming/acidification.",
                    "Mangroves (Sundarbans) — storm buffers & nurseries.",
                    "Ocean acidification from CO₂ uptake — carbonate chemistry threat.",
                ]
            ),
            trick("EEZ ≠ territory", "Resource rights ≠ sovereignty. Ships' navigation freedoms differ by zone."),
            *revise(
                [
                    "Shelf–slope–trench–ridge map",
                    "Spring/neap tides; warm vs cold currents",
                    "El Niño & monsoon; BoB cyclones",
                    "UNCLOS EEZ 200 nm; blue economy",
                ]
            ),
        ],
    ),
    "Population and Settlement": note(
        "Population & Settlement — Demography, Migration & Cities",
        "Census metrics, demographic transition, migration push–pull, urbanisation, settlements, and India's population policies — human geography core.",
        26,
        [
            story(
                "Every dot on a population map is a decision: to stay, to move, to cluster in a city, or to thin out across rainfed villages — demography is geography with a heartbeat."
            ),
            h("Core measures"),
            table(
                ["Indicator", "Meaning"],
                [
                    ["Density", "People per unit area"],
                    ["Sex ratio", "Females per 1000 males (India convention)"],
                    ["CBR / CDR", "Births/deaths per 1000 mid-year population"],
                    ["TFR", "Average children per woman; replacement ~2.1"],
                    ["IMR / MMR", "Infant / maternal mortality"],
                    ["LFPR / WPR", "Labour force / worker ratios"],
                    ["Literacy", "Defined census thresholds"],
                ],
            ),
            h("Demographic transition & dividend"),
            bullets(
                [
                    "Stages: high birth/death → falling death → falling birth → low both.",
                    "Demographic dividend: working-age bulge — opportunity if skilling/jobs exist.",
                    "Ageing: rising elderly dependency in advanced transition states.",
                    "India's interstate diversity: some states near replacement; others higher TFR.",
                ]
            ),
            h("Migration"),
            bullets(
                [
                    "Push: unemployment, disaster, conflict, land pressure.",
                    "Pull: jobs, education, amenities, networks.",
                    "Types: rural–urban, inter-state, seasonal/circular, international remittances.",
                    "Census / NSS / PLFS lenses differ — know concept more than one number.",
                ]
            ),
            h("Settlements & urbanisation"),
            bullets(
                [
                    "Rural patterns: nucleated, dispersed, linear, isolated.",
                    "Urban: towns, census towns (population/density/non-farm criteria), cities, million-plus, megacities.",
                    "Primate city / conurbation / sprawl / slums — exam vocabulary.",
                    "Smart Cities, AMRUT, PMAY — urban mission landscape.",
                ]
            ),
            h("Population policy"),
            bullets(
                [
                    "NPP 2000 — stabilisation goals; reproductive health approach (vs coercive stereotypes).",
                    "Family welfare programmes; unmet need & female literacy as strongest levers.",
                    "Ethics: voluntarism, quality of care, gender equity.",
                ]
            ),
            trick("Sex ratio definition", "India: females per 1000 males — don't invert in options."),
            *revise(
                [
                    "Density, sex ratio, TFR~2.1 replacement",
                    "Demographic dividend vs ageing",
                    "Push–pull migration; census town criteria",
                    "NPP 2000; urban missions",
                ]
            ),
        ],
    ),
    "Resources and Agriculture": note(
        "Resources & Agriculture — Soils, Water, Crops & Land",
        "Resource classification, Indian soils, irrigation, cropping patterns, Green Revolution to millets, and sustainable land management.",
        27,
        [
            story(
                "India's wealth is not only in factories — it is in black cotton soil, canal commands, groundwater under stress, and the monsoon gamble every farmer still takes."
            ),
            h("Resource ideas"),
            bullets(
                [
                    "Renewable vs non-renewable; biotic vs abiotic; potential vs developed.",
                    "Resource conservation ≠ no use — sustainable yield & intergenerational equity.",
                    "Energy, minerals, forests, water, soils — linked systems.",
                ]
            ),
            h("Indian soils (exam map)"),
            table(
                ["Soil", "Where / crop link"],
                [
                    ["Alluvial", "Northern plains, deltas — intensive agriculture"],
                    ["Black (regur)", "Deccan trap — cotton"],
                    ["Red & yellow", "Crystalline rocks — millets, pulses often"],
                    ["Laterite", "High rainfall leaching — cashew, plantation after management"],
                    ["Arid / desert", "Rajasthan — irrigation dependent"],
                    ["Forest / mountain", "Himalayan slopes — terrace farming"],
                    ["Peaty / saline-alkaline", "Special reclamation needs"],
                ],
            ),
            h("Agriculture systems"),
            bullets(
                [
                    "Types: subsistence, commercial, plantation, mixed, intensive, extensive.",
                    "Cropping seasons: kharif, rabi, zaid.",
                    "Green Revolution package: HYV + water + chemicals + procurement — wheat/rice bias.",
                    "Evergreen / second green revolution themes: pulses, oilseeds, east/northeast, nutrition.",
                    "Millets (Shree Anna) — climate-resilient nutrition crops.",
                ]
            ),
            h("Water & irrigation"),
            bullets(
                [
                    "Sources: canals, wells/tubewells, tanks; drip/sprinkler micro-irrigation.",
                    "Watershed management — ridge to valley soil-water conservation.",
                    "Groundwater over-exploitation — dark blocks; energy-water nexus.",
                    "Multipurpose projects: power + irrigation + flood control trade-offs.",
                ]
            ),
            h("Land degradation & fixes"),
            bullets(
                [
                    "Erosion, salinity, waterlogging, chemicalisation, deforestation.",
                    "Contour bunding, terracing, cover crops, agroforestry, organic practices.",
                    "Land reforms legacy: intermediaries abolished, tenancy, ceilings — incomplete equity story.",
                ]
            ),
            h("Institutions & markets"),
            bullets(
                [
                    "MSP & procurement; FCI buffers; PDS.",
                    "APMC debates; e-NAM; FPOs; contract farming.",
                    "NABARD; crop insurance (PMFBY); KCC credit.",
                ]
            ),
            trick("Black soil = cotton", "Regur / black cotton soil of Deccan — classic match question."),
            *revise(
                [
                    "Soil–crop pairs; kharif/rabi",
                    "Green Revolution package & limits",
                    "Irrigation types; watershed; groundwater stress",
                    "MSP–FCI–PDS; millets push",
                ]
            ),
        ],
    ),
}

ECONOMY_GAP_NOTES = {
    "Agriculture and Food": note(
        "Agriculture & Food — Production, Markets & Security",
        "Farm livelihoods, MSP/procurement, NFSA/PDS, agri-markets, food inflation, and processing — Indian economy's largest employer theme.",
        26,
        [
            story(
                "Food security is a logistics miracle every day: farm gate → mandi/FCI → fair price shop — plus the politics of MSP, and the science of nutrition."
            ),
            h("Structure of Indian agriculture"),
            bullets(
                [
                    "Share in GDP declined; share in employment still high — structural transformation incomplete.",
                    "Small/marginal holdings dominate; monsoon & groundwater risk.",
                    "Allied sectors: dairy, poultry, fisheries, horticulture — growth engines.",
                ]
            ),
            h("Price & market policy"),
            table(
                ["Instrument", "Role"],
                [
                    ["MSP", "Price floor signal for specified crops"],
                    ["Procurement / FCI", "Buffer stocks & PDS supply"],
                    ["APMC / e-NAM", "Regulated markets vs unified electronic market"],
                    ["PM-AASHA / Op Greens", "Price support / TOP stabilisation themes"],
                    ["Export–import tweaks", "Domestic price management"],
                ],
            ),
            h("Food security architecture"),
            bullets(
                [
                    "NFSA — legal entitlements; priority/AAY households.",
                    "TPDS / One Nation One Ration Card — portability.",
                    "PM POSHAN (mid-day meal) — school nutrition.",
                    "Fortification & diet diversity — beyond calories.",
                    "Buffer norms — price stability & calamity response.",
                ]
            ),
            h("Income & risk"),
            bullets(
                [
                    "PM-KISAN income support; KCC; interest subvention themes.",
                    "PMFBY crop insurance — design & claim issues often in news.",
                    "FPOs, cooperatives, contract farming — aggregation & risk sharing.",
                    "Terms of trade for farmers — relative prices received vs paid.",
                ]
            ),
            h("Food processing & trade"),
            bullets(
                [
                    "PMFME; mega food parks; cold chains — cut post-harvest loss.",
                    "APEDA — agri exports; GI tags for unique products.",
                    "FSSAI — safety standards.",
                    "Edible oil / pulse import dependence — self-reliance missions.",
                ]
            ),
            trick("NFSA is law", "Food security is not only a scheme slogan — NFSA creates justiciable statutory entitlements."),
            *revise(
                [
                    "MSP–procurement–PDS–NFSA chain",
                    "ONORC portability; PM POSHAN",
                    "e-NAM/APMC; PMFBY; PM-KISAN",
                    "Processing, cold chain, FSSAI, APEDA",
                ]
            ),
        ],
    ),
    "Industry and Infrastructure": note(
        "Industry & Infrastructure — Manufacturing, Logistics & Capex",
        "Industrial policy, PLI/Make in India, core industries, MSMEs, logistics (Gati Shakti), and physical connectivity programmes.",
        26,
        [
            story(
                "A factory is only as competitive as the road, rail, port, and power line behind it — industrial policy today is really infrastructure plus incentives plus skills."
            ),
            h("Industrial structure"),
            bullets(
                [
                    "Primary / secondary / tertiary; organised vs unorganised.",
                    "Core industries (classic eight): coal, crude oil, natural gas, refinery products, fertilisers, steel, cement, electricity.",
                    "MSMEs — employment & entrepreneurship backbone; formalisation push.",
                    "Public sector vs private; strategic sectors.",
                ]
            ),
            h("Policy toolkit"),
            table(
                ["Initiative", "Intent"],
                [
                    ["Make in India / Atmanirbhar", "Investment, manufacturing depth"],
                    ["PLI schemes", "Production-linked incentives for scale"],
                    ["Industrial corridors / SEZs", "Clustered manufacturing & exports"],
                    ["Startup India", "Entrepreneurship ecosystem"],
                    ["Quality Control Orders", "Standards & non-tariff quality"],
                    ["Ease of doing business reforms", "Compliance simplification"],
                ],
            ),
            h("Infrastructure programmes"),
            bullets(
                [
                    "National Infrastructure Pipeline; National Monetisation Pipeline themes.",
                    "PM Gati Shakti — multimodal planning platform.",
                    "Bharatmala (roads), Sagarmala (ports), UDAN (regional air), DFCs (rail freight).",
                    "Metros, BharatNet, power T&D, renewable parks, semiconductor mission.",
                    "PPP models — risk sharing; VGF debates.",
                ]
            ),
            h("Logistics & competitiveness"),
            bullets(
                [
                    "National Logistics Policy — lower cost, higher efficiency.",
                    "Multimodal hubs; warehousing; coastal shipping & inland waterways.",
                    "Export competitiveness = quality + time + cost + FTAs.",
                ]
            ),
            trick("Core eight", "Memorise the eight core industries — IIP questions love them."),
            *revise(
                [
                    "Eight core industries",
                    "PLI + Make in India + MSME",
                    "Gati Shakti; Bharatmala; Sagarmala; UDAN; DFC",
                    "NIP/NMP; logistics cost agenda",
                ]
            ),
        ],
    ),
    "Inflation and Employment": note(
        "Inflation & Employment — Prices, Jobs & Policy Response",
        "CPI/WPI, inflation types, MPC targeting, labour force concepts, unemployment types, PLFS, and the inflation–jobs policy trade-off.",
        26,
        [
            story(
                "When prices race, wages lag, and job quality thins, households feel macroeconomics in the kitchen — this chapter is the kitchen view of RBI and labour surveys."
            ),
            h("Inflation measures"),
            bullets(
                [
                    "CPI (combined) — retail; MPC's inflation target framework (~4% ±2 band).",
                    "WPI — wholesale; producer pipeline signal.",
                    "GDP deflator — broadest price index from national accounts.",
                    "Core inflation — excludes volatile food/fuel (typical definition).",
                    "Headline vs core; food inflation politics in India.",
                ]
            ),
            h("Types & causes"),
            table(
                ["Type", "Driver"],
                [
                    ["Demand-pull", "Excess aggregate demand"],
                    ["Cost-push", "Input shocks, wages, supply chain"],
                    ["Structural", "Bottlenecks, agriculture supply rigidities"],
                    ["Built-in", "Expectations & indexation spirals"],
                    ["Stagflation", "Inflation + stagnation"],
                    ["Hyperinflation", "Explosive price rise"],
                    ["Disinflation", "Falling inflation rate (prices may still rise)"],
                ],
            ),
            h("Policy response"),
            bullets(
                [
                    "Monetary: repo/liquidity (LAF), CRR/SLR tools historically, communication.",
                    "Fiscal: spending restraint, tax tweaks, buffer release, import easing.",
                    "Administrative: stock limits, export bans — short-run, distortion risk.",
                ]
            ),
            h("Employment concepts"),
            bullets(
                [
                    "Labour force = employed + unemployed (seeking).",
                    "LFPR, WPR, unemployment rate — PLFS definitions matter.",
                    "Types: frictional, structural, cyclical, seasonal, disguised (agriculture), technological.",
                    "Formal vs informal; gig/platform work; female LFPR puzzle.",
                    "MGNREGA as demand-driven rural employment floor.",
                    "Skill India / apprenticeships — employability bridge.",
                ]
            ),
            h("Phillips curve intuition"),
            p("Short-run trade-off debates between inflation and unemployment; long-run monetary neutrality arguments — Prelims usually stays conceptual."),
            trick("Disinflation ≠ deflation", "Disinflation = inflation rate falling. Deflation = price level falling."),
            *revise(
                [
                    "CPI target ~4%; WPI vs CPI",
                    "Demand-pull vs cost-push; stagflation",
                    "LFPR/WPR/UR; disguised unemployment",
                    "MPC tools + PLFS + MGNREGA",
                ]
            ),
        ],
    ),
    "Inclusive Growth": note(
        "Inclusive Growth — Equity, Poverty & Human Development",
        "What inclusive growth means, poverty/MPI/Gini, financial inclusion, social infrastructure, SDGs, and India's redistribution toolkit.",
        25,
        [
            story(
                "Growth that does not invite the last citizen into classrooms, clinics, and bank accounts is incomplete — inclusive growth is GDP with a conscience and a dashboard."
            ),
            h("Meaning"),
            bullets(
                [
                    "Broad-based opportunity: jobs, skills, assets, services — not trickle-down alone.",
                    "Reduce poverty & inequality while sustaining productivity growth.",
                    "Regional, gender, caste, disability inclusion lenses.",
                ]
            ),
            h("Measurement"),
            table(
                ["Metric", "Captures"],
                [
                    ["Poverty lines / HCR", "Consumption poverty (method debates)"],
                    ["MPI", "Health, education, living standards deprivations"],
                    ["Gini / Lorenz", "Inequality"],
                    ["HDI / GII", "Human development / gender gaps"],
                    ["SDG indices", "2030 agenda scorecards"],
                ],
            ),
            h("Financial & digital inclusion"),
            bullets(
                [
                    "PMJDY accounts; UPI; DBT; insurance/pension micro-products.",
                    "JAM trinity — identity + account + mobile.",
                    "Account Aggregator / data empowerment with consent.",
                ]
            ),
            h("Social infrastructure & affirmative action"),
            bullets(
                [
                    "Education & health as growth foundations (NEP, Ayushman, HWCs).",
                    "Reservations & targeted schemes for historically disadvantaged groups.",
                    "Aspiration Districts — convergence in lagging regions.",
                    "CSR under Companies Act — corporate social spend norms.",
                ]
            ),
            h("Policy philosophies"),
            bullets(
                [
                    "Universal basic services vs universal basic income debates.",
                    "Progressive taxation + transfers.",
                    "Care economy & women's work recognition.",
                    "Just transition for fossil-dependent regions/workers.",
                ]
            ),
            trick("Growth vs inclusive growth", "High GDP + rising Gini without mobility ≠ inclusive."),
            *revise(
                [
                    "Inclusive = equity + opportunity + sustainability",
                    "MPI, Gini, HDI/GII, SDGs",
                    "JAM–DBT–UPI inclusion stack",
                    "Social infra + Aspiration Districts",
                ]
            ),
        ],
    ),
    "Budget and Planning": note(
        "Budget & Planning — AFS, Deficits, FRBM & NITI Era",
        "How the Union Budget is built and passed, deficit concepts, FRBM, vote-on-account, and the shift from Five-Year Plans to NITI Aayog.",
        27,
        [
            story(
                "Budget day is the republic doing household accounts in public: what it earns, what it spends, what it borrows — and what it promises to become."
            ),
            h("Constitutional basics"),
            bullets(
                [
                    "Art 112 — Annual Financial Statement.",
                    "Consolidated Fund, Contingency Fund, Public Account — three pots.",
                    "No tax without law authority; appropriation needed to withdraw from Consolidated Fund.",
                ]
            ),
            h("Budget structure"),
            table(
                ["Part", "Contains"],
                [
                    ["Revenue budget", "Revenue receipts & revenue expenditure"],
                    ["Capital budget", "Capital receipts (incl. borrowings) & capital expenditure"],
                    ["Finance Bill", "Tax proposals"],
                    ["Appropriation Bill", "Authorises withdrawals"],
                    ["Demands for grants", "Ministry-wise spending asks"],
                ],
            ),
            h("Deficit glossary"),
            bullets(
                [
                    "Revenue deficit — revenue exp > revenue receipts.",
                    "Effective revenue deficit — adjusts for grants creating capital assets.",
                    "Fiscal deficit — broad borrowing need (exp − receipts excl borrowings).",
                    "Primary deficit — fiscal deficit − interest payments.",
                    "Monetisation debates historically — RBI financing.",
                ]
            ),
            h("Process politics"),
            steps(
                [
                    "Presentation & budget speech / documents (incl. Economic Survey separately).",
                    "General discussion; detailed demands; cut motions.",
                    "Guillotine — pending demands voted due to time.",
                    "Appropriation & Finance Bills passed; Presidential assent.",
                    "Vote on Account if interim grant needed before full passage.",
                ]
            ),
            h("FRBM & transparency"),
            bullets(
                [
                    "Fiscal Responsibility framework — deficit/debt glide paths.",
                    "Off-budget borrowings — transparency concern.",
                    "Outcome / gender / green budgeting statements — quality of spend.",
                ]
            ),
            h("Planning evolution"),
            bullets(
                [
                    "Planning Commission (1950) + Five-Year Plans — central planning era.",
                    "NITI Aayog (2015) — strategy, competitive/cooperative federalism, not financial allocator like old PC.",
                    "Finance Commission remains the constitutional tax-devolution referee.",
                ]
            ),
            trick("Fiscal vs primary", "Primary = fiscal − interest. Interest heavy → primary looks better than fiscal."),
            *revise(
                [
                    "Art 112 AFS; three funds",
                    "Revenue/capital; FD/RD/PD definitions",
                    "Finance vs Appropriation Bills; Vote on Account",
                    "FRBM; PC → NITI; FC still constitutional",
                ]
            ),
        ],
    ),
}

ENVIRONMENT_GAP_NOTES = {
    "Conservation and Protected Areas": note(
        "Conservation & Protected Areas — In-situ Shields for Biodiversity",
        "National Parks, Sanctuaries, Biosphere Reserves, Project Tiger/Elephant, corridors, ESZ, Ramsar, and community conservation — Prelims map + law.",
        26,
        [
            story(
                "A protected area is a legal fence around evolution: genes, species, and landscapes get time and space to persist while the economy grows around them."
            ),
            h("Protected area categories (Wildlife Protection framework)"),
            table(
                ["Category", "Protection flavour"],
                [
                    ["National Park", "Highest; no private rights generally"],
                    ["Wildlife Sanctuary", "Regulated rights possible"],
                    ["Conservation / Community Reserve", "Buffer & community stewardship models"],
                    ["Tiger Reserve", "Core-buffer critical tiger habitat architecture"],
                    ["Biosphere Reserve", "UNESCO MAB idea: core–buffer–transition"],
                ],
            ),
            h("Flagship projects"),
            bullets(
                [
                    "Project Tiger (1973) — tiger reserves; NTCA oversight themes.",
                    "Project Elephant — corridors & human–elephant conflict.",
                    "Other recoveries: crocodile, rhino, snow leopard, bustard contexts; cheetah reintroduction debates.",
                ]
            ),
            h("In-situ vs ex-situ"),
            bullets(
                [
                    "In-situ: conserve in natural habitat (PAs, sacred groves).",
                    "Ex-situ: zoos, seed banks, gene banks, captive breeding.",
                    "Corridors — genetic connectivity; anti-fragmentation.",
                    "Eco-Sensitive Zones — regulate land use around PAs.",
                ]
            ),
            h("Wetlands & heritage"),
            bullets(
                [
                    "Ramsar sites — wetlands of international importance.",
                    "Natural World Heritage (e.g., Western Ghats, Kaziranga contexts).",
                    "Mangroves, coral, seagrass — blue carbon & coastal defence.",
                ]
            ),
            h("Threats & tools"),
            bullets(
                [
                    "Habitat loss, poaching, invasive species, pollution, climate change.",
                    "CITES trade controls; IUCN Red List status language.",
                    "Forest Rights Act interface with critical wildlife habitats — sensitive balance.",
                    "Community conserved areas — stewardship beyond fences.",
                ]
            ),
            trick("NP vs Sanctuary", "National Park stricter than Sanctuary on rights/activities — standard MCQ."),
            *revise(
                [
                    "NP / WLS / CR / BR differences",
                    "Project Tiger 1973; corridors; ESZ",
                    "Ramsar; WH natural sites",
                    "In-situ vs ex-situ; CITES/IUCN",
                ]
            ),
        ],
    ),
    "International Conventions": note(
        "International Environmental Conventions — From Rio to Paris",
        "UNFCCC/Paris, CBD/Nagoya/Cartagena, Montreal/Kigali, UNCCD, Ramsar, CITES, chemicals conventions, and negotiation keywords (NDC, CBDR, L&D).",
        27,
        [
            story(
                "The atmosphere and oceans ignore passports — so diplomacy invents treaties. Prelims tests whether you know which treaty fixes ozone, which fixes climate, and which fixes wildlife trade."
            ),
            h("Climate cluster"),
            table(
                ["Instrument", "Core idea"],
                [
                    ["UNFCCC", "Climate framework convention"],
                    ["Kyoto Protocol", "Binding Annex-I targets era; flexibility mechanisms"],
                    ["Paris Agreement", "NDCs; well below 2°C / pursue 1.5°C; ratcheting ambition"],
                    ["COP", "Conference of Parties decision factory"],
                ],
            ),
            bullets(
                [
                    "CBDR–RC — common but differentiated responsibilities.",
                    "Climate finance, technology transfer, adaptation, loss & damage.",
                    "India: NDCs & long-term net-zero announcement (2070) — verify latest numbers in current affairs.",
                    "EU CBAM — carbon border adjustment trade–climate interface.",
                ]
            ),
            h("Biodiversity cluster"),
            bullets(
                [
                    "CBD — conservation, sustainable use, benefit sharing.",
                    "Nagoya Protocol — access & benefit sharing (ABS).",
                    "Cartagena Protocol — biosafety / LMOs.",
                    "CITES — international wildlife trade permits.",
                    "CMS (Bonn) — migratory species.",
                ]
            ),
            h("Ozone & chemicals"),
            bullets(
                [
                    "Montreal Protocol — ODS success story; Multilateral Fund.",
                    "Kigali Amendment — HFCs phase-down.",
                    "Basel — hazardous wastes movement.",
                    "Stockholm — POPs; Rotterdam — PIC chemicals; Minamata — mercury.",
                ]
            ),
            h("Land, water, disasters"),
            bullets(
                [
                    "UNCCD — desertification.",
                    "Ramsar — wetlands.",
                    "Sendai Framework — disaster risk reduction.",
                    "Agenda 21 / Rio principles — sustainable development roots; SDGs successor framing.",
                ]
            ),
            trick("Montreal ≠ Kyoto", "Montreal = ozone. Kyoto/Paris = climate. Never swap."),
            callout("Match the protocol to the problem: ozone, climate, ABS, biosafety, waste, mercury.", "warning"),
            *revise(
                [
                    "UNFCCC–Kyoto–Paris–NDC–CBDR",
                    "CBD–Nagoya–Cartagena–CITES",
                    "Montreal–Kigali; Basel–Stockholm–Minamata",
                    "UNCCD; Ramsar; Sendai",
                ]
            ),
        ],
    ),
}

SCIENCE_GAP_NOTES = {
    "Biotechnology": note(
        "Biotechnology — Genes, Tools, Applications & Ethics",
        "rDNA, PCR, CRISPR, GM crops, vaccines, stem cells, bioethics, biosafety (GEAC), and bioeconomy — Science & Tech Prelims staple.",
        26,
        [
            story(
                "Biotechnology is humanity editing life's source code — sometimes to make insulin, sometimes to make pest-resistant cotton, always with a biosafety and ethics footnote."
            ),
            h("Core toolkit"),
            table(
                ["Tool", "Use"],
                [
                    ["rDNA / cloning vectors", "Move genes across organisms"],
                    ["PCR", "Amplify DNA"],
                    ["Gel electrophoresis", "Separate fragments"],
                    ["CRISPR-Cas", "Precise gene editing"],
                    ["DNA fingerprinting", "Identity / forensics"],
                    ["Tissue culture", "Clonal propagation"],
                    ["mAbs", "Therapeutics / diagnostics"],
                ],
            ),
            h("Applications"),
            bullets(
                [
                    "Health: recombinant insulin, vaccines (incl. platform technologies), gene therapy horizons, diagnostics.",
                    "Agriculture: Bt crops, GM mustard debates, biofortification (Golden Rice concept), biopesticides.",
                    "Industry: enzymes, biofuels, bioremediation.",
                    "Environment: biosensors; waste valorization.",
                ]
            ),
            h("GM & biosafety in India"),
            bullets(
                [
                    "GEAC and regulatory pipeline for environmental release.",
                    "Cartagena Protocol — LMO movement across borders.",
                    "Labelling, coexistence, and farmer choice debates.",
                    "Bt cotton — insecticidal Cry proteins; resistance management needed.",
                ]
            ),
            h("Stem cells & regenerative ideas"),
            p("Undifferentiated cells capable of specialisation; adult vs embryonic ethics; clinical translation caution against unproven therapies."),
            h("Ethics & IP"),
            bullets(
                [
                    "Bioethics: consent, equity, dual-use research, germline editing red lines.",
                    "Biopiracy vs fair ABS (Nagoya spirit).",
                    "AMR — antibiotic misuse threatens biotech gains in medicine.",
                ]
            ),
            trick("PCR amplifies DNA — not protein", "Central dogma confusion is a favourite wrong option."),
            *revise(
                [
                    "PCR, rDNA, CRISPR roles",
                    "Bt cotton; GEAC biosafety",
                    "Vaccines/insulin biotech; stem cell caution",
                    "Bioethics + ABS + AMR",
                ]
            ),
        ],
    ),
    "Health and Diseases": note(
        "Health & Diseases — Public Health for Prelims",
        "Communicable vs NCD, vectors, immunisation, national programmes, nutrition, One Health, and health system architecture (PHC to PMJAY).",
        26,
        [
            story(
                "A nation's health is measured not only in hospitals but in ORS packets, vaccine cold chains, clean water, and whether a woman can reach a facility before eclampsia wins."
            ),
            h("Disease classification"),
            bullets(
                [
                    "Communicable: pathogen transmission (air, water, vector, contact, blood).",
                    "NCD: CVD, diabetes, cancer, chronic respiratory — lifestyle + genetics + environment.",
                    "Zoonoses: animal–human spillover — One Health approach.",
                    "Neglected tropical diseases & re-emerging infections.",
                ]
            ),
            h("High-yield diseases & control"),
            table(
                ["Theme", "Notes"],
                [
                    ["TB", "NTEP; drug resistance vigilance"],
                    ["Malaria/Dengue/Chikungunya", "Vector control + surveillance"],
                    ["HIV", "Prevention, testing, ART continuum"],
                    ["Polio", "Pulse Polio legacy; surveillance"],
                    ["COVID-19", "SARS-CoV-2; vaccine platforms; genomic surveillance"],
                    ["AMR", "Stewardship; hospital infection control"],
                ],
            ),
            h("Nutrition"),
            bullets(
                [
                    "Undernutrition, micronutrient deficiency (anaemia), obesity coexistence.",
                    "POSHAN Abhiyaan; Anaemia Mukt Bharat; ICDS; PM POSHAN.",
                    "BMI categories — screening tool, not full diagnosis.",
                ]
            ),
            h("Health system & schemes"),
            bullets(
                [
                    "Primary health care — first contact comprehensive care.",
                    "Ayushman Bharat: HWCs + PMJAY insurance for eligible secondary/tertiary care.",
                    "Universal Health Coverage goal — access without financial hardship.",
                    "Immunisation: UIP; Mission Indradhanush intensification themes.",
                    "Mental Healthcare Act — rights-based mental health.",
                    "Pharmacovigilance — drug safety monitoring.",
                ]
            ),
            h("Determinants"),
            p("Water, sanitation, air quality, food safety, education, gender, occupational exposure — health begins outside clinics."),
            trick("Antibiotics ≠ antivirals", "Antibiotics target bacteria; misuse fuels AMR; vaccines prevent many viral/bacterial diseases differently."),
            *revise(
                [
                    "Communicable vs NCD vs zoonoses",
                    "NTEP, UIP, vector control",
                    "Ayushman (HWC+PMJAY); UHC",
                    "Nutrition missions; AMR stewardship; One Health",
                ]
            ),
        ],
    ),
    "Energy": note(
        "Energy — Mix, Transition, Efficiency & Security",
        "India's energy mix, renewables, nuclear, efficiency (BEE), grids/storage, green hydrogen, just transition, and energy access schemes.",
        26,
        [
            story(
                "Every switch flip is a supply chain: coal trains, solar parks, gas pipelines, uranium fuel cycles, and a grid that must balance them second by second."
            ),
            h("Energy mix & security"),
            bullets(
                [
                    "Coal still dominant in power; oil import dependence for transport; rising renewables share.",
                    "Energy security = availability + affordability + sustainability.",
                    "Strategic petroleum reserves — oil shock buffer.",
                    "Cross-border power trade & regional grids.",
                ]
            ),
            h("Renewables & transition"),
            table(
                ["Source", "Prelims note"],
                [
                    ["Solar", "NSM legacy; rooftop + parks; module manufacturing push"],
                    ["Wind", "Variable RE; hybrid parks"],
                    ["Hydro", "Storage vs run-of-river; ecology trade-offs"],
                    ["Bioenergy", "Biomass, bagasse, biogas, biofuels"],
                    ["Green hydrogen", "Electrolysis with RE ideally"],
                    ["Storage", "Batteries; pumped hydro"],
                ],
            ),
            h("Conventional & nuclear"),
            bullets(
                [
                    "Thermal: efficiency, pollution controls, flexible operations for RE integration.",
                    "Gas: CNG/LNG; transition fuel debates.",
                    "Nuclear: PHWR fleet; fuel cycle; DAE/NPCIL ecosystem; safety culture.",
                ]
            ),
            h("Efficiency & access"),
            bullets(
                [
                    "BEE star labels; Perform Achieve Trade themes.",
                    "UDAY-era DISCOM reforms; AT&C loss reduction.",
                    "Saubhagya — household electrification push.",
                    "EV mobility — tailpipe gains; grid greening needed for full benefit.",
                ]
            ),
            h("Policy keywords"),
            bullets(
                [
                    "NDCs & net-zero pathway implications for power sector.",
                    "Just transition for coal regions/workers.",
                    "Carbon markets / credits — MRV integrity.",
                    "Energy poverty — lack of adequate affordable access.",
                ]
            ),
            trick("Green vs grey hydrogen", "Green = RE electrolysis. Grey = fossil without CCUS. Colour codes matter in MCQs."),
            *revise(
                [
                    "Mix: coal + RE rise + oil imports",
                    "Solar/wind/storage/green H2",
                    "BEE efficiency; DISCOM & access schemes",
                    "Nuclear basics; just transition; SPR",
                ]
            ),
        ],
    ),
}

CURRENT_AFFAIRS_GAP_NOTES = {
    "Schemes and Governance": note(
        "Schemes & Governance — How to Read Government Programmes",
        "A durable framework to decode flagship schemes: ministry, objective, beneficiary, delivery (DBT/JAM), and governance reforms behind the branding.",
        24,
        [
            story(
                "Schemes change names; problems rhyme. If you learn the grammar of Indian programme design — entitlement, targeting, DBT, convergence — current affairs stops being trivia."
            ),
            h("How to study any scheme (method)"),
            steps(
                [
                    "Name + launching year/ministry (approximate OK if logic clear).",
                    "Problem it solves (income, health, housing, water, skills…).",
                    "Beneficiary definition & targeting (SECC, NFSA, occupational).",
                    "Delivery rail: DBT, Aadhaar, GPS, social audit, app.",
                    "Overlap/convergence with related missions.",
                ]
            ),
            h("Flagship map (illustrative, revise with latest CA)"),
            table(
                ["Domain", "Examples to track"],
                [
                    ["Financial inclusion", "PMJDY, UPI, insurance/pension micros"],
                    ["Farm income/risk", "PM-KISAN, PMFBY, e-NAM"],
                    ["Health", "Ayushman, POSHAN, immunisation intensifications"],
                    ["Education", "NEP implementation missions, scholarships"],
                    ["Housing/wash", "PMAY, JJM, SBM"],
                    ["Livelihoods", "MGNREGA, DAY-NRLM, MUDRA, Stand-Up India"],
                    ["Digital governance", "UMANG, DigiLocker, MyGov, CPGRAMS"],
                    ["Infrastructure", "Gati Shakti, Bharatmala, UDAN"],
                ],
            ),
            h("Governance rails underneath"),
            bullets(
                [
                    "JAM + DBT — reduce leakage, increase dignity of transfer.",
                    "Mission Karmayogi — civil service capacity.",
                    "SVAMITVA — village property records via mapping.",
                    "e-Courts / ABDM — justice & health digitisation.",
                    "Outcome budgeting & dashboards — measure beyond spend.",
                ]
            ),
            trick("Scheme ≠ ministry monopoly", "Many schemes are multi-ministerial; Prelims may ask nodal ministry — verify from reliable CA notes."),
            callout("Prefer conceptual mastery + monthly CA revision over memorising every sub-component.", "info"),
            *revise(
                [
                    "5-step scheme decoding method",
                    "JAM–DBT core rail",
                    "Domain-wise flagship map",
                    "Digital governance tools list",
                ]
            ),
        ],
    ),
    "Awards Sports and Misc GK": note(
        "Awards, Sports & Misc GK — High-Yield Static Current",
        "Civilian & gallantry awards, major national/international prizes, sports trophies, and calendar GK that still appear in Prelims CA sets.",
        22,
        [
            story(
                "Awards GK is patterned: know the top civilian ladder, the gallantry ladder, a few international prizes, and which cup belongs to which sport — then update winners yearly."
            ),
            h("Indian civilian awards"),
            bullets(
                [
                    "Bharat Ratna — highest civilian.",
                    "Padma Vibhushan / Padma Bhushan / Padma Shri — descending order.",
                    "Announced around Republic Day; conferred later — process trivia sometimes asked.",
                ]
            ),
            h("Gallantry awards"),
            table(
                ["Context", "Awards"],
                [
                    ["Wartime", "Param Vir Chakra, Maha Vir Chakra, Vir Chakra"],
                    ["Peacetime", "Ashoka Chakra, Kirti Chakra, Shaurya Chakra"],
                ],
            ),
            h("Sports honours (India)"),
            bullets(
                [
                    "Major Dhyan Chand Khel Ratna — highest sporting honour.",
                    "Arjuna — excellence; Dronacharya — coaches; Dhyan Chand — lifetime.",
                    "National Sports Day — 29 August (Dhyan Chand).",
                ]
            ),
            h("International prizes (static links)"),
            bullets(
                [
                    "Nobel — specified fields incl. Peace.",
                    "Booker — literature; Oscars — cinema; Grammys — music.",
                    "Jnanpith — Indian literature; Magsaysay — Asia public service honour (popular description).",
                ]
            ),
            h("Cups & games"),
            table(
                ["Trophy / event", "Sport / note"],
                [
                    ["FIFA World Cup", "Football"],
                    ["ICC World Cup / WTC", "Cricket"],
                    ["Thomas / Uber Cup", "Badminton (men/women)"],
                    ["Davis Cup", "Tennis"],
                    ["Olympics / Asian Games / Commonwealth", "Multi-sport"],
                ],
            ),
            h("Calendar GK"),
            bullets(
                [
                    "International Yoga Day — 21 June.",
                    "Track host cities of recent Olympics/Asiad in CA months.",
                    "Misc: important days linked to UN themes often rotate in quizzes.",
                ]
            ),
            trick("Khel Ratna renaming", "Highest sports award renamed to honour Major Dhyan Chand — don't use obsolete name in options casually."),
            *revise(
                [
                    "Bharat Ratna > Padma ladder",
                    "PVC wartime; Ashoka Chakra peacetime",
                    "Khel Ratna / Arjuna / Dronacharya",
                    "Thomas-Uber badminton; Davis tennis; Yoga Day 21 June",
                ]
            ),
        ],
    ),
}
