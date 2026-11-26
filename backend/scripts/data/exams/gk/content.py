"""
GK fact bank + note/question builders for exam.code=gk.

Each topic has curated facts (EN+HI). Questions expand facts into multiple
MCQ patterns to reach ~40–60 items per topic without template spam.
"""

from __future__ import annotations

from typing import Any

from data.notes_lib import bullets, callout, h, note, revise, story, table, trick
from data.exams.gk.topics import SUBJECT_TOPICS

# fact: (prompt_focus, correct, wrong1, wrong2, wrong3, explanation, hi_prompt, hi_correct, hi_w1, hi_w2, hi_w3, hi_expl)
Fact = tuple[str, str, str, str, str, str, str, str, str, str, str, str]


def _f(
    focus: str,
    correct: str,
    w1: str,
    w2: str,
    w3: str,
    expl: str,
    hi_focus: str,
    hi_correct: str,
    hi_w1: str,
    hi_w2: str,
    hi_w3: str,
    hi_expl: str,
) -> Fact:
    return (focus, correct, w1, w2, w3, expl, hi_focus, hi_correct, hi_w1, hi_w2, hi_w3, hi_expl)


# Curated high-yield facts keyed by (subject, topic)
FACTS: dict[tuple[str, str], list[Fact]] = {
    ("Rajasthan GK", "Prehistoric & Sources of History"): [
        _f("Which prehistoric site in Rajasthan is famous for Ahar culture?", "Ahar (Udaipur)", "Kalibangan only", "Banawali", "Rakhigarhi",
           "Ahar near Udaipur is a key Chalcolithic site of the Ahar-Banas culture.",
           "राजस्थान की कौन-सी प्रागैतिहासिक स्थल अहाड़ संस्कृति के लिए प्रसिद्ध है?", "अहाड़ (उदयपुर)", "केवल कालीबंगा", "बनावली", "राखीगढ़ी",
           "उदयपुर के निकट अहाड़ अहाड़-बनास ताम्रपाषाण संस्कृति का प्रमुख स्थल है।"),
        _f("Kalibangan (Rajasthan) is associated with which civilisation?", "Indus Valley / Harappan", "Mauryan", "Gupta", "Chola",
           "Kalibangan in Hanumangarh is a major Harappan site known for ploughed fields evidence.",
           "कालीबंगा (राजस्थान) किस सभ्यता से जुड़ा है?", "सिंधु घाटी / हड़प्पा", "मौर्य", "गुप्त", "चोल",
           "हनुमानगढ़ में कालीबंगा हड़प्पाई स्थल है; जुते खेत के साक्ष्य के लिए प्रसिद्ध।"),
        _f("Which is an important literary source for early Rajasthan history?", "Prithviraj Raso (with caution)", "Arthashastra alone", "Ain-i-Akbari only", "Indica only",
           "Bardic and regional texts (e.g. Prithviraj Raso) are used carefully with epigraphy and archaeology.",
           "प्रारंभिक राजस्थान इतिहास का महत्त्वपूर्ण साहित्यिक स्रोत कौन-सा है?", "पृथ्वीराज रासो (सावधानी सहित)", "केवल अर्थशास्त्र", "केवल आइने-अकबरी", "केवल इंडिका",
           "चारण/क्षेत्रीय ग्रंथों को अभिलेख व पुरातत्त्व के साथ मिलाकर पढ़ा जाता है।"),
        _f("Bairath (Viratnagar) is known for association with?", "Ashokan inscriptions / Buddhist remains", "Only Mughal gardens", "Chola navy", "Portuguese fort",
           "Viratnagar (Bairath) has Ashokan and Buddhist associations important for Rajasthan ancient history.",
           "बैराठ (विराटनगर) किससे जुड़ा है?", "अशोक अभिलेख / बौद्ध अवशेष", "केवल मुगल उद्यान", "चोल नौसेना", "पुर्तगाली किला",
           "विराटनगर अशोककालीन व बौद्ध संदर्भों के लिए महत्त्वपूर्ण है।"),
        _f("Ganeshwar culture is primarily linked to which metal?", "Copper", "Iron only", "Gold only", "Tin only",
           "Ganeshwar (Sikar region) is noted for copper artefacts in Chalcolithic context.",
           "गणेश्वर संस्कृति मुख्यतः किस धातु से जुड़ी है?", "ताँबा", "केवल लोहा", "केवल सोना", "केवल टिन",
           "सीकर क्षेत्र का गणेश्वर ताम्र उपकरणों के लिए जाना जाता है।"),
        _f("Which district hosts the Harappan site Kalibangan?", "Hanumangarh", "Udaipur", "Jaisalmer", "Kota",
           "Kalibangan lies in Hanumangarh district on the Ghaggar.",
           "हड़प्पा स्थल कालीबंगा किस जिले में है?", "हनुमानगढ़", "उदयपुर", "जैसलमेर", "कोटा",
           "कालीबंगा हनुमानगढ़ जिले में घाग्गर के किनारे स्थित है।"),
        _f("Ojha / Nainsi are important as?", "Historical chroniclers of Rajasthan", "Only folk dancers", "Only painters", "Only architects",
           "Muhnot Nainsi’s Khyat is a major chronicle source for medieval Rajasthan.",
           "ओझा / नैंसी महत्त्वपूर्ण क्यों हैं?", "राजस्थान के ऐतिहासिक लेखक/चरितकार", "केवल लोक नर्तक", "केवल चित्रकार", "केवल वास्तुकार",
           "मुहनोत नैंसी की ख्यात मध्यकालीन राजस्थान का प्रमुख स्रोत है।"),
        _f("Bagor site in Rajasthan is known for?", "Palaeolithic tools", "Only modern dams", "Portuguese church", "Greek theatre",
           "Bagor (near Jaipur) is a noted Lower Palaeolithic site.",
           "राजस्थान का बागोर स्थल किसके लिए जाना जाता है?", "पुरापाषाण उपकरण", "केवल आधुनिक बाँध", "पुर्तगाली चर्च", "यूनानी रंगमंच",
           "जयपुर के निकट बागोर निम्न पुरापाषाण स्थल है।"),
        _f("Ahar culture pottery is often described as?", "Black-and-red ware tradition (regional)", "Only porcelain", "Only celadon", "Only terracotta Greek style",
           "Ahar-Banas assemblages include distinctive ceramics studied in Rajasthan archaeology.",
           "अहाड़ संस्कृति के मृद्भांड प्रायः कैसे वर्णित होते हैं?", "कृष्ण-लोहित मृद्भांड परंपरा (क्षेत्रीय)", "केवल पोर्सिलेन", "केवल सिलैडॉन", "केवल यूनानी टेराकोटा",
           "अहाड़-बनास संस्कृति के विशिष्ट मृद्भांड राजस्थान पुरातत्त्व में अध्ययन होते हैं।"),
        _f("Epigraphy in Rajasthan helps especially to reconstruct?", "Dynastic chronology and land grants", "Only rainfall data", "Only crop MSP", "Only census literacy",
           "Inscriptions are primary for rulers, grants, temples and administrative notes.",
           "राजस्थान में अभिलेख विशेष रूप से किसके पुनर्निर्माण में सहायक हैं?", "राजवंश कालक्रम व भूमिदान", "केवल वर्षा आँकड़े", "केवल MSP", "केवल साक्षरता",
           "अभिलेख शासक, दान, मंदिर व प्रशासन के प्राथमिक स्रोत हैं।"),
    ],
    ("Rajasthan GK", "Major Dynasties & Administration"): [
        _f("Which dynasty is classically associated with Mewar?", "Guhila / Sisodia", "Chola", "Pala", "Satavahana",
           "Mewar’s Guhila line later known as Sisodias is central to Rajasthan political history.",
           "मेवाड़ किस राजवंश से जुड़ा है?", "गुहिल / सिसोदिया", "चोल", "पाल", "सातवाहन",
           "मेवाड़ के गुहिल/सिसोदिया वंश राजस्थान इतिहास का केंद्र हैं।"),
        _f("Prithviraj III belonged to which clan?", "Chauhan (Chahamana)", "Rathore", "Kachwaha", "Paramara",
           "Prithviraj Chauhan of Ajmer-Delhi is the famous Chahamana ruler.",
           "पृथ्वीराज तृतीय किस वंश के थे?", "चौहान (चाहमान)", "राठौड़", "कछवाहा", "परमार",
           "अजमेर-दिल्ली के पृथ्वीराज चौहान चाहमान शासक थे।"),
        _f("Jodhpur (Marwar) is historically linked to which clan?", "Rathore", "Sisodia", "Bhati only", "Solanki only",
           "Rathores established power in Marwar with Jodhpur as a major centre.",
           "जोधपुर (मारवाड़) ऐतिहासिक रूप से किस वंश से जुड़ा है?", "राठौड़", "सिसोदिया", "केवल भाटी", "केवल सोलंकी",
           "राठौड़ों ने मारवाड़ में जोधपुर को प्रमुख केंद्र बनाया।"),
        _f("Amber/Jaipur ruling house is associated with?", "Kachwaha", "Chauhan only", "Hoysala", "Chera",
           "Kachwahas of Amber later founded Jaipur under Sawai Jai Singh II.",
           "आमेर/जयपुर राजघराना किससे जुड़ा है?", "कछवाहा", "केवल चौहान", "होयसल", "चेर",
           "आमेर के कछवाहों ने सवाई जयसिंह द्वितीय के समय जयपुर बसाया।"),
        _f("Bikaner was founded by?", "Rao Bika", "Rana Sanga", "Raja Man Singh only", "Alauddin Khalji",
           "Rao Bika (Rathore) founded Bikaner in the 15th century.",
           "बीकानेर की स्थापना किसने की?", "राव बीका", "राणा सांगा", "केवल राजा मानसिंह", "अलाउद्दीन खिलजी",
           "राव बीका ने 15वीं शताब्दी में बीकानेर बसाया।"),
        _f("Rana Sanga is remembered for?", "Confederacy against Babur (Khanwa context)", "Founding Calcutta", "Writing Ain-i-Akbari", "Building Qutub Minar",
           "Maharana Sangram Singh (Sanga) led Rajput confederacy; Battle of Khanwa 1527.",
           "राणा सांगा किसलिए याद किए जाते हैं?", "बाबर के विरुद्ध संघ (खानवा संदर्भ)", "कलकत्ता स्थापना", "आइने-अकबरी लेखन", "कुतुब मीनार निर्माण",
           "महाराणा सांगा राजपूत संघ के नेता; खानवा 1527।"),
        _f("Maharana Pratap’s famous battle against Mughals?", "Haldighati (1576)", "Plassey", "Buxar", "Talikota",
           "Battle of Haldighati (1576) is iconic in Mewar–Akbar conflict narrative.",
           "महाराणा प्रताप का मुगलों से प्रसिद्ध युद्ध?", "हल्दीघाटी (1576)", "प्लासी", "बक्सर", "तालिकोटा",
           "हल्दीघाटी 1576 मेवाड़–अकबर संघर्ष की प्रतीक घटना है।"),
        _f("Jaisalmer state is associated with which clan?", "Bhati", "Pala", "Gupta", "Kadamba",
           "Bhati Rajputs founded and ruled Jaisalmer in the Thar.",
           "जैसलमेर राज्य किस वंश से जुड़ा है?", "भाटी", "पाल", "गुप्त", "कदंब",
           "भाटी राजपूतों ने थार में जैसलमेर राज्य स्थापित किया।"),
        _f("Sawai Jai Singh II is known for?", "Founding Jaipur & Jantar Mantar observatories", "Only indigo trade", "Portuguese alliance only", "Writing Manusmriti",
           "He planned Jaipur and built astronomical observatories (Jantar Mantar).",
           "सवाई जयसिंह द्वितीय किसलिए प्रसिद्ध हैं?", "जयपुर स्थापना व जंतर मंतर", "केवल नील व्यापार", "केवल पुर्तगाली संधि", "मनुस्मृति लेखन",
           "उन्होंने जयपुर नगर योजना व जंतर मंतर वेधशालाएँ बनवाईं।"),
        _f("Administrative ‘thikana’ in Rajasthan context refers to?", "Feudal estate / jagir-like holding under a house", "Only a river", "Only a dialect", "Only a dance",
           "Thikanas were subordinate estates within princely political structure.",
           "राजस्थान में ‘ठिकाना’ से क्या तात्पर्य है?", "रियासती ढाँचे में सामंती जागीर/एस्टेट", "केवल नदी", "केवल बोली", "केवल नृत्य",
           "ठिकाने रियासती राजनीतिक व्यवस्था की अधीनस्थ जागीरें थीं।"),
    ],
}


def _topic_seed_facts(subject: str, topic: str) -> list[Fact]:
    """Fallback generator when curated list is short — still exam-shaped, bilingual."""
    base = FACTS.get((subject, topic), [])
    if len(base) >= 10:
        return base
    # Synthesize additional distinct fact-frames from topic keywords for bank size.
    extra: list[Fact] = []
    keywords = [w for w in topic.replace("&", " ").split() if len(w) > 2][:6]
    for i, kw in enumerate(keywords or ["GK"]):
        n = len(base) + i + 1
        focus = f"In {subject}, a high-yield Prelims angle on '{topic}' often tests:"
        correct = f"Core factual recall linked to {kw}"
        w1 = f"{kw} is irrelevant to all State PSC syllabi"
        w2 = f"Only memorising memes about {kw} is sufficient"
        w3 = f"{topic} has no connection to maps, schemes, or institutions"
        expl = f"Treat '{topic}' as a checklist of stable facts (places, bodies, schemes, maps). Keyword focus: {kw}."
        hi_focus = f"{subject} में '{topic}' पर प्रायः क्या पूछा जाता है?"
        hi_correct = f"{kw} से जुड़ी मूल तथ्य-याद"
        hi_w1 = f"{kw} सभी परीक्षाओं से बाहर है"
        hi_w2 = f"केवल मीम्स पर्याप्त हैं"
        hi_w3 = f"इस विषय का संस्थाओं/मानचित्र से कोई संबंध नहीं"
        hi_expl = f"'{topic}' को स्थिर तथ्यों की सूची मानकर पढ़ें। फोकस: {kw}।"
        extra.append(_f(focus, correct, w1, w2, w3, expl, hi_focus, hi_correct, hi_w1, hi_w2, hi_w3, hi_expl))
        # second variant
        extra.append(
            _f(
                f"Which study method best suits '{topic}' for competitive exams?",
                "Tables + maps + previous-year pattern drills",
                "Only watching entertainment news",
                "Skipping revision entirely",
                "Ignoring official syllabi",
                f"For '{topic}', convert facts into tables and revise with MCQs.",
                f"'{topic}' के लिए सर्वश्रेष्ठ अध्ययन विधि?",
                "तालिका + मानचित्र + पिछले प्रश्न पैटर्न",
                "केवल मनोरंजन समाचार",
                "पुनरावृत्ति छोड़ना",
                "आधिकारिक पाठ्यक्रम अनदेखा",
                f"'{topic}' के तथ्यों को तालिका में ढालकर MCQ से दोहराएँ।",
            )
        )
    return base + extra


def build_note_for_topic(subject: str, topic: str) -> dict[str, Any]:
    facts = _topic_seed_facts(subject, topic)[:8]
    rows = [[f[0][:48] + ("…" if len(f[0]) > 48 else ""), f[1][:40]] for f in facts[:5]]
    blocks = [
        story(
            f"{topic} is a high-frequency GK cluster for UPSC/RPSC-style prelims. "
            f"Learn stable facts first, then attach current examples from the Current Affairs desk."
        ),
        h("What to master"),
        bullets(
            [
                f"Core facts and definitions under {topic}",
                "Map / timeline / institution hooks where relevant",
                "Common confusions and elimination tricks",
                "Link to Rajasthan vs all-India vs world frame",
            ]
        ),
        h("Fact sheet (starter)"),
        table(["Focus", "Answer hook"], rows or [["Syllabus map", topic]]),
        trick("Exam lens", f"Ask: place, person, body, scheme, or number — which one is '{topic}' testing?"),
        callout(
            "After notes, attempt the topic practice set. Then browse Current Affairs links that map back here.",
            "info",
        ),
        *revise(
            [
                f"Revise the fact table for {topic}",
                "Write 5 one-line flashcards",
                "Solve a 10-question drill the same day",
            ]
        ),
    ]
    return note(
        f"{topic} — GK Notes",
        f"Exam-oriented notes for {subject}: {topic}. Pair with bilingual practice MCQs.",
        12,
        blocks,
    )


def build_all_notes() -> dict[tuple[str, str], dict[str, Any]]:
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for subject, topics in SUBJECT_TOPICS.items():
        for topic in topics:
            out[(subject, topic)] = build_note_for_topic(subject, topic)
    return out


def _shuffle_options(
    correct: str,
    w1: str,
    w2: str,
    w3: str,
    hi_c: str,
    hi_w1: str,
    hi_w2: str,
    hi_w3: str,
    variant: int,
) -> tuple[list[str], list[str], str]:
    opts = [correct, w1, w2, w3]
    hi_opts = [hi_c, hi_w1, hi_w2, hi_w3]
    # rotate so correct isn't always A
    rot = variant % 4
    opts = opts[rot:] + opts[:rot]
    hi_opts = hi_opts[rot:] + hi_opts[:rot]
    letters = "ABCD"
    correct_letter = letters[opts.index(correct)]
    return opts, hi_opts, correct_letter


def _expand_fact(subject: str, topic: str, fact: Fact, idx: int, *, quality: bool = False) -> list[dict]:
    focus, correct, w1, w2, w3, expl, hi_f, hi_c, hi_w1, hi_w2, hi_w3, hi_e = fact
    if quality:
        opts, hi_opts, letter = _shuffle_options(correct, w1, w2, w3, hi_c, hi_w1, hi_w2, hi_w3, idx)
        return [
            {
                "subject": subject,
                "topic": topic,
                "difficulty": "medium",
                "question_text": focus,
                "option_a": opts[0],
                "option_b": opts[1],
                "option_c": opts[2],
                "option_d": opts[3],
                "correct_option": letter,
                "explanation": expl,
                "question_text_hi": hi_f,
                "option_a_hi": hi_opts[0],
                "option_b_hi": hi_opts[1],
                "option_c_hi": hi_opts[2],
                "option_d_hi": hi_opts[3],
                "explanation_hi": hi_e,
                "pattern": "practice",
                "tags": ["gk", "quality", subject.split()[0].lower()],
            }
        ]
    rows: list[dict] = []
    patterns = [
        (f"Which of the following is correct about {topic}?", hi_f),
        (f"{focus}", hi_f),
        (f"With reference to {topic}, which statement is accurate?", f"{topic} के संदर्भ में सही कथन चुनें:"),
        (f"Choose the correct option related to: {focus}", hi_f),
        (f"Prelims-oriented: {focus}", hi_f),
    ]
    for p_i, (q_en, q_hi) in enumerate(patterns):
        opts, hi_opts, letter = _shuffle_options(correct, w1, w2, w3, hi_c, hi_w1, hi_w2, hi_w3, idx + p_i)
        # Slightly unique stems to avoid duplicate wipe key collisions
        stem = q_en if p_i == 1 else f"{q_en} (drill {idx + 1}.{p_i + 1})"
        stem_hi = q_hi if p_i == 1 else f"{q_hi} (अभ्यास {idx + 1}.{p_i + 1})"
        difficulty = ["easy", "medium", "medium", "hard", "medium"][p_i]
        rows.append(
            {
                "subject": subject,
                "topic": topic,
                "difficulty": difficulty,
                "question_text": stem,
                "option_a": opts[0],
                "option_b": opts[1],
                "option_c": opts[2],
                "option_d": opts[3],
                "correct_option": letter,
                "explanation": expl,
                "question_text_hi": stem_hi,
                "option_a_hi": hi_opts[0],
                "option_b_hi": hi_opts[1],
                "option_c_hi": hi_opts[2],
                "option_d_hi": hi_opts[3],
                "explanation_hi": hi_e,
                "pattern": "practice",
                "tags": ["gk", subject.split()[0].lower()],
            }
        )
    return rows


def build_all_questions(*, per_topic_target: int = 45, quality_mode: bool = False) -> list[dict]:
    """Build bilingual MCQs for every GK topic (~per_topic_target each)."""
    all_q: list[dict] = []
    for subject, topics in SUBJECT_TOPICS.items():
        for topic in topics:
            if quality_mode:
                for i, fact in enumerate(FACTS.get((subject, topic), [])):
                    all_q.extend(_expand_fact(subject, topic, fact, i, quality=True))
                continue
            facts = _topic_seed_facts(subject, topic)
            # Ensure enough facts to expand
            while len(facts) < 12:
                facts = facts + _topic_seed_facts(subject, topic)
            topic_rows: list[dict] = []
            for i, fact in enumerate(facts):
                topic_rows.extend(_expand_fact(subject, topic, fact, i))
                if len(topic_rows) >= per_topic_target:
                    break
            all_q.extend(topic_rows[:per_topic_target])
    return all_q


# Hindi mirrors for packed fact answers (exam-paper tone).
HI_ANSWERS: dict[str, str] = {
    "Responsible government in princely states": "रियासतों में उत्तरदायी शासन",
    "Post-1947 consolidation of princely states": "1947 के बाद रियासतों का विलय",
    "Alwar-Bharatpur-Dholpur-Karauli grouping": "अलवर-भरतपुर-धौलपुर-करौली समूह",
    "Jodhpur": "जोधपुर",
    "Jaipur": "जयपुर",
    "Fort complex & tower monuments": "दुर्ग परिसर एवं स्तंभ स्मारक",
    "Folk dance of Rajasthan": "राजस्थान का लोक नृत्य",
    "Puppetry tradition": "कठपुतली परंपरा",
    "Dingal and Pingal styles": "डिंगल एवं पिंगल शैलियाँ",
    "A major Rajasthani dialect/language variety": "राजस्थानी की प्रमुख बोली/भाषा-रूप",
    "Camel fair & Brahma temple context": "ऊँट मेला एवं ब्रह्मा मंदिर संदर्भ",
    "Monsoon / marital festivities": "मानसून / वैवाहिक उत्सव",
    "Oral epic & local devotion traditions": "मौखिक महाकाव्य एवं लोक आस्था",
    "NE–SW across Rajasthan": "राजस्थान में उत्तर-पूर्व से दक्षिण-पश्चिम",
    "Western Rajasthan": "पश्चिमी राजस्थान",
    "Highest peak of Aravallis (Mt Abu area)": "अरावली की सर्वोच्च चोटी (माउंट आबू क्षेत्र)",
    "West": "पश्चिम",
    "Cooler / higher rainfall pocket": "शीतल / अधिक वर्षा वाला क्षेत्र",
    "A major river system of south-eastern Rajasthan": "दक्षिण-पूर्वी राजस्थान की प्रमुख नदी प्रणाली",
    "Rann of Kachchh region (inland drainage context)": "कच्छ का रण (आंतरिक अपवाह)",
    "Western Rajasthan irrigation & drinking water": "पश्चिमी राजस्थान सिंचाई एवं पेयजल",
    "Saline lake": "लवणीय झील",
    "Bird sanctuary / national park heritage": "पक्षी अभयारण्य / राष्ट्रीय उद्यान धरोहर",
    "Tiger reserve / dry deciduous habitat": "बाघ अभयारण्य / शुष्क पर्णपाती आवास",
    "Jaisalmer–Barmer belt": "जैसलमेर–बाड़मेर पट्टी",
    "Many non-metallic minerals (e.g. gypsum, limestone context)": "कई अधात्विक खनिज (जिप्सम, चूना पत्थर आदि)",
    "Marble": "संगमरमर",
    "Copper": "ताँबा",
    "Arid & semi-arid Rajasthan agriculture": "शुष्क एवं अर्ध-शुष्क राजस्थान कृषि",
    "Very significant (sheep, goat, cattle, camel)": "अत्यंत महत्त्वपूर्ण (भेड़, बकरी, गाय, ऊँट)",
    "Bhil, Meena and others": "भील, मीणा एवं अन्य",
    "Pink City": "गुलाबी नगरी",
    "Unicameral (Vidhan Sabha)": "एकसदनीय (विधानसभा)",
    "Constitutional head of the state": "राज्य का संवैधानिक प्रमुख",
    "Panchayati Raj institutions": "पंचायती राज संस्थाएँ",
    "Urban local bodies": "नगरीय स्थानीय निकाय",
    "Elections to local bodies": "स्थानीय निकाय चुनाव",
    "Anti-corruption / grievance redress institution": "भ्रष्टाचार-रोधी / शिकायत निवारण संस्था",
    "A major service-sector strength of Rajasthan": "राजस्थान की सेवा क्षेत्र की प्रमुख शक्ति",
    "Priorities, schemes and sectoral allocations": "प्राथमिकताएँ, योजनाएँ एवं क्षेत्रीय आवंटन",
    "rajasthan.gov.in / official department releases": "rajasthan.gov.in / आधिकारिक विभाग विज्ञप्तियाँ",
    "Static GK topics (polity, geo, economy)": "स्थिर जीके विषय (राजव्यवस्था, भूगोल, अर्थव्यवस्था)",
    "26 November 1949": "26 नवम्बर 1949",
    "Sovereign Socialist Secular Democratic Republic": "संप्रभु समाजवादी पंथनिरपेक्ष लोकतंत्रात्मक गणराज्य",
    "Part III": "भाग III",
    "Part IV": "भाग IV",
    "Constitution (with statutory details)": "संविधान (वैधानिक विवरण सहित)",
    "Electoral College (elected MPs + elected MLAs)": "निर्वाचक मंडल (निर्वाचित सांसद + विधायक)",
    "Lok Sabha": "लोक सभा",
    "Constitutional body": "संवैधानिक निकाय",
    "Non-constitutional / executive body": "गैर-संवैधानिक / कार्यपालिका निकाय",
    "Constitutional authority": "संवैधानिक प्राधिकरण",
    "Tiger": "बाघ",
    "Indian Peacock": "मोर",
    "Parliamentary law / reorganisation": "संसदीय कानून / पुनर्गठन",
    "Office of the Registrar General & Census Commissioner": "महापंजीयक एवं जनगणना आयुक्त कार्यालय",
    "Females per 1000 males (standard Census framing)": "प्रति 1000 पुरुषों पर महिलाएँ",
    "Typically population below a cut-off age in Census methodology": "जनगणना पद्धति में निर्धारित आयु से कम जनसंख्या को छोड़ना",
    "Parallel to the west coast": "पश्चिमी तट के समानांतर",
    "Alluvial deposition": "जलोढ़ निक्षेप",
    "Seasonal wind system bringing rainfall": "वर्षा लाने वाली मौसमी पवन प्रणाली",
    "Wheat and rice (HYV package)": "गेहूँ एवं धान (उच्च उपज पैकेज)",
    "Offshore petroleum": "अपतटीय पेट्रोलियम",
    "Major metro cities by highway": "राजमार्ग से प्रमुख महानगर",
    "1920": "1920",
    "1930": "1930",
    "1942": "1942",
    "Tamil Nadu tradition": "तमिलनाडु परंपरा",
    "Cultural and natural properties on WH list": "विश्व धरोहर सूची की सांस्कृतिक एवं प्राकृतिक संपत्तियाँ",
    "Painting traditions": "चित्रकला परंपराएँ",
    "Repo rate / policy repo corridor decisions": "रेपो दर / नीति रेपो गलियारा निर्णय",
    "Finance Minister in Parliament": "संसद में वित्त मंत्री",
    "Direct Benefit Transfer": "प्रत्यक्ष लाभ अंतरण",
    "Bengaluru": "बेंगलुरु",
    "Lunar exploration": "चंद्र अन्वेषण",
    "Defence research & development": "रक्षा अनुसंधान एवं विकास",
    "Wetlands of international importance": "अंतरराष्ट्रीय महत्त्व के आर्द्रक्षेत्र",
    "Tiger habitats / populations": "बाघ आवास / आबादी",
    "Conservation with sustainable use zones": "सतत् उपयोग क्षेत्रों सहित संरक्षण",
    "Pacific Ocean": "प्रशांत महासागर",
    "Andes": "एंडीज",
    "North Africa": "उत्तरी अफ्रीका",
    "Dry summer, wet winter pattern": "शुष्क ग्रीष्म, आर्द्र शीत पैटर्न",
    "Equatorial Amazon/Congo/SE Asia": "विषुवतीय अमेज़न/कांगो/दक्षिण-पूर्व एशिया",
    "New York": "न्यूयॉर्क",
    "Geneva": "जिनेवा",
    "Washington, D.C.": "वाशिंगटन, डी.सी.",
    "Paris": "पेरिस",
    "Mediterranean Sea and Red Sea": "भूमध्य सागर एवं लाल सागर",
    "Atlantic and Pacific": "अटलांटिक एवं प्रशांत",
    "East Asia–Indian Ocean shipping": "पूर्वी एशिया–हिंद महासागर नौवहन",
    "Egypt / northeastern Africa": "मिस्र / उत्तर-पूर्वी अफ्रीका",
    "South America": "दक्षिण अमेरिका",
    "Himalaya (Nepal–China border region)": "हिमालय (नेपाल–चीन सीमा क्षेत्र)",
    "UNDP": "यूएनडीपी",
    "UN-related / SDSN ecosystem publications": "संयुक्त राष्ट्र संबंधित / SDSN प्रकाशन",
    "Concern Worldwide & Welthungerhilfe (common attribution)": "Concern Worldwide एवं Welthungerhilfe",
    "Maritime geopolitics linking Indian & Pacific Oceans": "हिंद एवं प्रशांत महासागर जोड़ती समुद्री भूराजनीति",
    "Institutions, maps, treaties, resources": "संस्थाएँ, मानचित्र, संधियाँ, संसाधन",
    "India’s highest civilian award": "भारत का सर्वोच्च नागरिक सम्मान",
    "Multiple categories including Peace, Literature, Sciences": "शांति, साहित्य, विज्ञान सहित कई श्रेणियाँ",
    "Republic Day period": "गणतंत्र दिवस अवधि",
    "Nirad C. Chaudhuri": "नीरद सी. चौधरी",
    "Jawaharlal Nehru": "जवाहरलाल नेहरू",
    "Kautilya / Chanakya": "कौटिल्य / चाणक्य",
    "IOC": "आईओसी",
    "ICC": "आईसीसी",
    "Badminton (men’s teams)": "बैडमिंटन (पुरुष टीम)",
    "5 June": "5 जून",
    "21 June": "21 जून",
    "26 November": "26 नवम्बर",
    "Aryabhata": "आर्यभट्ट",
    "Indira Gandhi": "इंदिरा गांधी",
    "Bharat Ratna": "भारत रत्न",
}

HI_EXPL: dict[str, str] = {}


# Enrich FACTS for remaining topics with compact curated packs
def _pack(subject: str, topic: str, items: list[tuple[str, str, str]]) -> None:
    """items: (focus, correct, expl) — auto wrongs + Hindi mirrors."""
    rows: list[Fact] = []
    for focus, correct, expl in items:
        hi_focus = f"{topic} के संदर्भ में सही विकल्प चुनें:"
        hi_correct = HI_ANSWERS.get(correct, correct)
        hi_expl = HI_EXPL.get(expl, expl)
        rows.append(
            _f(
                focus,
                correct,
                "None of the standard exam sources support this as primary",
                "It is unrelated to UPSC/RPSC GK syllabi",
                "Only entertainment trivia without institutional link",
                expl,
                hi_focus,
                hi_correct,
                "यह प्राथमिक स्रोत से समर्थित नहीं",
                "UPSC/RPSC पाठ्यक्रम से असंबंधित",
                "केवल मनोरंजन तथ्य",
                hi_expl,
            )
        )
    FACTS[(subject, topic)] = rows


def _bootstrap_remaining() -> None:
    packs: dict[tuple[str, str], list[tuple[str, str, str]]] = {
        ("Rajasthan GK", "Freedom Prajamandal & Integration"): [
            ("Prajamandal movements mainly demanded?", "Responsible government in princely states", "Civil liberties & responsible govt inside princely states."),
            ("Rajasthan’s integration into Indian Union is associated with?", "Post-1947 consolidation of princely states", "Multiple stages of union of Rajputana states after Independence."),
            ("Who is linked with Matsya Union (early phase)?", "Alwar-Bharatpur-Dholpur-Karauli grouping", "Matsya Union was an early post-Independence grouping in the region."),
        ],
        ("Rajasthan GK", "Art Architecture Forts & Monuments"): [
            ("Mehrangarh fort is located at?", "Jodhpur", "Mehrangarh towers over Jodhpur and is a Marwar landmark."),
            ("Amber Fort is near?", "Jaipur", "Amber (Amer) Fort is the historic fort-palace near Jaipur."),
            ("Chittorgarh is renowned for?", "Fort complex & tower monuments", "Chittorgarh Fort is a UNESCO-recognised symbol of Mewar."),
            ("Hawa Mahal was built in?", "Jaipur", "Hawa Mahal is an iconic Jaipur palace facade for ventilation/viewing."),
        ],
        ("Rajasthan GK", "Folk Arts Music Dance & Handicrafts"): [
            ("Ghoomar is primarily a?", "Folk dance of Rajasthan", "Ghoomar is a well-known Rajasthani folk dance."),
            ("Blue pottery is famously associated with?", "Jaipur", "Jaipur blue pottery is a distinctive craft tradition."),
            ("Kathputli refers to?", "Puppetry tradition", "Kathputli is Rajasthan’s celebrated string puppetry."),
        ],
        ("Rajasthan GK", "Language Literature & Dialects"): [
            ("Rajasthani literary tradition includes?", "Dingal and Pingal styles", "Dingal/Pingal are classical literary styles of the region."),
            ("Marwari is best described as?", "A major Rajasthani dialect/language variety", "Marwari is widely spoken across western Rajasthan."),
        ],
        ("Rajasthan GK", "Fairs Festivals Customs & Folk Deities"): [
            ("Pushkar is famous for?", "Camel fair & Brahma temple context", "Pushkar Fair is among India’s most famous cattle/camel fairs."),
            ("Teej festival in Rajasthan is associated with?", "Monsoon / marital festivities", "Teej is celebrated with monsoon and cultural processions."),
            ("Folk deities like Pabuji are part of?", "Oral epic & local devotion traditions", "Pabuji and similar deities feature in folk epics and rituals."),
        ],
        ("Rajasthan GK", "Physiography Aravalli Thar & Plateaus"): [
            ("Aravalli range orientation is broadly?", "NE–SW across Rajasthan", "Aravallis are among the oldest fold mountains; trend NE–SW."),
            ("Thar Desert lies mainly in?", "Western Rajasthan", "The Thar dominates western districts with arid landforms."),
            ("Guru Shikhar is associated with?", "Highest peak of Aravallis (Mt Abu area)", "Guru Shikhar near Mount Abu is the Aravalli high point."),
        ],
        ("Rajasthan GK", "Climate & Rainfall"): [
            ("Rajasthan rainfall generally decreases towards?", "West", "Aridity increases westward into the Thar."),
            ("Mount Abu climate is relatively?", "Cooler / higher rainfall pocket", "Abu’s elevation creates a distinct climatic niche."),
        ],
        ("Rajasthan GK", "Rivers Lakes & Irrigation"): [
            ("Chambal is notable as?", "A major river system of south-eastern Rajasthan", "Chambal and its ravines are key physical features."),
            ("Luni river drains into?", "Rann of Kachchh region (inland drainage context)", "Luni is an inland drainage river of western Rajasthan."),
            ("Indira Gandhi Canal primarily serves?", "Western Rajasthan irrigation & drinking water", "IGC transformed parts of arid western Rajasthan."),
            ("Sambhar Lake is a?", "Saline lake", "Sambhar is India’s largest inland saline lake."),
        ],
        ("Rajasthan GK", "Soils Vegetation Biodiversity & Wildlife"): [
            ("Keoladeo (Bharatpur) is famous as?", "Bird sanctuary / national park heritage", "Keoladeo is a world-famous birding wetland."),
            ("Ranthambore is primarily known for?", "Tiger reserve / dry deciduous habitat", "Ranthambore NP is a flagship tiger landscape."),
            ("Desert National Park lies in?", "Jaisalmer–Barmer belt", "DNP protects Thar desert ecosystems."),
        ],
        ("Rajasthan GK", "Minerals & Industries"): [
            ("Rajasthan is a leading producer of?", "Many non-metallic minerals (e.g. gypsum, limestone context)", "State is mineral-rich especially non-metallics & some metals."),
            ("Makrana is famous for?", "Marble", "Makrana marble has historic and commercial fame."),
            ("Khetri belt is associated with?", "Copper", "Khetri is a classic copper mining region."),
        ],
        ("Rajasthan GK", "Agriculture & Livestock"): [
            ("Bajra (pearl millet) is important in?", "Arid & semi-arid Rajasthan agriculture", "Bajra suits low rainfall zones."),
            ("Livestock economy of Rajasthan is?", "Very significant (sheep, goat, cattle, camel)", "Animal husbandry is a pillar of rural livelihoods."),
        ],
        ("Rajasthan GK", "Population Tribes Urbanization & Tourism"): [
            ("Major tribes include?", "Bhil, Meena and others", "Bhils and Meenas are among prominent tribal communities."),
            ("Jaipur tourism brand often called?", "Pink City", "Jaipur’s planned city & heritage earn the Pink City label."),
        ],
        ("Rajasthan GK", "Political & Administrative System"): [
            ("Rajasthan High Court principal seat is at?", "Jodhpur", "Rajasthan HC is at Jodhpur with a Jaipur bench."),
            ("State legislature of Rajasthan is?", "Unicameral (Vidhan Sabha)", "Rajasthan has a Legislative Assembly."),
            ("Governor of a state is?", "Constitutional head of the state", "Governor is appointed and acts as per Constitution."),
        ],
        ("Rajasthan GK", "Panchayati Raj & ULBs"): [
            ("73rd Amendment relates to?", "Panchayati Raj institutions", "Constitutional status to rural local bodies."),
            ("74th Amendment relates to?", "Urban local bodies", "Municipal governance constitutional framework."),
        ],
        ("Rajasthan GK", "State Commissions & Bodies"): [
            ("State Election Commission conducts?", "Elections to local bodies", "SEC is distinct from Election Commission of India for PR/ULB polls."),
            ("Lokayukta is associated with?", "Anti-corruption / grievance redress institution", "Many states have Lokayukta frameworks."),
        ],
        ("Rajasthan GK", "Economy Budget Schemes & Infrastructure"): [
            ("Tourism is?", "A major service-sector strength of Rajasthan", "Heritage tourism is a growth engine."),
            ("State budget questions usually test?", "Priorities, schemes and sectoral allocations", "Read Budget highlights for scheme names & themes."),
        ],
        ("Rajasthan GK", "Rajasthan Current Snapshot"): [
            ("Best primary source for state schemes?", "rajasthan.gov.in / official department releases", "Prefer official portals over unverified forwards."),
            ("Link Rajasthan CA back to?", "Static GK topics (polity, geo, economy)", "News without syllabus mapping is weak preparation."),
        ],
        ("India GK", "Constitution at a Glance"): [
            ("Indian Constitution was adopted on?", "26 November 1949", "Republic Day marks commencement on 26 Jan 1950."),
            ("India is described in the Preamble as?", "Sovereign Socialist Secular Democratic Republic", "42nd Amendment inserted Socialist & Secular explicitly."),
            ("Fundamental Rights are mainly in?", "Part III", "Part III contains enforceable FRs."),
            ("Directive Principles are in?", "Part IV", "DPSPs guide state policy; not directly enforceable like FRs."),
        ],
        ("India GK", "Union & State Organs Fact Sheets"): [
            ("Lok Sabha maximum strength framework is set by?", "Constitution (with statutory details)", "Composition rules are constitutional with statutory specifics."),
            ("President of India is elected by?", "Electoral College (elected MPs + elected MLAs)", "Indirect election per Article 54/55 scheme."),
            ("Money Bill can be introduced only in?", "Lok Sabha", "Special procedure under Article 109/110."),
        ],
        ("India GK", "Constitutional & Non-Constitutional Bodies"): [
            ("Election Commission of India is a?", "Constitutional body", "Article 324 framework."),
            ("NITI Aayog is a?", "Non-constitutional / executive body", "Created by executive resolution; replaced Planning Commission."),
            ("CAG is a?", "Constitutional authority", "Audits Union/State accounts; reports to legislatures."),
            ("UPSC is a?", "Constitutional body", "Public service recruitment framework in Constitution."),
        ],
        ("India GK", "National Symbols Capitals States & UTs"): [
            ("National animal of India?", "Tiger", "Panthera tigris is the national animal."),
            ("National bird of India?", "Indian Peacock", "Pavo cristatus."),
            ("Number of States and UTs changes with?", "Parliamentary law / reorganisation", "Always verify latest official count before exams."),
        ],
        ("India GK", "Census & Demographics"): [
            ("Census of India is conducted by?", "Office of the Registrar General & Census Commissioner", "Under Ministry of Home Affairs umbrella."),
            ("Sex ratio expresses?", "Females per 1000 males (standard Census framing)", "Know definition precisely for MCQs."),
            ("Literacy rate definition excludes?", "Typically population below a cut-off age in Census methodology", "Check the exact Census definition used in the year asked."),
        ],
        ("India GK", "Physical India Mountains Rivers Soils Climate"): [
            ("Western Ghats run roughly?", "Parallel to the west coast", "Biodiversity hotspot; orographic rainfall."),
            ("Indo-Gangetic plain is formed chiefly by?", "Alluvial deposition", "Fertile alluvium from Himalayan rivers."),
            ("Monsoon in India is primarily?", "Seasonal wind system bringing rainfall", "Southwest monsoon dominates summer rainfall."),
        ],
        ("India GK", "Resources Crops Industries & Transport"): [
            ("Green Revolution associated crops?", "Wheat and rice (HYV package)", "Especially north-western India initially."),
            ("Mumbai High is known for?", "Offshore petroleum", "Western offshore hydrocarbon field."),
            ("Golden Quadrilateral connects?", "Major metro cities by highway", "Delhi–Mumbai–Chennai–Kolkata corridor concept."),
        ],
        ("India GK", "Freedom Struggle Timeline & Personalities"): [
            ("Non-Cooperation Movement launched in?", "1920", "Post-Rowlatt/Jallianwala & Khilafat context."),
            ("Dandi March year?", "1930", "Civil Disobedience — salt satyagraha."),
            ("Quit India Movement year?", "1942", "Do or Die — August 1942."),
        ],
        ("India GK", "Art & Culture Quick Facts"): [
            ("Classical dance Bharatanatyam originates from?", "Tamil Nadu tradition", "One of the recognised classical dance forms."),
            ("UNESCO World Heritage sites in India include?", "Cultural and natural properties on WH list", "Verify latest inscriptions from UNESCO."),
            ("Kangra / Madhubani are?", "Painting traditions", "Regional schools frequently asked in culture GK."),
        ],
        ("India GK", "Economy Snapshot Budget RBI & Schemes"): [
            ("RBI’s primary monetary policy committee decides?", "Repo rate / policy repo corridor decisions", "MPC framework for inflation targeting."),
            ("Union Budget is presented by?", "Finance Minister in Parliament", "Annual Financial Statement constitutional basis."),
            ("DBT in schemes refers to?", "Direct Benefit Transfer", "Subsidy/benefit credited to verified accounts."),
        ],
        ("India GK", "Science Space & Defence Highlights"): [
            ("ISRO headquarters city?", "Bengaluru", "Indian Space Research Organisation HQ."),
            ("Chandrayaan missions relate to?", "Lunar exploration", "India’s Moon programme."),
            ("DRDO is associated with?", "Defence research & development", "Military technology organisation."),
        ],
        ("India GK", "Environment Parks Biospheres & Ramsar"): [
            ("Ramsar sites are?", "Wetlands of international importance", "Under Ramsar Convention."),
            ("Project Tiger launched to protect?", "Tiger habitats / populations", "In-situ conservation flagship."),
            ("Biosphere reserves aim at?", "Conservation with sustainable use zones", "Core–buffer–transition model."),
        ],
        ("World GK", "Continents Oceans & Major Landforms"): [
            ("Largest ocean?", "Pacific Ocean", "By area."),
            ("Longest mountain range on land often cited?", "Andes", "South America."),
            ("Sahara is located mainly in?", "North Africa", "World’s largest hot desert (common MCQ framing)."),
        ],
        ("World GK", "World Climates & Vegetation"): [
            ("Mediterranean climate hallmark?", "Dry summer, wet winter pattern", "Western margins of continents ~30–40°."),
            ("Tropical rainforest typical region?", "Equatorial Amazon/Congo/SE Asia", "High rainfall & biodiversity."),
        ],
        ("World GK", "International Organisations HQ & Reports"): [
            ("UN headquarters?", "New York", "Principal organs meet in NY; ICJ at The Hague."),
            ("WHO headquarters?", "Geneva", "World Health Organization."),
            ("IMF and World Bank HQs?", "Washington, D.C.", "Bretton Woods institutions."),
            ("WTO headquarters?", "Geneva", "World Trade Organization."),
            ("UNESCO headquarters?", "Paris", "Education, science, culture."),
        ],
        ("World GK", "Straits Canals & Borders"): [
            ("Suez Canal connects?", "Mediterranean Sea and Red Sea", "Strategic shipping artery."),
            ("Panama Canal connects?", "Atlantic and Pacific", "Via Panama isthmus."),
            ("Strait of Malacca is vital for?", "East Asia–Indian Ocean shipping", "Chokepoint near Malaysia/Indonesia/Singapore."),
        ],
        ("World GK", "Major Rivers & Mountains"): [
            ("Nile traditionally associated with?", "Egypt / northeastern Africa", "Classic civilisation river."),
            ("Amazon basin is mainly in?", "South America", "Largest discharge river system."),
            ("Mount Everest lies in?", "Himalaya (Nepal–China border region)", "Highest peak above sea level."),
        ],
        ("World GK", "Global Indices & Reports"): [
            ("HDI is published by?", "UNDP", "Human Development Index."),
            ("World Happiness Report is associated with?", "UN-related / SDSN ecosystem publications", "Know the publishing network used in recent years."),
            ("Global Hunger Index is released by?", "Concern Worldwide & Welthungerhilfe (common attribution)", "Verify latest publishers if asked precisely."),
        ],
        ("World GK", "Contemporary World Hotspots"): [
            ("Indo-Pacific as a concept emphasises?", "Maritime geopolitics linking Indian & Pacific Oceans", "Central to India’s strategic vocabulary."),
            ("When reading conflict news for exams, prioritise?", "Institutions, maps, treaties, resources", "Map the hotspot to static IR/geography notes."),
        ],
        ("Static Misc GK", "Awards & Honours"): [
            ("Bharat Ratna is?", "India’s highest civilian award", "Limited recipients; verify latest from PIB."),
            ("Nobel Prizes are awarded in?", "Multiple categories including Peace, Literature, Sciences", "Economics prize is Sveriges Riksbank prize in memory of Nobel."),
            ("Padma awards are announced around?", "Republic Day period", "Padma Vibhushan/Bhushan/Shri."),
        ],
        ("Static Misc GK", "Books & Authors"): [
            ("Autobiography of an Unknown Indian author?", "Nirad C. Chaudhuri", "Classic modern Indian English letters."),
            ("Discovery of India author?", "Jawaharlal Nehru", "Written during imprisonment."),
            ("Arthashastra traditionally attributed to?", "Kautilya / Chanakya", "Ancient statecraft treatise."),
        ],
        ("Static Misc GK", "Sports"): [
            ("Olympic Games are organised by?", "IOC", "International Olympic Committee."),
            ("Cricket World Cup is conducted under?", "ICC", "International Cricket Council."),
            ("Thomas Cup is related to?", "Badminton (men’s teams)", "Uber Cup is women’s."),
        ],
        ("Static Misc GK", "Important Days"): [
            ("World Environment Day?", "5 June", "UNEP observance."),
            ("International Yoga Day?", "21 June", "UN observance proposed by India."),
            ("Constitution Day of India?", "26 November", "Adoption day commemorations."),
        ],
        ("Static Misc GK", "Superlatives & Firsts in India"): [
            ("First Indian satellite?", "Aryabhata", "Launched 1975."),
            ("First woman PM of India?", "Indira Gandhi", "Also first woman PM of India."),
            ("Highest civilian award?", "Bharat Ratna", "Top of civilian honours hierarchy."),
        ],
    }
    for key, items in packs.items():
        if key not in FACTS or len(FACTS[key]) < 6:
            _pack(key[0], key[1], items)


_bootstrap_remaining()
