from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class JobCreate(BaseModel):
    values: list[float] = Field(min_length=1, max_length=10_000)
    simulate_failure: bool = False


class JobResponse(BaseModel):
    id: str
    status: str
    result: dict | None = None
    error: str | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
