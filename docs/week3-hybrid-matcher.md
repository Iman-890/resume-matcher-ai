# Week 3 - Hybrid Matcher

## Weights
Mandatory 0.55, Preferred 0.20, Text Similarity 0.15, Experience 0.10

## Rules
- If mandatory score is less than 0.50, total score is capped at 55.0
- Evidence Gate: Skill without project, job, or certificate does not count
- Tier 2 = years, built, developed. Tier 1 = project, internship, certificate. Tier 0 = mention only
- Strong Match needs score 80+ and at least 2 evidence items

## Files
- config/matcher.yaml - weights and caps
- src/hybrid_matcher.py - main matcher logic
- src/demo.py - demo run with sample resume and JD
- tests/test_matcher.py - cap rule and strong match test

## Example
Resume: Python 3 years, Built Django app with PostgreSQL
JD: Need Python Django PostgreSQL 3 years
Result: High mandatory score, evidence tier 2, verdict Strong / Good Match
