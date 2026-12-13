# R2 Deep Quality Review — M20–M27

Status: PROPOSED / not accepted / not pushed. Base GitHub HEAD verified f614d3b1e0eb105b0fed63277d7becbb62dca575; accepted M05 integration blob 88c2c3f8af89ca40a9bacb6858744993e33a0123, M06 integration blob 0a23c868827812a390fe1a9c12218ee938278a3f, M10 final blob 7f9014d3f06dd6df9507a2830b2fac334486f838 read from that revision. Original R1 ZIP CRC and all 86 manifest hashes passed before editing.

## Findings and changes
- Broad page-level input candidates narrowed to an explicit action selection matrix in each Step 04; 175 new action-output IDs under existing 40 group IDs; central traceability register. Existing function IDs retained.
- Expanded Steps 06–10 for 18 existing decisions, shared event envelope, canonical service ownership, lock order, proposed DB index/constraint candidates and critical confirmation dialogs. No additional decisions treated as approved.
- 00.06/00.07 must close physical schema and permission/event registry gaps; institution-specific grading, merit, eligibility, document retention require explicit school policy.
- Tests below are deliberately illustrative predicates/arithmetic only, not implementation, security or concurrency verification. Some are simple identity comparisons, not full state-machine tests.

| Decision | Executed isolated example | Result |
| --- | --- | --- |
| EX-D01 | touching intervals do not clash; overlapping intervals do | PASS |
| EX-D02 | duplicate roll within exam class rejected, different class permitted | PASS |
| EX-D03 | zero assessed, null missing, invalid absent numeric, above max rejected | PASS |
| EX-D04 | different correction changes canonical fingerprint | PASS |
| RP-D01 | 75/100 exactly 75 percent; 39.995 below 40 before rounding | PASS |
| RP-D02 | required missing is a blocker; zero denominator undefined | PASS |
| RP-D03 | version copy preserves previous snapshot | PASS |
| RP-D04 | rank absent without explicit policy | PASS |
| MS-D01 | branding snapshot differs from later branding; original bytes unchanged | PASS |
| MS-D02 | same input fingerprint deterministic despite key order | PASS |
| AD-D01 | changed schedule changes issue dependency fingerprint | PASS |
| SP-D01 | 240 seats fit, 241 do not; min physical vs usable | PASS |
| SP-D02 | locked assignment retained and duplicate seat invalid | PASS |
| STP-D01 | different server-bound student ID denies access | PASS |
| TEP-D01 | grant tuple avoids Cartesian-product widening | PASS |
| PR-D01 | graduation no target enrollment | PASS |
| PR-D02 | reservation-aware vacancy and unknown source | PASS |
| PR-D03 | new enrollment does not overwrite historical snapshot | PASS |

## Remaining limitations
No independent exhaustive semantic review, M06 parity proof, full per-dialog accessibility/placement validation, actual solver, runtime, PostgreSQL DDL, load, PDF or security testing. Existing 213 planned tests not executed. All R1 gaps G01–G08 retained. Detailed snapshot canonical serialization, permission IDs, event names, lock graph, stable idempotency receipt schema and institutional values remain open. No source code or GitHub edits.
