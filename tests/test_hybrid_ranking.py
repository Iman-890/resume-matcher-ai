from src.hybrid_matcher import match_resume, extract_skills

JOB = {"title": "Python Developer", "required_skills": ["python", "sql", "docker"], "preferred_skills": ["aws"]}

def test_score_in_bounds():
    r = match_resume("python sql docker aws", JOB)
    assert 0 <= r["score"] <= 100

def test_perfect_match_high_score():
    r = match_resume("python sql docker aws", JOB)
    assert r["score"] >= 90
    assert r["missing_required"] == []

def test_no_match_low_score():
    r = match_resume("cooking painting singing", JOB)
    assert r["score"] < 20

def test_adding_skill_never_lowers_score():
    a = match_resume("python", JOB)["score"]
    b = match_resume("python sql", JOB)["score"]
    c = match_resume("python sql docker", JOB)["score"]
    assert a <= b <= c

def test_case_insensitive():
    a = match_resume("PYTHON SQL DOCKER", JOB)["score"]
    b = match_resume("python sql docker", JOB)["score"]
    assert a == b

def test_empty_resume():
    r = match_resume("", JOB)
    assert r["score"] == 0
    assert set(r["missing_required"]) == {"python", "sql", "docker"}

def test_matched_and_missing_partition():
    r = match_resume("python docker", JOB)
    assert set(r["matched_required"]) | set(r["missing_required"]) == {"python", "sql", "docker"}
    assert not set(r["matched_required"]) & set(r["missing_required"])

def test_extract_skills_deduplicates():
    skills = extract_skills("python python PYTHON sql")
    assert list(skills).count("python") == 1
