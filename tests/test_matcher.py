from src.matcher import matcher

def test_strong_match():
    r = matcher("python sql docker aws", {"must": ["python", "sql"], "preferred": ["docker"]})
    assert r.score >= 55
    assert "python" in r.matched_must

def test_cap_rule():
    r = matcher("python", {"must": ["python", "sql", "java"], "preferred": []})
    assert r.score <= 59
    assert "sql" in r.missing_must
