# ADR-008 Database and artifact storage

Date 2026-12-01 · Status **Accepted for the first local slice** at [G5](../roadmap.md#g5-approval) on 2026-12-08. See the [accepted slice design](../architecture/first-local-slice.md#g5-review-scope) for scope.

## Context and drivers

Reports need integrity, access control and portable storage. Related [candidate requirements](../product/requirements.md) are FR-002, FR-003, NFR-002, SR-002.

## Proposed decision and rationale

Start with versioned local files and evaluate relational metadata plus immutable blobs for hosting. Expected benefit is portable pilot and clear hosted consistency boundary.

## Alternatives

SQLite helps local indexing. DB BLOBs simplify atomicity at small scale but complicate growth. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Cross-store recovery work.

Mitigation. Use verified digests, atomic final pointers and orphan cleanup.

## Verification and reconsideration

Evidence. Test partial publication, delete, replay and scoped reads.

Reconsider when needed. Report size or query and retention needs change.

## Reference

See the [planning context](../architecture/overview.md).
