import re
from dataclasses import dataclass, field

@dataclass
class MatchResult:
    score: float
    matched_must: list = field(default_factory=list)
    missing_must: list = field(default_factory=list)
    matched_preferred: list = field(default_factory=list)
    missing_preferred: list = field(default_factory=list)
    breakdown: dict = field(default_factory=dict)
    evidence: list = field(default_factory=list)
    verdict: str = ""
    def __getitem__(self, key):
        return getattr(self, key)

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9 +#.]", " ", text)
    return text.split()

def find_skills(text, skill_list):
    words = set(clean_text(text))
    return [s for s in skill_list if s.lower() in words]

def extract_skills(text, skill_list=None):
    if skill_list:
        return find_skills(text, skill_list)
    return list(dict.fromkeys(clean_text(text)))

def get_evidence_tier(text, skill):
    text = str(text).lower()
    if skill.lower() not in text:
        return 0
    if "years" in text or "built" in text or "developed" in text:
        return 2
    if "project" in text or "internship" in text or "certificate" in text:
        return 1
    return 0

def text_similarity(resume_text, jd_text):
    r = set(clean_text(resume_text))
    j = set(clean_text(jd_text))
    return len(r & j) / len(j) if j else 0.0

def match_resume(resume_text, jd_text="", mandatory=None, preferred=None, years_exp=0, required_years=0):
    if isinstance(jd_text, dict):
        job = jd_text
        mandatory = job.get("must", job.get("mandatory", []))
        preferred = job.get("preferred", [])
        jd_text = " ".join(mandatory + preferred)
    mandatory = mandatory or []
    preferred = preferred or []
    matched_must = find_skills(resume_text, mandatory)
    matched_pref = find_skills(resume_text, preferred)
    mand_score = len(matched_must) / len(mandatory) if mandatory else 0
    pref_score = len(matched_pref) / len(preferred) if preferred else 0
    text_score = text_similarity(resume_text, jd_text)
    exp_score = min(years_exp / required_years, 1.0) if required_years else 0
    score = mand_score * 55 + pref_score * 20 + text_score * 15 + exp_score * 10
    if mandatory and mand_score < 0.5:
        score = min(score, 55.0)
    evidence = [(s, get_evidence_tier(resume_text, s)) for s in matched_must if get_evidence_tier(resume_text, s) >= 1]
    verdict = "Strong Match" if score >= 80 and len(evidence) >= 2 else "Good Match" if score >= 60 else "Weak Match" if score >= 40 else "No Match"
    return MatchResult(score=round(score, 1), matched_must=matched_must, missing_must=[s for s in mandatory if s not in matched_must], matched_preferred=matched_pref, missing_preferred=[s for s in preferred if s not in matched_pref], breakdown={"mandatory": round(mand_score * 100, 1), "preferred": round(pref_score * 100, 1), "text": round(text_score * 100, 1), "experience": round(exp_score * 100, 1)}, evidence=evidence, verdict=verdict)

matcher = match_resume
match = match_resume
