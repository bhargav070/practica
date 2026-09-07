"""
Generate hi_bank.json for an exam's question bank (EN → HI).

Usage (from backend/):
  python scripts/generate_hi_bank.py --exam upsc
  python scripts/generate_hi_bank.py --exam ssc_cgl
  python scripts/generate_hi_bank.py --exam all

Uses deep-translator (Google) + an exam glossary for standard Hindi paper terms.
Safe to re-run: resumes from existing hi_bank.json keys.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from data.exams.upsc.questions.hi_enrich import text_key  # noqa: E402

# Common UPSC / SSC Hindi paper phrasing (applied after MT for consistency).
GLOSSARY: list[tuple[str, str]] = [
    (r"\bAssertion \(A\)\b", "अभिकथन (A)"),
    (r"\bReason \(R\)\b", "कारण (R)"),
    (r"\bList-I\b", "सूची-I"),
    (r"\bList-II\b", "सूची-II"),
    (r"\bFundamental Rights\b", "मूल अधिकार"),
    (r"\bDirective Principles of State Policy\b", "राज्य के नीति निदेशक तत्व"),
    (r"\bFundamental Duties\b", "मूल कर्तव्य"),
    (r"\bConstituent Assembly\b", "संविधान सभा"),
    (r"\bDrafting Committee\b", "मसौदा समिति"),
    (r"\bGovernor-General\b", "गवर्नर-जनरल"),
    (r"\bPresident of India\b", "भारत के राष्ट्रपति"),
    (r"\bPrime Minister\b", "प्रधानमंत्री"),
    (r"\bSupreme Court\b", "उच्चतम न्यायालय"),
    (r"\bHigh Court\b", "उच्च न्यायालय"),
    (r"\bParliament\b", "संसद"),
    (r"\bLok Sabha\b", "लोक सभा"),
    (r"\bRajya Sabha\b", "राज्य सभा"),
    (r"\bElection Commission\b", "निर्वाचन आयोग"),
    (r"\bFinance Commission\b", "वित्त आयोग"),
    (r"\bNITI Aayog\b", "नीति आयोग"),
    (r"\bReserve Bank of India\b", "भारतीय रिजर्व बैंक"),
    (r"\bComptroller and Auditor General\b", "नियंत्रक एवं महालेखापरीक्षक"),
    (r"\bAttorney General\b", "महान्यायवादी"),
    (r"\bUnion Public Service Commission\b", "संघ लोक सेवा आयोग"),
    (r"\bPreamble\b", "उद्देशिका"),
    (r"\bRegulating Act\b", "विनियम अधिनियम"),
    (r"\bGovernment of India Act\b", "भारत शासन अधिनियम"),
    (r"\bIndian Councils Act\b", "भारतीय परिषद् अधिनियम"),
    (r"\bCharter Act\b", "चार्टर अधिनियम"),
    (r"\bdyarchy\b", "द्वैध शासन"),
    (r"\bGST\b", "जीएसटी"),
    (r"\bGDP\b", "सकल घरेलू उत्पाद"),
    (r"\bWhich of the statements given above is/are correct\?", "उपर्युक्त कथनों में से कौन-सा/से सही है/हैं?"),
    (r"\bHow many of the above statements are correct\?", "उपर्युक्त कथनों में से कितने सही हैं?"),
    (r"\bSelect the correct answer using the code given below:\b", "नीचे दिए गए कूट का प्रयोग कर सही उत्तर चुनिए:"),
    (r"\bSelect the correct answer:\b", "सही उत्तर चुनिए:"),
    (r"\bConsider the following statements:\b", "निम्नलिखित कथनों पर विचार कीजिए:"),
    (r"\bWith reference to\b", "के संदर्भ में"),
    (r"\bBoth A and R are true and R is the correct explanation of A\b", "A और R दोनों सत्य हैं और R, A की सही व्याख्या है"),
    (r"\bBoth A and R are true but R is not the correct explanation of A\b", "A और R दोनों सत्य हैं, किन्तु R, A की सही व्याख्या नहीं है"),
    (r"\bA is true but R is false\b", "A सत्य है, किन्तु R असत्य है"),
    (r"\bA is false but R is true\b", "A असत्य है, किन्तु R सत्य है"),
    (r"\b1 and 2 only\b", "केवल 1 और 2"),
    (r"\b2 and 3 only\b", "केवल 2 और 3"),
    (r"\b1 and 3 only\b", "केवल 1 और 3"),
    (r"\b1, 2 and 3\b", "1, 2 और 3"),
    (r"\b1 only\b", "केवल 1"),
    (r"\b2 only\b", "केवल 2"),
    (r"\b3 only\b", "केवल 3"),
    (r"\bBoth 1 and 2\b", "1 और 2 दोनों"),
    (r"\bNeither 1 nor 2\b", "न तो 1 और न ही 2"),
    (r"\bOnly one\b", "केवल एक"),
    (r"\bOnly two\b", "केवल दो"),
    (r"\bOnly three\b", "केवल तीन"),
    (r"\bAll three\b", "तीनों"),
    (r"\bAll four\b", "चारों"),
    # Post-MT cleanup of common awkward renderings
    (r"रेगुलेटिंग एक्ट", "विनियम अधिनियम"),
    (r"गवर्नर जनरल", "गवर्नर-जनरल"),
    (r"फंडामेंटल राइट्स", "मूल अधिकार"),
    (r"पार्लियामेंट", "संसद"),
    (r"सुप्रीम कोर्ट", "उच्चतम न्यायालय"),
    (r"हाई कोर्ट", "उच्च न्यायालय"),
]


def apply_glossary(text: str) -> str:
    out = text
    for pattern, repl in GLOSSARY:
        out = re.sub(pattern, repl, out, flags=re.IGNORECASE)
    return out


def translate_text(translator, text: str, cache: dict[str, str]) -> str:
    raw = (text or "").strip()
    if not raw:
        return ""
    # Codes like A-1, B-2 stay as-is
    if re.fullmatch(r"[A-D]\s*[-–]\s*\d+(\s*,\s*[A-D]\s*[-–]\s*\d+)*", raw):
        return raw
    # Pure numbers / very short tokens often fail MT — keep English
    if re.fullmatch(r"[\d\s.,/%+\-–—]+", raw) or len(raw) <= 2:
        return raw
    if raw in cache:
        return cache[raw]
    # Chunk long stems (translator limits ~4500 chars)
    chunks: list[str] = []
    if len(raw) <= 4000:
        parts = [raw]
    else:
        parts = []
        buf = ""
        for para in raw.split("\n"):
            if len(buf) + len(para) + 1 > 3500:
                parts.append(buf)
                buf = para
            else:
                buf = f"{buf}\n{para}" if buf else para
        if buf:
            parts.append(buf)

    translated_parts: list[str] = []
    for part in parts:
        for attempt in range(4):
            try:
                hi = translator.translate(part)
                if not (hi or "").strip():
                    raise ValueError("empty translation")
                translated_parts.append(apply_glossary(hi))
                break
            except Exception as exc:  # noqa: BLE001
                wait = 1.2 * (attempt + 1)
                print(f"  translate retry ({attempt + 1}): {part[:80]!r} -> {exc}", flush=True)
                time.sleep(wait)
        else:
            # Keep English rather than blank if MT fails
            translated_parts.append(part)
        time.sleep(0.05)
    result = "\n".join(translated_parts).strip()
    cache[raw] = result
    return result


def bank_path_for(exam: str) -> Path:
    if exam == "upsc":
        return SCRIPTS / "data" / "exams" / "upsc" / "questions" / "hi_bank.json"
    if exam == "ssc_cgl":
        return SCRIPTS / "data" / "exams" / "ssc_cgl" / "questions" / "hi_bank.json"
    if exam == "gk":
        return SCRIPTS / "data" / "exams" / "gk" / "questions" / "hi_bank.json"
    raise ValueError(exam)


def load_rows(exam: str) -> list[dict]:
    if exam == "upsc":
        from data.exams.upsc.questions import build_all_questions

        # Build without hi enrich recursion — import modules directly
        return build_all_questions(expand_cross_topic=False)
    if exam == "ssc_cgl":
        from data.exams.ssc_cgl.questions import build_all_ssc_questions

        return build_all_ssc_questions()
    if exam == "gk":
        from data.exams.gk.content import build_all_questions as build_gk

        return build_gk(per_topic_target=45)
    raise ValueError(exam)


def generate_for_exam(exam: str, *, limit: int | None = None, skip_explanations: bool = True) -> None:
    from deep_translator import GoogleTranslator

    path = bank_path_for(exam)
    path.parent.mkdir(parents=True, exist_ok=True)
    existing: dict = {}
    if path.is_file():
        existing = json.loads(path.read_text(encoding="utf-8"))

    rows = load_rows(exam)
    # Dedupe by question_text
    unique: dict[str, dict] = {}
    for row in rows:
        key = text_key(row["question_text"])
        if key not in unique:
            unique[key] = row

    items = list(unique.items())
    if limit:
        items = items[:limit]

    translator = GoogleTranslator(source="en", target="hi")
    phrase_cache: dict[str, str] = {}
    done = 0
    skipped = 0

    print(f"[{exam}] unique stems={len(unique)} existing={len(existing)} target={len(items)}")

    for key, row in items:
        if key in existing and (existing[key].get("question_text_hi") or "").strip():
            skipped += 1
            continue

        entry = {
            "question_text_hi": translate_text(translator, row["question_text"], phrase_cache),
            "option_a_hi": translate_text(translator, row["option_a"], phrase_cache),
            "option_b_hi": translate_text(translator, row["option_b"], phrase_cache),
            "option_c_hi": translate_text(translator, row["option_c"], phrase_cache),
            "option_d_hi": translate_text(translator, row["option_d"], phrase_cache),
            "explanation_hi": ""
            if skip_explanations
            else translate_text(translator, row.get("explanation") or "", phrase_cache),
        }
        # Preserve previously generated explanation when skipping
        if skip_explanations and key in existing and (existing[key].get("explanation_hi") or "").strip():
            entry["explanation_hi"] = existing[key]["explanation_hi"]
        existing[key] = entry
        done += 1
        if done % 5 == 0:
            path.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"  saved checkpoint: +{done} (skipped {skipped}, total {len(existing)})", flush=True)

    path.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{exam}] wrote {path} — new={done}, skipped={skipped}, total_keys={len(existing)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exam", choices=["upsc", "ssc_cgl", "gk", "all"], default="all")
    parser.add_argument("--limit", type=int, default=None, help="Translate only first N unique stems (smoke test)")
    parser.add_argument(
        "--with-explanations",
        action="store_true",
        help="Also translate explanation text (slower)",
    )
    args = parser.parse_args()
    exams = ["upsc", "ssc_cgl", "gk"] if args.exam == "all" else [args.exam]
    for exam in exams:
        generate_for_exam(exam, limit=args.limit, skip_explanations=not args.with_explanations)


if __name__ == "__main__":
    main()
