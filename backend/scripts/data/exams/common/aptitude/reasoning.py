"""Reusable Reasoning fact cards (topic names shared across banking/SSC/railways)."""

from __future__ import annotations

from data.exams.common.pack import card

S = "_subject_"  # retarget per exam


def _c(topic, diff, prompt, correct, w1, w2, w3, expl, **kw):
    return card(S, topic, diff, prompt, correct, (w1, w2, w3), expl, **kw)


def reasoning_cards() -> list[dict]:
    q: list[dict] = []
    T = "Analogies & Classification"
    q += [
        _c(T, "easy", "Book : Reading :: Knife : ?", "Cutting", "Writing", "Walking", "Sleeping",
           "Object-to-function analogy: a knife is used for cutting.",
           related=["Analogies test relationship type (function, cause, degree).", "Odd-one-out uses a hidden property."],
           false_related=["The odd one is always the largest number."]),
        _c(T, "easy", "Which is the odd one: Rose, Lotus, Lily, Cauliflower?", "Cauliflower", "Rose", "Lotus", "Lily",
           "Cauliflower is a vegetable; others are flowers."),
        _c(T, "medium", "Doctor : Hospital :: Teacher : ?", "School", "Clinic", "Court", "Factory",
           "Workplace relationship."),
        _c(T, "medium", "Odd one: 8, 27, 64, 100, 125", "100", "8", "27", "125",
           "100 is not a perfect cube; 8=2³, 27=3³, 64=4³, 125=5³."),
        _c(T, "hard", "In classification, a valid basis can be?", "Prime vs composite property", "Always alphabetical order only", "Always the largest value", "Random guessing",
           "SSC/banking odd-one-out often uses number properties, not size."),
        _c(T, "easy", "Pen : Write :: Needle : ?", "Sew", "Cut", "Draw", "Cook",
           "Function analogy."),
        _c(T, "medium", "Eye : See :: Ear : ?", "Hear", "Taste", "Walk", "Smell",
           "Organ–function pair."),
        _c(T, "hard", "Which pair is analogous to 'Square : Perimeter' in spirit?", "Circle : Circumference", "Triangle : Volume only", "Cube : Area only always", "Line : Mass",
           "Both relate a 2-D figure to its boundary measure."),
    ]
    T = "Coding-Decoding"
    q += [
        _c(T, "easy", "If CAT is coded as DBU (each letter +1), DOG is?", "EPH", "CNF", "DPH", "FOH",
           "Shift +1: D→E, O→P, G→H.",
           related=["Letter shift is the most common coding pattern.", "A=1…Z=26 position codes are also frequent."],
           false_related=["Official papers use random codes with no logic."]),
        _c(T, "easy", "If A=1, B=2, … then CAB = ?", "6", "3", "26", "8",
           "C+A+B = 3+1+2 = 6."),
        _c(T, "medium", "If in a code, PAPER is coded as OZODQ (each −1), then PENCIL is?", "ODMBHK", "QFO DJM", "ODMBHL", "QFODJM",
           "Each letter decreased by 1: P→O, E→D, N→M, C→B, I→H, L→K."),
        _c(T, "medium", "Reverse letter coding of ABLE is?", "ZYOV", "ZYOW", "ABEL", "ELBA",
           "A↔Z, B↔Y, L↔O, E↔V."),
        _c(T, "hard", "If MANGO is coded as NBOHP, the logic is?", "Each letter +1", "Reverse order", "−1 each", "Opposite letters",
           "M→N, A→B, N→O, G→H, O→P."),
        _c(T, "easy", "If 'RED' is 27 (R=18,E=5,D=4), BLUE (2+12+21+5) is?", "40", "27", "33", "45",
           "B+L+U+E = 2+12+21+5 = 40."),
        _c(T, "hard", "In mixed coding of sentences, you should first?", "Find words common to two sentences", "Translate randomly", "Ignore repeated words", "Assume last word is always verb",
           "Common-word method is the standard mixed-coding approach."),
        _c(T, "medium", "Opposite of A is Z, of C is?", "X", "Y", "W", "B",
           "A+Z=27, C+X=27."),
    ]
    T = "Series (Number & Alphabet)"
    q += [
        _c(T, "easy", "Next term: 2, 4, 8, 16, ?", "32", "24", "20", "30",
           "Geometric ×2 series."),
        _c(T, "easy", "Next: 3, 6, 9, 12, ?", "15", "14", "16", "18",
           "Arithmetic +3."),
        _c(T, "medium", "2, 6, 12, 20, 30, ?", "42", "40", "36", "44",
           "Differences +4,+6,+8,+10,+12."),
        _c(T, "medium", "A, C, F, J, O, ?", "U", "T", "S", "V",
           "Gaps +2,+3,+4,+5,+6 → U."),
        _c(T, "hard", "5, 6, 14, 45, ?, 925", "184", "180", "200", "136",
           "×1+1, ×2+2, ×3+3, ×4+4 → 45×4+4=184."),
        _c(T, "easy", "Odd one in 2, 3, 5, 7, 11, 12, 13", "12", "11", "13", "2",
           "12 is not prime."),
        _c(T, "hard", "Missing: 1, 4, 9, 16, 25, ?, 49", "36", "32", "35", "40",
           "Squares of natural numbers."),
        _c(T, "medium", "Z, X, U, Q, L, ?", "F", "G", "E", "H",
           "Gaps −2,−3,−4,−5,−6 → L−6=F."),
    ]
    T = "Blood Relations"
    q += [
        _c(T, "easy", "A is B's sister. C is B's mother. How is A related to C?", "Daughter", "Mother", "Aunt", "Sister",
           "C is mother of B and A."),
        _c(T, "easy", "Pointing to a man, a woman says 'He is the son of my mother's only son.' The man is her?", "Nephew (brother's son)", "Father", "Uncle", "Brother",
           "Mother's only son is her brother; his son is nephew. If she has no brother, interpret carefully — standard key is nephew."),
        _c(T, "medium", "A is father of B. B is sister of C. C is son of A. How is C related to A?", "Son", "Daughter", "Uncle", "Cousin",
           "C is male child of A."),
        _c(T, "medium", "'Only son of my father' refers to?", "The speaker (if male) or the speaker's brother depending on gender", "Always grandfather", "Always uncle", "Always cousin",
           "Gender of speaker decides; do not assume."),
        _c(T, "hard", "If P is Q's brother and R is Q's mother, P is R's?", "Son", "Daughter", "Father", "Uncle",
           "P is male child of R."),
        _c(T, "easy", "Mother's brother is?", "Maternal uncle", "Paternal uncle", "Grandfather", "Cousin",
           "Mama / maternal uncle."),
        _c(T, "hard", "A's son B is married to C. C's sister D is married to E. How is D related to A?", "Daughter-in-law's sister (no standard in-law title to A necessarily 'daughter')", "A's daughter", "A's mother", "A's sister",
           "D is sister of A's daughter-in-law; not A's daughter."),
        _c(T, "medium", "Best first step in blood-relation puzzles?", "Draw a generation tree with gender marks", "Memorise random shortcuts only", "Ignore 'only'", "Assume all are male",
           "Trees prevent generation mix-ups."),
    ]
    T = "Direction Sense"
    q += [
        _c(T, "easy", "Facing north, a 90° clockwise turn faces?", "East", "West", "South", "North",
           "Clockwise from north is east."),
        _c(T, "easy", "5 km east then 5 km north. Displacement?", "5√2 km", "10 km", "0 km", "5 km",
           "Right triangle √(25+25)=5√2."),
        _c(T, "medium", "Sun rises in the east. A shadow of a pole at sunrise falls towards?", "West", "East", "North", "South",
           "Light from east → shadow west."),
        _c(T, "medium", "Left of a person facing south is?", "East", "West", "North", "South",
           "Facing south: left is east."),
        _c(T, "hard", "A walks 10 m north, 10 m east, 10 m south. Distance from start?", "10 m east of start", "0", "30 m", "10 m north",
           "Net displacement 10 m east."),
        _c(T, "easy", "Opposite of north-east is?", "South-west", "North-west", "South-east", "East",
           "NE ↔ SW."),
        _c(T, "hard", "If south becomes north-east in a new map, directions are rotated. First find?", "Angle of rotation of the axis", "Random guess", "Always 90° only", "Ignore the map",
           "Coded-direction items are rotation problems."),
        _c(T, "medium", "Shortest path in direction questions is usually?", "Net displacement (vector resultant)", "Total walking distance", "Only x-coordinate", "Only turns count",
           "'How far' vs 'how much walked' are different."),
    ]
    T = "Syllogism & Venn Diagrams"
    q += [
        _c(T, "easy", "All dogs are animals. All animals have life. All dogs have life?", "Follows", "Does not follow", "Uncertain always", "False always",
           "Universal affirmative chain."),
        _c(T, "easy", "'No A is B' means?", "A and B have empty intersection", "All A are B", "Some A are B", "A equals B",
           "Universal negative."),
        _c(T, "medium", "'Some A are B' implies?", "Some B are A", "All B are A", "No A is B", "All A are B",
           "Conversion of I-type proposition."),
        _c(T, "medium", "Possibility case 'Some A can be B' is used when?", "The conclusion is not forced but not impossible", "Always same as 'follows'", "Never in banking exams", "Only in geometry",
           "Possibility vs definite conclusion."),
        _c(T, "hard", "All A are B. Some B are C. Some A are C?", "Does not definitely follow", "Always follows", "Never possible", "Equivalent to All A are C",
           "Some B that are C need not include A."),
        _c(T, "easy", "Venn diagrams are used to?", "Test set relations visually", "Compute SI/CI", "Parse grammar", "Measure speed",
           "Standard syllogism tool."),
        _c(T, "hard", "Either–or conclusions apply when?", "Two complementary possibilities exhaust the cases", "Always for any two conclusions", "Never", "Only if both are universal",
           "Classic complementary pair rules (I–O etc.)."),
        _c(T, "medium", "Only A are B is interpreted as?", "All B are A", "All A are B", "No A is B", "Some A are not B only",
           "'Only A are B' ≡ All B are A."),
    ]
    T = "Seating & Puzzles"
    q += [
        _c(T, "easy", "In a row of 5 facing north, middle position is?", "3rd from either end", "1st", "5th", "2nd always",
           "Positions 1–5; middle is 3."),
        _c(T, "easy", "'Immediate neighbour' means?", "Adjacent seat", "Opposite person always", "Two seats away", "Same blood group",
           "Next seat left or right."),
        _c(T, "medium", "Circular table, facing centre: left–right is?", "Clockwise/anticlockwise from their view", "Same as linear north-facing always", "Undefined", "Always opposite",
           "Facing inwards reverses some left-right conventions vs facing out."),
        _c(T, "medium", "Eight people in a square (2 per side). Opposite of a person is?", "Person on the opposite side", "Immediate left", "Host only", "Cannot sit",
           "Use opposite-side mapping."),
        _c(T, "hard", "Best puzzle strategy?", "Place definite conditions first, then possibilities", "Guess all at once", "Ignore negative clues", "Start from longest names",
           "Certainty-first placement."),
        _c(T, "easy", "A is left of B in a north-facing row (from their perspective) means A is to the?", "West of B if they face north", "East of B", "North of B", "South of B",
           "Facing north: their left is west."),
        _c(T, "hard", "Floor puzzles add?", "Vertical stacking constraints", "Only blood relations", "Only coding", "Only percentages",
           "Who lives above/below whom."),
        _c(T, "medium", "If two people cannot sit together, treat it as?", "Negative adjacency constraint", "They must be opposite", "They must be same gender", "Ignore it",
           "Mark forbidden pairs."),
    ]
    T = "Inequalities"
    q += [
        _c(T, "easy", "If A > B and B > C, then A ? C", "A > C", "A < C", "A = C", "Cannot say they compare",
           "Transitivity of >."),
        _c(T, "easy", "A ≥ B and B ≥ A implies?", "A = B", "A > B only", "A < B only", "No relation",
           "Both inequalities force equality."),
        _c(T, "medium", "P ≥ Q > R = S. Which is true?", "P > S", "P = S always", "R > P", "S > Q",
           "P ≥ Q > R = S ⇒ P > S."),
        _c(T, "medium", "Conclusions that combine 'either or' in inequalities appear when?", "Two mutually exclusive relations exhaust possibilities", "Always", "Never in IBPS", "Only if all equal",
           "Classic either-or when neither definite."),
        _c(T, "hard", "A > B ≥ C = D ≤ E. B > D?", "Not definitely true", "Always true", "Always false", "B < D",
           "B ≥ C = D so B > D or B = D."),
        _c(T, "easy", "Symbol '≥' means?", "Greater than or equal to", "Only greater", "Only equal", "Not equal",
           "Read coded inequalities carefully."),
        _c(T, "hard", "If coded @ means >, % means ≥, then decode before?", "Comparing chained variables", "Computing LCM", "Drawing a circle", "Using BODMAS only",
           "Coded inequality = substitute then chain."),
        _c(T, "medium", "No relation between X and Y is concluded when?", "They sit on different branches of the chain", "They are equal", "One is greater", "Always false",
           "Missing link in the inequality chain."),
    ]
    T = "Ranking Ordering & Alphabet Test"
    q += [
        _c(T, "easy", "Rank from top 5 in a class of 20. Rank from bottom?", "16", "15", "5", "20",
           "From bottom = (n + 1 − rank from top) = 16."),
        _c(T, "easy", "How many letters between D and H in English alphabet?", "3", "4", "2", "5",
           "E,F,G → 3."),
        _c(T, "medium", "Positions of A and Z are 1 and 26. Opposite of M (13) is?", "N", "L", "O", "P",
           "13+14=27 → N is 14."),
        _c(T, "medium", "If Ravi is 10th from left and 15th from right, class strength is?", "24", "25", "20", "26",
           "n = 10+15−1 = 24."),
        _c(T, "hard", "Two ranks overlap: A is 8th from top, 13th from bottom after 4 join. Original n?", "Need the extra data of when they joined — typically n' = 8+13−1 then subtract joiners if after", "Always 20", "Always 21", "Impossible",
           "Use n = left + right − 1, then adjust for people joining/leaving."),
        _c(T, "easy", "First vowel in English alphabet?", "A", "E", "I", "O",
           "A, E, I, O, U."),
        _c(T, "medium", "Meaningful order: Seed, Plant, Fruit, Flower?", "Seed → Plant → Flower → Fruit", "Fruit first", "Flower → Seed", "Plant → Seed → Fruit",
           "Growth sequence."),
        _c(T, "hard", "Dictionary order of CARE, ACRE, RACE, ACRE vs CARE?", "ACRE comes before CARE", "CARE first always", "Same word", "RACE first",
           "Compare letter by letter; A < C."),
    ]
    T = "Input-Output & Data Sufficiency"
    q += [
        _c(T, "easy", "Input–output machine questions ask you to?", "Find the rule applied each step", "Compute SI", "Parse a passage", "Draw maps",
           "Sorting / shifting steps."),
        _c(T, "medium", "If each step swaps first and last words, after one step 'I AM FINE' becomes?", "FINE AM I", "AM I FINE", "I FINE AM", "FINE I AM",
           "First↔last: FINE AM I."),
        _c(T, "medium", "Data sufficiency: statement I alone enough, II not. Answer type?", "I alone sufficient", "Both needed", "Either", "Neither",
           "Standard DS option pattern."),
        _c(T, "hard", "In DS, if each statement alone is enough?", "Either I or II sufficient", "Both needed", "Neither", "I only",
           "Classic option."),
        _c(T, "easy", "DS answers the question of?", "Whether data is enough — not always the numeric value in options", "Always finding exact age", "Always drawing Venn", "Always coding",
           "Sufficiency ≠ solving fully if pattern asks only enough/not."),
        _c(T, "hard", "Never assume extra data in DS beyond?", "The two statements + question stem", "Your outside knowledge of a person's age", "Internet", "Guessed census",
           "Use only given statements."),
        _c(T, "medium", "Step-by-step input where numbers sort ascending from left is?", "Numeric arrangement machine", "Blood relation", "Syllogism", "Cloze",
           "Identify arrangement type first."),
        _c(T, "easy", "If output is fully sorted in last step, last step is?", "The terminal arrangement", "The input again", "Random", "Always reverse of input",
           "Track until arrangement stabilises."),
    ]
    T = "Non-Verbal Reasoning"
    q += [
        _c(T, "easy", "Paper folding questions test?", "Where punches appear after unfolding", "Grammar", "Bank rates", "Dates of history",
           "Symmetry of holes."),
        _c(T, "easy", "Mirror image of a clock showing 3:00 appears near?", "9:00 position of hands (laterally inverted)", "6:00 always", "12:00 always", "Same 3:00 without inversion",
           "Lateral inversion of clock hands."),
        _c(T, "medium", "Water image is?", "Vertical inversion (up-down)", "Left-right only", "45° rotate", "No change",
           "Reflection in water."),
        _c(T, "medium", "Embedded figure means?", "A given shape hidden in a complex figure", "A bar graph", "A pie chart only", "A passage",
           "Visual search."),
        _c(T, "hard", "Dice: opposite faces cannot be?", "Adjacent in a given view if that would contradict", "Ever opposite in any dice", "Numbered", "Cubical",
           "Use opposite-face rules from two views."),
        _c(T, "easy", "Series of figures: next figure follows?", "A repeating transformation (rotate/add/delete)", "Random art", "Unrelated picture", "Always colour change only",
           "Find the operator."),
        _c(T, "hard", "Count of triangles in a figure requires?", "Systematic counting by size", "Guess from options only", "Ignoring small ones", "Only the outer triangle",
           "Layered counting."),
        _c(T, "medium", "Paper cutting: final pattern depends on?", "Folds then cut, then unfold", "Cut first always", "Colour of paper", "Font",
           "Unfold sequentially."),
    ]
    T = "Statement Conclusion & Assumptions"
    q += [
        _c(T, "easy", "A conclusion must?", "Follow from the statement without extra assumption", "Always be a world fact", "Contradict the statement", "Be a proverb",
           "Formal implication."),
        _c(T, "medium", "Implicit assumption is?", "Unstated premise the speaker takes for granted", "A proven theorem", "Always false", "A date",
           "Critical reasoning staple in banking."),
        _c(T, "medium", "Course of action should be?", "Practical and relevant to the problem", "Extreme always", "Unrelated", "Illegal by default",
           "SSC/banking action questions."),
        _c(T, "hard", "Cause–effect: if two events may share a common cause?", "Neither need be cause of the other", "First always causes second", "Second always causes first", "Independent always",
           "Common-cause pattern."),
        _c(T, "easy", "Strengthening an argument means?", "Adding support to the conclusion", "Contradicting it", "Changing the topic", "Deleting the premise",
           "CR strengthen."),
        _c(T, "hard", "If statement is 'All parks should close at 8 pm to reduce crime', a weak assumption is?", "Closing parks is the only possible crime policy in the world", "Some crime occurs after 8", "Parks exist", "Timing can affect crime",
           "Absolute 'only policy' is too strong."),
        _c(T, "medium", "Decision-making in banking exams uses?", "Given rules applied to cases", "Personal opinion", "News channel", "Random pick",
           "Eligibility / conditions sets."),
        _c(T, "easy", "A valid inference is?", "Necessarily true if the statement is true", "Possibly nice", "A slogan", "Opposite of statement",
           "Must-be-true."),
    ]
    return q


REASONING_TOPICS = [
    "Analogies & Classification",
    "Coding-Decoding",
    "Series (Number & Alphabet)",
    "Blood Relations",
    "Direction Sense",
    "Syllogism & Venn Diagrams",
    "Seating & Puzzles",
    "Inequalities",
    "Ranking Ordering & Alphabet Test",
    "Input-Output & Data Sufficiency",
    "Non-Verbal Reasoning",
    "Statement Conclusion & Assumptions",
]
