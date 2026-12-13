# M14-04 — Input Specification | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Input register
R required; O optional; C conditional; A automatic read-only. No implicit default except explicitly stated. IDs identify controls, not permission grants. FK selects must use M05 scoped query and server validation; all text is safely encoded. Action mapping identifies registered fields; extra action context such as selected record ID, filter state, review ID and fingerprint remains explicitly listed in Step01/04. Context controls apply when required, not universally mandatory.

| Field ID | Page | Field | Storage/authority | Req | Validation / source |
| --- | --- | --- | --- | --- | --- |
| MR-IN-001 | MR-P-01 | name | routine_versions.name | R | Text 1–160; trimmed; nonblank |
| MR-IN-002 | MR-P-01 | academic year | routine_versions.academic_year_id | R | Authorized M04 year; exact UUID |
| MR-IN-003 | MR-P-01 | effective from | routine_versions.effective_from | R | Within year; inclusive |
| MR-IN-004 | MR-P-01 | effective to | routine_versions.effective_to | O | Within year; >= from; null only open to year end |
| MR-IN-005 | MR-P-01 | source version | routine_versions.id | C | Clone/history only; same school; read only reference |
| MR-IN-006 | MR-P-01 | coverage section IDs | proposed scope registry; no baseline column | R | Exact authorized M12 section tuples; no wildcard |
| MR-IN-007 | MR-P-02 | shift | routine_periods.shift_id | C | Exact M12 shift or explicit null per AC-D03 |
| MR-IN-008 | MR-P-02 | weekday | routine_periods.weekday | A | M04 Mon=0..Sun=6 |
| MR-IN-009 | MR-P-02 | period no | routine_periods.period_no | A | Positive configured index |
| MR-IN-010 | MR-P-02 | start and end | routine_periods.start_time / end_time | A | Configured snapshot; start<end; within shift |
| MR-IN-011 | MR-P-02 | period type | routine_periods.period_type | A | Approved teaching/break definition |
| MR-IN-012 | MR-P-03 | class section | routine_slots.class_section_id | R | Exact active tuple in year and authorized scope |
| MR-IN-013 | MR-P-03 | period | routine_slots.period_id | R | Belongs to selected version; teaching only |
| MR-IN-014 | MR-P-03 | class subject | routine_slots.class_subject_id | R | Exact class/medium/group applicability |
| MR-IN-015 | MR-P-03 | teacher | routine_slots.teacher_id | R | M07 assigned and eligible; date and availability |
| MR-IN-016 | MR-P-03 | room | routine_slots.classroom_id | R | Active, capacity sufficient; no time overlap |
| MR-IN-017 | MR-P-03 | lock flag | routine_slots.is_locked | O | Boolean false default; unlock scoped and audited |
| MR-IN-018 | MR-P-03 | remarks | routine_slots.remarks | O | Plain text; bounded by approved policy |
| MR-IN-019 | MR-P-03 | slot IDs | routine_slots.id | C | Move/remove/copy/lock; exact authorized selection |
| MR-IN-020 | MR-P-04 | validation effective interval | routine_versions effective dates (derived) | A | Full scope; no user override of hard criteria |
| MR-IN-021 | MR-P-04 | teacher/day/week filter | query only | O | Exact M04 school date/week; scope intersect |
| MR-IN-022 | MR-P-05 | review decision | shared approval record (mapping gap) | R | Approve/return; no default self approval |
| MR-IN-023 | MR-P-05 | validation fingerprint | shared approval binding (mapping gap) | A | Server exact draft hash and dependency revision |
| MR-IN-024 | MR-P-06 | exception date | routine_exceptions.exception_date | R | Exact effective teaching occurrence; not closed day |
| MR-IN-025 | MR-P-06 | replacement teacher | routine_exceptions.replacement_teacher_id | R | Required for replacement-only policy; verify M07/M09 |
| MR-IN-026 | MR-P-06 | reason | routine_exceptions.reason | R | Nonblank plain text |
| MR-IN-027 | MR-P-07 | effective view date | query only | R | School-local date; published range |
| MR-IN-028 | MR-P-07 | view dimension | query only | R | Class/teacher/room/shift within authorized scope |
| MR-IN-029 | MR-P-07 | export format | query only | R | PDF/print; no answer or private leave reason |
| MR-CTX-001 | All applicable pages | school context | M05 actor/session; not client-authoritative | A | Server-derived school ID; deny cross-school access |
| MR-CTX-002 | All applicable pages | expected revision | shared concurrency contract; storage mapping gap if absent | C | Required mutable action; stale -> conflict, no write |
| MR-CTX-003 | All applicable pages | operation ID | shared idempotency receipt; canonical contract | C | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| MR-CTX-004 | All applicable pages | decision/reason | shared approval/audit where applicable | C | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Action input and placement
| Function | Page | Action | Required action-specific context (from Step01) | Mapped registered fields (plus applicable CTX-001–004) |
| --- | --- | --- | --- | --- |
| MR-F-001 | MR-P-01 | read | academic year; state; effective date | MR-IN-002, MR-IN-027, MR-IN-028 |
| MR-F-002 | MR-P-01 | create | name; year; effective from/to; authorized scope | MR-IN-001, MR-IN-002, MR-IN-003, MR-IN-004, MR-IN-006 |
| MR-F-003 | MR-P-01 | clone | source version; target effective date; new name/version | MR-IN-005, MR-IN-001, MR-IN-003, MR-IN-004, MR-IN-006 |
| MR-F-004 | MR-P-01 | read_history | version/series ID | MR-IN-005 |
| MR-F-005 | MR-P-01 | archive | draft ID; reason; expected revision | MR-IN-005 |
| MR-F-006 | MR-P-02 | read | year; shift; weekday | MR-IN-002, MR-IN-007, MR-IN-008 |
| MR-F-007 | MR-P-02 | configure | draft version; approved configuration refs | MR-IN-005, MR-IN-007, MR-IN-008, MR-IN-009, MR-IN-010, MR-IN-011 |
| MR-F-008 | MR-P-02 | read | version; shift; day | MR-IN-005, MR-IN-007, MR-IN-008, MR-IN-011 |
| MR-F-009 | MR-P-03 | read | version; class section | MR-IN-005, MR-IN-012 |
| MR-F-010 | MR-P-03 | create_slot | section; period; subject; teacher; room | MR-IN-005, MR-IN-012, MR-IN-013, MR-IN-014, MR-IN-015, MR-IN-016, MR-IN-017, MR-IN-018 |
| MR-F-011 | MR-P-03 | move_slot | slot; target period; revision | MR-IN-005, MR-IN-019, MR-IN-013 |
| MR-F-012 | MR-P-03 | edit_slot | slot; teacher/subject/room; revision | MR-IN-005, MR-IN-019, MR-IN-014, MR-IN-015, MR-IN-016 |
| MR-F-013 | MR-P-03 | remove_slot | slot; reason; revision | MR-IN-005, MR-IN-019 |
| MR-F-014 | MR-P-03 | lock_slot | slot; lock state; reason; revision | MR-IN-005, MR-IN-019, MR-IN-017 |
| MR-F-015 | MR-P-03 | copy_slots | source slots; target scope; revision | MR-IN-005, MR-IN-019, MR-IN-006, MR-IN-013 |
| MR-F-016 | MR-P-04 | validate | version; applicable effective interval | MR-IN-005, MR-IN-020 |
| MR-F-017 | MR-P-04 | validate | slot; effective date/day | MR-IN-005, MR-IN-019, MR-IN-027 |
| MR-F-018 | MR-P-04 | read | teacher; week/date; version | MR-IN-005, MR-IN-021 |
| MR-F-019 | MR-P-04 | validate | section; subject; requirement version | MR-IN-005, MR-IN-012, MR-IN-014 |
| MR-F-020 | MR-P-04 | read | changed dependency; version/date | MR-IN-005, MR-IN-020 |
| MR-F-021 | MR-P-05 | submit | draft revision; scope; validation fingerprint | MR-IN-005, MR-IN-023 |
| MR-F-022 | MR-P-05 | review | review ID; decision; reason | MR-IN-005, MR-IN-022, MR-IN-023 |
| MR-F-023 | MR-P-05 | publish | approved revision; effective range; operation ID | MR-IN-005, MR-IN-003, MR-IN-004, MR-IN-006, MR-IN-023 |
| MR-F-024 | MR-P-06 | create_exception | slot; date; replacement; reason | MR-IN-005, MR-IN-019, MR-IN-024, MR-IN-025, MR-IN-026 |
| MR-F-025 | MR-P-06 | review_exception | exception; revision; decision | MR-IN-024, MR-IN-022, MR-IN-026 |
| MR-F-026 | MR-P-06 | apply_exception | approved exception; operation ID | MR-IN-024, MR-IN-026 |
| MR-F-027 | MR-P-07 | read_published | date; class/teacher/room/shift | MR-IN-027, MR-IN-028 |
| MR-F-028 | MR-P-07 | export | authorized view; exact version/date; format | MR-IN-005, MR-IN-027, MR-IN-028, MR-IN-029 |
| MR-F-029 | MR-P-07 | report | version; teacher/section; status | MR-IN-005, MR-IN-021, MR-IN-028 |

## Error contract
INVALID_INPUT: field-level errors; FORBIDDEN: no sensitive data; CONFLICT: stale/duplicate; DEPENDENCY_UNAVAILABLE: source cannot verify; successful mutation returns authoritative revision/receipt. No write on failure.
