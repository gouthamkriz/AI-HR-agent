from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.database import get_db
from models.interview import Interview
from models.candidate import Candidate
from models.job import Job
from schemas.interview import InterviewCreate, InterviewRead

router = APIRouter()


# Create (schedule) an interview
@router.post("/", response_model=InterviewRead)
def create_interview(interview: InterviewCreate, db: Session = Depends(get_db)):
    # Check if candidate exists
    candidate = db.query(Candidate).filter(Candidate.id == interview.candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    # Check if job exists
    job = db.query(Job).filter(Job.id == interview.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    db_interview = Interview(**interview.dict())
    db.add(db_interview)
    db.commit()
    db.refresh(db_interview)
    return db_interview


# Get all interviews
@router.get("/", response_model=List[InterviewRead])
def get_interviews(db: Session = Depends(get_db)):
    return db.query(Interview).all()


# Get interview by ID
@router.get("/{interview_id}", response_model=InterviewRead)
def get_interview(interview_id: int, db: Session = Depends(get_db)):
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    return interview


# Update interview status
@router.put("/{interview_id}", response_model=InterviewRead)
def update_interview(interview_id: int, status: str, db: Session = Depends(get_db)):
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")

    interview.status = status
    db.commit()
    db.refresh(interview)
    return interview


# Delete interview
@router.delete("/{interview_id}")
def delete_interview(interview_id: int, db: Session = Depends(get_db)):
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")

    db.delete(interview)
    db.commit()
    return {"message": f"Interview {interview_id} deleted successfully"}
