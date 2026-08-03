"""
PLANNED (Phase 1 roadmap item) — not yet wired into main.py.

Goal: feed the skill_gap output (from scorer.py) into an LLM to suggest
concrete bullet-point rewrites and missing-keyword placements for the
candidate's resume.

Sketch:

    def suggest_rewrite(candidate: CandidateProfile, job: JobDescription,
                         skill_gap: MatchedSkills) -> str:
        '''Call an LLM with the candidate's raw text + missing skills and
        return suggested resume edits.'''
        ...

Implementation ideas:
- Use the Anthropic API (see project notes) — pass raw resume text +
  skill_gap.missing + job.description, ask for 3-5 concrete bullet
  rewrites that truthfully reflect the candidate's actual experience
  (never invent skills or experience the candidate doesn't have).
- Keep this user-facing only (applicant improving their own resume) —
  don't let a recruiter batch-generate content that looks like the
  candidate wrote it.
"""
