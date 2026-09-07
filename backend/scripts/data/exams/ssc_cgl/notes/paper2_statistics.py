"""SSC CGL Paper 2 — Statistics study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    chart,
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

PAPER2_STATISTICS_NOTES = {
    "Collection & Presentation of Data": note(
        "Collection & Presentation of Data",
        "Primary/secondary data, sampling ideas, classification, and statistical diagrams.",
        15,
        [
            story(
                "Statistics begins before averages: how data is collected and shown. "
                "SSC asks definitions (primary vs secondary) and which diagram fits which data type."
            ),
            h("Data collection"),
            bullets(
                [
                    "Primary data: collected firsthand by the investigator for the purpose.",
                    "Secondary data: already collected by others (reports, published tables) — check reliability.",
                    "Methods: census vs sample; survey, observation, interview, questionnaire, experiments.",
                    "Attributes (qualitative) vs variables (quantitative); discrete vs continuous.",
                ]
            ),
            h("Classification & presentation"),
            table(
                ["Tool", "Best used for"],
                [
                    ["Textual / tabular", "Precise values; frequency distributions"],
                    ["Bar diagram", "Categorical comparisons"],
                    ["Histogram", "Continuous grouped frequency (adjacent bars)"],
                    ["Frequency polygon / curve", "Distribution shape"],
                    ["Pie / pie diagram", "Parts of a whole (angles ∝ values)"],
                    ["Ogive", "Cumulative frequency (less than / more than)"],
                ],
            ),
            steps(
                [
                    "Identify data type (qualitative/quantitative; discrete/continuous).",
                    "Choose presentation: table for exactness; chart for comparison.",
                    "For grouped data, note class intervals, mid-points, frequencies.",
                    "Cumulative frequency → median/ogive questions later.",
                ],
                title="Workflow",
            ),
            trick(
                "Histogram vs bar",
                "Histogram bars touch (continuous classes); bar charts usually have gaps (categories).",
            ),
            *revise(
                [
                    "Primary vs secondary data",
                    "Discrete vs continuous",
                    "Histogram, pie, ogive uses",
                ]
            ),
        ],
    ),
    "Measures of Central Tendency": note(
        "Measures of Central Tendency — Mean, Median, Mode",
        "Definitions, formulae for raw and grouped data, and when to use which measure.",
        17,
        [
            story(
                "Mean, median, and mode summarise the 'centre'. SSC loves formula application on grouped tables "
                "and conceptual questions on outlier sensitivity."
            ),
            h("Definitions & behaviour"),
            table(
                ["Measure", "Idea", "Outliers"],
                [
                    ["Arithmetic mean", "Balance point; uses all values", "Sensitive"],
                    ["Median", "50% above/below middle value", "Robust"],
                    ["Mode", "Most frequent value", "May be multi-modal"],
                ],
            ),
            h("Formulae"),
            bullets(
                [
                    "Raw mean x̄ = Σx/n; grouped x̄ = Σf x / Σf (x = class mark).",
                    "Step-deviation: x̄ = A + (Σf u / Σf)×h where u=(x−A)/h.",
                    "Median (ungrouped): middle after sorting; for even n, average of two central values.",
                    "Grouped median = L + [(N/2 − cf)/f] × h.",
                    "Grouped mode = L + [(f1 − f0)/(2f1 − f0 − f2)] × h.",
                    "Empirical relation (moderately skewed): Mode ≈ 3 Median − 2 Mean.",
                ]
            ),
            chart(
                "Conceptual pull of mean toward outlier",
                [("Symmetric", 50), ("Right-skew pull", 65), ("Left-skew pull", 35)],
            ),
            trick(
                "Empirical relation",
                "Mode ≈ 3Median − 2Mean is frequently asked — applies to moderately asymmetrical distributions.",
            ),
            callout(
                "Weighted mean: Σwx / Σw — use when values have different importance/weights.",
                "info",
            ),
            *revise(
                [
                    "Grouped mean/median/mode formulae",
                    "Mean sensitive; median robust",
                    "Mode ≈ 3Med − 2Mean",
                ]
            ),
        ],
    ),
    "Measures of Dispersion": note(
        "Measures of Dispersion — Spread of Data",
        "Range, quartile deviation, mean deviation, variance, and standard deviation.",
        17,
        [
            story(
                "Two datasets can share a mean but differ wildly in spread. "
                "Dispersion measures quantify that spread — SD and variance dominate SSC numericals."
            ),
            h("Dispersion toolkit"),
            table(
                ["Measure", "Formula cue"],
                [
                    ["Range", "L − S (largest − smallest)"],
                    ["Quartile deviation", "(Q3 − Q1)/2"],
                    ["Mean deviation", "Average of absolute deviations from mean/median"],
                    ["Variance (σ²)", "Mean of squared deviations from mean"],
                    ["Standard deviation (σ)", "√variance"],
                    ["Coefficient of variation", "(σ/mean)×100 — relative spread"],
                ],
            ),
            bullets(
                [
                    "Population vs sample variance: sample often uses n−1 (check exam convention; many SSC keys use /n for given formula set).",
                    "SD has same units as data; variance has squared units.",
                    "Adding constant to all values: SD unchanged; multiplying by k: SD scales by |k|.",
                    "Combined SD formulae appear in advanced sets — identify sizes n1, n2 and means.",
                ]
            ),
            steps(
                [
                    "Compute mean first for MD/variance/SD.",
                    "Use deviation or step-deviation table for grouped data.",
                    "For CV, ensure mean ≠ 0; compare relative variability across series.",
                    "Interpret: larger SD ⇒ more spread about mean.",
                ],
                title="Computation path",
            ),
            trick(
                "CV for comparison",
                "To compare variability of datasets with different units or means, use coefficient of variation — not raw SD alone.",
            ),
            *revise(
                [
                    "Range, QD, MD, variance, SD",
                    "CV = (σ/mean)×100",
                    "Effect of adding vs multiplying constants on SD",
                ]
            ),
        ],
    ),
    "Correlation & Regression": note(
        "Correlation & Regression — Relationship Between Variables",
        "Scatter, Karl Pearson's r, Spearman's rank, and regression lines.",
        18,
        [
            story(
                "Correlation measures strength/direction of linear association; regression predicts one variable from another. "
                "Do not confuse correlation with causation — a classic theory trap."
            ),
            h("Correlation"),
            bullets(
                [
                    "r lies between −1 and +1; sign shows direction; magnitude shows strength.",
                    "r = +1 perfect positive; r = −1 perfect negative; r = 0 no linear correlation.",
                    "Karl Pearson's coefficient uses covariance/(σx σy).",
                    "Spearman's rank correlation for ranks; handle tie ranks with average ranks.",
                    "Scatter diagram: visual first check of relationship.",
                ]
            ),
            h("Regression"),
            table(
                ["Idea", "Form"],
                [
                    ["Regression of y on x", "y − ȳ = byx (x − x̄)"],
                    ["Regression of x on y", "x − x̄ = bxy (y − ȳ)"],
                    ["Slope byx", "Cov(x,y)/σx² = r (σy/σx)"],
                    ["Slope bxy", "Cov(x,y)/σy² = r (σx/σy)"],
                    ["Identity", "r² = byx × bxy ; |r| = √(byx bxy)"],
                ],
            ),
            callout(
                "Two regression lines coincide iff |r|=1; they are perpendicular in special variance cases — stick to r²=byx bxy for SSC.",
                "info",
            ),
            trick(
                "r² = byx × bxy",
                "If both regression coefficients are given, multiply and take signed square root carefully for r.",
            ),
            *revise(
                [
                    "r ∈ [−1,1]; meaning of sign/magnitude",
                    "Pearson vs Spearman use cases",
                    "byx, bxy and r² = byx bxy",
                ]
            ),
        ],
    ),
    "Probability & Distributions": note(
        "Probability & Distributions — Chance Models",
        "Classical probability, addition/multiplication rules, and binomial/normal cues.",
        18,
        [
            story(
                "Probability in SSC Statistics mixes definition problems with distribution properties. "
                "Write the sample space when unsure — counting beats intuition."
            ),
            h("Probability rules"),
            bullets(
                [
                    "Classical: P(E) = n(E)/n(S) for equally likely outcomes; 0 ≤ P ≤ 1; P(S)=1.",
                    "Complement: P(E') = 1 − P(E).",
                    "Addition: P(A∪B) = P(A)+P(B)−P(A∩B); mutually exclusive ⇒ intersection 0.",
                    "Multiplication: P(A∩B)=P(A)P(B|A); independent ⇒ P(A)P(B).",
                    "Conditional probability P(B|A)=P(A∩B)/P(A).",
                ]
            ),
            h("Distributions (exam-level)"),
            table(
                ["Distribution", "SSC focus"],
                [
                    ["Binomial", "n independent trials; success probability p; mean np; variance npq"],
                    ["Poisson", "Rare events; mean = variance = λ (conceptual)"],
                    ["Normal", "Bell curve; symmetric about mean; mean=median=mode"],
                    ["Standard normal", "Z=(X−μ)/σ ; tables conceptual"],
                ],
            ),
            steps(
                [
                    "Define event in words; list favourable outcomes if finite.",
                    "Check independence / mutual exclusivity before choosing formula.",
                    "For binomial, identify n, p, and required k successes.",
                    "For normal, standardise to Z when mean/SD given.",
                ],
                title="Solve path",
            ),
            trick(
                "Independent vs mutually exclusive",
                "Mutually exclusive events with P>0 cannot be independent. Confusing these is a top trap.",
            ),
            *revise(
                [
                    "Addition & multiplication rules",
                    "Binomial mean np, variance npq",
                    "Normal symmetry; Z=(X−μ)/σ",
                ]
            ),
        ],
    ),
    "Sampling & Hypothesis Testing": note(
        "Sampling & Hypothesis Testing — Inference Basics",
        "Sampling methods, sampling distribution ideas, and hypothesis testing vocabulary.",
        16,
        [
            story(
                "Inference lets us conclude about a population from a sample. "
                "SSC expects method definitions (random, stratified) and hypothesis testing language (H0, H1, Type I/II errors)."
            ),
            h("Sampling"),
            bullets(
                [
                    "Population vs sample; parameter vs statistic.",
                    "Random sampling: each unit equal chance; reduces selection bias.",
                    "Stratified: population divided into strata; sample from each — good for heterogeneous populations.",
                    "Systematic: every k-th unit after random start.",
                    "Cluster sampling: sample clusters then study units inside.",
                    "Sampling error vs non-sampling error (bias, measurement error).",
                ]
            ),
            h("Hypothesis testing core"),
            table(
                ["Term", "Meaning"],
                [
                    ["Null hypothesis H0", "Status quo / no effect statement"],
                    ["Alternative H1", "What we suspect / seek evidence for"],
                    ["Type I error", "Reject H0 when H0 true (false positive)"],
                    ["Type II error", "Fail to reject H0 when false (false negative)"],
                    ["Level of significance α", "Probability tolerance for Type I error"],
                    ["Test statistic / critical region", "Decide reject or not"],
                ],
            ),
            learn_more(
                "t, Z, chi-square names",
                "Recognise test names even if computation is light.",
                [
                    p(
                        "Large-sample mean tests often use Z; small sample with unknown σ may use t; categorical association uses chi-square — match situation to name."
                    ),
                ],
            ),
            trick(
                "Type I vs II memory",
                "Type I = false alarm (reject true H0); Type II = missed detection (keep false H0).",
            ),
            *revise(
                [
                    "Random/stratified/systematic/cluster",
                    "Parameter vs statistic",
                    "H0/H1; Type I/II; α",
                ]
            ),
        ],
    ),
    "Index Numbers & Time Series": note(
        "Index Numbers & Time Series — Tracking Change",
        "Laspeyres, Paasche, Fisher indices, and time-series components.",
        16,
        [
            story(
                "Index numbers compress price/quantity changes into one comparable figure (base=100). "
                "Time series decomposes data into trend, seasonality, cycles, and irregular noise."
            ),
            h("Index numbers"),
            bullets(
                [
                    "Price index shows relative change vs base period.",
                    "Simple aggregative and simple average of price relatives — basic forms.",
                    "Laspeyres: base-year quantities as weights.",
                    "Paasche: current-year quantities as weights.",
                    "Fisher's ideal index: geometric mean of Laspeyres and Paasche.",
                    "Tests of adequacy (time reversal, factor reversal) — Fisher satisfies both (standard textbook claim).",
                ]
            ),
            h("Key formulae cues"),
            table(
                ["Index", "Structure"],
                [
                    ["Laspeyres price", "Σp1q0 / Σp0q0 × 100"],
                    ["Paasche price", "Σp1q1 / Σp0q1 × 100"],
                    ["Fisher", "√(Laspeyres × Paasche)"],
                ],
            ),
            h("Time series"),
            bullets(
                [
                    "Components: Secular trend (T), Seasonal (S), Cyclical (C), Irregular (I).",
                    "Models: additive Y=T+S+C+I ; multiplicative Y=T×S×C×I.",
                    "Trend methods: freehand, semi-averages, moving averages, least squares.",
                    "Seasonal indices adjust for month/quarter patterns.",
                ]
            ),
            trick(
                "Laspeyres vs Paasche weights",
                "Laspeyres → base quantities q0; Paasche → current q1. Mix-ups are the main MCQ trap.",
            ),
            *revise(
                [
                    "Laspeyres, Paasche, Fisher formulae",
                    "Fisher = √(L×P)",
                    "Time series T,S,C,I components",
                ]
            ),
        ],
    ),
}
