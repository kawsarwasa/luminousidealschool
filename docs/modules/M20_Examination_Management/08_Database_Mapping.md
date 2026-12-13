> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-08 — Examination Management: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

#### `exam_types`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |

**Constraints:** U(school_id,name)

#### `exams`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `exam_type_id` | UUID | NOT NULL | exam_types.id |
| `name` | VARCHAR(160) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(year,name); end>=start

#### `exam_classes`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `class_id` | UUID | NOT NULL | classes.id |
| `medium_id` | UUID | NOT NULL | school_mediums.id |
| `group_id` | UUID | NULL | academic_groups.id |

**Constraints:** U(exam,class,medium,group) NULLS NOT DISTINCT

#### `exam_rule_profiles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(120) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `rules` | JSONB | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,name,version); validated rules schema; approved immutable

#### `exam_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_class_id` | UUID | NOT NULL | exam_classes.id |
| `subject_id` | UUID | NOT NULL | subjects.id |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `grading_scale_version_id` | UUID | NOT NULL | grading_scale_versions.id |
| `rule_profile_version_id` | UUID | NOT NULL | exam_rule_profiles.id |
| `blueprint_id` | UUID | NULL | exam_blueprints.id |
| `duration_minutes` | INTEGER | NOT NULL | — |
| `instructions` | TEXT | NULL | — |

**Constraints:** U(exam_class,subject); full>0; version refs; duration>0

#### `exam_components`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `component_type` | VARCHAR(40) | NOT NULL | — |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `pass_marks` | NUMERIC(8,2) | NULL | — |
| `is_required` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(exam_subject,component_type); 0<=pass<=full; sum full marks at approval

#### `exam_schedules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `exam_date` | DATE | NOT NULL | — |
| `start_time` | TIME | NOT NULL | — |
| `end_time` | TIME | NOT NULL | — |
| `session_label` | VARCHAR(40) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** end>start; exam dates; candidate/room/teacher overlap checks

#### `exam_candidates`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_class_id` | UUID | NOT NULL | exam_classes.id |
| `enrollment_id` | UUID | NOT NULL | student_enrollments.id |
| `exam_roll` | VARCHAR(40) | NOT NULL | — |
| `eligibility_status` | VARCHAR(20) | NOT NULL; default pending | — |

**Constraints:** U(exam_class,enrollment); U(exam_class,exam_roll); validate year/class/medium/group

#### `candidate_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `assessment_status` | VARCHAR(20) | NOT NULL; default missing | — |

**Constraints:** U(candidate,exam_subject); same exam class; subject assigned

#### `exam_duties`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_schedule_id` | UUID | NOT NULL | exam_schedules.id |
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `classroom_id` | UUID | NULL | classrooms.id |
| `duty_type` | VARCHAR(30) | NOT NULL | — |

**Constraints:** U(schedule,teacher,duty_type); no time clash

#### `exam_paper_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `paper_id` | UUID | NOT NULL | question_papers.id |

**Constraints:** U(exam_subject,paper); approved matching paper

#### `marks`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_subject_id` | UUID | NOT NULL | candidate_subjects.id |
| `exam_component_id` | UUID | NOT NULL | exam_components.id |
| `obtained_marks` | NUMERIC(8,2) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default missing | — |
| `entered_by` | UUID | NULL | users.id |
| `remarks` | TEXT | NULL | — |

**Constraints:** U(candidate_subject,component); nonnegative <= full; component match; status/value consistency

#### `marks_import_batches`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `imported_by` | UUID | NOT NULL | users.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `error_summary` | JSONB | NULL | — |

**Constraints:** preview before commit; no silent partial imports

#### `marks_approvals`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `reviewer_id` | UUID | NOT NULL | users.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `reviewed_at` | TIMESTAMPTZ | NOT NULL | — |
| `comments` | TEXT | NULL | — |
| `marks_snapshot_hash` | VARCHAR(64) | NOT NULL | — |

**Constraints:** approval tied to marks snapshot/hash before result

#### `marks_change_history`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `mark_id` | UUID | NOT NULL | marks.id |
| `old_value` | NUMERIC(8,2) | NULL | — |
| `new_value` | NUMERIC(8,2) | NULL | — |
| `old_status` | VARCHAR(20) | NOT NULL | — |
| `new_status` | VARCHAR(20) | NOT NULL | — |
| `reason` | TEXT | NOT NULL | — |
| `changed_by` | UUID | NOT NULL | users.id |
| `approved_by` | UUID | NULL | users.id |

**Constraints:** append-only; approved correction invalidates pending result batch

## Reused sources
M04 academic_years/grading_scale_versions; M05 users/media_files/audit/approval; M06 student_enrollments/student_subjects; M07 teachers/assignments; M12 classes/class_sections/subjects/classrooms; M13 exam_syllabuses; M18 question_papers; M24 seat_plan_rooms

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| EX-IN-001 | exam type name | exam_types.name | trim, unique school, referenced type cannot delete |
| EX-IN-002 | exam name | exams.name | unique year/name |
| EX-IN-003 | academic year | exams.academic_year_id | M04 authorized year |
| EX-IN-004 | exam type | exams.exam_type_id | existing type |
| EX-IN-005 | start date | exams.start_date | within year policy |
| EX-IN-006 | end date | exams.end_date | not before start |
| EX-IN-007 | classes | exam_classes.class_id | valid M12 class per year |
| EX-IN-008 | medium | exam_classes.medium_id | enabled M04 medium |
| EX-IN-009 | group | exam_classes.group_id | M12 applicability |
| EX-IN-010 | subjects | exam_subjects.subject_id | eligible class combination |
| EX-IN-011 | full marks | exam_subjects.full_marks | positive, component sum exact |
| EX-IN-012 | component type | exam_components.component_type | configured unique type |
| EX-IN-013 | component maxima | exam_components.full_marks | 0 or positive per explicit rule, sum full marks |
| EX-IN-014 | component pass | exam_components.pass_marks | 0 to maximum, null only if rule permits |
| EX-IN-015 | required component | exam_components.is_required | configured no implicit omission |
| EX-IN-016 | pass profile | exam_subjects.rule_profile_version_id | approved version |
| EX-IN-017 | grading version | exam_subjects.grading_scale_version_id | approved M04 version |
| EX-IN-018 | syllabus version | exam_syllabuses.syllabus_id (M13) | same year/class/subject/medium, explicit combination |
| EX-IN-019 | duration | exam_subjects.duration_minutes | positive |
| EX-IN-020 | instructions | exam_subjects.instructions | plain safe text |
| EX-IN-021 | Context filters: academic year / exam type / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| EX-IN-022 | exam subject | exam_schedules.exam_subject_id | authorized exact scope |
| EX-IN-023 | exam date | exam_schedules.exam_date | within exam date range and approved calendar |
| EX-IN-024 | start time | exam_schedules.start_time | local school time |
| EX-IN-025 | end time | exam_schedules.end_time | start + configured duration; end after start |
| EX-IN-026 | session label | exam_schedules.session_label | label not session identity |
| EX-IN-027 | shift context | M12 class_sections.shift_id (derived) | not duplicate storage |
| EX-IN-028 | schedule constraints | proposed immutable job input; schema gap G02 | explicit calendar/rooms/locks, no invented job fields |
| EX-IN-029 | revision reason | M05 approval/audit; G01 | required on correction |
| EX-IN-030 | Context filters: year / exam / class / date / shift | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| EX-IN-031 | exam class | exam_candidates.exam_class_id | matches exam academic context |
| EX-IN-032 | enrollments | exam_candidates.enrollment_id | historical M06 enrollment within scope |
| EX-IN-033 | exam roll | exam_candidates.exam_roll | unique exam_class; preserve leading zero |
| EX-IN-034 | eligibility | exam_candidates.eligibility_status | approved rule; reason on exception |
| EX-IN-035 | candidate subjects | candidate_subjects.exam_subject_id | exact same class and actual enrollment subjects |
| EX-IN-036 | Context filters: year / exam / class / section / eligibility | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| EX-IN-037 | exam subject | exam_paper_assignments.exam_subject_id | matches approved paper context |
| EX-IN-038 | paper version | exam_paper_assignments.paper_id | M18 approved, no key access implied |
| EX-IN-039 | schedule | exam_duties.exam_schedule_id | valid revision |
| EX-IN-040 | classroom | exam_duties.classroom_id; M12/M24 | capacity and no overlap; no phantom room allocation |
| EX-IN-041 | teacher | exam_duties.teacher_id | active eligible teacher |
| EX-IN-042 | duty type | exam_duties.duty_type | approved allowlist, no time overlap |
| EX-IN-043 | Context filters: year / exam / subject / room / duty date | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| EX-IN-044 | candidate subject | marks.candidate_subject_id | authorized teacher + same exam context |
| EX-IN-045 | component | marks.exam_component_id | same exam subject |
| EX-IN-046 | obtained mark | marks.obtained_marks | 0..full, null for missing/absent/withheld as policy |
| EX-IN-047 | assessment status | marks.status; candidate_subjects.assessment_status derived by service | typed state, zero distinct |
| EX-IN-048 | remarks | marks.remarks | restricted safe text |
| EX-IN-049 | spreadsheet | marks_import_batches.file_id | approved xlsx template; size/type limits; no formulas executed |
| EX-IN-050 | import batch | marks_import_batches.id | preview exact rows, retry idempotent |
| EX-IN-051 | Context filters: year / exam / class / section / subject / component | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| EX-IN-052 | marks revision fingerprint | marks_approvals.marks_snapshot_hash | canonical approved snapshot, G03 |
| EX-IN-053 | review decision | marks_approvals.decision | M05 scoped reviewer; no self approval unless authorized |
| EX-IN-054 | review comments | marks_approvals.comments | reason on reject |
| EX-IN-055 | correction reason | marks_change_history.reason | required for approved correction |
| EX-IN-056 | expected revision | proposed revision metadata; G03 | server compares before apply |
| EX-IN-057 | Context filters: year / exam / subject / class / approval status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| EX-IN-058 | report scope | authorized source query | year/exam/class/subject/status; no raw unrestricted ID |
| EX-IN-059 | format | render request only | PDF/XLSX approved; private export |
| EX-IN-060 | as-of revision | source snapshot | display approved or draft state explicitly |
| EX-IN-061 | Context filters: year / exam / class / subject / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

## Carry-forward gaps
| Gap | Finding | Target milestone |
| --- | --- | --- |
| G01 | Exam schedule/eligibility lineage | Master exam_schedules lacks explicit revision/effective lineage and exam candidate eligibility decision history; propose version/lineage in 00.06, not silent columns. M20 current schedule and session contract must resolve before M23/M24 issue. | 00.06, Phase11 |
| G02 | Exam automatic scheduling | Master no dedicated exam solver job/room booking table. Need approved scheduling job, resource allocation authority and conflict/transaction design; no invented routine table reuse. | 00.06, Phase11 |
| G03 | Marks snapshots and approval lineage | Master hash exists but immutable snapshot payload and revision linkage, idempotency receipt, imports and correction authorization need physical design; hash alone cannot reconstruct approved marks. | 00.06/00.07, Phase11 |
| G04 | Result profile and batch revision | Confirm immutable rule JSON schema, exact rounding/weighted/optional policies, current published constraint and batch hash composition; actual school rules not verified. | 00.06/00.07, Phase12 |
| G05 | Issued documents | Confirm M04 document-number service, artifact retry receipt, issue supersession/revocation lineage, signed template and rendering metadata, actual Bengali print calibration. | 00.06/00.07, Phase11/12/16 |
| G06 | Seat plan resource/session | Define session identity, exact schedule revision mapping, competing room booking lock, layout size bounds, job snapshots and publication history; no unsupported physical columns. | 00.06/00.07, Phase11 |
| G08 | Cross-module security and rendering | Exact accepted permission IDs, event names and envelopes, server endpoints, private files, session revocation, scoped imports, visual regression and performance need independent verification. No new permission role hardcoding. | 00.07, Phase01/02/16 |

## Transaction boundary
Read only until owner command. Scope and expected revision validated again under canonical locks; stable IDs, no competing lock order; approval and execution separate; idempotent retry returns receipt. Reconcile exact DB constraints, revision columns, indexes, rollback and migrations in 00.06; do not introduce undocumented columns in implementation.

## R2 logical constraints and index candidates

Exam context and approval fingerprint; schedule revisions/booking and solver job storage are explicit 00.06 proposals. FK consistency, unique exam_class/enrollment and exam_class/roll, candidate_subject/component uniqueness, range and status constraints; cross-parent FK and component sum service validation. Index candidates exam_schedule(date,start,end), candidate(enrollment), marks(candidate_subject,component), marks_approvals(exam_subject,reviewed_at).

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
