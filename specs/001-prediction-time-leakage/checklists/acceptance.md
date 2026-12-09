# G6 acceptance readiness checklist

**Purpose** Review the quality and coverage of the proposed leakage slice contract.

| Check | Review question | Where to verify |
| --- | --- | --- |
| CHK001 | Does the evidence trail separate an explanation from the documented timing used for the CI decision? | [SPEC-001](../spec.md), [acceptance guide](../quickstart.md) |
| CHK002 | Are the three process outcomes and the two distinct blocking verdicts observable and unambiguous? | [CLI contract](../contracts/interfaces.md#cli) |
| CHK003 | Are candidate identity, timing compatibility, exact equality at cutoff and the distinction between invalid envelopes and unusable named evidence specified? | [Artifact contract](../contracts/interfaces.md#version-1-json) |
| CHK004 | Does the plan specify diagnostics, competing writers, and CI behavior before and after publication? | [CLI contract](../contracts/interfaces.md#cli), TEST-009 |
| CHK005 | Do the proposed runtime and input caps match the validation plan, including an investigation-free replay install and an exact-cap case? | [Plan](../plan.md), TEST-007, TEST-009 and TEST-010 |
| CHK006 | Are reproduction, scientific limitations, and the distinction between synthetic controls and user evidence explicit? | [Research](../research.md), [acceptance guide](../quickstart.md) |
| CHK007 | Does each success criterion map to independently checkable acceptance evidence and implementation tasks? | [Traceability](../tasks.md#traceability) |
| CHK008 | Does the SDK return the selected class, output space and exact immutable evidence references, with tests that reject a fixed class index and preserve fitted feature order? | [SDK contract](../contracts/interfaces.md#python-sdk), TEST-007 |
| CHK009 | Do the replay diagnostic and report contracts bound disclosed fields and identify who controls CI retention? | [Artifact contract](../contracts/interfaces.md#version-1-json), TEST-009 |

The owner approved the verification plan and Linux route at [G6](../../../docs/roadmap.md#g6-approval). Product verification will use the acceptance tests after G7.
