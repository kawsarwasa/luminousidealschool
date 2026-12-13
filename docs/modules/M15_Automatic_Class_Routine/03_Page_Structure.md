# M15-03 — Page Structure & Filter Applicability | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M15 owns solver job, constraint configuration and diagnostic snapshot; all routine slot writes and publication use M14. Hard constraints never relaxed by timeout. No solver library chosen, no code.

**Dependencies:** M04,M05,M07,M09,M12,M14; future M20 conflicts only after contract approved.

**Master database baseline (logical; not migration):** routine_generation_jobs, routine_constraints, routine_generation_inputs, routine_generation_issues; shared M14 routine_versions, routine_periods, routine_slots.

Proposed layout: preserve original dashboard shell, topbar, sidebar, red/gold/blue palette, CSS cascade, mobile drawer and original logo. No redesign. Per-page filter applicability below is restricted to authorized data. Context changes revalidate dependent filters; no unauthorized totals. Exact field widgets, dialogs, outputs and component IDs are specified in Steps 04–09.

## AR-P-01 — Generation workspace

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-01-S01 | Context and breadcrumb | Year, authorized class sections, source draft |
| AR-P-01-S02 | Authorized action bar | Select scope, preview inputs |
| AR-P-01-S03 | Primary work area | Input readiness and provenance |
| AR-P-01-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-001 | configure | year; sections; rooms; optional source version | Exact M12 tuples, permitted scope |
| AR-F-002 | read | scope; year | AC-INT-008; NULL frequency unknown |
| AR-F-003 | read | year; assignments; availability; approved leave | TC-INT-009, HR-INT-005, B-05 |
| AR-F-004 | read | year; shift; period configuration | M04 Mon=0; actual interval overlap |
| AR-F-005 | validate | scope; source versions | No inferred defaults; M20 dependency not fabricated |


## AR-P-02 — Constraint configuration

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-02-S01 | Context and breadcrumb | Year, constraint family, hard/soft |
| AR-P-02-S02 | Authorized action bar | Configure allowed rules, inspect priorities |
| AR-P-02-S03 | Primary work area | Typed constraints and policy gaps |
| AR-P-02-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-006 | configure | typed rule; valid policy parameters | Baseline hard rules cannot be weakened |
| AR-F-007 | configure | balancing preference; priority | Only approved soft rules; no claim optimality |
| AR-F-008 | configure | explicit authorized override; reason | Cannot override M07 limit without approved policy |
| AR-F-009 | configure | bounded positive limit | Deployment bounds not invented; missing policy blocks |


## AR-P-03 — Fixed and locked slots

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-03-S01 | Context and breadcrumb | Source version, class, teacher, room |
| AR-P-03-S02 | Authorized action bar | Inspect, select fixed slots |
| AR-P-03-S03 | Primary work area | Validated locked set |
| AR-P-03-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-010 | configure | source version; selected slots | Current revision and exact slot identity |
| AR-F-011 | validate | fixed slots; scope | Locked slot and fixed slot must themselves be feasible |


## AR-P-04 — Generation jobs

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-04-S01 | Context and breadcrumb | Year, state, request time |
| AR-P-04-S02 | Authorized action bar | Start, inspect, cancel if supported |
| AR-P-04-S03 | Primary work area | Job status, solver outcome, immutable inputs |
| AR-P-04-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-012 | prepare | normalized inputs; source revisions; algorithm version | Include exact requirements/constraints/locks; no credentials |
| AR-F-013 | generate | snapshot; operation ID | Authorized idempotent job; no duplicate result on retry |
| AR-F-014 | read | job ID | Separate lifecycle from solver status |
| AR-F-015 | cancel | job; reason; revision | Cooperative cancellation if supported; no partial publication |
| AR-F-016 | process_result | job; solver outcome; candidate | Revalidate hard constraints independently before M14 import |


## AR-P-05 — Draft schedule and adjustment

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-05-S01 | Context and breadcrumb | Result draft, scope, weekday |
| AR-P-05-S02 | Authorized action bar | Compare, apply via M14, regenerate |
| AR-P-05-S03 | Primary work area | Proposed slots and differences |
| AR-P-05-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-017 | read | job; source version | Compare exact snapshot; locked preserved |
| AR-F-018 | apply_draft | job; candidate hash; operation ID | No direct alternate slot ownership; atomic/idempotent |
| AR-F-019 | regenerate | existing draft; unlocked scope; fixed slots | Out-of-scope and locked slots preserved |
| AR-F-020 | edit_via_owner | draft; slot change; revision | Same M14 validation, no solver bypass |


## AR-P-06 — Diagnostics and workload

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-06-S01 | Context and breadcrumb | Job, constraint, affected scope |
| AR-P-06-S02 | Authorized action bar | Inspect, export authorized report |
| AR-P-06-S03 | Primary work area | Shortage/conflict, unassigned lessons, workload |
| AR-P-06-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-021 | read | job; section; requirement | Distinguish proven shortage from unknown/time limit |
| AR-F-022 | read | job; rule; affected entity | Private staff details permission-filtered |
| AR-F-023 | report | candidate; teacher/day/week | Report metric formula and source; no guaranteed fairness |
| AR-F-024 | export | job; authorized scope | No private inputs outside permitted scope |


## AR-P-07 — Review handoff

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| AR-P-07-S01 | Context and breadcrumb | Result version, revision, readiness |
| AR-P-07-S02 | Authorized action bar | Validate, submit to M14 |
| AR-P-07-S03 | Primary work area | M14 review reference only |
| AR-P-07-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| AR-F-025 | validate | result draft; current providers | Source revisions and current constraints; unknown blocks |
| AR-F-026 | submit_via_owner | result draft; current revision | M15 never publishes; M14 owns approval/publication |

