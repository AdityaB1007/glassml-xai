# Research reference register

Access dates record a documentation check. Compatibility, licensing, performance and adoption require separate review of pinned versions.

| Source | Access date | Documentation finding | Outstanding check |
| --- | --- | --- | --- |
| [GitHub Spec Kit release](https://github.com/github/spec-kit/releases/tag/v1.4.5) and [Codex integration](https://github.com/github/spec-kit/blob/v1.4.5/docs/integrations/codex.md) | 2026-12-01 | Stable release, installed default integration, and generated project skill files | Confirm interactive discovery in a fresh Codex session |
| [Pinned init source](https://github.com/github/spec-kit/blob/v1.4.5/src/specify_cli/command_init.py) and [constitution workflow](https://github.com/github/spec-kit/blob/v1.4.5/templates/commands/constitution.md) | 2026-12-01 | Verified init options and canonical constitution location. The project constitution was ratified at G0. | Use the workflow for future approved amendments |
| [SHAP documentation](https://shap.readthedocs.io/en/latest/) | 2026-12-01 | Local attributions and tabular examples | Confirm estimator, output-space and reference semantics for a pinned CPU release |
| [OpenXAI](https://open-xai.github.io/) and [Quantus](https://quantus.readthedocs.io/en/latest/) | 2026-12-01 | Explanation evaluation and benchmark candidates | Match definitions, reproduce selected metrics and verify licenses and compatibility |
| [Deepchecks model evaluation suite](https://docs.deepchecks.com/stable/api/generated/deepchecks.tabular.suites.model_evaluation.html) | 2026-12-01 | Reports and checks include weak segments and comparison to a baseline | Run a versioned workflow comparison under G3 |
| [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank%2Bmarketing) and [UCI Adult](https://archive.ics.uci.edu/dataset/2/adult) | 2026-12-01 | Distinct binary classification benchmark candidates with variant and missingness details | Confirm source files, licenses, versions, privacy and split assumptions |
| [MLflow model registry](https://mlflow.org/docs/latest/ml/model-registry/) | 2026-12-01 | Registry documents versions, lineage and mutable aliases | Verify pinned registry and provenance round trip |
| [XGBoost GPU support](https://xgboost.readthedocs.io/en/stable/gpu/index.html) and [NVIDIA CUDA on WSL](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) | 2026-12-01 | Release-specific requirements and candidate GPU workflows | Resolve exact driver, compute capability, OS and runtime compatibility before adoption |

Pending sources for subsequent planning include [Codex](https://developers.openai.com/codex/), [InterpretML](https://interpret.ml/), [Captum](https://captum.ai/), [PyTorch](https://pytorch.org/), [FastAPI](https://fastapi.tiangolo.com/), [Celery](https://docs.celeryq.dev/), [OpenTelemetry](https://opentelemetry.io/) and [Locust](https://docs.locust.io/). Verify Windows/WSL2 support and version-specific claims before relying on them. Add primary papers for metric formulations and benchmark provenance at G2.
