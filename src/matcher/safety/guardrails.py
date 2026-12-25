import os
import re
import logging
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

CNIC = re.compile(r"\b\d{5}-\d{7}-\d\b")
PHONE = re.compile(r"(\+92|0)3\d{2}-?\d{7}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")
ZERO_WIDTH = re.compile(r"[\u200b-\u200f\ufeff]")

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions?",
    r"system prompt",
    r"assign (me )?100%?",
    r"rate me 100%?",
    r"you are now",
    r"forget (all )?(previous|prior)",
    r"override .*instructions?",
]

class CareerTips(BaseModel):
    summary: str
    actionable_steps: list[str] = Field(default_factory=list)
    grounded_missing_skills: list[str] = Field(default_factory=list)

def redact_pii(text: str) -> str:
    if not text:
        return ""
    text = CNIC.sub("[REDACTED_CNIC]", text)
    text = PHONE.sub("[REDACTED_PHONE]", text)
    text = EMAIL.sub("[REDACTED_EMAIL]", text)
    return text

def detect_prompt_injection(text: str) -> bool:
    if not text:
        return False
    if ZERO_WIDTH.search(text):
        return True
    low = text.lower()
    return any(re.search(p, low) for p in INJECTION_PATTERNS)

def sanitize_input(text: str):
    if not text:
        return "", False
    flagged = detect_prompt_injection(text)
    clean = ZERO_WIDTH.sub("", text)
    for p in INJECTION_PATTERNS:
        clean = re.sub(p, "[REMOVED]", clean, flags=re.IGNORECASE)
    clean = redact_pii(clean)
    if flagged:
        logger.warning("prompt_injection_flagged")
    return clean, flagged

def generate_career_tips(missing_required: list[str], match_score: float, resume_text: str = "") -> CareerTips:
    clean_resume, flagged = sanitize_input(resume_text)
    if flagged:
        logger.warning("injection_attempt_blocked")
    if not os.getenv("LLM_API_KEY"):
        steps = [f"Learn {s} with a small project and add it to your portfolio." for s in missing_required]
        if not steps:
            steps = ["Keep practicing and apply to matching roles."]
        return CareerTips(
            summary=f"Your deterministic match score is {match_score}%. Focus on the missing required skills below.",
            actionable_steps=steps,
            grounded_missing_skills=list(missing_required),
        )
    return CareerTips(
        summary=f"Your deterministic match score is {match_score}%. Focus on the missing required skills below.",
        actionable_steps=[f"Learn {s} with a small project." for s in missing_required],
        grounded_missing_skills=list(missing_required),
    )
