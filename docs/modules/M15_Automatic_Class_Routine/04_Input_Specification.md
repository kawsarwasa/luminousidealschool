# M15-04 — Input Specification | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Input register
R required; O optional; C conditional; A automatic read-only. No implicit default except explicitly stated. IDs identify controls, not permission grants. FK selects must use M05 scoped query and server validation; all text is safely encoded. Action mapping identifies registered fields; extra action context such as selected record ID, filter state, review ID and fingerprint remains explicitly listed in Step01/04. Context controls apply when required, not universally mandatory.

| Field ID | Page | Field | Storage/authority | Req | Validation / source |
| --- | --- | --- | --- | --- | --- |
| AR-IN-001 | AR-P-01 | academic year | routine_generation_jobs.academic_year_id | R | Authorized M04 year |
| AR-IN-002 | AR-P-01 | selected class sections | routine_generation_inputs.input_snapshot.scope | R | Nonempty exact unique authorized IDs |
| AR-IN-003 | AR-P-01 | selected rooms | routine_generation_inputs.input_snapshot.rooms | R | Active authorized rooms |
| AR-IN-004 | AR-P-01 | source routine | routine_generation_jobs.source_routine_id | O | Exact revision and same school/year |
| AR-IN-005 | AR-P-01 | weekly requirements | routine_generation_inputs.input_snapshot.requirements | A | M12 weekly periods; null blocks readiness |
| AR-IN-006 | AR-P-01 | teacher assignments/availability | routine_generation_inputs.input_snapshot.teachers | A | M07/M09 effective and explicit policy |
| AR-IN-007 | AR-P-01 | working days/periods | routine_generation_inputs.input_snapshot.calendar | A | M04 configured snapshot; Mon=0 |
| AR-IN-008 | AR-P-02 | constraint type | routine_constraints.constraint_type | R | Allowlisted typed rules only |
| AR-IN-009 | AR-P-02 | parameters | routine_constraints.parameters | R | Per constraint schema, exact integers/time units |
| AR-IN-010 | AR-P-02 | hard flag | routine_constraints.is_hard_constraint | A | Baseline hard always true; no switch-off |
| AR-IN-011 | AR-P-02 | priority | routine_constraints.priority | O | Integer default0; soft rules only affect objective |
| AR-IN-012 | AR-P-02 | max daily/weekly classes | routine_generation_inputs.input_snapshot.workload | A/C | Approved M07 limit; override only scoped policy and reason |
| AR-IN-013 | AR-P-02 | max consecutive | routine_constraints.parameters | O | Positive integer if configured; classify hard/soft explicitly |
| AR-IN-014 | AR-P-02 | balance preference | routine_constraints.parameters | O | Approved soft enum, no effect on hard constraints |
| AR-IN-015 | AR-P-02 | time limit seconds | routine_generation_inputs.input_snapshot.time_limit_seconds | R | Positive bounded by deployment policy; no guessed default |
| AR-IN-016 | AR-P-03 | fixed and locked slot IDs | routine_generation_inputs.input_snapshot.fixed_slots | C | Exact source revision; no conflicting fixed slots |
| AR-IN-017 | AR-P-04 | algorithm version | routine_generation_jobs.algorithm_version | A | Pinned engine/config revision |
| AR-IN-018 | AR-P-04 | job ID | routine_generation_jobs.id | A | Server UUID; authorized lookup |
| AR-IN-019 | AR-P-04 | candidate/outcome | routine_generation_issues / proposed candidate persistence | A | Server validated typed outcome; no user override |
| AR-IN-020 | AR-P-05 | candidate hash | proposed job result binding | A | Immutable exact candidate hash; verify before owner import |
| AR-IN-021 | AR-P-05 | regen scope | routine_generation_inputs.input_snapshot.regen_scope | C | Subset of source scope; freeze out-of-scope slots |
| AR-IN-022 | AR-P-05 | slot change | M14 canonical slot service | C | M14 input rules apply; no duplicate table |
| AR-IN-023 | AR-P-06 | diagnostic filters | query only | O | Job/section/constraint/teacher; permission scoped |
| AR-IN-024 | AR-P-07 | result draft | routine_generation_jobs.result_routine_id | A | M14 created draft only; source revalidation required |
| AR-CTX-001 | All applicable pages | school context | M05 actor/session; not client-authoritative | A | Server-derived school ID; deny cross-school access |
| AR-CTX-002 | All applicable pages | expected revision | shared concurrency contract; storage mapping gap if absent | C | Required mutable action; stale -> conflict, no write |
| AR-CTX-003 | All applicable pages | operation ID | shared idempotency receipt; canonical contract | C | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| AR-CTX-004 | All applicable pages | decision/reason | shared approval/audit where applicable | C | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Action input and placement
| Function | Page | Action | Required action-specific context (from Step01) | Mapped registered fields (plus applicable CTX-001–004) |
| --- | --- | --- | --- | --- |
| AR-F-001 | AR-P-01 | configure | year; sections; rooms; optional source version | AR-IN-001, AR-IN-002, AR-IN-003, AR-IN-004 |
| AR-F-002 | AR-P-01 | read | scope; year | AR-IN-001, AR-IN-002, AR-IN-005 |
| AR-F-003 | AR-P-01 | read | year; assignments; availability; approved leave | AR-IN-001, AR-IN-002, AR-IN-006 |
| AR-F-004 | AR-P-01 | read | year; shift; period configuration | AR-IN-001, AR-IN-007 |
| AR-F-005 | AR-P-01 | validate | scope; source versions | AR-IN-001, AR-IN-002, AR-IN-003, AR-IN-005, AR-IN-006, AR-IN-007 |
| AR-F-006 | AR-P-02 | configure | typed rule; valid policy parameters | AR-IN-008, AR-IN-009, AR-IN-010 |
| AR-F-007 | AR-P-02 | configure | balancing preference; priority | AR-IN-008, AR-IN-009, AR-IN-011, AR-IN-014 |
| AR-F-008 | AR-P-02 | configure | explicit authorized override; reason | AR-IN-012 |
| AR-F-009 | AR-P-02 | configure | bounded positive limit | AR-IN-015 |
| AR-F-010 | AR-P-03 | configure | source version; selected slots | AR-IN-004, AR-IN-016 |
| AR-F-011 | AR-P-03 | validate | fixed slots; scope | AR-IN-004, AR-IN-016 |
| AR-F-012 | AR-P-04 | prepare | normalized inputs; source revisions; algorithm version | AR-IN-001, AR-IN-002, AR-IN-003, AR-IN-004, AR-IN-005, AR-IN-006, AR-IN-007, AR-IN-008, AR-IN-009, AR-IN-010, AR-IN-011, AR-IN-012, AR-IN-013, AR-IN-014, AR-IN-015, AR-IN-016, AR-IN-017 |
| AR-F-013 | AR-P-04 | generate | snapshot; operation ID | AR-IN-018 |
| AR-F-014 | AR-P-04 | read | job ID | AR-IN-018 |
| AR-F-015 | AR-P-04 | cancel | job; reason; revision | AR-IN-018 |
| AR-F-016 | AR-P-04 | process_result | job; solver outcome; candidate | AR-IN-018, AR-IN-019, AR-IN-020 |
| AR-F-017 | AR-P-05 | read | job; source version | AR-IN-004, AR-IN-018, AR-IN-019 |
| AR-F-018 | AR-P-05 | apply_draft | job; candidate hash; operation ID | AR-IN-018, AR-IN-020 |
| AR-F-019 | AR-P-05 | regenerate | existing draft; unlocked scope; fixed slots | AR-IN-004, AR-IN-016, AR-IN-021, AR-IN-024 |
| AR-F-020 | AR-P-05 | edit_via_owner | draft; slot change; revision | AR-IN-022, AR-IN-024 |
| AR-F-021 | AR-P-06 | read | job; section; requirement | AR-IN-018, AR-IN-023 |
| AR-F-022 | AR-P-06 | read | job; rule; affected entity | AR-IN-018, AR-IN-023 |
| AR-F-023 | AR-P-06 | report | candidate; teacher/day/week | AR-IN-018, AR-IN-019, AR-IN-023 |
| AR-F-024 | AR-P-06 | export | job; authorized scope | AR-IN-018, AR-IN-023 |
| AR-F-025 | AR-P-07 | validate | result draft; current providers | AR-IN-024 |
| AR-F-026 | AR-P-07 | submit_via_owner | result draft; current revision | AR-IN-024 |

## Error contract
INVALID_INPUT: field-level errors; FORBIDDEN: no sensitive data; CONFLICT: stale/duplicate; DEPENDENCY_UNAVAILABLE: source cannot verify; successful mutation returns authoritative revision/receipt. No write on failure.
