from datetime import datetime
from pydantic import BaseModel
from typing import Optional

# --- Shared ---
class InterviewBase(BaseModel):
    candidate_id: int
    job_id: int
    scheduled_time: datetime
    status: str = "scheduled"


# --- Create ---
class InterviewCreate(InterviewBase):
    pass


# --- Read (response) ---
class InterviewRead(InterviewBase):
    id: int
    created_at: datetime
    candidate: Optional["CandidateRead"] = None
    job: Optional["JobOut"] = None

    class Config:
        from_attributes = True
