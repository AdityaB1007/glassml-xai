# Implementation Plan: Prediction-Time Leakage Check

**Feature** SPEC-001 · **Status** Approved at [G6](../../docs/roadmap.md#g6-approval) on 2026-12-09

**Input** [Feature specification](spec.md) and [accepted G5 architecture](../../docs/architecture/first-local-slice.md).

## Summary

Deliver an end-to-end local workflow. The SDK explains one selected class probability and captures the candidate's fitted feature schema. An engineer records timing evidence and saves one feature-availability check. CI runs the same timing evaluator through the CLI, producing an auditable verdict without loading a model. The [contracts](contracts/interfaces.md) specify the shared block code the owner selected.

## Technical Context

| Area | Proposed G6 baseline |
| --- | --- |
| Runtime and packaging | The owner approved the [verification profile](research.md#reference-runtime-profiles) using CPython 3.11.18 on native Windows 11 x64 with local NTFS for CPU investigation and replay, and Ubuntu 24.04 LTS x64 with local ext4 for replay. Keep Python 3.11.9 as the recorded G3 baseline. |
| Primary dependencies | Use the [approved verification candidates](research.md#windows-investigation-candidates) in the investigation extra. The replay core uses the standard library. Implementation preflight checks the resolved product lock against the profile before application dependency installation. |
| Fitted model and explanation | One binary scikit-learn tree; one explicit class probability and one named row; explicit, versioned background; interventional Tree SHAP; absolute reconstruction tolerance of `1e-6`. |
| Storage and runtime | Versioned UTF-8 JSON on local NTFS or link-capable Linux storage. One synchronous command and one caller-chosen fresh destination per invocation. Treat input file locations and paths as caller-controlled. |
| Resource limits | Apply the [investigation](contracts/interfaces.md#python-sdk) and [artifact limits](contracts/interfaces.md#version-1-json) before evaluation. Record elapsed time and environment. The G3 budget applied to the feasibility trial. |
| Verification | Use standard-library `unittest` through supported interfaces. Use separate core-only and investigation environments. Include fresh-process replay and publication failures on both platforms, paired controls, and competing publishers. The [Linux verification route](research.md#linux-verification-route) uses GitHub Actions. |

## Constitution Check

| Principles | Review |
| --- | --- |
| P01, P04, P11, P12, P17 | Keep scientific attribution and documented timing separate. Specify one output and reference, a tolerance, paired controls, reproducible versions and observed false alerts. Attach exact inputs, outputs, platform and runtime to verification evidence. |
| P02, P03, P18, P19, P20 | One engineer workflow is the adoption hypothesis. Trace it to SC criteria and acceptance tasks. G6 reviews the proposed contracts; G7 authorizes implementation separately. Independent-engineer replay and hands-on effort remain open. |
| P05, P06, P07, P08 | Bound file reads and serial investigation work; isolate concurrent invocations by destination. Test failure at the file publication boundary. Run the model in the trusted process and keep replay data-only. |
| P09, P10, P16 | Keep the checker and I/O separate inside one vertical slice. The CLI uses the same SDK implementation as Python callers. Add estimator or storage abstractions when another approved use requires them. |
| P13, P14, P15 | Use CPU at this stage, retain immutable model and evaluation references, and review packaging and scientific choices before adopting them. Later support for GPU and registries depends on separate evidence. |

**Recheck after design.** The [data model](data-model.md), [interface contracts](contracts/interfaces.md) and [acceptance guide](quickstart.md) cover the approved G5 trust boundary, local scope, report handling and cross-platform replay. Remaining approvals and checks are called out in [research](research.md). No constitution exception is proposed.

## Project Structure

The planned package name is `glassml_xai` with CLI command `glassml-xai`. Organize implementation and tests around the prediction-time leakage workflow. Keep explanation imports in the investigation module and out of the CLI and replay module.

```text
src/glassml_xai/
  leakage/                  Prediction-time leakage workflow and artifacts
    investigation.py        Fitted model validation and one-row explanation
    replay.py               Timing validation and decision logic
    artifacts.py            Bounded reads and publication
  cli.py                    CLI argument handling and exit mapping
tests/leakage/              Paired controls, contracts and platform verification
```

The [tasks](tasks.md) sequence a complete fixture-to-CI path before expanding failure and platform coverage. The [acceptance guide](quickstart.md) maps the scenarios and expected evidence. Application files in this layout are future work.
