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
