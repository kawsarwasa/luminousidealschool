# M15-02 — Page Inventory | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M15 owns solver job, constraint configuration and diagnostic snapshot; all routine slot writes and publication use M14. Hard constraints never relaxed by timeout. No solver library chosen, no code.

**Dependencies:** M04,M05,M07,M09,M12,M14; future M20 conflicts only after contract approved.

**Master database baseline (logical; not migration):** routine_generation_jobs, routine_constraints, routine_generation_inputs, routine_generation_issues; shared M14 routine_versions, routine_periods, routine_slots.

Logical page IDs are stable within this draft; actual route names and file ownership remain proposals until architecture reconciliation. One authorized page may host a drawer/modal; no new top-level module implied. Filters are permission-aware and only applicable to relevant sources.

| Page ID | Page | Context / filters | Action families | Primary output | Function IDs |
| --- | --- | --- | --- | --- | --- |
| AR-P-01 | Generation workspace | Year, authorized class sections, source draft | Select scope, preview inputs | Input readiness and provenance | AR-F-001, AR-F-002, AR-F-003, AR-F-004, AR-F-005 |
| AR-P-02 | Constraint configuration | Year, constraint family, hard/soft | Configure allowed rules, inspect priorities | Typed constraints and policy gaps | AR-F-006, AR-F-007, AR-F-008, AR-F-009 |
| AR-P-03 | Fixed and locked slots | Source version, class, teacher, room | Inspect, select fixed slots | Validated locked set | AR-F-010, AR-F-011 |
| AR-P-04 | Generation jobs | Year, state, request time | Start, inspect, cancel if supported | Job status, solver outcome, immutable inputs | AR-F-012, AR-F-013, AR-F-014, AR-F-015, AR-F-016 |
| AR-P-05 | Draft schedule and adjustment | Result draft, scope, weekday | Compare, apply via M14, regenerate | Proposed slots and differences | AR-F-017, AR-F-018, AR-F-019, AR-F-020 |
| AR-P-06 | Diagnostics and workload | Job, constraint, affected scope | Inspect, export authorized report | Shortage/conflict, unassigned lessons, workload | AR-F-021, AR-F-022, AR-F-023, AR-F-024 |
| AR-P-07 | Review handoff | Result version, revision, readiness | Validate, submit to M14 | M14 review reference only | AR-F-025, AR-F-026 |

Total: 7 pages, 26 functions mapped. Empty, denied, stale, source-unavailable and error states are distinct. Sensitive content never appears in public lists, error details or cached cross-user projections.
