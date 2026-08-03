"""
FastAPI app exposing the resume screener as a REST API.

Run with:
    cd backend
    uvicorn main:app --reload
Then open http://127.0.0.1:8000/docs for interactive Swagger UI.
"""

from typing import List

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from parser import parse_resume_bytes
from extractor import extract_candidate
from scorer import rank_candidates
from models import JobDescription, RankingResponse, CandidateResult

app = FastAPI(
    title="AI Resume Screening & Candidate Ranking API",
    description="Parses resumes, extracts candidate info, and ranks them against a job description.",
    version="0.1.0",
)

# Allow the Streamlit frontend (or any local frontend) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "resume-screener"}


@app.post("/parse")
async def parse_single_resume(file: UploadFile = File(...)):
    """Parse one resume and return the extracted structured profile
    (useful for debugging the parser/extractor on its own)."""
    file_bytes = await file.read()
    try:
        raw_text = parse_resume_bytes(file_bytes, file.filename)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    profile = extract_candidate(raw_text)
    return profile


@app.post("/rank", response_model=RankingResponse)
async def rank_resumes(
    files: List[UploadFile] = File(...),
    job_title: str = Form(...),
    job_description: str = Form(...),
    required_skills: str = Form(""),  # comma-separated
    min_experience_years: float = Form(0.0),
    required_education_level: str = Form(""),
):
    """Upload multiple resumes + a job description, get back a ranked list."""
    job = JobDescription(
        title=job_title,
        description=job_description,
        required_skills=[s.strip() for s in required_skills.split(",") if s.strip()],
        min_experience_years=min_experience_years,
        required_education_level=required_education_level or None,
    )

    candidates = []
    for file in files:
        file_bytes = await file.read()
        try:
            raw_text = parse_resume_bytes(file_bytes, file.filename)
        except ValueError:
            continue  # skip unsupported file types rather than failing the whole batch
        profile = extract_candidate(raw_text)
        candidates.append((file.filename, profile))

    if not candidates:
        raise HTTPException(status_code=400, detail="No valid resumes were parsed.")

    ranked = rank_candidates(candidates, job)

    results = [
        CandidateResult(
            filename=filename,
            candidate=profile,
            scores=breakdown,
            skill_gap=skill_gap,
        )
        for filename, profile, breakdown, skill_gap in ranked
    ]

    return RankingResponse(
        job_title=job.title,
        total_candidates=len(results),
        results=results,
    )
