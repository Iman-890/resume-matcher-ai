 from src.hybrid_matcher import match_resume

JOB = {"title": "ML Engineer", "required_skills": ["python", "sql"], "preferred_skills": ["docker"]}

def test_api_returns_score():
    r = match_resume("python sql docker", JOB)
    assert "score" in r

def test_api_returns_matched():
    r = match_resume("python sql", JOB)
    assert "python" in r["matched_required"]

def test_api_returns_missing():
    r = match_resume("python", JOB)
    assert "sql" in r["missing_required"]

def test_api_empty_resume():
    r = match_resume("", JOB)
    assert r["score"] < 40
