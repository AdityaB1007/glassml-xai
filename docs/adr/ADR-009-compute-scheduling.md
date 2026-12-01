# ADR-009 CPU/GPU workload scheduling

Date 2026-12-01 · Status **Proposed**

## Context and drivers

CPU and GPU contention and 4 GB VRAM. Related [candidate requirements](../product/requirements.md) are FR-003, GPU-001.

## Proposed decision and rationale

Start CPU-first and evaluate separate pools with one active GPU computation and bounded batches. Expected benefit is controlled contention.

## Alternatives

Shared FIFO may block light work. Dynamic packing requires memory prediction. This assessment is preliminary.

## Consequences and mitigation

Trade-off. Conservative utilization.

Mitigation. Profile workloads and disclose OOM and CPU fallback.

## Verification and reconsideration

Evidence. Verify equivalence, batch memory and fallback.

Reconsider when needed. New profiling demonstrates safe gains from more GPU concurrency.

## Reference

See the [planning context](../evaluation/feasibility.md).
