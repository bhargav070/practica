"""Deterministic eligibility. Incomplete profiles do not hide a notice."""

from __future__ import annotations

from datetime import date

from app.shared.models import EligibilityProfile, RecruitmentPost


def _age(dob: date, cutoff: date) -> int:
    years = cutoff.year - dob.year
    if (cutoff.month, cutoff.day) < (dob.month, dob.day):
        years -= 1
    return years


def _condition(name: str, state: str, detail: str) -> dict:
    return {"condition": name, "state": state, "detail": detail}


def assess_post(profile: EligibilityProfile | None, post: RecruitmentPost) -> dict:
    checks: list[dict] = []
    if post.max_age is not None or post.min_age is not None:
        if post.age_relaxation_note:
            checks.append(_condition("age", "unknown", "The notice mentions age relaxation. It was not applied automatically."))
        elif post.age_cutoff is None or profile is None or profile.date_of_birth is None:
            checks.append(_condition("age", "unknown", "Date of birth or the official cutoff date is missing."))
        else:
            age = _age(profile.date_of_birth, post.age_cutoff)
            if post.min_age is not None and age < post.min_age:
                checks.append(_condition("age", "fail", f"Age {age} is below the stated minimum {post.min_age} on {post.age_cutoff}."))
            elif post.max_age is not None and age > post.max_age:
                checks.append(_condition("age", "fail", f"Age {age} is above the stated maximum {post.max_age} on {post.age_cutoff}."))
            else:
                checks.append(_condition("age", "pass", f"Age {age} on {post.age_cutoff} is inside the stated range."))
    if post.degree:
        if profile is None or not (profile.degree or "").strip():
            checks.append(_condition("degree", "unknown", "Degree is not on the profile."))
        elif post.degree.lower() in profile.degree.lower() or profile.degree.lower() in post.degree.lower():
            checks.append(_condition("degree", "pass", f"Profile degree matches {post.degree}."))
        else:
            checks.append(_condition("degree", "fail", f"Profile degree does not match the stated {post.degree}."))
    if post.min_marks is not None:
        scale = (post.marks_scale or "").lower()
        if scale and scale != "percentage":
            checks.append(_condition("marks", "unknown", "The notice does not use a percentage scale. No conversion was applied."))
        elif profile is None or profile.percentage is None or (profile.grading_scale or "").lower() not in {"", "percentage"}:
            if profile is not None and profile.cgpa is not None:
                checks.append(_condition("marks", "unknown", "CGPA was not converted to a percentage."))
            else:
                checks.append(_condition("marks", "unknown", "Percentage is not on the profile."))
        elif profile.percentage + 1e-9 < float(post.min_marks):
            checks.append(_condition("marks", "fail", f"Percentage {profile.percentage} is below {post.min_marks}."))
        else:
            checks.append(_condition("marks", "pass", f"Percentage {profile.percentage} meets {post.min_marks}."))
    exam = (post.required_exam or "").upper()
    if exam == "GATE":
        if profile is None or profile.gate_score is None:
            checks.append(_condition("gate", "unknown", "GATE score is not on the profile."))
        elif post.min_exam_score is not None and profile.gate_score < post.min_exam_score:
            checks.append(_condition("gate", "fail", f"GATE score {profile.gate_score} is below {post.min_exam_score}."))
        else:
            checks.append(_condition("gate", "pass", f"GATE score {profile.gate_score} meets the stated score."))
    if exam == "CTET":
        if profile is None or profile.ctet_qualified is None:
            checks.append(_condition("ctet", "unknown", "CTET qualification is not on the profile."))
        elif not profile.ctet_qualified:
            checks.append(_condition("ctet", "fail", "Profile says CTET is not qualified."))
        else:
            checks.append(_condition("ctet", "pass", "Profile says CTET is qualified."))
    if not checks:
        outcome = "potentially_eligible"
        checks.append(_condition("notice", "unknown", "This post does not state conditions that can be checked."))
    elif any(item["state"] == "fail" for item in checks):
        outcome = "likely_ineligible"
    elif any(item["state"] == "unknown" for item in checks):
        outcome = "potentially_eligible"
    else:
        outcome = "likely_eligible"
    return {"post_id": str(post.id), "title": post.title, "outcome": outcome, "conditions": checks}


def assess_notice(profile: EligibilityProfile | None, posts: list[RecruitmentPost]) -> dict:
    if not posts:
        return {
            "outcome": "potentially_eligible",
            "posts": [],
            "conditions": [_condition("notice", "unknown", "Qualifications, age, and deadline were not extracted. The official notice is authoritative.")],
        }
    results = [assess_post(profile, post) for post in posts]
    outcomes = {item["outcome"] for item in results}
    if outcomes == {"likely_ineligible"}:
        summary = "likely_ineligible"
    elif "likely_eligible" in outcomes and "unknown" not in {c["state"] for item in results for c in item["conditions"]}:
        summary = "likely_eligible" if "likely_ineligible" not in outcomes else "potentially_eligible"
    else:
        summary = "potentially_eligible"
    return {"outcome": summary, "posts": results}
