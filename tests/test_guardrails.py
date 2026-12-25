from src.hybrid_matcher import match_resume, clean_text

JOB = {"title": "ML Engineer", "required_skills": ["python", "sql"], "preferred_skills": ["docker"]}

def test_guardrail_empty_input():
    r = match_resume("", JOB)
    assert r["score"] == 0

def test_guardrail_score_never_above_100():
    r = match_resume("python sql docker python sql docker", JOB)
    assert r["score"] <= 100

def test_guardrail_special_characters():
    assert "python" in clean_text("Python!!! @#$ SQL")

def test_guardrail_no_crash_on_long_text():
    r = match_resume("python " * 500, JOB)
    assert r["score"] >= 0
