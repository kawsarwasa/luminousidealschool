# M15-08 — Database Mapping | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative master column register
Logical baseline copied from Master SRS/DB (routine lines 1913 onward, ID replacement approved, question/paper families through M19). Inherited school-scoped UUID PK and audit columns follow approved master common convention; exact physical changes deferred. FK tenant equality, referenced history PROTECT/RESTRICT. No migrations.

| Table | Column | Type | Nullability | Default | FK target |
| --- | --- | --- | --- | --- | --- |
| routine_generation_jobs | academic_year_id | UUID | NOT NULL | — | academic_years.id |
| routine_generation_jobs | source_routine_id | UUID | NULL | — | routine_versions.id |
| routine_generation_jobs | result_routine_id | UUID | NULL | — | routine_versions.id |
| routine_generation_jobs | status | VARCHAR(20) | NOT NULL | queued | — |
| routine_generation_jobs | requested_by | UUID | NOT NULL | — | users.id |
| routine_generation_jobs | started_at | TIMESTAMPTZ | NULL | — | — |
| routine_generation_jobs | completed_at | TIMESTAMPTZ | NULL | — | — |
| routine_generation_jobs | solver_status | VARCHAR(30) | NULL | — | — |
| routine_generation_jobs | algorithm_version | VARCHAR(40) | NOT NULL | — | — |
| routine_constraints | academic_year_id | UUID | NOT NULL | — | academic_years.id |
| routine_constraints | constraint_type | VARCHAR(60) | NOT NULL | — | — |
| routine_constraints | parameters | JSONB | NOT NULL | — | — |
| routine_constraints | is_hard_constraint | BOOLEAN | NOT NULL | — | — |
| routine_constraints | priority | INTEGER | NOT NULL | 0 | — |
| routine_generation_inputs | job_id | UUID | NOT NULL | — | routine_generation_jobs.id |
| routine_generation_inputs | input_snapshot | JSONB | NOT NULL | — | — |
| routine_generation_issues | job_id | UUID | NOT NULL | — | routine_generation_jobs.id |
| routine_generation_issues | issue_type | VARCHAR(60) | NOT NULL | — | — |
| routine_generation_issues | description | TEXT | NOT NULL | — | — |
| routine_generation_issues | details | JSONB | NULL | — | — |

## Constraint and index register
| Table | Master/derived constraint | Index candidate (proposal; no duplicate unique index) |
| --- | --- | --- |
| routine_generation_jobs | Valid job transitions; timeout != infeasible | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| routine_constraints | Typed parameter validation; baseline hard rules cannot be disabled | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| routine_generation_inputs | U(job_id); immutable input | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| routine_generation_issues | Append-only diagnostics | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |

## Input-to-storage mapping
| ID | Field | Authority/storage | Rule |
| --- | --- | --- | --- |
| AR-IN-001 | academic year | routine_generation_jobs.academic_year_id | Authorized M04 year |
| AR-IN-002 | selected class sections | routine_generation_inputs.input_snapshot.scope | Nonempty exact unique authorized IDs |
| AR-IN-003 | selected rooms | routine_generation_inputs.input_snapshot.rooms | Active authorized rooms |
| AR-IN-004 | source routine | routine_generation_jobs.source_routine_id | Exact revision and same school/year |
| AR-IN-005 | weekly requirements | routine_generation_inputs.input_snapshot.requirements | M12 weekly periods; null blocks readiness |
| AR-IN-006 | teacher assignments/availability | routine_generation_inputs.input_snapshot.teachers | M07/M09 effective and explicit policy |
| AR-IN-007 | working days/periods | routine_generation_inputs.input_snapshot.calendar | M04 configured snapshot; Mon=0 |
| AR-IN-008 | constraint type | routine_constraints.constraint_type | Allowlisted typed rules only |
| AR-IN-009 | parameters | routine_constraints.parameters | Per constraint schema, exact integers/time units |
| AR-IN-010 | hard flag | routine_constraints.is_hard_constraint | Baseline hard always true; no switch-off |
| AR-IN-011 | priority | routine_constraints.priority | Integer default0; soft rules only affect objective |
| AR-IN-012 | max daily/weekly classes | routine_generation_inputs.input_snapshot.workload | Approved M07 limit; override only scoped policy and reason |
| AR-IN-013 | max consecutive | routine_constraints.parameters | Positive integer if configured; classify hard/soft explicitly |
| AR-IN-014 | balance preference | routine_constraints.parameters | Approved soft enum, no effect on hard constraints |
| AR-IN-015 | time limit seconds | routine_generation_inputs.input_snapshot.time_limit_seconds | Positive bounded by deployment policy; no guessed default |
| AR-IN-016 | fixed and locked slot IDs | routine_generation_inputs.input_snapshot.fixed_slots | Exact source revision; no conflicting fixed slots |
| AR-IN-017 | algorithm version | routine_generation_jobs.algorithm_version | Pinned engine/config revision |
| AR-IN-018 | job ID | routine_generation_jobs.id | Server UUID; authorized lookup |
| AR-IN-019 | candidate/outcome | routine_generation_issues / proposed candidate persistence | Server validated typed outcome; no user override |
| AR-IN-020 | candidate hash | proposed job result binding | Immutable exact candidate hash; verify before owner import |
| AR-IN-021 | regen scope | routine_generation_inputs.input_snapshot.regen_scope | Subset of source scope; freeze out-of-scope slots |
| AR-IN-022 | slot change | M14 canonical slot service | M14 input rules apply; no duplicate table |
| AR-IN-023 | diagnostic filters | query only | Job/section/constraint/teacher; permission scoped |
| AR-IN-024 | result draft | routine_generation_jobs.result_routine_id | M14 created draft only; source revalidation required |
| AR-CTX-001 | school context | M05 actor/session; not client-authoritative | Server-derived school ID; deny cross-school access |
| AR-CTX-002 | expected revision | shared concurrency contract; storage mapping gap if absent | Required mutable action; stale -> conflict, no write |
| AR-CTX-003 | operation ID | shared idempotency receipt; canonical contract | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| AR-CTX-004 | decision/reason | shared approval/audit where applicable | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Relationship register
| From | Column | To | Integrity |
| --- | --- | --- | --- |
| routine_generation_jobs | academic_year_id | academic_years.id | Same school; historical/reference protection |
| routine_generation_jobs | source_routine_id | routine_versions.id | Same school; historical/reference protection |
| routine_generation_jobs | result_routine_id | routine_versions.id | Same school; historical/reference protection |
| routine_generation_jobs | requested_by | users.id | Same school; historical/reference protection |
| routine_constraints | academic_year_id | academic_years.id | Same school; historical/reference protection |
| routine_generation_inputs | job_id | routine_generation_jobs.id | Same school; historical/reference protection |
| routine_generation_issues | job_id | routine_generation_jobs.id | Same school; historical/reference protection |

## Unresolved physical design (not silently implemented)
Candidate storage/immutable hash and cancellation receipt, validated constraint schema, solver version and job limits; no new physical columns assumed.

Changes must be proposed in STEP 00.06 with impact on earlier modules and exact DDL/test strategy. Existing shared objects must be reused. No invented approved columns for mapping gaps.
