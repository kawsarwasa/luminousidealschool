# M14-03 — Page Structure & Filter Applicability | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M14 owns routine version, period snapshot, slot and exception mutation. M15 produces proposals using this same service. No attendance, no silent publication, no separate automatic routine table.

**Dependencies:** M04,M05,M07,M09,M12; consumers M01/M03/M15/M25/M26; M20 future dependency.

**Master database baseline (logical; not migration):** routine_versions, routine_periods, routine_slots, routine_exceptions.

Proposed layout: preserve original dashboard shell, topbar, sidebar, red/gold/blue palette, CSS cascade, mobile drawer and original logo. No redesign. Per-page filter applicability below is restricted to authorized data. Context changes revalidate dependent filters; no unauthorized totals. Exact field widgets, dialogs, outputs and component IDs are specified in Steps 04–09.

## MR-P-01 — Routine versions

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-01-S01 | Context and breadcrumb | Year, version state, effective date, authorized class scope |
| MR-P-01-S02 | Authorized action bar | Create, clone, inspect, archive |
| MR-P-01-S03 | Primary work area | Version list and historical/current distinction |
| MR-P-01-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-001 | read | academic year; state; effective date | M05 scope filters both count and rows |
| MR-F-002 | create | name; year; effective from/to; authorized scope | Validate date range within M04 year; no active publication created |
| MR-F-003 | clone | source version; target effective date; new name/version | Source immutable; copy eligible snapshot only; revalidate target |
| MR-F-004 | read_history | version/series ID | Historical versions are not replaced |
| MR-F-005 | archive | draft ID; reason; expected revision | Protect reviewed/published/referenced records |


## MR-P-02 — Period calendar

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-02-S01 | Context and breadcrumb | Version, shift, weekday, period type |
| MR-P-02-S02 | Authorized action bar | Read configuration, inspect snapshot |
| MR-P-02-S03 | Primary work area | Period time, breaks and working days |
| MR-P-02-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-006 | read | year; shift; weekday | M04 owns calendar, Mon=0..Sun=6; unknown blocked |
| MR-F-007 | configure | draft version; approved configuration refs | No invented period length; nonoverlap and shift containment |
| MR-F-008 | read | version; shift; day | No teaching slots in break or nonworking day |


## MR-P-03 — Routine editor

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-03-S01 | Context and breadcrumb | Version, class section, shift, weekday, subject |
| MR-P-03-S02 | Authorized action bar | Add, move, replace, remove, lock slot |
| MR-P-03-S03 | Primary work area | Weekly grid, validation errors, revision |
| MR-P-03-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-009 | read | version; class section | Exact academic tuple from M12; no wildcard group |
| MR-F-010 | create_slot | section; period; subject; teacher; room | Effective assignment, availability, no leave, hard constraints |
| MR-F-011 | move_slot | slot; target period; revision | Validate old/new contexts and locked flag |
| MR-F-012 | edit_slot | slot; teacher/subject/room; revision | No unscoped teacher or inactive room |
| MR-F-013 | remove_slot | slot; reason; revision | Unreviewed editable version only; no published deletes |
| MR-F-014 | lock_slot | slot; lock state; reason; revision | Permission and audit; fixed slots preserved by M15 |
| MR-F-015 | copy_slots | source slots; target scope; revision | Revalidate each target; no silent conflict skipping |


## MR-P-04 — Conflict and workload

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-04-S01 | Context and breadcrumb | Version, teacher, room, class section |
| MR-P-04-S02 | Authorized action bar | Validate, inspect affected slots |
| MR-P-04-S03 | Primary work area | Hard issues, workload and eligibility evidence |
| MR-P-04-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-016 | validate | version; applicable effective interval | Half-open time intervals, cross-shift actual overlap, not only period ID |
| MR-F-017 | validate | slot; effective date/day | M07 B-04/B-05 and M09 approval; missing source is not clear |
| MR-F-018 | read | teacher; week/date; version | Include effective approved substitution, no double count |
| MR-F-019 | validate | section; subject; requirement version | AC-D05 NULL unknown != 0; no silent relaxation |
| MR-F-020 | read | changed dependency; version/date | Re-read current eligibility; published history unchanged |


## MR-P-05 — Review and publish

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-05-S01 | Context and breadcrumb | Version, revision, status |
| MR-P-05-S02 | Authorized action bar | Submit, return, approve, publish |
| MR-P-05-S03 | Primary work area | Review fingerprint, effective scope and publication receipt |
| MR-P-05-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-021 | submit | draft revision; scope; validation fingerprint | Hard issues block submission; review bound to exact revision |
| MR-F-022 | review | review ID; decision; reason | M05 scoped authority, no default self approval |
| MR-F-023 | publish | approved revision; effective range; operation ID | Serialize overlapping scope; revalidate dependencies; immutable published grid |


## MR-P-06 — Substitutions and exceptions

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-06-S01 | Context and breadcrumb | Date, teacher, class section, status |
| MR-P-06-S02 | Authorized action bar | Create exception, review, approve |
| MR-P-06-S03 | Primary work area | Effective exception and impact |
| MR-P-06-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-024 | create_exception | slot; date; replacement; reason | Exact occurrence and eligible replacement; no base slot mutation |
| MR-F-025 | review_exception | exception; revision; decision | Revalidate cross-room/teacher conflicts and workload |
| MR-F-026 | apply_exception | approved exception; operation ID | One effective exception per slot/date; retry idempotent |


## MR-P-07 — Published routine and reports

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MR-P-07-S01 | Context and breadcrumb | Date, class, teacher, room, shift |
| MR-P-07-S02 | Authorized action bar | Read, filter, PDF, print |
| MR-P-07-S03 | Primary work area | Approved projection, effective version, workload |
| MR-P-07-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MR-F-027 | read_published | date; class/teacher/room/shift | Unpublished versions invisible to public/portal |
| MR-F-028 | export | authorized view; exact version/date; format | Private scope enforced; original design and Bengali text |
| MR-F-029 | report | version; teacher/section; status | Draft issues distinct from published effective workload |

