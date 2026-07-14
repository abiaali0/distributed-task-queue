from __future__ import annotations

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Job
from app.schemas import JobCreate, JobResponse
from app.service import create_job_record
from app.tasks import process_values

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Distributed Task Queue System",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/jobs", response_model=JobResponse, status_code=202)
def submit_job(
    request: JobCreate,
    db: Session = Depends(get_db),
) -> Job:
    job = create_job_record(db, request)

    task = process_values.delay(
        job.id,
        request.values,
        request.simulate_failure,
    )
    job.celery_task_id = task.id
    db.commit()
    db.refresh(job)

    return job


@app.get("/jobs/{job_id}", response_model=JobResponse)
def get_job(
    job_id: str,
    db: Session = Depends(get_db),
) -> Job:
    job = db.get(Job, job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return job
