"""
Combines semantic similarity, skills match, experience match, and
education match into one weighted ATS score per candidate.
"""

from config import SCORE_WEIGHTS, DEGREE_LEVELS
from models import CandidateProfile, JobDescription, ScoreBreakdown, MatchedSkills
from embeddings import semantic_similarity
from utils import normalize_skill


def score_candidate(
    candidate: CandidateProfile, job: JobDescription
) -> tuple[ScoreBreakdown, MatchedSkills]:
    sem_score = semantic_similarity(candidate.raw_text, job.description)
    skills_score, skill_gap = _skills_match(candidate, job)
    exp_score = _experience_match(candidate, job)
    edu_score = _education_match(candidate, job)

    final = (
        SCORE_WEIGHTS["semantic_similarity"] * sem_score
        + SCORE_WEIGHTS["skills_match"] * skills_score
        + SCORE_WEIGHTS["experience_match"] * exp_score
        + SCORE_WEIGHTS["education_match"] * edu_score
    )

    # Hard gate: if skills_match is near zero, the candidate is almost
    # certainly the wrong domain — cap the final score instead of letting
    # semantic/experience/education compensate for it.
    if skills_score < 0.15:
        final = min(final, 0.35)

    breakdown = ScoreBreakdown(
        semantic_similarity=round(sem_score, 4),
        skills_match=round(skills_score, 4),
        experience_match=round(exp_score, 4),
        education_match=round(edu_score, 4),
        final_score=round(final, 4),
    )
    return breakdown, skill_gap


def _skills_match(
    candidate: CandidateProfile, job: JobDescription
) -> tuple[float, MatchedSkills]:
    if not job.required_skills:
        # No skill list to compare against — don't reward with a perfect
        # score; treat as neutral/unknown instead so it doesn't inflate
        # cross-domain candidates.
        return 0.5, MatchedSkills(matched=[], missing=[])
    

    required = {normalize_skill(s) for s in job.required_skills}
    have = {normalize_skill(s) for s in candidate.skills}

    matched = sorted(required & have)
    missing = sorted(required - have)

    score = len(matched) / len(required) if required else 1.0
    return score, MatchedSkills(matched=matched, missing=missing)


def _experience_match(candidate: CandidateProfile, job: JobDescription) -> float:
    if job.min_experience_years <= 0:
        return 1.0
    ratio = candidate.total_experience_years / job.min_experience_years
    return max(0.0, min(1.0, ratio))


def _education_match(candidate: CandidateProfile, job: JobDescription) -> float:
    if not job.required_education_level:
        return 1.0

    required_level = DEGREE_LEVELS.get(job.required_education_level.lower())
    if required_level is None:
        return 1.0

    candidate_levels = [
        DEGREE_LEVELS.get((edu.degree or "").lower())
        for edu in candidate.education
        if edu.degree and (edu.degree or "").lower() in DEGREE_LEVELS
    ]
    candidate_levels = [lvl for lvl in candidate_levels if lvl is not None]

    if not candidate_levels:
        return 0.0

    best = max(candidate_levels)
    return 1.0 if best >= required_level else best / required_level


def rank_candidates(
    candidates: list[tuple[str, CandidateProfile]], job: JobDescription
):
    """Score every candidate against the job and return results sorted by
    final_score descending. `candidates` is a list of (filename, profile)."""
    results = []
    for filename, profile in candidates:
        breakdown, skill_gap = score_candidate(profile, job)
        results.append((filename, profile, breakdown, skill_gap))

    results.sort(key=lambda r: r[2].final_score, reverse=True)
    return results
