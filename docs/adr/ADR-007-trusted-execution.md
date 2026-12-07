# ADR-007 Trusted local model execution

Date 2026-12-01 · Status **Accepted for the first local slice** at [G5](../roadmap.md#g5-approval) on 2026-12-08. See the [accepted slice design](../architecture/first-local-slice.md#g5-review-scope) for scope.

## Context and drivers

Uploaded models and samples can be sensitive or executable. Related [candidate requirements](../product/requirements.md) are SR-001, SR-002.

## Proposed decision and rationale

Execute user-owned models locally and transfer only explicitly authorized results. Expected benefit is smaller remote trust boundary.

The owner confirmed the first-slice design basis on 2026-12-08. The engineer passes an already-fitted model to the SDK in the engineer's Python process. The CLI saves and replays timing checks from artifacts. This keeps model loading in the engineer's workflow and permits CI execution with the check inputs alone.

## Alternatives

Restricted interchange formats require validation. Sandboxing untrusted execution adds operational and security cost. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Delayed shared execution.

Mitigation. Reject arbitrary untrusted pickle and joblib in shared backends and audit export authorization.

## Verification and reconsideration

Evidence. Review threat model and unauthorized export and artifact handling tests.

Reconsider when needed. A secure hosted execution requirement is approved.

## Reference

See the [planning context](../architecture/overview.md).
