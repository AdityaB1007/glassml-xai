# Requirements framework

This document defines identifiers and initial candidates. The [MVP scope](mvp.md) was approved at G1. G2 approves the requirements baseline and feasibility protocol. Numeric service objectives are maintained in the [testing strategy](../testing/strategy.md).

| Prefix | Record |
| --- | --- |
| BR, FR, NFR | Business, functional, non-functional requirement |
| SR, SCI | Security and scientific requirement |
| MLR, GPU | Machine learning and GPU requirement |
| ADR, SPEC, TASK, TEST | Architecture decision, feature specification, implementation task, verification test |

Use a prefix, hyphen and three-digit sequence starting at 001 per prefix. Preserve IDs after change or retirement. Record if a generated task label has a different form and map it to its stable TASK ID in the feature plan.

## Initial candidate requirements

| ID | Proposed requirement |
| --- | --- |
| BR-001 | Enable ML developers to convert an explained model behavior into a reusable regression check with reproducible evidence. |
| FR-001 | Audit a supported local binary classifier with versioned evaluation inputs and produce attributed predictions and an investigation report. |
| FR-002 | Save a behavioral check and rerun it on a comparable model version, exposing outcomes suitable for CI. |
| FR-003 | If hosted work is approved, provide admitted jobs with observable status, terminal failure, cancellation semantics and durable results. |
| NFR-001 | Define the hosted control-plane workload and assess service performance and error objectives against the agreed envelope. |
| NFR-002 | Recover admitted work from defined failures and publish at most one final report per authorized job identity. |
| NFR-003 | Reproduce supported numerical outputs within versioned tolerances in the declared environment. |
| SR-001 | Execute initial user-owned models locally and publish only explicitly authorized results. Protect shared backend execution against untrusted executable artifacts. |
| SR-002 | Preserve project isolation and enforce least-privilege access to job, data and artifact boundaries whenever a shared service is approved. |
| SCI-001 | Document metric assumptions, controls, uncertainty, cost and applicability. Keep observations, interpretations and conclusions explicit. |
| SCI-002 | Validate defect detection with paired clean and defective controls and quantify false alerts. |
| MLR-001 | Reference immutable model, dataset, split, preprocessing and evaluation versions and preserve lineage for comparisons and promotion. |
| GPU-001 | Establish CPU equivalence, agreed performance and bounded VRAM before promoting an accelerated path. |

## G2 requirements baseline

Status **Approved at G2** on 2026-12-05. This baseline applies to the [v1.0 trial protocol](../evaluation/feasibility.md#first-leakage-benchmark). The source is the [G1-approved MVP](mvp.md). All checks below are required for the first trial's evidence package. Timing observations are exploratory.

| Test | Requirements | Evidence to review |
| --- | --- | --- |
| TEST-001 Four-case correctness | FR-002, SCI-002 | Expected and observed verdict, exit status, violations and gaps for each of the clean, leaky, inconclusive and mixed fixtures. Record false alerts on the clean control as a count for this trial. |
| TEST-002 Saved check replay | FR-002, MLR-001 | A fresh process receives the saved check, candidate manifest and timing record. Its verdict and findings agree with the initial results for all four cases. |
| TEST-003 Contract boundaries | FR-002 | Availability exactly at cutoff passes with otherwise complete evidence. Duplicate timing entries for a required name produce a gap. A manifest and timing record with different candidate IDs return exit `2`. |
| TEST-004 Traceable explanation | FR-001, SCI-001, NFR-003 | The recorded held-out row follows the `call_duration` split. Its class `1` SHAP values reconstruct the predicted probability within `1e-6`. Record the background and settings. This covers the numerical check for one explanation. |
| TEST-005 Run lineage and limits | SR-001, MLR-001 | The run manifest links the synthetic inputs, protocol and source hashes, dependency lock, model settings and local results. Record disk usage, peak observed memory, runtime and any limit failure. |
| TEST-006 Manual comparison | BR-001 | Record setup and time-to-reusable-check for both workflows, replay outcomes and any errors or gaps. Interpret single-engineer times descriptively. |

Independent engineer replay remains a G1 product success criterion. Numerical reproducibility across explanation runs, broader false-alert estimates, real-data validation, hosted execution and GPU evidence belong to later approved work.

## Specification standard

Every requirement records its stable ID, source, owner, status, priority, rationale, scope and assumptions, measurable acceptance criteria, limits, and applicable spec and decision links. Use one externally observable obligation per requirement. Record missing inputs as open questions during clarification. A SPEC identifies actors, scenarios, error and boundary behavior, and contracts needed for verification. For research requirements include controls, comparison unit, metrics and the thresholds or decision method. For security include subject, protected resource and trust boundary. For performance include workload and environment. Use the [traceability process](../engineering/traceability.md) to review changes and promote proposed records.
