"""Shared chapter notes for aptitude / GA / computer / banking topics."""

from __future__ import annotations

from data.exams.common.notes_builder import notes_from_specs


def _n(summary, why, sections, **kw):
    return dict(summary=summary, why=why, sections=sections, **kw)


def aptitude_notes() -> dict[str, dict]:
    specs: dict[str, dict] = {}
    specs["Analogies & Classification"] = _n(
        "Relationship types, odd-one-out, and number/letter classification.",
        "Banking and SSC papers open Reasoning with analogies because they test pattern spotting in 20 seconds.",
        [
            ("Analogy types", [
                "Function (knife–cut), worker–workplace, tool–object, cause–effect, degree (hot–warm).",
                "Number analogies: squares, cubes, primes, ×n±k.",
                "Write the relation in one line before looking at options.",
            ]),
            ("Classification / odd one out", [
                "Category (flower vs vegetable), property (prime vs composite), structure (vowel count).",
                "Never pick 'largest' unless the property is magnitude.",
            ]),
        ],
        tricks=[("Verbalise the link", "Say 'A is used to B' or 'A is a type of B' — if it fails, try another relation.")],
        warnings=["Two options may share a weak link; prefer the most specific relation."],
        minutes=14,
        checklist=["Five analogy types", "Prime/cube classification", "Avoid size-only traps"],
    )
    specs["Coding-Decoding"] = _n(
        "Letter shift, reverse alphabet, position sums, and mixed coding.",
        "Almost every Clerk/CHSL/NTPC paper has a coding set. The rule is consistent — find it once, apply to all.",
        [
            ("Letter operations", [
                "+n / −n on each letter; reverse order; opposite letters (A↔Z, sum 27).",
                "Position values A=1…Z=26; sometimes reverse positions A=26.",
            ]),
            ("Mixed coding (sentences)", [
                "Compare two sentences; words in common share codes.",
                "Left-over word maps to left-over code.",
            ]),
        ],
        formulas=[["Opposite letter", "Position + opposite = 27"], ["Shift", "New = (old − 1 ± n) mod 26 + 1"]],
        minutes=15,
        checklist=["Shift", "Opposite", "Mixed coding pairs"],
    )
    specs["Series (Number & Alphabet)"] = _n(
        "Arithmetic/geometric differences, squares/cubes, mixed letter-number series.",
        "Series rewards writing first and second differences instead of staring at the line.",
        [
            ("Number series", [
                "+n increasing, ×n±k, squares/cubes, prime, alternate two series.",
                "Wrong-number series: one term breaks the rule — find which.",
            ]),
            ("Alphabet series", [
                "Gaps in positions; reverse alphabet; skip letters.",
            ]),
        ],
        method=["Write terms", "First differences", "If not constant, second differences or ×n±k", "Match options"],
        minutes=14,
        checklist=["Δ and Δ²", "×n+n pattern", "Wrong-number hunt"],
    )
    specs["Blood Relations"] = _n(
        "Generation trees, coded relations, and point-to puzzles.",
        "One messy paragraph can cost three marks. A 10-second sketch of generations is cheaper than rereading.",
        [
            ("Core map", [
                "Mother's brother = maternal uncle; father's sister = paternal aunt.",
                "'Only son of my father' = speaker if male, else brother.",
                "In-laws: child's spouse's sibling is not automatically 'son/daughter'.",
            ]),
            ("Coded relations", [
                "A + B means A is father of B (as per question legend) — decode legend first.",
            ]),
        ],
        tricks=[("Mark gender", "Use Δ male / ○ female; never assume gender from a name.")],
        minutes=14,
        checklist=["Tree sketch", "Only-son trap", "In-law labels"],
    )
    specs["Direction Sense"] = _n(
        "Turns, displacement vs path, shadows, and coded directions.",
        "'How far' is displacement; 'how much did he walk' is path length. Mixing them is the #1 error.",
        [
            ("Turns", [
                "Facing north: clockwise 90° → east; anticlockwise 90° → west.",
                "Around a square: net of vectors.",
            ]),
            ("Shadows", [
                "Sunrise: sun east, shadow west; noon: shortest shadow north/south by latitude.",
            ]),
        ],
        formulas=[["Displacement 2-leg right angle", "√(a²+b²)"], ["36 km/h", "10 m/s (also TSD)"]],
        minutes=13,
        checklist=["Left-right by facing", "Displacement vs path", "NE opposite SW"],
    )
    specs["Syllogism & Venn Diagrams"] = _n(
        "Universal/particular propositions, possibility, and Venn tests.",
        "Banking still loves two-statement syllogisms. Draw minimum and possibility diagrams.",
        [
            ("Standard forms", [
                "All A are B; Some A are B; No A is B; Some A are not B.",
                "'Only A are B' ≡ All B are A.",
            ]),
            ("Follows vs possibility", [
                "Definite conclusion must hold in all valid diagrams.",
                "Possibility holds if at least one diagram allows it.",
            ]),
        ],
        warnings=["Some B are C after All A are B does not force Some A are C."],
        minutes=16,
        checklist=["Four proposition types", "Only ≡ conversion", "Possibility vs definite"],
    )
    specs["Seating & Puzzles"] = _n(
        "Linear, circular, square, floor, and scheduling puzzles.",
        "PO-level papers stack 5 constraints. Place definite clues first; keep a possibility pencil.",
        [
            ("Linear", [
                "Facing north: their left is your left if you imagine standing as them facing north.",
                "Immediate neighbour = adjacent.",
            ]),
            ("Circular", [
                "Facing centre vs facing out reverses left-right.",
                "Opposite in even n is n/2 seats away.",
            ]),
        ],
        method=["Underline definite names", "Place them", "Attach neighbours", "Use negatives last", "Eliminate options"],
        minutes=16,
        checklist=["Facing convention", "Definite-first", "Forbidden pairs"],
    )
    specs["Inequalities"] = _n(
        "Coded inequalities, transitivity, and either-or conclusions.",
        "Clerk papers: 3–5 inequality items. Combine into one chain, then test each conclusion.",
        [
            ("Chaining", [
                "A > B ≥ C = D ⇒ A > D; B > D is not definite.",
                "If variables sit on different branches, relation may not exist.",
            ]),
            ("Either-or", [
                "When two conclusions are complementary (e.g. A>B vs A<B) and neither is definite.",
            ]),
        ],
        formulas=[["> chain", "If A>B and B>C then A>C"], [">= both ways", "A≥B and B≥A ⇒ A=B"]],
        minutes=13,
        checklist=["Draw one chain", "Not definite vs false", "Either-or pair"],
    )
    specs["Ranking Ordering & Alphabet Test"] = _n(
        "Ranks from top/bottom, dictionary order, and letter positions.",
        "Formula n = left + right − 1 saves 30 seconds in GD/CHSL/Clerk.",
        [
            ("Ranks", [
                "Rank from bottom = n + 1 − rank from top.",
                "People joining/leaving: recompute n.",
            ]),
            ("Alphabet", [
                "Positions 1–26; opposite sum 27; vowels A E I O U.",
            ]),
        ],
        formulas=[["Class strength", "n = L + R − 1"]],
        minutes=12,
        checklist=["n = L+R−1", "Opposite letters", "Dictionary compare"],
    )
    specs["Input-Output & Data Sufficiency"] = _n(
        "Machine arrangements and whether given statements suffice.",
        "PO papers love input-output (5 Q from one machine) and DS (don't over-solve).",
        [
            ("Input-output", [
                "Identify: sorting words alphabetically, numbers ascending, swapping ends, shifting.",
                "Apply the same rule to each step; last step is fully arranged.",
            ]),
            ("Data sufficiency", [
                "Ask: can I answer uniquely? Not 'what is the value' if options are I/II/both.",
                "Standard options: I only / II only / either / both / neither.",
            ]),
        ],
        warnings=["Do not use outside facts in DS (e.g. 'I know the capital is Delhi')."],
        minutes=14,
        checklist=["Find machine rule", "DS option pattern", "No extra data"],
    )
    specs["Non-Verbal Reasoning"] = _n(
        "Series of figures, mirrors, water images, paper folding, dice, embedded figures.",
        "GD and CHSL still score heavily here. Count rotations in 45°/90° steps.",
        [
            ("Transformations", [
                "Rotate, flip, add/remove elements, shade alternate.",
                "Mirror: left-right; water: up-down.",
            ]),
            ("Dice & counting", [
                "Two views: faces adjacent cannot be opposite if they appear together.",
                "Count triangles by size systematically.",
            ]),
        ],
        minutes=14,
        checklist=["Rotate vs flip", "Unfold punches", "Opposite faces"],
    )
    specs["Statement Conclusion & Assumptions"] = _n(
        "Conclusions, implicit assumptions, courses of action, cause-effect.",
        "Banking critical reasoning is light compared with CAT, but assumptions still trap if you import world knowledge.",
        [
            ("Must follow", [
                "Conclusion is true whenever the statement is true.",
                "Assumption is a missing premise the speaker needs.",
            ]),
            ("Actions", [
                "Practical, legal, relevant; avoid extremes unless warranted.",
            ]),
        ],
        minutes=13,
        checklist=["Must-be-true", "Implicit premise", "Practical action"],
    )
    # Quant
    specs["Number System & Simplification"] = _n(
        "Divisibility, HCF/LCM, remainders, BODMAS, surds, unit digits.",
        "Every aptitude paper starts here. If BODMAS and LCM are automatic, DI gets more time.",
        [
            ("Divisibility", [
                "2 even; 3 digit-sum; 4 last two digits; 8 last three; 9 digit-sum; 11 alternating sum.",
                "0 even; 1 not prime.",
            ]),
            ("HCF LCM", [
                "HCF×LCM = product (two numbers).",
                "LCM of coprimes is product.",
            ]),
        ],
        formulas=[["Division", "a = bq + r, 0≤r<b"], ["HCF-LCM", "HCF(a,b)×LCM(a,b)=ab"]],
        method=["Brackets", "Orders", "÷×", "+−"],
        minutes=16,
        checklist=["Rules 2–11", "HCF×LCM", "BODMAS"],
    )
    specs["Percentage Ratio Average"] = _n(
        "Successive %, ratios, mixtures of averages.",
        "These three are one family. Translate % ↔ fraction instantly (25%=1/4).",
        [
            ("Percentage", [
                "x% of y = xy/100; successive: multiply factors (1±r/100).",
                "+20% then −20% = net −4%.",
            ]),
            ("Average", [
                "Weighted average; combined average when groups merge.",
            ]),
        ],
        formulas=[["Successive two equal r", "Net = r + r + r²/100 (signs included)"], ["Equal distance avg speed", "2ab/(a+b)"]],
        minutes=15,
        checklist=["Fraction table", "Successive %", "Weighted mean"],
    )
    specs["Profit Loss & Discount"] = _n(
        "CP, SP, MP, successive discount, false weight.",
        "Discount is on MP, profit% is usually on CP unless stated on SP.",
        [
            ("Basics", [
                "Profit% = (SP−CP)/CP ×100; Loss similarly.",
                "SP = CP × (100±p)/100.",
            ]),
            ("Traps", [
                "Successive 10%+10% ≠ 20% (it's 19%).",
                "False weight: gain = cheat / true weight.",
            ]),
        ],
        formulas=[["Two discounts x,y", "Net = x+y−xy/100"]],
        minutes=14,
        checklist=["Base CP vs MP", "Successive discount", "False weight"],
    )
    specs["SI CI & Partnership"] = _n(
        "Simple vs compound interest and profit sharing.",
        "CI−SI for 2 years is P(R/100)² — a PO favourite shortcut.",
        [
            ("SI vs CI", [
                "SI = PTR/100; Amount CI = P(1+R/100)^n.",
                "Partnership: share ∝ capital × time.",
            ]),
        ],
        formulas=[["SI", "PTR/100"], ["CI 2-yr extra vs SI", "P(R/100)²"]],
        minutes=15,
        checklist=["SI formula", "CI amount", "Capital×time"],
    )
    specs["Time Work & Pipes"] = _n(
        "Work rates, man-days, pipes and cisterns.",
        "Write rates as fractions of work per day. Leaks are negative work.",
        [
            ("Work", [
                "If A does in a days, rate 1/a. Together add rates.",
                "Efficiency double ⇒ time half.",
            ]),
            ("Pipes", [
                "Fill +, empty −. Net 1/T = 1/t_fill − 1/t_empty.",
            ]),
        ],
        formulas=[["Together", "1/T=1/A+1/B"]],
        minutes=14,
        checklist=["Rate 1/time", "Negative leak", "Leave after k days"],
    )
    specs["Time Speed Distance"] = _n(
        "Unit conversions, relative speed, trains, boats.",
        "Convert km/h to m/s with ×5/18 before train-length questions.",
        [
            ("Basics", [
                "v=d/t; average speed ≠ arithmetic mean unless times equal.",
                "Same direction relative = difference; opposite = sum.",
            ]),
            ("Trains & boats", [
                "Pole: time = length/speed; platform: (train+platform)/speed.",
                "Upstream = boat−current; downstream = boat+current.",
            ]),
        ],
        formulas=[["km/h → m/s", "×5/18"], ["Harmonic (equal d)", "2ab/(a+b)"]],
        minutes=16,
        checklist=["5/18", "Relative speed", "Up/down stream"],
    )
    specs["Algebra"] = _n(
        "Identities, linear equations, and basic quadratics.",
        "CHSL/CGL still ask (a+b)² expansions and simple linear systems.",
        [
            ("Identities", [
                "(a±b)², a²−b², (a+b+c)² as needed.",
                "x²+y²=(x+y)²−2xy.",
            ]),
        ],
        formulas=[["(a+b)²", "a²+2ab+b²"], ["Sum of roots", "−b/a"]],
        minutes=13,
        checklist=["Three identities", "Linear solve", "x²+y² trick"],
    )
    specs["Geometry & Mensuration"] = _n(
        "Triangles, circles, 2D/3D mensuration used in SSC/railways.",
        "Memorise π=22/7 for r=7 families (circumference 44, area 154).",
        [
            ("2D", [
                "Triangle 180°; Pythagoras; rectangle/square/circle/parallelogram areas.",
            ]),
            ("3D", [
                "Cube a³, cuboid lbh, cylinder πr²h, CSA 2πrh, cone (1/3)πr²h, sphere (4/3)πr³.",
            ]),
        ],
        formulas=[["Circle area", "πr²"], ["Cylinder CSA", "2πrh"]],
        minutes=16,
        checklist=["πr=7 family", "Pythagoras", "CSA vs TSA"],
    )
    specs["Data Interpretation"] = _n(
        "Tables, bar/line/pie, and two-chart comparisons.",
        "Read units, years, and legends before calculating. Half the errors are misreads.",
        [
            ("Charts", [
                "Pie: 360°=100%=total. Sector value = % × total.",
                "Two pies need each year's total to compare rupees not just angles.",
            ]),
        ],
        method=["Read title/units", "Compute needed cell", "Estimate vs options", "Re-check legend"],
        minutes=14,
        checklist=["Units", "% vs absolute", "Legend/year"],
    )
    specs["Mixture Alligation & Number Series"] = _n(
        "Alligation cross, replacement mixtures, and missing/wrong series.",
        "Alligation ratio is inverse of deviations from the mean price/concentration.",
        [
            ("Mixture", [
                "Rule of alligation; replacement: remaining = original × ((V−x)/V)^n.",
            ]),
            ("Series", [
                "Missing vs wrong-number: different question types.",
            ]),
        ],
        formulas=[["Replacement once", "Left = V−x of original component if replaced by other"]],
        minutes=14,
        checklist=["Alligation cross", "Replacement", "Wrong number"],
    )
    specs["Quadratic Equations"] = _n(
        "Factoring, Vieta, nature of roots, and IBPS compare-x-y sets.",
        "Clerk/PO: two quadratics, compare roots. Factor quickly; watch signs.",
        [
            ("Vieta", [
                "Sum −b/a, product c/a.",
                "D=b²−4ac: >0 two distinct real; =0 equal; <0 not real (in school syllabus).",
            ]),
            ("Compare pattern", [
                "Find both roots, then relationship between x and y (>, <, =, relation can't be determined).",
            ]),
        ],
        minutes=14,
        checklist=["Factor pairs", "D sign", "Compare sets"],
    )
    # English
    specs["Grammar Basics"] = _n(
        "Concord, articles, tenses, adjectives/adverbs, relative pronouns.",
        "Error spotting is applied grammar. Drill the 15 high-frequency rules, not entire Wren & Martin.",
        [
            ("High-yield rules", [
                "Neither/either/each + singular verb in exam key.",
                "News, mathematics, physics → singular.",
                "an hour, an MBA, a university (sound, not letter).",
            ]),
        ],
        minutes=14,
        checklist=["Concord", "Articles by sound", "Irregular verbs"],
    )
    specs["Error Spotting & Sentence Improvement"] = _n(
        "Tense, preposition, idiom, and 'no error' discipline.",
        "Read the whole sentence; many errors live in the last part.",
        [
            ("Frequent errors", [
                "prefer to (not than); discuss (no about); despite (no of).",
                "one of the + plural noun + singular verb.",
            ]),
        ],
        minutes=13,
        checklist=["Preposition list", "one of", "despite vs in spite of"],
    )
    specs["Vocabulary (Synonyms Antonyms)"] = _n(
        "High-frequency exam words and elimination by tone.",
        "Don't memorise 5000 words. 400 exam words + roots (bene, mal, scrib) cover most papers.",
        [
            ("Strategy", [
                "Positive/negative tone elimination.",
                "Watch near-synonyms: scarce vs rare vs sparse.",
            ]),
        ],
        minutes=12,
        checklist=["Tone filter", "Root families", "Classic antonym pairs"],
    )
    specs["Idioms & One Word Substitution"] = _n(
        "Common idioms and compact OWS lists used in SSC/banking.",
        "Idioms are rarely literal. OWS loves government/medical/literary types.",
        [
            ("Examples", [
                "piece of cake, beat around the bush, once in a blue moon, burn midnight oil.",
                "illiterate vs illegible; polyglot; democracy/autocracy.",
            ]),
        ],
        minutes=12,
        checklist=["20 idioms", "illiterate/illegible", "forms of government"],
    )
    specs["Cloze Test & Para Jumbles"] = _n(
        "Collocations, connectors, and opening-sentence logic.",
        "Cloze is grammar in a story. Para jumbles are detective work with pronouns and connectors.",
        [
            ("Cloze", [
                "Keep tense and article consistent with the paragraph.",
            ]),
            ("Jumbles", [
                "Find independent opener (no pronoun/connector).",
                "Mandatory pairs (noun then pronoun).",
            ]),
        ],
        minutes=13,
        checklist=["Opener", "Pronoun links", "however/therefore"],
    )
    specs["Reading Comprehension"] = _n(
        "Main idea, inference, tone, except questions, vocab-in-context.",
        "Read the question stem first on short banking RCs; on long ones, a 20-second map of paragraphs helps.",
        [
            ("Question types", [
                "Global (main idea), local (detail), inference, tone, vocab.",
                "EXCEPT: three true, one unsupported.",
            ]),
        ],
        warnings=["Extreme options (always/never) are often wrong unless the passage is extreme."],
        minutes=14,
        checklist=["Main idea in one line", "Line-reference details", "Tone word list"],
    )
    specs["Voice Narration & Spelling"] = _n(
        "Active/passive, direct/indirect, and high-frequency spellings.",
        "SSC still asks narration in volume. Learn tense backshift and pronoun change as a table.",
        [
            ("Voice", [
                "Object → subject; be + V3; by-agent optional.",
                "Continuous: being; perfect: been.",
            ]),
            ("Narration", [
                "said to → told; questions → asked if/whether/wh-; yes-no if.",
            ]),
        ],
        minutes=14,
        checklist=["Passive continuous", "Backshift", "accommodate/receive/separate"],
    )
    specs["Computer Basics & Generations"] = _n(
        "Five generations, CPU parts, bits/bytes, historic machines.",
        "Banking computer awareness is factual. Generations + memory hierarchy cover half the paper.",
        [
            ("Generations", [
                "I vacuum tubes, II transistors, III ICs, IV microprocessors, V AI/ULSI (as taught).",
            ]),
            ("CPU", [
                "ALU, CU, registers; 1 byte = 8 bits.",
            ]),
        ],
        minutes=12,
        checklist=["Gen I–IV devices", "ALU vs CU", "byte"],
    )
    specs["Hardware Software & Memory"] = _n(
        "Input/output, RAM/ROM/cache/virtual memory, system vs application software.",
        "Distinguish volatile RAM from ROM/firmware. Compiler vs interpreter is a favourite.",
        [
            ("Memory hierarchy", [
                "Registers → cache → RAM → SSD/HDD.",
                "Virtual memory uses disk.",
            ]),
        ],
        minutes=13,
        checklist=["Volatile vs non-volatile", "OS vs app", "compiler"],
    )
    specs["MS Office Internet & Networking"] = _n(
        "Office apps, shortcuts, IP/DNS/HTTP, LAN/WAN, OSI 7 layers.",
        "Clerk computer section mixes Excel facts with internet acronyms.",
        [
            ("Office", [
                "Word documents, Excel sheets, PowerPoint slides; Ctrl+C/V/X/Z/S.",
            ]),
            ("Net", [
                "HTTP pages, HTTPS+TLS, DNS names→IP, LAN local, WAN wide, OSI 7.",
            ]),
        ],
        minutes=13,
        checklist=["Shortcuts", "DNS/HTTP", "OSI count"],
    )
    specs["Cyber Security & Shortcuts"] = _n(
        "Phishing, malware, 2FA, firewall, HTTPS, password hygiene.",
        "IBPS has increased cyber items. Definitions beat stories.",
        [
            ("Threats", [
                "Phishing, malware (virus/worm/trojan/ransomware), social engineering.",
            ]),
            ("Controls", [
                "Firewall, 2FA, HTTPS, unique passwords, updates.",
            ]),
        ],
        minutes=12,
        checklist=["Phishing", "2FA", "HTTPS vs HTTP"],
    )
    specs["Indian History"] = _n(
        "Ancient highlights, 1857, Gandhi movements, 1942, independence.",
        "SSC/railways history is timeline + personality + session/congress facts.",
        [
            ("Must-know years", [
                "1857 revolt; 1919 Jallianwala & Montagu-Chelmsford; 1930 Dandi; 1942 Quit India; 1947 independence.",
                "Maurya–Ashoka; Gupta 'golden age' as school-book phrase; Mughal administration terms.",
            ]),
        ],
        minutes=15,
        checklist=["1857/1919/1930/1942", "Ashoka", "Gandhi movements"],
    )
    specs["Geography"] = _n(
        "Physical India, climate, resources, and world location GK.",
        "Map facts (Tropic of Cancer, Western Ghats, Thar, IST meridian) are high ROI.",
        [
            ("India", [
                "Himalaya / Northern plains / Peninsula / coasts / islands.",
                "Monsoon; black soil–cotton; IST 82.5°E.",
            ]),
        ],
        minutes=14,
        checklist=["Tropic of Cancer states idea", "IST", "soil-crop pairs"],
    )
    specs["Indian Polity & Constitution"] = _n(
        "Preamble, FRs, DPSP, Parliament, President, amendments 73/74.",
        "Article numbers that actually appear: 12, 14, 19, 21, 32, 72, 110, 280, 324, 352–360.",
        [
            ("Structure", [
                "Parts/schedules overview; FR Part III; DPSP Part IV; FD 51A.",
                "President electoral college; Lok Sabha vs Rajya Sabha.",
            ]),
        ],
        minutes=16,
        checklist=["26 Jan 1950", "Art 32", "73rd Amendment"],
    )
    specs["Economy & Static GK"] = _n(
        "RBI, Budget, GST, NITI, indices, national symbols, ISRO.",
        "Static GK is a list exam. Keep a one-page symbols + HQ + firsts sheet.",
        [
            ("Economy", [
                "RBI functions; repo/CPI; GST destination-based; fiscal deficit definition.",
            ]),
            ("Symbols", [
                "Tiger, peacock, lotus, Ganga, Jana Gana Mana, Satyameva Jayate.",
            ]),
        ],
        minutes=14,
        checklist=["Repo vs CRR vs SLR (if overlapping banking)", "GST", "ISRO HQ"],
    )
    specs["General Science"] = _n(
        "Class 6–10 physics, chemistry, biology facts used in SSC/GD/NTPC.",
        "NTPC/GD science is NCERT-level. Definitions + deficiency diseases + SI units.",
        [
            ("Physics", [
                "Newton laws, SI units, sound needs medium, light reflection basics.",
            ]),
            ("Chem/Bio", [
                "pH 7 water; atomic number; photosynthesis; vitamins A/B/C/D deficiencies.",
            ]),
        ],
        minutes=15,
        checklist=["SI units", "Vitamin table", "Photosynthesis"],
    )
    specs["Current Affairs & Schemes Awareness"] = _n(
        "How to read CA for MCQs: ministry, year, beneficiary, implementing agency.",
        "Don't hoard PDFs. Map every headline to a static slot (polity/economy/IR).",
        [
            ("Scheme MCQ pattern", [
                "Name, year, ministry, funding (centre/state), beneficiary, DBT or not.",
            ]),
        ],
        minutes=12,
        checklist=["PIB habit", "Budget highlights", "Index publisher"],
    )
    specs["Banking Awareness"] = _n(
        "RBI, KYC, CRR/SLR/repo, NPA 90 days, NABARD, cheques.",
        "IBPS GA is banking-heavy. Learn the ratio definitions, not just names.",
        [
            ("RBI toolkit", [
                "CRR cash with RBI; SLR liquid assets; repo policy rate; reverse repo/SDF as applicable in current corridor.",
                "MPC inflation targeting.",
            ]),
            ("Asset quality", [
                "NPA 90-day norm; SMA categories as current RBI vocabulary.",
            ]),
        ],
        minutes=16,
        checklist=["RBI 1935", "CRR vs SLR", "NPA 90 days", "KYC"],
    )
    specs["Financial Markets & Economy"] = _n(
        "SEBI, BSE Sensex, NSE Nifty, primary vs secondary market, IRDAI, PFRDA.",
        "PO exams mix macro (GDP, inflation) with market regulators.",
        [
            ("Regulators", [
                "RBI banks; SEBI securities; IRDAI insurance; PFRDA pensions; IBBI insolvency.",
            ]),
        ],
        minutes=14,
        checklist=["Sensex vs Nifty", "Primary market", "4% inflation target idea"],
    )
    specs["Payments Digital Banking & Inclusion"] = _n(
        "UPI/NPCI, NEFT/RTGS/IMPS, PMJDY, AePS, cards.",
        "Payments questions are acronym-dense. Keep one table of who operates what.",
        [
            ("Rails", [
                "UPI (NPCI), IMPS immediate, NEFT batches historically now 24×7, RTGS large value.",
                "Jan Dhan + Aadhaar + mobile = JAM; AePS Aadhaar micro-ATM.",
            ]),
        ],
        minutes=13,
        checklist=["NPCI-UPI", "RTGS vs NEFT", "PMJDY"],
    )
    return notes_from_specs(specs)
