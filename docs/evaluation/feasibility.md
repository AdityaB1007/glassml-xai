# Feasibility plan

Protocol **v1.0**, [approved at G2](../roadmap.md#g2-approval) on 2026-12-05 alongside the [requirements baseline](../product/requirements.md#g2-requirements-baseline) and [first slice architecture map](../architecture/overview.md#first-slice-architecture-map). G3 separately authorizes prototype work and trial execution. G4 reviews the resulting evidence. Record material protocol changes against the approved revision.

The [G1-approved first slice](../product/mvp.md) anchors the initial leakage protocol. The study will evaluate whether an engineer can use a local explanation to guide investigation, document feature availability, and save a reproducible CI check.

## First leakage benchmark

The owner approved starting with synthetic cases with known feature timing at the declared prediction cutoff. UCI Bank Marketing is a separate follow-up benchmark. Establish expected outcomes from the fixture's documented availability and the candidate model's required inputs. SHAP supports the investigation and carries no authority over the CI outcome.

| Case | Candidate | Timing evidence | Expected verdict and findings |
| --- | --- | --- | --- |
| Clean | `tree-clean-v1` | Complete | Pass. No violations or gaps. |
| Leaky | `tree-leaky-v1` | Complete | Confirmed leakage. Cite the post-cutoff `call_duration` entry. |
| Inconclusive | `tree-clean-v1` | Omit `prior_contacts` | Inconclusive. Identify the missing `prior_contacts` entry. |
| Mixed evidence | `tree-leaky-v1` | Omit `prior_contacts` | Confirmed leakage. Cite the `call_duration` violation and the `prior_contacts` gap. |

Use the cutoff `2026-12-05T09:00:00Z`. Document `account_status` at `08:55Z`, `prior_contacts` at `09:00Z`, and `call_duration` at `09:12Z` on the same date. Each included entry cites its synthetic source. Availability at the cutoff satisfies the timing check.

### Paired synthetic trees

Generate 64 rows with IDs 0–63 in ascending order. For row ID `i`, set:

| Field | Generation rule |
| --- | --- |
| `label` | `(i // 2) % 2` |
| `account_status` | `label`, flipped when `i % 8 == 0` |
| `prior_contacts` | `i % 2` |
| `call_duration` | `30 + 90 * label + (i % 5)` seconds |

Fit two scikit-learn `DecisionTreeClassifier` candidates once on rows 0–47 with `max_depth=1` and `random_state=42`. Use rows 48–63 for evaluation. Train `tree-clean-v1` on `account_status` and `prior_contacts` in that order. Train `tree-leaky-v1` on those features plus `call_duration`. The shared rows and labels control the comparison. The expression for `call_duration` deliberately encodes the label in a post-cutoff feature to create a known positive control.

### SHAP demonstration row

Scan rows 48–63 in ascending order and select the first row whose leaky-tree decision path includes a split on `call_duration`. Select it before inspecting SHAP values. Record the row order, row ID, split and branch, class `1` predicted probability, SHAP baseline and per-feature attributions. Use TreeExplainer with `model_output="probability"`, `feature_perturbation="interventional"`, and the 48 training rows as background. For class `1`, require the baseline plus the sum of attributions to agree with `predict_proba` within absolute error `1e-6`. If no row qualifies or the numerical check fails, record a demonstration gap for G4. The [timing record](#feature-timing-evidence) supplies the evidence for the CI verdict. [SHAP TreeExplainer](https://shap.readthedocs.io/en/stable/generated/shap.TreeExplainer.html) · [Decision tree support in SHAP 0.50.0](https://github.com/shap/shap/blob/v0.50.0/shap/explainers/_tree.py)

### First trial pass criterion

Run the first trial on CPU. It passes when the four initial outcomes match the table and a fresh process reproduces each saved check's verdict and findings from the same documented inputs. Compare candidate ID, cutoff, verdict, feature names, availability, source and gap reasons. Run IDs, timestamps and elapsed time may differ. Verify availability exactly at the cutoff, duplicate entries for a required name, and a mismatched candidate ID. Record elapsed time as an exploratory observation.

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

For each required model input, look for exactly one timing entry with the same feature name. A missing or duplicate entry, unusable UTC timestamp, or missing source creates an evidence gap for that required feature. The list keeps repeated names visible to the check. When a unique entry establishes that the feature becomes available after the cutoff, report a confirmed violation. In the example, `call_duration` becomes available 12 minutes after the cutoff, so the check blocks CI as confirmed leakage. Keep evidence gaps for other required inputs in the same report under the mixed-evidence rule above.

### Proposed feasibility prototype

Use a disposable local CLI that follows the [first slice architecture map](../architecture/overview.md#first-slice-architecture-map). The project owner runs the comparison and replay. G3 authorization covers building this prototype and running the trial.

| Operation | Inputs and result |
| --- | --- |
| `prepare --out DIR` | Generate the synthetic dataset and timing records, fit the tree pair once, and write the run manifest, candidate manifests, and SHAP demonstration. Each candidate manifest identifies the fit and ordered required feature names. |
| `save-check --cutoff UTC --out FILE` | Write the versioned feature-availability rule with its approved cutoff. Reuse this saved check across the four cases. |
| `replay --check FILE --candidate FILE --timing FILE --report FILE` | Read the check, candidate manifest and timing record. Check exact names and documented availability. Write the candidate ID, cutoff, verdict, confirmed violations with sources, and evidence gaps. |

Return exit `0` for pass, `1` for confirmed leakage or inconclusive, and `2` for invalid input or an execution error. Reject malformed JSON, unsupported envelope versions, a mismatched candidate ID, and a mismatched or invalid cutoff before evaluating feature timing. An invalid input or execution error is a separate failed run, with a diagnostic and exit `2`. Replay uses the saved manifests and timing evidence, so the fresh process can run without fitting or deserializing a model.

### Manual baseline comparison

After the correctness and replay checks, use two fresh task directories. The owner completes the manual workflow first, using the prepared SHAP explanation, timing notes, and a handwritten CI check. Then they complete the prototype workflow using the same prepared explanation, four cases, and timing evidence. Record setup separately. Start each workflow timer when the owner opens the provided task inputs. Stop it when the owner has saved and successfully replayed the check. Record incorrect outcomes, evidence gaps, and incomplete attempts alongside elapsed time.

The project owner is the sole engineer for the first study. They will rerun each saved check from its documented inputs to assess repeatability. Treat single-engineer timing as exploratory because familiarity and task order can affect the comparison. The [MVP criterion for a second engineer's rerun](../product/mvp.md#pilot-success-criteria) stays pending until a second engineer is available.

### Environment, limits, and evidence

- Use native Windows x64 on CPU and the owner's Python `3.11.9` in an isolated `uv` environment. Pin scikit-learn `1.7.2`, SHAP `0.50.0`, NumPy `2.2.6`, and pandas `2.3.3`. Resolve binary wheels, save a transitive lock with distribution hashes before fitting, and record the Python and `uv` versions. Python `3.11.9` availability and dependency imports are G3 preflight checks. [scikit-learn wheels](https://pypi.org/project/scikit-learn/1.7.2/#files) · [SHAP wheels](https://pypi.org/project/shap/0.50.0/#files) · [NumPy wheels](https://pypi.org/project/numpy/2.2.6/#files) · [pandas wheels](https://pypi.org/project/pandas/2.3.3/#files)
- Cap this local trial at **2 GiB** for the environment plus its cache, **100 MiB** for run artifacts, and **10 minutes** for the automated benchmark. Check disk headroom before setup, measure peak observed memory as a diagnostic, and halt on a setup or budget failure. Use local synthetic inputs and a zero-cost execution environment.
- Keep the prototype and raw evidence in ignored `local-artifacts/`. Identify each run and retain the protocol version and hash, source hashes, dependency lock, split and tree settings, candidate manifests and data digests, timing records, saved check, demonstration and replay reports, timing notes, and setup or failure diagnostics. Public sharing requires owner approval. See the [test-to-requirement mapping](../product/requirements.md#g2-requirements-baseline).

## G4 evidence review

Advance to G5 when all four verdicts and findings reproduce on replay, the SHAP demonstration is supported by the selected row and numerical check, and the run evidence is traceable within the limits. Walk through `call_duration` from the recorded branch to its timing entry and the CI report. For setup failures, mismatches, or missing evidence, record an explicit decision to repeat, narrow, or stop. The single clean control and single-engineer timings support a bounded feasibility review.

Plan separate follow-up approvals for multi-seed and noisier synthetic cases, independent engineer replay, and the Bank Marketing benchmark. These studies test whether the first result generalizes.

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

For later comparative model studies, use separate data cards and independently train each benchmark model. Prespecify baselines, preprocessing, splits, tuning, and held-out analyses as applicable. Establish the sampling unit before resampling or paired tests. Record random seeds, sample-size rationale and statistical methods where relevant. Compare CPU and GPU only for applicable workloads.

## Metric and artifact requirements

Each protocol must contain a definition and equation, supported model types, model output and class semantics, assumptions, reference selection, perturbation validity and strategy, sample size, seeds, configuration, uncertainty method, computational cost and limitations. A candidate for repeatability with a fixed manifest is the maximum absolute difference in aligned attributions across reruns. A candidate faithfulness proxy is the paired difference in prediction-output changes between top-attribution perturbations and matched control perturbations, with a fixed direction/magnitude rule. Define eligible inputs and aggregation in the protocol. Report when feature dependence or invalid replacements undermine interpretation. Any threshold derives from the protocol or explicit user configuration. Test behavioral defects directly where possible.

Save the protocol, code revision, immutable dataset/model identities, splits, dependency and runtime versions, manifests, seeds, raw measures, metrics, comparison tables, hardware and known limitations. Require independently reproducible artifacts before upgrading an unverified result to a finding.

## GPU work

Plan matched CPU/CUDA XGBoost training, attribution comparisons on the same fitted model and batched perturbations. Record driver, toolkit/runtime, package and compute capability compatibility before a GPU run. Measure cold and warm wall-clock time, throughput, peak VRAM, RAM, transfer time, numerical agreement, model/explanation quality, and batch-size curves. Use consistent timing boundaries, warm-up, synchronization, repeats and a CPU thread budget. Simulate budget exhaustion under controlled conditions and review CPU fallback disclosure. PyTorch training, Integrated Gradients batching and custom CUDA C++ kernels are later candidates. Profile bottlenecks before pursuing custom kernels.
