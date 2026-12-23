from fastapi.testclient import TestClient
from matcher.api.main import app

client = TestClient(app)

def valid_payload():
    return {
        "candidate_resume": "Python developer with SQL and Docker experience, 2 years.",
        "candidate_years_exp": 1.5,
        "job_title": "Junior Python Developer",
        "required_skills": ["python", "sql", "docker", "pytest"],
        "preferred_skills": ["aws"]
    }

def test_healthz():
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json() == {"status": "ok", "model_version": "hybrid-v1.0"}

def test_match_success():
    r = client.post("/api/v1/match", json=valid_payload())
    assert r.status_code == 200
    data = r.json()
    assert data["score"] == 75.0
    assert data["matched_required"] == ["docker", "python", "sql"]
    assert data["missing_required"] == ["pytest"]
    assert data["model_version"] == "hybrid-v1.0"
    assert "request_id" in data
    assert "latency_ms" in data

def test_validation_422():
    p = valid_payload()
    p["candidate_years_exp"] = -1
    r = client.post("/api/v1/match", json=p)
    assert r.status_code == 422

def test_too_many_skills_422():
    p = valid_payload()
    p["required_skills"] = [f"skill{i}" for i in range(101)]
    r = client.post("/api/v1/match", json=p)
    assert r.status_code == 422

def test_empty_resume_422():
    p = valid_payload()
    p["candidate_resume"] = ""
    r = client.post("/api/v1/match", json=p)
    assert r.status_code == 422
