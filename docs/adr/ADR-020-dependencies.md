# ADR-020 Dependency management

Date 2026-12-01 · Status **Proposed**

## Context and drivers

Reproducibility, security and hardware constraints. Related [candidate requirements](../product/requirements.md) are SR-001, MLR-001, GPU-001.

## Proposed decision and rationale

Pin Spec Kit and lock vetted app dependencies later with separate profiles as needed. Expected benefit is rebuildable environment and smaller dependency surface.

## Alternatives

Unpinned packages drift. A single broad environment increases compatibility and disk pressure. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Maintenance across supported profiles.

Mitigation. Check licenses, advisories, wheels and transitive costs.

## Verification and reconsideration

Evidence. Rebuild and compare manifests in approved environments.

Reconsider when needed. Support policy or upstream security changes.

## Reference

See the [planning context](../architecture/overview.md).
