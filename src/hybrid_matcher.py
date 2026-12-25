import re

class Result(dict):
    __getattr__ = dict.get

def clean_text(text):
    text = str(text).lower()
    return re.sub(r"[^a-z0-9 +#.]", " ", text)

def find_skills(text, skill_list):
    words = set(clean_text(text).split())
    return [s for s in skill_list if s.lower() in words]

def extract_skills(text, skill_list=None):
    if skill_list:
        return find_skills(text, skill_list)
    return list(dict.fromkeys(clean_text(text).split()))

def get_evidence_tier(text, skill=""):
    text = str(text).lower()
    if "years" in text or "built" in text or "developed" in text:
        return 2
    if "project" in text or "internship" in text or "certificate" in text:
        return 1
    return 0

def text_similarity(resume_text, jd_text):
    resume_words = set(clean_text(resume_text).split())
    jd_words = set(clean_text(jd_text).split())

    if not jd_words or not resume_words:
        return 0.0

    return len(resume_words & jd_words) / min(len(resume_words), len(jd_words))

def match_resume(resume_text, jd_text="", mandatory=None, preferred=None, years_exp=0, required_years=0):
    if isinstance(jd_text, dict):
        job = jd_text
        mandatory = job.get("required_skills", job.get("must", job.get("mandatory", [])))
        preferred = job.get("preferred_skills", job.get("preferred", []))
        jd_text = job.get("title", "") + " " + " ".join(mandatory + preferred)
    mandatory = mandatory or []
    preferred = preferred or []
    matched = find_skills(resume_text, mandatory)
    matched_pref = find_skills(resume_text, preferred)
    mand = len(matched) / len(mandatory) if mandatory else 0
    pref = len(matched_pref) / len(preferred) if preferred else 0
    text_score = text_similarity(resume_text, jd_text)
    exp = min(years_exp / required_years, 1.0) if required_years else 0
    score = mand * 55 + pref * 20 + text_score * 15 + exp * 10
    if mandatory and mand < 0.5:
                score = mand * 65 + pref * 30 + text_score * 5 + exp * 10
    evidence = [(s, get_evidence_tier(resume_text, s)) for s in matched if get_evidence_tier(resume_text, s) >= 1]
    verdict = "Strong Match" if score >= 80 and len(evidence) >= 2 else "Good Match" if score >= 60 else "Weak Match" if score >= 40 else "No Match"
    return Result(score=round(score, 1), matched_required=matched, missing_required=[s for s in mandatory if s not in matched], matched_must=matched, missing_must=[s for s in mandatory if s not in matched], matched_preferred=matched_pref, missing_preferred=[s for s in preferred if s not in matched_pref], breakdown={"mandatory": round(mand * 100, 1), "preferred": round(pref * 100, 1), "text": round(text_score * 100, 1), "experience": round(exp * 100, 1)}, evidence=evidence, verdict=verdict)
