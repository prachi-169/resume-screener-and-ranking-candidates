# Multi-Layer ATS Screener

A resume screening & ranking tool with a React frontend and FastAPI backend,
implementing four scoring layers: Parsing, Knockout filters, Keyword/Boolean
matching, and Semantic (embeddings + optional LLM evidence) matching.

## Project structure
```
ats_full/
├── backend/          # FastAPI API — all scoring layers live here
│   ├── main.py
│   ├── models.py
│   ├── parser.py            # Layer 1: PDF/DOCX/TXT extraction
│   ├── sections.py          # Layer 1: resume section segmentation
│   ├── nlp_processor.py     # Layer 1: field extraction (name, skills, etc.)
│   ├── knockout.py          # Layer 2: hard pass/fail filters
│   ├── keyword_scorer.py    # Layer 3: weighted keyword + Boolean matching
│   ├── semantic_scorer.py   # Layer 4: embeddings + optional LLM evidence
│   ├── fusion.py            # Layer 5: combines everything into a final score
│   ├── requirements.txt
│   ├── requirements-dev.txt # test dependencies
│   ├── pytest.ini
│   ├── tests/               # backend test suite
│   └── render.yaml          # Render deployment config
└── frontend/          # React (Vite) UI
    ├── src/
    ├── vercel.json         # Vercel deployment config
    └── .env.example
```

## Run it locally first

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
uvicorn main:app --reload --port 8000
```
Check `http://localhost:8000/health` — should return `{"status":"ok", ...}`.

**Frontend** (new terminal):
```bash
cd frontend
npm install
cp .env.example .env.local     # leave VITE_API_URL as localhost:8000 for now
npm run dev
```
Open `http://localhost:5173`.

Confirm everything works end-to-end locally before deploying — it's much
easier to debug here than on a live server.

---

## Deploying to get a live link

We'll put the backend on **Render** (good free tier for Python APIs) and the
frontend on **Vercel** (best-in-class for Vite/React, free). Both need your
code in a GitHub repo first.

### Step 1 — Push to GitHub
```bash
cd ats_full
git init
git add .
git commit -m "Initial commit"
```
Create a new repo on github.com, then:
```bash
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

### Step 2 — Deploy the backend on Render
1. Go to [render.com](https://render.com) and sign up/log in (GitHub login is easiest).
2. **New → Web Service** → connect your GitHub repo.
3. Render should detect `backend/render.yaml` automatically. If not, set manually:
   - **Root directory:** `backend`
   - **Runtime:** Python 3
   - **Build command:** `pip install -r requirements.txt && python -m spacy download en_core_web_sm`
   - **Start command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Click **Create Web Service**. First build takes a few minutes (downloading the embedding model's dependencies).
5. Once deployed, copy your backend URL — something like `https://ats-screener-backend.onrender.com`.
6. Test it: open `https://<your-backend-url>/health` in a browser.

> **Note:** Render's free tier spins down after inactivity, so the first request after idle time can take ~30-50 seconds to wake up. This is normal.

### Step 3 — Deploy the frontend on Vercel
1. Go to [vercel.com](https://vercel.com) and sign up/log in with GitHub.
2. **Add New → Project** → import the same GitHub repo.
3. Set **Root Directory** to `frontend`.
4. Vercel auto-detects Vite — build command and output directory come from `vercel.json`.
5. Before deploying, add an environment variable:
   - **Key:** `VITE_API_URL`
   - **Value:** your Render backend URL from Step 2 (e.g. `https://ats-screener-backend.onrender.com`)
6. Click **Deploy**. You'll get a live link like `https://ats-screener.vercel.app`.

### Step 4 — Lock down CORS (recommended)
Right now the backend allows requests from any origin (`FRONTEND_ORIGIN=*`).
Once you have your Vercel URL, go back to Render → your service → **Environment**
and set:
```
FRONTEND_ORIGIN=https://ats-screener.vercel.app
```
Redeploy the backend for this to take effect. This stops random other sites
from calling your API.

### Step 5 (optional) — Enable the LLM evidence layer
If you want Layer 4's contextual "does this resume show real evidence of this
skill" evaluation, not just embeddings similarity:
1. Get an API key from [console.anthropic.com](https://console.anthropic.com)
2. In Render → your backend service → **Environment**, add:
   ```
   ANTHROPIC_API_KEY=your-key-here
   ```
3. Redeploy. Check `/health` — `llm_layer_enabled` should now say `true`.

Without this key, the tool still works fully — it just skips the LLM evidence
notes and relies on embeddings + keyword/Boolean/knockout layers.

---

## Testing

The project ships with 147 automated tests (112 backend, 35 frontend). Both
suites run in seconds and need **no model downloads and no network**: the
spaCy model and sentence-transformer are replaced with tiny deterministic
fakes in `backend/tests/conftest.py`.

**Backend (pytest):**
```bash
cd backend
pip install -r requirements-dev.txt     # or just: pip install pytest pytest-cov httpx reportlab
pytest                                   # run everything
pytest --cov=. --cov-report=term-missing # with coverage (currently ~99%)
pytest tests/test_keyword_scorer.py -k boolean   # a single file / keyword
```

**Frontend (Vitest + React Testing Library):**
```bash
cd frontend
npm install
npm test            # run once
npm run test:watch  # re-run on file changes
```

| Area | Test file(s) | What's covered |
|---|---|---|
| Section segmentation | `test_sections.py` | Heading aliases, case, colons, empty input |
| Field extraction | `test_nlp_processor.py` | Skills (word boundaries, `C++`), years, education, certs, work auth |
| Knockout filters | `test_knockout.py` | Each rule, boundary values, no-requirements case |
| Keyword/Boolean | `test_keyword_scorer.py` | Section weighting, AND/OR/NOT/parentheses, malformed queries |
| Semantic layer | `test_semantic_scorer.py` | Similarity bounds/ordering, LLM layer on/off/failing |
| Fusion & ranking | `test_fusion.py` | Weighted formula, Boolean hard-filter, knockout sort order, blind mode |
| File parsing | `test_parser.py` | TXT, DOCX, PDF, bad encodings, unsupported types |
| HTTP API | `test_api.py` | `/health`, `/rank` end-to-end, CORS, 400/422 errors |
| React UI | `*.test.jsx`, `api.test.js` | Form state, upload, loading/error states, card expand/collapse, API payload |

`.github/workflows/ci.yml` runs both suites plus a production build on every
push and pull request.

**Adding tests for your own changes:** if you add a skill to `SKILLS_TAXONOMY`
or change `WEIGHTS` in `fusion.py`, run `pytest` — `test_final_score_matches_the_weighted_formula`
reads the weights directly, so it keeps passing when you retune them, while
ranking-order tests will tell you if a change alters outcomes.

## What each layer does

| Layer | File | What it checks |
|---|---|---|
| 1. Parsing | `parser.py`, `sections.py`, `nlp_processor.py` | Extracts text, splits into sections, pulls structured fields |
| 2. Knockout | `knockout.py` | Hard filters: min experience, required education/certs, work auth |
| 3. Keyword/Boolean | `keyword_scorer.py` | Weighted keyword matches by section + optional Boolean query |
| 4. Semantic | `semantic_scorer.py` | Embedding similarity + optional LLM evidence check |
| 5. Fusion | `fusion.py` | Combines all of the above into one final, explainable score |

Tune scoring weights in `fusion.py` (`WEIGHTS` dict) and the skills list in
`nlp_processor.py` (`SKILLS_TAXONOMY`) to match your hiring priorities.

