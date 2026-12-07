# ADR-005 Model adapter architecture

Date 2026-12-01 · Status **Accepted for the first local slice** at [G5](../roadmap.md#g5-approval) on 2026-12-08. See the [accepted slice design](../architecture/first-local-slice.md#g5-review-scope) for scope.

## Context and drivers

Prediction and preprocessing vary by model. Related [candidate requirements](../product/requirements.md) are FR-001, MLR-001.

## Proposed decision and rationale

Use a narrow adapter for one estimator with declared class, schema and output semantics. Expected benefit is explicit support boundaries.

The owner confirmed the first-slice design basis on 2026-12-08. Support a fitted binary scikit-learn `DecisionTreeClassifier` with named tabular inputs. Use the fitted input schema to capture the candidate's required feature names. Provide the selected class and output semantics through [ADR-006](ADR-006-explainer-metric-interfaces.md). Pipeline and unnamed-input support require later design review.

## Alternatives

Direct calls reduce code. A generic plugin ABI increases compatibility work. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Limited estimator and pipeline coverage.

Mitigation. Report unsupported inputs and defer plugin discovery.

## Verification and reconsideration

Evidence. Test reordered classes, preprocessing and unsupported shapes.

Reconsider when needed. A second adapter exposes a real contract gap.

## Reference

See the [planning context](../architecture/overview.md).
