# Kubernetes deployment notes

This starter repo ships Docker Compose for local/dev. For enterprise rollout, convert services to Helm charts or Kustomize and connect to managed services:

- Managed Redis
- Managed PostgreSQL
- Managed vector DB or Chroma/Milvus/Qdrant cluster
- Enterprise secret manager
- Central logging and observability

Do not run Codex agents with broad filesystem permissions. Mount only the target repository workspace and artifact directory.
