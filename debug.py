import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
sys.path.append(str(BACKEND))

from evaluation.job_descriptions import JOBS
from parser import parse_resume
from extractor import extract_candidate
from scorer import score_candidate

DATASET = ROOT / "dataset_preparation" / "dataset"

# Find the ADVOCATE job
job = next(j for j in JOBS if j.title == "ADVOCATE")

# Gather all resumes (same way evaluate.py does)
resumes = []
for category in DATASET.iterdir():
    if not category.is_dir():
        continue
    for resume in category.glob("*.txt"):
        resumes.append((resume, category.name))

# Score every resume against ADVOCATE
results = []
for resume_path, actual_label in resumes:
    raw = parse_resume(resume_path)
    candidate = extract_candidate(raw)
    breakdown, skill_gap = score_candidate(candidate, job)
    results.append((resume_path.name, actual_label, breakdown, skill_gap))

# Sort by final score, show top 10
results.sort(key=lambda r: r[2].final_score, reverse=True)

print(f"\nTop 10 resumes ranked for ADVOCATE:\n")
for filename, actual_label, breakdown, skill_gap in results[:10]:
    print(f"{filename} | Actual category: {actual_label}")
    print(f"  Final score: {breakdown.final_score} | Skills score: {breakdown.skills_match}")
    print(f"  Matched skills: {skill_gap.matched}")
    print(f"  Missing skills: {skill_gap.missing}")
    print()