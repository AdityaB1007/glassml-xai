# Tasks: Prediction-Time Leakage Check

**Input** [SPEC-001](spec.md), [plan](plan.md), [research](research.md), [data model](data-model.md), [contracts](contracts/interfaces.md) and [acceptance guide](quickstart.md).

**Status** Approved at [G6](../../docs/roadmap.md#g6-approval). All tasks require G7 authorization to execute. Spec Kit task labels `Tnnn` map to stable IDs `TASK-nnn`.

## Phase 1 — Setup

- [ ] T001 Verify access to the approved verification environments and reproduce the approved dependency profiles from `specs/001-prediction-time-leakage/research.md`. Record the resolved distributions, hashes and fresh advisory check before application dependency installation. Return unexpected material changes or unresolved prerequisites for owner decision.
  - Windows preflight verified the archive, wheel lock and PyPI advisory query. The [Linux rerun](https://github.com/AdityaB1007/glassml-xai/actions/runs/48966714477) verified the original archive and ran the packaging advisory check before installation. The owner approved [the updated Linux archive](research.md#linux-verification-route) with liblzma 5.8.5. The workflow records fresh pre-install results for that archive.
- [x] T002 Establish the reviewed package, core-only install and investigation extra in `pyproject.toml`. Create only the files required by this slice. Verify the development environments remain workspace-local. Depends on T001.

## Phase 2 — US1: Turn an investigation into a reusable check

**Independent demonstration.** Investigate row 48, export both candidates, save a rule once and replay it from a separate process. Check the raw timing evidence and the explanation reconstruction independently.

- [x] T003 [US1] Define synthetic controls and expected outputs for TEST-007 and TEST-008 in `tests/leakage/test_workflow.py`. Use independent expected fixtures and the approved trial's data recipe. Assert both fitted classes, permuted input names, explanation lineage and the timing gap versus invalid-artifact outcomes. Run the checks before implementing behavior. Depends on T002.
- [x] T004 [US1] Implement model and feature validation, class resolution, explicit background, selected probability, reconstruction and candidate export in `src/glassml_xai/leakage/investigation.py`. Keep scientific imports out of the replay path. Depends on T003.
- [x] T005 [US1] Implement bounded artifact handling and deterministic replay in `src/glassml_xai/leakage/artifacts.py` and `src/glassml_xai/leakage/replay.py`. Preserve mixed evidence and record input hashes. Depends on T003.
- [x] T006 [US1] Connect save, replay, atomic publication and exit mapping through `src/glassml_xai/cli.py`. Run the SDK-to-CLI workflow, all four controls and fresh-process checks in `tests/leakage/test_workflow.py`. Depends on T004 and T005.

## Phase 3 — US2: Diagnose blocked or failed replay

**Independent demonstration.** Use only prepared file inputs and a core-only environment. Show each blocking verdict and exercise incompatible inputs, publication failure and collision paths.

- [x] T007 [US2] Add TEST-009 cases for invalid, incompatible and unpublishable inputs and for exact-limit and over-limit artifacts in `tests/leakage/test_replay_failures.py`. Include interrupted invocations before and after publication and competing publishers. Depends on T006.
- [x] T008 [US2] Complete diagnostics and recovery semantics in `src/glassml_xai/leakage/replay.py`, `src/glassml_xai/leakage/artifacts.py` and `src/glassml_xai/cli.py`. Verify diagnostics and artifacts are limited to allowed fields, existing outputs survive failures, and CI requires the report and invocation status. Document artifact access and retention responsibility in the verification notes. Depends on T007.
- [x] T009 [US2] Verify TEST-010 using `tests/leakage/test_replay_portability.py` with Windows and authorized Linux core-only installations. Compare report evidence and input digests; confirm replay works without loading the model or contacting an evidence source. Depends on T006 and T008.
  - Windows and [Ubuntu on ext4](https://github.com/AdityaB1007/glassml-xai/actions/runs/48966714477) produced the same canonical report SHA-256, including the per-input digests.

## Phase 4 — Review and evidence

- [x] T010 Collect results, limits and reproducibility evidence for TEST-007 through TEST-010 in ignored `local-artifacts/`. Review `specs/001-prediction-time-leakage/quickstart.md` and the project Definition of Done. Keep failed or unavailable validation explicit. Depends on T009.
  - The acceptance evidence is indexed in `local-artifacts/spec-001-g7/acceptance-review.md`. The invoking workflow owns access to and retention of any CI logs. The Linux workflow uses only synthetic fixtures and publishes no report artifacts. Product acceptance remains pending.

## Traceability

The owning [feature specification](spec.md#requirements-mandatory), [ADR register](../../docs/adr/README.md) and [acceptance evidence](quickstart.md#acceptance-evidence) define the records below.

| Requirement | Acceptance criterion | ADR | Implementation tasks | Acceptance test | Evidence |
| --- | --- | --- | --- | --- | --- |
| BR-001, FR-001, FR-002, SCI-001, NFR-003 | SC-001 | ADR-005, ADR-006, ADR-007 | TASK-003, TASK-004, TASK-006 | TEST-007 | Windows passed |
| FR-002, SCI-002 | SC-002 | ADR-008, ADR-012 | TASK-003, TASK-005, TASK-006 | TEST-008 | Windows and Linux passed |
| FR-002, SR-001 | SC-003 | ADR-004, ADR-007, ADR-008 | TASK-007, TASK-008 | TEST-009 | Windows and Linux passed |
| SR-001, MLR-001, NFR-003 | SC-004 | ADR-007, ADR-012 | TASK-001, TASK-002, TASK-009, TASK-010 | TEST-010 | Windows and Linux canonical report digests matched. T001 remains open. |
