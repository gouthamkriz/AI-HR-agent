from pydantic import BaseModel

class CandidateScore(BaseModel):
    candidate_id: int
    name: str
    email: str
    score: float

    class Config:
        from_attributes = True
