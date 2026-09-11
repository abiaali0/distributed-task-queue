from __future__ import annotations

from celery.exceptions import MaxRetriesExceededError

from app.celery_app import celery
from app.database import SessionLocal
from app.service import calculate_statistics, update_job


@celery.task(
    bind=True,
    autoretry_for=(ConnectionError,),
    retry_backoff=True,
    retry_backoff_max=60,
    retry_jitter=True,
    max_retries=3,
)
def process_values(
    self,
    job_id: str,
    values: list[float],
    simulate_failure: bool = False,
) -> dict:
    db = SessionLocal()

    try:
        update_job(db, job_id, status="processing")

        if simulate_failure and self.request.retries < 2:
            raise ConnectionError("Simulated transient worker failure")

        result = calculate_statistics(values)
        update_job(db, job_id, status="completed", result=result)
        return result

    except MaxRetriesExceededError as exc:
        update_job(db, job_id, status="failed", error=str(exc))
        raise

    except Exception as exc:
        if not isinstance(exc, ConnectionError):
            update_job(db, job_id, status="failed", error=str(exc))
        raise

    finally:
        db.close()
