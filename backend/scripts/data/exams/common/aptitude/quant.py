"""Reusable Quantitative Aptitude fact cards."""

from __future__ import annotations

from data.exams.common.pack import card

S = "_subject_"


def _c(topic, diff, prompt, correct, w1, w2, w3, expl, **kw):
    return card(S, topic, diff, prompt, correct, (w1, w2, w3), expl, **kw)


def quant_cards() -> list[dict]:
    q: list[dict] = []
    T = "Number System & Simplification"
    q += [
        _c(T, "easy", "LCM of 4 and 6 is?", "12", "24", "2", "10",
           "LCM(4,6)=12.", related=["HCF×LCM=product for two numbers.", "Divisibility by 3 uses digit sum."],
           false_related=["1 is a prime number."]),
        _c(T, "easy", "HCF of 12 and 18 is?", "6", "36", "3", "9",
           "Greatest common divisor 6."),
        _c(T, "easy", "0 is?", "Even integer", "Odd", "Prime", "Not an integer",
           "0 is even; 1 is not prime."),
        _c(T, "medium", "Remainder when 27 is divided by 5?", "2", "5", "0", "4",
           "25+2."),
        _c(T, "medium", "√144 + √81 = ?", "21", "15", "12", "25",
           "12+9=21."),
        _c(T, "hard", "Unit digit of 7^4 is?", "1", "7", "9", "3",
           "Cycle 7,9,3,1."),
        _c(T, "easy", "BODMAS: 3+2×4 = ?", "11", "20", "9", "14",
           "Multiply first: 3+8=11."),
        _c(T, "hard", "Smallest number exactly divisible by 12, 15, 20?", "60", "30", "120", "90",
           "LCM(12,15,20)=60."),
        _c(T, "medium", "A number is divisible by 9 if?", "Digit sum is divisible by 9", "Last digit even", "Last digit 0 or 5", "Last two digits form 00",
           "Rule of 9."),
    ]
    T = "Percentage Ratio Average"
    q += [
        _c(T, "easy", "25% of 80 is?", "20", "25", "16", "40",
           "0.25×80=20."),
        _c(T, "easy", "Ratio 2:3 of 50 is parts?", "20 and 30", "25 and 25", "10 and 40", "15 and 35",
           "2/5 and 3/5 of 50."),
        _c(T, "medium", "Average of 10, 20, 30 is?", "20", "15", "30", "60",
           "60/3=20."),
        _c(T, "medium", "A value increases 20% then decreases 20%. Net change?", "4% decrease", "No change", "4% increase", "20% decrease",
           "0.8×1.2=0.96."),
        _c(T, "hard", "If A:B=2:3 and B:C=4:5, A:C is?", "8:15", "2:5", "4:5", "3:5",
           "A:B=2:3=8:12; B:C=4:5=12:15 → 8:15."),
        _c(T, "easy", "x% of x is 25 ⇒ x is?", "50", "25", "5", "100",
           "x²/100=25 ⇒ x=50."),
        _c(T, "hard", "Weighted average of 40 (wt 2) and 70 (wt 3) is?", "58", "55", "60", "65",
           "(80+210)/5=58."),
        _c(T, "medium", "If 30% of a number is 90, the number is?", "300", "270", "120", "30",
           "n=90/0.3=300."),
    ]
    T = "Profit Loss & Discount"
    q += [
        _c(T, "easy", "CP=100, SP=120. Profit%?", "20%", "12%", "25%", "80%",
           "Profit 20 on 100."),
        _c(T, "easy", "Discount is calculated on?", "Marked price", "Cost price only always", "Profit only", "GST only",
           "Discount = MP − SP."),
        _c(T, "medium", "CP=200, 10% loss. SP=?", "180", "190", "210", "220",
           "0.9×200=180."),
        _c(T, "medium", "Successive discounts 10% and 10% equal single?", "19%", "20%", "21%", "18%",
           "0.9×0.9=0.81 → 19% off."),
        _c(T, "hard", "If profit is 25% of SP, profit% on CP is?", "33⅓%", "25%", "20%", "75%",
           "Let SP=100, profit=25, CP=75 → 25/75=1/3."),
        _c(T, "easy", "SP > CP means?", "Profit", "Loss", "No profit no loss", "Discount only",
           "Basic definition."),
        _c(T, "hard", "False weight 900 g sold as 1 kg at CP. Gain%?", "11 1/9%", "10%", "9%", "12%",
           "Gain = 100/900 ×100 = 11 1/9%."),
        _c(T, "medium", "MP=500, discount 20%, SP=?", "400", "480", "420", "380",
           "0.8×500=400."),
    ]
    T = "SI CI & Partnership"
    q += [
        _c(T, "easy", "SI formula is?", "PTR/100", "P(1+R/100)^n", "P+R+T", "PR/T",
           "Simple interest."),
        _c(T, "easy", "P=1000, R=10%, T=2 yrs SI=?", "200", "210", "100", "1210",
           "1000×10×2/100=200."),
        _c(T, "medium", "CI for 2 years at 10% on 1000 is?", "210", "200", "220", "100",
           "1000×1.1²−1000=210."),
        _c(T, "medium", "Difference CI−SI for 2 years is?", "P(R/100)²", "PTR/100", "2PR/100", "P+R",
           "Standard 2-year identity."),
        _c(T, "hard", "Partners A,B invest 3:2 for same time. Profit share?", "3:2", "2:3", "1:1", "5:2",
           "Profit ∝ capital × time."),
        _c(T, "easy", "Principal is?", "Original sum invested", "Interest only", "Amount minus 1", "Rate",
           "Definition."),
        _c(T, "hard", "Amount = P(1+R/100)^n is?", "Compound interest amount", "SI amount", "Discount", "Average",
           "CI compounding annually."),
        _c(T, "medium", "If time of A is double B with equal capital, profit ratio A:B is?", "2:1", "1:2", "1:1", "3:2",
           "Profit ∝ time."),
    ]
    T = "Time Work & Pipes"
    q += [
        _c(T, "easy", "A does a work in 10 days. One day work?", "1/10", "10", "1/5", "5",
           "Rate = 1/time."),
        _c(T, "easy", "A 10 days, B 15 days together days?", "6", "12.5", "25", "5",
           "1/10+1/15=1/6."),
        _c(T, "medium", "3 men = 5 women in work. 6 men = how many women?", "10", "9", "8", "15",
           "Proportion 3:5 → 6:10."),
        _c(T, "medium", "Pipe fills in 6 h, leak empties in 8 h. Net fill time?", "24 h", "14 h", "7 h", "48 h",
           "1/6−1/8=1/24."),
        _c(T, "hard", "A is twice as efficient as B. A+B 12 days. A alone?", "18 days", "24 days", "6 days", "36 days",
           "Rates 2k,k; 3k=1/12; A=1/(2k)=18."),
        _c(T, "easy", "More people, same work, time?", "Decreases (if independent)", "Always increases", "Unrelated", "Becomes zero",
           "Inverse work-time."),
        _c(T, "hard", "After 5 days A leaves; remaining work by B. Use?", "Work done + remaining = 1", "Ignore 5 days", "Only B's rate from start", "LCM of ages",
           "Split timeline."),
        _c(T, "medium", "Two pipes fill, one empties: treat emptying as?", "Negative work", "Zero", "Double fill", "SI",
           "Signed rates."),
    ]
    T = "Time Speed Distance"
    q += [
        _c(T, "easy", "Speed = ?", "Distance / time", "Time / distance", "D × T", "D + T",
           "Definition."),
        _c(T, "easy", "60 km in 2 h. Speed?", "30 km/h", "120 km/h", "60 km/h", "15 km/h",
           "60/2=30."),
        _c(T, "medium", "36 km/h = ? m/s", "10", "36", "6", "18",
           "×5/18."),
        _c(T, "medium", "Average speed equal distances 40 and 60 km/h?", "48 km/h", "50 km/h", "100 km/h", "20 km/h",
           "Harmonic: 2ab/(a+b)=48."),
        _c(T, "hard", "Relative speed same direction 60 and 40?", "20 km/h", "100 km/h", "50 km/h", "24 km/h",
           "Difference."),
        _c(T, "easy", "1 km = ? m", "1000", "100", "10", "10000",
           "SI conversion."),
        _c(T, "hard", "Train 120 m at 36 km/h crosses a pole in?", "12 s", "10 s", "36 s", "3.6 s",
           "36 km/h=10 m/s; t=120/10=12."),
        _c(T, "medium", "Upstream speed is?", "Boat − current", "Boat + current", "Current only", "2×boat",
           "Downstream = sum."),
    ]
    T = "Algebra"
    q += [
        _c(T, "easy", "(a+b)² = ?", "a²+2ab+b²", "a²+b²", "a²−2ab+b²", "2ab",
           "Identity."),
        _c(T, "easy", "If x+y=10, xy=16, x²+y²=?", "68", "100", "36", "26",
           "(x+y)²−2xy=100−32=68."),
        _c(T, "medium", "Roots of x²−5x+6=0?", "2 and 3", "1 and 6", "−2 and −3", "5 and 6",
           "Factors (x−2)(x−3)."),
        _c(T, "medium", "Linear equation 2x+3=11 ⇒ x=?", "4", "7", "5", "8",
           "2x=8."),
        _c(T, "hard", "Sum of roots of ax²+bx+c=0 is?", "−b/a", "c/a", "b/a", "−c/a",
           "Vieta."),
        _c(T, "easy", "x=0 is a root of?", "x²+x=0", "x+1=0", "x−1=0", "x²+1=0",
           "x(x+1)=0."),
        _c(T, "hard", "If α,β roots, α²+β²=?", "(α+β)²−2αβ", "αβ only", "(α+β)²", "α+β",
           "Standard transform."),
        _c(T, "medium", "3x=2x+5 ⇒ x=?", "5", "3", "2", "0",
           "x=5."),
    ]
    T = "Geometry & Mensuration"
    q += [
        _c(T, "easy", "Area of rectangle l×b. l=8,b=5 area?", "40", "26", "13", "80",
           "8×5."),
        _c(T, "easy", "Perimeter of square side 6?", "24", "36", "12", "18",
           "4a."),
        _c(T, "medium", "Area of circle radius 7 (π=22/7)?", "154", "44", "22", "77",
           "πr²=22/7×49=154."),
        _c(T, "medium", "Pythagoras: 3-4-? ", "5", "6", "7", "8",
           "9+16=25."),
        _c(T, "hard", "Volume of cube side 4?", "64", "16", "48", "32",
           "a³."),
        _c(T, "easy", "Sum of angles in a triangle?", "180°", "360°", "90°", "270°",
           "Euclidean triangle."),
        _c(T, "hard", "CSA of cylinder 2πrh. r=7,h=10, π=22/7 CSA?", "440", "1540", "220", "70",
           "2×22/7×7×10=440."),
        _c(T, "medium", "Diagonal of rectangle 3×4 is?", "5", "7", "12", "6",
           "3-4-5."),
    ]
    T = "Data Interpretation"
    q += [
        _c(T, "easy", "A pie chart total is?", "360° or 100%", "180°", "90°", "50%",
           "Full pie."),
        _c(T, "easy", "If a bar shows 40 of total 200, % is?", "20%", "40%", "5%", "80%",
           "40/200."),
        _c(T, "medium", "Table DI: always check?", "Units and totals", "Only the title font", "Only colours", "Ignore footnotes",
           "Units traps."),
        _c(T, "medium", "Average from a table is?", "Sum of values / count", "Largest value", "First column only", "Range",
           "Definition."),
        _c(T, "hard", "Two pie charts of different years: compare using?", "Absolute values after converting % × total", "Angles only without totals", "Colours", "Random",
           "Need base totals."),
        _c(T, "easy", "Line graph typically shows?", "Trend over time", "Only a map", "A poem", "Blood groups",
           "Time series."),
        _c(T, "hard", "If options are close, re-check?", "Reading from correct series/year", "First option always", "Ignore legend", "Skip units",
           "Legend/year mix-ups."),
        _c(T, "medium", "Ratio of two bars 30 and 45 is?", "2:3", "3:2", "1:1", "30:75",
           "Divide by 15."),
    ]
    T = "Mixture Alligation & Number Series"
    q += [
        _c(T, "easy", "Alligation is used for?", "Mixing two prices/concentrations to a mean", "Only SI", "Only area", "Coding",
           "Rule of alligation."),
        _c(T, "medium", "Mix 20% and 40% to get 30%: ratio?", "1:1", "2:1", "1:2", "3:1",
           "Equal weights."),
        _c(T, "easy", "Number series 2,3,5,8,12,? ", "17", "16", "15", "18",
           "+1,+2,+3,+4,+5."),
        _c(T, "medium", "Wrong number in 2,6,12,20,30,43,56?", "43", "30", "56", "2",
           "Should be 42 then 56 (+4,+6,+8,+10,+12,+14)."),
        _c(T, "hard", "Missing 7, 8, 18, 57, ?, 1165", "232", "228", "174", "285",
           "×1+1, ×2+2, ×3+3, ×4+4 → 57×4+4=232."),
        _c(T, "easy", "Milk 10 L with 10% water. Water quantity?", "1 L", "10 L", "9 L", "0.1 L",
           "10% of 10."),
        _c(T, "hard", "Replace 1 L from 10 L milk by water, once. Milk left?", "9 L", "8 L", "10 L", "1 L",
           "9/10 × 10 = 9."),
        _c(T, "medium", "Mean price by alligation divides in?", "Inverse ratio of deviations from mean", "Direct same deviations", "Always 1:1", "Prime ratio",
           "Classic alligation cross."),
    ]
    T = "Quadratic Equations"
    q += [
        _c(T, "easy", "x²=9 ⇒ x=?", "±3", "9", "81", "0",
           "Two real roots."),
        _c(T, "medium", "Compare roots of two quadratics is a common?", "Banking PO/Clerk pattern", "Only UPSC essay", "Only biology", "Only history",
           "Sign comparison without full solve sometimes."),
        _c(T, "medium", "Discriminant b²−4ac >0 means?", "Two distinct real roots", "No real roots", "One root", "Infinite roots",
           "Nature of roots."),
        _c(T, "hard", "If both roots positive, for ax²+bx+c=0 (a>0)?", "Sum >0 and product >0", "Sum <0 product >0", "c=0", "b=0 only",
           "Vieta conditions."),
        _c(T, "easy", "x²−1=0 factors as?", "(x−1)(x+1)", "(x−1)²", "x(x−1)", "(x+1)²",
           "Difference of squares."),
        _c(T, "hard", "If options compare x and y from two equations, first?", "Find both roots then compare sets", "Add the equations always", "Ignore signs", "Pick C",
           "Standard IBPS quadratic compare."),
        _c(T, "medium", "Product of roots of x²−3x+2=0?", "2", "3", "−2", "1",
           "c/a=2."),
        _c(T, "easy", "A quadratic has degree?", "2", "1", "3", "0",
           "Definition."),
    ]
    return q


QUANT_TOPICS = [
    "Number System & Simplification",
    "Percentage Ratio Average",
    "Profit Loss & Discount",
    "SI CI & Partnership",
    "Time Work & Pipes",
    "Time Speed Distance",
    "Algebra",
    "Geometry & Mensuration",
    "Data Interpretation",
    "Mixture Alligation & Number Series",
    "Quadratic Equations",
]
