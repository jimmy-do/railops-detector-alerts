# RailOps Detector Alerts Roadmap

RailOps Detector Alerts is designed as a local-first DevOps and Build & Release Engineering portfolio project. Each phase adds one production concern at a time so the project grows like a real service instead of starting with infrastructure before the application behavior is clear.

## Planned Branches

- Phase 1: `feature/alert-manager`
- Phase 2: `feature/alert-storage`
- Phase 3: `feature/containerized-runtime`
- Phase 4: `feature/kubernetes-helm`
- Phase 5: `feature/argocd-gitops`
- Phase 6: `feature/cicd-observability`
- Phase 7: `feature/aws-cloud-deployment`

## Phase 1 - Alert Manager Foundation

- FastAPI service
- Alert payload validation
- Alert routing/processing
- Health/readiness endpoints
- Tests

## Phase 2 - Alert Storage and Failed-Message Handling

- Add PostgreSQL
- Store accepted detector alerts
- Store rejected/failed events
- Add event status model
- Add replay/reprocess workflow
- Add operational queries useful for production support

## Phase 3 - Containerization and Local Runtime

- Add Dockerfile
- Add docker-compose for API + PostgreSQL
- Add environment variable config
- Add container healthchecks
- Prepare local developer workflow

## Phase 4 - Kubernetes and Helm

- Add Helm chart
- Add Deployment, Service, ConfigMap, Secret pattern
- Add probes, resources, security context
- Add local kind deployment path
- Keep values-local.yaml separate from future values-prod.yaml

## Phase 5 - Argo CD GitOps

- Add Argo CD Application
- Argo CD deploys Helm chart from Git
- Separate local and prod values
- Avoid manual kubectl/helm deploys where possible
- Use Git as desired state

## Phase 6 - CI/CD, Observability, and Incident Workflows

- Add structured logging
- Add Prometheus metrics
- Add Grafana dashboard
- Add alert rules
- Add GitHub Actions CI
- Add release workflow
- Add incident runbooks
- Add common debug commands with kubectl/K9s

## Phase 7 - Optional AWS Cloud Deployment

- EKS for Kubernetes runtime
- ECR for container images
- RDS PostgreSQL for persistence
- AWS Secrets Manager for secrets
- IAM/OIDC/IRSA for secure access
- GitHub Actions OIDC for Terraform/cloud authentication
- Argo CD on EKS for GitOps deployment

Phase 7 is optional. The local-first portfolio story is complete without cloud deployment; AWS can be added later when the project needs a cloud operations track.
