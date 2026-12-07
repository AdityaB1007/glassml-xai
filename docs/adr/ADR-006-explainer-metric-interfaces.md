# ADR-006 Explainer and metric interfaces

Date 2026-12-01 · Status **Accepted for the first local slice** at [G5](../roadmap.md#g5-approval) on 2026-12-08. See the [accepted slice design](../architecture/first-local-slice.md#g5-review-scope) for scope.

## Context and drivers

Scientific context varies by capability. Related [candidate requirements](../product/requirements.md) are FR-001, SCI-001.

## Proposed decision and rationale

Separate explainer and metric contracts and declare schema, reference, perturbation and output capabilities. Expected benefit is independent scientific validation.

The owner confirmed the first-slice design basis on 2026-12-08. Explain the predicted probability of a class explicitly selected by the caller from the fitted classifier's classes. Use the class label to resolve the probability output. This keeps the scientific meaning stable when the class ordering differs between candidates.

## Alternatives

A one-off pipeline is simpler initially. A unified plugin interface can conflate the two concerns. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Additional metadata.

Mitigation. Require only fields used by approved methods.

## Verification and reconsideration

Evidence. Verify hand-calculated fixtures and capability rejection.

Reconsider when needed. A new modality invalidates shared semantics.

## Reference

See the [planning context](../evaluation/feasibility.md).
