# Research summary

The project handoff reports previous literature and competitor documentation review. No earlier notes, code, configuration, raw measurements or artifacts accompanied it. Treat previous experiments and claims as unverified until reproducible evidence is available. The [reference register](references.md) records documentation checked during initialization and sources queued for later review.

- Explanation and investigation candidates include SHAP, LIME, InterpretML, Captum, DiCE, Alibi and Microsoft Responsible AI Toolbox. SHAP is a candidate baseline explainer. Examine whether existing investigation features already bridge evidence and repeatable checks.
- Explanation evaluation overlaps with OpenXAI and Quantus. OpenXAI explicitly documents reliability benchmarks. Quantus documents neural network explanation evaluation and sensitivity to evaluation choices. This makes individual explanation metrics weak differentiation on their own.
- Tabular testing, diagnostics and monitoring candidates include Deepchecks, Giskard, Fiddler AI, Evidently and Arize AI. Deepchecks documents weak-segment, calibration and baseline comparison checks. Compare its suite workflow and an assembled SHAP-plus-scripts baseline on the same task.
- Agent and trace candidates include Arize Phoenix, Langfuse, LangSmith and Opik. Review overlap during agent planning.

Hands-on competitor benchmarking, user interviews, independent replication, GPU benchmarking and load testing remain pending. Proposed differentiators include explanation regression checks, evidence-driven debugging, model-version comparison, reproducible investigations, controlled CI gates, and resource-efficient evaluation. Controlled agent replay and failure attribution remain future hypotheses. Test workflow advantage in [feasibility](../evaluation/feasibility.md).
