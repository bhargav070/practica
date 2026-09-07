"""SSC CGL Paper 1 — Quantitative Aptitude study notes."""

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

PAPER1_QUANT_NOTES = {
    "Number System & Simplification": note(
        "Number System & Simplification — Foundations",
        "Divisibility, LCM/HCF, remainders, BODMAS, and surds — the Tier-I arithmetic base.",
        18,
        [
            story(
                "Almost every Quant paper starts by testing clean number sense. "
                "If divisibility, LCM/HCF, and BODMAS are automatic, you free time for DI and Geometry."
            ),
            h("Number types & divisibility"),
            bullets(
                [
                    "Natural, whole, integers, rational, irrational; prime vs composite.",
                    "Divisibility: 2 (even), 3 (digit sum), 4 (last 2 digits), 5 (0/5), 8 (last 3), 9 (digit sum), 11 (alternating sum).",
                    "Even × odd = even; odd × odd = odd — parity shortcuts in options.",
                ]
            ),
            h("HCF, LCM & remainders"),
            table(
                ["Rule", "Formula / idea"],
                [
                    ["Product link", "HCF(a,b) × LCM(a,b) = a × b (two numbers)"],
                    ["HCF", "Greatest number dividing both"],
                    ["LCM", "Least number divisible by both"],
                    ["Division algorithm", "Dividend = Divisor × Quotient + Remainder"],
                    ["(a+b) rem", "Remainders add/multiply then reduce mod divisor"],
                ],
            ),
            h("Simplification"),
            steps(
                [
                    "Apply BODMAS/BIDMAS: Brackets → Orders (powers/roots) → Division/Multiplication → Addition/Subtraction.",
                    "Simplify inside vinculum / brackets first; convert mixed fractions.",
                    "For surds: rationalise denominators; use (√a−√b)(√a+√b)=a−b.",
                    "Use approximation only when options are widely spaced.",
                ],
            ),
            trick(
                "Digital root for checks",
                "Digit sum (mod 9) can quickly reject impossible options in large multiplications — not a full proof, but a filter.",
            ),
            callout(
                "0 is even; 1 is not a prime. These two facts kill many 'clever' traps.",
                "warning",
            ),
            *revise(
                [
                    "Divisibility tests 2–11",
                    "HCF×LCM=product for two numbers",
                    "BODMAS + surd rationalisation",
                ]
            ),
        ],
    ),
    "Percentage Ratio Average": note(
        "Percentage, Ratio & Average — Linked Trio",
        "Convert fluently among %, fractions, and ratios; handle weighted averages.",
        16,
        [
            story(
                "Percentage, ratio, and average are one family. SSC twists them into successive percentage changes, "
                "allegation mixtures, and weighted means — all solvable with fraction fluency."
            ),
            h("Percentage toolkit"),
            bullets(
                [
                    "x% of N = (x/100)×N; express % as fractions (12½%=1/8, 16⅔%=1/6, 37½%=3/8).",
                    "Successive changes a% then b%: net = a + b + (ab)/100 (signs matter).",
                    "If A is r% more than B, B is [r/(100+r)]×100% less than A — not r% less.",
                    "Population/salary growth: A(1±r/100)^n.",
                ]
            ),
            h("Ratio & proportion"),
            table(
                ["Idea", "Form"],
                [
                    ["Ratio a:b", "a/b in lowest terms"],
                    ["Proportion", "a:b = c:d ⇒ ad=bc"],
                    ["Componendo/dividendo", "Useful algebraic rearrangements"],
                    ["Partnership link", "Profit share ∝ capital × time"],
                ],
            ),
            h("Averages"),
            bullets(
                [
                    "Average = sum/n; sum = average × n.",
                    "Weighted average: (w1x1 + w2x2)/(w1+w2).",
                    "If average of n numbers is A and one number x replaced by y, new avg shifts by (y−x)/n.",
                    "Allegation: mixture ratio for cheaper/dearer priced ingredients.",
                ]
            ),
            trick(
                "Successive % sign care",
                "+10% then −10% is NOT zero change: net = −1%. Memorise the ab/100 cross term.",
            ),
            *revise(
                [
                    "Successive % formula with signs",
                    "A is r% more ⇒ reverse % less formula",
                    "Weighted average & allegation",
                ]
            ),
        ],
    ),
    "Profit Loss & Discount": note(
        "Profit, Loss & Discount — Marked Price Logic",
        "CP, SP, MP, discount chains, and dishonest dealer tricks.",
        15,
        [
            story(
                "Shop arithmetic is pure definition discipline. Write CP as 100 whenever possible, "
                "and never confuse discount (on MP) with profit (on CP)."
            ),
            h("Core formulae"),
            table(
                ["Quantity", "Formula"],
                [
                    ["Profit %", "(SP−CP)/CP × 100"],
                    ["Loss %", "(CP−SP)/CP × 100"],
                    ["SP", "CP × (100±P%)/100"],
                    ["Discount %", "(MP−SP)/MP × 100"],
                    ["SP from MP", "MP × (100−D%)/100"],
                ],
            ),
            bullets(
                [
                    "Successive discounts d1, d2: net discount = d1 + d2 − (d1 d2)/100.",
                    "If profit % and discount % both given with MP, relate MP↔CP via SP bridge.",
                    "False weight: if dealer uses false balance, effective profit rises — compute using true vs false quantity.",
                    "Marked above CP by m% and discount d%: net gain ≈ m−d−(md)/100 (on CP base carefully).",
                ]
            ),
            steps(
                [
                    "Identify what is given: CP, SP, MP, profit%, discount%.",
                    "Choose base 100 for CP or MP — whichever yields fewer steps.",
                    "Connect through SP if both profit and discount appear.",
                    "For false weight, compute CP of true quantity vs SP charged for false quantity.",
                ],
                title="Solve path",
            ),
            trick(
                "Two discounts ≠ sum",
                "20% + 10% successive ≠ 30%; use product formula. Same structure as successive percentages.",
            ),
            *revise(
                [
                    "Profit/loss on CP; discount on MP",
                    "Successive discount formula",
                    "False weight effective gain",
                ]
            ),
        ],
    ),
    "SI CI & Partnership": note(
        "SI, CI & Partnership — Money Growth",
        "Simple vs compound interest, difference shortcuts, and capital–time partnerships.",
        16,
        [
            story(
                "Interest questions reward formula memory plus 'difference SI vs CI' identities. "
                "Partnership is ratio of (capital × time) — keep units consistent (months)."
            ),
            h("Simple & compound interest"),
            table(
                ["Concept", "Formula"],
                [
                    ["SI", "(P × R × T)/100"],
                    ["Amount (SI)", "P + SI"],
                    ["CI annual", "A = P(1+R/100)^T ; CI = A−P"],
                    ["CI half-yearly", "Rate/2 for 2T periods (standard)"],
                    ["CI−SI (2 yrs)", "P(R/100)^2"],
                    ["CI−SI (3 yrs)", "P(R/100)^2 × (3 + R/100)"],
                ],
            ),
            bullets(
                [
                    "If rate or time missing, set up equation from amount or difference.",
                    "Population/depreciation often mirror CI growth/decay.",
                    "For equal instalments under CI, use present worth of each instalment.",
                ]
            ),
            h("Partnership"),
            bullets(
                [
                    "Profit share ∝ capital × time.",
                    "If A invests for 12 months and B joins later, weight B's months carefully.",
                    "Sleeping vs working partner: extra % for work is taken first, remainder by capital ratio (as per problem).",
                ]
            ),
            trick(
                "2-year CI−SI",
                "Difference for 2 years is P(R/100)^2 — fastest SSC identity. Use it to find P or R directly.",
            ),
            *revise(
                [
                    "SI formula; CI amount formula",
                    "CI−SI 2-year and 3-year identities",
                    "Partnership ∝ capital × time",
                ]
            ),
        ],
    ),
    "Time Work & Pipes": note(
        "Time & Work, Pipes & Cisterns",
        "One-day work method, combined rates, and inlet/outlet pipes.",
        15,
        [
            story(
                "Work problems become easy when everyone is a rate: fraction of work per day. "
                "Pipes are the same idea with +inlet and −outlet."
            ),
            h("Work fundamentals"),
            bullets(
                [
                    "If A finishes in a days, A's 1-day work = 1/a.",
                    "A+B together: 1/a + 1/b per day; time = 1/(1/a+1/b).",
                    "Man-day: work = men × days × hours (efficiency constant).",
                    "If A is twice as efficient as B, A:B rates = 2:1 and times = 1:2.",
                ]
            ),
            h("Pipes & cisterns"),
            table(
                ["Situation", "Rate"],
                [
                    ["Inlet fills in x hours", "+1/x tank per hour"],
                    ["Outlet empties in y hours", "−1/y tank per hour"],
                    ["Both open", "1/x − 1/y (if outlet)"],
                    ["Leak with filler", "Net rate after adding leak negative term"],
                ],
            ),
            steps(
                [
                    "Convert all to one-day (or one-hour) work.",
                    "Add rates for people working together; subtract for opposite pipes.",
                    "For 'A leaves after k days', compute remaining work then assign to others.",
                    "LCM method: take LCM of days as total work units for integer arithmetic.",
                ],
                title="Method",
            ),
            trick(
                "LCM as total work",
                "If days are 12 and 18, take work = 36 units; rates 3 and 2 units/day — avoids fractions.",
            ),
            *revise(
                [
                    "1/a + 1/b combined work",
                    "Efficiency ∝ 1/time",
                    "Inlet positive, outlet negative rates",
                ]
            ),
        ],
    ),
    "Time Speed Distance": note(
        "Time, Speed & Distance — Motion Suite",
        "Average speed, relative speed, trains, boats, and circular tracks.",
        17,
        [
            story(
                "Motion problems share one equation: Distance = Speed × Time. "
                "Relative speed and unit conversion (km/h ↔ m/s) are where marks are won or lost."
            ),
            h("Core conversions & averages"),
            bullets(
                [
                    "km/h → m/s: multiply by 5/18; m/s → km/h: multiply by 18/5.",
                    "Average speed for equal distances at v1, v2: 2v1v2/(v1+v2) (harmonic).",
                    "Average speed unequal distances: total distance / total time — never arithmetic mean of speeds blindly.",
                ]
            ),
            h("Trains, boats, relative motion"),
            table(
                ["Case", "Formula cue"],
                [
                    ["Train length L passes pole", "T = L/v"],
                    ["Train passes platform length P", "T = (L+P)/v"],
                    ["Two trains opposite", "Relative speed = v1+v2"],
                    ["Two trains same direction", "Relative speed = |v1−v2|"],
                    ["Downstream", "u+v (boat + stream)"],
                    ["Upstream", "u−v"],
                    ["Boat in still water u", "u = (down + up)/2; stream = (down − up)/2"],
                ],
            ),
            trick(
                "Meeting on opposite paths",
                "If A and B start toward each other, relative speed adds; time to meet = distance/(v1+v2).",
            ),
            learn_more(
                "Races & circular tracks",
                "When they meet again or gain a round.",
                [
                    p(
                        "On a circular track, time between meetings = circumference / relative speed "
                        "(add if opposite, subtract if same direction)."
                    ),
                ],
            ),
            *revise(
                [
                    "5/18 and 18/5 conversions",
                    "Harmonic mean for equal distances",
                    "Train lengths; up/down stream pair",
                ]
            ),
        ],
    ),
    "Algebra": note(
        "Algebra — Identities & Equations for Tier-I",
        "Identities, linear/quadratic equations, and algebraic simplifications.",
        16,
        [
            story(
                "SSC Algebra is identity-driven. Recognise (a±b)², a³±b³, and (a+b+c)² shapes quickly, "
                "and treat word problems as linear equations in one or two variables."
            ),
            h("Must-know identities"),
            table(
                ["Identity", "Expansion"],
                [
                    ["(a+b)²", "a² + 2ab + b²"],
                    ["(a−b)²", "a² − 2ab + b²"],
                    ["a² − b²", "(a−b)(a+b)"],
                    ["(a+b)³", "a³ + b³ + 3ab(a+b)"],
                    ["a³ + b³", "(a+b)(a² − ab + b²)"],
                    ["a³ − b³", "(a−b)(a² + ab + b²)"],
                    ["(a+b+c)²", "a²+b²+c² + 2(ab+bc+ca)"],
                ],
            ),
            bullets(
                [
                    "Linear equation: ax+b=0 ⇒ x=−b/a.",
                    "Quadratic ax²+bx+c=0: discriminant D=b²−4ac; roots (−b±√D)/(2a).",
                    "Sum of roots = −b/a; product = c/a.",
                    "Factorisation and middle-term split for integer-root quadratics.",
                ]
            ),
            steps(
                [
                    "For simplification, look for standard identity patterns first.",
                    "Substitute frequently used pairs (x+1/x) after squaring tricks.",
                    "In age/number word problems, define variables clearly; check units.",
                    "Eliminate options by plugging when algebra is messy but options numeric.",
                ],
                title="Approach",
            ),
            trick(
                "x + 1/x toolkit",
                "If x + 1/x = k, then x² + 1/x² = k²−2; x³ + 1/x³ = k³−3k. Extremely common in SSC.",
            ),
            *revise(
                [
                    "Seven core identities",
                    "Quadratic sum/product of roots",
                    "x+1/x power reductions",
                ]
            ),
        ],
    ),
    "Geometry & Mensuration": note(
        "Geometry & Mensuration — Shapes & Measures",
        "Triangles, circles, polygons, and 2D/3D measurement formulae.",
        20,
        [
            story(
                "Geometry in SSC blends theorem facts with formula recall. "
                "Mensuration is scoring if your formula sheet is perfect — volume vs surface area traps are common."
            ),
            h("Triangle essentials"),
            bullets(
                [
                    "Angle sum 180°; exterior angle = sum of interior opposite.",
                    "Pythagoras in right triangles; Pythagoras triplets (3-4-5, 5-12-13, 8-15-17, 7-24-25).",
                    "Congruence SSS/SAS/ASA/RHS; similarity AA and side ratios.",
                    "Area: ½bh; Heron √[s(s−a)(s−b)(s−c)]; equilateral (√3/4)a².",
                ]
            ),
            h("Circle & polygon"),
            table(
                ["Topic", "Key fact"],
                [
                    ["Circle", "r radius; chord, tangent ⊥ radius; angle in semicircle = 90°"],
                    ["Tangent lengths", "From external point, two tangents equal"],
                    ["Cyclic quadrilateral", "Opposite angles sum 180°"],
                    ["Regular polygon", "Interior angle = [(n−2)×180°]/n"],
                ],
            ),
            h("Mensuration formulae (2D/3D)"),
            table(
                ["Shape", "Area / Volume cues"],
                [
                    ["Rectangle / square", "lb ; a²"],
                    ["Parallelogram / rhombus", "bh ; ½d1d2"],
                    ["Trapezium", "½(a+b)h"],
                    ["Circle / sector", "πr² ; (θ/360)πr²"],
                    ["Cuboid / cube", "V=lbh / a³; CSA/TSA standard"],
                    ["Cylinder", "V=πr²h; CSA=2πrh; TSA=2πr(h+r)"],
                    ["Cone", "V=⅓πr²h; CSA=πrl; l=√(r²+h²)"],
                    ["Sphere / hemisphere", "V=4/3πr³; A=4πr²; hemisphere CSA/TSA care"],
                ],
            ),
            trick(
                "Hemisphere TSA trap",
                "Curved surface 2πr²; total surface 3πr² (including base). Questions love this distinction.",
            ),
            callout(
                "Use π=22/7 or 3.14 as directed by options; keep units consistent (cm³ vs m³).",
                "info",
            ),
            *revise(
                [
                    "Pythagoras triplets; triangle area forms",
                    "Tangent and semicircle theorems",
                    "Cylinder, cone, sphere formula set",
                ]
            ),
        ],
    ),
    "Trigonometry": note(
        "Trigonometry — Ratios, Identities, Heights",
        "std angles, identities, and basic height–distance for Tier-I.",
        16,
        [
            story(
                "Tier-I Trigonometry stays close to class-10: sin/cos/tan of standard angles, "
                "simple identities, and one-step height–distance. Memorise the 0°–90° table cold."
            ),
            h("Standard ratios"),
            table(
                ["θ", "sin", "cos", "tan"],
                [
                    ["0°", "0", "1", "0"],
                    ["30°", "1/2", "√3/2", "1/√3"],
                    ["45°", "1/√2", "1/√2", "1"],
                    ["60°", "√3/2", "1/2", "√3"],
                    ["90°", "1", "0", "undefined"],
                ],
            ),
            bullets(
                [
                    "sin²θ + cos²θ = 1; 1 + tan²θ = sec²θ; 1 + cot²θ = csc²θ.",
                    "sin(90°−θ)=cosθ; tan(90°−θ)=cotθ — complementary relations.",
                    "tanθ = sinθ/cosθ; height–distance: tanθ = opposite/adjacent.",
                    "Angle of elevation vs depression — sketch from eye level.",
                ]
            ),
            steps(
                [
                    "For numerical value questions, reduce to standard angles via identities.",
                    "For height–distance, draw; mark θ; choose tan/sin/cos from known sides.",
                    "Two-angle problems: write two equations in h and d; eliminate.",
                ],
                title="Exam flow",
            ),
            trick(
                "30-60-90 & 45-45-90",
                "Side ratios 1:√3:2 and 1:1:√2 solve many height–distance questions without 'trig feeling'.",
            ),
            *revise(
                [
                    "0°–90° sin/cos/tan table",
                    "Three Pythagorean identities",
                    "tanθ = opposite/adjacent in elevation problems",
                ]
            ),
        ],
    ),
    "Data Interpretation": note(
        "Data Interpretation — Tables, Bars, Pie Charts",
        "Read charts carefully; compute percentages, averages, and comparisons fast.",
        15,
        [
            story(
                "DI in Tier-I is arithmetic under a chart. The skill is reading the correct series/legend "
                "and choosing the lightest calculation path — approximation when options allow."
            ),
            h("Chart types"),
            bullets(
                [
                    "Table: scan row/column headers; watch units (lakh, %, '000).",
                    "Bar/line: compare heights/points; note scale breaks if any.",
                    "Pie chart: 360° = total; sector % = (central angle/360)×100; value = % of total.",
                    "Caselet DI: paragraph data — tabulate before calculating.",
                ]
            ),
            h("Frequent calculations"),
            table(
                ["Ask", "Method"],
                [
                    ["% of", "part/whole × 100"],
                    ["% change", "(new−old)/old × 100"],
                    ["Average", "sum of values / count"],
                    ["Ratio", "simplify after cancelling zeros"],
                    ["Difference", "subtract carefully with same units"],
                ],
            ),
            steps(
                [
                    "Read the question — identify which year/category is asked.",
                    "Extract only needed numbers; ignore the rest of the chart.",
                    "Cancel zeros / use approximation aligned to options.",
                    "For multi-question sets, compute reusable totals once.",
                ],
                title="DI discipline",
            ),
            trick(
                "Pie angle ↔ %",
                "1% of pie = 3.6°. If angle given, % = angle/3.6; speeds up many items.",
            ),
            *revise(
                [
                    "Pie: angle/360 and % links",
                    "% change formula direction (on old)",
                    "Reuse set totals across questions",
                ]
            ),
        ],
    ),
    "Mixture Alligation & Averages Advanced": note(
        "Mixture, Alligation & Advanced Averages — Ratio Arithmetic",
        "Alligation cross for mixing prices/concentrations, replacement problems, and weighted averages that SSC nests inside word problems.",
        22,
        [
            story(
                "Alligation is a visual shortcut for weighted averages: when two varieties mix, the ratio of quantities sits opposite the mean differences. "
                "Once you trust the cross, mixture problems stop being algebra essays."
            ),
            h("Alligation rule"),
            bullets(
                [
                    "Two ingredients at prices/concentrations A and B mix to mean M (A < M < B).",
                    "Quantity ratio (cheaper : costlier) = (B − M) : (M − A).",
                    "Works for % concentrations, interest-like blends, and mean age/mark problems with care.",
                    "Draw the cross every time until automatic.",
                ]
            ),
            h("Mixture problem families"),
            table(
                ["Type", "Approach"],
                [
                    ["Mix two solutions", "Alligation on % or quantity of solute"],
                    ["Add water/milk", "Track solute absolute; ratio updates"],
                    ["Replacement (drawn & refilled)", "Remaining fraction = (1 − x/V)^n"],
                    ["Three mixtures", "Weighted average or successive alligation"],
                    ["Profit on mixture", "Cost via alligation → SP from profit %"],
                ],
            ),
            h("Averages advanced"),
            bullets(
                [
                    "Weighted average = Σ(w·x) / Σw — not the simple mean of averages.",
                    "When a new number joins, change in average × new count = net addition effect.",
                    "Cricket/run-rate style: treat overs as weights.",
                    "Age problems: average age rises 1 per year for the same group — classic trick.",
                ]
            ),
            steps(
                [
                    "Identify what is being averaged (price, %, age, marks).",
                    "If two-group mix to a mean, try alligation before equations.",
                    "For replacement, write remaining original quantity after each step.",
                    "Check units (% vs fraction) before cross-multiplying.",
                ],
                title="Solve path",
            ),
            trick(
                "Replacement memory",
                "After n replacements of x from V, quantity left = V(1 − x/V)^n for the original component.",
            ),
            callout(
                "Alligation assumes linear mixing of the measured attribute — don't apply blindly to unrelated ratios.",
                "warning",
            ),
            *revise(
                [
                    "Alligation ratio (B−M):(M−A)",
                    "Weighted average formula",
                    "Replacement (1−x/V)^n",
                    "Average change × n = net effect",
                ]
            ),
        ],
    ),
    "Boat Stream & Races": note(
        "Boat–Stream & Races — Upstream, Downstream & Head Starts",
        "Effective speeds in current, time–distance with stream, and race equations with head start or beat times.",
        22,
        [
            story(
                "A river adds a vector to your boat: downstream you gain the current, upstream you fight it. "
                "Races are the same idea with two runners and a head-start distance or time."
            ),
            h("Boat & stream core"),
            table(
                ["Quantity", "Formula"],
                [
                    ["Downstream speed", "b + s"],
                    ["Upstream speed", "b − s"],
                    ["Boat in still water (b)", "(down + up)/2"],
                    ["Stream speed (s)", "(down − up)/2"],
                    ["Time downstream", "D / (b+s)"],
                    ["Time upstream", "D / (b−s)"],
                ],
            ),
            bullets(
                [
                    "If only one of up/down given with still-water speed, solve linearly.",
                    "Average speed for equal distances up & down ≠ arithmetic mean — use harmonic: 2xy/(x+y).",
                    "Drift / man swimming problems: same formulas with man/current labels.",
                ]
            ),
            h("Races"),
            bullets(
                [
                    "When A beats B by x metres in a race of D, while A runs D, B runs D−x.",
                    "Speeds ratio = distances covered in same time.",
                    "Head start: adjust effective race length for the slower starter.",
                    "Time beat: if A finishes in t and B needs t+Δ, convert to distance gap using speeds.",
                    "Circular track: relative speed for meeting; LCM ideas for simultaneous return.",
                ]
            ),
            steps(
                [
                    "Label b and s (or runners' speeds) explicitly.",
                    "Convert words ('beats by 20 m') into distance pairs in equal time.",
                    "Use ratio of speeds; avoid inventing extra time variables if ratio suffices.",
                    "For upstream/downstream round trip, split legs — don't average speeds wrongly.",
                ],
                title="Method",
            ),
            trick(
                "Equal distance average",
                "Up & down same distance: average speed = harmonic mean of (b+s) and (b−s).",
            ),
            *revise(
                [
                    "b=(d+u)/2; s=(d−u)/2",
                    "Harmonic mean for equal-distance round trip",
                    "Beat by metres → distance ratio in same time",
                    "Head start adjusts race length",
                ]
            ),
        ],
    ),
}
