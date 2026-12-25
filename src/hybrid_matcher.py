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
    text = re.sub(r'[^a-z0-9 +#.]', ' ', text)
    return text.split()

def find_skills(text, skill_list):
    words = set(clean_text(text))
    found = []
    for s in skill_list:
        if s.lower() in words:
            found.append(s)
    return found

def extract_skills(text, skill_list=None):
    if skill_list:
        return find_skills(text, skill_list)
    return list(dict.fromkeys(clean_text(text)))

def get_evidence_tier(text, skill):
    low = text.lower()
    if "years" in low or "built" in low or "developed" in low:
        return 2
    if "project" in low or "internship" in low or "certificate" in low:
        return 1
    return 0

def text_similarity(resume_text, jd_text):
    r = set(clean_text(resume_text))
    j = set(clean_text(jd_text))
    if not j:
        return 0.0
    return len(r & j) / len(j)

def match_resume(resume_text, jd_text, mandatory, preferred, years_exp, required_years):
    mand_found = find_skills(resume_text, mandatory)
    pref_found = find_skills(resume_text, preferred)
    mand_score = len(mand_found) / len(mandatory) if mandatory else 0
    pref_score = len(pref_found) / len(preferred) if preferred else 0
    text_score = text_similarity(resume_text, jd_text)
    exp_score = min(years_exp / required_years, 1.0) if required_years else 0
    score = (mand_score * 55) + (pref_score * 20) + (text_score * 15) + (exp_score * 10)
    if mand_score < 0.50:
        score = min(score, 55.0)
    evidence = []
    for s in mand_found:
        tier = get_evidence_tier(resume_text, s)
        if tier >= 1:
            evidence.append((s, tier))
    if score >= 80 and len(evidence) >= 2:
        verdict = "Strong Match"
    elif score >= 60:
        verdict = "Good Match"
    elif score >= 40:
        verdict = "Weak Match"
    else:
        verdict = "No Match"
    breakdown = {"mandatory": round(mand_score * 100, 1), "preferred": round(pref_score * 100, 1), "text": round(text_score * 100, 1), "experience": round(exp_score * 100, 1)}
    return MatchResult(score=round(score, 1), breakdown=breakdown, evidence=evidence, verdict=verdict)
