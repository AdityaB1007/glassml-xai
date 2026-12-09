# Acceptance guide for SPEC-001

**Status** Approved at [G6](../../docs/roadmap.md#g6-approval). Run after implementation is authorized and the planned commands exist. This guide uses independent fixture expectations from [the G3 protocol](../../docs/evaluation/feasibility.md#first-leakage-benchmark).

## Prepare the validation environments

- Use the approved [runtime profiles](research.md#reference-runtime-profiles). Run a separate core-only replay installation on both Windows and Linux. Record the runtime, filesystem, dependency lock and input hashes. Follow the [GitHub Actions verification plan](research.md#linux-verification-route) after publication and execution are authorized.
- Build the local distribution from the approved source. Install it with the investigation extra only in the investigation environment. Confirm the core-only environments contain no investigation packages. Run the acceptance suite from those environments when G7 permits the work.
- Use the paired synthetic tree specification and its ordered split. Keep all runs and their diagnostics in ignored local evidence or an explicitly authorized CI environment.

## Replay the saved rule

Use the SDK to create the one-row explanation and export the clean and leaky candidate manifests. Prepare four timing records for those versions. Save the check once, then run a fresh process for each candidate and timing pair. Example command shape for the mixed case:

```text
glassml-xai check save --cutoff 2026-12-05T09:00:00Z --out check.json
glassml-xai check replay --check check.json --candidate leaky.json --timing mixed.json --report mixed-report.json
```

| Case | Exit status | Report outcome |
| --- | ---: | --- |
| Clean | 0 | Pass, including availability at cutoff |
| Leaky | 1 | Confirmed leakage with `call_duration` timestamp and source |
| Inconclusive | 1 | Inconclusive with the `prior_contacts` gap |
| Mixed | 1 | Confirmed leakage plus the separate gap |
| Mismatched version or failed publication | 2 | Failed run with diagnostic |

Compare replay evidence from both platforms using the same input bytes. Use a different report path for each attempt. In row 48, trace the feature from the decision-tree split and numerical explanation to the independent timing evidence and then to the mixed report. Record the false-alert count on the single clean control. Leave generalization and comparative effort open.

## Acceptance evidence

| Test | Coverage | Record and success rule |
| --- | --- | --- |
| TEST-007 | SC-001 | Verify both selectable classes in a fixture with distinct class probabilities, including the non-default output, against the corresponding model probabilities. Repeat using permuted evaluation and background columns. Assert fitted feature order, selected class, output space, exact immutable references and scientific metadata as well as reconstruction. Verify the saved check works on a second candidate. Cover unsupported shapes, an unknown class and the explanation limits. |
| TEST-008 | SC-002 | Run the four cases and fresh replays. Cover cutoff equality, late subsecond timing, duplicates, absent evidence and mixed findings. A named entry with an invalid timestamp or non-string source yields the expected gap and exit `1` when it is the sole issue. Unusable values on a structurally valid extra name have no effect. |
| TEST-009 | SC-003 | Verify wrong versions and cutoffs, invalid bytes, duplicate keys, a malformed unnamed entry, unsupported paths and publication failures. Run the publication cases on both filesystems. Check that a preexisting destination stays intact, competing invocations publish at most one complete file and an interruption before publication leaves no new final report. After publication, verify that a complete file paired with abnormal completion or a failed outcome blocks promotion. |
| TEST-010 | SC-004 | In core-only Windows and Linux processes, compare verdicts and decision evidence from identical input bytes. Verify per-role SHA-256 and its change for a legitimately updated file. Check that replay accesses neither model data nor referenced external sources. |

### Additional acceptance checks at the contract edges

- For TEST-007 and TEST-009, check each inclusive cap and its next value. Exercise 100 and 101 background rows, 128 and 129 features, maximum supported node count and depth and the next attainable larger tree or depth, 256 and 257 timing entries, and 1 MiB and 1 MiB plus one byte. Construct otherwise valid cases so another limit does not hide the boundary. Verify candidate export refuses a manifest whose serialized size would exceed replay's input limit and leaves the destination clear.
- For TEST-009, verify with controlled fixture values that diagnostics and published artifacts exclude raw evaluation rows, model objects, credentials and unrelated runtime values. Capture the CI caller's access and retention responsibility. Use nonsensitive source references in fixture evidence.

Record command outcomes, code revision, test identifiers, dependency versions, input and output digests, resource measurements and unresolved failures. Apply the [Definition of Done](../../docs/engineering/definition-of-done.md).
