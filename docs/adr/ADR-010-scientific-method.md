# ADR-010 Explanation reliability methodology

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Metrics depend on output, baselines and perturbations. Related [candidate requirements](../product/requirements.md) are SCI-001, SCI-002, NFR-003.

## Proposed decision and rationale

For the proposed scientific evaluation work, consider repeatability and one faithfulness proxy validated against paired clean and defective controls. Expected benefit is clear assumptions and false-alert estimates. The [first product slice](../product/mvp.md) uses local attribution to support investigation and bases the CI result on documented feature availability.

## Alternatives

An exploratory metric suite costs more to maintain. Composite trust scores are scientifically unsuitable. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Limited method and defect coverage.

Mitigation. Support inconclusive outcomes and prespecified thresholds.

## Verification and reconsideration

Evidence. Inspect metric recreation, uncertainty, sensitivity and false alarms.

Reconsider when needed. Control results or applicability fail the approved criteria.

## Reference

See the [planning context](../evaluation/feasibility.md).
