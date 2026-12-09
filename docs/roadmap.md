# Roadmap and approval gates

This sequencing is a proposal. Use the gate record below as the source of approval status.

| Phase | Dependencies | Proposed deliverables |
| --- | --- | --- |
| 0A Initialization | Current authorization | Local Git, verified official integration when available, constitution draft, governance, planning and review |
| 0B Product planning | G0 | Problem, personas, measurable workflow outcomes, requirements and proposed MVP |
| 0C Feasibility specification | G1 | Versioned research, competitor, usability, scientific, GPU and architecture protocols |
| 0D Feasibility execution | G2 and explicit G3 | Approved experiments, reproducible evidence and a decision review |
| 1 Detailed design | G4 | Domain model, HLD, foundational LLD, data design, threat model, contracts, concurrency/recovery design and ADRs |
| 2 First local workflow slice | G5, then G6/G7 for the slice | One supported model from local input through audit, controlled investigation, saved check, and candidate rerun through the CLI. Include schema validation, manifest lineage and acceptance evidence. |
| 3 Scientific workflow extensions | Phase 2 evidence and G6/G7 per slice | Expand the audit workflow with approved metrics, statistical controls and reproducible evidence. |
| 4 Investigation and CI extensions | Applicable prior evidence and G6/G7 per slice | Expand cohort analysis, model comparisons and regression checks through supported SDK, CLI, and CI workflows. |
| 5 Backend and workers | Pilot decision and G6/G7 | Conditional persistence, auth, project isolation, status and durable jobs with load and recovery verification |
| 6 User-facing application | Phase 5 contracts and G6/G7 | Conditional web workflow, accessibility and end-to-end verification |
| 7 MLOps and operational hardening | Proven workflow and G6/G7 | Registry integration, promotion/rollback, observability and operational readiness if warranted |
| 8 Deep learning and advanced CUDA | Separate specifications and authorization | Measured neural-network attribution and GPU paths |
| 9 Continuous monitoring | Separate specifications and authorization | Scheduled data, performance and explanation monitoring |
| 10 Agent reliability | Separate specifications and authorization | Trace-based investigation, replay and behavioral checks based on observable evidence |

Plan increments using [vertical slices](architecture/overview.md#vertical-slice-architecture). Scientific controls, security review, regression tests, lineage and resource budgets start with the first applicable increment. Later hardening expands these practices as the deployment and evidence warrant.

## Approval record

| Gate | Review artifact and completion condition | Status |
| --- | --- | --- |
| G0 Constitution and governance | Owner approves a named revision of the constitution, AGENTS instructions, governance and tooling disposition | [Approved 2026-12-01](#g0-approval) |
| G1 Product and MVP | Owner approves personas, workflow, scope, exclusions and product objectives | [Approved 2026-12-02](#g1-approval) |
| G2 Requirements and feasibility protocol | Approve baseline IDs and protocols with controls, workload, resources, thresholds, privacy and evidence criteria | [Approved 2026-12-05](#g2-approval) |
| G3 Feasibility authorization | Owner explicitly authorizes bounded experiments, tools, datasets, environment and cost | [Approved 2026-12-05](#g3-approval) |
| G4 Feasibility evidence | Review artifacts, uncertainty, false alarms and comparative evidence. Record proceed, narrow, stop or repeat | [Approved 2026-12-07 for the first local slice](#g4-approval) |
| G5 Architecture and foundational ADRs | Approve design, threat boundaries, contracts to develop, and named ADR revisions | [Approved 2026-12-08 for the first local slice](#g5-approval) |
| G6 Feature readiness | Approve clarified spec, plan, contracts, acceptance tests, tasks and consistency review | [Approved 2026-12-09 for SPEC-001](#g6-approval) |
| G7 Implementation authorization | Owner explicitly authorizes a feature scope and the agreed readiness revision | [Authorized 2026-12-09 for SPEC-001](#g7-authorization) |

For each approval record owner, date, artifact revision, decision and limits. Later gates require their own records. Adopt material changes through [traceability and change control](engineering/traceability.md).

### G0 approval

The project owner explicitly approved G0 in the project conversation on 2026-12-01. The approval covers [constitution v0.1.0](../.specify/memory/constitution.md), the [repository instructions](../AGENTS.md) including the clarification rule, this approval process, and the [verified tooling setup](status.md#official-spec-kit-setup), using Spec Kit v1.4.5 with Codex and Python scripts.

This approval authorizes Phase 0B product planning. Product scope, feasibility work, architecture decisions and implementation require their respective approvals.

### G1 approval

The project owner explicitly approved G1 in the project conversation on 2026-12-02. The approval covers the [product vision](product/vision.md) and [MVP scope](product/mvp.md) reviewed at commit `bf5fa31eea7da1b4367857d60efa112e7627e545`, including the pilot persona, first vertical slice, CI outcomes, success criteria and deferred capabilities.

This approval authorizes Phase 0C requirements and feasibility planning. G2 approves the written protocol. G3 separately authorizes experiment execution.

### G2 approval

The project owner explicitly approved the G2 package on 2026-12-05. The approved revision consists of the [v1.0 feasibility protocol](evaluation/feasibility.md), the [trial requirements baseline and six evidence checks](product/requirements.md#g2-requirements-baseline), and the [first slice architecture map for the feasibility trial](architecture/overview.md#first-slice-architecture-map).

The approval covers the protocol and review criteria for one fixed synthetic CPU trial. G3 separately authorizes prototype construction, isolated dependency setup, and trial execution within the protocol's limits. G4 reviews the resulting evidence before detailed product design at G5.

### G3 approval

The project owner explicitly authorized execution of the [v1.0 feasibility protocol](evaluation/feasibility.md) on 2026-12-05. The authorization covers the disposable local CLI, isolated Python 3.11.9 x64 Windows setup using binary wheels, the fixed synthetic CPU trial, and the owner's manual comparison. The limits are zero cost, 2 GiB for the environment and cache, 100 MiB for run artifacts, and ten minutes for the automated benchmark. Keep the prototype and raw evidence local. G4 reviews the evidence and requires a separate decision before detailed product design.

### G4 review scope

On 2026-12-07, the project owner deferred the hands-on comparison (TEST-006 in the [requirements baseline](product/requirements.md#g2-requirements-baseline)). The review covers TEST-001 through TEST-005 for the fixed synthetic CPU trial. The [manual comparison protocol](evaluation/feasibility.md#manual-baseline-comparison) remains available for later execution. Engineer effort and comparative workflow value remain open.

### G4 approval

On 2026-12-07, the project owner approved the bounded evidence review and authorized Phase 1 detailed design for the first local SDK/CLI prediction-time leakage slice. The reviewed scope was recorded at commit `105544f9e1690a2ab8ba5a86d0a38a08100e68ab` under [protocol v1.0](evaluation/feasibility.md). The approval is for this synthetic correctness and reproducibility review. TEST-006 remains deferred, and generalization remains open.

### G5 approval

On 2026-12-08, the project owner approved the [first local SDK/CLI slice design](architecture/first-local-slice.md) and its local trust boundary, synchronous execution, fresh report handling, and lightweight Windows/Linux CI replay. The decision covers the local-slice portions of ADR-004, ADR-005, ADR-006, ADR-007, ADR-008, and ADR-012, as recorded in the [ADR register](adr/README.md).

G6 defines and reviews the feature specification, plan, contracts, acceptance tests and tasks. Application implementation requires explicit G7 authorization.

### G6 approval

On 2026-12-09, the project owner approved the readiness baseline for [SPEC-001](../specs/001-prediction-time-leakage/spec.md). It includes the [implementation plan](../specs/001-prediction-time-leakage/plan.md), [SDK and CLI contracts](../specs/001-prediction-time-leakage/contracts/interfaces.md), [acceptance guide](../specs/001-prediction-time-leakage/quickstart.md), and [task traceability](../specs/001-prediction-time-leakage/tasks.md#traceability).

The approved verification profile uses CPython 3.11.18. Linux replay verification uses the standard GitHub Actions `ubuntu-24.04` x64 runner and synthetic fixtures, with a filesystem check before counting publication results. Implementation requires G7. Publishing and running the workflow require separate authorization.

### G7 authorization

On 2026-12-09, the project owner authorized local implementation and verification of [SPEC-001](../specs/001-prediction-time-leakage/spec.md) under the G6 baseline at commit `82935129d99b0e91df890b1ce7149636b3624195`. The scope includes project-local runtime and dependency preflight, the SDK and CLI, and the planned tests. Workflow publication and execution require separate authorization.
