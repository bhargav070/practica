"""SSC CGL Paper 2 — Reasoning study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    h,
    note,
    revise,
    steps,
    story,
    table,
    trick,
)

PAPER2_REASONING_NOTES = {
    "Advanced Verbal Reasoning": note(
        "Advanced Verbal Reasoning — Tier-II Verbal Sets",
        "Harder coding, input-output, and multi-statement logical verbal problems.",
        16,
        [
            story(
                "Paper 2 verbal reasoning lengthens the chain: input-output machine problems, "
                "multi-step coding, and denser syllogism/statement sets. Document each step — do not jump."
            ),
            h("Input–output machines"),
            bullets(
                [
                    "Observe how words/numbers rearrange each step (alphabetical, reverse, +1 on letters).",
                    "Number ops often: arrange ascending, digit sum, +1/−1 alternately.",
                    "Track whether words and numbers follow independent rules.",
                    "Last step is usually fully sorted — work backwards if stuck.",
                ]
            ),
            h("Advanced coding & verbal"),
            table(
                ["Type", "Upgrade from Tier-I"],
                [
                    ["Coding", "Conditional + matrix + sentence mixed"],
                    ["Syllogism", "More statements; possibility heavy"],
                    ["Inequalities", "Coded inequalities (A@B means A≥B etc.)"],
                    ["Data arrangement verbal", "Longer attribute sets"],
                ],
            ),
            steps(
                [
                    "For input-output, write step 1 and step 2 fully; generalise the rule.",
                    "Apply the rule forward to the asked step only.",
                    "For coded inequalities, decode to ≥, ≤, >, <, = then check conclusions.",
                    "Eliminate conclusions that need combining incompatible inequalities.",
                ],
                title="Workflow",
            ),
            trick(
                "Coded inequality either-or",
                "When neither conclusion is definite but together they cover complementary relations, check either-or conditions carefully.",
            ),
            *revise(
                [
                    "Input-output independent word/number rules",
                    "Coded inequality decoding",
                    "Possibility syllogisms under time pressure",
                ]
            ),
        ],
    ),
    "Advanced Non-Verbal": note(
        "Advanced Non-Verbal — Complex Figure Logic",
        "Multi-rule figure series, mirror-rotation mixes, and cube/dice spatial sets.",
        14,
        [
            story(
                "Advanced non-verbal stacks two transformations at once (rotate + change shading). "
                "Isolate each attribute: shape count, orientation, shading, position."
            ),
            h("Attribute tracking"),
            bullets(
                [
                    "Count sides/lines/closed regions across the series.",
                    "Track a marker (arrow tip, shaded cell) through rotations.",
                    "Mirror then rotate ≠ rotate then mirror — order matters; test both if needed.",
                    "Paper folding with multiple punches: use symmetry axes.",
                ]
            ),
            h("Cubes & dice advanced"),
            table(
                ["Idea", "Rule"],
                [
                    ["Opposite faces", "Never share an edge"],
                    ["Standard dice", "Opposite sum 7 if specified"],
                    ["Unfolded nets", "Validate which faces become opposite"],
                    ["Painted cube puzzles", "Classify by painted faces 0–3"],
                ],
            ),
            trick(
                "Painted cube formula set",
                "n×n×n cube: 1-face = 6(n−2)²; 2-face = 12(n−2); 3-face = 8; 0-face = (n−2)³ for n>1.",
            ),
            callout(
                "When options look similar, compare one attribute at a time from left to right.",
                "info",
            ),
            *revise(
                [
                    "Multi-attribute series method",
                    "Dice opposite-face rule",
                    "Painted cube counts",
                ]
            ),
        ],
    ),
    "Critical Reasoning": note(
        "Critical Reasoning — Assumptions, Strengthen, Weaken",
        "Argument structure skills for advanced statement-based reasoning.",
        15,
        [
            story(
                "Critical reasoning treats every paragraph as claim + evidence. "
                "Your job is to test the hidden bridge (assumption) or find what would make the claim stronger/weaker."
            ),
            h("Argument anatomy"),
            bullets(
                [
                    "Premise: given reasons/evidence.",
                    "Conclusion: what the author wants you to accept.",
                    "Assumption: unstated necessary link.",
                    "Inference: must-be-true given the text.",
                ]
            ),
            h("Question tasks"),
            table(
                ["Task", "Correct option does…"],
                [
                    ["Strengthen", "Adds support to the conclusion's logic"],
                    ["Weaken", "Breaks the assumption or offers counter-evidence"],
                    ["Assumption", "Necessary for conclusion; negation test works"],
                    ["Course of action", "Practical, relevant, addresses cause"],
                    ["Cause–effect", "Correctly assigns causal direction"],
                ],
            ),
            steps(
                [
                    "Bracket the conclusion in one short line.",
                    "List premises; spot the jump to conclusion.",
                    "For strengthen/weaken, attack/support that jump.",
                    "Reject options that are true but irrelevant.",
                ],
                title="CR process",
            ),
            trick(
                "Relevance filter",
                "Half the wrong options are off-topic truths. Ask: does this change the argument's bridge?",
            ),
            *revise(
                [
                    "Premise vs conclusion vs assumption",
                    "Negation test for assumptions",
                    "Strengthen/weaken relevance",
                ]
            ),
        ],
    ),
    "Complex Puzzles": note(
        "Complex Puzzles — Multi-Variable Sets",
        "Floor, month, blood-relation hybrids, and circular+attribute monsters.",
        18,
        [
            story(
                "Complex puzzles are endurance logic. Build a grid, place definite clues, "
                "and maintain at most two parallel cases. Panic creates third cases — avoid that."
            ),
            h("Puzzle genres in Paper 2"),
            bullets(
                [
                    "Floors + flat + colour + profession blends.",
                    "Months/dates scheduling with multiple attributes.",
                    "Circular seating with blood relations or companies.",
                    "Box stacks with conditions on above/below and colours.",
                ]
            ),
            h("Grid technique"),
            table(
                ["Move", "Why"],
                [
                    ["Draw table early", "Rows = positions; columns = attributes"],
                    ["Mark × impossibles", "Prevents illegal fills"],
                    ["Use direct clues first", "Anchors the grid"],
                    ["Case-split sparingly", "Two diagrams max"],
                    ["Negative clues", "Often decide between two cases"],
                ],
            ),
            steps(
                [
                    "List attributes and slots; create empty grid.",
                    "Fill 100% sure cells from direct statements.",
                    "Chain 'A is above B who likes X' style clues.",
                    "When stuck, pick a binary clue and open two cases.",
                    "Answer only after grid is unique (or uniquely determined for that Q).",
                ],
                title="Standard attack",
            ),
            trick(
                "Deferred questions",
                "In a 5-question puzzle set, skip Q1 if it needs the full solve — sometimes Q2–Q3 force the arrangement faster.",
            ),
            *revise(
                [
                    "Grid with × marks",
                    "Definite clues before cases",
                    "Hybrid seating + relation order (seat first)",
                ]
            ),
        ],
    ),
}
