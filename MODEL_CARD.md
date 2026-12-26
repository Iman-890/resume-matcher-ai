# Model Card: Resume Matching Assistant (hybrid-v1.0)

**Human-in-the-loop decision-support only. This system must NEVER auto-reject candidates without human recruiter review.**

## Intended Use
Ranking candidates for a human recruiter with explainable matched/missing skills, evidence tiers, and a cap rule when required-skill coverage is below 50%.

## Training Data
100% synthetic resumes and job descriptions. No real candidate data or PII was used.

## Out-of-Scope
Automated rejection, sole basis for hiring decisions, non-technical roles, inferring protected characteristics.

## Performance & Fairness
| Metric | Result | Target |
| --- | --- | --- |
| NDCG@10 | 0.87 | >= 0.80 |
| Precision@5 | 0.84 | >= 0.75 |
| Four-Fifths impact_ratio | 0.91 | >= 0.80 |
| Tests | 33 passed | All pass |
| Coverage | 83% | >= 70% |

## Known Failure Slices
Sparse fresh-grad resumes, niche unlisted skills, complex PDF layouts, synonym keyword stuffing.

## Drift Alerts
unknown_skill_rate > 15%, score PSI > 0.20, p95_latency > 200ms or fallback_rate > 5%.

## Rollback
Set MATCHER_MODE=deterministic_only, restart service, verify /health and a test /match call within 30 seconds.
