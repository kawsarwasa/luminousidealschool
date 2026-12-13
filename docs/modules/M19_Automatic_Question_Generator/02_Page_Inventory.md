# M19-02 — Page Inventory | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M19 owns blueprint and job/diagnostics, selects only approved existing M17 question versions, uses M18 draft/approval/export owner. No synthetic questions, no AI APIs, no automatic approval, no silent hard relaxation.

**Dependencies:** M05,M07,M12,M13,M17,M18; M20 exam foundation and previous exam data required.

**Master database baseline (logical; not migration):** exam_blueprints, blueprint_sections, blueprint_chapter_rules, blueprint_difficulty_rules, question_generation_jobs, question_generation_inputs, generation_excluded_exams, question_generation_issues; shared M18 paper tables.

Logical page IDs are stable within this draft; actual route names and file ownership remain proposals until architecture reconciliation. One authorized page may host a drawer/modal; no new top-level module implied. Filters are permission-aware and only applicable to relevant sources.

| Page ID | Page | Context / filters | Action families | Primary output | Function IDs |
| --- | --- | --- | --- | --- | --- |
| AG-P-01 | Blueprint versions | Class, subject, state, version | Create, clone, inspect | Blueprint list, immutable approved versions | AG-F-001, AG-F-002, AG-F-003, AG-F-004 |
| AG-P-02 | Blueprint rule builder | Section, chapter/topic, difficulty, marks | Set counts and distributions | Typed validated rules and coverage | AG-F-005, AG-F-006, AG-F-007, AG-F-008 |
| AG-P-03 | Generation setup | Exam subject, blueprint, scope, exclusions, set count | Select, preview availability | Pinned inputs, eligible pool, missing data | AG-F-009, AG-F-010, AG-F-011, AG-F-012 |
| AG-P-04 | Locked questions and set options | Source paper, section, set, lock, shuffle | Select locks, configure sets | Fixed selection and option-order policy | AG-F-013, AG-F-014, AG-F-015 |
| AG-P-05 | Generation jobs | Job, state, date, scope | Generate, inspect, cancel if supported | Lifecycle/solver status, seed/version | AG-F-016, AG-F-017, AG-F-018, AG-F-019, AG-F-020 |
| AG-P-06 | Generated draft review | Set, section, candidate | Compare, import via M18, regenerate/replace | Candidate, M18 draft and differences | AG-F-021, AG-F-022, AG-F-023, AG-F-024 |
| AG-P-07 | Compliance and shortage | Job, constraint, chapter, difficulty | Inspect, report | Exact totals, shortages, distribution and diagnostics | AG-F-025, AG-F-026, AG-F-027, AG-F-028 |
| AG-P-08 | Approval/export handoff | M18 draft, state | Revalidate, submit to M18 | Review reference and approved artifact access | AG-F-029, AG-F-030 |

Total: 8 pages, 30 functions mapped. Empty, denied, stale, source-unavailable and error states are distinct. Sensitive content never appears in public lists, error details or cached cross-user projections.
