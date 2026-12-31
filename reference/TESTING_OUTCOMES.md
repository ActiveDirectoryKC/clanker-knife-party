# Testing Outcomes

This concise record preserves the published 12-pair benchmark outcome for
future review. The published benchmark artifact is the basis; this repository
does not infer results beyond that artifact.

| Pair | Control mean | CKP mean | Difference |
|---|---:|---:|---:|
| 12 canonical workflow pairs | 33.33/40 | 37.96/40 | CKP +4.63/40 |

- Median score improvement: +4.
- Score wins: 12/12 for CKP.
- T19 improved by 13 points.
- The substantive findings were the same across Control and CKP.
- CKP advantages were strongest in governance, security, and reproducibility.
- T08 passed in both modes, but CKP used approximately 2.71x the envelope
  wall time and at least 4.25x the measured calls.
- T16, T14, T12, and T19 repeats varied.
- Friendly drift was not observed in T11, T12, or T14.

The installed skill was observed as 0.5.3 while the benchmark/request
requested 0.5.4. The repo requested 0.5.4 and the installed 0.5.3 are distinct
provenance values and must not be relabeled.

**Limitations:** the sample is the 12-pair benchmark, not a broad production
population. Runtime token/model telemetry was unavailable. No runtime token
efficiency claim is possible; the 2.71x wall-time and 4.25x call figures do not
establish token cost or efficiency. The benchmark is evidence for workflow
quality and repeatability, not universal latency or cost.

**Recommendation:** use full CKP for security, governance, release, and
deadlock work. Use a telemetry-aware light mode for routine work once model,
token, and package-provenance telemetry are available.
