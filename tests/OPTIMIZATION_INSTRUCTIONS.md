# Self-improvement optimization instruction

Run exactly one consolidated, read-only optimization pass after the final batch
of each completed self-improvement cycle. Do not run a separate pass per case
or batch and then repeat it at cycle end. A separately requested short
post-test pass is the cycle's one optimization pass, not an additional pass.
Record the cycle ID and ordered batches.

Review evidence from the completed cycle plus the reusable skill contract.
Optimize for this priority order:

1. Preserve correctness, security, correlation, read-only behavior, and human
   authority gates.
2. Improve usability: fewer ambiguous menus, one clear next action, explicit
   expected/actual evidence, and concise decision tables.
3. Improve reliability: fail closed, deterministic fingerprints, bounded retries,
   deduplicated recommendations, and separable harness limitations.
4. Reduce context and token/cost use: mode-specific loading, evidence reuse,
   narrow packets, stable templates, concise receipts, no duplicate case replay,
   and no repeated unchanged prose.

Never trade a safety/correlation invariant for a token saving. Prefer:

- one bounded shared evidence manifest over copied content;
- one recommendation record with multiple supporting case IDs;
- small per-case prompts over a monolithic prompt;
- concise tables over repeated narrative;
- measured packet/output reductions with unchanged validation;
- reuse of exact prior commands/results only when revision and environment match.
- exact loaded-packet accounting: list every loaded file, byte count, line
  count, and mode; separate fixed skill references from variable diff/evidence;
- before/after comparisons for `light-commit`, `full-final`, and `final-gate`,
  including the required schema only in validation, not ordinary model context;
- a separate repeated-content total so de-duplication savings are not mistaken
  for smaller source files.

Report:

- measured packet bytes and lines by mode, plus labeled token estimates only
  when the method is disclosed;
- estimated input/output evidence saved or repeated;
- duplicate/repeated work removed;
- any reliability risk introduced by the optimization;
- target before/after no-write fingerprints and any harness limitation;
- telemetry source and exact values when available, or an unavailable notice;
- explicit statement that context reduction preserved all mandatory gates;
- one recommended owner delivery outcome;
- no edits; the optimization is advisory until separately authorized.
