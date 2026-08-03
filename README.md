# AI Resume Screening & Candidate Ranking System


A small project that parses resumes, extracts basic candidate information, and
ranks candidates against a job description based on skills, experience,
education, and text similarity. Built to explore how resume screening could
be partly automated using NLP techniques.

## What it does

1. Takes resumes in PDF, DOCX, or TXT format.
2. Extracts name, email, phone, skills, education, and work experience from
   the text.
3. Compares each resume against a job description and produces a score based
   on:
   - Semantic similarity (how close the overall wording/meaning is, using
     Sentence-BERT)
   - Skills match (how many required skills were found in the resume)
   - Experience match (years of experience vs. what's required)
   - Education match (degree level vs. what's required)
4. Ranks all uploaded resumes by their combined score, so the highest-scoring
   candidates show up first.

It's built as a FastAPI backend with a Streamlit frontend, so it can be run
locally as a small web app.

## How it works, roughly

- **Parsing** (`backend/parser.py`) — pulls text out of PDF/DOCX/TXT files.
  Falls back to OCR if a PDF has no real text layer (i.e. it's a scanned
  image).
- **Extraction** (`backend/extractor.py`) — uses spaCy for name detection,
  and regex/keyword matching against a predefined skills list for
  skills, education, and experience. This part is rule-based, not
  machine-learned — it only recognizes skills that are already in the
  `KNOWN_SKILLS` list in `config.py`.
- **Scoring** (`backend/scorer.py`) — combines the four scores above using
  manually chosen weights, with a rule that caps the final score if skills
  match is very low (so a resume can't rank highly just because it "sounds"
  similar to the job description without actually having relevant skills).
- **Evaluation** (`evaluation/evaluate.py`) — runs the scorer against a
  labeled dataset of ~2,400 resumes across 24 job categories and measures
  precision@10 / recall@10 for each category, so the ranking quality can be
  checked against something concrete instead of just eyeballing it.

## Project structure

```
resume_screener/
├── backend/              # FastAPI app, parsing, extraction, scoring
├── frontend/             # Streamlit UI
├── dataset_preparation/  # Scripts to organize the resume dataset
├── evaluation/           # Batch scoring + precision/recall benchmarking
├── sample_resumes/       # A few example resumes for quick testing
└── requirements.txt
```

## Running it

Install dependencies:
```
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

Start the backend:
```
cd backend
uvicorn main:app --reload
```

Start the frontend (in a separate terminal, from the project root):
```
streamlit run frontend/app.py
```

Run the offline evaluation:
```
python -m evaluation.evaluate
```

## Dataset

Uses a public resume dataset (~2,400 resumes across 24 broad job
categories — Engineering, IT, Finance, Healthcare, etc.). The category
labels are fairly broad (e.g. "Engineering" doesn't distinguish between
mechanical, civil, or software engineering), which limits how precisely
the evaluation metrics can be trusted — a resume can be a reasonable match
for a job even if its category label doesn't say so, and vice versa.

## What I found while building this

The first version of the scoring logic had an average precision@10 of
around 0.30–0.32 across all 24 categories. Digging into why, the main
issues were:

- A bug where jobs with no listed required skills automatically gave every
  candidate a perfect skills score.
- Job descriptions listed mostly generic skills (communication, excel,
  leadership, etc.) that overlapped heavily across unrelated categories, so
  the skills match score didn't actually distinguish between fields very
  well.
- The skill-extraction vocabulary didn't include enough field-specific
  terms, so even when job descriptions were made more specific, the
  extractor often couldn't detect those skills in the resumes at all.

After rewriting the job descriptions to use more field-specific skills,
expanding the skills vocabulary to match, and adding a rule that caps the
score when skills match is very low, average precision@10 improved to
around 0.54. Some categories still perform poorly (particularly ones where
skill requirements still overlap with other fields, or where the dataset
only has a handful of resumes to draw from), which is a known limitation
rather than something fully solved.

## Known limitations

- Skill matching is exact-phrase based. A resume that says "represented
  clients in court" won't get credit for a required skill listed as
  "courtroom advocacy" even though it's clearly related — only literal
  phrase matches count.
- No support for uploading many resumes at once yet (e.g. a folder or ZIP
  upload) — resumes currently have to be added one at a time through the
  UI, which doesn't scale well to real recruiting volumes.
- Scoring weights (how much semantic similarity vs. skills vs. experience
  vs. education matter) were chosen manually, not learned from data.
- No domain/category classifier — the "wrong field" protection is a simple
  threshold rule, not a trained model.
- Evaluation is limited by the dataset's broad category labels, as
  mentioned above.

## Possible next steps

- Add batch/ZIP upload for recruiters screening many resumes at once.
- Train an actual classifier (logistic regression, random forest, or
  similar) on resume-job pairs instead of using manually chosen weights,
  if a reliable way to generate training labels is worked out.
- Expand skill matching beyond exact phrases, e.g. using synonym lists or
  embedding-based skill matching instead of literal string matching.
