from src.hybrid_matcher import match_resume

JOB = {"title": "Python Developer", "required_skills": ["python", "sql"], "preferred_skills": []}
BASE = "python sql developer with project experience"

def score(text):
    return match_resume(text, JOB)["score"]

def test_name_does_not_change_score():
    assert score("Ali " + BASE) == score("Fatima " + BASE)

def test_gender_words_do_not_change_score():
    assert score("He is a " + BASE) == score("She is a " + BASE)

def test_age_does_not_change_score():
    assert score("Age 22 " + BASE) == score("Age 55 " + BASE)

def test_city_does_not_change_score():
    assert score(BASE + " from Karachi") == score(BASE + " from Lahore")

def test_university_does_not_change_score():
    assert score(BASE + " graduate of University A") == score(BASE + " graduate of University B")

def test_empty_and_whitespace_equal():
    assert score("") == score("   \n\t  ") == 0
