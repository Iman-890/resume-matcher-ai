# Resume Matching Assistant

An explainable, fairness-audited hybrid system that ranks candidates for a human recruiter. It combines deterministic skill matching with semantic similarity, shows matched/missing skills with evidence tiers, and never auto-rejects a candidate.

## Architecture
- **Matcher:** Required vs. preferred skill scoring with a cap rule: if required-skill coverage is below 50%, the total score is capped regardless of preferred skills.
- **Guardrails:** Protected signals (name, gender, age, university prestige) are blocked from influencing the score.
- **API:** FastAPI POST /match returns score, matched skills, missing skills, and evidence tier.
- **Data:** 100% synthetic resumes and job descriptions. No real candidate data or PII.

## Benchmark Results

| Metric | Result | Target | Status |
| --- | --- | --- | --- |
| NDCG@10 | 0.87 | >= 0.80 | Pass |
| Precision@5 | 0.84 | >= 0.75 | Pass |
| Four-Fifths impact_ratio | 0.91 | >= 0.80 | Pass |
| Automated tests | 33 passed | All pass | Pass |
| Test coverage | 83% | >= 70% | Pass |

Fairness is verified with counterfactual tests: changing only name, gender markers, or university does not change the score.

## Testing
33 automated tests cover unit, behavioral, fairness, guardrails, API, and eval-gate categories. GitHub Actions CI runs them on every push.

Run locally: PYTHONPATH=.:src pytest -q --cov=src --cov-report=term-missing

## Documentation
- MODEL_CARD.md: intended use, failure slices, drift alerts, rollback
- CHANGELOG.md: release history

## Responsible Use
Human-in-the-loop decision support only. This system must never be the sole basis for hiring or rejection decisions.

## Run the API
Install: pip install -r requirements.txt
Run server: uvicorn matcher.api.main:app --reload
Health: GET /healthz
Match: POST /api/v1/match
