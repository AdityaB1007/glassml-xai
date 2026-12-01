# Requirements framework

This document defines identifiers and initial candidates. The product requirements baseline will be established at G1/G2. Scope decisions are maintained in the [MVP proposal](mvp.md). Numeric service objectives are maintained in the [testing strategy](../testing/strategy.md).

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

## Specification standard

Every requirement records its stable ID, source, owner, status, priority, rationale, scope and assumptions, measurable acceptance criteria, limits, and applicable spec and decision links. Use one externally observable obligation per requirement. Record missing inputs as open questions during clarification. A SPEC identifies actors, scenarios, error and boundary behavior, and contracts needed for verification. For research requirements include controls, comparison unit, metrics and the thresholds or decision method. For security include subject, protected resource and trust boundary. For performance include workload and environment. Use the [traceability process](../engineering/traceability.md) to review changes and promote proposed records.
