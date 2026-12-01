# Verification strategy

Status **Proposed**. This document owns preliminary performance targets. All numerical targets require approved workloads, test environments, tolerances and acceptance rules before verification.

| Layer | Verification |
| --- | --- |
| Unit and ML data quality | Check adapter capabilities, labels, split leakage, input schema, missing values, metrics against hand-computed cases, and CLI failure behavior. |
| Scientific and statistical | Use controlled fixtures, repeated runs, clean/defective comparators, perturbation checks and uncertainty coverage. Evaluate explanation reliability separately from behavioral regression and predictive quality. |
| Integration, API contract and end to end | Verify local fit-to-replay evidence with immutable artifacts. Hosted checks add job lifecycle, retries, supported response/error schemas, artifact access and user flows. |
| GPU equivalence | Compare aligned outputs against a CPU baseline with defined tolerances and assess cancellation, budget, OOM and recorded fallback. |
| Security and isolation | Threat model artifact formats, input validation and secrets. Test authorization for metadata, reports and downloads, cross-project isolation, audit and retention/deletion, and admission limits. |
| Load, stress, burst and soak | Exercise controlled clients, queue saturation, scaling knobs and steady-state resource consumption. |
| Fault injection and recovery | Interrupt workers before/after completion, repeat delivery, lose acknowledgments, time out, cancel concurrently, exercise reconciliation, and verify partial artifact cleanup and one published report. |

| Objective | Proposed target |
| --- | --- |
| Concurrent API clients | 100 under a defined workload |
| Accepted job submissions | p95 below 300 ms |
| Job status requests | p95 below 200 ms |
| Unexpected errors | Below 1% in defined normal load |
| Duplicate published final reports | Zero in retry and duplicate-delivery cases |
| Unauthorized cross-project access | Zero in defined security cases |
| Core test coverage | At least 85% initially. Define denominator and review critical branches. |
| GPU exhaustion | Controlled failure, retry or explicitly recorded fallback |
| Reproducibility | Within documented numerical tolerances |

Test 10, 50, 100 and 200 virtual clients with declared submission/polling ratios, payload sizes, ramp, burst, soak duration and repetition. Vary API replicas, CPU workers and GPU slots, using one GPU slot initially. Separate normal load from intended quota/saturation responses and report both. Define representative job sizes, API database pool limits, queue bounds and load-generator capacity. Capture request latency percentiles, throughput, queue wait, completion time, errors, CPU/RAM/VRAM and resource use per audit. Report control-plane and compute outcomes independently. Use raw results, topology and configuration to qualify any measured capacity claim. Review the acceptance protocol at G2 and the resulting evidence at G4.
