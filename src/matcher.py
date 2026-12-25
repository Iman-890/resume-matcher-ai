import re


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9 #+.]", " ", text)
    return text.split()


def find_skills(text, skill_list):
    words = set(clean_text(text))
    return [skill for skill in skill_list if skill.lower() in words]


def get_evidence_tier(text, skill):
    text = text.lower()
    skill = skill.lower()

    if skill not in text:
        return 0
    if "years" in text or "built" in text or "developed" in text:
        return 2
    if "project" in text or "internship" in text:
        return 1
    return 0


def text_similarity(resume_text, jd_text):
    resume_words = set(clean_text(resume_text))
    jd_words = set(clean_text(jd_text))

    if not jd_words:
        return 0.0

    return len(resume_words & jd_words) / len(jd_words)
