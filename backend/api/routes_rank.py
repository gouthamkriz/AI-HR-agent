from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from models.job import Job
from models.candidate import Candidate
from schemas.score import CandidateScore
from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

router = APIRouter()

@router.get("/job/{job_id}", response_model=List[CandidateScore])
def rank_candidates(job_id: int, db: Session = Depends(get_db)):
    # Fetch job
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # Fetch candidates
    candidates = db.query(Candidate).all()
    if not candidates:
        raise HTTPException(status_code=404, detail="No candidates found")

    # Prepare text data
    documents = [job.description] + [c.resume_text or "" for c in candidates]

    # TF-IDF + Cosine Similarity
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])[0]

    # Attach scores to candidates
    scored_candidates = [
        CandidateScore(
            candidate_id=candidates[i].id,
            name=candidates[i].name,
            email=candidates[i].email,
            score=float(similarity_scores[i])
        )
        for i in range(len(candidates))
    ]

    # Sort by best match
    scored_candidates.sort(key=lambda x: x.score, reverse=True)
    return scored_candidates
