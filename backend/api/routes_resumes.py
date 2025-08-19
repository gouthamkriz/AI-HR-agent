from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from models.candidate import Candidate
from schemas.candidate import CandidateCreate, CandidateOut
from typing import List

router = APIRouter()

# ---------------------------
# Upload Resume
# ---------------------------
@router.post("/upload", response_model=CandidateOut)
async def upload_resume(
    name: str = Form(...),
    email: str = Form(...),
    phone: str | None = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Prevent duplicate email
    existing = db.query(Candidate).filter(Candidate.email == email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Candidate already exists")

    resume_text = (await file.read()).decode("utf-8", errors="ignore")

    candidate = Candidate(
        name=name,
        email=email,
        phone=phone,
        resume_text=resume_text
    )
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    return candidate


# ---------------------------
# Get all candidates
# ---------------------------
@router.get("/", response_model=List[CandidateOut])
def list_candidates(db: Session = Depends(get_db)):
    return db.query(Candidate).all()


# ---------------------------
# Get candidate by ID
# ---------------------------
@router.get("/{candidate_id}", response_model=CandidateOut)
def get_candidate(candidate_id: int, db: Session = Depends(get_db)):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate
