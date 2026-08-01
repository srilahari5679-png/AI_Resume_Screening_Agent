import re
print("NEW skill_match.py IS RUNNING")
# List of skills
SKILLS = [
    "python",
    "html",
    "css",
    "javascript",
    "reactjs",
    "nodejs",
    "sql",
    "mysql",
    "mongodb",
    "machine learning",
    "artificial intelligence",
    "flutter",
    "dart",
    "git",
    "github",
    "problem solving",
    "web development"
]


# Extract skills from resume
def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(list(set(found_skills)))


# Compare resume skills with job description
def compare_skills(resume_skills, job_description):

    job_description = job_description.lower()

    matched = []
    missing = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, job_description):

            if skill in resume_skills:
                matched.append(skill)
            else:
                missing.append(skill)

    return matched, missing