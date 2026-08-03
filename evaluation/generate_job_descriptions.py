from pathlib import Path
from collections import Counter
import sys

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"

sys.path.append(str(BACKEND))

from parser import parse_resume
from extractor import extract_candidate

DATASET = ROOT / "dataset_preparation" / "dataset"
jobs = []

for category in sorted(DATASET.iterdir()):

    if not category.is_dir():
        continue

    print(f"Processing {category.name}")

    counter = Counter()

    resumes = list(category.glob("*.txt"))

    for resume in resumes:

        try:
            raw = parse_resume(resume)

            candidate = extract_candidate(raw)

            counter.update(candidate.skills)

        except Exception:
            continue

    top_skills = [
        skill
        for skill, _ in counter.most_common(10)
    ]

    description = (
        f"Looking for a {category.name.replace('-', ' ')} professional "
        f"with experience in "
        + ", ".join(top_skills)
        + "."
    )

    jobs.append({
        "title": category.name,
        "description": description,
        "skills": top_skills
    })
output = ROOT / "evaluation" / "job_descriptions.py"

with open(output, "w", encoding="utf-8") as f:

    f.write("from models import JobDescription\n\n")

    f.write("JOBS = [\n\n")

    for job in jobs:

        f.write("    JobDescription(\n")

        f.write(f'        title="{job["title"]}",\n')

        f.write(f'        description="""{job["description"]}""",\n')

        f.write(f'        required_skills={job["skills"]},\n')

        f.write("        min_experience_years=2,\n")

        f.write('        required_education_level="bachelor"\n')

        f.write("    ),\n\n")

    f.write("]\n")

print("Generated job_descriptions.py successfully.")    