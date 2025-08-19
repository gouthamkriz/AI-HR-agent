from fastapi import FastAPI
from core.database import engine
from core.config import settings
from models import job, candidate, score, interview
from api import routes_jobs, routes_resumes, routes_rank, routes_schedule, routes_interviews

# ...



app = FastAPI(title="AI HR Agent API", version="1.0")

app.include_router(routes_jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(routes_resumes.router, prefix="/resumes", tags=["resumes"])
app.include_router(routes_rank.router, prefix="/rank", tags=["ranking"])
app.include_router(routes_schedule.router, prefix="/schedule", tags=["scheduling"])
app.include_router(routes_interviews.router, prefix="/interviews", tags=["interviews"])


@app.get("/")
def root():
    return {"message": "AI HR Agent Backend is running!"}
