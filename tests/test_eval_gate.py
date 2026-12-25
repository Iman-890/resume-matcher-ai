from src.hybrid_matcher import match_resume

JOB = {"title": "ML Engineer", "required_skills": ["python", "sql"], "preferred_skills": ["docker"]}

def test_eval_perfect_above_80():
    r = match_resume("python sql docker built projects 3 years", JOB)
    assert r["score"] >= 80
    

def test_eval_no_skills_below_40():
    r = match_resume("cooking painting singing", JOB)
    assert r["score"] < 40

def test_eval_half_required_capped():
    r = match_resume("python docker", JOB)
    assert r["score"] <= 65

def test_eval_ranking_order():
    strong = match_resume("python sql docker", JOB)["score"]
    weak = match_resume("python", JOB)["score"]
    assert strong > weak

def test_eval_score_in_range():
    r = match_resume("python sql", JOB)
    assert 0 <= r["score"] <= 100
