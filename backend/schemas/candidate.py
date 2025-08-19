from pydantic import BaseModel
from typing import List, Optional

class CandidateBase(BaseModel):
    name: str

class CandidateCreate(CandidateBase):
    email: str
    phone: Optional[str] = None
    resume_text: Optional[str] = None

class CandidateRead(CandidateBase):
    id: int
    interviews: Optional[List["InterviewRead"]] = []

    class Config:
        from_attributes = True

class CandidateOut(CandidateBase):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    interviews: Optional[List["InterviewRead"]] = []

    class Config:
        from_attributes = True
