"""
PLANNED (Phase 1 roadmap item) — not yet wired into main.py.

Goal: turn each ScoreBreakdown into a human-readable explanation instead of
a bare number — e.g. which resume sentences drove the semantic similarity
score, and which required skills/experience/education criteria weren't met.

Sketch of the intended interface, left here so the next work session can
pick this straight up:

    def explain_score(candidate: CandidateProfile, job: JobDescription,
                       breakdown: ScoreBreakdown, skill_gap: MatchedSkills) -> str:
        '''Return a short natural-language explanation of the score.'''
        ...

Implementation ideas:
- Semantic similarity: split the resume into sentences, embed each one,
  and surface the top-k sentences most similar to the job description
  (sentence-transformers util.semantic_search does this cheaply).
- Skills: skill_gap.matched / skill_gap.missing already give this for free —
  just phrase them ("Missing: Docker, PostgreSQL").
- Experience/Education: compare candidate.total_experience_years and
  candidate.education against the job's requirements and state the gap.
"""
