"""SSC CGL Paper 1 — English study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    h,
    learn_more,
    note,
    p,
    revise,
    steps,
    story,
    table,
    trick,
)

PAPER1_ENGLISH_NOTES = {
    "Grammar Basics": note(
        "Grammar Basics — Building Blocks for SSC English",
        "Parts of speech, tenses, articles, subject–verb agreement, and modifiers.",
        16,
        [
            story(
                "SSC English grammar is rule-based scoring. Master agreement, tenses, and articles first — "
                "they power error spotting, sentence improvement, and cloze tests."
            ),
            h("Parts of speech & sentence parts"),
            bullets(
                [
                    "Noun, pronoun, adjective, verb, adverb, preposition, conjunction, interjection.",
                    "Subject + predicate; object; complement; phrases vs clauses.",
                    "Finite vs non-finite verbs (infinitive, gerund, participle) — frequent in error spots.",
                ]
            ),
            h("Tenses & agreement"),
            table(
                ["Area", "SSC focus"],
                [
                    ["Tenses", "Form + time marker consistency; perfect vs continuous"],
                    ["S–V agreement", "Singular/plural subject; each/every/neither; collective nouns"],
                    ["Pronouns", "Antecedent agreement; who/whom; reflexive misuse"],
                    ["Articles", "a/an/the; zero article with abstract/generic nouns"],
                    ["Prepositions", "Fixed combinations (interested in, accused of, prefer to)"],
                ],
            ),
            steps(
                [
                    "Identify the main verb and its subject (ignore intervening phrases).",
                    "Check tense against time words (since, for, already, yesterday).",
                    "Scan articles before countable singular nouns.",
                    "Verify preposition after adjectives/verbs using memory pairs.",
                ],
                title="Quick grammar audit",
            ),
            trick(
                "Each / Every / Either / Neither",
                "These take singular verbs: Each of the boys is… — classic SSC trap with plural nouns after 'of'.",
            ),
            callout(
                "Collective nouns (team, jury) may be singular (unit) or plural (members) — prefer singular in SSC unless individuality is stressed.",
                "info",
            ),
            *revise(
                [
                    "S–V agreement with indefinite pronouns",
                    "Article rules before countable nouns",
                    "Common verb–preposition pairs",
                ]
            ),
        ],
    ),
    "Error Spotting & Sentence Improvement": note(
        "Error Spotting & Sentence Improvement",
        "Find the faulty segment or choose the most concise correct rewrite.",
        15,
        [
            story(
                "Error spotting is applied grammar under time pressure. Train a fixed scan order: "
                "agreement → tense → article → preposition → parallelism → idiom."
            ),
            h("High-frequency error zones"),
            bullets(
                [
                    "Subject–verb and noun–pronoun agreement.",
                    "Wrong tense sequence; since/for with perfect tenses.",
                    "Misplaced modifiers; dangling participles.",
                    "Parallelism in lists (to run, to swim, to cycle).",
                    "Adjective/adverb confusion (She writes good → well).",
                    "Redundancy (return back, sufficiently enough).",
                ]
            ),
            h("Sentence improvement mindset"),
            table(
                ["Prefer", "Avoid"],
                [
                    ["Clear, grammatical, concise option", "Wordy or archaic padding"],
                    ["Correct idiom & preposition", "Literal translation from Hindi"],
                    ["Logical modifier placement", "Ambiguous 'only' / 'almost' placement"],
                    ["No error / no improvement", "Changing a correct sentence"],
                ],
            ),
            steps(
                [
                    "Read the full sentence once for meaning.",
                    "Inspect underlined/parts A–D with the scan order above.",
                    "In improvement, compare options against the error type — not against 'sounds nice'.",
                    "If two options seem correct, pick the more concise standard usage.",
                ],
                title="Method",
            ),
            trick(
                "No error is an option",
                "Do not invent faults. If grammar is fine, mark No error — SSC plants clean sentences.",
            ),
            *revise(
                [
                    "Scan order: agreement → tense → article → prep → parallel",
                    "Modifier and parallelism traps",
                    "Redundancy pairs list",
                ]
            ),
        ],
    ),
    "Vocabulary (Synonyms Antonyms)": note(
        "Vocabulary — Synonyms & Antonyms",
        "Root-based learning, context clues, and high-frequency SSC word families.",
        14,
        [
            story(
                "Vocabulary marks are cumulative. Roots, prefixes, and thematic word lists beat random memorisation. "
                "Always test the word in a short sentence before locking a synonym."
            ),
            h("Learning system"),
            bullets(
                [
                    "Prefixes: un-, in-/im-/il-/ir-, dis-, re-, pre-, anti-, mis-.",
                    "Roots: bene (good), mal (bad), dict (say), scrib/script (write), spect (look), port (carry).",
                    "Group synonyms by intensity (like → love → adore) for antonym precision.",
                    "Watch near-synonyms with different usage (historic/historical; economic/economical).",
                ]
            ),
            h("Exam tactics"),
            table(
                ["Tactic", "Why"],
                [
                    ["Eliminate tone mismatch", "Positive word rarely synonyms with negative"],
                    ["Part of speech match", "Noun stem needs noun synonym"],
                    ["Context sentence", "Choose meaning that fits the given line"],
                    ["False friends", "Familiar-looking words with different meanings"],
                ],
            ),
            trick(
                "Antonym via prefix",
                "If options include a clear negative-prefix form of the same root, verify meaning before selecting — sometimes it's a distractor.",
            ),
            learn_more(
                "Daily practice cadence",
                "Small daily sets compound fast.",
                [
                    p(
                        "Do 10 synonym + 10 antonym daily from previous SSC papers; maintain an error notebook of words you miss twice."
                    ),
                ],
            ),
            *revise(
                [
                    "Prefix/root toolkit",
                    "Tone and POS matching",
                    "Confusable pairs (economic/economical etc.)",
                ]
            ),
        ],
    ),
    "Idioms & One Word Substitution": note(
        "Idioms & One-Word Substitution",
        "Fixed expressions and compact definitions that appear every Tier-I paper.",
        14,
        [
            story(
                "Idioms are non-literal — never translate word-by-word. One-word substitutes reward precise definitions "
                "(a person who… / a place where…)."
            ),
            h("Idiom approach"),
            bullets(
                [
                    "Learn idioms in short themes: animals, body parts, colours, time, success/failure.",
                    "Note literal trap options — SSC places them deliberately.",
                    "Examples: break the ice, hit the nail on the head, once in a blue moon, burn the midnight oil.",
                    "Phrasal verbs overlap this area: give up, look after, put off, call off.",
                ]
            ),
            h("One-word substitution families"),
            table(
                ["Family", "Examples"],
                [
                    ["People", "Altruist, misanthrope, pessimist, omnivore"],
                    ["Places", "Apiary, aquarium, arsenal, sanatorium"],
                    ["Government/systems", "Democracy, autocracy, plutocracy, anarchy"],
                    ["Fear/love forms", "Claustrophobia, bibliophile"],
                    ["Killing/death forms", "Regicide, insecticide, suicide"],
                    ["Study/science", "Ornithology, geology, etymology"],
                ],
            ),
            trick(
                "-cracy / -phobia / -ology endings",
                "Greek endings decode many one-word items instantly — learn 15 endings thoroughly.",
            ),
            callout(
                "Gender-marked or outdated terms may appear in older keys — prefer the standard dictionary sense used in SSC keys.",
                "info",
            ),
            *revise(
                [
                    "20 high-frequency idioms with meanings",
                    "People/places/government one-word sets",
                    "Common phrasal verbs",
                ]
            ),
        ],
    ),
    "Voice & Narration": note(
        "Voice & Narration — Active/Passive & Direct/Indirect",
        "Systematic tense–pronoun–time shifts for conversion questions.",
        15,
        [
            story(
                "Voice and narration are mechanical once the charts are memorised. "
                "Mark tense, pronouns, and time words — convert in that order."
            ),
            h("Active ↔ Passive"),
            bullets(
                [
                    "Object of active becomes subject of passive; verb → be + past participle.",
                    "Agent with by (optional if unknown/unimportant).",
                    "Modals: must write → must be written; can do → can be done.",
                    "No passive for intransitive verbs without object (usually).",
                ]
            ),
            h("Direct → Indirect (narration)"),
            table(
                ["Change", "Rule cue"],
                [
                    ["Pronouns", "According to reporting subject/object"],
                    ["Tense backshift", "Present → past; past → past perfect (if reporting verb past)"],
                    ["Time/place", "now→then, today→that day, here→there, tomorrow→the next day"],
                    ["Questions", "if/whether for yes-no; wh-word retained; statement order"],
                    ["Imperatives", "to + verb / not to; requested, ordered, advised"],
                    ["Exclamations", "exclaimed with joy/sorrow that…"],
                ],
            ),
            steps(
                [
                    "Identify reporting verb tense — decide if backshift applies.",
                    "Shift pronouns logically.",
                    "Apply tense and time-word charts.",
                    "Fix conjunction (that/if/wh) and punctuation removal in indirect.",
                ],
                title="Conversion checklist",
            ),
            trick(
                "Universal truths",
                "If the reported speech is a universal truth or habitual fact, tense may remain present even after a past reporting verb — as per standard school keys.",
            ),
            *revise(
                [
                    "be + V3 passive formation",
                    "Backshift table + time word shifts",
                    "Question & imperative narration patterns",
                ]
            ),
        ],
    ),
    "Cloze Test & Para Jumbles": note(
        "Cloze Test & Para Jumbles — Context & Order",
        "Fill coherent blanks and restore paragraph logic with connectors.",
        15,
        [
            story(
                "Cloze tests reward grammar + vocabulary in context. Para jumbles reward discourse logic: "
                "opening statement, connectors, pronoun references, and chronological flow."
            ),
            h("Cloze tactics"),
            bullets(
                [
                    "Read full passage once ignoring blanks for the theme/tone.",
                    "For each blank, decide POS needed (article, preposition, connector, content word).",
                    "Use collocations (make a decision, take a risk) and agreement clues.",
                    "Eliminate options that break tense consistency of the paragraph.",
                ]
            ),
            h("Para jumble signals"),
            table(
                ["Signal", "Use"],
                [
                    ["Opening", "Often general definition / topic sentence; rarely starts with However"],
                    ["Pronouns", "he/she/it/they need prior noun antecedents"],
                    ["Connectors", "however, therefore, meanwhile, for example order ideas"],
                    ["Articles", "a person then the person — indefinite before definite"],
                    ["Chronology", "first, later, finally / dates"],
                ],
            ),
            steps(
                [
                    "Find the opening independent sentence.",
                    "Build mandatory pairs (noun → pronoun; problem → solution).",
                    "Place contrast/result sentences after their setup.",
                    "Verify full flow once; check leftover sentence fits only one slot.",
                ],
                title="Jumble method",
            ),
            trick(
                "Mandatory pairs first",
                "If sentence B refers to 'this policy' introduced in D, then D before B is fixed — resolve pairs before full order.",
            ),
            *revise(
                [
                    "Cloze: POS + collocation + tense",
                    "Opening sentence tests",
                    "Pronoun and connector ordering",
                ]
            ),
        ],
    ),
    "Reading Comprehension": note(
        "Reading Comprehension — Speed with Accuracy",
        "Main idea, inference, tone, and vocabulary-in-context for SSC passages.",
        14,
        [
            story(
                "SSC RC passages are usually factual or mildly argumentative. "
                "Answer from the passage — not from outside knowledge — and beware extreme option language."
            ),
            h("Question types"),
            table(
                ["Type", "Strategy"],
                [
                    ["Main idea / title", "Scope of whole passage, not a detail"],
                    ["Fact detail", "Locate line; match paraphrase carefully"],
                    ["Inference", "Must be true from text; not wild speculation"],
                    ["Tone", "Optimistic, critical, neutral, sarcastic — evidence words"],
                    ["Vocab in context", "Meaning in this sentence, not the rarest dictionary sense"],
                ],
            ),
            steps(
                [
                    "Skim passage for structure (problem–solution, cause–effect, compare).",
                    "Read question; return to relevant portion.",
                    "Predict answer in your own words before seeing options when possible.",
                    "Eliminate extremes (always/never) unless passage is absolute.",
                ],
                title="RC routine",
            ),
            trick(
                "Detail vs main idea",
                "If an option is true but too narrow, it is often a detail trap for a 'primary purpose' question.",
            ),
            callout(
                "For antonym/synonym questions inside RC, use the sentence context first — SSC sometimes picks secondary senses.",
                "info",
            ),
            *revise(
                [
                    "Five RC question types",
                    "Inference = forced by text",
                    "Avoid outside knowledge & extreme options",
                ]
            ),
        ],
    ),
    "Spelling & Fill in the Blanks": note(
        "Spelling & Fill in the Blanks — Accuracy Under Options",
        "High-frequency spelling traps, commonly confused words, and blank-filling using grammar + collocation + logic.",
        20,
        [
            story(
                "Spelling and blanks look 'easy' until options plant a near-twin: receive/recieve, affect/effect, or a blank that fits meaning but breaks preposition. "
                "Train pattern recognition, not last-minute cramming of 5000 words."
            ),
            h("Spelling attack plan"),
            bullets(
                [
                    "Learn trouble families: ie/ei (i before e except after c — with known exceptions), double consonants, -able/-ible, -ance/-ence.",
                    "Watch silent letters (debt, psychology, island) and British/American pairs if both appear.",
                    "Break long words into roots/prefixes/suffixes (un-necessary, mis-spelling).",
                    "Say the word slowly in syllables; many errors are vowel swaps (sepArate, defInItely).",
                ]
            ),
            table(
                ["Trap pair", "Remember"],
                [
                    ["affect / effect", "Affect verb (usually); effect noun (usually)"],
                    ["principal / principle", "Principal = head/main; principle = rule"],
                    ["stationary / stationery", "Stationary = still; stationery = paper"],
                    ["complement / compliment", "Complement completes; compliment praises"],
                    ["desert / dessert", "Dessert has double 's' like sweet"],
                ],
            ),
            h("Fill in the blanks"),
            bullets(
                [
                    "Single blank: grammar first (tense, article, preposition, concord), then meaning.",
                    "Double blanks: ensure both fit collocation AND logic together — eliminate pairwise.",
                    "Connectors: however, moreover, therefore, although — check contrast vs addition vs result.",
                    "Collocations: make a decision, do homework, strong tea, heavy rain — preference over literal translation.",
                ]
            ),
            steps(
                [
                    "Read full sentence; predict POS (noun/verb/adj) before looking at options.",
                    "Strike options that break grammar even if meaning is tempting.",
                    "For spelling, compare letter-by-letter with the form you trust; don't 'feel' too fast.",
                    "Re-read with chosen word — does the sentence sound natural?",
                ],
                title="Routine",
            ),
            trick(
                "Double-blank elimination",
                "If blank-1 forces option A but blank-2 fails with A's partner, discard the whole pair — SSC loves half-fit traps.",
            ),
            callout(
                "Build a personal error notebook of 50 words you miss twice — higher ROI than random word lists.",
                "info",
            ),
            *revise(
                [
                    "ie/ei, -able/-ible, double consonant families",
                    "affect/effect; principal/principle; stationary/stationery",
                    "Grammar first, then collocation for blanks",
                    "Double blanks: test both together",
                ]
            ),
        ],
    ),
}
