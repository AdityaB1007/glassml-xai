# ADR-019 Testing strategy

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Software, statistical and capacity claims need different evidence. Related [candidate requirements](../product/requirements.md) are NFR-001, NFR-002, SR-002, SCI-002.

## Proposed decision and rationale

Layer fast tests with bounded scientific, security, capacity and fault verification. Expected benefit is evidence appropriate to each claim.

## Alternatives

Unit-only misses workflow risk. End-to-end-only makes failures harder to localize. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Slow suites and controlled fixture costs.

Mitigation. Tier checks and record reproducible evidence.

## Verification and reconsideration

Evidence. Map controls and tests to acceptance criteria and review failures.

Reconsider when needed. Flakiness or run cost undermines feedback.

## Reference

See the [planning context](../testing/strategy.md).
