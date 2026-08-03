import sys
from pathlib import Path

import pandas as pd

from evaluation.metrics import precision_at_k, recall_at_k

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"

sys.path.append(str(BACKEND))
from evaluation.job_descriptions import JOBS
from parser import parse_resume
from extractor import extract_candidate
from scorer import score_candidate

DATASET = ROOT / "dataset_preparation" / "dataset"
RESULTS = ROOT / "evaluation" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

resumes = []

for category in DATASET.iterdir():
    if not category.is_dir():
        continue
    for resume in category.glob("*.txt"):
        resumes.append((resume, category.name))

summary = []
for job in JOBS:
    print(job.title)
    results = []
    print(f"Evaluating {job.title}...")
    for i, (resume_path, actual_label) in enumerate(resumes, start=1):
        if i % 100 == 0:
            print(f"Processed {i} resumes")
        raw = parse_resume(resume_path)
        candidate = extract_candidate(raw)
        breakdown, skill_gap = score_candidate(candidate, job)

        results.append({
            "Resume": resume_path.name,
            "Candidate": candidate.name,
            "Actual": actual_label,
            "Extracted Skills": ", ".join(candidate.skills),
            "Matched Skills": ", ".join(skill_gap.matched),
            "Missing Skills": ", ".join(skill_gap.missing),
            "Years Experience": candidate.total_experience_years,
            "Semantic": breakdown.semantic_similarity,
            "Skills": breakdown.skills_match,
            "Experience": breakdown.experience_match,
            "Education": breakdown.education_match,
            "Final": breakdown.final_score,
        })

    df = pd.DataFrame(results)
    df = df.sort_values("Final", ascending=False).reset_index(drop=True)
    df.insert(0, "Rank", range(1, len(df) + 1))
    df.to_csv(RESULTS / f"{job.title}.csv", index=False)

    precision = precision_at_k(df, job.title, 10)
    recall = recall_at_k(df, job.title, 10)

    summary.append({
        "Job": job.title,
        "Precision@10": precision,
        "Recall@10": recall
    })

    print(f"Precision@10 for {job.title}: {precision:.2f}")

summary_df = pd.DataFrame(summary)
summary_df.to_csv(RESULTS / "summary.csv", index=False)

print(summary_df)
average_precision = summary_df["Precision@10"].mean()
print(f"\nAverage Precision@10: {average_precision:.2f}")
print(f"Total resumes found: {len(resumes)}")