# AI Resume Screening & Candidate Ranking System

An end-to-end AI-powered Applicant Tracking System (ATS) that parses resumes,
extracts structured candidate info, semantically matches applicants to job
descriptions, and ranks them with an explainable multi-factor scoring engine.

## What's actually implemented right now

- Resume parsing: PDF (text-layer + OCR fallback), DOCX, TXT
- Candidate extraction: name, email, phone, skills, education, experience (spaCy + regex)
- Semantic similarity: Sentence-Transformers (`all-MiniLM-L6-v2`) + cosine similarity
- Weighted ATS scoring: semantic (45%) + skills (35%) + experience (15%) + education (5%)
- Skill-gap analysis (matched vs. missing required skills)
- FastAPI REST API + Streamlit UI
- Two sample resumes in `sample_resumes/` so you can run it with zero setup

`explainability.py`, `bias_audit.py`, and `reviewer.py` are **stubs** —
docstrings describing what to build next, not working code yet. Be upfront
about that in your internship writeup; don't claim they're implemented.

## 1. Setup in VS Code

1. Open the `resume_screener/` folder in VS Code (`File > Open Folder`).
2. Open a terminal in VS Code (`` Ctrl+` ``) and create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate it:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
4. In VS Code, select this environment as your Python interpreter:
   `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the one inside `.venv`.
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```
6. Run the backend:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```
   Open `http://127.0.0.1:8000/docs` to try it via Swagger UI.
7. In a **second** terminal (keep the backend running), start the UI:
   ```bash
   streamlit run frontend/app.py
   ```

## 2. Working with your dataset

Put your dataset files under `sample_data/` (already created, empty) instead
of scattering them through the repo — keeps `git status` clean and makes the
path predictable in code.

**If your dataset is a folder of resume files (PDF/DOCX/TXT):**
Drop them straight into `sample_resumes/` (or point `SAMPLE_RESUME_DIR` in
`backend/config.py` at wherever they live) and upload them through the
Streamlit UI, or loop over the folder and call `/rank` directly:

```python
import requests
from pathlib import Path

files = [
    ("files", (p.name, open(p, "rb"), "application/octet-stream"))
    for p in Path("sample_data/resumes").glob("*.pdf")
]
data = {
    "job_title": "Backend Engineer",
    "job_description": "...",
    "required_skills": "python, fastapi, postgresql",
    "min_experience_years": 2,
}
r = requests.post("http://127.0.0.1:8000/rank", files=files, data=data)
print(r.json())
```

**If your dataset is a CSV/JSON of already-structured resume data** (e.g. a
Kaggle resume dataset with columns like `Category`, `Resume_str`), that
skips the parsing step and feeds `extractor.py` directly. In VS Code:

```python
# quick_explore.py — run with the ▷ button or F5 in VS Code
import pandas as pd

df = pd.read_csv("sample_data/your_dataset.csv")
print(df.shape)
print(df.columns.tolist())
print(df.head())
```

Tell me the exact column names/format of your dataset and I'll wire a
loader script (`backend/dataset_loader.py`) that reads it straight into
`CandidateProfile` objects, skipping `parser.py` entirely for that path.

### Debugging in VS Code
- Set breakpoints by clicking left of a line number, then run with **F5**
  (create a `launch.json` targeting `backend/main.py` via `uvicorn`, or just
  run `python -m pdb` for quick scripts).
- Use the **Jupyter** extension if you want to explore a dataset cell-by-cell
  instead of re-running a whole script each time.

## 3. Project structure

```
resume_screener/
├── backend/
│   ├── main.py              # FastAPI endpoints
│   ├── parser.py            # Resume parsing & OCR
│   ├── extractor.py         # Candidate information extraction
│   ├── scorer.py            # ATS scoring engine
│   ├── embeddings.py        # Semantic similarity
│   ├── explainability.py    # STUB — planned
│   ├── bias_audit.py        # STUB — planned
│   ├── reviewer.py          # STUB — planned
│   ├── models.py            # Pydantic models
│   ├── config.py            # Configuration
│   └── utils.py
├── frontend/
│   └── app.py                # Streamlit application
├── sample_resumes/           # 2 example resumes to test with
├── sample_data/              # put your dataset here
├── requirements.txt
└── README.md
```

## Scoring methodology

| Component | Weight |
|-----------|--------|
| Semantic Similarity | 45% |
| Skills Match | 35% |
| Experience Match | 15% |
| Education Match | 5% |

## Roadmap (for the internship writeup)

- [ ] Explainability layer (surface which sentences/skills drove the score)
- [ ] Bias/fairness auditing on rankings
- [ ] LLM-powered resume rewrite suggestions
- [ ] PostgreSQL + pgvector persistence
- [ ] Docker Compose
- [ ] Resume section detection before NER
- [ ] Dynamic skill extraction via ESCO/O*NET
