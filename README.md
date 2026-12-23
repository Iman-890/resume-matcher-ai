# -resume-matcher-ai
AI-powered resume matcher that ranks candidates for jobs and identifies skill gaps using Python and Machine Learning.
## API

Run: pip install -r requirements.txt
Run server: uvicorn matcher.api.main:app --reload
Health: GET /healthz
Match: POST /api/v1/match
Validation: years >= 0, max 100 skills, resume max 50KB else 422
Test: pytest -q
