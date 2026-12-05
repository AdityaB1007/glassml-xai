# Product vision

Status **Approved at G1** on 2026-12-02. See the [approval record](../roadmap.md#g1-approval).

Data scientists and ML engineers can generate local explanations but still need to decide which findings warrant investigation and which behaviors should be checked every time a model changes. Today the proposed baseline is a workflow assembled from an explainer, notebooks and custom assertions. The cost of that handoff is a hypothesis to test.

The first pilot user is an ML engineer validating a candidate model in CI. The project owner selected this persona because the pilot can demonstrate both investigation and repeatable validation. The wider audience includes data scientists and small-to-medium AI teams with existing model pipelines. Researchers, agent developers, validation and governance teams are future users.

The pilot workflow lets the ML engineer connect a supported local model, examine a prediction with a local explanation, gather evidence for a finding, save an executable check, and rerun it against a candidate in existing CI. The [first slice](mvp.md) applies that workflow to a prediction-time feature availability check. Long-term monitoring should carry forward the check and investigation history.

The differentiation hypothesis is a reproducible path from explanation reliability evidence to an executable behavioral regression check. Measure time to first reusable check, successful rerun by a second user, missing provenance, setup effort and false alerts against comparable alternatives. A combination of tools alone does not demonstrate user value. The [feasibility plan](../evaluation/feasibility.md) defines the comparative work.

The professional objective is defensible engineering work across Python and SQL, statistical inference and predictive modeling, ML and deep learning, XAI and behavioral validation, CUDA, MLOps, backend and system design, concurrency, security, performance, observability, and reliability. Document trade-offs and verification in design reviews. Public launch and monetization are outside the current planning scope.
