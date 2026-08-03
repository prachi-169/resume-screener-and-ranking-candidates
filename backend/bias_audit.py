"""
PLANNED (Phase 1 roadmap item) — not yet wired into main.py.

Goal: flag when ranking scores correlate with proxies for protected
attributes (school "prestige" tiers, employment gaps, name-based signals)
so a recruiter-facing tool isn't silently amplifying bias.

Sketch:

    def audit_ranking(results: list[CandidateResult]) -> dict:
        '''Return summary stats flagging potential correlation between
        final_score and known bias proxies across the candidate pool.'''
        ...

Implementation ideas:
- Employment-gap proxy: flag if candidates with detected resume gaps
  (missing years between experience entries) systematically score lower.
- Institution-tier proxy: requires an external ranked list of institutions —
  don't hardcode one; make it a pluggable config so it doesn't encode the
  team's own bias into the fairness checker.
- Report correlation strength, not a pass/fail verdict — this needs a human
  to review, not an automatic filter.
"""
