# Self-improvement semantic validation

Load only when accepting a self-improvement cycle record.

Require:

1. exactly one classification, history reference, and reproducible evidence per
   submitted case;
2. one canonical recommendation per equivalent change, with all supporting
   case IDs resolved;
3. complete batch plan/receipt correlation and exactly-once case coverage,
   except a concrete correlated retry;
4. one cycle optimization receipt referenced by every batch;
5. deterministic no-write proof and validator passage;
6. telemetry availability, source, and numeric observations when true;
7. exact light/full/final-gate context measurements and excluded-file lists;
8. complete artifact validation and handoff when an artifact was requested;
9. no evidence reuse after a content hash or correlation change.

Use `RECORDS.md` as the centralized validator manifest. JSON Schema checks
shape; it does not replace cross-record identity, hashing, no-write, artifact,
or outcome checks.

Run `reference/validate_packet_contract.py` for tier/mode, ordinary context
manifest, and resume-correlation checks when a packet record is accepted.
Run `reference/validate_no_write_receipts.py` only when batching or no-write is
triggered. When optimization is false, a missing optimization receipt and
context rows are valid; when true, both are required.
