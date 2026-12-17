import random
import os
import pandas as pd
import numpy as np

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

SKILLS = [
    "Python", "SQL", "Machine Learning", "Deep Learning", "Pandas",
    "NumPy", "Scikit-learn", "TensorFlow", "PyTorch", "Statistics",
    "Excel", "Power BI", "Tableau", "Data Visualization", "NLP",
    "Computer Vision", "Git", "Docker", "AWS", "Azure",
    "JavaScript", "HTML", "CSS", "React", "Node.js",
    "Java", "C++", "Communication", "Teamwork", "Problem Solving",
    "Data Cleaning", "Feature Engineering", "Model Evaluation",
    "APIs", "Flask", "FastAPI", "MongoDB", "PostgreSQL",
    "Spark", "Airflow"
]

FIRST_NAMES = ["Ali", "Sara", "Ahmed", "Fatima", "Usman", "Ayesha", "Bilal", "Hira", "Hassan", "Zainab"]
LAST_NAMES = ["Khan", "Ahmed", "Ali", "Fatima", "Malik", "Shah", "Iqbal", "Raza", "Hussain", "Aslam"]
EDUCATION = ["BS Computer Science", "BS Information Technology", "BS Data Science", "MS Computer Science", "BBA"]
JOB_TITLES = ["Data Scientist", "ML Engineer", "Data Analyst", "AI Engineer", "Business Analyst", "Python Developer"]

def make_candidates(n=300):
    rows = []
    for i in range(1, n + 1):
        skills = random.sample(SKILLS, random.randint(4, 10))
        years = int(np.clip(np.random.normal(3, 2), 0, 12))
        education = random.choice(EDUCATION)
        name = random.choice(FIRST_NAMES) + " " + random.choice(LAST_NAMES)
        resume = f"{name} is a {education} graduate with {years} years of experience. Skills include {', '.join(skills)}. Worked on data and software projects using {skills[0]} and {skills[1]}."
        rows.append({
            "candidate_id": i,
            "name": name,
            "skills": "|".join(skills),
            "years_exp": years,
            "education": education,
            "resume_text": resume
        })
    return pd.DataFrame(rows)

def make_jobs(n=60):
    rows = []
    for i in range(1, n + 1):
        title = random.choice(JOB_TITLES)
        required = random.sample(SKILLS, random.randint(4, 8))
        min_years = random.randint(0, 5)
        description = f"We are hiring a {title} with {min_years}+ years of experience. Required skills: {', '.join(required)}."
        rows.append({
            "job_id": i,
            "title": title,
            "required_skills": "|".join(required),
            "description": description,
            "min_years": min_years
        })
    return pd.DataFrame(rows)

def make_outcomes(candidates, jobs, n=1200):
    rows = []
    pairs = set()
    while len(rows) < n:
        c = candidates.sample(1, random_state=random.randint(0, 999999)).iloc[0]
        j = jobs.sample(1, random_state=random.randint(0, 999999)).iloc[0]
        pair = (int(c.candidate_id), int(j.job_id))
        if pair in pairs:
            continue
        pairs.add(pair)

        c_skills = set(c.skills.split("|"))
        j_skills = set(j.required_skills.split("|"))
        overlap = len(c_skills & j_skills) / len(j_skills)
        exp_score = 1.0 if c.years_exp >= j.min_years else c.years_exp / max(j.min_years, 1)
        match_score = round(float(0.8 * overlap + 0.2 * exp_score), 4)

        probability = 1 / (1 + np.exp(-(match_score - 0.45) * 8))
        label = int(random.random() < probability)

        rows.append({
            "candidate_id": int(c.candidate_id),
            "job_id": int(j.job_id),
            "match_score": match_score,
            "label": label
        })
    return pd.DataFrame(rows)

def main():
    os.makedirs("data", exist_ok=True)
    candidates = make_candidates()
    jobs = make_jobs()
    outcomes = make_outcomes(candidates, jobs)

    candidates.to_csv("data/candidates.csv", index=False)
    jobs.to_csv("data/jobs.csv", index=False)
    outcomes.to_csv("data/outcomes.csv", index=False)

    print("Candidates:", len(candidates))
    print("Jobs:", len(jobs))
    print("Outcomes:", len(outcomes))
    print("Positive label rate:", round(outcomes.label.mean(), 3))
    print("Average match score:", round(outcomes.match_score.mean(), 3))
    print("Saved files in data/ folder")

if __name__ == "__main__":
    main()
