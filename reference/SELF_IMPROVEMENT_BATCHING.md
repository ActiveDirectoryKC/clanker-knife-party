# Self-improvement batching

Load only for a persisted multi-case cycle. Normal batches contain 3-5 unique
cases. A final one/two-case remainder, or an inventory smaller than three,
requires `remainderBatch=true` and a nonempty reason.

Persist before dispatch: cycle seed, inventory hash, PRF input, exact size
sequence, ordered case selection/hash, request/assignment, scope, worker
identity/model/sizing, batch number/size, processed ledger, and optimization
receipt.

Receipt fields include the saved plan plus selected IDs, processed IDs before
and after, normalized personality, terminal candidate, validation commands,
and limitations. A case appears once unless a correlated retry names the case
and reason. A mismatch in request, selection, assignment, scope, batch, or
ledger blocks the batch before substantive consideration.

All batches in one cycle reference the same optimization receipt. Discover
cases only from the designated test inventory; a zero-case inventory is an
`EVIDENCE_GAP`. Never pad batches with duplicates or examples.
