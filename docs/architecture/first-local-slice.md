# First local SDK/CLI slice

**Accepted at [G5](../roadmap.md#g5-approval) on 2026-12-08.** This is the architecture for the [approved pilot workflow](../product/mvp.md). The [feasibility architecture map](overview.md#first-slice-architecture-map) records the trial. Feature planning defines exact contracts and acceptance criteria at G6.

## Workflow and module responsibilities

```mermaid
flowchart LR
    Model["Trusted fitted tree and evaluation row"] --> Inspect["SDK: inspect one selected class probability"]
    Inspect --> Engineer["Engineer investigates feature timing"]
    Engineer --> Evidence["Candidate timing evidence"]
    Engineer --> Check["CLI: save a reusable feature-availability check"]
    Model --> Candidate["SDK: capture the candidate manifest and feature schema"]
    Evidence --> Replay["SDK check replay"]
    Check --> Replay
    Candidate --> Replay
    CLI["CLI: read inputs and invoke replay"] --> Replay
    Replay --> Report["Evidence report and CI decision"]
```

| Responsibility | Proposed interface and verification point |
| --- | --- |
| Inspect one prediction | Receive a fitted binary `DecisionTreeClassifier`, one named evaluation row, a selected class label and an explanation reference. Align inputs with the fitted schema and resolve the probability column by class label. Return the selected probability, attributions and reproducibility metadata. Verify input checks, class resolution and numerical reconstruction through the SDK. |
| Record the investigation | Keep the saved rule usable on later candidates. Tie the timing record to a particular candidate, prediction cutoff and evidence source. Require an input identity that lets replay distinguish candidate revisions. |
| Replay the check | Evaluate one saved rule against the candidate's required features and documented availability. Return violations and gaps to both SDK and CLI callers through the same evaluation logic. Verify a later candidate in a fresh process using the saved inputs. |
| Read and publish local artifacts | Validate version, structure and compatibility on input. Handle parsing and write failures as failed runs. Verify that an interrupted write cannot leave a partial report consumers treat as valid. |

The explanation stage reads model and evaluation data. The replay stage requires structured check, candidate and timing inputs. The model's required feature list is authoritative for checking coverage. Treat the timing record as supplied evidence, and preserve its source and availability timestamp in findings. The CLI owns invocation, output and CI exit handling. Keeping the timing rule in the SDK gives both entry points the same semantics and lets acceptance tests exercise the public workflow.

## Domain model and artifact flow

| Record | Producer and scope | Lifecycle |
| --- | --- | --- |
| Explanation | The SDK describes one class probability for one evaluation row and the reference used to explain it. | Local investigation material. Record the model and row references, class, output space, explainer settings and declared environment. |
| Candidate manifest | The SDK records the immutable model version supplied by the engineer's training workflow and the required features in fitted order. | Export per candidate version. The training workflow attests to the version. Record digests of consumed files to identify the exact replay inputs. |
| Timing record | The engineer records when each feature is available and the source of that evidence. | Bind the record to a candidate revision and a declared prediction cutoff. Provide fresh or explicitly revalidated evidence for a new revision. |
| Saved check | The engineer saves the feature-availability rule and the cutoff through the CLI. | Reuse the artifact across compatible candidates. Its rule and cutoff stay fixed on replay. |
| Replay report | The SDK returns the verdict, violations, gaps and replay input identities. The CLI writes the report at the requested destination. | Preserve the result for that invocation and use the process exit outcome for CI. |

## Execution and failure handling

1. During investigation, validate the fitted estimator, input schema and class selection before invoking the explainer. Record the model's class probability and the attribution reference together. An explanation error ends the investigation run with a diagnostic.
2. During replay, validate the three input artifacts and their versions, candidate revision and cutoff before evaluating features. A malformed artifact envelope, incompatible binding, or execution error fails the run. A valid-shaped entry with unusable timing evidence for an identifiable required feature creates an evidence gap. Apply the [approved CI policy](../product/mvp.md#ci-outcome-policy), preserving a confirmed violation and separate gaps together.
3. Use synchronous commands with a new explicit report destination per run. Publish a complete report atomically, rejecting a destination that already exists. Concurrent CI jobs use separate paths. An interruption before publication leaves no final report for that run. An interruption after publication can leave a complete report. CI advances only when that invocation exits normally with `0` and produces its expected report. A retry reuses the same immutable inputs and gets a fresh destination.

The project owner approved these timing-evidence and interruption clarifications on 2026-12-08 during G6 review.

## Threat model

The engineer's Python process is the trust boundary for fitted models and evaluation data. Replay accepts file inputs and writes local outputs under the permissions of the invoking user or CI job. It relies on that workflow to control who can produce or replace candidate and timing inputs.

| Risk | Design control | Future verification |
| --- | --- | --- |
| Replay executes data or accesses an evidence source | Parse bounded, versioned data files. Treat timing sources as evidence references. Keep model execution and loading in the engineer's workflow. | Replay valid inputs without a model or explainer installation. Check that source references are treated as literal data. |
| Stale or substituted timing evidence passes a new model | Validate revision and cutoff binding before evaluation. Record input digests in the report. Depend on CI access controls for provenance and authenticity. | Use a timing file for a different candidate and confirm a failed run. Rerun after a legitimate file change and verify the changed digest. |
| Inputs or explanation workload exhaust local resources | Bound bytes read and size of the evaluation inputs. Surface limit failures. Establish the actual limits against a declared supported environment at G6. | Verify behavior at the configured limits and with oversized inputs. |
| Partial or stale output looks like a current result | Use the new-destination and atomic publication policy. Treat the CLI exit result as the CI signal. | Cover preexisting destinations, a failed publication and two invocations targeting one path. |
| Inputs or reports expose sensitive information | Keep evaluation rows and model objects in the investigation process. Keep replay output to required features, timing evidence and diagnostics. Define safe diagnostic content and explicit artifact retention in the CI workflow. | Inspect outputs for accidental row data or credentials, including on errors. |

## G5 review scope

- The accepted decisions cover a fitted tree and named inputs ([ADR-005](../adr/ADR-005-model-adapters.md)), explicit class and probability semantics ([ADR-006](../adr/ADR-006-explainer-metric-interfaces.md)), trusted SDK and artifact-based CLI execution ([ADR-007](../adr/ADR-007-trusted-execution.md)), and candidate and replay lineage ([ADR-012](../adr/ADR-012-manifests.md)).
- The local slice uses synchronous execution ([ADR-004](../adr/ADR-004-async-evaluation.md)) and versioned local files ([ADR-008](../adr/ADR-008-storage.md)). Hosted execution, additional estimators, broader metrics and registries require their own review.
- The slice calls for lightweight replay and scientific dependencies for the model investigation. Validate investigation on Windows x64 CPU and target Windows and Linux for CI replay. Exact platform versions, packaging, dependency evaluation, resource caps and acceptance criteria belong to G6. Feasibility evidence covers the Windows trial environment.

## Walkthrough and verification

Take a candidate whose fitted input schema includes `call_duration`. The explanation can direct the engineer to investigate that feature. The engineer records availability at 09:12 UTC and a prediction cutoff at 09:00 UTC. Replay reports confirmed leakage from the timing evidence. A missing source record for `prior_contacts` remains visible as a gap while the confirmed outcome blocks CI. In the clean case, complete evidence with availability exactly at the cutoff is sufficient for a pass.

The [G2 evidence checks](../product/requirements.md#g2-requirements-baseline) inform the future feature acceptance plan. Cover one complete SDK-to-CLI workflow, the four verdict cases, cutoff equality, contradictory or missing timing evidence, incompatible candidate and timing records, class and feature alignment, invalid artifacts, and reproducible reruns after process restart. Keep engineer effort and independent-user repeatability open until observed. Trace the future acceptance tests to BR-001, FR-001, FR-002, SCI-001, SCI-002, SR-001, NFR-003 and MLR-001 at G6.
