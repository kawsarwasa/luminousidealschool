# M15-05 — Output Specification | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Output register
Every output is scoped to actor and exact source/version. Server generates derived values; unknown differs from zero. Read views must not allocate records. Exports check current permission, approved state, version and private artifact scope.

| Output ID | Function | Page | Result/columns | Source and enforcement |
| --- | --- | --- | --- | --- |
| AR-OUT-001 | AR-F-001 | AR-P-01 | normalized scope | Exact M12 tuples, permitted scope |
| AR-OUT-002 | AR-F-002 | AR-P-01 | subject frequency and room refs | AC-INT-008; NULL frequency unknown |
| AR-OUT-003 | AR-F-003 | AR-P-01 | eligible candidates and limits | TC-INT-009, HR-INT-005, B-05 |
| AR-OUT-004 | AR-F-004 | AR-P-01 | working days; breaks; times | M04 Mon=0; actual interval overlap |
| AR-OUT-005 | AR-F-005 | AR-P-01 | missing/invalid input report | No inferred defaults; M20 dependency not fabricated |
| AR-OUT-006 | AR-F-006 | AR-P-02 | hard rule profile | Baseline hard rules cannot be weakened |
| AR-OUT-007 | AR-F-007 | AR-P-02 | objective configuration | Only approved soft rules; no claim optimality |
| AR-OUT-008 | AR-F-008 | AR-P-02 | effective limit in input snapshot | Cannot override M07 limit without approved policy |
| AR-OUT-009 | AR-F-009 | AR-P-02 | validated configuration | Deployment bounds not invented; missing policy blocks |
| AR-OUT-010 | AR-F-010 | AR-P-03 | fixed slot set | Current revision and exact slot identity |
| AR-OUT-011 | AR-F-011 | AR-P-03 | blocking conflict report | Locked slot and fixed slot must themselves be feasible |
| AR-OUT-012 | AR-F-012 | AR-P-04 | immutable input fingerprint | Include exact requirements/constraints/locks; no credentials |
| AR-OUT-013 | AR-F-013 | AR-P-04 | queued job | Authorized idempotent job; no duplicate result on retry |
| AR-OUT-014 | AR-F-014 | AR-P-04 | lifecycle; solver status; timestamps | Separate lifecycle from solver status |
| AR-OUT-015 | AR-F-015 | AR-P-04 | cancel request/status | Cooperative cancellation if supported; no partial publication |
| AR-OUT-016 | AR-F-016 | AR-P-04 | diagnostic or draft candidate | Revalidate hard constraints independently before M14 import |
| AR-OUT-017 | AR-F-017 | AR-P-05 | added/moved/retained slots | Compare exact snapshot; locked preserved |
| AR-OUT-018 | AR-F-018 | AR-P-05 | M14 draft UUID | No direct alternate slot ownership; atomic/idempotent |
| AR-OUT-019 | AR-F-019 | AR-P-05 | new job/snapshot | Out-of-scope and locked slots preserved |
| AR-OUT-020 | AR-F-020 | AR-P-05 | M14 result | Same M14 validation, no solver bypass |
| AR-OUT-021 | AR-F-021 | AR-P-06 | unassigned count and reason | Distinguish proven shortage from unknown/time limit |
| AR-OUT-022 | AR-F-022 | AR-P-06 | constraint diagnostics | Private staff details permission-filtered |
| AR-OUT-023 | AR-F-023 | AR-P-06 | loads; soft objective measure | Report metric formula and source; no guaranteed fairness |
| AR-OUT-024 | AR-F-024 | AR-P-06 | job report and provenance | No private inputs outside permitted scope |
| AR-OUT-025 | AR-F-025 | AR-P-07 | readiness and stale dependency flags | Source revisions and current constraints; unknown blocks |
| AR-OUT-026 | AR-F-026 | AR-P-07 | M14 review ref | M15 never publishes; M14 owns approval/publication |

## Page/report layout
| Page | Primary view | Filters | Actions |
| --- | --- | --- | --- |
| AR-P-01 | Input readiness and provenance | Year, authorized class sections, source draft | Select scope, preview inputs |
| AR-P-02 | Typed constraints and policy gaps | Year, constraint family, hard/soft | Configure allowed rules, inspect priorities |
| AR-P-03 | Validated locked set | Source version, class, teacher, room | Inspect, select fixed slots |
| AR-P-04 | Job status, solver outcome, immutable inputs | Year, state, request time | Start, inspect, cancel if supported |
| AR-P-05 | Proposed slots and differences | Result draft, scope, weekday | Compare, apply via M14, regenerate |
| AR-P-06 | Shortage/conflict, unassigned lessons, workload | Job, constraint, affected scope | Inspect, export authorized report |
| AR-P-07 | M14 review reference only | Result version, revision, readiness | Validate, submit to M14 |

## Report contract
Header: school name, authorized filters, exact version/effective date, generated timestamp, status and source freshness. Stable sorting with unique ID tie-breaker. Proposed default page size 25 (10/25/50); exports use same filters, exact snapshot and separate permission. Do not represent unavailable results as empty or zero.
