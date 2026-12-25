import re
from dataclasses import dataclass
from typing import List


@dataclass
class MatchResult:
    score: float
    verdict: str
    matched_skills: List[str]
    missing_skills: List[str]
    similarity: float


def clean_text(text: str) -> List[str]:
    """Convert text into clean lowercase words."""
    if not text:
        return []

    return re.findall(r"[a-z0-9+#.]+", text.lower())


def find_skills(text: str, skills: List[str]) -> List[str]:
    """Return skills from the given list that appear in text."""
    text_lower = text.lower()
    found = []

    for skill in skills:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"
        if re.search(pattern, text_lower):
            found.append(skill)

    return found


def get_evidence_tier(text: str, skill: str = "") -> int:
    """
    Tier 2 = strong experience evidence
    Tier 1 = project/internship evidence
    Tier 0 = only basic mention
    """
    text_lower = text.lower()

    strong_words = [
        "years experience", "year experience", "years of experience",
        "worked as", "professional experience", "5 years", "4 years",
        "3 years", "2 years", "1 year"
    ]

    project_words = [
        "project", "internship", "intern", "built", "developed",
        "created", "implemented"
    ]

    if any(word in text_lower for word in strong_words):
        return 2

    if any(word in text_lower for word in project_words):
        return 1

    return 0


def text_similarity(text1: str, text2: str) -> float:
    """Calculate Jaccard similarity between two texts."""
    words1 = set(clean_text(text1))
    words2 = set(clean_text(text2))

    if not words1 or not words2:
        return 0.0

    return len(words1 & words2) / len(words1 | words2)


def match_resume(
    resume: str,
    job_description: str,
    required_skills: List[str],
    preferred_skills: List[str],
    candidate_years: int,
    required_years: int,
) -> MatchResult:
    """Calculate resume match score and verdict."""

    matched_required = find_skills(resume, required_skills)
    matched_preferred = find_skills(resume, preferred_skills)

    missing_skills = [
        skill for skill in required_skills
        if skill not in matched_required
    ]

    similarity = text_similarity(resume, job_description)

    # Required skills: maximum 50 marks
    if required_skills:
        required_score = (len(matched_required) / len(required_skills)) * 50
    else:
        required_score = 50

    # Preferred skills: maximum 15 marks
    if preferred_skills:
        preferred_score = (len(matched_preferred) / len(preferred_skills)) * 15
    else:
        preferred_score = 15

    # Experience: maximum 20 marks
    if required_years <= 0:
        experience_score = 20
    else:
        experience_score = min(candidate_years / required_years, 1) * 20

    # Text similarity: maximum 15 marks
    similarity_score = similarity * 15

    score = round(
        required_score + preferred_score + experience_score + similarity_score,
        2
    )

    if score >= 80:
        verdict = "Strong Match"
    elif score >= 55:
        verdict = "Potential Match"
    else:
        verdict = "No Match"

    return MatchResult(
        score=score,
        verdict=verdict,
        matched_skills=matched_required + matched_preferred,
        missing_skills=missing_skills,
        similarity=round(similarity, 2),
    )
