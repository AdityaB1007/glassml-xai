# ADR-012 Reproducibility and evaluation manifests

Date 2026-12-01 · Status **Accepted for the first local slice** at [G5](../roadmap.md#g5-approval) on 2026-12-08. See the [accepted slice design](../architecture/first-local-slice.md#g5-review-scope) for scope.

## Context and drivers

Reruns need comparable identities and conditions. Related [candidate requirements](../product/requirements.md) are FR-002, NFR-003, MLR-001.

## Proposed decision and rationale

Use a versioned manifest with immutable identities, environment and tolerances. Expected benefit is auditable reruns.

The owner confirmed the first-slice design basis on 2026-12-08. Use the immutable model version reference supplied by the training workflow and record the extracted required feature schema in the candidate manifest. Record check input artifact digests for each replay. The training workflow is responsible for the model version's identity. An input digest identifies artifact bytes and supports repeatability checks.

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
