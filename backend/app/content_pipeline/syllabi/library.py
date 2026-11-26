"""Reusable subtopic/atom library keyed by practice-topic name."""

from __future__ import annotations

from app.content_pipeline.knowledge import atom as A

def _sub(name: str, atoms: list[dict], high_value: bool = True) -> dict:
    return {"name": name, "high_value": high_value, "atoms": atoms}


LIBRARY: dict[str, list[dict]] = {
    "Analogies & Classification": [
        _sub("Semantic / function analogies", [
            A("rule", "Object–function analogies pair an object with its primary use.", "Function relationship",
              ["Random spelling", "Always opposite meaning", "Always blood relation"],
              "Knife:Cut is function; reject size-only links.",
              related=["Write the relation in one line before options.", "Workplace analogies are common."]),
            A("exception", "Odd-one-out is not always the largest number.", "Property-based odd one",
              ["Largest is always odd one", "Smallest is always odd one", "Ignore primes"],
              "Use category or number property, not magnitude by default."),
        ]),
        _sub("Number / letter classification", [
            A("rule", "Prime vs composite is a frequent number-classification key.", "Prime vs composite",
              ["Always even vs odd only", "Always squares only", "Always last digit"],
              "9 is the classic composite among small primes.", related=["Cubes 8,27,64,125."]),
        ]),
    ],
    "Coding-Decoding": [
        _sub("Letter shift codes", [
            A("rule", "A consistent +n or −n on every letter is the default SSC/banking code.", "Uniform letter shift",
              ["Random mapping with no rule", "Only reverse always", "Only opposite always"],
              "Verify the rule on two examples before applying."),
            A("formula", "Opposite letters sum to 27 (A↔Z, B↔Y).", "27",
              ["26", "25", "24"], "A=1 … Z=26; opposite = 27 − position.",
              numeric_expr="27", numeric_answer="27", difficulty_hint="easy"),
        ]),
        _sub("Mixed sentence coding", [
            A("rule", "In mixed coding, words common to two sentences share codes.", "Common-word method",
              ["Always last word is verb", "Ignore repeats", "Codes are random"],
              "Leftover word maps to leftover code."),
        ]),
    ],
    "Series (Number & Alphabet)": [
        _sub("Difference and product series", [
            A("rule", "Write first differences; if not constant, try second differences or ×n±k.", "Difference analysis",
              ["Guess the largest option", "Only primes", "Ignore pattern"],
              "2,6,12,20,30 uses +4,+6,+8,+10."),
            A("formula", "Next term of 2,4,8,16 is 32 (×2).", "32",
              ["24", "20", "30"], "Geometric ×2.", numeric_expr="16*2", numeric_answer="32", difficulty_hint="easy"),
        ]),
    ],
    "Blood Relations": [
        _sub("Generation trees", [
            A("rule", "Sketch generations and mark gender; do not infer gender from names.", "Family tree first",
              ["Assume all male", "Ignore 'only son'", "In-laws equal children"],
              "'Only son of my father' depends on speaker gender."),
        ]),
    ],
    "Direction Sense": [
        _sub("Turns and displacement", [
            A("rule", "'How far' is net displacement, not path length.", "Displacement vs path",
              ["Always add all legs", "Ignore facing", "Left is always west"],
              "5 east + 5 north → 5√2."),
            A("rule", "Facing north, 90° clockwise faces east.", "East",
              ["West", "South", "North"], "Clockwise from north is east.", difficulty_hint="easy"),
        ]),
    ],
    "Syllogism & Venn Diagrams": [
        _sub("Standard propositions", [
            A("rule", "'Only A are B' is interpreted as All B are A.", "All B are A",
              ["All A are B", "No A is B", "Some A are not B only"],
              "Conversion of 'only'."),
            A("exception", "All A are B; Some B are C does not force Some A are C.", "Does not definitely follow",
              ["Always follows", "Never possible", "All A are C"],
              "The B that are C need not include A."),
        ]),
    ],
    "Number System & Simplification": [
        _sub("Divisibility and HCF-LCM", [
            A("formula", "For two numbers, HCF × LCM = product.", "HCF(a,b)×LCM(a,b)=ab",
              ["HCF+LCM=ab", "LCM−HCF=ab", "HCF=ab"],
              "Two-number identity.", related=["0 is even; 1 is not prime."]),
            A("formula", "LCM of 4 and 6 is 12.", "12",
              ["24", "2", "10"], "LCM(4,6)=12.", numeric_expr="12", numeric_answer="12", difficulty_hint="easy"),
        ]),
        _sub("BODMAS", [
            A("rule", "3+2×4 = 11 because multiplication precedes addition.", "11",
              ["20", "9", "14"], "BODMAS.", numeric_expr="3+2*4", numeric_answer="11"),
        ]),
    ],
    "Percentage Ratio Average": [
        _sub("Successive percentage", [
            A("formula", "+20% then −20% nets −4%.", "4% decrease",
              ["No change", "4% increase", "20% decrease"],
              "0.8×1.2=0.96.", numeric_expr="1.2*0.8", numeric_answer="0.96"),
            A("formula", "25% of 80 is 20.", "20",
              ["25", "16", "40"], "0.25×80.", numeric_expr="0.25*80", numeric_answer="20", difficulty_hint="easy"),
        ]),
    ],
    "Time Speed Distance": [
        _sub("Unit conversion and relative speed", [
            A("formula", "36 km/h = 10 m/s (×5/18).", "10",
              ["36", "6", "18"], "36×5/18=10.", numeric_expr="36*5/18", numeric_answer="10"),
            A("rule", "Same-direction relative speed is the difference of speeds.", "Difference",
              ["Sum", "Product", "Average only"],
              "Opposite direction uses the sum."),
        ]),
    ],
    "SI CI & Partnership": [
        _sub("Simple vs compound", [
            A("formula", "SI = PTR/100.", "PTR/100",
              ["P(1+R/100)^n", "P+R+T", "PR/T"], "Simple interest definition."),
            A("formula", "CI−SI for 2 years equals P(R/100)².", "P(R/100)^2",
              ["PTR/100", "2PR/100", "P+R"], "Standard 2-year identity."),
        ]),
    ],
    "Indian Polity & Constitution": [
        _sub("Commencement and Parts", [
            A("fact", "The Constitution came into force on 26 January 1950.", "26 January 1950",
              ["15 August 1947", "26 November 1949 as enforcement", "2 October 1947"],
              "Adopted 26 Nov 1949; commenced 26 Jan 1950.",
              related=["Fundamental Rights are in Part III.", "DPSP are in Part IV."],
              source_ref="Constitution of India — Art. 394 / commencement"),
            A("fact", "Article 32 is the right to constitutional remedies.", "Article 32",
              ["Article 14", "Article 21", "Article 280"],
              "Ambedkar: heart and soul of the Constitution.", source_ref="Constitution of India — Art. 32"),
        ]),
        _sub("Amendments affecting local bodies", [
            A("fact", "The 73rd Amendment constitutionalised Panchayati Raj.", "73rd Amendment",
              ["42nd", "44th", "1st"], "1992; 74th is urban local bodies.", source_ref="Constitution 73rd Amendment Act, 1992"),
        ]),
    ],
    "General Science": [
        _sub("Units and laws", [
            A("fact", "SI unit of force is the newton (kg m s⁻²).", "Newton",
              ["Joule", "Watt", "Pascal"], "N = kg·m/s²."),
            A("fact", "Sound cannot travel through a vacuum.", "Vacuum",
              ["Steel", "Water", "Air"], "Mechanical waves need a medium."),
        ]),
        _sub("Biology basics", [
            A("fact", "Photosynthesis occurs in chloroplasts of green plants.", "Chloroplasts",
              ["Mitochondria of animals only", "Bones", "Xylem only"],
              "Light + CO2 + water → glucose + O2."),
            A("fact", "Vitamin C deficiency causes scurvy.", "Scurvy",
              ["Rickets", "Beriberi", "Night blindness"], "Ascorbic acid."),
        ]),
    ],
    "Piaget Vygotsky Kohlberg & Theories": [
        _sub("Piaget stages", [
            A("fact", "Piaget's preoperational stage is roughly 2–7 years.", "2–7 years",
              ["0–2 only", "12+ only", "Birth only"], "Symbolic thought and egocentrism."),
            A("fact", "Conservation is a hallmark of the concrete operational stage.", "Conservation",
              ["Object permanence only", "Hypothetical-deductive only", "Identity vs role"],
              "Typically 7–11 years."),
        ]),
        _sub("Vygotsky and moral development", [
            A("fact", "ZPD is the gap between unaided and aided performance.", "Zone of proximal development",
              ["IQ score", "A punishment", "A fixed chapter"], "Scaffolding by a more knowledgeable other."),
            A("fact", "Kohlberg proposed stages of moral development.", "Moral development stages",
              ["Psychosexual stages", "Hierarchy of needs only", "Operant boxing"],
              "Preconventional / conventional / postconventional."),
        ]),
    ],
    "Operating Systems": [
        _sub("Deadlock and memory", [
            A("rule", "Coffman conditions: mutual exclusion, hold-and-wait, no preemption, circular wait.",
              "Four Coffman conditions",
              ["Only paging", "Only RAID", "Only DNS"], "All four required for deadlock."),
            A("exception", "Belady's anomaly is associated with FIFO page replacement.", "FIFO",
              ["LRU", "Optimal", "LFU never"], "More frames can increase faults under FIFO."),
        ]),
    ],
    "Mechanics": [
        _sub("Newton laws and energy", [
            A("formula", "Linear momentum p = mv.", "mv",
              ["½mv²", "ma", "F d"], "Newton's second law relates to rate of change of p."),
            A("formula", "Escape speed from a planet surface is √(2GM/R).", "√(2GM/R)",
              ["GM/R²", "ωR", "√(GM/R) only"], "√2 times circular-orbit speed.", difficulty_hint="hard"),
        ]),
    ],
    "Indian History": [
        _sub("National movement milestones", [
            A("fact", "The Non-Cooperation Movement was launched in 1920.", "1920",
              ["1919 only", "1930", "1942"], "Led by Gandhi after Jallianwala Bagh context.",
              source_ref="Indian National Movement — standard timeline"),
            A("fact", "Quit India Movement began in 1942.", "1942",
              ["1930", "1920", "1857"], "August Kranti.", source_ref="Quit India 1942"),
        ]),
        _sub("Ancient and medieval basics", [
            A("fact", "The Indus Valley Civilisation is associated with planned urban centres like Mohenjo-daro.", "Mohenjo-daro",
              ["Only Vedic texts", "Only Gupta art", "Only Mughal forts"],
              "Harappan urban planning is a core static GK point."),
        ]),
    ],
    "Geography": [
        _sub("Physical geography", [
            A("fact", "The Tropic of Cancer passes through India.", "Tropic of Cancer",
              ["Equator only", "Arctic Circle", "Prime Meridian"],
              "Latitudinal heat belt; exam map question."),
            A("fact", "Himalayas are young fold mountains.", "Young fold mountains",
              ["Old plateau", "Volcanic island chain only", "Rift valley only"],
              "Geologically recent uplift."),
        ]),
    ],
    "Grammar Basics": [
        _sub("Parts of speech and agreement", [
            A("rule", "A verb must agree with its subject in number.", "Subject–verb agreement",
              ["Ignore number", "Object decides verb", "Adjective replaces verb"],
              "Singular subject → singular verb in standard English."),
        ]),
    ],
    "Profit Loss & Discount": [
        _sub("Markup and discount", [
            A("formula", "If CP is 100 and profit is 20%, SP = 120.", "120",
              ["100", "80", "140"], "SP = CP × (1 + profit%).",
              numeric_expr="100*1.2", numeric_answer="120", difficulty_hint="easy"),
        ]),
    ],
    "Geometry & Mensuration": [
        _sub("Plane figures", [
            A("formula", "Area of rectangle = length × breadth.", "length × breadth",
              ["2(l+b)", "l²", "πr²"], "Basic mensuration."),
            A("formula", "Area of circle = πr².", "πr²",
              ["2πr", "πd", "r² only"], "Use consistent units.", difficulty_hint="medium"),
        ]),
    ],
}


def subtopics_for(topic_name: str) -> list[dict]:
    if topic_name in LIBRARY:
        return LIBRARY[topic_name]
    # Prefix-insensitive fallback: substring match
    for key, subs in LIBRARY.items():
        if key.lower() in topic_name.lower() or topic_name.lower() in key.lower():
            return subs
    return []
