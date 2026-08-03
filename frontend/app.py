"""
Streamlit UI for the resume screener.

Run with:
    streamlit run frontend/app.py

Talks to the FastAPI backend over HTTP, so start `uvicorn main:app --reload`
in backend/ first (or set API_URL below to a deployed backend).
"""

import requests
import streamlit as st
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Resume Screener", layout="wide")
st.title("🧠 AI Resume Screening & Candidate Ranking")
st.caption("Upload resumes + a job description, get back an explainable ranked list.")

with st.sidebar:
    st.header("Job Description")
    job_title = st.text_input("Job title", "Backend Engineer")
    job_description = st.text_area(
        "Job description",
        "We're looking for a backend engineer experienced with Python, FastAPI, "
        "and PostgreSQL to build scalable APIs.",
        height=180,
    )
    required_skills = st.text_input(
        "Required skills (comma-separated)", "python, fastapi, postgresql, docker"
    )
    min_experience = st.number_input("Minimum years of experience", 0.0, 30.0, 2.0)
    education_level = st.selectbox(
        "Required education level", ["", "diploma", "bachelor", "master", "phd"]
    )

st.subheader("Upload Resumes")
uploaded_files = st.file_uploader(
    "PDF, DOCX, or TXT — you can select multiple files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True,
)

if st.button("Rank Candidates", type="primary", disabled=not uploaded_files):
    files_payload = [
        ("files", (f.name, f.getvalue(), f.type)) for f in uploaded_files
    ]
    data = {
        "job_title": job_title,
        "job_description": job_description,
        "required_skills": required_skills,
        "min_experience_years": min_experience,
        "required_education_level": education_level,
    }

    with st.spinner("Parsing resumes and scoring candidates..."):
        try:
            response = requests.post(
                f"{API_URL}/rank", files=files_payload, data=data, timeout=120
            )
            response.raise_for_status()
        except requests.exceptions.ConnectionError:
            st.error(
                "Could not reach the backend. Is it running? "
                "(`cd backend && uvicorn main:app --reload`)"
            )
            st.stop()
        except requests.exceptions.HTTPError as e:
            st.error(f"Backend error: {e.response.text}")
            st.stop()

    result = response.json()
    st.success(f"Ranked {result['total_candidates']} candidate(s) for {result['job_title']}")

    rows = []
    for r in result["results"]:
        rows.append(
            {
                "Candidate": r["candidate"]["name"] or r["filename"],
                "File": r["filename"],
                "Final Score": r["scores"]["final_score"],
                "Semantic": r["scores"]["semantic_similarity"],
                "Skills": r["scores"]["skills_match"],
                "Experience": r["scores"]["experience_match"],
                "Education": r["scores"]["education_match"],
                "Missing Skills": ", ".join(r["skill_gap"]["missing"]) or "—",
            }
        )

    df = pd.DataFrame(rows).sort_values("Final Score", ascending=False)
    st.dataframe(
        df.style.background_gradient(subset=["Final Score"], cmap="Greens"),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Candidate Details")
    for r in result["results"]:
        candidate = r["candidate"]
        with st.expander(f"{candidate['name'] or r['filename']} — score {r['scores']['final_score']}"):
            col1, col2 = st.columns(2)
            with col1:
                st.write("**Email:**", candidate.get("email") or "—")
                st.write("**Phone:**", candidate.get("phone") or "—")
                st.write("**Estimated experience:**", f"{candidate['total_experience_years']} yrs")
                st.write("**Skills found:**", ", ".join(candidate["skills"]) or "—")
            with col2:
                st.write("**Matched required skills:**", ", ".join(r["skill_gap"]["matched"]) or "—")
                st.write("**Missing required skills:**", ", ".join(r["skill_gap"]["missing"]) or "—")
else:
    st.info("Upload one or more resumes and click **Rank Candidates** to get started.")
