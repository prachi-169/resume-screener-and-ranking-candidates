"""
Semantic similarity between resume text and job descriptions using
Sentence Transformers (all-MiniLM-L6-v2) + cosine similarity.
"""

from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer

from config import SENTENCE_TRANSFORMER_MODEL


@lru_cache(maxsize=1)
def _get_model() -> SentenceTransformer:
    """Load the sentence-transformer once and reuse it (loading is the slow part)."""
    return SentenceTransformer(SENTENCE_TRANSFORMER_MODEL)


def embed_text(text: str) -> np.ndarray:
    model = _get_model()
    return model.encode(text, convert_to_numpy=True, normalize_embeddings=True)


def embed_texts(texts: list[str]) -> np.ndarray:
    model = _get_model()
    return model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)


def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    # Vectors are already L2-normalized (normalize_embeddings=True), so the
    # dot product IS the cosine similarity.
    score = float(np.dot(vec_a, vec_b))
    # Clamp for float noise and rescale from [-1, 1] to [0, 1]
    score = max(-1.0, min(1.0, score))
    return (score + 1.0) / 2.0


def semantic_similarity(resume_text: str, job_description: str) -> float:
    resume_vec = embed_text(resume_text)
    job_vec = embed_text(job_description)
    return cosine_similarity(resume_vec, job_vec)
