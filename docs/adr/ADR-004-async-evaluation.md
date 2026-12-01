# ADR-004 Synchronous versus asynchronous evaluation

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Long evaluations can consume request capacity. Related [candidate requirements](../product/requirements.md) are FR-001, FR-003, NFR-001.

## Proposed decision and rationale

Use bounded synchronous local execution and durable async jobs if hosted. Expected benefit is responsive hosted control plane.

## Alternatives

Inline HTTP is simple for small jobs. In-memory jobs lose state at restart. This assessment is preliminary.

## Consequences and mitigation

Trade-off. More job state and recovery cases.

Mitigation. Bound capacity and document cancellation semantics.

## Verification and reconsideration

Evidence. Measure submit and poll and exercise interruption.

Reconsider when needed. Interactive or computation requirements materially change.

## Reference

See the [planning context](../testing/strategy.md).
