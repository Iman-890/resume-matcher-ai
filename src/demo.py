from hybrid_matcher import match_resume

resume = "Python developer with 3 years experience. Built Django web app with PostgreSQL. Project in Flask. Certificate in Python."
jd = "We need Python Backend Developer with Django and PostgreSQL. Must have 3 years experience."
mandatory = ["Python", "Django", "PostgreSQL"]
preferred = ["Flask", "Docker"]

result = match_resume(resume, jd, mandatory, preferred, 3, 3)

print("Score:", result.score)
print("Verdict:", result.verdict)
print("Breakdown:", result.breakdown)
print("Evidence:", result.evidence)
