# ADR-014 Caching and invalidation

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Repeat work may cost resources and stale results undermine audits. Related [candidate requirements](../product/requirements.md) are NFR-001, NFR-003, SR-002.

## Proposed decision and rationale

Defer shared caching pending profiling and prefer immutable project-scoped fingerprints if introduced. Expected benefit is simple initial behavior.

## Alternatives

No cache avoids invalidation complexity. TTL alone may preserve incompatible or unauthorized data. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Repeated work costs compute.

Mitigation. Separate idempotency and caching and cover deletion.

## Verification and reconsideration

Evidence. Profile repeat rate and test changed configurations and access.

Reconsider when needed. Duplicate workloads materially affect cost or latency.

## Reference

See the [planning context](../architecture/overview.md).
