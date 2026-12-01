# ADR-018 Deployment architecture

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Limited laptop resources and worker compatibility. Related [candidate requirements](../product/requirements.md) are FR-003, NFR-001, SR-002, GPU-001.

## Proposed decision and rationale

Use native Windows for the CPU pilot and evaluate Linux or WSL2 parity for hosting. Expected benefit is light local footprint and future capacity flexibility.

## Alternatives

Native services reduce setup but may limit package support. Containers improve parity at memory and disk cost. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Later integration work.

Mitigation. Pin OS and runtime profiles and check candidate builds.

## Verification and reconsideration

Evidence. Confirm portability under approved environments.

Reconsider when needed. Chosen worker or CI platform requires a new topology.

## Reference

See the [planning context](../architecture/overview.md).
