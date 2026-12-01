# ADR-003 Modular monolith versus microservices

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Different compute, HTTP and failure requirements. Related [candidate requirements](../product/requirements.md) are FR-003, NFR-001.

## Proposed decision and rationale

Start with a local SDK and compare a modular monolith with separately executable workers if hosted. Expected benefit is independent compute scaling and fewer network boundaries.

## Alternatives

Inline HTTP compute shares failures. Microservices improve independent ownership at higher operations cost. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Coupled release cadence.

Mitigation. Define module ownership and extraction triggers.

## Verification and reconsideration

Evidence. Verify dependencies, scaling and fault isolation.

Reconsider when needed. Independent ownership or isolation becomes necessary.

## Reference

See the [planning context](../architecture/overview.md).
