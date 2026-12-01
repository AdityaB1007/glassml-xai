# Proposed MVP

Status **Ready for G1 review**. The scenario, execution boundary, check family, first estimator, explanation scope and CI policy below reflect the owner's selections. The complete product proposal awaits G1 approval.

## First failure category

The first vertical slice focuses on **prediction-time leakage**, a specific form of suspicious feature reliance. A candidate model uses information that would only become available after the declared prediction cutoff. Attribution can prompt investigation. The first reusable check fails a candidate that requires a feature documented as unavailable at the declared cutoff. The required input and its documented availability provide the evidence for the CI failure.

## Pilot execution

The pilot runs locally through a Python SDK and thin CLI. The CLI also runs in the engineer's existing CI environment. Shared web and hosted execution are deferred.

## Candidate first release

- Support tabular binary classification with scikit-learn's `DecisionTreeClassifier` as the first estimator. A single tree makes the clean and leaky cases easier to inspect. XGBoost remains a feasibility and compatibility candidate.
- Produce one local SHAP explanation for a selected prediction so the engineer can identify a feature to investigate.
- Report the candidate's required input, its documented availability relative to the cutoff, and the evidence behind the CI result.
- Save the feature-availability check as a reusable local artifact and rerun it against a later candidate through the CLI. The report and machine-readable CLI outcome are the CI integration points.

## CI outcome policy

| Outcome | Evidence | CI action |
| --- | --- | --- |
| Pass | All required features are documented as available at the declared prediction cutoff. | Allow the candidate to advance through this check. |
| Confirmed leakage | A required feature is documented as unavailable at the cutoff. | Block the candidate and report the feature and its timing evidence. |
| Inconclusive | Missing or ambiguous timing evidence prevents the engineer from determining a required feature's availability. | Block the candidate and report which evidence needs to be supplied or clarified. |

## Proposed pilot success criteria

1. An ML engineer can move from a local explanation to a documented feature-availability finding and save a reusable check.
2. The same check distinguishes a clean case with fully documented inputs available at the cutoff from a deliberately leaky case that requires a post-cutoff input. The report identifies the candidate, the offending feature and the availability evidence in the leaky case.
3. A case with insufficient feature timing evidence blocks CI as inconclusive, and the report identifies the evidence gap.
4. A second engineer can rerun the saved check with the same declared inputs and obtain the same CI outcome. Measure time to the first reusable check and record setup effort and evidence gaps during feasibility.

## Phase after the pilot

- Defer global attribution, cohort diagnostics, controlled input interventions, and formal faithfulness or stability metrics to later slices. Consider alternative explanation methods, feature-dependence views, calibration, what-if analysis and attribution regression gates when evidence supports them. Keep ground-truth correctness as a benchmark where defensible.
- Defer hosted UI and API, persistent distributed jobs, cancellation across workers, shared result storage, multitenancy, live MLflow integration and GPU scheduling until adoption evidence warrants hosted workflows. Plan bounded GPU feasibility independently of MVP release.
- Extend to PyTorch and Captum for Integrated Gradients, Grad-CAM, occlusion, activation and shortcut analysis. Explore drift, scheduled evaluations and alerts separately. Future agent work can ingest OpenTelemetry/OpenInference traces and analyze tools, retrieval, replay and observable interventions. Claims require observable or experimental evidence about behavior.

## Scope critique and review decisions

Launching three interfaces, a hosted scheduler, a research-grade metric suite and GPU support together would test several independent hypotheses and delay validation of the key workflow. The smaller first release can compare the complete workflow with an assembled baseline while reducing storage, security and orchestration work. The trade-off is reduced accessibility to web-first users and delayed validation of shared-team workflows.

The [pilot persona](vision.md) is confirmed. Preprocessing support, positive-class and output-space semantics, exact artifact contracts, handling of combined evidence gaps and confirmed violations, and scientific and data-handling protocols remain open for subsequent planning.
