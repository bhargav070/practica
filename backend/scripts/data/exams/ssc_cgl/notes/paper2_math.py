"""SSC CGL Paper 2 — Mathematical Abilities study notes."""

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

PAPER2_MATH_NOTES = {
    "Advanced Arithmetic": note(
        "Advanced Arithmetic — Tier-II Intensity",
        "Deeper percentage, ratio, interest, and mixture chains with multi-step SSC framing.",
        18,
        [
            story(
                "Paper 2 Arithmetic reuses Tier-I ideas at higher nesting: successive changes inside partnerships, "
                "mixtures with multiple replacements, and interest with variable rates. Structure the equation before calculating."
            ),
            h("Escalation from Tier-I"),
            bullets(
                [
                    "Multi-stage percentage: salary → tax → expenditure → savings chains.",
                    "Replacement mixtures: quantity removed and replaced repeatedly — geometric leftover formula.",
                    "Variable partnership: capitals change mid-period; split time segments.",
                    "Installments & CI present worth; equal payment problems.",
                    "Race and work combined with efficiency percentages.",
                ]
            ),
            h("High-yield formulae upgrades"),
            table(
                ["Topic", "Advanced cue"],
                [
                    ["Mixture replacement", "Final pure = Initial × (1 − q/Q)^n"],
                    ["Successive %", "Chain multipliers (1±r/100)"],
                    ["Alligation", "Repeated for three-component mixes"],
                    ["CI varying rates", "Multiply year-wise factors"],
                    ["Income–expenditure", "Savings % base clarity (on income)"],
                ],
            ),
            steps(
                [
                    "Translate English to a flowchart of quantities.",
                    "Choose a convenient base (100 or LCM) early.",
                    "Compute segment by segment; avoid one giant expression unless clean.",
                    "Estimate to eliminate options before fine calculation.",
                ],
                title="Tier-II method",
            ),
            trick(
                "Replacement leftover",
                "After n replacements of q from total Q, fraction of original liquid left is (1−q/Q)^n — memorise.",
            ),
            *revise(
                [
                    "Replacement mixture formula",
                    "Segmented partnership timelines",
                    "CI year-wise multiplication",
                ]
            ),
        ],
    ),
    "Advanced Algebra": note(
        "Advanced Algebra — Equations & Progressions",
        "Quadratics, inequalities sense, sequences, and algebraic word models for Paper 2.",
        17,
        [
            story(
                "Paper 2 Algebra pushes beyond simple identities into quadratic applications, "
                "AP/GP sums, and careful domain awareness (denominators, square roots)."
            ),
            h("Equations & expressions"),
            bullets(
                [
                    "Quadratic roots: nature via discriminant; forming equation from roots.",
                    "Cubic cues: a³+b³+c³−3abc = (a+b+c)(…); if a+b+c=0 then a³+b³+c³=3abc.",
                    "Inequalities: multiply by negative flips sign; watch absolute values.",
                    "Max/min of quadratics via vertex or completing square (basic).",
                ]
            ),
            h("Sequences"),
            table(
                ["Progression", "Key formulae"],
                [
                    ["AP", "nth term a+(n−1)d; Sn = n/2 [2a+(n−1)d]"],
                    ["GP", "nth term ar^(n−1); Sn = a(r^n−1)/(r−1) (r≠1)"],
                    ["HP", "Reciprocals in AP"],
                    ["Special sums", "Σn = n(n+1)/2; Σn² = n(n+1)(2n+1)/6"],
                ],
            ),
            trick(
                "a+b+c=0 cube identity",
                "If a+b+c=0, then a³+b³+c³=3abc — frequent SSC algebraic shortcut.",
            ),
            callout(
                "When options are roots, Vieta checks (sum/product) are faster than solving fully.",
                "info",
            ),
            *revise(
                [
                    "Discriminant & Vieta",
                    "AP/GP nth term and sums",
                    "a+b+c=0 ⇒ a³+b³+c³=3abc",
                ]
            ),
        ],
    ),
    "Advanced Geometry & Mensuration": note(
        "Advanced Geometry & Mensuration — Paper 2",
        "Circle theorems depth, similar triangles applications, and composite solid figures.",
        19,
        [
            story(
                "Tier-II Geometry adds composite figures, frustum, and theorem chaining. "
                "Label lengths on a diagram every time — mental geometry causes avoidable errors."
            ),
            h("Geometry depth"),
            bullets(
                [
                    "Similar triangles: ratio of areas = square of side ratio.",
                    "Circle: intersecting chords, secant-tangent theorem (power of point).",
                    "Coordinate geometry basics: distance, section formula, area of triangle with vertices.",
                    "Polygon diagonals n(n−3)/2; centre/centroid/incentre/circumcentre distinctions.",
                ]
            ),
            h("Mensuration upgrades"),
            table(
                ["Solid", "Formula cue"],
                [
                    ["Frustum of cone", "V = (πh/3)(R²+Rr+r²); slant & CSA with (R+r)l"],
                    ["Prism / pyramid", "V = base area × height; pyramid ×1/3"],
                    ["Composite solids", "Add/subtract volumes; watch shared faces in surface area"],
                    ["Hollow cylinder/sphere", "Outer − inner volumes; thickness involved"],
                ],
            ),
            steps(
                [
                    "Sketch and mark known lengths/angles.",
                    "Decide theorem (similarity, Pythagoras, circle power).",
                    "For solids, identify whether question asks lateral, total surface, or volume.",
                    "Keep π symbolic until the end when it cancels.",
                ],
                title="Solve discipline",
            ),
            trick(
                "Area scale factor",
                "If sides scale by k, areas scale by k² and volumes by k³ — useful in similar figure DI-style geometry.",
            ),
            *revise(
                [
                    "Similar triangles area ratios",
                    "Frustum volume formula",
                    "Composite surface-area pitfalls",
                ]
            ),
        ],
    ),
    "Trigonometry & Heights Distances": note(
        "Trigonometry & Heights–Distances — Extended",
        "Identities practice plus multi-step elevation/depression geometries.",
        16,
        [
            story(
                "Paper 2 height–distance often uses two observers, two angles, or a moving object. "
                "Draw one clear figure; define h and d once; use tan for ground distances."
            ),
            h("Identity & equation practice"),
            bullets(
                [
                    "sin(A±B), cos(A±B), tan(A±B) — standard expansions for simplification.",
                    "Double angle: sin2A=2sinA cosA; cos2A=cos²A−sin²A=2cos²A−1=1−2sin²A.",
                    "Maximum of a sinθ + b cosθ is √(a²+b²).",
                    "Solve simple trig equations in [0°, 90°] relevant to SSC.",
                ]
            ),
            h("Heights & distances patterns"),
            table(
                ["Setup", "Approach"],
                [
                    ["Single elevation", "tanθ = h/d"],
                    ["Two angles from one point", "Building with top & bottom angles"],
                    ["Two points on ground", "Eliminate h between two tan equations"],
                    ["Depression from tower", "Same tan geometry mirrored"],
                    ["Moving towards object", "Distance change ↔ angle change"],
                ],
            ),
            trick(
                "Complementary angles",
                "If elevation from A is α and from B is 90°−α style pairs appear, look for tan cot product = 1 shortcuts.",
            ),
            *revise(
                [
                    "Compound & double angle formulae",
                    "√(a²+b²) max amplitude",
                    "Two-angle height elimination method",
                ]
            ),
        ],
    ),
    "Data Interpretation Advanced": note(
        "Data Interpretation Advanced — Multi-set Analysis",
        "Combined graphs, missing data, and heavier arithmetic for Tier-II DI.",
        16,
        [
            story(
                "Advanced DI stacks two charts or hides totals. Build a working table, compute derived columns once, "
                "and watch percentage-base shifts across questions."
            ),
            h("Complexity patterns"),
            bullets(
                [
                    "Double bar + table combo; radar rarely — mostly bar/line/pie/caselet.",
                    "Missing values recoverable from totals and percentages.",
                    "Questions on 'approximately' — use intelligent rounding.",
                    "Data sufficiency flavour rare but logical reading still critical.",
                ]
            ),
            h("Calculation accelerators"),
            table(
                ["Technique", "Use"],
                [
                    ["Common totals", "Compute once per set"],
                    ["Fraction shortcuts", "Compare a/b vs c/d by cross multiply"],
                    ["% → fraction", "12.5%=1/8 etc. for speed"],
                    ["Option gating", "Compute range first"],
                ],
            ),
            steps(
                [
                    "Annotate chart with computed totals/%.",
                    "Read all set questions skim-wise to see reusable values.",
                    "Solve easy comparison Qs first for momentum.",
                    "Re-check units (crore vs lakh) before final click.",
                ],
                title="Set strategy",
            ),
            trick(
                "Base shift trap",
                "A 20% rise then 20% fall is not back to original — DI options exploit this on 'net effect' questions.",
            ),
            *revise(
                [
                    "Recover missing cells from totals",
                    "Reusable column calculations",
                    "Cross-multiply comparisons",
                ]
            ),
        ],
    ),
    "Elementary Statistics": note(
        "Elementary Statistics — For Mathematical Abilities",
        "Mean, median, mode, range, and basic graph reading inside Quant Paper 2.",
        14,
        [
            story(
                "Elementary statistics in the Math module stays computational: averages of raw/grouped data, "
                "median/mode formulae, and interpreting histograms or ogives at a basic level."
            ),
            h("Central tendency"),
            table(
                ["Measure", "Formula / idea"],
                [
                    ["Arithmetic mean (raw)", "Σx / n"],
                    ["Mean (grouped)", "Σf x / Σf (x class mark)"],
                    ["Median (raw)", "Middle value after sorting"],
                    ["Median (grouped)", "L + [(N/2 − cf)/f] × h"],
                    ["Mode (grouped)", "L + [(f1−f0)/(2f1−f0−f2)] × h"],
                    ["Range", "Max − Min"],
                ],
            ),
            bullets(
                [
                    "For qualitative feel: mean uses all data; median resists outliers; mode = most frequent.",
                    "Assumed mean / step-deviation methods speed grouped mean.",
                    "Bar, histogram, pie, frequency polygon — know what each displays.",
                ]
            ),
            callout(
                "This topic overlaps Paper 2 Statistics module but stays lighter here — focus on computation accuracy.",
                "info",
            ),
            learn_more(
                "Quartiles cue",
                "Occasional questions on Q1/Q3.",
                [
                    p("Median splits 50%; quartiles split 25%/75% positions — use ordered data or cumulative frequency logic."),
                ],
            ),
            *revise(
                [
                    "Grouped mean/median/mode formulae",
                    "Mean vs median vs mode behaviour",
                    "Range and basic chart types",
                ]
            ),
        ],
    ),
}
