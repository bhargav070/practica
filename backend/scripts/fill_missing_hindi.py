"""
Fill missing Hindi for exam banks — professional tone, bulk + parallel.

Usage (from backend/):
  python scripts/fill_missing_hindi.py --exam all
  python scripts/fill_missing_hindi.py --exam upsc --workers 12
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from data.exams.upsc.questions.hi_enrich import text_key  # noqa: E402
from generate_hi_bank import apply_glossary, bank_path_for  # noqa: E402

TOPIC_HI: dict[str, str] = {
    "Historical Background": "ऐतिहासिक पृष्ठभूमि",
    "Making of Constitution": "संविधान का निर्माण",
    "Salient Features": "मुख्य विशेषताएँ",
    "Preamble": "उद्देशिका",
    "Citizenship": "नागरिकता",
    "Fundamental Rights": "मूल अधिकार",
    "DPSP": "नीति निदेशक तत्व",
    "Fundamental Duties": "मूल कर्तव्य",
    "Amendment of Constitution": "संविधान संशोधन",
    "Basic Structure": "मूल संरचना",
    "Parliament": "संसद",
    "President": "राष्ट्रपति",
    "Prime Minister": "प्रधानमंत्री",
    "Council of Ministers": "मंत्रिपरिषद्",
    "Judiciary": "न्यायपालिका",
    "Federalism": "संघवाद",
    "Emergency Provisions": "आपात उपबंध",
    "Constitutional Bodies": "संवैधानिक निकाय",
    "Local Government": "स्थानीय शासन",
    "State Executive": "राज्य कार्यपालिका",
    "State Legislature": "राज्य विधानमंडल",
    "Centre-State Relations": "केंद्र-राज्य संबंध",
    "Elections": "निर्वाचन",
    "Official Language": "राजभाषा",
    "Non-Constitutional Bodies": "गैर-संवैधानिक निकाय",
    "Rights Issues and Governance": "अधिकार एवं शासन",
    "Ancient India": "प्राचीन भारत",
    "Medieval India": "मध्यकालीन भारत",
    "Modern India": "आधुनिक भारत",
    "Art and Culture": "कला एवं संस्कृति",
    "World History": "विश्व इतिहास",
    "Post-Independence India": "स्वतंत्रता के बाद का भारत",
    "Physical Geography": "भौतिक भूगोल",
    "Indian Geography": "भारतीय भूगोल",
    "World Geography": "विश्व भूगोल",
    "Climate and Vegetation": "जलवायु एवं वनस्पति",
    "Economic Geography": "आर्थिक भूगोल",
    "Oceanography": "समुद्र विज्ञान",
    "Population and Settlement": "जनसंख्या एवं बस्तियाँ",
    "Resources and Agriculture": "संसाधन एवं कृषि",
    "National Income": "राष्ट्रीय आय",
    "Banking and Finance": "बैंकिंग एवं वित्त",
    "Fiscal Policy": "राजकोषीय नीति",
    "Monetary Policy": "मौद्रिक नीति",
    "External Sector": "बाह्य क्षेत्र",
    "Agriculture and Food": "कृषि एवं खाद्य",
    "Industry and Infrastructure": "उद्योग एवं अवसंरचना",
    "Inflation and Employment": "मुद्रास्फीति एवं रोजगार",
    "Inclusive Growth": "समावेशी विकास",
    "Budget and Planning": "बजट एवं योजना",
    "Ecology Basics": "पारिस्थितिकी की मूल बातें",
    "Biodiversity": "जैव विविधता",
    "Climate Change": "जलवायु परिवर्तन",
    "Environmental Acts": "पर्यावरण संबंधी अधिनियम",
    "Pollution": "प्रदूषण",
    "Conservation and Protected Areas": "संरक्षण एवं संरक्षित क्षेत्र",
    "International Conventions": "अंतरराष्ट्रीय अभिसमय",
    "Physics": "भौतिकी",
    "Chemistry": "रसायन",
    "Biology": "जीव विज्ञान",
    "Space and Defence": "अंतरिक्ष एवं रक्षा",
    "IT and Innovations": "सूचना प्रौद्योगिकी एवं नवाचार",
    "Biotechnology": "जैव प्रौद्योगिकी",
    "Health and Diseases": "स्वास्थ्य एवं रोग",
    "Energy": "ऊर्जा",
    "National": "राष्ट्रीय",
    "International": "अंतरराष्ट्रीय",
    "Economy": "अर्थव्यवस्था",
    "Science and Technology": "विज्ञान एवं प्रौद्योगिकी",
    "Environment": "पर्यावरण",
    "Schemes and Governance": "योजनाएँ एवं शासन",
    "Awards Sports and Misc GK": "पुरस्कार, खेल एवं विविध जीके",
    "Analogies & Classification": "समानता एवं वर्गीकरण",
    "Coding-Decoding": "कोडिंग-डिकोडिंग",
    "Series (Number & Alphabet)": "श्रृंखला (संख्या एवं वर्ण)",
    "Blood Relations": "रक्त संबंध",
    "Direction Sense": "दिशा बोध",
    "Syllogism & Venn Diagrams": "न्याय वाक्य एवं वेन आरेख",
    "Seating & Puzzles": "बैठक व्यवस्था एवं पहेलियाँ",
    "Non-Verbal Reasoning": "अशाब्दिक तर्क",
    "Statement & Conclusion": "कथन एवं निष्कर्ष",
    "Ranking Ordering & Alphabet Test": "रैंकिंग, क्रम एवं वर्ण परीक्षण",
    "Clock Calendar & Dice": "घड़ी, कैलेंडर एवं पासा",
    "Indian History": "भारतीय इतिहास",
    "Geography": "भूगोल",
    "Indian Polity & Constitution": "भारतीय राजव्यवस्था एवं संविधान",
    "General Science": "सामान्य विज्ञान",
    "Static GK": "स्थिर जीके",
    "Current Affairs": "समसामयिकी",
    "Computer Awareness Basics": "कंप्यूटर जागरूकता",
    "Number System & Simplification": "संख्या पद्धति एवं सरलीकरण",
    "Percentage Ratio Average": "प्रतिशत, अनुपात, औसत",
    "Profit Loss & Discount": "लाभ-हानि एवं छूट",
    "SI CI & Partnership": "साधारण/चक्रवृद्धि ब्याज एवं साझेदारी",
    "Time Work & Pipes": "समय-कार्य एवं पाइप",
    "Time Speed Distance": "समय, चाल, दूरी",
    "Algebra": "बीजगणित",
    "Geometry & Mensuration": "ज्यामिति एवं क्षेत्रमिति",
    "Trigonometry": "त्रिकोणमिति",
    "Data Interpretation": "आँकड़ा निर्वचन",
    "Mixture Alligation & Averages Advanced": "मिश्रण, एलिगेशन एवं उन्नत औसत",
    "Boat Stream & Races": "नाव-धारा एवं दौड़",
    "Grammar Basics": "व्याकरण आधार",
    "Error Spotting & Sentence Improvement": "त्रुटि पहचान एवं वाक्य सुधार",
    "Vocabulary (Synonyms Antonyms)": "शब्दावली (पर्याय/विलोम)",
    "Idioms & One Word Substitution": "मुहावरे एवं एक शब्द",
    "Voice & Narration": "वाच्य एवं कथन",
    "Cloze Test & Para Jumbles": "क्लोज टेस्ट एवं पैरा जंबल",
    "Reading Comprehension": "अपठित गद्यांश",
    "Spelling & Fill in the Blanks": "वर्तनी एवं रिक्त स्थान",
    "Advanced Arithmetic": "उन्नत अंकगणित",
    "Advanced Algebra": "उन्नत बीजगणित",
    "Advanced Geometry & Mensuration": "उन्नत ज्यामिति एवं क्षेत्रमिति",
    "Trigonometry & Heights Distances": "त्रिकोणमिति एवं ऊँचाई-दूरी",
    "Data Interpretation Advanced": "उन्नत आँकड़ा निर्वचन",
    "Elementary Statistics": "प्रारंभिक सांख्यिकी",
    "Advanced Verbal Reasoning": "उन्नत शाब्दिक तर्क",
    "Advanced Non-Verbal": "उन्नत अशाब्दिक तर्क",
    "Critical Reasoning": "आलोचनात्मक तर्क",
    "Complex Puzzles": "जटिल पहेलियाँ",
    "Advanced Grammar": "उन्नत व्याकरण",
    "Advanced Vocabulary": "उन्नत शब्दावली",
    "Passage & Cloze Advanced": "उन्नत गद्यांश एवं क्लोज",
    "Sentence Rearrangement": "वाक्य पुनर्व्यवस्था",
    "Static GK Deep Dive": "स्थिर जीके गहन",
    "Science & Tech Awareness": "विज्ञान एवं तकनीक जागरूकता",
    "Economy & Schemes": "अर्थव्यवस्था एवं योजनाएँ",
    "Current Affairs Deep Dive": "समसामयिकी गहन",
    "Computer Basics & Generations": "कंप्यूटर आधार एवं पीढ़ियाँ",
    "Hardware & Software": "हार्डवेयर एवं सॉफ्टवेयर",
    "MS Office": "एमएस ऑफिस",
    "Networking & Internet": "नेटवर्किंग एवं इंटरनेट",
    "Cyber Security & Shortcuts": "साइबर सुरक्षा एवं शॉर्टकट",
    "Collection & Presentation of Data": "आँकड़ों का संग्रह एवं प्रस्तुति",
    "Measures of Central Tendency": "केंद्रीय प्रवृत्ति के माप",
    "Measures of Dispersion": "अपकिरण के माप",
    "Correlation & Regression": "सहसंबंध एवं प्रतिगमन",
    "Probability & Distributions": "प्रायिकता एवं बंटन",
    "Sampling & Hypothesis Testing": "प्रतिचयन एवं परिकल्पना परीक्षण",
    "Index Numbers & Time Series": "सूचकांक एवं काल श्रेणी",
    "Fundamental Principles of Accounting": "लेखांकन के मूल सिद्धांत",
    "Financial Accounting": "वित्तीय लेखांकन",
    "Basic Concepts of Economics": "अर्थशास्त्र की मूल अवधारणाएँ",
    "Indian Economy": "भारतीय अर्थव्यवस्था",
    "Finance Commission & Budget Basics": "वित्त आयोग एवं बजट आधार",
    "Polity": "राजव्यवस्था",
    "History": "इतिहास",
    "Geography": "भूगोल",
    "Science & Tech": "विज्ञान एवं प्रौद्योगिकी",
    "Environment": "पर्यावरण",
}

OPT_MAP = {
    "Only one": "केवल एक",
    "Only two": "केवल दो",
    "Only three": "केवल तीन",
    "Both": "दोनों",
    "None": "कोई नहीं",
    "All three": "तीनों",
    "All four": "चारों",
    "Cannot be determined": "निर्धारित नहीं किया जा सकता",
    "1 only": "केवल 1",
    "2 only": "केवल 2",
    "3 only": "केवल 3",
    "Both 1 and 2": "1 और 2 दोनों",
    "Neither 1 nor 2": "न तो 1 और न ही 2",
    "1 and 2 only": "केवल 1 और 2",
    "2 and 3 only": "केवल 2 और 3",
    "1 and 3 only": "केवल 1 और 3",
    "1, 2 and 3": "1, 2 और 3",
    "Both A and R are true and R is the correct explanation of A": "A और R दोनों सत्य हैं और R, A की सही व्याख्या है",
    "Both A and R are true but R is not the correct explanation of A": "A और R दोनों सत्य हैं, किन्तु R, A की सही व्याख्या नहीं है",
    "A is true but R is false": "A सत्य है, किन्तु R असत्य है",
    "A is false but R is true": "A असत्य है, किन्तु R सत्य है",
}


def phrase_cache_path(exam: str) -> Path:
    return bank_path_for(exam).with_name("hi_phrase_cache.json")


def atomic_write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    tmp.write_text(payload, encoding="utf-8")
    tmp.replace(path)


def load_json_dict(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def _translate_one(text: str) -> tuple[str, str]:
    raw = (text or "").strip()
    if not raw:
        return raw, ""
    if raw in OPT_MAP:
        return raw, OPT_MAP[raw]
    if raw in TOPIC_HI:
        return raw, TOPIC_HI[raw]
    if re.fullmatch(r"[A-D]\s*[-–]\s*\d+(\s*,\s*[A-D]\s*[-–]\s*\d+)*", raw):
        return raw, raw
    if re.fullmatch(r"[\d\s.,/%+\-–—]+", raw) or len(raw) <= 2:
        return raw, raw
    # already Devanagari-heavy
    if sum(1 for c in raw if "\u0900" <= c <= "\u097F") > max(8, len(raw) // 4):
        return raw, raw

    from deep_translator import GoogleTranslator
    from deep_translator.exceptions import TooManyRequests

    # Gentle pacing — Google free endpoint bans aggressive parallelism
    time.sleep(0.35)
    for attempt in range(6):
        try:
            hi = GoogleTranslator(source="en", target="hi").translate(raw[:4500])
            if (hi or "").strip():
                return raw, apply_glossary(hi.strip())
        except TooManyRequests:
            wait = 8 * (attempt + 1)
            time.sleep(wait)
        except Exception:
            time.sleep(1.2 * (attempt + 1))
    return raw, raw


def bulk_translate(phrases: set[str], *, workers: int, cache_path: Path) -> dict[str, str]:
    out = load_json_dict(cache_path)
    out = {str(k): str(v) for k, v in out.items() if isinstance(k, str)}

    pending: list[str] = []
    for p in phrases:
        p = (p or "").strip()
        if not p:
            continue
        patterned = translate_option_pattern(p)
        if patterned is not None:
            out[p] = patterned
            continue
        if p in OPT_MAP:
            out[p] = OPT_MAP[p]
        elif p in TOPIC_HI:
            out[p] = TOPIC_HI[p]
        elif p in out and (out[p] or "").strip():
            continue
        else:
            pending.append(p)

    pending = sorted(set(pending), key=len)
    total = len(pending)
    print(f"  translating {total} phrases ({len(out)} cached) workers={workers}", flush=True)
    if not pending:
        atomic_write_json(cache_path, out)
        return out

    done = 0
    # Keep concurrency low — free Google endpoint rate-limits aggressively
    with ThreadPoolExecutor(max_workers=max(1, min(workers, 3))) as pool:
        futures = {pool.submit(_translate_one, p): p for p in pending}
        for fut in as_completed(futures):
            src, hi = fut.result()
            out[src] = hi
            done += 1
            if done % 50 == 0 or done == total:
                atomic_write_json(cache_path, out)
                print(f"    phrases {done}/{total}", flush=True)

    atomic_write_json(cache_path, out)
    return out


def translate_option_pattern(text: str) -> str | None:
    """Professional Hindi for high-frequency remix option frames. None = not matched."""
    raw = (text or "").strip()
    if not raw:
        return ""
    if raw in OPT_MAP:
        return OPT_MAP[raw]
    if raw in TOPIC_HI:
        return TOPIC_HI[raw]

    m = re.match(r"^'(.+)' is outside all Indian competitive exam syllabi$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"'{label}' सभी भारतीय प्रतियोगी परीक्षा पाठ्यक्रमों से बाहर है"

    if raw == "Only current affairs memes are enough with zero static base":
        return "बिना स्थिर आधार के केवल करंट अफेयर्स संबंधी मनोरंजन पर्याप्त है"

    if raw == "Concepts can be skipped if one reads only entertainment news":
        return "यदि केवल मनोरंजन समाचार पढ़े जाएँ तो अवधारणाओं को छोड़ देना चाहिए"

    m = re.match(r"^It is a standard objective-paper theme under (.+)$", raw)
    if m:
        sub = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"यह {sub} के अंतर्गत वस्तुनिष्ठ प्रश्न-पत्र का एक मानक विषय है"

    m = re.match(r"^Standard textbooks cover '(.+)'$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"मानक पाठ्यपुस्तकें '{label}' को समाहित करती हैं"

    m = re.match(r"^'(.+)' questions have no logical pattern ever$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"'{label}' प्रश्नों में कभी कोई तार्किक पैटर्न नहीं होता"

    m = re.match(r"^Standard methods for '(.+)' should be applied step-by-step$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"'{label}' के लिए मानक विधियों को चरणबद्ध रूप से लागू करना चाहिए"

    if raw == "Guessing without options elimination is always best":
        return "विकल्प-निरसन के बिना अनुमान लगाना सदैव सर्वोत्तम है"

    if raw == "Syllabus topics can be skipped with zero practice":
        return "पाठ्यक्रम विषयों को बिना अभ्यास के छोड़ दिया जा सकता है"

    m = re.match(r"^(.+) is part of the standard exam syllabus coverage$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"{label} मानक परीक्षा पाठ्यक्रम कवरेज का भाग है"

    m = re.match(r"^Practise core patterns under (.+)\.$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"{label} के अंतर्गत मूल पैटर्नों का अभ्यास कीजिए।"

    m = re.match(r"^Practise core patterns under (.+)$", raw)
    if m:
        label = TOPIC_HI.get(m.group(1)) or m.group(1)
        return f"{label} के अंतर्गत मूल पैटर्नों का अभ्यास कीजिए।"

    return None


def polish_en_fragment(text: str) -> str:
    """Convert known English remix fragments that appear inside AR/context stems."""
    raw = (text or "").strip()
    if not raw:
        return ""

    patterned = translate_option_pattern(raw)
    if patterned is not None:
        return patterned

    m = re.match(
        r"^Which of the following best describes the exam relevance of '(.+?)' in (.+?)\?(?:\s*\(concept drill (\d+)\))?\.?$",
        raw,
    )
    if m:
        subj = TOPIC_HI.get(m.group(2)) or m.group(2)
        concept = TOPIC_HI.get(m.group(1)) or m.group(1)
        suffix = f" (अवधारणा अभ्यास {m.group(3)})" if m.group(3) else ""
        return f"निम्नलिखित में से कौन-सा '{concept}' ({subj}) की परीक्षा-प्रासंगिकता का सर्वाधिक उपयुक्त वर्णन करता है?{suffix}"

    m = re.match(
        r"^SSC CGL practice — (.+): which statement is most appropriate\?(?:\s*\(set (\d+)\))?\.?$",
        raw,
    )
    if m:
        topic_hi = TOPIC_HI.get(m.group(1)) or m.group(1)
        suffix = f" (सेट {m.group(2)})" if m.group(2) else ""
        return f"SSC CGL अभ्यास — {topic_hi}: कौन-सा कथन सर्वाधिक उपयुक्त है?{suffix}"

    m = re.match(r"^Standard textbooks cover '(.+)'\.?$", raw)
    if m:
        return f"मानक पाठ्यपुस्तकें '{m.group(1)}' को समाहित करती हैं"

    m = re.match(r"^(.+) is examined in objective papers\.?$", raw)
    if m:
        inner = polish_en_fragment(m.group(1).strip())
        return f"{inner} वस्तुनिष्ठ प्रश्न-पत्रों में परीक्षित होता है"

    return raw


def tmap(cache: dict[str, str], text: str) -> str:
    raw = (text or "").strip()
    if not raw:
        return ""
    patterned = translate_option_pattern(raw)
    if patterned is not None:
        return patterned
    polished = polish_en_fragment(raw)
    if polished != raw:
        return polished
    if raw in cache:
        cached = cache[raw]
        # If cache still holds English remix text, polish it
        if cached == raw or "Which of the following" in cached or "exam relevance" in cached:
            return polish_en_fragment(raw)
        return cached
    if raw in OPT_MAP:
        return OPT_MAP[raw]
    if raw in TOPIC_HI:
        return TOPIC_HI[raw]
    return polish_en_fragment(raw)


def topic_label(topic: str, cache: dict[str, str]) -> str:
    return TOPIC_HI.get(topic) or tmap(cache, topic)


def is_templated(text: str) -> bool:
    text = (text or "").strip()
    if re.match(r"^Assertion \(A\):\s*", text, flags=re.S):
        return True
    if re.match(r"^With reference to .+?, which one of the following is NOT correct\?\s*$", text):
        return True
    if re.match(r"^In the context of .+?, '(.+)' best corresponds to which option\?\s*$", text, flags=re.S):
        return True
    if re.match(r"^\[Practice set \d+\] Regarding .+?: which option correctly reflects — (.+)\?\s*$", text, flags=re.S):
        return True
    if re.match(r"^Drill \d+ — .+?: Choose the correct statement related to: (.+) \(variant \d+\)\.\s*$", text, flags=re.S):
        return True
    if re.match(
        r"^Syllabus drill \d+: '.+?' under (.+?) — which statement is most appropriate for exam preparation\?(?: \(form \d+\))?\s*$",
        text,
    ):
        return True
    if re.match(
        r"^Which of the following best describes the exam relevance of '(.+?)' in (.+?)\?(?:\s*\(concept drill \d+\))?\s*$",
        text,
    ):
        return True
    if re.match(
        r"^SSC CGL practice — (.+): which statement is most appropriate\?(?:\s*\(set \d+\))?\s*$",
        text,
    ):
        return True
    if "\n\n" in text and (
        "Which of the statements given above is/are correct?" in text
        or "How many of the above statements are correct?" in text
        or "Which of the following statements about" in text
    ):
        return True
    return False


def collect_phrases(row: dict) -> set[str]:
    phrases: set[str] = set()
    phrases.add(row.get("topic") or "")
    for k in ("option_a", "option_b", "option_c", "option_d"):
        opt = (row.get(k) or "").strip()
        if translate_option_pattern(opt) is None:
            phrases.add(opt)
    text = (row.get("question_text") or "").strip()

    m = re.match(r"^Assertion \(A\):\s*(.+?)\nReason \(R\):\s*(.+?)(?:\n\n|$)", text, flags=re.S)
    if m:
        phrases.add(m.group(1).strip())
        phrases.add(m.group(2).strip())
        return {p for p in phrases if p}

    m = re.match(r"^In the context of (.+?), '(.+)' best corresponds", text, flags=re.S)
    if m:
        phrases.add(m.group(2).strip())
        return {p for p in phrases if p}

    m = re.match(r"^\[Practice set \d+\] Regarding .+?: which option correctly reflects — (.+)\?\s*$", text, flags=re.S)
    if m:
        phrases.add(m.group(1).strip())
        return {p for p in phrases if p}

    m = re.match(r"^Drill \d+ — .+?: Choose the correct statement related to: (.+) \(variant \d+\)\.\s*$", text, flags=re.S)
    if m:
        phrases.add(m.group(1).strip())
        return {p for p in phrases if p}

    m = re.match(
        r"^Syllabus drill \d+: '.+?' under (.+?) — which statement is most appropriate for exam preparation\?(?: \(form \d+\))?\s*$",
        text,
    )
    if m:
        phrases.add(m.group(1).strip())
        return {p for p in phrases if p}

    if re.match(
        r"^Which of the following best describes the exam relevance of '(.+?)' in (.+?)\?(?:\s*\(concept drill \d+\))?\s*$",
        text,
    ):
        return {p for p in phrases if p}

    if re.match(
        r"^SSC CGL practice — (.+): which statement is most appropriate\?(?:\s*\(set \d+\))?\s*$",
        text,
    ):
        return {p for p in phrases if p}

    if "\n\n" in text and (
        "Which of the statements given above is/are correct?" in text
        or "How many of the above statements are correct?" in text
        or "Which of the following statements about" in text
    ):
        parts = text.split("\n\n")
        stem = parts[0].strip()
        if stem.startswith("With reference to"):
            inner = re.sub(r"^With reference to\s+", "", stem).strip().rstrip(":")
            phrases.add(inner)
        for line in text.split("\n"):
            mm = re.match(r"^\d+\.\s+(.*)$", line.strip())
            if mm:
                phrases.add(mm.group(1).strip())
        return {p for p in phrases if p}

    # Full-stem fallback — translate whole question once
    phrases.add(text)
    return {p for p in phrases if p}


def assemble_hi(row: dict, cache: dict[str, str]) -> dict[str, str]:
    text = (row.get("question_text") or "").strip()
    topic = row.get("topic") or ""
    th = topic_label(topic, cache)

    def opts() -> tuple[str, str, str, str]:
        return (
            tmap(cache, row.get("option_a") or ""),
            tmap(cache, row.get("option_b") or ""),
            tmap(cache, row.get("option_c") or ""),
            tmap(cache, row.get("option_d") or ""),
        )

    m = re.match(
        r"^Assertion \(A\):\s*(.+?)\nReason \(R\):\s*(.+?)(?:\n\nSelect the correct answer:)?\s*$",
        text,
        flags=re.S,
    )
    if m:
        return {
            "question_text_hi": f"अभिकथन (A): {tmap(cache, m.group(1).strip())}\nकारण (R): {tmap(cache, m.group(2).strip())}\n\nसही उत्तर चुनिए:",
            "option_a_hi": OPT_MAP[row["option_a"]] if row.get("option_a") in OPT_MAP else tmap(cache, row.get("option_a") or ""),
            "option_b_hi": OPT_MAP[row["option_b"]] if row.get("option_b") in OPT_MAP else tmap(cache, row.get("option_b") or ""),
            "option_c_hi": OPT_MAP[row["option_c"]] if row.get("option_c") in OPT_MAP else tmap(cache, row.get("option_c") or ""),
            "option_d_hi": OPT_MAP[row["option_d"]] if row.get("option_d") in OPT_MAP else tmap(cache, row.get("option_d") or ""),
            "explanation_hi": "",
        }

    if re.match(r"^With reference to .+?, which one of the following is NOT correct\?\s*$", text):
        oa, ob, oc, od = opts()
        return {
            "question_text_hi": f"{th} के संदर्भ में, निम्नलिखित में से कौन-सा सही नहीं है?",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    m = re.match(r"^In the context of .+?, '(.+)' best corresponds to which option\?\s*$", text, flags=re.S)
    if m:
        oa, ob, oc, od = opts()
        return {
            "question_text_hi": f"{th} के संदर्भ में, '{tmap(cache, m.group(1).strip())}' निम्नलिखित में से किस विकल्प से सर्वाधिक मेल खाता है?",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    m = re.match(
        r"^\[Practice set (\d+)\] Regarding .+?: which option correctly reflects — (.+)\?\s*$",
        text,
        flags=re.S,
    )
    if m:
        oa, ob, oc, od = opts()
        return {
            "question_text_hi": f"[अभ्यास सेट {m.group(1)}] {th} के संबंध में: कौन-सा विकल्प सही रूप से यह दर्शाता है — {tmap(cache, m.group(2).strip())}?",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    m = re.match(
        r"^Drill (\d+) — .+?: Choose the correct statement related to: (.+) \(variant \d+\)\.\s*$",
        text,
        flags=re.S,
    )
    if m:
        oa, ob, oc, od = opts()
        return {
            "question_text_hi": f"अभ्यास {m.group(1)} — {th}: निम्नलिखित से संबंधित सही कथन चुनिए: {tmap(cache, m.group(2).strip())}।",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    m = re.match(
        r"^Syllabus drill (\d+): '.+?' under (.+?) — which statement is most appropriate for exam preparation\?(?: \(form \d+\))?\s*$",
        text,
    )
    if m:
        oa, ob, oc, od = opts()
        subj = topic_label(m.group(2), cache)
        return {
            "question_text_hi": f"पाठ्यक्रम अभ्यास {m.group(1)}: {th} ({subj}) — परीक्षा तैयारी के लिए कौन-सा कथन सर्वाधिक उपयुक्त है?",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    m = re.match(
        r"^Which of the following best describes the exam relevance of '(.+?)' in (.+?)\?(?:\s*\(concept drill (\d+)\))?\s*$",
        text,
    )
    if m:
        oa, ob, oc, od = opts()
        subj = topic_label(m.group(2), cache)
        concept = topic_label(m.group(1), cache)
        drill = m.group(3)
        suffix = f" (अवधारणा अभ्यास {drill})" if drill else ""
        return {
            "question_text_hi": f"निम्नलिखित में से कौन-सा '{concept}' ({subj}) की परीक्षा-प्रासंगिकता का सर्वाधिक उपयुक्त वर्णन करता है?{suffix}",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    m = re.match(r"^SSC CGL practice — (.+): which statement is most appropriate\?(?:\s*\(set (\d+)\))?\s*$", text)
    if m:
        oa, ob, oc, od = opts()
        topic_hi = topic_label(m.group(1), cache)
        set_no = m.group(2)
        suffix = f" (सेट {set_no})" if set_no else ""
        return {
            "question_text_hi": f"SSC CGL अभ्यास — {topic_hi}: कौन-सा कथन सर्वाधिक उपयुक्त है?{suffix}",
            "option_a_hi": oa,
            "option_b_hi": ob,
            "option_c_hi": oc,
            "option_d_hi": od,
            "explanation_hi": "",
        }

    if "\n\n" in text and (
        "Which of the statements given above is/are correct?" in text
        or "How many of the above statements are correct?" in text
        or "Which of the following statements about" in text
    ):
        parts = text.split("\n\n")
        stem = parts[0].strip()
        stmt_block = ""
        footer = ""
        for i, part in enumerate(parts[1:], start=1):
            if re.match(r"^\d+\.\s+", part.strip()):
                stmt_block = part.strip()
                footer = "\n\n".join(parts[i + 1 :]).strip()
                break
        if stmt_block:
            if stem.startswith("Consider the following statements about"):
                stem_hi = f"{th} के बारे में निम्नलिखित कथनों पर विचार कीजिए:"
            elif stem.startswith("Which of the following statements about"):
                stem_hi = f"{th} के बारे में निम्नलिखित कथनों में से कौन-सा/से सही है/हैं?"
            elif stem.startswith("With reference to"):
                m_ref = re.match(
                    r"^With reference to 'SSC CGL practice — (.+): which statement is most appropriate\?(?:\s*\(set (\d+)\))?', consider:?\s*$",
                    stem,
                )
                if m_ref:
                    topic_hi = topic_label(m_ref.group(1), cache)
                    set_no = m_ref.group(2)
                    suffix = f" (सेट {set_no})" if set_no else ""
                    stem_hi = f"SSC CGL अभ्यास — {topic_hi}{suffix} के संदर्भ में निम्नलिखित कथनों पर विचार कीजिए:"
                else:
                    m_rel = re.match(
                        r"^With reference to 'Which of the following best describes the exam relevance of '(.+?)' in (.+?)\?(?:\s*\(concept drill (\d+)\))?', consider:?\s*$",
                        stem,
                    )
                    if m_rel:
                        concept = topic_label(m_rel.group(1), cache)
                        subj = topic_label(m_rel.group(2), cache)
                        stem_hi = f"'{concept}' ({subj}) की परीक्षा-प्रासंगिकता के संदर्भ में विचार कीजिए:"
                    else:
                        inner = re.sub(r"^With reference to\s+", "", stem).strip().rstrip(":")
                        stem_hi = f"{tmap(cache, inner)} के संदर्भ में विचार कीजिए:"
            else:
                stem_hi = tmap(cache, stem)

            lines_hi = []
            for line in stmt_block.split("\n"):
                line = line.strip()
                mm = re.match(r"^(\d+)\.\s+(.*)$", line)
                if mm:
                    lines_hi.append(f"{mm.group(1)}. {tmap(cache, mm.group(2))}")
            if "How many of the above statements are correct?" in footer:
                foot_hi = "उपर्युक्त कथनों में से कितने सही हैं?"
            else:
                foot_hi = "उपर्युक्त कथनों में से कौन-सा/से सही है/हैं?"
            oa, ob, oc, od = opts()
            return {
                "question_text_hi": apply_glossary(f"{stem_hi}\n\n" + "\n".join(lines_hi) + f"\n\n{foot_hi}"),
                "option_a_hi": oa,
                "option_b_hi": ob,
                "option_c_hi": oc,
                "option_d_hi": od,
                "explanation_hi": "",
            }

    oa, ob, oc, od = opts()
    return {
        "question_text_hi": tmap(cache, text),
        "option_a_hi": oa,
        "option_b_hi": ob,
        "option_c_hi": oc,
        "option_d_hi": od,
        "explanation_hi": "",
    }


def load_raw_rows(exam: str) -> list[dict]:
    """Load English rows without relying on module-level cached enrich."""
    if exam == "upsc":
        from data.exams.upsc.questions import (
            batch2,
            chapter_fill,
            current_affairs,
            economy,
            environment,
            facts_expander,
            geography,
            history,
            polity,
            science,
        )
        from data.exams.upsc.questions import quota_fill

        raw: list[dict] = []
        for mod in (
            polity,
            history,
            geography,
            economy,
            environment,
            science,
            current_affairs,
            facts_expander,
            chapter_fill,
            batch2,
            quota_fill,
        ):
            raw.extend(mod.build())
        # legacy PYQ if present
        try:
            from data.upsc_pyq import ALL_PYQ

            for row in ALL_PYQ:
                raw.append(
                    {
                        "subject": row["subject"],
                        "topic": row["topic"],
                        "difficulty": row.get("difficulty", "medium"),
                        "question_text": row["question_text"],
                        "option_a": row["option_a"],
                        "option_b": row["option_b"],
                        "option_c": row["option_c"],
                        "option_d": row["option_d"],
                        "correct_option": row["correct_option"],
                        "explanation": row.get("explanation", ""),
                        "year": row.get("year", 0),
                        "pattern": "pyq",
                        "tags": ["pyq"],
                    }
                )
        except Exception:
            pass
        return raw

    if exam == "ssc_cgl":
        from data.exams.ssc_cgl.questions import build_all_ssc_questions

        # build_all_ssc_questions enriches; strip hi so we re-decide from bank
        rows = build_all_ssc_questions()
        cleaned = []
        for row in rows:
            item = dict(row)
            for f in (
                "question_text_hi",
                "option_a_hi",
                "option_b_hi",
                "option_c_hi",
                "option_d_hi",
                "explanation_hi",
            ):
                item.pop(f, None)
            cleaned.append(item)
        return cleaned

    if exam == "gk":
        from data.exams.gk.content import build_all_questions as build_gk

        rows = build_gk(per_topic_target=45)
        cleaned = []
        for row in rows:
            item = dict(row)
            for f in (
                "question_text_hi",
                "option_a_hi",
                "option_b_hi",
                "option_c_hi",
                "option_d_hi",
                "explanation_hi",
            ):
                item.pop(f, None)
            cleaned.append(item)
        return cleaned

    from data.exams import EXAM_QUESTION_LOADERS, get_exam_questions

    if exam in EXAM_QUESTION_LOADERS:
        rows = get_exam_questions(exam)
        cleaned = []
        for row in rows:
            item = dict(row)
            for f in (
                "question_text_hi",
                "option_a_hi",
                "option_b_hi",
                "option_c_hi",
                "option_d_hi",
                "explanation_hi",
            ):
                item.pop(f, None)
            cleaned.append(item)
        return cleaned
    raise ValueError(exam)


def generate(
    exam: str,
    *,
    workers: int,
    limit: int | None,
    offline: bool = False,
    repolish: bool = False,
) -> None:
    path = bank_path_for(exam)
    cache_path = phrase_cache_path(exam)
    existing = load_json_dict(path)

    rows = load_raw_rows(exam)
    unique: dict[str, dict] = {}
    for row in rows:
        unique.setdefault(text_key(row["question_text"]), row)

    if repolish:
        markers = ("Which of the following", "exam relevance", "Select the correct answer", "SSC CGL practice —")
        missing = []
        for k, r in unique.items():
            hi = (existing.get(k, {}).get("question_text_hi") or "")
            if any(m in hi for m in markers) or not hi.strip():
                missing.append((k, r))
    else:
        missing = [
            (k, r)
            for k, r in unique.items()
            if not (existing.get(k, {}).get("question_text_hi") or "").strip()
        ]
    if limit:
        missing = missing[:limit]

    templated = sum(1 for _, r in missing if is_templated(r.get("question_text") or ""))
    print(
        f"[{exam}] unique={len(unique)} bank={len(existing)} todo={len(missing)} "
        f"templated={templated} full_mt={len(missing) - templated} "
        f"offline={offline} repolish={repolish}",
        flush=True,
    )
    if not missing:
        print(f"[{exam}] nothing to do", flush=True)
        return

    phrases: set[str] = set()
    for _, row in missing:
        phrases |= collect_phrases(row)

    if offline or repolish:
        cache = load_json_dict(cache_path)
        cache.update(OPT_MAP)
        cache.update(TOPIC_HI)
        for p in list(phrases):
            hit = translate_option_pattern(p)
            if hit is not None:
                cache[p] = hit
        print(f"  offline/repolish assemble with cache={len(cache)} phrases={len(phrases)}", flush=True)
    else:
        cache = bulk_translate(phrases, workers=workers, cache_path=cache_path)

    for i, (key, row) in enumerate(missing, start=1):
        entry = assemble_hi(row, cache)
        if not (entry.get("question_text_hi") or "").strip():
            entry["question_text_hi"] = row.get("question_text") or ""
        if key in existing and (existing[key].get("explanation_hi") or "").strip():
            entry["explanation_hi"] = existing[key]["explanation_hi"]
        existing[key] = entry
        if i % 250 == 0 or i == len(missing):
            atomic_write_json(path, existing)
            print(f"  [{exam}] assembled {i}/{len(missing)} keys={len(existing)}", flush=True)

    atomic_write_json(path, existing)
    verify = load_json_dict(path)
    with_hi = sum(1 for v in verify.values() if (v.get("question_text_hi") or "").strip())
    bad = sum(
        1
        for v in verify.values()
        if "Which of the following" in (v.get("question_text_hi") or "")
        or "exam relevance" in (v.get("question_text_hi") or "")
    )
    print(
        f"[{exam}] wrote {path} keys={len(verify)} with_hi={with_hi} leftover_en_markers={bad}",
        flush=True,
    )


def sync_db(exam_codes: list[str]) -> None:
    from app.core.database import SessionLocal, engine
    from app.core.schema_compat import ensure_content_schema_compat
    from app.shared.models import Exam, Question, Subject
    from data.exams import get_exam_questions
    from seed_questions import seed_question_bank

    ensure_content_schema_compat(engine)
    db = SessionLocal()
    try:
        for code in exam_codes:
            rows = get_exam_questions(code)
            with_hi = sum(1 for r in rows if (r.get("question_text_hi") or "").strip())
            print(f"[sync {code}] rows={len(rows)} with_hi_in_source={with_hi}", flush=True)
            added = seed_question_bank(db, rows=rows, exam_code=code)
            print(f"[sync {code}] inserted_new={added}", flush=True)

            exam = db.query(Exam).filter(Exam.code == code).first()
            sids = [s.id for s in db.query(Subject).filter(Subject.exam_id == exam.id)]
            total = db.query(Question).filter(Question.subject_id.in_(sids), Question.is_active.is_(True)).count()
            hi = (
                db.query(Question)
                .filter(
                    Question.subject_id.in_(sids),
                    Question.is_active.is_(True),
                    Question.question_text_hi.isnot(None),
                    Question.question_text_hi != "",
                )
                .count()
            )
            print(f"[db {code}] active={total} with_hindi={hi} missing={total - hi}", flush=True)
    finally:
        db.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    from data.exams import list_exam_codes

    parser.add_argument("--exam", choices=[*list_exam_codes(), "all"], default="all")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--skip-sync", action="store_true")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Assemble from templates/cache only (no Google MT).",
    )
    parser.add_argument(
        "--repolish",
        action="store_true",
        help="Rebuild all Hindi entries from templates/cache (fixes leftover English fragments).",
    )
    args = parser.parse_args()
    exams = list_exam_codes() if args.exam == "all" else [args.exam]
    for exam in exams:
        generate(
            exam,
            workers=max(1, args.workers),
            limit=args.limit,
            offline=args.offline or args.repolish,
            repolish=args.repolish,
        )
    if not args.skip_sync:
        sync_db(exams)


if __name__ == "__main__":
    main()
