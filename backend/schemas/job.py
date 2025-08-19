from pydantic import BaseModel
from typing import List, Optional


class JobBase(BaseModel):
    title: str
    description: str


class JobCreate(JobBase):
    pass


class JobOut(JobBase):
    id: int
    interviews: Optional[List["InterviewRead"]] = []

    class Config:
        from_attributes = True
