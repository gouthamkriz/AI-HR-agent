from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from models.interview import Interview
from models.candidate import Candidate
from models.job import Job
from schemas.interview import InterviewCreate, InterviewRead
from typing import List

router = APIRouter()

@router.post("/", response_model=InterviewRead)
def schedule_interview(data: InterviewCreate, db: Session = Depends(get_db)):
    # Check candidate and job exist
    candidate = db.query(Candidate).filter(Candidate.id == data.candidate_id).first()
    job = db.query(Job).filter(Job.id == data.job_id).first()
    if not candidate or not job:
        raise HTTPException(status_code=404, detail="Candidate or Job not found")

    interview = Interview(
        candidate_id=data.candidate_id,
        job_id=data.job_id,
        scheduled_time=data.scheduled_time
    )
    db.add(interview)
    db.commit()
    db.refresh(interview)
    return interview

@router.get("/", response_model=List[InterviewRead])
def list_interviews(db: Session = Depends(get_db)):
    return db.query(Interview).all()

@router.get("/{interview_id}", response_model=InterviewRead)
def get_interview(interview_id: int, db: Session = Depends(get_db)):
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    return interview
