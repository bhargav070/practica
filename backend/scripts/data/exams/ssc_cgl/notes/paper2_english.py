"""SSC CGL Paper 2 — English study notes."""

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

PAPER2_ENGLISH_NOTES = {
    "Advanced Grammar": note(
        "Advanced Grammar — Tier-II Precision",
        "Finer agreement, conditionals, reported speech edge cases, and parallelism.",
        16,
        [
            story(
                "Paper 2 English grammar tests edge cases: mixed conditionals, tense in complex sentences, "
                "and subtle subject–verb traps with intervening phrases."
            ),
            h("Advanced agreement & modifiers"),
            bullets(
                [
                    "Subjects with along with / as well as / together with — verb follows the first subject.",
                    "Neither…nor / either…or — verb agrees with nearer subject.",
                    "Many a + singular noun + singular verb; a number of (plural) vs the number of (singular).",
                    "Misplaced only/almost/nearly — place beside the word limited.",
                ]
            ),
            h("Conditionals & non-finites"),
            table(
                ["Type", "Pattern"],
                [
                    ["Zero", "If + present, present (facts)"],
                    ["First", "If + present, will/can + V1"],
                    ["Second", "If + past, would + V1"],
                    ["Third", "If + past perfect, would have + V3"],
                    ["Wish / as if", "Often unreal past forms"],
                ],
            ),
            bullets(
                [
                    "Gerunds as subjects take singular verbs (Swimming is…).",
                    "Participle clauses must attach to the correct noun (dangling risk).",
                    "Subjunctive traces: It is essential that he go… (formal keys).",
                ]
            ),
            trick(
                "a number vs the number",
                "A number of students are… / The number of students is… — memorise this pair.",
            ),
            *revise(
                [
                    "Nearer-subject rule for either/nor",
                    "Four conditional patterns",
                    "Dangling participle check",
                ]
            ),
        ],
    ),
    "Advanced Vocabulary": note(
        "Advanced Vocabulary — Nuance & Usage",
        "Confusables, phrasal verbs, and register-appropriate word choice.",
        14,
        [
            story(
                "Tier-II vocabulary asks for finer shades: affect/effect, imply/infer, historic/historical, "
                "and phrasal verbs that change meaning with the particle."
            ),
            h("Confusable pairs"),
            table(
                ["Pair", "Distinction"],
                [
                    ["affect / effect", "verb influence / noun result (effect also verb 'bring about')"],
                    ["imply / infer", "speaker hints / listener concludes"],
                    ["principal / principle", "chief or head / rule"],
                    ["complement / compliment", "complete / praise"],
                    ["continuous / continual", "without break / recurring frequently"],
                    ["economic / economical", "of economy / thrifty"],
                ],
            ),
            bullets(
                [
                    "Build phrasal verb families: put (put off, put up with, put out), look, give, take, call.",
                    "Learn words with mandatory prepositions (devoid of, keen on, oblivious to).",
                    "Tone: formal exam English prefers precise Latinate words when options demand.",
                ]
            ),
            learn_more(
                "Word list strategy",
                "Quality over volume.",
                [
                    p(
                        "Maintain a personal list of 300 confusables + 200 phrasal verbs from previous SSC Tier-II papers; revise with self-made cloze lines."
                    ),
                ],
            ),
            trick(
                "Particle changes meaning",
                "Look up ≠ look after ≠ look into — never invent meaning from the verb alone.",
            ),
            *revise(
                [
                    "Six confusable pairs above",
                    "Phrasal verb families put/look/give",
                    "Adjective–preposition collocations",
                ]
            ),
        ],
    ),
    "Passage & Cloze Advanced": note(
        "Passage & Cloze Advanced — Dense Texts",
        "Longer RCs and tighter cloze logic for Paper 2 English.",
        15,
        [
            story(
                "Advanced passages may be denser editorials or factual reports. "
                "Cloze blanks increasingly test connectors and discourse markers, not just articles."
            ),
            h("Advanced RC skills"),
            bullets(
                [
                    "Map paragraph function: intro, evidence, counter, conclusion.",
                    "Author's attitude vs stated facts — separate carefully.",
                    "Inference questions: stay one small step from the text.",
                    "Title questions: breadth that covers all paragraphs.",
                ]
            ),
            h("Advanced cloze cues"),
            table(
                ["Blank type", "Clues"],
                [
                    ["Discourse marker", "however, moreover, nevertheless, therefore"],
                    ["Referential", "this/such/these pointing back"],
                    ["Collocation", "verb–noun fixed pairs"],
                    ["Logic", "cause/effect consistency across sentences"],
                ],
            ),
            steps(
                [
                    "Skim for thesis; note tone words.",
                    "Answer global questions after local detail questions (or vice versa if stuck).",
                    "In cloze, fill connector blanks first — they reveal structure.",
                    "Re-read completed cloze for coherence once.",
                ],
                title="Approach",
            ),
            callout(
                "Do not let outside opinions on the topic override the author's stated view.",
                "warning",
            ),
            *revise(
                [
                    "Paragraph function mapping",
                    "Discourse markers list",
                    "Inference = small step only",
                ]
            ),
        ],
    ),
    "Sentence Rearrangement": note(
        "Sentence Rearrangement — Coherent Paragraph Building",
        "Order sentences into a meaningful paragraph using logic and cohesion devices.",
        14,
        [
            story(
                "Sentence rearrangement (para jumbles) in Paper 2 can involve longer sentences. "
                "Hunt opening lines, mandatory pairs, and exit sentences that conclude."
            ),
            h("Ordering toolkit"),
            bullets(
                [
                    "Opening: broad topic sentence; avoids pronouns without antecedents.",
                    "Mandatory pairs: definition → example; problem → solution; full name → short name.",
                    "Transitions: but/however signal contrast after a claim.",
                    "Closing: summary, result, or future implication — rarely introduces new entity.",
                ]
            ),
            h("Cohesion checks"),
            table(
                ["Device", "Ordering hint"],
                [
                    ["Pronoun reference", "Noun before pronoun"],
                    ["Article shift", "a/an before the for same noun"],
                    ["Chronology", "earlier dates/events first"],
                    ["Demonstratives", "this/that need prior idea"],
                ],
            ),
            steps(
                [
                    "Identify opener candidates; eliminate those with however/therefore.",
                    "Lock mandatory pairs.",
                    "Place contrast and result sentences.",
                    "Validate full paragraph aloud (silently) for flow.",
                ],
                title="Method",
            ),
            trick(
                "Acronym & expansion",
                "If one sentence has 'World Health Organization' and another 'WHO', expansion usually comes first.",
            ),
            *revise(
                [
                    "Opening sentence filters",
                    "Mandatory pair types",
                    "Article and pronoun cohesion",
                ]
            ),
        ],
    ),
}
