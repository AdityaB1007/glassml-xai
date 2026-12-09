# Data model for SPEC-001

**Status** Approved at [G6](../../docs/roadmap.md#g6-approval). See the [artifact contract](contracts/interfaces.md) for field names and the [G5 domain model](../../docs/architecture/first-local-slice.md#domain-model-and-artifact-flow) for ownership.

| Entity | Identity and relationships | Invariants |
| --- | --- | --- |
| Model revision | Immutable reference attested by the training workflow | Capture the ordered, unique names required by the fitted model. The reference is opaque and stays attached to that fitted revision. |
| Explanation | Model revision, evaluation-data and row references, selected class, and background reference | One probability and baseline, with contributors in fitted feature order. Record environment, explainer configuration and bounds. Preserve the distinction between an explanation and timing evidence. |
| Candidate manifest | Model revision and ordered required feature names | Replays read the manifest as data. Exact input bytes have a separate SHA-256 digest. |
| Timing record | One model revision and cutoff, with a list of named feature observations | Feature names are matched exactly. An observation includes availability in UTC and a source reference. Evaluate ambiguity explicitly if the list has multiple observations for a required feature. |
| Saved check | Rule version and cutoff | Reuse this artifact across distinct candidate revisions whose timing records match the same cutoff. Model identity belongs to the candidate and timing record. |
| Replay report | Three input digests by role, candidate revision and cutoff | Record a verdict and preserve both violations and evidence gaps. Order findings by the fitted feature schema. A detected failure before publication emits a diagnostic. The invocation's exit outcome governs whether CI may consume the report. |

## Lifecycle and evidence flow

1. Investigate a fitted model in the SDK and write its candidate manifest. The explanation is local investigation material.
2. Draft or revalidate timing evidence for the candidate version and cutoff. Save a rule once for that cutoff.
3. Read the inputs, validate binding and evaluate timing in memory. Treat unsupported or malformed envelopes as failed runs. Preserve unusable timing for an identifiable required feature as an evidence gap.
4. Publish a complete report to a fresh destination. Retry with the same input bytes and a new path to compare decision evidence. CI controls artifact publisher and retention permissions.
