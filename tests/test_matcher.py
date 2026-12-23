from src.hybrid_matcher import match_resume

def test_strong_match():
    resume = "Python developer 3 years. Built Django app with PostgreSQL. Project in Flask."
    jd = "Need Python Django PostgreSQL developer 3 years"
    r = match_resume(resume, jd, ["Python", "Django", "PostgreSQL"], ["Flask"], 3, 3)
    assert r.score >= 60
    print("Strong test passed, score:", r.score)

def test_cap_rule():
    resume = "Knows HTML CSS only"
    jd = "Need Python Django PostgreSQL developer"
    r = match_resume(resume, jd, ["Python", "Django", "PostgreSQL"], ["Flask"], 0, 3)
    assert r.score <= 55.0
    print("Cap test passed, score:", r.score)

test_strong_match()
test_cap_rule()
