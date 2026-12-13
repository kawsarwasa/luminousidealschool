# M14-02 — Page Inventory | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M14 owns routine version, period snapshot, slot and exception mutation. M15 produces proposals using this same service. No attendance, no silent publication, no separate automatic routine table.

**Dependencies:** M04,M05,M07,M09,M12; consumers M01/M03/M15/M25/M26; M20 future dependency.

**Master database baseline (logical; not migration):** routine_versions, routine_periods, routine_slots, routine_exceptions.

Logical page IDs are stable within this draft; actual route names and file ownership remain proposals until architecture reconciliation. One authorized page may host a drawer/modal; no new top-level module implied. Filters are permission-aware and only applicable to relevant sources.

| Page ID | Page | Context / filters | Action families | Primary output | Function IDs |
| --- | --- | --- | --- | --- | --- |
| MR-P-01 | Routine versions | Year, version state, effective date, authorized class scope | Create, clone, inspect, archive | Version list and historical/current distinction | MR-F-001, MR-F-002, MR-F-003, MR-F-004, MR-F-005 |
| MR-P-02 | Period calendar | Version, shift, weekday, period type | Read configuration, inspect snapshot | Period time, breaks and working days | MR-F-006, MR-F-007, MR-F-008 |
| MR-P-03 | Routine editor | Version, class section, shift, weekday, subject | Add, move, replace, remove, lock slot | Weekly grid, validation errors, revision | MR-F-009, MR-F-010, MR-F-011, MR-F-012, MR-F-013, MR-F-014, MR-F-015 |
| MR-P-04 | Conflict and workload | Version, teacher, room, class section | Validate, inspect affected slots | Hard issues, workload and eligibility evidence | MR-F-016, MR-F-017, MR-F-018, MR-F-019, MR-F-020 |
| MR-P-05 | Review and publish | Version, revision, status | Submit, return, approve, publish | Review fingerprint, effective scope and publication receipt | MR-F-021, MR-F-022, MR-F-023 |
| MR-P-06 | Substitutions and exceptions | Date, teacher, class section, status | Create exception, review, approve | Effective exception and impact | MR-F-024, MR-F-025, MR-F-026 |
| MR-P-07 | Published routine and reports | Date, class, teacher, room, shift | Read, filter, PDF, print | Approved projection, effective version, workload | MR-F-027, MR-F-028, MR-F-029 |

Total: 7 pages, 29 functions mapped. Empty, denied, stale, source-unavailable and error states are distinct. Sensitive content never appears in public lists, error details or cached cross-user projections.
