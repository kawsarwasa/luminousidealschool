# M19-05 — Output Specification | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Output register
Every output is scoped to actor and exact source/version. Server generates derived values; unknown differs from zero. Read views must not allocate records. Exports check current permission, approved state, version and private artifact scope.

| Output ID | Function | Page | Result/columns | Source and enforcement |
| --- | --- | --- | --- | --- |
| AG-OUT-001 | AG-F-001 | AG-P-01 | scope-filtered blueprint list | M05 class/subject scope |
| AG-OUT-002 | AG-F-002 | AG-P-01 | draft blueprint ID | M12 applicability; no fake exam row |
| AG-OUT-003 | AG-F-003 | AG-P-01 | new draft and lineage | Approved immutable; new validation |
| AG-OUT-004 | AG-F-004 | AG-P-01 | approved/returned version | Human authorized approval, no self approval default |
| AG-OUT-005 | AG-F-005 | AG-P-02 | validated section rules | Answer<=printed, exact Decimal totals |
| AG-OUT-006 | AG-F-006 | AG-P-02 | coverage rule set | Exact approved curriculum/syllabus hierarchy |
| AG-OUT-007 | AG-F-007 | AG-P-02 | typed distribution | If percentages used sum100; rounding policy proposed |
| AG-OUT-008 | AG-F-008 | AG-P-02 | readiness/contradictions | No invented unequal optional mark policy |
| AG-OUT-009 | AG-F-009 | AG-P-03 | pinned academic and exam refs | M20 owns context; CS-D05 exact link |
| AG-OUT-010 | AG-F-010 | AG-P-03 | eligible candidates and exclusions | M17 approved bank only; no draft/synthetic items |
| AG-OUT-011 | AG-F-011 | AG-P-03 | excluded question refs | M20/M18 historical source; unknown not empty |
| AG-OUT-012 | AG-F-012 | AG-P-03 | coverage readiness/shortages | Quick necessary checks not proof of global feasibility |
| AG-OUT-013 | AG-F-013 | AG-P-04 | validated generation setup | Policy bound; shuffle only display order not answer identity |
| AG-OUT-014 | AG-F-014 | AG-P-04 | fixed selection snapshot | Pinned approved version; validate counts/constraints |
| AG-OUT-015 | AG-F-015 | AG-P-04 | explicit policy/shortage | No implied equivalent difficulty from tags |
| AG-OUT-016 | AG-F-016 | AG-P-05 | immutable snapshot | Include content revisions; no raw answers in diagnostics/events |
| AG-OUT-017 | AG-F-017 | AG-P-05 | queued job | Idempotent; no synthetic question generation |
| AG-OUT-018 | AG-F-018 | AG-P-05 | lifecycle and solver status | Timeout/unknown not infeasible |
| AG-OUT-019 | AG-F-019 | AG-P-05 | cancel request/status | No partially approved paper |
| AG-OUT-020 | AG-F-020 | AG-P-05 | hard compliance result | Independent validation; no hard relaxation |
| AG-OUT-021 | AG-F-021 | AG-P-06 | M18 draft(s) IDs | Same owner service; atomic policy explicit |
| AG-OUT-022 | AG-F-022 | AG-P-06 | new job and comparison | Preserve fixed items and out-of-scope rows |
| AG-OUT-023 | AG-F-023 | AG-P-06 | M18 updated draft | Revalidate entire blueprint constraints and paper totals |
| AG-OUT-024 | AG-F-024 | AG-P-06 | display order -> stable option ID mapping | Correct answer derives from stable identity |
| AG-OUT-025 | AG-F-025 | AG-P-07 | exact Decimal totals; distribution | Separate answerable/printed counts |
| AG-OUT-026 | AG-F-026 | AG-P-07 | required/available/deficit and evidence | Do not mislabel timeout as proven shortage |
| AG-OUT-027 | AG-F-027 | AG-P-07 | overlap/distribution summary | No equivalence guarantee from difficulty labels |
| AG-OUT-028 | AG-F-028 | AG-P-07 | private compliance artifact | No question answers in ordinary diagnostics |
| AG-OUT-029 | AG-F-029 | AG-P-08 | stale dependency/eligibility report | Current authority and exact version; no auto remap |
| AG-OUT-030 | AG-F-030 | AG-P-08 | M18 review reference | M18 approval and export only; no separate published paper |

## Page/report layout
| Page | Primary view | Filters | Actions |
| --- | --- | --- | --- |
| AG-P-01 | Blueprint list, immutable approved versions | Class, subject, state, version | Create, clone, inspect |
| AG-P-02 | Typed validated rules and coverage | Section, chapter/topic, difficulty, marks | Set counts and distributions |
| AG-P-03 | Pinned inputs, eligible pool, missing data | Exam subject, blueprint, scope, exclusions, set count | Select, preview availability |
| AG-P-04 | Fixed selection and option-order policy | Source paper, section, set, lock, shuffle | Select locks, configure sets |
| AG-P-05 | Lifecycle/solver status, seed/version | Job, state, date, scope | Generate, inspect, cancel if supported |
| AG-P-06 | Candidate, M18 draft and differences | Set, section, candidate | Compare, import via M18, regenerate/replace |
| AG-P-07 | Exact totals, shortages, distribution and diagnostics | Job, constraint, chapter, difficulty | Inspect, report |
| AG-P-08 | Review reference and approved artifact access | M18 draft, state | Revalidate, submit to M18 |

## Report contract
Header: school name, authorized filters, exact version/effective date, generated timestamp, status and source freshness. Stable sorting with unique ID tie-breaker. Proposed default page size 25 (10/25/50); exports use same filters, exact snapshot and separate permission. Do not represent unavailable results as empty or zero.
