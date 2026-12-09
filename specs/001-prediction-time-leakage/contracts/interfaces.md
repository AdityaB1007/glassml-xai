# SDK, CLI and artifact contracts

**Status** Approved at [G6](../../../docs/roadmap.md#g6-approval). See [SPEC-001](../spec.md#clarifications) for the shared replay exit code, interruption policy and timing-error policy.

## Python SDK

| Proposed interface | Input and output |
| --- | --- |
| `explain_prediction` | Accept a trusted, already fitted single-output binary `DecisionTreeClassifier`, one named evaluation row, a named background, one selected class and immutable model, row, evaluation and background references. Return the explanation result defined below. |
| `export_candidate` | Accept the supported fitted estimator, immutable model reference and new output path. Capture fitted feature names in order and publish a versioned candidate manifest that satisfies replay's 1 MiB input limit. Return the model version. |
| `replay_check` | Accept saved-check, candidate and timing paths and return the versioned decision report in memory. The CLI handles report publication. |

Proposed call signatures:

```text
explain_prediction(model, row, *, background, selected_class, model_version,
                   evaluation_reference, row_reference, background_reference)
export_candidate(model, *, model_version, out)
replay_check(*, check, candidate, timing)
```

Require unique named finite numeric columns across one evaluation row and 1–100 background rows. Align matching columns to the fitted schema and reject missing or extra projections. The fitted schema must meet the candidate artifact's feature limit. Use a selected string, boolean, integer or finite floating-point class label that exactly matches a fitted class after conversion of supported scalar types. Reject ambiguous matches or unsupported output shape. Cap the tree at 1,023 fitted nodes and depth 16 before explanation. Document background choice, output, sample count, interventional semantics, applicability, runtime and observed cost. Require `abs(selected_probability - (baseline + sum(contributions))) <= 1e-6`. A single-row reconstruction check has no sampling-based uncertainty estimate.

| Explanation fields | Meaning |
| --- | --- |
| `model_version`, `evaluation_reference`, `row_reference`, `background_reference` | Exact supplied immutable references for the local evidence. |
| `selected_class`, `output_space`, `selected_probability`, `baseline`, `attributions`, `reconstruction_error` | The selected fitted class, literal `probability` space, measured values, and ordered `name` and `contribution` pairs. |
| `method`, `feature_perturbation`, `background_rows`, `tolerance`, `environment`, `elapsed_seconds`, `limitations` | Tree SHAP, interventional semantics and effective background size, acceptance tolerance, Python and scientific dependency versions and platform/device, measured elapsed time, and applicability to the declared background and selected row. |

On a controlled SDK failure, raise `GlassMLError` with a stable `code` and safe `message`. The proposed categories are `invalid_input`, `unsupported_version`, `incompatible_inputs`, `limit_exceeded`, `publication_failed` and `execution_failed`. The CLI reports the category and diagnostic on stderr. An unexpected failure before publication also blocks the run with a safe diagnostic.

## CLI

```text
glassml-xai check save --cutoff UTC --out FILE
glassml-xai check replay --check FILE --candidate FILE --timing FILE --report FILE
```

Successful save exits `0`; a failed save exits `2`. Replay exits `0` for `pass`, `1` for `confirmed_leakage` or `inconclusive`, and `2` for failed invocation, incompatible inputs or execution failure. For `0` and `1`, publish the decision report before returning. For detected failure emit a stable error code and a concise diagnostic to stderr. Reserve forceful termination status for the invoking OS. Diagnostics identify the input role or output operation and avoid echoing input content.

Use a new path per invocation on a supported local filesystem with an existing caller-controlled parent. Refuse an existing destination on export, save and replay. Write the complete temporary artifact in the destination directory, then publish in one no-overwrite operation. An interruption before publication leaves no final report for that invocation. An interruption after publication can leave a complete report. CI advances only on normal exit `0` with the valid report at that invocation's unique path. A cleanup failure after publication can leave an orphan temporary file and should produce a warning. The guarantee covers complete-file visibility during normal operation, with power-loss durability outside this contract.

## Version 1 JSON

Read regular input files from caller-controlled paths. Each input is at most 1 MiB. Reject special files such as pipes. Use UTF-8 without BOM, strict standard JSON and one object per file. The `schema_version` field is integer `1`. Reject duplicate object keys, unknown version-1 members and nonstandard numeric literals. Validate envelope fields and timing entry identity before evidence values. Hash the exact bytes consumed using SHA-256. Treat references as literal data.

| File | Required fields |
| --- | --- |
| Saved check | `schema_version`, `rule` with value `feature-availability`, `prediction_cutoff` |
| Candidate manifest | `schema_version`, `model_version` (nonempty opaque reference), `required_features` (ordered, unique, nonempty list of feature names; maximum 128) |
| Timing record | `schema_version`, `model_version`, `prediction_cutoff`, `features` (list of at most 256 objects, each with a nonempty exact string `name` and optional evidence fields `available_at` and `source`) |
| Decision report | `schema_version`, `model_version`, `prediction_cutoff`, `verdict`, `violations`, `gaps`, `input_sha256` (lowercase hex digests keyed by `check`, `candidate`, `timing`) |

For timestamps use `YYYY-MM-DDThh:mm:ss[.ffffff]Z` with zero or one to six fractional digits. Validate calendar values, reject excess precision, and compare UTC instants. Missing required envelope fields, invalid entry identity, nonmatching model versions or cutoffs, unsupported schema, and other artifact-level validation failures return exit `2`. A timing entry with a valid string name and the documented field names is structurally valid even when its optional evidence values are absent or the wrong type.

For each required feature use this precedence:

1. Zero entries yield `missing_entry`. Multiple entries yield `duplicate_entries`.
2. For exactly one entry, a missing or unusable UTC timestamp yields `invalid_availability`.
3. With a valid timestamp, an absent or blank source yields `missing_source`, and a present non-string source yields `invalid_source`.
4. With valid evidence, a timestamp after cutoff yields a violation with `name`, `available_at`, and `source`. Availability at or before cutoff satisfies the check.

A gap has `name` and `reason`. A known violation takes precedence over gaps for the verdict, and both lists remain visible. Structurally valid entries for names outside the candidate schema contribute no evidence, even if their evidence values are unusable. For example, a required `call_duration` entry recorded at 09:12 UTC with `source: 123` yields `invalid_source`. With no other violation, the verdict is inconclusive and replay exits `1`.

The invoking CI workflow owns report access, retention, and deletion. The replay path copies the documented decision evidence into the report. Producers should use non-sensitive timing source references. Diagnostics, exports and reports exclude model objects, raw evaluation rows, credentials and unrelated runtime inputs.

The saved check may be reused with a different `model_version`. The manifest and timing record in an individual replay must refer to the same revision. Files from the G3 prototype are feasibility fixtures. The product acceptance suite creates inputs against this contract.
