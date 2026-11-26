"""English, computer awareness, and general/banking awareness cards."""

from __future__ import annotations

from data.exams.common.pack import card

S = "_subject_"


def _c(topic, diff, prompt, correct, w1, w2, w3, expl, **kw):
    return card(S, topic, diff, prompt, correct, (w1, w2, w3), expl, **kw)


def english_cards() -> list[dict]:
    q: list[dict] = []
    T = "Grammar Basics"
    q += [
        _c(T, "easy", "A verb agrees with its?", "Subject in number and person", "Object only", "Adjective only", "Preposition",
           "Subject–verb concord."),
        _c(T, "easy", "Article before 'hour'?", "an", "a", "the only always", "no article possible",
           "Silent h → an hour."),
        _c(T, "medium", "Past participle of 'go'?", "gone", "went", "goed", "going",
           "go–went–gone."),
        _c(T, "medium", "'Neither of the boys ___ present.'", "is", "are", "were always", "have",
           "Neither takes singular verb in formal exam English."),
        _c(T, "hard", "Tense of 'If I were you'?", "Subjunctive / unreal past", "Simple future", "Present continuous", "Past perfect obligatory",
           "Hypothetical were."),
        _c(T, "easy", "Adjective modifies a?", "Noun", "Only a verb", "Only a clause always", "Preposition",
           "Definition."),
        _c(T, "hard", "Relative pronoun for people (subject)?", "who", "which only", "what only", "whom as subject always",
           "who vs whom vs which."),
        _c(T, "medium", "Countable noun example?", "book", "water (mass)", "advice (uncountable typically)", "furniture (uncountable typically)",
           "book/books."),
    ]
    T = "Error Spotting & Sentence Improvement"
    q += [
        _c(T, "easy", "Error: 'He go to school.' Correct verb?", "goes", "gone", "going", "goed",
           "Third person singular."),
        _c(T, "medium", "'Prefer tea than coffee' error is?", "than → to", "tea → teas", "prefer → prefers always", "coffee → coffees",
           "prefer…to."),
        _c(T, "medium", "No error sentences exist to trap?", "Over-correction", "Only spelling", "Only tenses", "Only articles",
           "Option 'no error'."),
        _c(T, "hard", "'One of my friend are' errors?", "friend→friends and are→is", "Only are→is", "Only friend→friends", "No error",
           "one of + plural noun + singular verb."),
        _c(T, "easy", "Improvement often targets?", "Idiom, tense, preposition, article", "Only vocabulary difficulty", "Only GK", "Only maths",
           "Standard buckets."),
        _c(T, "hard", "Dangling modifier is a?", "Modifier not clearly attached to the intended noun", "Correct proverb", "Always a spelling error", "Passive voice always",
           "Advanced improvement."),
        _c(T, "medium", "'Despite of' should be?", "Despite / in spite of", "Despite of always correct", "Although of", "Because of despite",
           "despite ≠ despite of."),
        _c(T, "easy", "Subject 'The news' takes?", "singular verb", "plural verb always", "no verb", "dual always",
           "news is singular."),
    ]
    T = "Vocabulary (Synonyms Antonyms)"
    q += [
        _c(T, "easy", "Synonym of 'happy'?", "joyful", "angry", "sad", "weak",
           "Near synonym."),
        _c(T, "easy", "Antonym of 'ancient'?", "modern", "old", "historic", "aged",
           "Opposite."),
        _c(T, "medium", "Synonym of 'brief'?", "concise", "lengthy", "eternal", "slow",
           "Short in duration/words."),
        _c(T, "medium", "Antonym of 'scarce'?", "abundant", "rare", "few", "lean",
           "Opposite of shortage."),
        _c(T, "hard", "Synonym of 'pragmatic'?", "practical", "dreamy", "cruel", "silent",
           "Exam favourite."),
        _c(T, "easy", "Benevolent means?", "kind / charitable", "violent", "poor", "lazy",
           "bene- good."),
        _c(T, "hard", "Antonym of 'ephemeral'?", "permanent / lasting", "brief", "fleeting", "short-lived",
           "ephemeral = short-lived."),
        _c(T, "medium", "Candid means?", "frank", "hidden", "angry", "late",
           "Straightforward."),
    ]
    T = "Idioms & One Word Substitution"
    q += [
        _c(T, "easy", "'A piece of cake' means?", "Very easy", "Dessert only", "Expensive", "Dangerous",
           "Idiom."),
        _c(T, "easy", "One who cannot read or write?", "illiterate", "illegible", "illogical", "illegal",
           "OWS."),
        _c(T, "medium", "'Beat around the bush'?", "Avoid the main point", "Gardening", "Win a fight", "Run fast",
           "Idiom."),
        _c(T, "medium", "A person who speaks many languages?", "polyglot", "bilingual only", "mute", "orator only",
           "OWS."),
        _c(T, "hard", "'Burn the midnight oil'?", "Work late into the night", "Waste fuel", "Sleep early", "Cook oil",
           "Study/work late."),
        _c(T, "easy", "Handwriting that cannot be read?", "illegible", "illiterate", "illegal", "eligible",
           "Common trap pair."),
        _c(T, "hard", "Government by the people?", "democracy", "autocracy", "plutocracy", "oligarchy",
           "OWS civics overlap."),
        _c(T, "medium", "'Once in a blue moon'?", "Very rarely", "Every month", "Daily", "Never defined",
           "Idiom."),
    ]
    T = "Cloze Test & Para Jumbles"
    q += [
        _c(T, "easy", "Cloze tests a?", "Contextual vocabulary and grammar", "Only spelling list", "Only maths", "Only dates",
           "Fit the passage."),
        _c(T, "medium", "First step in para jumbles?", "Find opening independent sentence", "Always pick shortest", "Reverse order", "Ignore connectors",
           "Mandatory pair / opener."),
        _c(T, "medium", "Connectors like 'however' signal?", "Contrast with previous idea", "Example always", "Time always", "Cause always",
           "Cohesion."),
        _c(T, "hard", "Articles/prepositions in cloze depend on?", "Collocation + meaning", "Random", "First letter only", "Length of blank",
           "Collocations."),
        _c(T, "easy", "A para jumble has?", "Shuffled sentences to order", "A pie chart", "A puzzle seating", "A DI table",
           "Definition."),
        _c(T, "hard", "Pronoun in sentence B referring to a name in C means?", "C before B often", "B must open", "Delete B", "C is last always",
           "Reference constraint."),
        _c(T, "medium", "Eliminate cloze options that?", "Break tense consistency of the paragraph", "Are shorter", "Are common words", "Look formal",
           "Tense/register."),
        _c(T, "easy", "Fill in the blank exams also test?", "Prepositions and phrasal verbs", "Only GK", "Only coding", "Only SI",
           "Function words."),
    ]
    T = "Reading Comprehension"
    q += [
        _c(T, "easy", "Main idea question asks?", "Central theme of the passage", "A single example only", "Author's age", "Word count",
           "Global question."),
        _c(T, "easy", "Inference is?", "What follows from the text but is not always stated verbatim", "Always a date in the passage", "Outside world knowledge only", "Opposite of the text",
           "Must be supported."),
        _c(T, "medium", "Tone 'critical' means author is?", "Judging / pointing faults", "Celebrating only", "Neutral list", "Confused always",
           "Tone list."),
        _c(T, "medium", "Detail question: first?", "Locate the relevant line", "Use prior GK", "Skip passage", "Count paragraphs",
           "Line reference."),
        _c(T, "hard", "Except/not questions require?", "Finding the option not supported", "Picking first true", "Author biography", "Title only",
           "Trap: three true one false."),
        _c(T, "easy", "Vocabulary-in-context uses?", "Nearby clues", "Only dictionary first meaning", "Antonym always", "Root only",
           "Contextual meaning."),
        _c(T, "hard", "Banking RC often from?", "Economy, social, science editorials", "Only poems", "Only sports scores", "Only puzzles",
           "Theme familiarity."),
        _c(T, "medium", "Do not pick options that?", "Are too extreme vs passage wording", "Quote the passage", "Are moderate", "Are specific",
           "Extreme words trap."),
    ]
    T = "Voice Narration & Spelling"
    q += [
        _c(T, "easy", "Active: 'Ram wrote a letter.' Passive?", "A letter was written by Ram", "A letter is writing Ram", "Ram was written a letter by", "Letter wrote Ram",
           "Object becomes subject."),
        _c(T, "easy", "Direct to indirect: said + 'I am' typically becomes?", "said that he/she was (sequence of tenses)", "said that I am always unchanged", "asks that", "exclaimed only",
           "Backshift."),
        _c(T, "medium", "Correct spelling?", "accommodate", "acomodate", "accomodate", "acommodate",
           "double c, double m."),
        _c(T, "medium", "Passive of 'They are playing cricket.'?", "Cricket is being played by them", "Cricket is played them", "Cricket was being play", "Cricket has play",
           "Present continuous passive."),
        _c(T, "hard", "Imperative 'Open the door' passive?", "Let the door be opened", "The door opened you", "Door is open by", "Let you opened",
           "Let + be + V3."),
        _c(T, "easy", "Misspelt among: receive, recieve, believe, relieve?", "recieve", "receive", "believe", "relieve",
           "i before e except after c → receive."),
        _c(T, "hard", "Indirect of 'He said, \"Did you go?\"'", "He asked if I/you had gone", "He said that did you go", "He asked that go", "He told did go",
           "Yes–no → if/whether + backshift."),
        _c(T, "medium", "Correct: 'separate' spelling has?", "a in the second syllable (sep-a-rate)", "e in second (seperate)", "sepparate", "seprate",
           "Classic error seperate."),
    ]
    return q


ENGLISH_TOPICS = [
    "Grammar Basics",
    "Error Spotting & Sentence Improvement",
    "Vocabulary (Synonyms Antonyms)",
    "Idioms & One Word Substitution",
    "Cloze Test & Para Jumbles",
    "Reading Comprehension",
    "Voice Narration & Spelling",
]


def computer_cards() -> list[dict]:
    q: list[dict] = []
    T = "Computer Basics & Generations"
    q += [
        _c(T, "easy", "First generation computers used?", "Vacuum tubes", "Transistors", "ICs", "VLSI only",
           "1940s–50s."),
        _c(T, "easy", "Brain of the computer is?", "CPU", "Monitor", "Keyboard", "Printer",
           "Central Processing Unit."),
        _c(T, "medium", "Second generation used?", "Transistors", "Vacuum tubes", "Optical computers", "Quantum bits only",
           "1950s–60s."),
        _c(T, "medium", "1 byte = ?", "8 bits", "16 bits", "4 bits", "2 bits",
           "Standard."),
        _c(T, "hard", "ENIAC is associated with?", "Early electronic general-purpose computing", "First smartphone", "WWW invention alone", "Only AI",
           "1940s machine."),
        _c(T, "easy", "ALU performs?", "Arithmetic and logic", "Only printing", "Only storage", "Only networking",
           "CPU part."),
        _c(T, "hard", "Fourth generation is linked to?", "Microprocessors", "Vacuum tubes", "Abacus", "Steam",
           "1970s onward."),
        _c(T, "medium", "Firmware is typically stored in?", "ROM / flash", "Only RAM as volatile user files", "Paper", "Monitor",
           "Non-volatile control code."),
    ]
    T = "Hardware Software & Memory"
    q += [
        _c(T, "easy", "RAM is?", "Volatile memory", "Permanent like ROM always", "An output device", "A printer",
           "Contents lost on power off."),
        _c(T, "easy", "An example of system software?", "Operating system", "MS Word only", "Chrome only as OS", "Photoshop as kernel",
           "OS manages hardware."),
        _c(T, "medium", "Cache memory is?", "Faster memory close to CPU", "Slowest storage", "A printer buffer only", "Always cloud",
           "Speed hierarchy."),
        _c(T, "medium", "Input device example?", "Scanner", "Speaker", "Monitor", "Printer",
           "Feeds data in."),
        _c(T, "hard", "SSD vs HDD: SSD typically?", "No spinning platters; faster access", "Always cheaper per GB historically", "Uses only vacuum tubes", "Cannot store OS",
           "Flash vs magnetic."),
        _c(T, "easy", "Compiler translates?", "High-level code to machine/object code", "Only English to Hindi", "Images to sound", "RAM to ROM",
           "Language translator."),
        _c(T, "hard", "Virtual memory uses?", "Disk as extension of RAM", "Only registers", "Only cache", "Only ROM",
           "OS memory mgmt."),
        _c(T, "medium", "Application software example?", "Spreadsheet program", "BIOS only", "Device driver only", "CPU",
           "End-user programs."),
    ]
    T = "MS Office Internet & Networking"
    q += [
        _c(T, "easy", "Excel is primarily a?", "Spreadsheet", "DBMS server OS", "Compiler", "Browser kernel",
           "MS Office."),
        _c(T, "easy", "HTTP is used to?", "Transfer web pages", "Send only SMS", "Compile C++", "Format disks",
           "Hypertext Transfer Protocol."),
        _c(T, "medium", "Shortcut Ctrl+C in Windows?", "Copy", "Cut", "Paste", "Undo",
           "Standard."),
        _c(T, "medium", "IP address identifies a?", "Host on a network", "Keyboard key", "Font", "CPU core only",
           "Layer-3 identity."),
        _c(T, "hard", "OSI model has how many layers?", "7", "5", "4", "3",
           "Physical to Application."),
        _c(T, "easy", "LAN covers?", "A local area (office/building)", "The entire Earth only", "Only satellites", "Only one file",
           "Local Area Network."),
        _c(T, "hard", "DNS translates?", "Domain names to IP addresses", "IP to MAC only always", "Files to pixels", "RAM to cache",
           "Domain Name System."),
        _c(T, "medium", "PowerPoint is used for?", "Presentations", "Only payroll accounting as primary", "Only email server", "Only compiling",
           "Slides."),
    ]
    T = "Cyber Security & Shortcuts"
    q += [
        _c(T, "easy", "Phishing aims to?", "Steal credentials via fake communication", "Speed up RAM", "Defragment disk", "Compile code",
           "Social engineering."),
        _c(T, "easy", "A strong password should be?", "Long and mixed characters, not reused", "Your name only", "123456", "Blank",
           "Hygiene."),
        _c(T, "medium", "Malware includes?", "Virus, worm, trojan, ransomware", "Only Excel files", "Only HTTP", "Only printers",
           "Malicious software."),
        _c(T, "medium", "Ctrl+Z is?", "Undo", "Redo always", "Save", "Print",
           "Shortcut."),
        _c(T, "hard", "Two-factor authentication adds?", "A second independent proof of identity", "A second monitor", "Two CPUs", "Two passwords that are the same word twice only",
           "Something you know + have/are."),
        _c(T, "easy", "Firewall is used to?", "Filter network traffic", "Cool the CPU only", "Print pages", "Scan only paper",
           "Network security."),
        _c(T, "hard", "HTTPS indicates?", "TLS-protected HTTP", "Faster always than HTTP by definition of speed only", "No cookies ever", "Offline mode",
           "Encryption in transit."),
        _c(T, "medium", "Ctrl+S typically?", "Save", "Close without save", "Select all", "Search files in BIOS",
           "Office/Windows."),
    ]
    return q


COMPUTER_TOPICS = [
    "Computer Basics & Generations",
    "Hardware Software & Memory",
    "MS Office Internet & Networking",
    "Cyber Security & Shortcuts",
]


def ga_static_cards() -> list[dict]:
    q: list[dict] = []
    T = "Indian History"
    q += [
        _c(T, "easy", "First war of independence commonly dated?", "1857", "1947", "1919", "1930",
           "Revolt of 1857."),
        _c(T, "easy", "Mahatma Gandhi led Salt March in?", "1930", "1920", "1942", "1915",
           "Dandi."),
        _c(T, "medium", "Quit India Movement year?", "1942", "1940", "1935", "1946",
           "August 1942."),
        _c(T, "medium", "Harappa civilisation is also called?", "Indus Valley Civilisation", "Vedic only", "Mauryan", "Mughal",
           "Bronze Age urban culture."),
        _c(T, "hard", "Who wrote Arthashastra (traditional attribution)?", "Kautilya / Chanakya", "Kalidasa", "Banabhatta", "Tulsidas",
           "Statecraft text."),
        _c(T, "easy", "Ashoka belonged to?", "Maurya dynasty", "Gupta", "Mughal", "Chola",
           "3rd century BCE."),
        _c(T, "hard", "Cabinet Mission came to India in?", "1946", "1942", "1935", "1947 Jan only as Cabinet",
           "Towards transfer of power."),
        _c(T, "medium", "Jallianwala Bagh year?", "1919", "1920", "1918", "1930",
           "Amritsar."),
    ]
    T = "Geography"
    q += [
        _c(T, "easy", "Tropic of Cancer passes through India?", "Yes, through several states", "No", "Only through Sri Lanka", "Only through Nepal",
           "23.5°N."),
        _c(T, "easy", "Longest river in India (length in country commonly cited)?", "Ganga (among the major peninsular vs Himalayan set — Ganga is the classic answer)", "Narmada only", "Kaveri only", "Luni only",
           "Ganga system is the standard school-book answer."),
        _c(T, "medium", "Western Ghats lie parallel to?", "West coast of India", "Only Ganga", "Himalaya only", "Thar only",
           "Sahyadri."),
        _c(T, "medium", "Thar desert is mainly in?", "Rajasthan", "Assam", "Kerala", "Sikkim",
           "NW India."),
        _c(T, "hard", "Standard time of India is?", "82.5°E (Allahabad/Mirzapur meridian)", "Greenwich", "90°E", "Delhi longitude exactly",
           "IST = UTC+5:30."),
        _c(T, "easy", "Highest peak in India (within Indian territory commonly taught)?", "Kangchenjunga (India–Nepal; highest in India)", "Mount Everest is in Nepal/China", "K2 is in PoK region — often distinguished", "Nanda Devi only always highest",
           "School exams: Kanchenjunga as highest in India."),
        _c(T, "hard", "El Niño is associated with?", "Warming of eastern Pacific affecting monsoon", "Only Himalayan snow", "Only ozone hole", "Only tides daily",
           "Climate."),
        _c(T, "medium", "Black soil is good for?", "Cotton", "Tea only", "Apple only", "Saffron only",
           "Regur of Deccan."),
    ]
    T = "Indian Polity & Constitution"
    q += [
        _c(T, "easy", "Constitution of India came into force on?", "26 January 1950", "15 August 1947", "26 November 1949 only as enforcement", "2 October 1947",
           "Republic Day; adopted 26 Nov 1949."),
        _c(T, "easy", "Fundamental Rights are in?", "Part III", "Part IV", "Part IV-A only", "Schedule 7 only",
           "Enforceable rights."),
        _c(T, "medium", "DPSP are in?", "Part IV", "Part III", "Part II", "Part V only",
           "Directive Principles."),
        _c(T, "medium", "President of India is elected by?", "Electoral College of elected MPs and MLAs", "Directly by citizens", "Supreme Court only", "Lok Sabha speaker only",
           "Arts 54–55."),
        _c(T, "hard", "Article 32 relates to?", "Right to constitutional remedies", "President's election", "Finance Commission", "Official language only",
           "Heart and soul — Ambedkar."),
        _c(T, "easy", "Lok Sabha is the?", "House of the People", "Council of States", "Supreme Court", "NITI Aayog",
           "Lower house."),
        _c(T, "hard", "Finance Commission is provided under?", "Article 280", "Article 324", "Article 148", "Article 76",
           "Tax devolution."),
        _c(T, "medium", "Panchayati Raj constitutionalised by?", "73rd Amendment", "42nd", "44th", "1st",
           "1992."),
    ]
    T = "Economy & Static GK"
    q += [
        _c(T, "easy", "RBI is the?", "Central bank of India", "Finance Ministry", "SEBI", "NABARD only",
           "Monetary authority."),
        _c(T, "easy", "Currency of India?", "Indian Rupee", "Dollar", "Yen", "Euro",
           "INR."),
        _c(T, "medium", "GST in India is a?", "Destination-based indirect tax", "Direct tax on income only", "Stamp duty only", "Customs only",
           "2017 framework."),
        _c(T, "medium", "NITI Aayog replaced?", "Planning Commission", "RBI", "CSO", "SEBI",
           "2015."),
        _c(T, "hard", "Repo rate is the rate at which?", "RBI lends to banks against securities", "Banks lend to farmers only", "Govt pays pension", "IMF lends to RBI only",
           "Liquidity corridor."),
        _c(T, "easy", "National animal of India?", "Tiger", "Lion only as national animal", "Peacock (bird)", "Elephant (heritage)",
           "Panthera tigris."),
        _c(T, "hard", "Fiscal deficit is?", "Total expenditure minus total receipts except borrowings", "Only revenue deficit", "Primary surplus", "Trade surplus",
           "Budget identity."),
        _c(T, "medium", "Headquarters of ISRO?", "Bengaluru", "Mumbai", "Delhi", "Hyderabad only as ISRO HQ",
           "Space org."),
    ]
    T = "General Science"
    q += [
        _c(T, "easy", "Photosynthesis occurs mainly in?", "Chloroplasts of green plants", "Mitochondria of animals only", "Bones", "Xylem only",
           "Light + CO2 + water → glucose + O2."),
        _c(T, "easy", "SI unit of force?", "Newton", "Joule", "Watt", "Pascal",
           "N = kg·m/s²."),
        _c(T, "medium", "pH of pure water at 25°C is?", "7", "0", "14", "1",
           "Neutral."),
        _c(T, "medium", "Vitamin C deficiency causes?", "Scurvy", "Rickets", "Beriberi", "Night blindness",
           "Ascorbic acid."),
        _c(T, "hard", "Newton's third law?", "Action–reaction equal and opposite", "F=ma only", "Inertia only", "Gravity only",
           "Pairs."),
        _c(T, "easy", "Largest organ of human body (commonly)?", "Skin", "Liver as largest internal", "Heart", "Brain",
           "Integument."),
        _c(T, "hard", "Sound cannot travel through?", "Vacuum", "Steel", "Water", "Air",
           "Needs a medium."),
        _c(T, "medium", "Atomic number is?", "Number of protons", "Neutrons only", "Nucleons always equal electrons in ions", "Mass number",
           "Z."),
    ]
    T = "Current Affairs & Schemes Awareness"
    q += [
        _c(T, "easy", "Best source for scheme facts in exams?", "Official PIB / ministry / Budget documents", "Random forwards", "Unverified social media only", "Guesswork",
           "Primary sources."),
        _c(T, "medium", "DBT means?", "Direct Benefit Transfer", "Digital Bank Tax", "Deferred Budget Transfer", "District Board Tariff",
           "Subsidy to accounts."),
        _c(T, "medium", "PM-KISAN is related to?", "Income support to farmers", "Only urban housing", "Only defence pensions", "Only startups",
           "Agriculture scheme family."),
        _c(T, "easy", "Union Budget is presented in?", "Parliament", "Supreme Court", "RBI board only", "NITI only",
           "AFS."),
        _c(T, "hard", "When a scheme MCQ names a ministry, verify?", "Nodal ministry on official site", "Any similar name", "State vs Centre mix-up is impossible", "Year is never asked",
           "Ministry + year + beneficiary traps."),
        _c(T, "easy", "G20 is a?", "Group of major economies' forum", "Military alliance like NATO copy", "UN principal organ", "Indian state body",
           "International."),
        _c(T, "hard", "Index like CPI is used for?", "Inflation measurement", "Only stock prices", "Only rainfall", "Only literacy",
           "Price indices."),
        _c(T, "medium", "Link CA to static?", "Map news to polity/economy/geo notes", "Memorise isolated headlines only", "Ignore maps", "Skip Budget",
           "Retention strategy."),
    ]
    return q


GA_TOPICS = [
    "Indian History",
    "Geography",
    "Indian Polity & Constitution",
    "Economy & Static GK",
    "General Science",
    "Current Affairs & Schemes Awareness",
]


def banking_cards() -> list[dict]:
    q: list[dict] = []
    T = "Banking Awareness"
    q += [
        _c(T, "easy", "RBI was established in?", "1935", "1947", "1950", "1991",
           "Reserve Bank of India Act 1934; started 1935."),
        _c(T, "easy", "KYC means?", "Know Your Customer", "Keep Your Cash", "Kisan Yojana Credit", "Key Yield Coupon",
           "AML/KYC norms."),
        _c(T, "medium", "CRR is?", "Cash Reserve Ratio (cash with RBI)", "Statutory liquidity in gold only", "Repo corridor width", "A type of NPA",
           "Unremunerated reserves historically as per policy."),
        _c(T, "medium", "SLR requires banks to hold?", "Specified liquid assets (G-secs etc.)", "Only foreign currency", "Only cash in ATM", "Only equity",
           "Statutory Liquidity Ratio."),
        _c(T, "hard", "NPA is an asset where interest/instalment is overdue for?", "90 days (standard commercial bank norm)", "1 day", "5 years always", "Never defined",
           "IRAC norms."),
        _c(T, "easy", "Cheque is a?", "Negotiable instrument", "Currency note", "Share certificate always", "Will",
           "NI Act."),
        _c(T, "hard", "Monetary Policy Committee decides?", "Policy repo rate (inflation targeting framework)", "Income tax slabs", "SEBI listing", "WHO guidelines",
           "RBI Act amended framework."),
        _c(T, "medium", "NABARD is associated with?", "Agriculture and rural development refinance/development", "Only stock markets", "Only defence", "Only insurance IRDAI as primary",
           "Apex rural credit."),
    ]
    T = "Financial Markets & Economy"
    q += [
        _c(T, "easy", "SEBI regulates?", "Securities market", "Banking licences as primary", "Insurance as IRDAI's twin only wait — SEBI is capital market", "Telecom TRAI",
           "Capital markets regulator."),
        _c(T, "easy", "Sensex is an index of?", "BSE", "NSE only", "RBI", "SEBI employees",
           "Bombay Stock Exchange."),
        _c(T, "medium", "Nifty 50 is associated with?", "NSE", "BSE Sensex", "MCX only", "RBI",
           "National Stock Exchange."),
        _c(T, "medium", "Inflation targeting in India is around?", "4% CPI with band (as per current MPC mandate framework)", "0% always", "40%", "GDP growth target only",
           "Flexible inflation targeting."),
        _c(T, "hard", "Primary market is where?", "New securities are issued", "Only second-hand trading", "Only currency counting", "Only NPAs sold to farmers",
           "IPO/FPO."),
        _c(T, "easy", "GDP measures?", "Value of final goods and services produced", "Only gold reserves", "Only population", "Only fiscal deficit",
           "National income."),
        _c(T, "hard", "Base rate / MCLR / external benchmark are related to?", "Bank lending rate regimes", "Only income tax", "Only customs", "Only stamp duty",
           "Interest rate transmission."),
        _c(T, "medium", "IRDAI regulates?", "Insurance sector", "Banks as primary", "Mutual funds as SEBI-only wait IRDAI is insurance", "Pensions only PFRDA",
           "Insurance."),
    ]
    T = "Payments Digital Banking & Inclusion"
    q += [
        _c(T, "easy", "UPI is a product of ecosystem led by?", "NPCI", "SEBI", "IRDAI", "TRAI",
           "Unified Payments Interface."),
        _c(T, "easy", "ATM stands for?", "Automated Teller Machine", "Any Time Money (colloquial not expansion)", "Account Transfer Mandate", "Automatic Tax Module",
           "Cash dispenser."),
        _c(T, "medium", "NEFT is?", "National Electronic Funds Transfer", "A stock index", "A type of NPA", "A KYC form only",
           "Retail credit transfers."),
        _c(T, "medium", "RTGS is typically for?", "Large value real-time gross settlement", "Only cash deposits under ₹100", "Only cheques of ₹1", "Only forex tourism",
           "High value."),
        _c(T, "hard", "PMJDY is associated with?", "Financial inclusion (Jan Dhan accounts)", "Only defence medals", "Only space", "Only highways",
           "Jan Dhan Yojana."),
        _c(T, "easy", "Debit card spends?", "Customer's own account funds", "Always a loan like credit card", "Only forex", "Only FD interest",
           "Linked to account."),
        _c(T, "hard", "AePS uses?", "Aadhaar-enabled payment system at micro-ATMs / BCs", "Only SWIFT", "Only cheques", "Only demand drafts",
           "Inclusion rails."),
        _c(T, "medium", "IMPS is known for?", "Immediate payment service (24×7)", "Only next-day clearing", "Only weekly settlement", "Only cash",
           "Instant."),
    ]
    return q


BANKING_TOPICS = [
    "Banking Awareness",
    "Financial Markets & Economy",
    "Payments Digital Banking & Inclusion",
]
