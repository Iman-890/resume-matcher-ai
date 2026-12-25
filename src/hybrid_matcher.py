import re
from dataclasses import dataclass


@dataclass
class MatchResult:
    score: float
    breakdown: dict
    evidence: list
    verdict: str


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#. ]", " ", text)
    return text


def extract_skills(text, skill_list=None):
    text = clean_text(text)

    if skill_list is None:
        skill_list = [
            "python", "java", "javascript", "sql", "html",
            "css", "react", "django", "flask",
            "machine learning", "git", "docker"
        ]

    found = []

    for skill in skill_list:
        if skill.lower() in text:
            found.append(skill)

    return found


def text_similarity(resume_text, jd_text):
    resume_words = set(clean_text(resume_text).split())
    jd_words = set(clean_text(jd_text).split())

    if not jd_words:
        return 0.0

    return len(resume_words & jd_words) / len(jd_words)


def match_resume(resume_text, jd_text, mandatory=None, preferred=None,
                 years_exp=0, required_years=0):

    mandatory = mandatory or []
    preferred = preferred or []

    mand_found = extract_skills(resume_text, mandatory)
    pref_found = extract_skills(resume_text, preferred)

    mand_score = len(mand_found) / len(mandatory) if mandatory else 0
    pref_score = len(pref_found) / len(preferred) if preferred else 0
    text_score = text_similarity(resume_text, jd_text)
    exp_score = min(years_exp / required_years, 1.0) if required_years else 0

    score = (
        (mand_score * 55) +
        (pref_score * 20) +
        (text_score * 15) +
        (exp_score * 10)
    )

    if mand_score < 0.50:
        score = min(score, 55.0)

    if score >= 80:
        verdict = "Strong Match"
    elif score >= 60:
        verdict = "Good Match"
    elif score >= 40:
        verdict = "Weak Match"
    else:
        verdict = "No Match"

    breakdown = {
        "mandatory": round(mand_score * 100, 1),
        "preferred": round(pref_score * 100, 1),
        "text_similarity": round(text_score * 100, 1),
        "experience": round(exp_score * 100, 1),
    }

    evidence = mand_found + pref_found

    return MatchResult(
        score=round(score, 1),
        breakdown=breakdown,
        evidence=evidence,
        verdict=verdict
    )


def rank_candidates(candidates, jd_text, mandatory=None, preferred=None,
                    required_years=0):

    results = []

    for candidate in candidates:
        result = match_resume(
            resume_text=candidate.get("resume_text", ""),
            jd_text=jd_text,
            mandatory=mandatory,
            preferred=preferred,
            years_exp=candidate.get("years_exp", 0),
            required_years=required_years
        )

        results.append({
            "name": candidate.get("name", "Unknown"),
            "score": result.score,
            "verdict": result.verdict,
            "evidence": result.evidence
        })

    return sorted(results, key=lambda item: item["score"], reverse=True)
