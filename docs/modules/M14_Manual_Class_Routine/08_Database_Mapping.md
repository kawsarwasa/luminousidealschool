# M14-08 — Database Mapping | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative master column register
Logical baseline copied from Master SRS/DB (routine lines 1913 onward, ID replacement approved, question/paper families through M19). Inherited school-scoped UUID PK and audit columns follow approved master common convention; exact physical changes deferred. FK tenant equality, referenced history PROTECT/RESTRICT. No migrations.

| Table | Column | Type | Nullability | Default | FK target |
| --- | --- | --- | --- | --- | --- |
| routine_versions | academic_year_id | UUID | NOT NULL | — | academic_years.id |
| routine_versions | name | VARCHAR(160) | NOT NULL | — | — |
| routine_versions | version | INTEGER | NOT NULL | — | — |
| routine_versions | effective_from | DATE | NOT NULL | — | — |
| routine_versions | effective_to | DATE | NULL | — | — |
| routine_versions | status | VARCHAR(20) | NOT NULL | draft | — |
| routine_versions | approved_by | UUID | NULL | — | users.id |
| routine_periods | routine_version_id | UUID | NOT NULL | — | routine_versions.id |
| routine_periods | shift_id | UUID | NULL | — | shifts.id |
| routine_periods | weekday | SMALLINT | NOT NULL | — | — |
| routine_periods | period_no | SMALLINT | NOT NULL | — | — |
| routine_periods | start_time | TIME | NOT NULL | — | — |
| routine_periods | end_time | TIME | NOT NULL | — | — |
| routine_periods | period_type | VARCHAR(20) | NOT NULL | class | — |
| routine_slots | routine_version_id | UUID | NOT NULL | — | routine_versions.id |
| routine_slots | class_section_id | UUID | NOT NULL | — | class_sections.id |
| routine_slots | period_id | UUID | NOT NULL | — | routine_periods.id |
| routine_slots | class_subject_id | UUID | NOT NULL | — | class_subjects.id |
| routine_slots | teacher_id | UUID | NOT NULL | — | teachers.id |
| routine_slots | classroom_id | UUID | NOT NULL | — | classrooms.id |
| routine_slots | is_locked | BOOLEAN | NOT NULL | false | — |
| routine_slots | remarks | TEXT | NULL | — | — |
| routine_exceptions | routine_slot_id | UUID | NOT NULL | — | routine_slots.id |
| routine_exceptions | exception_date | DATE | NOT NULL | — | — |
| routine_exceptions | replacement_teacher_id | UUID | NULL | — | teachers.id |
| routine_exceptions | status | VARCHAR(20) | NOT NULL | draft | — |
| routine_exceptions | reason | TEXT | NOT NULL | — | — |

## Constraint and index register
| Table | Master/derived constraint | Index candidate (proposal; no duplicate unique index) |
| --- | --- | --- |
| routine_versions | U(year,name,version); effective_to >= effective_from; published scope exclusion (service + later DB design) | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| routine_periods | U(version,shift,weekday,period_no) NULLS NOT DISTINCT; 0..6; end > start | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| routine_slots | U(version,class_section,period); period belongs to version; actual interval overlap across resources | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| routine_exceptions | One effective exception per slot/date; occurrence, replacement and collision checks | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |

## Input-to-storage mapping
| ID | Field | Authority/storage | Rule |
| --- | --- | --- | --- |
| MR-IN-001 | name | routine_versions.name | Text 1–160; trimmed; nonblank |
| MR-IN-002 | academic year | routine_versions.academic_year_id | Authorized M04 year; exact UUID |
| MR-IN-003 | effective from | routine_versions.effective_from | Within year; inclusive |
| MR-IN-004 | effective to | routine_versions.effective_to | Within year; >= from; null only open to year end |
| MR-IN-005 | source version | routine_versions.id | Clone/history only; same school; read only reference |
| MR-IN-006 | coverage section IDs | proposed scope registry; no baseline column | Exact authorized M12 section tuples; no wildcard |
| MR-IN-007 | shift | routine_periods.shift_id | Exact M12 shift or explicit null per AC-D03 |
| MR-IN-008 | weekday | routine_periods.weekday | M04 Mon=0..Sun=6 |
| MR-IN-009 | period no | routine_periods.period_no | Positive configured index |
| MR-IN-010 | start and end | routine_periods.start_time / end_time | Configured snapshot; start<end; within shift |
| MR-IN-011 | period type | routine_periods.period_type | Approved teaching/break definition |
| MR-IN-012 | class section | routine_slots.class_section_id | Exact active tuple in year and authorized scope |
| MR-IN-013 | period | routine_slots.period_id | Belongs to selected version; teaching only |
| MR-IN-014 | class subject | routine_slots.class_subject_id | Exact class/medium/group applicability |
| MR-IN-015 | teacher | routine_slots.teacher_id | M07 assigned and eligible; date and availability |
| MR-IN-016 | room | routine_slots.classroom_id | Active, capacity sufficient; no time overlap |
| MR-IN-017 | lock flag | routine_slots.is_locked | Boolean false default; unlock scoped and audited |
| MR-IN-018 | remarks | routine_slots.remarks | Plain text; bounded by approved policy |
| MR-IN-019 | slot IDs | routine_slots.id | Move/remove/copy/lock; exact authorized selection |
| MR-IN-020 | validation effective interval | routine_versions effective dates (derived) | Full scope; no user override of hard criteria |
| MR-IN-021 | teacher/day/week filter | query only | Exact M04 school date/week; scope intersect |
| MR-IN-022 | review decision | shared approval record (mapping gap) | Approve/return; no default self approval |
| MR-IN-023 | validation fingerprint | shared approval binding (mapping gap) | Server exact draft hash and dependency revision |
| MR-IN-024 | exception date | routine_exceptions.exception_date | Exact effective teaching occurrence; not closed day |
| MR-IN-025 | replacement teacher | routine_exceptions.replacement_teacher_id | Required for replacement-only policy; verify M07/M09 |
| MR-IN-026 | reason | routine_exceptions.reason | Nonblank plain text |
| MR-IN-027 | effective view date | query only | School-local date; published range |
| MR-IN-028 | view dimension | query only | Class/teacher/room/shift within authorized scope |
| MR-IN-029 | export format | query only | PDF/print; no answer or private leave reason |
| MR-CTX-001 | school context | M05 actor/session; not client-authoritative | Server-derived school ID; deny cross-school access |
| MR-CTX-002 | expected revision | shared concurrency contract; storage mapping gap if absent | Required mutable action; stale -> conflict, no write |
| MR-CTX-003 | operation ID | shared idempotency receipt; canonical contract | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| MR-CTX-004 | decision/reason | shared approval/audit where applicable | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Relationship register
| From | Column | To | Integrity |
| --- | --- | --- | --- |
| routine_versions | academic_year_id | academic_years.id | Same school; historical/reference protection |
| routine_versions | approved_by | users.id | Same school; historical/reference protection |
| routine_periods | routine_version_id | routine_versions.id | Same school; historical/reference protection |
| routine_periods | shift_id | shifts.id | Same school; historical/reference protection |
| routine_slots | routine_version_id | routine_versions.id | Same school; historical/reference protection |
| routine_slots | class_section_id | class_sections.id | Same school; historical/reference protection |
| routine_slots | period_id | routine_periods.id | Same school; historical/reference protection |
| routine_slots | class_subject_id | class_subjects.id | Same school; historical/reference protection |
| routine_slots | teacher_id | teachers.id | Same school; historical/reference protection |
| routine_slots | classroom_id | classrooms.id | Same school; historical/reference protection |
| routine_exceptions | routine_slot_id | routine_slots.id | Same school; historical/reference protection |
| routine_exceptions | replacement_teacher_id | teachers.id | Same school; historical/reference protection |

## Unresolved physical design (not silently implemented)
Explicit version coverage/series lineage, review fingerprint and dated publication/supersession, lock order and exclusion design; M04 exact period policy binding; M14 exception approval/apply metadata.

Changes must be proposed in STEP 00.06 with impact on earlier modules and exact DDL/test strategy. Existing shared objects must be reused. No invented approved columns for mapping gaps.
