# Feasibility plan

Status **Proposed protocol outline**. G2 approves the versioned protocol, G3 authorizes runs, and G4 reviews evidence. The protocol will name owners, pinned versions, run budgets, effect bounds, sample sizes and pass criteria before execution.

The [G1-approved first slice](../product/mvp.md) anchors the initial leakage protocol. The study will evaluate whether an engineer can use a local explanation to guide investigation, document feature availability, and save a reproducible CI check.

## First leakage benchmark

The owner approved starting with synthetic cases with known feature timing at the declared prediction cutoff. UCI Bank Marketing is a separate follow-up benchmark. Establish expected outcomes from the fixture's documented availability and the candidate model's required inputs. SHAP supports the investigation and carries no authority over the CI outcome.

| Case | Evidence in the fixture | Expected CI result |
| --- | --- | --- |
| Clean | Every required input is documented as available at the cutoff. | Pass. |
| Leaky | A required input is documented as available only after the cutoff. | Block as confirmed leakage and report the offending feature and timing evidence. |
| Inconclusive | A required input has missing or ambiguous timing evidence and no confirmed violation is present. | Block as inconclusive and identify the evidence gap. |
| Mixed evidence | One required input is documented as post-cutoff and a separate required input has a timing evidence gap. | Block as confirmed leakage. Report both the confirmed violation and the separate evidence gap. |

### Paired synthetic trees

Fit two scikit-learn `DecisionTreeClassifier` candidates on the same synthetic training rows and labels. The clean candidate receives only features available at the cutoff. The deliberately leaky candidate receives those features plus `call_duration`, which becomes available after the cutoff. Holding the rows and labels fixed lets the benchmark show how the added required input changes the CI verdict. The generator, tree settings, and evaluation row remain open.

### SHAP demonstration row

Scan the held-out evaluation rows in a fixed order and select the first row whose decision path through the leaky tree includes a split on `call_duration`. Select the row before inspecting SHAP values. Record the row order, selected row identifier, split condition, and branch taken alongside the local SHAP explanation. This lets the engineer reproduce the selection and trace how the feature was used for that prediction. If no held-out row qualifies, record the missing demonstration condition. The [timing record](#feature-timing-evidence) supplies the evidence for the CI verdict.

### First trial pass criterion

Run the first trial on CPU. It passes when all four synthetic cases produce their expected CI verdict and report the corresponding evidence or evidence gaps on replay from the documented inputs. Record elapsed time as an exploratory observation.

### Feature timing evidence

The ML engineer supplies a version 1 JSON timing record for the synthetic trial. It identifies a candidate and gives its prediction cutoff and feature availability as UTC timestamps. Each feature entry cites the source supporting its timing.

```json
{
  "schema_version": 1,
  "candidate_id": "tree-leaky-v1",
  "prediction_cutoff": "2026-12-05T09:00:00Z",
  "features": [
    {
      "name": "call_duration",
      "available_at": "2026-12-05T09:12:00Z",
      "source": "synthetic call log"
    }
  ]
}
```

For each required model input, look for exactly one timing entry with the same feature name. A missing entry or multiple matches create an evidence gap. The list keeps repeated names visible to the check. When the unique entry establishes that the feature becomes available after the cutoff, report a confirmed violation. In the example, the required feature `call_duration` becomes available 12 minutes after the cutoff, so the check blocks CI as confirmed leakage. Keep evidence gaps for other required inputs in the same report under the mixed-evidence rule above.

### Proposed feasibility prototype

The protocol will propose a small, disposable local prototype for the synthetic cases. It follows the [vertical-slice approach](../architecture/overview.md#vertical-slice-architecture). It should let the engineer inspect one SHAP explanation, record timing evidence, save the feature-availability check, and rerun it to produce the CI result. This provides the pilot workflow for comparison with the manual baseline. G3 approval covers any prototype building and experiment execution.

### Manual baseline comparison

First verify the expected CI outcomes for the four synthetic cases. Then compare the pilot workflow against SHAP, manual timing notes, and a handwritten CI check. Use the same synthetic cases and timing evidence in both workflows. Measure time to the first reusable check and record any incorrect outcome or evidence gap alongside the timing measurements.

The project owner is the sole engineer for the first study. They will rerun each saved check from its documented inputs to assess repeatability. Treat single-engineer timing as exploratory because familiarity and task order can affect the comparison. The [MVP criterion for a second engineer's rerun](../product/mvp.md#pilot-success-criteria) stays pending until a second engineer is available.

### Remaining protocol decisions

- Define how each benchmark fixture identifies the fitted model, evaluation data, and prediction context associated with its timing record.
- Specify the controlled data generator, case counts, seeds, model configuration, supported explanation settings and rerun conditions. Define expected report contents and any numerical tolerances before running the benchmark.
- Define the same-person rerun conditions, timing boundaries, task order, and criteria for deciding whether a broader comparative study is warranted.
- Set local runtime, memory, disk and execution budgets. Define which synthetic artifacts and results may be shared, how to identify each run, and what evidence is required for a G4 decision.
- Map the agreed protocol and criteria to the applicable [candidate requirements](../product/requirements.md) and review that baseline at G2.

## Wider feasibility questions

| Question | Proposed procedure | Decision criterion |
| --- | --- | --- |
| Does the workflow improve on alternatives? | Start with the [single-engineer comparison](#manual-baseline-comparison). A later study can compare selected tools from the [research summary](../research/summary.md) with target users, counterbalanced task order and independent reruns. Pin versions, input data and success criteria. | Compare against an agreed meaningful improvement in effort or repeatability while preserving diagnostic accuracy. Record unavailable features and inconclusive outcomes. |
| Are the selected metrics informative? | Reproduce selected published methods. Fix model, output, background, reference and perturbation semantics. Evaluate matched clean and deliberately defective models across seeds and valid perturbations. Report detection and false alarms with uncertainty. | Predefine acceptable effect and error bounds, and require reproducibility. Keep a metric exploratory when uncertainty crosses a decision boundary. |
| Can the laptop run the workload? | Stage native Windows CPU smoke, then separately authorize compatibility checks and measured CPU/GPU comparisons. Assess WSL2/Linux only with sanctioned environment access. | Meet predeclared RAM, disk and elapsed-time budgets. Promote GPU paths only after bounded memory, numerical agreement and end-to-end benefit are evidenced. |
| Will the hosted design handle contention? | If hosted work remains relevant, use representative request/job workloads to compare dispatch options and verify duplicate delivery, queue saturation, cancellation and crash recovery. | Meet the approved envelope and invariants from the [testing strategy](../testing/strategy.md). Document where the topology fails or needs rework. |

## Independent benchmarks

| Benchmark | Planned use and controls |
| --- | --- |
| Synthetic | Start with the [leakage benchmark](#first-leakage-benchmark). Later studies may use known-model attribution cases and proxy/shortcut controls, including correlated inputs where relevant. |
| OpenXAI | Reproduce one applicable tabular metric under a pinned benchmark/configuration. Check estimand and perturbation alignment before comparing results. |
| UCI Bank Marketing | Separate real-data follow-up to the synthetic leakage benchmark. Define prediction time and compare pre-call features with deliberate inclusion of post-call duration. Confirm dataset variant and a chronology-aware split. |
| UCI Adult | Examine subgroup performance and calibration with independently trained models. Document group coverage, missing values, sample-size and privacy limits, and the limits of historical census labels. |
| Waterbirds, Who&When, controlled agent environments | Future, independent suites for deep-learning shortcuts, agent failure localization and observable interventions/replay respectively. Confirm primary sources and benchmark terms before adoption. |

Use separate data cards and independently train each benchmark model. Prespecify baselines (e.g., simple linear and tree baselines), preprocessing and feature engineering, train/validation/test split and leakage controls, validation-only tuning and calibration, held-out discrimination/calibration/error analysis, and statistical comparisons. Establish whether the sampling unit is a prediction, user, time block or run, and preserve it in resampling or paired tests. Record random seeds, sample-size rationale, effect sizes, confidence intervals, hypothesis tests and multiplicity controls where relevant. Compare CPU and GPU only for applicable workloads.

## Metric and artifact requirements

Each protocol must contain a definition and equation, supported model types, model output and class semantics, assumptions, reference selection, perturbation validity and strategy, sample size, seeds, configuration, uncertainty method, computational cost and limitations. A candidate for repeatability with a fixed manifest is the maximum absolute difference in aligned attributions across reruns. A candidate faithfulness proxy is the paired difference in prediction-output changes between top-attribution perturbations and matched control perturbations, with a fixed direction/magnitude rule. Define eligible inputs and aggregation in the protocol. Report when feature dependence or invalid replacements undermine interpretation. Any threshold derives from the protocol or explicit user configuration. Test behavioral defects directly where possible.

Save the protocol, code revision, immutable dataset/model identities, splits, dependency and runtime versions, manifests, seeds, raw measures, metrics, comparison tables, hardware and known limitations. Require independently reproducible artifacts before upgrading an unverified result to a finding.

## GPU work

Plan matched CPU/CUDA XGBoost training, attribution comparisons on the same fitted model and batched perturbations. Record driver, toolkit/runtime, package and compute capability compatibility before a GPU run. Measure cold and warm wall-clock time, throughput, peak VRAM, RAM, transfer time, numerical agreement, model/explanation quality, and batch-size curves. Use consistent timing boundaries, warm-up, synchronization, repeats and a CPU thread budget. Simulate budget exhaustion under controlled conditions and review CPU fallback disclosure. PyTorch training, Integrated Gradients batching and custom CUDA C++ kernels are later candidates. Profile bottlenecks before pursuing custom kernels.
