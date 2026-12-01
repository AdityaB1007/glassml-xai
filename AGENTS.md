# Repository instructions

- Keep this project independent of AeroRisk. Preserve existing user changes and avoid destructive commands.
- Read the project [constitution](.specify/memory/constitution.md), relevant specifications, and applicable [ADRs](docs/adr/README.md) before editing. Observe all [approval gates](docs/roadmap.md) and stop at the designated review point.
- Specifications and ADRs require explicit review. Never silently change an approved requirement or implement an unapproved feature. Obtain approval for material scope or architecture changes.
- Across all work, ask the project owner whenever the request or approved specification leaves a decision unclear. Explain the choice and relevant trade-offs, discuss it, and wait for an explicit answer before deciding or taking any dependent action. Proceed directly when the request or approved specification already settles the decision.
- Build only within the scope explicitly specified or confirmed by the project owner. If an additional feature, behavior, artifact, or change seems necessary, discuss it and get explicit agreement before doing that work.
- Prefer small, independently testable changes. Justify dependencies and meaningful engineering decisions. Check the agreed acceptance criteria and [Definition of Done](docs/engineering/definition-of-done.md).
- Organize feature design and delivery around independently verifiable user workflows as described in the [architecture overview](docs/architecture/overview.md#vertical-slice-architecture).
- Maintain requirements, design, tests, and [traceability](docs/engineering/traceability.md). Record failed checks, uncertainty, and blockers. Never fabricate findings or measurements.
- Explain the reason for significant operations before running them. Provide concise progress updates covering changed files, meaningful discoveries, and unexpected issues. Summarize verification and unresolved items.
- Require explicit authorization for feasibility experiments, application implementation, commits, pushes, deployment, external account or service connections, and system-level changes. Phase 0A covers tooling and planning only.
- Keep project-specific operating rules when integrating generated tooling. Inspect extension hooks and command effects before invoking workflows that can change Git, provision resources, or publish data.
