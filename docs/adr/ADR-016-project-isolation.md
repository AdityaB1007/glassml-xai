# ADR-016 Authentication and project isolation

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Shared metadata and artifacts require tenant boundaries. Related [candidate requirements](../product/requirements.md) are SR-001, SR-002.

## Proposed decision and rationale

Authorize project resources at API, data and artifact boundaries if hosting is adopted. Expected benefit is auditable ownership and permissions.

## Alternatives

Dedicated instances increase isolation and operating overhead. A shared identity cannot establish user ownership. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Additional policy and test surface.

Mitigation. Use least privilege, scoped download grants and access logging.

## Verification and reconsideration

Evidence. Test cross-project actions, revoked access and deletion.

Reconsider when needed. Compliance or data residency requirements change.

## Reference

See the [planning context](../architecture/overview.md).
