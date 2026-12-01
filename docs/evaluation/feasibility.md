# Feasibility plan

Status **Proposed protocol outline**. G2 approves the versioned protocol, G3 authorizes runs, and G4 reviews evidence. The protocol will name owners, pinned versions, run budgets, effect bounds, sample sizes and pass criteria before execution.

| Question | Proposed procedure | Decision criterion |
| --- | --- | --- |
| Does the workflow improve on alternatives? | Compare a matched investigate-to-CI task using SHAP plus scripts and selected existing tools from the [research summary](../research/summary.md). Pin versions, input data and success criteria. Record setup time, manual steps, provenance completeness, reproducible checks and friction. Pilot with target users using a counterbalanced task order and independently repeat saved checks. | Compare against an agreed meaningful improvement in effort or repeatability while preserving diagnostic accuracy. Record unavailable features and inconclusive outcomes. |
| Are the selected metrics informative? | Reproduce selected published methods. Fix model, output, background, reference and perturbation semantics. Evaluate matched clean and deliberately defective models across seeds and valid perturbations. Report detection and false alarms with uncertainty. | Predefine acceptable effect and error bounds, and require reproducibility. Keep a metric exploratory when uncertainty crosses a decision boundary. |
| Can the laptop run the workload? | Stage native Windows CPU smoke, then separately authorize compatibility checks and measured CPU/GPU comparisons. Assess WSL2/Linux only with sanctioned environment access. | Meet predeclared RAM, disk and elapsed-time budgets. Promote GPU paths only after bounded memory, numerical agreement and end-to-end benefit are evidenced. |
| Will the hosted design handle contention? | If hosted work remains relevant, use representative request/job workloads to compare dispatch options and verify duplicate delivery, queue saturation, cancellation and crash recovery. | Meet the approved envelope and invariants from the [testing strategy](../testing/strategy.md). Document where the topology fails or needs rework. |

## Independent benchmarks

| Benchmark | Planned use and controls |
| --- | --- |
| Synthetic | Define the data-generating mechanism and target estimand. Use known-model attribution cases plus clean and injected proxy/shortcut controls. Include correlated inputs to distinguish generative contributions from the fitted model's conditional behavior. |
| OpenXAI | Reproduce one applicable tabular metric under a pinned benchmark/configuration. Check estimand and perturbation alignment before comparing results. |
| UCI Bank Marketing | Define prediction time. Compare clean pre-call features with deliberate inclusion of post-call duration. Confirm dataset variant and a chronology-aware split. |
| UCI Adult | Examine subgroup performance and calibration with independently trained models. Document group coverage, missing values, sample-size and privacy limits, and the limits of historical census labels. |
| Waterbirds, Who&When, controlled agent environments | Future, independent suites for deep-learning shortcuts, agent failure localization and observable interventions/replay respectively. Confirm primary sources and benchmark terms before adoption. |

Use separate data cards and independently train each benchmark model. Prespecify baselines (e.g., simple linear and tree baselines), preprocessing and feature engineering, train/validation/test split and leakage controls, validation-only tuning and calibration, held-out discrimination/calibration/error analysis, and statistical comparisons. Establish whether the sampling unit is a prediction, user, time block or run, and preserve it in resampling or paired tests. Record random seeds, sample-size rationale, effect sizes, confidence intervals, hypothesis tests and multiplicity controls where relevant. Compare CPU and GPU only for applicable workloads.

## Metric and artifact requirements

Each protocol must contain a definition and equation, supported model types, model output and class semantics, assumptions, reference selection, perturbation validity and strategy, sample size, seeds, configuration, uncertainty method, computational cost and limitations. A candidate for repeatability with a fixed manifest is the maximum absolute difference in aligned attributions across reruns. A candidate faithfulness proxy is the paired difference in prediction-output changes between top-attribution perturbations and matched control perturbations, with a fixed direction/magnitude rule. Define eligible inputs and aggregation in the protocol. Report when feature dependence or invalid replacements undermine interpretation. Any threshold derives from the protocol or explicit user configuration. Test behavioral defects directly where possible.

Save the protocol, code revision, immutable dataset/model identities, splits, dependency and runtime versions, manifests, seeds, raw measures, metrics, comparison tables, hardware and known limitations. Require independently reproducible artifacts before upgrading an unverified result to a finding.

## GPU work

Plan matched CPU/CUDA XGBoost training, attribution comparisons on the same fitted model and batched perturbations. Record driver, toolkit/runtime, package and compute capability compatibility before a GPU run. Measure cold and warm wall-clock time, throughput, peak VRAM, RAM, transfer time, numerical agreement, model/explanation quality, and batch-size curves. Use consistent timing boundaries, warm-up, synchronization, repeats and a CPU thread budget. Simulate budget exhaustion under controlled conditions and review CPU fallback disclosure. PyTorch training, Integrated Gradients batching and custom CUDA C++ kernels are later candidates. Profile bottlenecks before pursuing custom kernels.
