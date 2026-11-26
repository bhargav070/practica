"""Child development, pedagogy, EVS, and teaching-exam cards (CTET / REET)."""

from __future__ import annotations

from data.exams.common.notes_builder import notes_from_specs
from data.exams.common.pack import card

S = "_subject_"


def _c(topic, diff, prompt, correct, w1, w2, w3, expl, **kw):
    return card(S, topic, diff, prompt, correct, (w1, w2, w3), expl, **kw)


def pedagogy_cards() -> list[dict]:
    q: list[dict] = []
    T = "Growth Development & Principles"
    q += [
        _c(T, "easy", "Development is generally?", "Continuous and sequential (with individual variation)", "Only in childhood then stops", "Random with no pattern", "Identical for all children",
           "Cephalocaudal/proximodistal principles are taught in CDP."),
        _c(T, "easy", "Cephalocaudal principle means development from?", "Head to toe", "Toe to head", "Centre only", "Only social",
           "Head control before walking."),
        _c(T, "medium", "Proximodistal means?", "Centre of body towards extremities", "Feet first", "Only language", "Only moral",
           "Trunk before fingers."),
        _c(T, "medium", "Growth vs development?", "Growth is quantitative; development is qualitative too", "They are always identical", "Development is only height", "Growth is only emotional",
           "Standard distinction."),
        _c(T, "hard", "Critical period idea suggests?", "Some learning is easier in sensitive windows", "Learning is impossible after 5 years", "IQ is fixed at birth only", "Schooling has no effect",
           "Sensitive periods, not absolute locks."),
        _c(T, "easy", "Heredity and environment?", "Both influence development", "Only heredity", "Only environment", "Neither",
           "Interactionist view."),
        _c(T, "hard", "Individual differences imply teaching should be?", "Differentiated / inclusive of varied pace", "One lecture for all always", "Only for gifted", "Ignore IEPs",
           "NCF/NCFTE spirit."),
        _c(T, "medium", "Emotional development is part of?", "Holistic development", "Only CCE marks in maths", "Only height", "Only IQ tests",
           "Physical, cognitive, social, emotional, moral."),
    ]
    T = "Piaget Vygotsky Kohlberg & Theories"
    q += [
        _c(T, "easy", "Piaget's preoperational stage roughly?", "2–7 years", "0–2 only", "12+ only", "Birth only",
           "Symbolic thought, egocentrism."),
        _c(T, "easy", "Concrete operational hallmark?", "Conservation", "Hypothetical-deductive only", "Object permanence only (sensorimotor)", "Identity vs role only",
           "7–11 years."),
        _c(T, "medium", "Vygotsky's ZPD is?", "Gap between unaided and aided performance", "IQ score", "A punishment", "Fixed curriculum chapter",
           "Scaffolding by MKO."),
        _c(T, "medium", "Kohlberg is associated with?", "Moral development stages", "Psychosexual stages", "Hierarchy of needs only", "Operant boxing",
           "Pre/conventional/post."),
        _c(T, "hard", "Piaget: schema change via?", "Assimilation and accommodation", "Only punishment", "Only rote", "Only IQ genes",
           "Equilibration."),
        _c(T, "easy", "Object permanence appears in?", "Sensorimotor stage", "Formal operational only", "Adulthood only", "Never",
           "0–2 years."),
        _c(T, "hard", "Bruner's modes of representation?", "Enactive, iconic, symbolic", "Only concrete", "Only lectures", "Id, ego, superego",
           "Spiral curriculum link."),
        _c(T, "medium", "Erikson school-age crisis?", "Industry vs inferiority", "Trust vs mistrust only", "Integrity vs despair", "Intimacy vs isolation",
           "Competence in school tasks."),
    ]
    T = "Inclusive Education & Assessment"
    q += [
        _c(T, "easy", "Inclusive education means?", "All children learn together with support as needed", "Separate schools only for CWSN always", "Only gifted pull-out", "Ignore disabilities",
           "RPWD / inclusive policy spirit."),
        _c(T, "easy", "Formative assessment is?", "Ongoing feedback during learning", "Only board exam", "Punishment", "IQ once a year",
           "Assessment for learning."),
        _c(T, "medium", "Summative assessment is?", "End-of-term judgement of achievement", "Only anecdotal", "Only peer chat", "Never recorded",
           "Assessment of learning."),
        _c(T, "medium", "CCE aimed at?", "Continuous comprehensive evaluation of scholastic & co-scholastic", "Only one annual paper", "Only sports", "Only rote tests",
           "RTE era vocabulary."),
        _c(T, "hard", "Dyslexia primarily affects?", "Reading / language processing", "Only vision blindness always", "Only maths calculation always", "Only hearing",
           "Specific learning disability."),
        _c(T, "easy", "IEP stands for?", "Individualized Education Programme", "Indian Education Policy only", "Internal Exam Paper", "Inclusive English Primer",
           "Support plan."),
        _c(T, "hard", "Portfolio assessment emphasises?", "Collection of work showing progress", "One MCQ", "Only oral punishment", "Rank only",
           "Authentic assessment."),
        _c(T, "medium", "RTE 2009 is associated with?", "Right to free and compulsory education (6–14)", "Only higher education", "Only IITs", "Only coaching",
           "Article 21A context."),
    ]
    T = "Learning Motivation & Classroom Processes"
    q += [
        _c(T, "easy", "Constructivism views the child as?", "Active constructor of knowledge", "Empty vessel only", "Passive copier", "Only listener",
           "NCF 2005 orientation."),
        _c(T, "easy", "Intrinsic motivation comes from?", "Interest / mastery of the task", "Only marks and fear", "Only punishment", "Only cash",
           "Vs extrinsic."),
        _c(T, "medium", "A good classroom question is?", "Open enough to think, clear to attempt", "Always yes/no only", "Always trick with no answer", "Always from outside syllabus randomly",
           "Wait time matters."),
        _c(T, "medium", "Error in child work is treated as?", "Window into thinking", "Proof of low IQ always", "Reason to expel", "Irrelevant",
           "Pedagogic use of errors."),
        _c(T, "hard", "Bloom's taxonomy (revised) top cognitive process?", "Create", "Remember only", "Copy", "Sit silently",
           "Remember→create."),
        _c(T, "easy", "Positive reinforcement?", "Increases behaviour by adding a pleasant stimulus", "Always punishment", "Ignores behaviour", "Decreases all behaviour",
           "Skinner."),
        _c(T, "hard", "Gender in classroom: teacher should?", "Challenge stereotypes; equal opportunity", "Assign maths only to boys", "Ignore girls' questions", "Use gendered insults",
           "NCF gender sensitivity."),
        _c(T, "medium", "Multilingual classroom is?", "A resource, not a deficit", "A problem to ban home language", "Illegal", "Only for English-medium",
           "NCF language policy spirit."),
    ]
    T = "Language Pedagogy"
    q += [
        _c(T, "easy", "LSRW stands for?", "Listening, Speaking, Reading, Writing", "Long Short Reading Writing", "Language Science Research Work", "List Speak Rank Write",
           "Four skills."),
        _c(T, "easy", "Phonics focuses on?", "Sound–letter relationships", "Only meaning of novels", "Only grammar translation", "Only dictation of dates",
           "Early reading."),
        _c(T, "medium", "Communicative approach emphasises?", "Using language for meaning in real situations", "Only grammar rules isolated", "Only translation", "Only handwriting",
           "CLT."),
        _c(T, "medium", "Reading: skimming is?", "Quickly getting gist", "Reading every word for inference only", "Memorising spellings", "Only oral drill",
           "Vs scanning for detail."),
        _c(T, "hard", "Grammar-translation method limitation?", "Little speaking/listening communicative practice", "Too much speaking", "No reading", "No vocabulary",
           "Traditional method critique."),
        _c(T, "easy", "Mother tongue in early classes is?", "A bridge for learning (NCF)", "Always banned", "Useless", "Only for punishment",
           "Home language resource."),
        _c(T, "hard", "Miscue analysis is used in?", "Understanding reading errors qualitatively", "Only maths", "Only PE", "Only attendance",
           "Reading pedagogy."),
        _c(T, "medium", "Writing process includes?", "Planning, drafting, revising, editing", "Only final copy in pen once", "Only copying board", "Only dictation",
           "Process writing."),
    ]
    T = "Mathematics Pedagogy & Content"
    q += [
        _c(T, "easy", "Place value is foundational for?", "Number sense and operations", "Only geometry", "Only art", "Only EVS plants",
           "Primary maths."),
        _c(T, "easy", "Van Hiele levels relate to?", "Geometric thinking", "Only fractions", "Only algebra olympiad", "Only history",
           "Visual → descriptive → abstract."),
        _c(T, "medium", "A good maths task is?", "Problem that invites multiple strategies", "Only one-step recall always", "Only speed drill forever", "Avoiding discussion",
           "NCF maths."),
        _c(T, "medium", "Fraction 1/2 vs 1/3: teaching should use?", "Concrete models (area, set, number line)", "Only algorithm first", "Only definition of π", "Skip models",
           "CPA: concrete-pictorial-abstract."),
        _c(T, "hard", "Maths anxiety is reduced by?", "Low-threat, success-oriented tasks and talk", "Public ranking of slow learners", "Only timed shame", "Skipping basics",
           "Affective domain."),
        _c(T, "easy", "Perimeter is?", "Distance around a shape", "Space inside", "Volume", "Weight",
           "Vs area."),
        _c(T, "hard", "Empty number line is used to?", "Support flexible computation", "Draw maps only", "Teach civics", "Measure mass only",
           "Mental maths pedagogy."),
        _c(T, "medium", "Word problems should be?", "From children's contexts", "Only alien contexts", "Avoided until class 8", "Only in English idioms",
           "Meaning first."),
    ]
    T = "EVS Pedagogy & Themes"
    q += [
        _c(T, "easy", "EVS at primary is?", "Integrated (science + social + environment)", "Only physics numericals", "Only history dates", "Only Sanskrit",
           "NCF EVS."),
        _c(T, "easy", "Family, Food, Water, Travel are?", "NCERT EVS themes", "Only high school chemistry", "Only GATE topics", "Only banking GA",
           "Class 3–5."),
        _c(T, "medium", "Best EVS pedagogy?", "Observation, discussion, activities, local context", "Only chalkboard definitions", "Only memorise states", "Avoid field trips always",
           "Enquiry."),
        _c(T, "medium", "Water theme can include?", "Sources, conservation, local water bodies", "Only oceans of other planets", "Only bank rates", "Only grammar",
           "Theme web."),
        _c(T, "hard", "EVS assessment should include?", "Skills, attitudes, knowledge — not only recall", "Only one MCQ year-end", "Only handwriting", "Only attendance",
           "Holistic."),
        _c(T, "easy", "Plants make food by?", "Photosynthesis", "Respiration only", "Digestion like humans", "Combustion",
           "EVS+science."),
        _c(T, "hard", "Hidden curriculum in EVS can reinforce?", "Gender/caste stereotypes if materials are biased", "Nothing", "Only maps", "Only climate",
           "Critical pedagogy."),
        _c(T, "medium", "Maps in EVS start from?", "School/neighbourhood sketch", "World mercator first always", "Only globe poles", "Latitude formulas class 1",
           "Near to far."),
    ]
    T = "Science Pedagogy (Upper Primary)"
    q += [
        _c(T, "easy", "Science is best taught as?", "Process of enquiry not only facts", "Only definitions", "Only board papers", "Only magic",
           "NCF science."),
        _c(T, "medium", "Hypothesis in class 7–8 projects means?", "Testable tentative explanation", "Final law", "Guess with no test", "Teacher's order",
           "Scientific method."),
        _c(T, "medium", "Lab safety first rule?", "Follow teacher instructions; know hazards", "Taste all chemicals", "Heat closed tubes toward face", "No goggles ever",
           "Process skills + safety."),
        _c(T, "hard", "Misconceptions are addressed by?", "Eliciting, confronting with evidence, reconstructing", "Ignoring them", "Punishment", "Only more lecture of same",
           "Conceptual change."),
        _c(T, "easy", "Living things typically?", "Grow, respire, reproduce (school list)", "Never need energy", "Are only plants", "Are only metals",
           "Bio basics."),
        _c(T, "hard", "Nature of science includes?", "Tentative, empirical, creative, social", "Never changing facts only", "Only famous men", "No experiments",
           "NOS."),
        _c(T, "medium", "Heat vs temperature?", "Heat is energy transfer; temperature is hotness measure", "Same always", "Temperature is energy stored as heat always in school key as identical", "Heat is only Celsius",
           "Common misconception pair."),
        _c(T, "easy", "Solids have?", "Definite shape and volume (school model)", "No volume", "No shape and no volume", "Only plasma",
           "States of matter."),
    ]
    T = "Social Studies Pedagogy"
    q += [
        _c(T, "easy", "SST integrates?", "History, geography, social/political life", "Only algebra", "Only coding", "Only PE",
           "Upper primary."),
        _c(T, "medium", "Source-based history teaching uses?", "Pictures, letters, artefacts, maps", "Only one textbook paragraph always", "Only dates list", "Avoid sources",
           "Historical thinking."),
        _c(T, "medium", "Map skills include?", "Direction, scale, symbols, locating", "Only colouring", "Only tracing borders without legend", "Memorising atlas page numbers",
           "Geography pedagogy."),
        _c(T, "hard", "Controversial issues in SST should be?", "Discussed with multiple perspectives and evidence", "Banned always", "Taught as one party line", "Ignored",
           "Democratic classroom."),
        _c(T, "easy", "Local government chapter connects to?", "Panchayat / municipality around the child", "Only UN HQ", "Only Mughal court", "Only banking",
           "Social and political life."),
        _c(T, "hard", "Chronology vs empathy in history?", "Both: time order and perspective taking", "Only dates", "Only stories with no time", "Only maps",
           "Aims of history."),
        _c(T, "medium", "Field visit in SST is for?", "First-hand observation", "Picnic only", "Avoiding syllabus", "Punishment",
           "Experiential."),
        _c(T, "easy", "Diversity chapter should avoid?", "Stereotypes and othering", "Maps", "Discussion", "Local examples",
           "Inclusive SST."),
    ]
    T = "Rajasthan Context for Teachers"
    q += [
        _c(T, "easy", "REET is conducted for?", "Teacher eligibility in Rajasthan (Level 1 & 2)", "UPSC CSE", "GATE CS only", "IBPS PO only",
           "State TET."),
        _c(T, "easy", "Level 1 REET is generally for?", "Classes 1–5", "Classes 11–12 only", "College only", "Only KG in all states identically named",
           "Grade 1 exam."),
        _c(T, "medium", "Level 2 REET is generally for?", "Classes 6–8", "Only class 12", "Only UPSC", "Only nursery",
           "Grade 2."),
        _c(T, "medium", "Rajasthan High Court principal seat?", "Jodhpur", "Jaipur as principal only", "Udaipur", "Kota",
           "Jaipur bench exists."),
        _c(T, "hard", "State TET scores are typically?", "Eligibility, not a job by themselves", "A guaranteed posting", "A UGC NET replacement", "A passport",
           "Qualify then recruitments."),
        _c(T, "easy", "Jaipur is known as?", "Pink City", "Blue only (Jodhpur)", "White only (Udaipur nickname set)", "Silicon Valley of India (Bengaluru)",
           "Rajasthan GK."),
        _c(T, "hard", "Thar desert pedagogy in EVS can start from?", "Local climate, water, livelihoods of west Rajasthan", "Only Amazon", "Only Alps", "Only Arctic",
           "Local to global."),
        _c(T, "medium", "Official language of Rajasthan state administration commonly?", "Hindi (with Rajasthani cultural languages in society)", "Only English legally exclusive", "Only Sanskrit in offices", "Only Urdu exclusive",
           "State context — verify latest official usage in current notifications."),
    ]
    return q


PEDAGOGY_TOPICS = [
    "Growth Development & Principles",
    "Piaget Vygotsky Kohlberg & Theories",
    "Inclusive Education & Assessment",
    "Learning Motivation & Classroom Processes",
    "Language Pedagogy",
    "Mathematics Pedagogy & Content",
    "EVS Pedagogy & Themes",
    "Science Pedagogy (Upper Primary)",
    "Social Studies Pedagogy",
    "Rajasthan Context for Teachers",
]


def pedagogy_notes() -> dict[str, dict]:
    def n(summary, why, sections, **kw):
        return dict(summary=summary, why=why, sections=sections, **kw)

    specs = {
        "Growth Development & Principles": n(
            "Principles of development, growth vs development, individual differences.",
            "CDP is 30 marks in CTET. Principles questions are almost definitional — learn the names and one classroom example each.",
            [
                ("Principles", ["Continuous, sequential, general-to-specific, cephalocaudal, proximodistal, individual differences, interaction of heredity-environment."]),
                ("Classroom", ["Plan for mixed pace; avoid labelling; observe motor and language milestones."]),
            ],
            minutes=16,
            checklist=["Cephalocaudal", "Growth vs development", "Individual differences"],
        ),
        "Piaget Vygotsky Kohlberg & Theories": n(
            "Cognitive, socio-cultural, and moral development theories asked every year.",
            "Match stage → age → hallmark. Vygotsky questions almost always mention ZPD or scaffolding or MKO.",
            [
                ("Piaget", ["Sensorimotor, preoperational, concrete, formal; assimilation/accommodation; conservation."]),
                ("Vygotsky", ["Social origin of mind, language, ZPD, scaffolding, more knowledgeable other."]),
                ("Kohlberg", ["Preconventional (punishment/instrumental), conventional (good boy/law), postconventional (social contract/universal ethics)."]),
            ],
            minutes=18,
            checklist=["Four Piaget stages", "ZPD", "Kohlberg levels"],
        ),
        "Inclusive Education & Assessment": n(
            "CWSN, RPWD spirit, IEP, formative vs summative, CCE, RTE.",
            "CTET language is rights-based: inclusion is the default, not a favour.",
            [
                ("Inclusion", ["Participate in neighbourhood school with accommodations; dyslexia/dyscalculia/ADHD as commonly asked."]),
                ("Assessment", ["For learning vs of learning; portfolios, rubrics; avoid one-shot labelling."]),
            ],
            minutes=16,
            checklist=["Formative vs summative", "IEP", "RTE 6–14"],
        ),
        "Learning Motivation & Classroom Processes": n(
            "Constructivism, motivation, questioning, errors, gender, multilingualism.",
            "NCF 2005/2023 vocabulary: child as constructor, knowledge as constructed, teacher as facilitator.",
            [
                ("Motivation", ["Intrinsic vs extrinsic; mastery goals beat fear goals."]),
                ("Processes", ["Wait time, peer talk, using errors, Bloom create, challenge stereotypes."]),
            ],
            minutes=15,
            checklist=["Constructivism", "Intrinsic motivation", "Use of errors"],
        ),
        "Language Pedagogy": n(
            "LSRW, phonics vs whole language, CLT, skimming/scanning, process writing.",
            "Language papers are half comprehension, half pedagogy MCQs. Don't skip pedagogy.",
            [
                ("Skills", ["Listen/speak first in natural acquisition; reading strategies; process writing."]),
                ("Methods", ["Grammar-translation limits; communicative tasks; home language as resource."]),
            ],
            minutes=15,
            checklist=["LSRW", "Skim vs scan", "CLT vs GT"],
        ),
        "Mathematics Pedagogy & Content": n(
            "Number sense, fractions, Van Hiele, CPA, word problems, math anxiety.",
            "CTET maths is not CAT. Pedagogy + class 1–5 (Paper I) or 6–8 (Paper II) content.",
            [
                ("Pedagogy", ["Concrete→pictorial→abstract; multiple strategies; talk about methods."]),
                ("Content", ["Place value, operations, fractions, geometry, measurement, data handling."]),
            ],
            minutes=16,
            checklist=["Place value", "CPA", "Van Hiele"],
        ),
        "EVS Pedagogy & Themes": n(
            "Integrated EVS, NCERT themes, local context, observation.",
            "Paper I EVS is theme-based. Think Family, Food, Water, Shelter, Travel, Things We Make.",
            [
                ("Themes", ["Web a theme to science + social + values (water: source, conservation, gender of fetching water)."]),
                ("Method", ["Observe, record, discuss, activity; neighbourhood first."]),
            ],
            minutes=15,
            checklist=["Integrated EVS", "Six theme names", "Local to global"],
        ),
        "Science Pedagogy (Upper Primary)": n(
            "Enquiry, scientific method, misconceptions, NOS, safety.",
            "Paper II science: content from NCERT 6–8 + how science is learned.",
            [
                ("Enquiry", ["Question, hypothesize, experiment, evidence, communicate."]),
                ("Misconceptions", ["Elicit → conflict → reconstruct; heat vs temperature classic."]),
            ],
            minutes=15,
            checklist=["Process of science", "Misconception cycle", "Lab safety"],
        ),
        "Social Studies Pedagogy": n(
            "History sources, map skills, political life, diversity, controversial issues.",
            "SST is not a date dump. CTET asks how you would teach a chapter.",
            [
                ("History", ["Sources, chronology, empathy, local history."]),
                ("Geo/civics", ["Scale and symbols; panchayat around the child; diversity without stereotypes."]),
            ],
            minutes=15,
            checklist=["Sources", "Map skills", "Local government"],
        ),
        "Rajasthan Context for Teachers": n(
            "REET levels, state GK useful for REET, localising EVS.",
            "REET repeats CTET-like CDP and also asks Rajasthan-specific GK/education context.",
            [
                ("Exam", ["Level 1: I–V; Level 2: VI–VIII; TET is eligibility."]),
                ("Localise", ["Desert, water, forts, fairs, crafts as EVS/SST examples."]),
            ],
            minutes=12,
            checklist=["Level 1 vs 2", "Jodhpur HC", "Local EVS examples"],
        ),
    }
    return notes_from_specs(specs)
