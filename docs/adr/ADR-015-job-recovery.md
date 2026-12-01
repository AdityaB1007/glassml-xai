# ADR-015 Job reliability and recovery

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Crashes and duplicate delivery create ambiguous outcomes. Related [candidate requirements](../product/requirements.md) are FR-003, NFR-002.

## Proposed decision and rationale

Evaluate persistent jobs, lease fencing, reconciliation and idempotent final publication. Expected benefit is durable recovery with one final report pointer.

## Alternatives

A broker alone needs consistent state. Inline work suits bounded local tasks. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Leases, races and partial writes add complexity.

Mitigation. Compare durable DB claims with transactional outbox and bound retries.

## Verification and reconsideration

Evidence. Inject worker interruption, duplicate delivery and cancel/complete races.

Reconsider when needed. Dispatch contention or recovery goals change.

## Reference

See the [planning context](../testing/strategy.md).
