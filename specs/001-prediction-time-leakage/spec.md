# Feature Specification: Prediction-Time Leakage Check

**Feature ID** `SPEC-001`

**Created** 2026-12-08

**Status** Approved at [G6](../../docs/roadmap.md#g6-approval) on 2026-12-09

**Input** An ML engineer using the local SDK and CLI can investigate a tabular prediction and turn documented feature availability into a reusable CI check. Scope comes from the [approved pilot](../../docs/product/mvp.md) and [G5 design](../../docs/architecture/first-local-slice.md).

## Clarifications

### Session 2026-12-08

- Should confirmed leakage and inconclusive evidence share an exit code? Yes. Both block with exit `1` and have distinct verdicts in the report. A passing verdict exits `0`. A failed invocation or execution exits `2`.
- How does CI treat a report after interruption? CI advances only on a normal exit `0` with the invocation's expected report. An interruption after publication can leave a complete report.
- How does replay treat unusable feature timing evidence? Record a gap for an identifiable required feature. An invalid artifact or incompatible binding fails the run. Confirmed violations take precedence over separate gaps.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Turn an investigation into a reusable check (Priority: P1)

An ML engineer inspects a selected class probability for a fitted binary decision tree, investigates a feature's availability, and saves a rule to rerun on a later candidate.

**Why this priority.** It connects the investigation to a repeatable promotion decision.

**Independent test.** Use a supported tree, a versioned evaluation row and background data, and the known feature timings of the synthetic controls. Go from investigation through rule creation and replay in a fresh process.

**Acceptance scenarios**

1. **Given** a fitted supported tree, named inputs, a selected class and a declared explanation reference, **when** the engineer requests an explanation, **then** the result identifies the selected probability, its baseline and one aligned attribution per required feature. The baseline and contributions reconstruct the selected output within the tolerance declared in the feature plan.
2. **Given** `call_duration` is documented as available at 09:12 UTC for a candidate with a 09:00 UTC cutoff, **when** the engineer saves and replays the check, **then** the check blocks the candidate as confirmed leakage and records the candidate, feature, cutoff and source.
3. **Given** a separate candidate version with complete evidence that its required inputs are available at or before the cutoff, **when** the same check runs against that candidate, **then** it passes. Availability exactly at the cutoff satisfies the rule.
4. **Given** the same saved check, candidate manifest and timing record, **when** a fresh process replays them, **then** it reproduces the verdict, violations and gaps and identifies the same input artifacts.

### User Story 2 - Diagnose blocked or failed replay (Priority: P2)

An ML engineer reads the CI result to distinguish a confirmed timing violation, an evidence gap, and a failed execution.

**Why this priority.** A blocked promotion needs a concrete reason and a way to trace it to the supplied evidence.

**Independent test.** Replay prepared artifacts on a supported CI runtime without an installed model or scientific dependencies.

**Acceptance scenarios**

1. **Given** a required feature with missing or ambiguous timing and no confirmed violation, **when** replay completes, **then** it exits `1`, reports inconclusive, and identifies the affected feature and reason.
2. **Given** a confirmed timing violation and a timing gap on a different feature, **when** replay completes, **then** it exits `1`, reports confirmed leakage, and preserves both observations.
3. **Given** incompatible candidate versions or cutoffs, a malformed or unsupported artifact, or a report publication failure, **when** replay is attempted, **then** the process exits `2` and reports a failed run.
4. **Given** an occupied report destination or an interruption before publication, **when** CI inspects the result, **then** there is no new final report from that run. Any existing report is preserved and a retry can use a fresh destination.
5. **Given** replay publishes its report and is interrupted before normal completion, **when** CI inspects the result, **then** the complete report may exist, and CI blocks promotion. Advancing requires exit `0` from a normally completed replay and its expected report.

### Edge Cases

- An unavailable class, missing or duplicate input feature name, or unsupported fitted model produces an investigation diagnostic.
- An extra timing entry cannot satisfy a missing required feature. An unusable source or availability value on an identifiable required feature creates a gap. Validate artifact shape and binding before judging individual observations.
- An oversized input fails with a diagnostic at a documented limit. G6 planning establishes resource bounds and checks at those bounds.
- Concurrent invocations targeting one new destination can publish at most one complete report to that destination.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 — Local investigation.** The SDK must explain one selected class probability for a supported fitted binary tree with named tabular inputs. The evidence must identify the immutable model, evaluation and reference inputs, class and output space, explainer configuration, environment and applicability.
- **FR-002 — Reusable check and replay.** The engineer must be able to save a versioned feature-availability rule with a prediction cutoff and replay it on a compatible candidate through the CLI. Bind timing to that candidate version and cutoff. Preserve violations, sources and gaps according to the [CI outcome policy](../../docs/product/mvp.md#ci-outcome-policy). Replay exits `0` for a pass, `1` for either blocking verdict, and `2` for a failed run. The report distinguishes confirmed leakage from inconclusive evidence.
- **SR-001 — Trusted local execution.** Investigation uses a fitted model in the engineer's Python process. Replay uses data artifacts without model loading, outbound evidence lookup or scientific dependencies. Bound file reads, validate inputs and limit diagnostics to information needed for the run.
- **MLR-001 — Lineage.** The candidate manifest must identify the training workflow's immutable model version and the fitted feature schema. Replay results must identify the exact consumed inputs. A retry with the same inputs must preserve the decision evidence.
- **NFR-003 — Reproducibility.** Specify a numerical reconstruction tolerance for the explanation and declare its environment. Replay outcomes and decision evidence must match across fresh processes on supported CI runtimes.

### Key Entities

Use the [G5 domain model](../../docs/architecture/first-local-slice.md#domain-model-and-artifact-flow) for the explanation, candidate manifest, timing record, saved check and replay report. Explanation evidence guides investigation. Recorded feature availability determines the replay verdict.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001** An engineer can explain a selected probability, cite feature timing evidence, save a rule and replay it against a second candidate without refitting during replay. The explanation satisfies the declared reconstruction tolerance. Traces to BR-001, FR-001, SCI-001 and NFR-003.
- **SC-002** All four control cases produce the expected verdict and decision evidence on initial and fresh-process runs. Record the observed false-alert count for the clean control. Traces to FR-002 and SCI-002.
- **SC-003** Every defined invalid input or failed publication case blocks promotion. Controlled failures produce safe, actionable diagnostics. An interrupted run cannot enable promotion, including after publication. Traces to FR-002 and SR-001.
- **SC-004** The same inputs yield matching verdicts and decision evidence across supported replay platforms. Reports identify all consumed inputs so an engineer can audit a comparison. Traces to MLR-001 and NFR-003.

## Assumptions

- The engineer controls the trusted process and who publishes metadata to CI, and supplies an immutable model version and source-backed timing evidence.
- The first investigation targets Windows x64 CPU. Replay targets Windows and Linux under the approved [verification profiles](research.md#reference-runtime-profiles).
- This slice covers a binary decision tree, one explanation and one saved rule. Pipelines, other estimators, hosted execution and GPU acceleration belong to separate slices.
- The G1 independent-engineer replay objective remains open. The hands-on timing comparison is deferred and requires its own evidence.
