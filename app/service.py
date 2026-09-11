from __future__ import annotations

from sqlalchemy.orm import Session

from app.models import Job
from app.schemas import JobCreate


def create_job_record(db: Session, request: JobCreate) -> Job:
    job = Job(
        status="queued",
        payload=request.model_dump(),
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def calculate_statistics(values: list[float]) -> dict[str, float | int]:
    count = len(values)
    total = sum(values)

    return {
        "count": count,
        "sum": total,
        "average": total / count,
        "minimum": min(values),
        "maximum": max(values),
    }


def update_job(
    db: Session,
    job_id: str,
    *,
    status: str,
    result: dict | None = None,
    error: str | None = None,
) -> Job | None:
    job = db.get(Job, job_id)
    if job is None:
        return None

    job.status = status
    job.result = result
    job.error = error
    db.commit()
    db.refresh(job)
    return job
