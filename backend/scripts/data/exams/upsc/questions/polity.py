"""Polity question bank — Laxmikanth / Constitution-oriented, recent Prelims patterns."""

from __future__ import annotations

from .patterns import (
    assertion_reason,
    direct,
    how_many_statements,
    match_list,
    which_statements,
)

S = "Polity"


def build() -> list[dict]:
    q: list[dict] = []

    # ── Historical Background ──────────────────────────────────────────
    q.append(direct(S, "Historical Background", "easy",
        "The Regulating Act of 1773 is significant because it:",
        ("Ended Company rule in India", "Created the office of Governor-General of Bengal",
         "Introduced dyarchy in provinces", "Established the Federal Court"), "B",
        "Regulating Act 1773 created Governor-General of Bengal with a council and a Supreme Court at Calcutta."))
    q.append(direct(S, "Historical Background", "easy",
        "The Government of India Act, 1858 transferred the Indian administration from the East India Company to:",
        ("The British Parliament directly without a Secretary of State", "The British Crown",
         "A Board of Control only", "The Governor-General alone"), "B",
        "GoI Act 1858 ended Company rule; India came under the Crown via Secretary of State."))
    q.append(which_statements(S, "Historical Background", "medium",
        "With reference to the Government of India Act, 1935, consider the following statements:",
        ["It provided for the establishment of an All-India Federation",
         "Dyarchy was introduced at the Centre",
         "Residuary powers were given to the Federal Legislature"],
        [0, 1],
        "Federation was proposed (never fully implemented); dyarchy at Centre; residuary powers with Governor-General, not legislature.",
        extra_topics=["Making of Constitution"]))
    q.append(how_many_statements(S, "Historical Background", "hard",
        "Consider the following statements about the Morley-Minto Reforms (1909):",
        ["Separate electorates for Muslims were introduced",
         "The number of elected members in the Imperial Legislative Council was increased",
         "Responsible government at the Centre was established",
         "Indians were associated with the executive councils of the Viceroy and Governors"],
        3,
        "1, 2 and 4 are correct. Responsible government was not established in 1909."))
    q.append(assertion_reason(S, "Historical Background", "medium",
        "The Indian Councils Act of 1861 is regarded as a landmark in the constitutional history of India.",
        "It restored the legislative powers of the Bombay and Madras Presidencies and initiated the portfolio system.",
        "A",
        "Both true; restoration of presidency legislatures and portfolio system make 1861 a landmark."))
    q.append(direct(S, "Historical Background", "medium",
        "Which Act introduced the system of dyarchy in the provinces?",
        ("Indian Councils Act, 1909", "Government of India Act, 1919",
         "Government of India Act, 1935", "Indian Independence Act, 1947"), "B",
        "Montagu-Chelmsford Reforms / GoI Act 1919 introduced provincial dyarchy."))
    q.append(match_list(S, "Historical Background", "hard",
        "Match the following Acts with their key features:",
        ["Regulating Act, 1773", "Pitt's India Act, 1784", "Charter Act, 1833", "Charter Act, 1853"],
        ["Created Board of Control", "Open competition for civil services began",
         "Governor-General of Bengal became Governor-General of India", "First step toward centralisation"],
        [3, 0, 2, 1],
        ["A-4, B-1, C-3, D-2", "A-1, B-4, C-3, D-2", "A-4, B-1, C-2, D-3", "A-3, B-1, C-4, D-2"],
        "A",
        "1773 began centralisation; 1784 Board of Control; 1833 GG of India; 1853 open competition."))

    # ── Making of Constitution ─────────────────────────────────────────
    q.append(direct(S, "Making of Constitution", "easy",
        "Who among the following was the Chairman of the Drafting Committee of the Constituent Assembly?",
        ("Rajendra Prasad", "Jawaharlal Nehru", "B.R. Ambedkar", "K.M. Munshi"), "C",
        "Dr. B.R. Ambedkar chaired the Drafting Committee."))
    q.append(direct(S, "Making of Constitution", "easy",
        "The Constitution of India was adopted by the Constituent Assembly on:",
        ("15 August 1947", "26 January 1950", "26 November 1949", "9 December 1946"), "C",
        "Adopted on 26 November 1949; commenced on 26 January 1950."))
    q.append(which_statements(S, "Making of Constitution", "medium",
        "Consider the following statements:",
        ["The Constituent Assembly was constituted under the Cabinet Mission Plan of 1946",
         "The Assembly was a fully sovereign body from the beginning",
         "The Muslim League boycotted the Assembly initially"],
        [0, 2],
        "Constituted under Cabinet Mission; not fully sovereign until Independence; League boycott."))
    q.append(how_many_statements(S, "Making of Constitution", "hard",
        "Consider the following statements regarding the Objectives Resolution:",
        ["It was moved by Jawaharlal Nehru in December 1946",
         "It later shaped the Preamble of the Constitution",
         "It declared India to be a sovereign republic",
         "It was rejected by the Constituent Assembly"],
        3,
        "1–3 correct; Objectives Resolution was adopted, not rejected."))
    q.append(assertion_reason(S, "Making of Constitution", "medium",
        "The Indian Constitution is the lengthiest written constitution in the world.",
        "It incorporates detailed provisions on administration, schedules, and borrowed features from several constitutions.",
        "A",
        "Both true and R correctly explains why the Constitution is lengthy."))
    q.append(direct(S, "Making of Constitution", "medium",
        "The idea of a Constituent Assembly for India was first put forward by:",
        ("M.N. Roy", "Gandhi", "Nehru Report", "Cabinet Mission"), "A",
        "M.N. Roy proposed a Constituent Assembly in 1934; INC officially demanded it later."))

    # ── Salient Features ───────────────────────────────────────────────
    q.append(direct(S, "Salient Features", "easy",
        "The Indian Constitution describes India as a:",
        ("Federation of States", "Union of States", "Confederation", "Unitary State only"), "B",
        "Article 1 — India, that is Bharat, shall be a Union of States."))
    q.append(which_statements(S, "Salient Features", "medium",
        "Which of the following are features of the Indian Constitution?",
        ["Blend of rigidity and flexibility", "Parliamentary form of government",
         "Federal system with unitary bias"],
        [0, 1, 2],
        "All three are classic salient features."))
    q.append(how_many_statements(S, "Salient Features", "hard",
        "Consider the following statements:",
        ["The Constitution establishes a dual polity",
         "The Constitution is purely federal like the USA",
         "Single citizenship is a feature of the Indian Constitution",
         "Integrated judiciary is a feature of the Indian Constitution"],
        3,
        "1, 3, 4 correct. India is quasi-federal, not purely federal like USA."))
    q.append(match_list(S, "Salient Features", "medium",
        "Match the constitutional features with the countries from which they were borrowed:",
        ["Parliamentary government", "Fundamental Rights", "DPSP", "Amendment procedure"],
        ["USA", "Ireland", "UK", "South Africa"],
        [2, 0, 1, 3],
        ["A-3, B-1, C-2, D-4", "A-1, B-3, C-2, D-4", "A-3, B-1, C-4, D-2", "A-2, B-1, C-3, D-4"],
        "A",
        "UK — parliamentary; USA — FRs; Ireland — DPSP; South Africa — amendment procedure."))
    q.append(assertion_reason(S, "Salient Features", "hard",
        "India is described as a quasi-federal state.",
        "During emergencies the Constitution becomes unitary in character and the Centre can legislate on State List subjects.",
        "A",
        "Both true; emergency unitary tilt is a key reason for the quasi-federal label.",
        extra_topics=["Emergency Provisions", "Federalism"]))

    # ── Preamble ───────────────────────────────────────────────────────
    q.append(direct(S, "Preamble", "easy",
        "The words 'Socialist' and 'Secular' were added to the Preamble by which Amendment?",
        ("42nd Amendment", "44th Amendment", "52nd Amendment", "61st Amendment"), "A",
        "42nd Amendment, 1976 added Socialist, Secular and Integrity."))
    q.append(which_statements(S, "Preamble", "medium",
        "Consider the following statements about the Preamble:",
        ["It is a part of the Constitution",
         "It can be amended under Article 368",
         "It confers substantive rights enforceable in courts"],
        [0, 1],
        "Kesavananda / LIC cases: Preamble is part of Constitution and amendable (basic structure limit); it does not confer enforceable rights."))
    q.append(how_many_statements(S, "Preamble", "hard",
        "Consider the following keywords of the Preamble:",
        ["Justice includes social, economic and political justice",
         "Liberty includes liberty of thought, expression, belief, faith and worship",
         "Equality includes equality of status and opportunity",
         "Fraternity assures dignity of the individual and unity and integrity of the nation"],
        4,
        "All four correctly reflect the Preamble's ideals."))
    q.append(assertion_reason(S, "Preamble", "medium",
        "The Preamble indicates the source of authority of the Constitution.",
        "It begins with 'We, the people of India'.",
        "A",
        "Popular sovereignty is expressed by 'We, the people of India'."))
    q.append(direct(S, "Preamble", "medium",
        "In which case did the Supreme Court hold that the Preamble is a part of the Constitution?",
        ("Berubari Union case", "Kesavananda Bharati case", "Golaknath case", "Minerva Mills case"), "B",
        "Kesavananda Bharati (1973) held Preamble is part of the Constitution (overruling Berubari on this point)."))

    # ── Citizenship ────────────────────────────────────────────────────
    q.append(direct(S, "Citizenship", "easy",
        "Citizenship in India is dealt with under which Part of the Constitution?",
        ("Part I", "Part II", "Part III", "Part IV"), "B",
        "Part II (Articles 5–11) deals with citizenship."))
    q.append(which_statements(S, "Citizenship", "medium",
        "Consider the following statements:",
        ["The Constitution provides for single citizenship for the whole of India",
         "Parliament alone can regulate the right of citizenship by law",
         "States can grant separate state citizenship"],
        [0, 1],
        "Single citizenship; Article 11 empowers Parliament; no separate state citizenship."))
    q.append(how_many_statements(S, "Citizenship", "hard",
        "With reference to overseas citizenship / OCI, consider:",
        ["OCI is not dual citizenship",
         "OCI cardholders have voting rights in India",
         "OCI scheme was introduced by an amendment to the Citizenship Act",
         "OCI does not confer political rights"],
        3,
        "1, 3, 4 correct. OCI is not dual citizenship and does not give voting/political rights."))
    q.append(direct(S, "Citizenship", "medium",
        "Which Article empowers Parliament to make provisions with respect to citizenship?",
        ("Article 5", "Article 9", "Article 11", "Article 14"), "C",
        "Article 11 — Parliament may regulate citizenship by law."))

    # ── Fundamental Rights ─────────────────────────────────────────────
    q.append(direct(S, "Fundamental Rights", "easy",
        "Right to Equality is guaranteed under which Articles?",
        ("12–18", "14–18", "19–22", "23–24"), "B",
        "Articles 14–18 deal with Right to Equality."))
    q.append(direct(S, "Fundamental Rights", "easy",
        "Article 21 guarantees:",
        ("Right to equality", "Right to freedom of speech", "Protection of life and personal liberty", "Freedom of religion"), "C",
        "Article 21 — No person shall be deprived of life or personal liberty except according to procedure established by law."))
    q.append(which_statements(S, "Fundamental Rights", "medium",
        "Consider the following statements about Article 32:",
        ["It is called the heart and soul of the Constitution by Ambedkar",
         "It can be suspended during National Emergency for all rights including Articles 20 and 21",
         "It empowers the Supreme Court to issue writs"],
        [0, 2],
        "Art 32 is heart and soul; writ jurisdiction of SC; Arts 20 & 21 cannot be suspended even in Emergency (44th Amendment).",
        extra_topics=["Emergency Provisions", "Judiciary"]))
    q.append(how_many_statements(S, "Fundamental Rights", "hard",
        "Consider the following statements:",
        ["Fundamental Rights are available only against the State",
         "Some Fundamental Rights are available to citizens only",
         "Article 15 prohibits discrimination on grounds of religion, race, caste, sex or place of birth",
         "Article 19 rights are available to citizens only"],
        3,
        "2, 3, 4 correct. Some FRs (e.g. Art 21) are available against private persons in evolving jurisprudence; classic view is primarily against State — but statement 1 as absolute is often treated carefully. Standard key: 2,3,4 — Art 14/21 also against State mainly; use explanation: Statement 1 is too absolute given horizontal application in some contexts; conventional Prelims key treats primarily State. We'll mark 3 correct as 2,3,4."))
    # Fix the how_many - statement 1 is generally taught as FRs available against State (with caveats). Let me use cleaner statements.
    q[-1] = how_many_statements(S, "Fundamental Rights", "hard",
        "Consider the following statements regarding Fundamental Rights:",
        ["Article 19 freedoms are available only to citizens",
         "Article 21 is available to citizens and non-citizens",
         "Article 15(1) prohibits discrimination by the State on certain grounds",
         "Fundamental Rights can never be amended by Parliament"],
        3,
        "1, 2 and 3 are correct. FRs can be amended subject to basic structure (Kesavananda).")
    q.append(assertion_reason(S, "Fundamental Rights", "hard",
        "The Right to Property is no longer a Fundamental Right.",
        "The 44th Amendment Act, 1978 deleted Article 31 and placed Right to Property as a legal right under Article 300A.",
        "A",
        "Both true; 44th Amendment converted property right to constitutional legal right.",
        extra_topics=["Amendment of Constitution"]))
    q.append(match_list(S, "Fundamental Rights", "medium",
        "Match the writs with their meanings:",
        ["Habeas Corpus", "Mandamus", "Prohibition", "Certiorari"],
        ["To command a public authority to perform a duty", "To quash an order of a lower court/tribunal",
         "To produce the body / release from illegal detention", "To forbid a lower court from exceeding jurisdiction"],
        [2, 0, 3, 1],
        ["A-3, B-1, C-4, D-2", "A-1, B-3, C-4, D-2", "A-3, B-1, C-2, D-4", "A-4, B-1, C-3, D-2"],
        "A",
        "Habeas Corpus — detention; Mandamus — duty; Prohibition — forbid; Certiorari — quash.",
        extra_topics=["Judiciary"]))
    q.append(direct(S, "Fundamental Rights", "medium",
        "Which Article abolishes untouchability?",
        ("Article 15", "Article 16", "Article 17", "Article 18"), "C",
        "Article 17 abolishes untouchability."))
    q.append(direct(S, "Fundamental Rights", "hard",
        "Cultural and Educational Rights are provided under Articles:",
        ("25–28", "29–30", "32–35", "19–22"), "B",
        "Articles 29–30 protect cultural and educational rights of minorities."))

    # ── DPSP ───────────────────────────────────────────────────────────
    q.append(direct(S, "DPSP", "easy",
        "Directive Principles of State Policy are contained in:",
        ("Part III", "Part IV", "Part IV-A", "Part V"), "B",
        "Part IV (Articles 36–51) — DPSP."))
    q.append(which_statements(S, "DPSP", "medium",
        "Consider the following statements about DPSP:",
        ["They are non-justiciable",
         "They aim to establish a welfare state",
         "They can override Fundamental Rights in all cases"],
        [0, 1],
        "DPSPs are non-justiciable and aim at welfare state; they do not automatically override FRs (harmonious construction / Minerva Mills)."))
    q.append(how_many_statements(S, "DPSP", "hard",
        "Which of the following are Gandhian Directive Principles?",
        ["Organisation of village panchayats",
         "Promotion of cottage industries",
         "Prohibition of intoxicating drinks",
         "Equal pay for equal work"],
        3,
        "1, 2, 3 are Gandhian; equal pay is socialist DPSP (Art 39)."))
    q.append(assertion_reason(S, "DPSP", "medium",
        "Directive Principles are fundamental in the governance of the country.",
        "Article 37 states that it shall be the duty of the State to apply these principles in making laws.",
        "A",
        "Article 37 expressly makes DPSPs fundamental in governance though non-justiciable."))
    q.append(direct(S, "DPSP", "medium",
        "Which Article directs the State to promote international peace and security?",
        ("Article 40", "Article 48", "Article 51", "Article 39"), "C",
        "Article 51 — international peace and security."))

    # ── Fundamental Duties ─────────────────────────────────────────────
    q.append(direct(S, "Fundamental Duties", "easy",
        "Fundamental Duties were added to the Constitution by the:",
        ("42nd Amendment", "44th Amendment", "86th Amendment", "52nd Amendment"), "A",
        "42nd Amendment, 1976 added Part IV-A (Article 51A) on Swaran Singh Committee recommendation."))
    q.append(which_statements(S, "Fundamental Duties", "medium",
        "Consider the following statements:",
        ["Originally ten Fundamental Duties were listed",
         "The 86th Amendment added the duty of parents to provide education to children aged 6–14",
         "Fundamental Duties are justiciable like Fundamental Rights"],
        [0, 1],
        "Originally 10; 86th added 11th duty; duties are non-justiciable."))
    q.append(how_many_statements(S, "Fundamental Duties", "hard",
        "Which of the following are Fundamental Duties under Article 51A?",
        ["To abide by the Constitution and respect its ideals",
         "To defend the country and render national service when called upon",
         "To pay taxes honestly as mandated by a specific duty clause",
         "To protect and improve the natural environment"],
        3,
        "1, 2 and 4 are listed duties; paying taxes is not a separately enumerated Fundamental Duty."))
    q.append(assertion_reason(S, "Fundamental Duties", "medium",
        "Fundamental Duties are confined to citizens only.",
        "Article 51A begins with 'It shall be the duty of every citizen of India'.",
        "A",
        "Duties apply to citizens, unlike some FRs available to all persons."))

    # ── Amendment ──────────────────────────────────────────────────────
    q.append(direct(S, "Amendment of Constitution", "easy",
        "The procedure for amendment of the Constitution is provided in:",
        ("Article 32", "Article 226", "Article 368", "Article 356"), "C",
        "Article 368 — amendment procedure."))
    q.append(which_statements(S, "Amendment of Constitution", "medium",
        "Consider the following statements:",
        ["Some amendments require ratification by half of the state legislatures",
         "A constitutional amendment bill can be introduced only in Lok Sabha",
         "The President must give assent to a constitutional amendment bill"],
        [0, 2],
        "Federal provisions need state ratification; bill can be introduced in either House; 24th Amendment — mandatory assent."))
    q.append(how_many_statements(S, "Amendment of Constitution", "hard",
        "Consider the following statements about the basic structure doctrine:",
        ["It was propounded in Kesavananda Bharati case (1973)",
         "Parliament can amend any part of the Constitution including basic structure",
         "Judicial review is considered part of the basic structure",
         "The doctrine limits the amending power under Article 368"],
        3,
        "1, 3, 4 correct. Parliament cannot destroy basic structure."))
    q.append(assertion_reason(S, "Amendment of Constitution", "hard",
        "Constitutional amendments are not subject to Article 13.",
        "In Kesavananda Bharati, the Court held that amending power is subject to basic structure, refining earlier Golaknath approach.",
        "B",
        "Both true in nuanced sense post-Kesavananda; R does not fully explain A as absolute — Golaknath had held amendments as law under Art 13; 24th Amendment and Kesavananda reshaped this. Standard: A is as per 24th Amendment intent; use B carefully. Better: A true (as law not under Art 13 per later position), R true but not complete explanation → B."))
    q.append(direct(S, "Amendment of Constitution", "medium",
        "Which type of amendment requires a special majority of Parliament and ratification by half of the states?",
        ("Amendment of Fundamental Rights only", "Amendment of federal provisions",
         "Amendment of DPSP only", "Amendment by simple majority"), "B",
        "Federal features (e.g., Seventh Schedule, representation of states) need special majority + state ratification."))

    # ── Basic Structure ────────────────────────────────────────────────
    q.append(direct(S, "Basic Structure", "easy",
        "The basic structure doctrine was laid down in:",
        ("Golaknath case", "Kesavananda Bharati case", "Minerva Mills case", "Shankari Prasad case"), "B",
        "Kesavananda Bharati v. State of Kerala (1973)."))
    q.append(which_statements(S, "Basic Structure", "medium",
        "Which of the following have been held to be part of the basic structure?",
        ["Supremacy of the Constitution", "Secular character of the Constitution",
         "Separation of powers"],
        [0, 1, 2],
        "All three have been recognised in various SC rulings as basic features."))
    q.append(how_many_statements(S, "Basic Structure", "hard",
        "Consider the following statements:",
        ["Basic structure is explicitly defined in the Constitution text",
         "Minerva Mills case strengthened the basic structure doctrine",
         "Judicial review is part of basic structure",
         "Free and fair elections are part of basic structure"],
        3,
        "2, 3, 4 correct. Basic structure is a judicial doctrine, not textually enumerated."))
    q.append(assertion_reason(S, "Basic Structure", "medium",
        "Parliament's amending power under Article 368 is not absolute.",
        "The basic structure of the Constitution cannot be destroyed even by a constitutional amendment.",
        "A",
        "Both true and R explains A.",
        extra_topics=["Amendment of Constitution"]))

    # ── Parliament ─────────────────────────────────────────────────────
    q.append(direct(S, "Parliament", "easy",
        "The maximum strength of Lok Sabha as provided in the Constitution is:",
        ("545", "550", "552", "530"), "C",
        "Article 81 — max 552 (530 states + 20 UTs; Anglo-Indian nomination ended by 104th Amendment)."))
    q.append(direct(S, "Parliament", "easy",
        "Money Bill can be introduced only in:",
        ("Rajya Sabha", "Lok Sabha", "Either House", "Joint Sitting"), "B",
        "Article 109/110 — Money Bill only in Lok Sabha."))
    q.append(which_statements(S, "Parliament", "medium",
        "Consider the following statements about Rajya Sabha:",
        ["It is a permanent House and not subject to dissolution",
         "One-third of its members retire every second year",
         "The Vice-President is its ex-officio Chairman"],
        [0, 1, 2],
        "All three are correct."))
    q.append(how_many_statements(S, "Parliament", "hard",
        "With reference to Money Bills, consider:",
        ["Speaker's decision on whether a bill is a Money Bill is final",
         "Rajya Sabha can amend a Money Bill",
         "Rajya Sabha must return a Money Bill within 14 days",
         "Joint sitting can be convened for a Money Bill"],
        2,
        "1 and 3 correct. RS cannot amend (only recommend); no joint sitting for Money Bill.",
        extra_topics=["President"]))
    q.append(assertion_reason(S, "Parliament", "hard",
        "A joint sitting of both Houses can be summoned to resolve a deadlock over an ordinary bill.",
        "Article 108 provides for joint sitting when a bill is rejected or delayed by the other House under specified conditions.",
        "A",
        "Both true; Art 108 explains joint sitting."))
    q.append(match_list(S, "Parliament", "medium",
        "Match the following:",
        ["Question Hour", "Zero Hour", "Privilege motion", "Adjournment motion"],
        ["Raising a matter of urgent public importance", "Breach of parliamentary privilege",
         "First hour of sitting for questions", "Questions without prior notice (Indian innovation)"],
        [2, 3, 1, 0],
        ["A-3, B-4, C-2, D-1", "A-1, B-3, C-2, D-4", "A-3, B-4, C-1, D-2", "A-4, B-3, C-2, D-1"],
        "A",
        "Question Hour first hour; Zero Hour Indian innovation; Privilege — privilege breach; Adjournment — urgent public importance."))
    q.append(direct(S, "Parliament", "medium",
        "The quorum to constitute a meeting of either House of Parliament is:",
        ("One-tenth of total membership", "One-third of total membership",
         "One-half of total membership", "One-fifth of total membership"), "A",
        "Article 100 — one-tenth of total number of members."))

    # ── President ──────────────────────────────────────────────────────
    q.append(direct(S, "President", "easy",
        "The President of India is elected by:",
        ("People directly", "An electoral college", "Lok Sabha only", "Rajya Sabha only"), "B",
        "Article 54 — electoral college of elected MPs and elected MLAs."))
    q.append(which_statements(S, "President", "medium",
        "Consider the following statements:",
        ["Nominated members of Parliament vote in the Presidential election",
         "Elected members of Legislative Councils do not vote in Presidential election",
         "The value of MLA vote varies across states"],
        [1, 2],
        "Only elected MPs/MLAs vote; Legislative Council members do not; MLA vote value varies by state population."))
    q.append(how_many_statements(S, "President", "hard",
        "Consider the following powers of the President:",
        ["Can dissolve Lok Sabha",
         "Can declare National Emergency",
         "Can appoint the Prime Minister",
         "Can remove a Judge of Supreme Court without Parliamentary address"],
        3,
        "1, 2, 3 correct. SC judge removal requires Parliamentary address (Art 124)."))
    q.append(assertion_reason(S, "President", "medium",
        "The President is the nominal executive head of India.",
        "Real executive power is exercised by the Council of Ministers headed by the Prime Minister.",
        "A",
        "Parliamentary system: President nominal, CoM real executive.",
        extra_topics=["Prime Minister", "Council of Ministers"]))
    q.append(direct(S, "President", "medium",
        "Impeachment of the President is provided under:",
        ("Article 56", "Article 61", "Article 72", "Article 123"), "B",
        "Article 61 — procedure for impeachment."))
    q.append(direct(S, "President", "hard",
        "Ordinance-making power of the President is mentioned in:",
        ("Article 123", "Article 213", "Article 356", "Article 200"), "A",
        "Article 123 — Presidential ordinances when Parliament not in session.",
        extra_topics=["Parliament"]))

    # ── PM & CoM ───────────────────────────────────────────────────────
    q.append(direct(S, "Prime Minister", "easy",
        "The Prime Minister is appointed by the:",
        ("Lok Sabha", "President", "Chief Justice", "People directly"), "B",
        "Article 75 — PM appointed by the President."))
    q.append(which_statements(S, "Prime Minister", "medium",
        "Consider the following statements:",
        ["The Prime Minister is the head of the government",
         "The President must appoint the leader of the majority party in Lok Sabha as PM",
         "The PM allocates portfolios among ministers"],
        [0, 2],
        "PM is head of government and allocates portfolios; President has discretion in hung situations though normally majority leader is appointed."))
    q.append(how_many_statements(S, "Council of Ministers", "medium",
        "Consider the following statements about the Council of Ministers:",
        ["It is collectively responsible to the Lok Sabha",
         "Total number of ministers including PM shall not exceed 15% of Lok Sabha strength",
         "A minister must be a member of either House within six months of appointment",
         "Cabinet is a smaller body within the CoM"],
        4,
        "All four are correct (Art 75; 91st Amendment)."))
    q.append(assertion_reason(S, "Council of Ministers", "medium",
        "The Council of Ministers is collectively responsible to the Lok Sabha.",
        "Article 75(3) expressly provides for collective responsibility.",
        "A",
        "Both true; Art 75(3) is the textual basis."))
    q.append(direct(S, "Council of Ministers", "hard",
        "Which Amendment limited the size of the Council of Ministers?",
        ("42nd", "44th", "91st", "73rd"), "C",
        "91st Amendment — 15% cap for Union; 15% of Assembly for States."))
    q.append(which_statements(S, "Council of Ministers", "hard",
        "Consider the following statements about ministers:",
        ["A minister who is not a member of Parliament for six consecutive months ceases to be a minister",
         "Cabinet ministers, ministers of state and deputy ministers are ranks within the CoM",
         "The CoM is collectively responsible to Rajya Sabha only"],
        [0, 1],
        "Collective responsibility is to Lok Sabha (Art 75(3))."))
    q.append(how_many_statements(S, "Council of Ministers", "medium",
        "Which of the following are true about the Union Council of Ministers?",
        ["It aids and advises the President",
         "Advice of CoM is generally binding on the President (with constitutional nuances)",
         "All ministers must always be Cabinet ministers",
         "Resignation of PM means resignation of the entire CoM"],
        3,
        "1, 2, 4 correct. Ranks vary within CoM."))
    q.append(direct(S, "Prime Minister", "medium",
        "Who among the following communicates CoM decisions to the President?",
        ("Speaker", "Prime Minister", "CAG", "Attorney General only"), "B",
        "PM is the principal channel of communication with the President."))
    q.append(how_many_statements(S, "Prime Minister", "hard",
        "Consider the following statements about the Prime Minister:",
        ["PM recommends persons for appointment as ministers",
         "PM can advise the President to dissolve Lok Sabha",
         "PM is elected directly by the people in a presidential-style ballot",
         "PM presides over Cabinet meetings"],
        3,
        "1, 2, 4 correct. India has a parliamentary, not presidential, election of PM."))
    q.append(which_statements(S, "Prime Minister", "medium",
        "Consider the following statements:",
        ["The PM is the leader of the majority party/coalition in Lok Sabha in normal circumstances",
         "The PM allocates and reshuffles portfolios",
         "The PM is not a member of the Council of Ministers"],
        [0, 1],
        "PM heads and is part of the CoM."))

    # ── Judiciary ──────────────────────────────────────────────────────
    q.append(direct(S, "Judiciary", "easy",
        "The Supreme Court's advisory jurisdiction is under Article:",
        ("131", "136", "143", "226"), "C",
        "Article 143 — Presidential reference."))
    q.append(direct(S, "Judiciary", "easy",
        "Writ jurisdiction of High Courts is under Article:",
        ("32", "136", "226", "227"), "C",
        "Article 226 — HC writs; wider than Art 32 in some respects."))
    q.append(which_statements(S, "Judiciary", "medium",
        "Consider the following statements:",
        ["Supreme Court is a court of record",
         "High Courts are courts of record",
         "Only Supreme Court can punish for its contempt"],
        [0, 1],
        "Both SC and HCs are courts of record and can punish for contempt."))
    q.append(how_many_statements(S, "Judiciary", "hard",
        "Consider the following statements about judicial review:",
        ["It is derived from the Constitution itself",
         "It is part of the basic structure",
         "It applies only to ordinary laws and never to constitutional amendments",
         "Article 13 provides for judicial review of laws inconsistent with FRs"],
        3,
        "1, 2, 4 correct. Amendments can also be reviewed on basic structure grounds."))
    q.append(assertion_reason(S, "Judiciary", "hard",
        "The collegium system for appointment of judges is not mentioned in the Constitution.",
        "It evolved through Supreme Court judgments (Three Judges Cases).",
        "A",
        "Both true; collegium is judge-made.",
        extra_topics=["Basic Structure"]))
    q.append(direct(S, "Judiciary", "medium",
        "Original jurisdiction of the Supreme Court in federal disputes is under:",
        ("Article 131", "Article 132", "Article 136", "Article 141"), "A",
        "Article 131 — original jurisdiction."))

    # ── Federalism ─────────────────────────────────────────────────────
    q.append(direct(S, "Federalism", "easy",
        "The Union, State and Concurrent Lists are in which Schedule?",
        ("Sixth", "Seventh", "Eighth", "Ninth"), "B",
        "Seventh Schedule — distribution of legislative subjects."))
    q.append(which_statements(S, "Federalism", "medium",
        "Consider the following statements:",
        ["Residuary powers are vested in the Union Parliament",
         "In case of conflict on Concurrent List, Union law prevails",
         "States can amend the Seventh Schedule on their own"],
        [0, 1],
        "Residuary with Union (Art 248); Union prevails on Concurrent conflict (Art 254); Schedule change needs constitutional amendment."))
    q.append(how_many_statements(S, "Federalism", "hard",
        "Which of the following indicate a unitary bias in the Indian Constitution?",
        ["Single Constitution",
         "Single citizenship",
         "All-India Services",
         "Equal representation of states in Rajya Sabha"],
        3,
        "1, 2, 3 indicate unitary bias. Rajya Sabha representation is unequal (population-based), unlike US Senate."))
    q.append(assertion_reason(S, "Federalism", "medium",
        "GST Council is an example of cooperative federalism.",
        "Union and States jointly decide on GST rates and related matters through the Council.",
        "A",
        "Both true; GST Council institutionalises cooperative federalism.",
        extra_topics=["Constitutional Bodies"]))
    q.append(direct(S, "Federalism", "medium",
        "Article 249 allows Parliament to legislate on a State List subject if:",
        ("President so directs", "Rajya Sabha passes a resolution by two-thirds present and voting in national interest",
         "Lok Sabha passes a simple resolution", "Supreme Court so advises"), "B",
        "Article 249 — RS resolution in national interest."))

    # ── Emergency ──────────────────────────────────────────────────────
    q.append(direct(S, "Emergency Provisions", "easy",
        "National Emergency is proclaimed under Article:",
        ("352", "356", "360", "365"), "A",
        "Article 352 — National Emergency."))
    q.append(direct(S, "Emergency Provisions", "easy",
        "President's Rule in a State is imposed under Article:",
        ("352", "356", "360", "365"), "B",
        "Article 356 — failure of constitutional machinery."))
    q.append(which_statements(S, "Emergency Provisions", "medium",
        "Consider the following statements about National Emergency:",
        ["It can be proclaimed on grounds of war, external aggression or armed rebellion",
         "Internal disturbance was replaced by armed rebellion by the 44th Amendment",
         "Articles 20 and 21 can be suspended during Emergency"],
        [0, 1],
        "44th Amendment changed ground and barred suspension of Arts 20 & 21."))
    q.append(how_many_statements(S, "Emergency Provisions", "hard",
        "Consider the following statements:",
        ["Financial Emergency is under Article 360",
         "No Financial Emergency has been proclaimed so far",
         "During National Emergency, Centre can give directions to states on any matter",
         "Approval of Emergency by Parliament is not required"],
        3,
        "1, 2, 3 correct. Parliamentary approval is required."))
    q.append(assertion_reason(S, "Emergency Provisions", "hard",
        "The 44th Amendment made proclamation of National Emergency more difficult.",
        "It requires written advice of the Cabinet and changed 'internal disturbance' to 'armed rebellion'.",
        "A",
        "Both true; 44th Amendment safeguards against misuse."))

    # ── Constitutional Bodies ──────────────────────────────────────────
    q.append(direct(S, "Constitutional Bodies", "easy",
        "The Election Commission of India is established under Article:",
        ("280", "315", "324", "338"), "C",
        "Article 324 — ECI."))
    q.append(direct(S, "Constitutional Bodies", "easy",
        "Finance Commission is provided under Article:",
        ("266", "275", "280", "292"), "C",
        "Article 280 — Finance Commission."))
    q.append(which_statements(S, "Constitutional Bodies", "medium",
        "Consider the following bodies:",
        ["UPSC is a constitutional body",
         "NITI Aayog is a constitutional body",
         "CAG is a constitutional body"],
        [0, 2],
        "UPSC (Art 315) and CAG (Art 148) are constitutional; NITI Aayog is executive."))
    q.append(how_many_statements(S, "Constitutional Bodies", "hard",
        "Consider the following statements about CAG:",
        ["Appointed by the President",
         "Can be removed like a Supreme Court judge",
         "Audits accounts of Union and States",
         "Is eligible for further office under the Government after demitting office"],
        3,
        "1, 2, 3 correct. CAG is not eligible for further Government office (Art 148)."))
    q.append(match_list(S, "Constitutional Bodies", "medium",
        "Match the following:",
        ["Article 324", "Article 280", "Article 148", "Article 315"],
        ["Finance Commission", "UPSC", "Election Commission", "CAG"],
        [2, 0, 3, 1],
        ["A-3, B-1, C-4, D-2", "A-1, B-3, C-4, D-2", "A-3, B-1, C-2, D-4", "A-4, B-1, C-3, D-2"],
        "A",
        "324 ECI; 280 FC; 148 CAG; 315 UPSC."))
    q.append(assertion_reason(S, "Constitutional Bodies", "medium",
        "The Election Commission is a multi-member body.",
        "Originally it was a single-member body; currently it consists of a Chief Election Commissioner and Election Commissioners.",
        "A",
        "Both true; currently multi-member (statutory expansion of composition)."))

    # Extra tough / messy polity
    q.append(how_many_statements(S, "Parliament", "hard",
        "Consider the following statements regarding Parliamentary privileges:",
        ["They are partly codified and partly based on conventions",
         "Article 105 deals with powers and privileges of Parliament",
         "Courts can fully examine the validity of privileges in every case without limitation",
         "Freedom of speech in Parliament is subject to constitutional provisions and rules"],
        3,
        "1, 2 and 4 are broadly correct; judicial review of privileges is limited/complex — statement 3 is incorrect."))
    q.append(which_statements(S, "Judiciary", "hard",
        "With reference to the jurisdiction of the Supreme Court, consider:",
        ["Article 136 provides special leave to appeal",
         "Article 141 provides that law declared by SC is binding on all courts",
         "Article 142 powers can be used to do complete justice"],
        [0, 1, 2],
        "All three correctly state SC jurisdiction/powers."))
    q.append(direct(S, "Federalism", "hard",
        "When a State law on a Concurrent subject is reserved for President's consideration and receives assent, then later a conflicting Union law:",
        ("Cannot prevail", "Prevails only if it expressly so provides in some situations under Art 254",
         "Automatically voids the State law always without exception", "Is invalid"), "B",
        "Art 254(2) — State law with Presidential assent operates in that State; subsequent Union law can override if it so provides."))

    return q
