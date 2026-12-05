# Preliminary architecture

Status **Proposed**. This is a set of design options for G5. Public schemas, API contracts and deployment design belong to Phase 1.

## Vertical slice architecture

Organize the application around user capabilities such as auditing a model, saving an investigation as a behavioral check, and rerunning that check against a candidate model. Each slice owns its inputs, orchestration, outputs, failure behavior and acceptance tests. A slice spans the entry point, scientific logic and artifact handling it needs. Reusable model adapters, metric implementations and provenance contracts can be shared once their use is clear. Keep the scientific logic usable by both the SDK and CLI.

Start with one narrow, end-to-end pilot path. Supply a supported local model and evaluation data, generate a reproducible finding from a controlled investigation, save one behavioral check, and rerun it against a candidate model through the CLI. Widen coverage in later slices. This gives early evidence about the product workflow and exposes contract and data gaps while the supported cases are still few. The deployment topology remains a separate decision for G5.

## First slice architecture map

The owner [approved this flow at G2](../roadmap.md#g2-approval) for the [v1.0 feasibility trial](../evaluation/feasibility.md#first-leakage-benchmark). The detailed product architecture, module interfaces, and artifact contracts go through G5 and G6 before product implementation.

```mermaid
flowchart TD
    Model["Trusted local decision tree and evaluation row"] --> Explain["Local SDK or CLI: one SHAP explanation"]
    Explain --> Engineer["ML engineer investigates the feature"]
    Engineer --> Timing["Versioned JSON timing record"]
    Engineer --> Saved["Saved feature-availability check"]
    Candidate["Candidate model's required feature names"] --> Verify["CLI replay: match names and check the cutoff"]
    Timing --> Verify
    Saved --> Verify
    Verify --> Report["Evidence report and machine-readable CI outcome"]
    Report --> Gate["Existing CI: allow or block candidate"]
```

The engineer uses SHAP to guide the investigation. On replay, the saved check evaluates the candidate's required features against documented availability at the cutoff. The report preserves the basis for pass, confirmed leakage, or inconclusive outcomes. The investigation runs locally, and replay runs locally or in the engineer's existing CI environment.

## Local workflow and extension points

A trusted Python process adapts fitted estimators and preprocessing, runs explainers and metrics, supports constrained investigations and behavioral checks, and produces versioned reports. The SDK exposes the workflow and the CLI maps its outcomes to human-readable and CI outputs. Apply dependency inversion where an actual replacement or test double is needed. Start with concrete implementations and small interfaces at model prediction, explanation, metric evaluation and artifact boundaries.

The manifest should identify model, preprocessing, data/split and ordered feature schema, positive-class mapping and output space, code and dependencies, metric/explainer parameters and references, runtime/device, seeds, tolerances, lineage and checksums. Compare only compatible runs and preserve original manifests. A future adapter can resolve an MLflow model version and record the resolved identity behind an alias. Promotion and rollback remain controlled through the user's existing infrastructure.

Potential later seams cover PyTorch attribution, scheduled drift checks, and separately defined agent trace/replay evaluation. Reuse provenance and check outcomes where their semantics fit.

## Hosted option

Consider a modular monolith with a stateless HTTP control plane and independently executable CPU and GPU workers. FastAPI, React, PostgreSQL, artifact storage and Redis/Celery are candidates. Begin by comparing a database-backed durable dispatcher with a broker-backed design. Synchronous execution suits the bounded local path. Durable background work would protect hosted request capacity and isolate long-running computation. Microservices add operational and consistency cost and warrant reconsideration only if isolation, ownership or scaling constraints emerge.

API concurrency covers parsing, authorization and I/O. Use bounded database pools, indexes guided by query plans, and short transactions. Independently cap queued and running jobs by cost class and project. Specify backpressure, rate limits, quotas and admission-aware retries. Evaluate multiple API replicas behind a load balancer independently of worker counts. Start GPU evaluation with one active computation, bounded batches, a VRAM budget and explicit fallback rules. Defer shared result caching until profiling justifies it. Include immutable fingerprints, tenant boundaries and deletion requirements in cache design.

Job design should cover a persistent state machine, leases, timeouts, heartbeats, retry/backoff, cancellation, reconciliation and failure reporting. Use project-scoped idempotency keys and reject mismatched replay payloads. Publish an immutable artifact with verified digest, then atomically select one final report pointer with a database uniqueness invariant or equivalent. Fence stale workers, bound orphan retention and specify which state wins a cancel/complete race. Compare a transactionally written outbox and durable database claims when separating state and dispatch. Duplicate execution may occur. Instrument request, queue, compute and publication stages, and distinguish availability of the control plane from worker throughput.

## Trust boundary and open design

User-owned models run locally. A future service accepts only explicitly authorized results or trusted controlled workloads. Establish project-scoped auth, resource ownership, secrets, audit events, encryption, data minimization, artifact download privileges, retention/deletion and observability redaction. Shared workers must reject arbitrary untrusted pickle and joblib. Inspect authorization on metadata and artifact reads, writes and deletes. Consider threats from executable artifacts, malicious uploads, resource exhaustion and sensitive attribution, prediction or trace data. Decide identity model, privacy of cohort outputs, data residency needs, retention and failure recovery during threat modeling.

Native Windows is the candidate local CPU workflow. WSL2/Linux compatibility is a feasibility question for workers, profiling and packaging. Use small datasets, cap CPU threads and RAM, and budget storage for environments and artifacts on the laptop. Confirm platform and accelerator package compatibility before choosing builds. Define portable contracts so later capacity is independent of the laptop. See [feasibility](../evaluation/feasibility.md) and [ADR register](../adr/README.md).

## Technology evaluation

For each retained candidate record functional and scientific fit, pinned-version Windows/WSL2 and hardware support, maintenance, license, security exposure, integration cost, performance, resource use and alternatives before adopting it.

| Area | Candidates and decision trigger |
| --- | --- |
| Language and data | Python first. Evaluate SQL and TypeScript when storage or UI arrives and CUDA C++ only for a measured hotspot. Compare NumPy/Pandas with Polars/DuckDB when memory or query work warrants it. Compare SciPy/Statsmodels for supported statistical methods and Matplotlib/Seaborn/Plotly for reporting. |
| Models and XAI | Evaluate scikit-learn, XGBoost, SHAP, and appropriate OpenXAI comparisons first. LightGBM, Optuna, LIME, InterpretML, DiCE, Quantus, Captum, PyTorch, CuPy and profiling tools each need an evaluated use case. |
| Service and storage | Compare local files or SQLite, Parquet and schema validation such as Pandera before PostgreSQL and S3-compatible storage. Assess FastAPI/Pydantic, SQLAlchemy/Alembic and React/Plotly when those boundaries are needed. Compare database dispatch with Redis/Celery. |
| MLOps and operations | Compare file manifests and CI to MLflow, Prefect or Evidently integrations. Add OpenTelemetry and consider Prometheus/Grafana when operational signals need external collection. Evaluate OpenInference and LangGraph for future agent work only. |
| Verification and packaging | Consider Pytest, Ruff, mypy and pre-commit as complexity warrants. Evaluate Locust for service load and Playwright for browser behavior. Compare native scripts with Docker/Compose and GitHub Actions when runtime and CI needs are clear. |
| Distributed infrastructure | Defer Kubernetes, Kafka, distributed training and full microservices until accepted evidence and ADRs justify them. |
