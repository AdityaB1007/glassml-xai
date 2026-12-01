# ADR-011 MLflow and model lifecycle management

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Existing registry and pipeline integration. Related [candidate requirements](../product/requirements.md) are FR-002, MLR-001.

## Proposed decision and rationale

Use immutable local references and consider an MLflow adapter after pilot review. Expected benefit is no registry migration during the pilot.

## Alternatives

Mandatory MLflow adds service dependency. A new registry duplicates infrastructure. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Delayed live integration.

Mitigation. Retain provenance and resolve aliases to recorded model versions.

## Verification and reconsideration

Evidence. Verify candidate comparison, promotion evidence and rollback identities.

Reconsider when needed. Users require live registry workflow to adopt the product.

## Reference

See the [planning context](../architecture/overview.md).
