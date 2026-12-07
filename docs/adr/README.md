# Architecture decision register

Use the [ADR template](template.md) for material dependencies, contract and trust boundaries, and significant changes in system behavior. Compare viable alternatives against explicit drivers. Distinguish design reasoning, documentation evidence and measured results.

Entries begin Proposed. The project owner accepts or rejects a specific revision at G5 or the applicable reopened gate. Record reviewer, date, approval evidence and rationale. A Deprecated record remains available when its guidance no longer applies. Superseded records link to their accepted replacements, which link back to preserve history. Review impacts on requirements, contracts, tests and plans before acceptance.

| Record | Status | Related requirements |
| --- | --- | --- |
| [ADR-001 Spec-Driven Development](ADR-001-spec-driven-development.md) | Proposed | BR-001 |
| [ADR-002 Repository and documentation governance](ADR-002-repository-governance.md) | Proposed | BR-001, MLR-001 |
| [ADR-003 Modular monolith versus microservices](ADR-003-modularity.md) | Proposed | FR-003, NFR-001 |
| [ADR-004 Synchronous versus asynchronous evaluation](ADR-004-async-evaluation.md) | Accepted (first local slice) | FR-001, FR-003, NFR-001 |
| [ADR-005 Model adapter architecture](ADR-005-model-adapters.md) | Accepted (first local slice) | FR-001, MLR-001 |
| [ADR-006 Explainer and metric interfaces](ADR-006-explainer-metric-interfaces.md) | Accepted (first local slice) | FR-001, SCI-001 |
| [ADR-007 Trusted local model execution](ADR-007-trusted-execution.md) | Accepted (first local slice) | SR-001, SR-002 |
| [ADR-008 Database and artifact storage](ADR-008-storage.md) | Accepted (first local slice) | FR-002, FR-003, NFR-002, SR-002 |
| [ADR-009 CPU/GPU workload scheduling](ADR-009-compute-scheduling.md) | Proposed | FR-003, GPU-001 |
| [ADR-010 Explanation reliability methodology](ADR-010-scientific-method.md) | Proposed | SCI-001, SCI-002, NFR-003 |
| [ADR-011 MLflow and model lifecycle management](ADR-011-model-lifecycle.md) | Proposed | FR-002, MLR-001 |
| [ADR-012 Reproducibility and evaluation manifests](ADR-012-manifests.md) | Accepted (first local slice) | FR-002, NFR-003, MLR-001 |
| [ADR-013 Concurrency and workload admission control](ADR-013-admission.md) | Proposed | FR-003, NFR-001, SR-002 |
| [ADR-014 Caching and invalidation](ADR-014-cache.md) | Proposed | NFR-001, NFR-003, SR-002 |
| [ADR-015 Job reliability and recovery](ADR-015-job-recovery.md) | Proposed | FR-003, NFR-002 |
| [ADR-016 Authentication and project isolation](ADR-016-project-isolation.md) | Proposed | SR-001, SR-002 |
| [ADR-017 Observability](ADR-017-observability.md) | Proposed | FR-003, NFR-001, NFR-002, SR-002 |
| [ADR-018 Deployment architecture](ADR-018-deployment.md) | Proposed | FR-003, NFR-001, SR-002, GPU-001 |
| [ADR-019 Testing strategy](ADR-019-testing.md) | Proposed | NFR-001, NFR-002, SR-002, SCI-002 |
| [ADR-020 Dependency management](ADR-020-dependencies.md) | Proposed | SR-001, MLR-001, GPU-001 |
