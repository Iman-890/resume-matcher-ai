from src.matcher import (
    clean_text,
    find_skills,
    get_evidence_tier,
    text_similarity,
    match_resume,
)


def test_clean_text():
    assert clean_text("Hello, World! PYTHON") == ["hello", "world", "python"]


def test_find_skills():
    skills = find_skills("I know Python and SQL", ["Python", "SQL", "Java"])
    assert "Python" in skills
    assert "SQL" in skills
    assert "Java" not in skills


def test_get_evidence_tier():
    assert get_evidence_tier("I have 5 years experience", "python") == 2
    assert get_evidence_tier("Did a project in internship", "python") == 1
    assert get_evidence_tier("I know python", "python") == 0


def test_text_similarity():
    assert text_similarity("python sql", "python sql") == 1.0
    assert text_similarity("python sql", "") == 0.0


def test_match_resume_strong():
    resume = "Python developer with 5 years experience. Built apps using Python and SQL with git."
    jd = "Python developer with 5 years experience. Built apps using Python and SQL with git."
    result = match_resume(resume, jd, ["Python", "SQL"], ["git"], 5, 3)
    assert result.score >= 80
    assert result.verdict == "Strong Match"


def test_match_resume_no_match():
    result = match_resume(
        "I like cooking and reading books",
        "python sql developer needed",
        ["python", "sql"],
        [],
        0,
        2,
    )
    assert result.verdict == "No Match"
    assert result.score <= 55.0
