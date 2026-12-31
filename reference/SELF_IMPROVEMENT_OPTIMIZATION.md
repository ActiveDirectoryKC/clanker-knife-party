# Self-improvement optimization evidence

Load for context, timing, telemetry, or reuse analysis. Every optimization
receipt names exact model-context and validation-only files, byte and line
totals, baseline/current revision, excluded files, and variable evidence
separately. Count a schema or template only when that operation loads it.

Bytes/4 is an estimate, not token telemetry. Record token, cost, or phase
timing only from an exposed source. Unavailable observations are `null` with
`availability=false` and a limitation.

Optional phases are start/end, queue, first-token, generation, worker wait,
human wait, host scheduling, overlap, and last event before stall. Never infer
causality from aggregate duration or gaps.

Reuse unchanged evidence only through `packet_id`, `evidence_hash`, and an
available artifact reference. Re-hash changed content and invalidate the old
reference. Same-assignment resume uses preserved packets/receipts; it must not
recompute, replace the worker, consume rounds, or mutate findings/outcomes.

Compare light, full, and final-gate packets once after the completed cycle.
Do not claim a speedup from byte reductions or one run.
