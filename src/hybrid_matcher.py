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
