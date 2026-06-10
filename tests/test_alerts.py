from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def valid_alert_payload() -> dict[str, object]:
    return {
        "detector_id": "DET-1029",
        "track_id": "TRK-7",
        "train_id": "RAIL-8841",
        "event_type": "HOT_WHEEL",
        "severity": "HIGH",
        "temperature_f": 215.7,
        "milepost": 392.4,
        "timestamp": "2026-06-10T21:15:00Z",
    }


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "railops-detector-alerts",
        "version": "0.1.0",
    }


def test_ready_returns_ready() -> None:
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "dependencies": {
            "database": "not_configured",
            "message_queue": "not_configured",
        },
    }


def test_alerts_accepts_valid_hot_wheel_event() -> None:
    response = client.post("/alerts", json=valid_alert_payload())

    assert response.status_code == 202
    body = response.json()
    assert body["accepted"] is True
    assert UUID(body["alert_id"])
    assert body["event_type"] == "HOT_WHEEL"
    assert body["severity"] == "HIGH"
    assert body["detector_id"] == "DET-1029"
    assert body["route"] == "safety_alert"
    assert body["message"] == "HOT_WHEEL alert accepted and routed"


def test_alerts_accepts_detector_heartbeat_without_temperature() -> None:
    payload = valid_alert_payload()
    payload["event_type"] = "DETECTOR_HEARTBEAT"
    payload["severity"] = "LOW"
    del payload["temperature_f"]

    response = client.post("/alerts", json=payload)

    assert response.status_code == 202
    body = response.json()
    assert body["event_type"] == "DETECTOR_HEARTBEAT"
    assert body["route"] == "heartbeat"
    assert body["message"] == "DETECTOR_HEARTBEAT alert accepted and routed"


def test_alerts_rejects_invalid_event_type() -> None:
    payload = valid_alert_payload()
    payload["event_type"] = "BROKEN_RAIL"

    response = client.post("/alerts", json=payload)

    assert response.status_code == 422


def test_alerts_rejects_invalid_severity() -> None:
    payload = valid_alert_payload()
    payload["severity"] = "URGENT"

    response = client.post("/alerts", json=payload)

    assert response.status_code == 422


def test_alerts_rejects_missing_required_field() -> None:
    payload = valid_alert_payload()
    del payload["detector_id"]

    response = client.post("/alerts", json=payload)

    assert response.status_code == 422


def test_alerts_rejects_negative_milepost() -> None:
    payload = valid_alert_payload()
    payload["milepost"] = -1.0

    response = client.post("/alerts", json=payload)

    assert response.status_code == 422
