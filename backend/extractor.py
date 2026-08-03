"""
Turns raw resume text into a structured CandidateProfile:
name, email, phone, skills, education, experience.

Uses spaCy NER for name/org detection plus regex + keyword matching for
everything else. This is a heuristic baseline — see README roadmap for
planned upgrades (section detection, ESCO/O*NET skill taxonomy, etc).
"""

import re
from functools import lru_cache

import spacy

from config import SPACY_MODEL, KNOWN_SKILLS, DEGREE_LEVELS, EXPERIENCE_CAP_YEARS
from models import CandidateProfile, Education, Experience
from utils import find_email, find_phone, normalize_skill


@lru_cache(maxsize=1)
def _get_nlp():
    """Load the spaCy model once and cache it (loading is the slow part)."""
    return spacy.load(SPACY_MODEL)


DATE_RANGE_RE = re.compile(
    r"(19|20)\d{2}\s*(?:-|–|to)\s*((?:19|20)\d{2}|present|current)",
    re.IGNORECASE,
)


def extract_candidate(raw_text: str) -> CandidateProfile:
    nlp = _get_nlp()
    doc = nlp(raw_text)

    return CandidateProfile(
        name=_extract_name(doc, raw_text),
        email=find_email(raw_text),
        phone=find_phone(raw_text),
        skills=_extract_skills(raw_text),
        education=_extract_education(raw_text),
        experience=_extract_experience(doc, raw_text),
        total_experience_years=_estimate_total_experience(raw_text),
        raw_text=raw_text,
    )


def _extract_name(doc, raw_text: str) -> str | None:
    """Best-effort name guess: first PERSON entity spaCy finds, else the
    first non-empty line (resumes almost always open with the name)."""
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text.strip()

    for line in raw_text.splitlines():
        line = line.strip()
        if line and len(line.split()) <= 4:
            return line
    return None


def _extract_skills(raw_text: str) -> list[str]:
    text_lower = raw_text.lower()
    found = []
    for skill in KNOWN_SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, text_lower):
            found.append(normalize_skill(skill))
    return sorted(set(found))


def _extract_education(raw_text: str) -> list[Education]:
    results = []
    lines = raw_text.splitlines()
    for line in lines:
        line_lower = line.lower()
        for degree_kw in DEGREE_LEVELS:
            if degree_kw in line_lower:
                results.append(Education(degree=degree_kw, raw_text=line.strip()))
                break
    return results


def _extract_experience(doc, raw_text: str) -> list[Experience]:
    """Pulls ORG entities near date ranges as rough experience entries."""
    results = []
    lines = raw_text.splitlines()

    for line in lines:
        date_match = DATE_RANGE_RE.search(line)
        if date_match:
            results.append(Experience(raw_text=line.strip()))

    return results


def _estimate_total_experience(raw_text: str) -> float:
    """Sum up all year ranges found in the text as a rough tenure estimate.
    This double-counts overlapping roles but is good enough as a heuristic
    signal for the scorer — swap in a real date-parser for production use.
    """
    import datetime

    current_year = datetime.date.today().year
    total = 0.0
    for match in DATE_RANGE_RE.finditer(raw_text):
        full = match.group(0)
        years = re.findall(r"(?:19|20)\d{2}", full)
        if len(years) >= 1:
            start_year = int(years[0])
            if "present" in full.lower() or "current" in full.lower():
                end_year = current_year
            else:
                end_matches = re.findall(r"(?:19|20)\d{2}", full)
                end_year = int(end_matches[-1]) if len(end_matches) > 1 else current_year
            total += max(0.0, end_year - start_year)

    return round(min(total, EXPERIENCE_CAP_YEARS), 1)
