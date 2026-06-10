from uuid import uuid4

from app.domain.enums import DetectorEventType
from app.domain.models import AlertProcessResult, DetectorAlert

ALERT_ROUTES: dict[DetectorEventType, str] = {
    DetectorEventType.DETECTOR_HEARTBEAT: "heartbeat",
    DetectorEventType.HOT_WHEEL: "safety_alert",
    DetectorEventType.COLD_WHEEL: "safety_alert",
    DetectorEventType.BEARING_OVERHEAT: "safety_alert",
    DetectorEventType.DRAGGING_EQUIPMENT: "equipment_alert",
}


class AlertManager:
    def process_alert(self, alert: DetectorAlert) -> AlertProcessResult:
        route = ALERT_ROUTES[alert.event_type]

        return AlertProcessResult(
            accepted=True,
            alert_id=uuid4(),
            event_type=alert.event_type,
            severity=alert.severity,
            detector_id=alert.detector_id,
            route=route,
            message=f"{alert.event_type.value} alert accepted and routed",
        )
