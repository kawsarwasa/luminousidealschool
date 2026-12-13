# M19-03 — Page Structure & Filter Applicability | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M19 owns blueprint and job/diagnostics, selects only approved existing M17 question versions, uses M18 draft/approval/export owner. No synthetic questions, no AI APIs, no automatic approval, no silent hard relaxation.

**Dependencies:** M05,M07,M12,M13,M17,M18; M20 exam foundation and previous exam data required.

**Master database baseline (logical; not migration):** exam_blueprints, blueprint_sections, blueprint_chapter_rules, blueprint_difficulty_rules, question_generation_jobs, question_generation_inputs, generation_excluded_exams, question_generation_issues; shared M18 paper tables.

Proposed layout: preserve original dashboard shell, topbar, sidebar, red/gold/blue palette, CSS cascade, mobile drawer and original logo. No redesign. Per-page filter applicability below is restricted to authorized data. Context changes revalidate dependent filters; no unauthorized totals. Exact field widgets, dialogs, outputs and component IDs are specified in Steps 04–09.

## AG-P-01 — Blueprint versions

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-01-S01 | Context and breadcrumb | Class, subject, state, version |
| AG-P-01-S02 | Authorized action bar | Create, clone, inspect |
| AG-P-01-S03 | Primary work area | Blueprint list, immutable approved versions |
| AG-P-01-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-001 | read | class/subject; state; version | M05 class/subject scope |
| AG-F-002 | create | name; class; subject; version | M12 applicability; no fake exam row |
| AG-F-003 | clone | source version; new version | Approved immutable; new validation |
| AG-F-004 | review | revision; decision; reason | Human authorized approval, no self approval default |


## AG-P-02 — Blueprint rule builder

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-02-S01 | Context and breadcrumb | Section, chapter/topic, difficulty, marks |
| AG-P-02-S02 | Authorized action bar | Set counts and distributions |
| AG-P-02-S03 | Primary work area | Typed validated rules and coverage |
| AG-P-02-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-005 | configure | section type; printed/answer count; marks | Answer<=printed, exact Decimal totals |
| AG-F-006 | configure | eligible chapter/topic IDs; counts/marks | Exact approved curriculum/syllabus hierarchy |
| AG-F-007 | configure | difficulty weights/counts | If percentages used sum100; rounding policy proposed |
| AG-F-008 | validate | sections; target marks; policies | No invented unequal optional mark policy |


## AG-P-03 — Generation setup

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-03-S01 | Context and breadcrumb | Exam subject, blueprint, scope, exclusions, set count |
| AG-P-03-S02 | Authorized action bar | Select, preview availability |
| AG-P-03-S03 | Primary work area | Pinned inputs, eligible pool, missing data |
| AG-P-03-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-009 | read | M20 exam subject; syllabus | M20 owns context; CS-D05 exact link |
| AG-F-010 | read | blueprint; approved versions; scope | M17 approved bank only; no draft/synthetic items |
| AG-F-011 | configure | authorized exam IDs; policy | M20/M18 historical source; unknown not empty |
| AG-F-012 | validate | eligible pool; rule profile | Quick necessary checks not proof of global feasibility |


## AG-P-04 — Locked questions and set options

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-04-S01 | Context and breadcrumb | Source paper, section, set, lock, shuffle |
| AG-P-04-S02 | Authorized action bar | Select locks, configure sets |
| AG-P-04-S03 | Primary work area | Fixed selection and option-order policy |
| AG-P-04-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-013 | configure | positive set count; MCQ shuffle flag | Policy bound; shuffle only display order not answer identity |
| AG-F-014 | configure | source paper/set; selected row IDs | Pinned approved version; validate counts/constraints |
| AG-F-015 | validate | set count; overlap policy; pool | No implied equivalent difficulty from tags |


## AG-P-05 — Generation jobs

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-05-S01 | Context and breadcrumb | Job, state, date, scope |
| AG-P-05-S02 | Authorized action bar | Generate, inspect, cancel if supported |
| AG-P-05-S03 | Primary work area | Lifecycle/solver status, seed/version |
| AG-P-05-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-016 | prepare | blueprint/exam/pool refs; locks; exclusions; seed/version | Include content revisions; no raw answers in diagnostics/events |
| AG-F-017 | generate | snapshot; operation ID | Idempotent; no synthetic question generation |
| AG-F-018 | read | job ID | Timeout/unknown not infeasible |
| AG-F-019 | cancel | job; reason | No partially approved paper |
| AG-F-020 | validate | candidate IDs; exact option order; rules | Independent validation; no hard relaxation |


## AG-P-06 — Generated draft review

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-06-S01 | Context and breadcrumb | Set, section, candidate |
| AG-P-06-S02 | Authorized action bar | Compare, import via M18, regenerate/replace |
| AG-P-06-S03 | Primary work area | Candidate, M18 draft and differences |
| AG-P-06-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-021 | apply_draft | candidate hash; job; operation ID | Same owner service; atomic policy explicit |
| AG-F-022 | regenerate | source candidate/draft; locked IDs; scope | Preserve fixed items and out-of-scope rows |
| AG-F-023 | replace_via_owner | draft question; approved eligible replacement | Revalidate entire blueprint constraints and paper totals |
| AG-F-024 | read | set; paper question | Correct answer derives from stable identity |


## AG-P-07 — Compliance and shortage

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-07-S01 | Context and breadcrumb | Job, constraint, chapter, difficulty |
| AG-P-07-S02 | Authorized action bar | Inspect, report |
| AG-P-07-S03 | Primary work area | Exact totals, shortages, distribution and diagnostics |
| AG-P-07-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-025 | report | job; set; rule | Separate answerable/printed counts |
| AG-F-026 | report | job; rule; scope | Do not mislabel timeout as proven shortage |
| AG-F-027 | report | sets; policy | No equivalence guarantee from difficulty labels |
| AG-F-028 | export | job; authorized scope | No question answers in ordinary diagnostics |


## AG-P-08 — Approval/export handoff

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AG-P-08-S01 | Context and breadcrumb | M18 draft, state |
| AG-P-08-S02 | Authorized action bar | Revalidate, submit to M18 |
| AG-P-08-S03 | Primary work area | Review reference and approved artifact access |
| AG-P-08-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AG-F-029 | validate | M18 draft; exam/blueprint/pool revisions | Current authority and exact version; no auto remap |
| AG-F-030 | submit_via_owner | draft ID; current revision | M18 approval and export only; no separate published paper |

