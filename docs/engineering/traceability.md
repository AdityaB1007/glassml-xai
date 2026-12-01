# Traceability and change control

Maintain a requirement baseline in the product requirements and detailed acceptance criteria in the owning feature specification. Each feature includes a trace table linking requirement IDs and criterion IDs to the SPEC, applicable ADRs, TASK and TEST records and verification evidence. Evidence links contain the run ID, date, input and environment references, result, and artifact location. Record any inapplicability with a rationale. Requirements may map to multiple specifications and tests.

| Requirement | SPEC | ADR | TASK | TEST | Evidence |
| --- | --- | --- | --- | --- | --- |
| FR-002 | Pending feature planning | ADR-012 proposed | Pending | Pending | Pending |

Propose a requirement change with rationale, owner and old/new wording. Review affected scope, acceptance criteria, specs, ADRs, contracts, tests and plans. Store an accepted ADR revision as a superseding record where the decision changes. Invalidate affected evidence explicitly, preserve links to earlier baselines, and rerun impacted verification after approval. Retire an ID with its replacement link if applicable. The owner approves material changes and reopens affected gates where needed. Consistency analysis before G6 checks for orphan requirements, conflicting definitions, unmet constraints and missing tests.
