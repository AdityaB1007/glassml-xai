# ADR-013 Concurrency and workload admission control

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Client count and execution capacity differ. Related [candidate requirements](../product/requirements.md) are FR-003, NFR-001, SR-002.

## Proposed decision and rationale

Evaluate per-project admission, rate and compute slot limits with explicit backpressure. Expected benefit is predictable occupancy and fairness.

## Alternatives

Unbounded queues hide overload. A global cap can favor a single busy project. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Cost estimation and tuning complexity.

Mitigation. Emit queue and rejection metrics and define retry behavior.

## Verification and reconsideration

Evidence. Run mixed traffic, saturation and isolation tests.

Reconsider when needed. Observed workload classes defeat fairness or latency goals.

## Reference

See the [planning context](../testing/strategy.md).
