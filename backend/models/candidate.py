from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from models.base import Base

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, nullable=True)
    resume_text = Column(Text, nullable=True)

    # Add this line for reverse relation
    interviews = relationship("Interview", back_populates="candidate", cascade="all, delete")
