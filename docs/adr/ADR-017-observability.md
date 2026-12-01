# ADR-017 Observability

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Request, queue and compute failures need different signals. Related [candidate requirements](../product/requirements.md) are FR-003, NFR-001, NFR-002, SR-002.

## Proposed decision and rationale

Use redacted structured events locally and evaluate OpenTelemetry for hosted instrumented stages. Expected benefit is correlatable diagnostics.

## Alternatives

Logs alone suit local use. Full telemetry stack adds overhead. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Collection and retention costs.

Mitigation. Cap cardinality and exclude sensitive payloads.

## Verification and reconsideration

Evidence. Trace controlled failures and inspect redaction.

Reconsider when needed. An operational failure cannot be diagnosed.

## Reference

See the [planning context](../architecture/overview.md).
