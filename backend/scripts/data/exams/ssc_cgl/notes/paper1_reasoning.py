"""SSC CGL Paper 1 — Reasoning study notes."""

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
    trick,
)

PAPER1_REASONING_NOTES = {
    "Analogies & Classification": note(
        "Analogies & Classification — Pattern Sense for Tier-I",
        "Spot the shared relation between pairs, or the odd one out — the core of SSC verbal reasoning.",
        15,
        [
            story(
                "In SSC CGL, analogies reward calm pattern-spotting under time pressure. "
                "You are not inventing clever stories — you are matching the same kind of link "
                "(meaning, category, function, degree, or sequence) that the stem pair uses."
            ),
            h("Analogy types you will meet"),
            table(
                ["Type", "Example stem", "What to match"],
                [
                    ["Synonym / antonym", "Happy : Joyful", "Same polarity of meaning"],
                    ["Part–whole", "Page : Book", "Member belongs to set"],
                    ["Tool–action", "Knife : Cut", "Instrument → primary use"],
                    ["Degree", "Warm : Hot", "Intensity shift along one scale"],
                    ["Cause–effect", "Rain : Flood", "Logical consequence (not mere association)"],
                    ["Profession", "Doctor : Hospital", "Worker ↔ workplace / product"],
                ],
            ),
            h("Classification (odd-one-out)"),
            bullets(
                [
                    "Find the unique property shared by three/four options; the leftover fails that property.",
                    "Check spelling patterns, letter positions, number of vowels, category of words, or scientific grouping.",
                    "For letter groups: count letters, reverse order, +1/−1 shifts, vowels vs consonants.",
                    "For numbers: primes, squares, multiples, digit-sum, odd/even pattern.",
                ]
            ),
            steps(
                [
                    "Read the stem pair and name the relation in one short phrase.",
                    "Apply that exact relation to each option (do not switch relation mid-way).",
                    "If two options fit, tighten the relation (e.g. 'tool' → 'cutting tool').",
                    "For odd-one-out, write the common property explicitly before picking.",
                ],
                title="Exam method",
            ),
            trick(
                "Same relation, tighter grain",
                "SSC often plants a near-trap that shares a vague link. Prefer the option whose link type matches the stem exactly.",
            ),
            callout(
                "Do not overthink cultural or poetic associations — the intended link is usually school-level and unambiguous.",
                "warning",
            ),
            *revise(
                [
                    "Six analogy families: meaning, part–whole, tool, degree, cause, profession",
                    "Classification: name the shared property before choosing",
                    "Letter/number odd-one-out: positions, primes, digit rules",
                ]
            ),
        ],
    ),
    "Coding-Decoding": note(
        "Coding-Decoding — Letter & Number Ciphers",
        "Systematic shifts, reverse orders, and symbol codes — decode the rule, then apply it once.",
        16,
        [
            story(
                "Coding-decoding is SSC's favourite stopwatch test. One clear rule beats five hunches. "
                "Train yourself to check letter positions (A=1…Z=26) and reverse alphabet (A↔Z) before guessing fancy patterns."
            ),
            h("Core coding patterns"),
            table(
                ["Pattern", "Rule cue", "Quick check"],
                [
                    ["Letter +k / −k", "Each letter shifts by fixed steps", "Same shift for all letters?"],
                    ["Reverse order", "Word written backwards then shifted", "First letter of code = last of word?"],
                    ["Opposite letters", "A↔Z, B↔Y (sum of positions = 27)", "Position sum 27?"],
                    ["Position numbers", "A=1 coded as number string", "Digit length matches letter count?"],
                    ["Symbol codes", "Each letter → unique symbol", "Consistency across examples"],
                    ["Sentence coding", "Words → codes; order may shuffle", "Map unique words first"],
                ],
            ),
            h("Letter-position toolkit"),
            bullets(
                [
                    "A=1, B=2, … Z=26; reverse: position of letter + opposite = 27.",
                    "Vowels A E I O U often get special treatment in mixed codes.",
                    "For 'next consonant / previous vowel' traps, write the alphabet row once.",
                    "EJOTY (5,10,15,20,25) and CFILORUX help spot +5 series quickly.",
                ]
            ),
            steps(
                [
                    "Compare first coded example letter-by-letter with the original.",
                    "Test +1, −1, reverse, opposite — in that order for speed.",
                    "Confirm the rule on a second example before answering the question.",
                    "In sentence coding, align unique words (names, rare nouns) to unique codes.",
                ],
                title="Solve in four moves",
            ),
            trick(
                "Opposite letter flash",
                "Pair A-Z, B-Y, C-X… If code looks 'random', check opposite letters first — it saves minutes.",
            ),
            learn_more(
                "Matrix & conditional coding",
                "Tier-I sometimes mixes conditions (if vowel → +1 else −1).",
                [
                    p(
                        "Split the word into vowels and consonants, apply each rule, then reassemble in original order "
                        "unless the question says reverse. Never apply both rules to the same letter."
                    ),
                ],
            ),
            *revise(
                [
                    "Shift, reverse, opposite, position-number, symbol, sentence maps",
                    "A=1…Z=26 and opposite sum 27",
                    "Always verify rule on a second sample",
                ]
            ),
        ],
    ),
    "Series (Number & Alphabet)": note(
        "Series — Number & Alphabet Progressions",
        "Find the missing or wrong term by uncovering the arithmetic, geometric, or positional rule.",
        16,
        [
            story(
                "Series questions look noisy until you measure the gaps. SSC almost always hides a clean rule: "
                "constant difference, changing difference, multiply-add hybrids, or letter-position arithmetic."
            ),
            h("Number series families"),
            table(
                ["Family", "Signature", "Example cue"],
                [
                    ["AP", "Constant difference", "3, 7, 11, 15… (+4)"],
                    ["GP", "Constant ratio", "2, 6, 18, 54… (×3)"],
                    ["Second difference", "Differences form AP", "Squares-ish or triangular feel"],
                    ["Alternate series", "Two interleaved series", "Odd positions one rule, even another"],
                    ["n² / n³ / n²±n", "Perfect powers nearby", "Compare to 1,4,9,16 or 1,8,27"],
                    ["Digit / prime mix", "Primes, digit-sum, reverse digits", "Check primality and digit ops"],
                ],
            ),
            h("Alphabet series"),
            bullets(
                [
                    "Track position numbers; gaps of +2, −3, +1/−1 alternating are common.",
                    "Skip patterns: every 2nd letter, reverse alphabet segments.",
                    "Mixed letter–number series: treat letters and digits with separate rules.",
                    "Wrong-term questions: find which term breaks the otherwise perfect rule.",
                ]
            ),
            steps(
                [
                    "Write differences (and second differences) under the numbers.",
                    "If differences explode, try ratios or n²±k forms.",
                    "Check alternate positions before inventing a 3-step monster rule.",
                    "For letters, convert to numbers, solve, convert back.",
                ],
                title="Series drill",
            ),
            trick(
                "Squares & cubes neighbourhood",
                "If terms sit near 36, 49, 64, 81 or 27, 64, 125, test n²±1 / n³±1 before complex alternates.",
            ),
            callout(
                "In 'which is wrong' series, assume only one term is wrong; the rest must fit one rule.",
                "info",
            ),
            *revise(
                [
                    "AP/GP, second difference, alternate series",
                    "n², n³, n²±n patterns",
                    "Alphabet → position numbers → back",
                ]
            ),
        ],
    ),
    "Blood Relations": note(
        "Blood Relations — Family Tree Logic",
        "Translate statements into a clear tree; answer only what the diagram supports.",
        14,
        [
            story(
                "Blood-relation puzzles punish casual reading of 'brother's wife' or 'only son'. "
                "Draw generations top-to-bottom, mark gender when known, and never assume gender from a name alone unless stated."
            ),
            h("Relation vocabulary (SSC core)"),
            table(
                ["Phrase", "Meaning"],
                [
                    ["A is brother of B", "A male; B's gender unknown unless said"],
                    ["Only son / only daughter", "No other son/daughter of that parent"],
                    ["Maternal uncle", "Mother's brother"],
                    ["Paternal aunt", "Father's sister"],
                    ["Sister-in-law", "Brother's wife OR husband's/wife's sister (context)"],
                    ["Generation gap", "Parent ↔ child = 1; grandparent = 2"],
                ],
            ),
            diagram(
                "Simple three-generation sketch",
                ["Grandparents", "Parents / Uncles-Aunts", "Children / Cousins"],
                [("n0", "n1", "next gen"), ("n1", "n2", "next gen")],
            ),
            steps(
                [
                    "Pick a fixed person as anchor (usually the one named first in the question).",
                    "Place parents above, children below; siblings on the same level.",
                    "Mark M/F only when the statement forces it.",
                    "Re-read the question phrase ('how is X related to Y') with X→Y direction careful.",
                ],
                title="Drawing method",
            ),
            trick(
                "Pointing / photograph puzzles",
                "Convert 'pointing to a photo' into: the speaker says 'He is … of my …'. Expand from the speaker outward.",
            ),
            callout(
                "In coded relations (A + B means A is father of B), decode the symbol table first, then build the tree.",
                "info",
            ),
            *revise(
                [
                    "Do not assume gender from names",
                    "Only son ≠ only child",
                    "In-laws need marriage link in the diagram",
                ]
            ),
        ],
    ),
    "Direction Sense": note(
        "Direction Sense — Turns, Distances, Shortest Path",
        "Track facing direction after each turn; compute net displacement with Pythagoras when needed.",
        14,
        [
            story(
                "Direction questions are geometry in disguise. Keep a fixed North-up mental map, update facing after every left/right turn, "
                "and separate 'which way is he facing' from 'how far from start'."
            ),
            h("Facing & turns"),
            bullets(
                [
                    "Facing North: left → West, right → East.",
                    "Facing East: left → North, right → South.",
                    "About-turn / 180° reverses facing.",
                    "45° turns appear in some sets — sketch carefully.",
                ]
            ),
            table(
                ["Move pattern", "Result cue"],
                [
                    ["Equal N then equal S", "Net North–South = 0"],
                    ["Right angles path", "Often right triangle → √(a²+b²)"],
                    ["Shadow problems", "Sun rises East / sets West (standard SSC assumption)"],
                    ["Two people meet", "Track each path on same axes"],
                ],
            ),
            steps(
                [
                    "Draw N-E-S-W cross; mark start as O.",
                    "After each instruction, update position AND facing.",
                    "For shortest distance, use net East–West and North–South components.",
                    "Answer direction-from-start using the quadrant of the final point.",
                ],
                title="Standard solve path",
            ),
            trick(
                "Left–right relative to facing",
                "Never apply left/right to the map's left; apply to the person's current facing.",
            ),
            *revise(
                [
                    "Update facing after every turn",
                    "Net displacement via components",
                    "Shortest path often √(x²+y²)",
                ]
            ),
        ],
    ),
    "Syllogism & Venn Diagrams": note(
        "Syllogism & Venn Diagrams — Possibility vs Certainty",
        "Translate statements to Venns; distinguish what must be true from what can be true.",
        18,
        [
            story(
                "Syllogism is where SSC separates careful readers from guessers. "
                "'Some' does not mean 'some not', and possibility conclusions need a valid alternate diagram — not hope."
            ),
            h("Standard statement forms"),
            table(
                ["Form", "Venn meaning", "Distribution cue"],
                [
                    ["All A are B", "A circle inside B", "A distributed"],
                    ["No A are B", "A and B disjoint", "Both distributed"],
                    ["Some A are B", "Overlap exists", "Neither fully distributed"],
                    ["Some A are not B", "Part of A outside B", "B distributed"],
                ],
            ),
            h("Conclusion rules (exam-ready)"),
            bullets(
                [
                    "From All A are B + All B are C → All A are C (certain).",
                    "From All A are B + Some B are C → Some A are C is NOT certain.",
                    "No A are B + All B are C → No A are C is NOT always true; watch middle term.",
                    "Possibility: if a conclusion can be drawn in at least one valid diagram without contradicting statements, it 'can follow'.",
                    "Complementary pair (Either–Or): when both conclusions are uncertain but together exhaust cases (Some / Some not style).",
                ]
            ),
            steps(
                [
                    "Draw minimum Venn for statements (do not add extra overlaps).",
                    "Test each conclusion: forced? or only possible?",
                    "For 'possibility' options, try to draw a diagram that makes it true.",
                    "For Either–Or, verify both are not definite and they form a complementary pair.",
                ],
                title="Venn workflow",
            ),
            trick(
                "Some ≠ Some not",
                "In standard syllogism, 'Some A are B' does not imply 'Some A are not B'. Do not invent the rest of the circle.",
            ),
            callout(
                "Only a few / only a few phrases follow bank-exam style conventions if they appear — map them to 'some' / 'some not' carefully as per the paper's key.",
                "warning",
            ),
            *revise(
                [
                    "Four categorical forms and Venns",
                    "Certain vs possible conclusions",
                    "Either–Or complementary conditions",
                ]
            ),
        ],
    ),
    "Seating & Puzzles": note(
        "Seating & Puzzles — Linear, Circular, Floor Sets",
        "Place people with constraints; use definite placements first, then possibilities.",
        18,
        [
            story(
                "Seating arrangements are SSC's accuracy sieve. One wrong left/right convention collapses the set. "
                "Start with 'fixed' clues (ends, immediate neighbours, facing centre) and keep a possibility grid when needed."
            ),
            h("Linear arrangement"),
            bullets(
                [
                    "Row facing North: left/right from their perspective (your left if you face same way).",
                    "Two rows facing each other: left/right flip for the opposite row — sketch both.",
                    "Immediate neighbour ≠ only neighbour; 'second to the left' counts seats.",
                ]
            ),
            h("Circular / square"),
            table(
                ["Setup", "Left–right cue"],
                [
                    ["Facing centre", "Left = clockwise, right = anti-clockwise (standard exam convention — stay consistent)"],
                    ["Facing outside", "Left/right reverse vs facing-centre case"],
                    ["Square table", "Corners vs sides; facing in/out stated"],
                    ["Blood + seating mix", "Place seating first, then relation questions"],
                ],
            ),
            steps(
                [
                    "List definite clues (A sits at end; B faces centre; C is immediate left of D).",
                    "Place the most constrained person first.",
                    "Use negative clues ('not adjacent') to eliminate slots.",
                    "For floor/month/day puzzles, build a table with rows as floors/slots and fill cell by cell.",
                ],
                title="Puzzle attack order",
            ),
            trick(
                "Two cases max",
                "If a clue forks into two diagrams, draw both lightly; one usually dies in two steps. Do not juggle three cases.",
            ),
            learn_more(
                "Scheduling & box puzzles",
                "Same logic as seating — slots with attributes.",
                [
                    p(
                        "Create a grid: rows = positions (floors 1–7, days Mon–Sun), columns = attributes (colour, city). "
                        "Fill forced cells; mark × for impossibilities."
                    ),
                ],
            ),
            *revise(
                [
                    "Facing centre vs outside left–right",
                    "Immediate vs second to left/right",
                    "Start with definite placements",
                ]
            ),
        ],
    ),
    "Non-Verbal Reasoning": note(
        "Non-Verbal Reasoning — Figures, Mirrors, Paper Folding",
        "Track rotations, reflections, and counting rules without over-describing the art.",
        14,
        [
            story(
                "Non-verbal sets reward visual discipline: same transformation applied step by step. "
                "Name the rule (rotate 90° CW, mirror vertical, element count +1) — then apply it once to the options."
            ),
            h("High-frequency figure types"),
            table(
                ["Type", "What changes"],
                [
                    ["Series of figures", "Rotation, shading, number of sides/lines"],
                    ["Analogy of figures", "Same transform from A→B applied to C→?"],
                    ["Odd figure out", "One figure breaks the shared rule"],
                    ["Mirror / water image", "Left–right or up–down flip"],
                    ["Paper folding & cutting", "Symmetry of cuts after unfold"],
                    ["Embedded / completion", "Which option completes the pattern"],
                ],
            ),
            bullets(
                [
                    "Rotation: track a distinctive corner or arrow tip through 45°/90°/180°.",
                    "Mirror image: left↔right; water image: up↔down.",
                    "Counting: cubes, triangles, intersections — systematic scan (large→small).",
                    "Cube & dice: opposite faces never adjacent; standard dice sum-7 if stated.",
                ]
            ),
            trick(
                "One feature at a time",
                "If shading, shape, and position all change, verify each feature separately against options — eliminate fast.",
            ),
            callout(
                "For mirror images of letters/numbers, sketch once; do not trust memory of 'which way 2 faces'.",
                "info",
            ),
            *revise(
                [
                    "Rotate vs reflect difference",
                    "Paper-fold cut symmetry",
                    "Dice: opposites not adjacent",
                ]
            ),
        ],
    ),
    "Statement & Conclusion": note(
        "Statement & Conclusion — Assumptions, Arguments, Courses",
        "Judge what follows from the text — not from your general knowledge or opinions.",
        15,
        [
            story(
                "Critical verbal reasoning in SSC is about staying inside the passage's world. "
                "A conclusion is valid only if the statement forces it; an assumption is an unstated bridge the argument needs."
            ),
            h("Question flavours"),
            table(
                ["Type", "Ask yourself"],
                [
                    ["Conclusion", "Must this be true if the statement is true?"],
                    ["Assumption", "If I deny this, does the argument collapse?"],
                    ["Strong/weak argument", "Is it relevant, specific, and impactful — not vague moralising?"],
                    ["Course of action", "Does it address the problem practically and directly?"],
                    ["Cause–effect", "Independent causes, or one causes the other?"],
                    ["Assertion–reason", "Both true? Does reason explain assertion?"],
                ],
            ),
            bullets(
                [
                    "Do not import outside facts unless the statement is a known definition-style truth question.",
                    "Extreme words (only, never, all, always) often make conclusions invalid.",
                    "For courses of action: prefer actionable, problem-linked steps; reject blame-only or unrelated advice.",
                    "Two statements may be effects of a common cause — classic SSC trap.",
                ]
            ),
            steps(
                [
                    "Underline quantifiers and causal words in the statement.",
                    "For each option, ask 'forced / possible / contradicted'.",
                    "Eliminate anything that needs extra assumptions you invented.",
                    "In arguments, score relevance first, then strength.",
                ],
                title="Decision filter",
            ),
            trick(
                "Assumption negation test",
                "Negate the assumed line; if the argument falls apart, it was a necessary assumption.",
            ),
            *revise(
                [
                    "Stay inside the given statements",
                    "Extreme wording kills many conclusions",
                    "Course of action must be practical & relevant",
                ]
            ),
        ],
    ),
    "Ranking Ordering & Alphabet Test": note(
        "Ranking, Ordering & Alphabet Test — Positions Under Time Pressure",
        "Left–right ranks, total strength formulas, dictionary order, and alphabet position tricks that SSC repeats endlessly.",
        22,
        [
            story(
                "Ranking questions are linear logic with a formula: if you know someone's place from one end, the other end is total − rank + 1. "
                "Alphabet tests reward anyone who has A=1…Z=26 and EJOTY at muscle memory."
            ),
            h("Ranking essentials"),
            table(
                ["Situation", "Formula / move"],
                [
                    ["Rank from other end", "Total − rank + 1"],
                    ["Total strength (both ranks known)", "Left rank + right rank − 1"],
                    ["People between A and B", "Difference of positions − 1"],
                    ["Minimum people for 'k between'", "k + 2 (if ends fixed as A…B)"],
                ],
            ),
            h("Ordering (height, age, rank, floors)"),
            bullets(
                [
                    "Convert comparative sentences into a chain: A > B > C.",
                    "Watch 'only', 'not taller than', 'as many as' — quantifiers change the diagram.",
                    "Floor puzzles: draw floors top→bottom; mark higher/lower constraints.",
                    "If two possibilities remain, use the unused clue — SSC often hides the decider.",
                ]
            ),
            h("Alphabet test toolkit"),
            bullets(
                [
                    "Positions: A=1 … Z=26; reverse: A↔Z (sum 27).",
                    "EJOTY bookmark: E5, J10, O15, T20, Y25.",
                    "Midway letter between X and Y: average of positions (when gap odd).",
                    "Dictionary order: compare letter-by-letter; shorter word first if prefix (bat before batch).",
                    "Series of letters: fixed gaps, reverse segments, or +1/−1 with vowel skips.",
                ]
            ),
            steps(
                [
                    "Write the total or draw a row of blanks before computing.",
                    "For alphabet, convert to numbers if gaps confuse you.",
                    "For dictionary order, align words vertically and compare columns.",
                    "Eliminate options that violate a single clear inequality.",
                ],
                title="Exam method",
            ),
            trick(
                "Between vs from",
                "'3rd to the right of 12th from left' means find 12th first, then move right 3 — do not add blindly as 15 without checking direction.",
            ),
            callout(
                "In 'how many between' questions, confirm whether A and B are counted — usually not.",
                "warning",
            ),
            *revise(
                [
                    "Other-end rank = N − r + 1; total = r1 + r2 − 1",
                    "EJOTY + reverse alphabet sum 27",
                    "Dictionary: column compare; prefix rule",
                    "Draw chains for height/age/floor order",
                ]
            ),
        ],
    ),
    "Clock Calendar & Dice": note(
        "Clock, Calendar & Dice — Angles, Odd Days & Nets",
        "Hour–minute angles, gain/loss clocks, odd days & leap centuries, and dice opposite-face logic from nets and views.",
        24,
        [
            story(
                "These three topics look unrelated until you see the pattern: each is a closed system with a small rulebook. "
                "Clocks move at fixed speeds, calendars cycle through odd days, and dice hide three opposite pairs."
            ),
            h("Clocks"),
            bullets(
                [
                    "Minute hand speed 6°/min; hour hand 0.5°/min; relative 5.5°/min.",
                    "Angle = |30H − 5.5M| (then take min(angle, 360−angle) for smaller angle).",
                    "Hands coincide every 65 5/11 minutes (approx cycle).",
                    "Right angles: usually twice per hour (exceptions ~3 and ~9).",
                    "Gain/loss: compare clock time vs true time; incorrect clock rate problems use proportion.",
                    "Mirror clock: 11:60 minus shown time (handle 60 borrow carefully).",
                ]
            ),
            table(
                ["Shortcut", "Example"],
                [
                    ["3:00 angle", "90°"],
                    ["6:00 angle", "180°"],
                    ["2:00 angle", "60°"],
                    ["Formula check", "Plug H,M into |30H−5.5M|"],
                ],
            ),
            h("Calendars"),
            bullets(
                [
                    "Ordinary year: 1 odd day; leap year: 2 odd days.",
                    "Century leap only if divisible by 400 (2000 leap; 1900 not).",
                    "Day of week: count odd days from a known reference date.",
                    "Same calendar year repeats with 28-year patterns (with caveats for century edges).",
                    "Feb 29 exists only in leap years — exam favourite for 'which dates exist'.",
                ]
            ),
            h("Dice"),
            bullets(
                [
                    "Standard common dice: opposite faces sum to 7 (1–6, 2–5, 3–4) — use only if stated/standard.",
                    "From two views: find common face; rotate mentally; opposites never appear adjacent.",
                    "Open net rule: faces that share an edge are adjacent; faces that never meet can be opposite.",
                    "If 1,2,3 meet at a corner, they are mutually adjacent — none is opposite another among them.",
                ]
            ),
            steps(
                [
                    "Clock: write H and M; compute angle; compare with options.",
                    "Calendar: convert years/months to odd days carefully (leap Feb rule).",
                    "Dice: mark fixed faces on a mental cube; eliminate impossible opposites.",
                ],
                title="Order of attack",
            ),
            trick(
                "Odd days of century",
                "A century year contributes odd days based on 100-year blocks; leap only on /400 — memorise 1600/2000 leap vs 1700/1800/1900 not.",
            ),
            *revise(
                [
                    "Angle |30H−5.5M|; coincide ~65 5/11 min",
                    "Ordinary 1 odd day; leap 2; century /400",
                    "Dice: opposites not adjacent; net edge rule",
                    "Mirror time ≈ 11:60 − given",
                ]
            ),
        ],
    ),
}
