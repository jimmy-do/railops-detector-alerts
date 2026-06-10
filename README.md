# RailOps Detector Alerts

RailOps Detector Alerts is a local-first DevOps and Build & Release Engineering portfolio project inspired by rail detector alert operations. Phase 1 builds the detector alert API and alert manager backend that future production runtime, delivery, and operations layers can extend.

The service ingests detector alert events, validates the payload, assigns a route, and returns a deterministic acceptance response. It is intentionally small in this phase so the backend domain behavior is clear before infrastructure is added.

## Why This Exists

This project is designed to grow into a realistic enterprise-style service that demonstrates backend engineering, release engineering, GitOps delivery, observability, and incident/debug workflows. The rail detector alert domain gives the project practical operational behavior without using proprietary company references.

This project starts with backend domain behavior first. Later phases will layer Docker, database persistence, Kubernetes, Helm, Argo CD, CI/CD, observability, and cloud deployment on top. That mirrors professional engineering practice: first define what the service does, then define how it is packaged, deployed, operated, monitored, and recovered.

## Phase 1 Scope

Phase 1 includes:

- FastAPI application setup
- `GET /health`
- `GET /ready`
- `POST /alerts`
- Pydantic request validation
- Enum-backed detector event and severity values
- Deterministic alert routing in a service layer
- Pytest coverage for health, readiness, valid alerts, and validation failures
- Ruff linting configuration

## Not Included Yet

The following are intentionally deferred to later phases:

- Docker and docker-compose
- Kubernetes manifests
- Helm charts
- Argo CD applications
- Terraform
- SQL persistence
- Message queues
- Prometheus and Grafana
- GitHub Actions
- Cloud deployment

## Phase 1 Architecture

```text
app/
  main.py                 FastAPI application factory point
  api/routes.py           Thin HTTP route handlers
  domain/enums.py         Detector event and severity enums
  domain/models.py        Pydantic request and response models
  services/alert_manager.py
                          Deterministic alert routing behavior
tests/test_alerts.py      API and validation tests
```

The API layer accepts HTTP requests and delegates alert processing to `AlertManager`. The domain layer owns the payload schema and validation rules. The service layer owns routing behavior and alert ID generation.

## Local Development

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -U pip
python -m pip install -e ".[dev]"
```

Run lint checks:

```bash
python -m ruff check .
```

Run tests:

```bash
python -m pytest
```

Run the API locally:

```bash
python -m uvicorn app.main:app --reload
```

## Example Requests

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Readiness check:

```bash
curl http://127.0.0.1:8000/ready
```

Create a detector alert:

```bash
curl -X POST http://127.0.0.1:8000/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "detector_id": "DET-1029",
    "track_id": "TRK-7",
    "train_id": "RAIL-8841",
    "event_type": "HOT_WHEEL",
    "severity": "HIGH",
    "temperature_f": 215.7,
    "milepost": 392.4,
    "timestamp": "2026-06-10T21:15:00Z"
  }'
```

Example success response:

```json
{
  "accepted": true,
  "alert_id": "generated-uuid",
  "event_type": "HOT_WHEEL",
  "severity": "HIGH",
  "detector_id": "DET-1029",
  "route": "safety_alert",
  "message": "HOT_WHEEL alert accepted and routed"
}
```

## Supported Detector Events

- `HOT_WHEEL`
- `COLD_WHEEL`
- `DETECTOR_HEARTBEAT`
- `BEARING_OVERHEAT`
- `DRAGGING_EQUIPMENT`

## Supported Severities

- `LOW`
- `MEDIUM`
- `HIGH`
- `CRITICAL`

## Roadmap

See [docs/roadmap.md](docs/roadmap.md) for the planned phases and branch naming convention.
