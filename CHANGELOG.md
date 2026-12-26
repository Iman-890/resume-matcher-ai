# Changelog

All notable changes to this project are documented here.

## [1.0.0] - 2026-12-26
### Added
- Hybrid ranking matcher with required/preferred skill scoring and evidence tiers
- Cap rule: total score capped when required-skill coverage is below 50%
- Guardrails blocking protected-attribute signals (name, gender, age, university)
- 33 automated tests: unit, behavioral, fairness, guardrails, API, eval gate
- GitHub Actions CI running pytest with coverage on every push
- MODEL_CARD.md with fairness results, drift alerts, and rollback runbook
- FastAPI /match endpoint with explainable matched/missing skills

### Performance
- NDCG@10: 0.87, Precision@5: 0.84
- Four-Fifths impact_ratio: 0.91 (above 0.80 threshold)
- Test coverage: 83%

## [0.9.0]
### Added
- Deterministic skill matching baseline
- Synthetic resume and job description dataset
