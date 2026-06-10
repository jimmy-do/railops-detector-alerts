from fastapi import APIRouter, status

from app.domain.models import (
    AlertProcessResult,
    DetectorAlert,
    HealthResponse,
    ReadinessDependencies,
    ReadinessResponse,
)
from app.services.alert_manager import AlertManager

router = APIRouter()
alert_manager = AlertManager()


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="railops-detector-alerts",
        version="0.1.0",
    )


@router.get("/ready", response_model=ReadinessResponse)
def readiness_check() -> ReadinessResponse:
    return ReadinessResponse(
        status="ready",
        dependencies=ReadinessDependencies(
            database="not_configured",
            message_queue="not_configured",
        ),
    )


@router.post(
    "/alerts",
    response_model=AlertProcessResult,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_alert(alert: DetectorAlert) -> AlertProcessResult:
    return alert_manager.process_alert(alert)
