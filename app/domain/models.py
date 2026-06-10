from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.domain.enums import AlertSeverity, DetectorEventType


class DetectorAlert(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    detector_id: str = Field(min_length=1)
    track_id: str = Field(min_length=1)
    train_id: str = Field(min_length=1)
    event_type: DetectorEventType
    severity: AlertSeverity
    temperature_f: float | None = None
    milepost: float = Field(gt=0)
    timestamp: datetime

    @field_validator("timestamp")
    @classmethod
    def timestamp_must_be_timezone_aware(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("timestamp must include timezone information")
        return value


class AlertProcessResult(BaseModel):
    accepted: bool
    alert_id: UUID
    event_type: DetectorEventType
    severity: AlertSeverity
    detector_id: str
    route: str
    message: str


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    version: str


class ReadinessDependencies(BaseModel):
    database: Literal["not_configured"]
    message_queue: Literal["not_configured"]


class ReadinessResponse(BaseModel):
    status: Literal["ready"]
    dependencies: ReadinessDependencies
