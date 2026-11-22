# Self-improvement artifact handoff

Load only when the requested result must be created, updated, verified, or
published. The Owner names one artifact kind and destination and completes it
before terminal delivery.

Record exact path, SHA-256, final scope revision, create/update status,
verification status, Owner/execution-thread recipient, handoff status, publish
status, and any capability blocker. Verify final bytes and revision directly.

Missing credentials, inaccessible path, unavailable verification, handoff, or
publish capability is a blocker. Publication not requested is
`not_requested`; a requested publish failure is blocked delivery, never a
success-shaped terminal outcome.

Run `reference/validate_artifact_handoff.py` on a completed record.
