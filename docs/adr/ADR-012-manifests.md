# ADR-012 Reproducibility and evaluation manifests

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Reruns need comparable identities and conditions. Related [candidate requirements](../product/requirements.md) are FR-002, NFR-003, MLR-001.

## Proposed decision and rationale

Use a versioned manifest with immutable identities, environment and tolerances. Expected benefit is auditable reruns.

## Alternatives

Free-text reports are hard to replay. Full packaging adds data exposure and storage cost. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Manifest migration effort.

Mitigation. Version fields and redact sensitive content.

## Verification and reconsideration

Evidence. Independently reproduce a report and reject incompatible comparisons.

Reconsider when needed. Upgrades break eligible comparisons.

## Reference

See the [planning context](../architecture/overview.md).
