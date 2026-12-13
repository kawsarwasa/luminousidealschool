# M19-08 — Database Mapping | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative master column register
Logical baseline copied from Master SRS/DB (routine lines 1913 onward, ID replacement approved, question/paper families through M19). Inherited school-scoped UUID PK and audit columns follow approved master common convention; exact physical changes deferred. FK tenant equality, referenced history PROTECT/RESTRICT. No migrations.

| Table | Column | Type | Nullability | Default | FK target |
| --- | --- | --- | --- | --- | --- |
| exam_blueprints | name | VARCHAR(160) | NOT NULL | — | — |
| exam_blueprints | class_id | UUID | NOT NULL | — | classes.id |
| exam_blueprints | subject_id | UUID | NOT NULL | — | subjects.id |
| exam_blueprints | total_marks | NUMERIC(8,2) | NOT NULL | — | — |
| exam_blueprints | version | INTEGER | NOT NULL | — | — |
| exam_blueprints | status | VARCHAR(20) | NOT NULL | draft | — |
| blueprint_sections | blueprint_id | UUID | NOT NULL | — | exam_blueprints.id |
| blueprint_sections | title | VARCHAR(120) | NOT NULL | — | — |
| blueprint_sections | question_type_id | UUID | NOT NULL | — | question_types.id |
| blueprint_sections | printed_count | INTEGER | NOT NULL | — | — |
| blueprint_sections | answer_count | INTEGER | NOT NULL | — | — |
| blueprint_sections | marks_per_question | NUMERIC(8,2) | NULL | — | — |
| blueprint_sections | answer_rule | JSONB | NULL | — | — |
| blueprint_sections | sort_order | INTEGER | NOT NULL | — | — |
| blueprint_chapter_rules | blueprint_section_id | UUID | NOT NULL | — | blueprint_sections.id |
| blueprint_chapter_rules | chapter_id | UUID | NOT NULL | — | chapters.id |
| blueprint_chapter_rules | target_count | INTEGER | NULL | — | — |
| blueprint_chapter_rules | target_marks | NUMERIC(8,2) | NULL | — | — |
| blueprint_difficulty_rules | blueprint_section_id | UUID | NOT NULL | — | blueprint_sections.id |
| blueprint_difficulty_rules | difficulty | VARCHAR(12) | NOT NULL | — | — |
| blueprint_difficulty_rules | target_percentage | NUMERIC(5,2) | NOT NULL | — | — |
| question_generation_jobs | exam_subject_id | UUID | NOT NULL | — | exam_subjects.id |
| question_generation_jobs | blueprint_id | UUID | NOT NULL | — | exam_blueprints.id |
| question_generation_jobs | set_count | SMALLINT | NOT NULL | — | — |
| question_generation_jobs | random_seed | BIGINT | NOT NULL | — | — |
| question_generation_jobs | status | VARCHAR(20) | NOT NULL | queued | — |
| question_generation_jobs | algorithm_version | VARCHAR(40) | NOT NULL | — | — |
| question_generation_jobs | shuffle_options | BOOLEAN | NOT NULL | false | — |
| question_generation_jobs | requested_by | UUID | NOT NULL | — | users.id |
| question_generation_inputs | job_id | UUID | NOT NULL | — | question_generation_jobs.id |
| question_generation_inputs | rules_snapshot | JSONB | NOT NULL | — | — |
| generation_excluded_exams | job_id | UUID | NOT NULL | — | question_generation_jobs.id |
| generation_excluded_exams | exam_id | UUID | NOT NULL | — | exams.id |
| question_generation_issues | job_id | UUID | NOT NULL | — | question_generation_jobs.id |
| question_generation_issues | issue_type | VARCHAR(60) | NOT NULL | — | — |
| question_generation_issues | required_count | INTEGER | NULL | — | — |
| question_generation_issues | available_count | INTEGER | NULL | — | — |
| question_generation_issues | details | TEXT | NOT NULL | — | — |

## Constraint and index register
| Table | Master/derived constraint | Index candidate (proposal; no duplicate unique index) |
| --- | --- | --- |
| exam_blueprints | U(school_id,name,class_id,subject_id,version); approved immutable | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| blueprint_sections | 0<=answer_count<=printed_count; exact answerable total | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| blueprint_chapter_rules | U(section,chapter); at least one target; nonnegative | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| blueprint_difficulty_rules | U(section,difficulty); sum100 when used; deterministic rounding | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_generation_jobs | set_count>0; immutable inputs | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_generation_inputs | U(job_id); include locks, topic scope, selection rules | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| generation_excluded_exams | U(job,exam) | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_generation_issues | Job diagnostic; no raw answer or unauthorized data | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |

## Input-to-storage mapping
| ID | Field | Authority/storage | Rule |
| --- | --- | --- | --- |
| AG-IN-001 | blueprint name | exam_blueprints.name | Nonblank <=160 |
| AG-IN-002 | class | exam_blueprints.class_id | Authorized M12 class |
| AG-IN-003 | subject | exam_blueprints.subject_id | Exact authorized subject applicability |
| AG-IN-004 | total marks | exam_blueprints.total_marks | Positive Decimal(8,2); exam target check later |
| AG-IN-005 | blueprint version | exam_blueprints.version | Immutable approved version sequence |
| AG-IN-006 | section title | blueprint_sections.title | Nonblank <=120 |
| AG-IN-007 | question type | blueprint_sections.question_type_id | Approved type policy |
| AG-IN-008 | printed count | blueprint_sections.printed_count | Positive integer per nonempty section |
| AG-IN-009 | answer count | blueprint_sections.answer_count | 0<=k<=n; approved answer rule |
| AG-IN-010 | marks per question | blueprint_sections.marks_per_question | Positive Decimal(8,2), equal-mark default |
| AG-IN-011 | answer rule | blueprint_sections.answer_rule | Explicit optional rule if unequal marks |
| AG-IN-012 | chapter ID | blueprint_chapter_rules.chapter_id | Exact pinned syllabus hierarchy |
| AG-IN-013 | target count | blueprint_chapter_rules.target_count | Nonnegative; at least count or marks |
| AG-IN-014 | target marks | blueprint_chapter_rules.target_marks | Nonnegative exact Decimal |
| AG-IN-015 | difficulty | blueprint_difficulty_rules.difficulty | easy/medium/hard |
| AG-IN-016 | target percentage | blueprint_difficulty_rules.target_percentage | 0..100; sum100; largest remainder |
| AG-IN-017 | topic IDs and policy | question_generation_inputs.rules_snapshot / blueprint persistence gap | Exact syllabus scope; explicit type/units |
| AG-IN-018 | exam subject | question_generation_jobs.exam_subject_id | Real M20 context; no invented exam rows |
| AG-IN-019 | blueprint | question_generation_jobs.blueprint_id | Exact approved version compatible with exam |
| AG-IN-020 | excluded exams | generation_excluded_exams.exam_id | Authorized historical IDs; source available |
| AG-IN-021 | set count | question_generation_jobs.set_count | Positive; default1 per Master; bounded policy |
| AG-IN-022 | shuffle | question_generation_jobs.shuffle_options | Boolean false; only eligible MCQ |
| AG-IN-023 | locked rows | question_generation_inputs.rules_snapshot.locked_versions | Exact source draft/version; valid eligible IDs |
| AG-IN-024 | cross-set selection policy | question_generation_inputs.rules_snapshot.selection_rule | Approved enum; default no overlap proposed |
| AG-IN-025 | random seed | question_generation_jobs.random_seed | Pinned BIGINT; server generated; audit |
| AG-IN-026 | algorithm version | question_generation_jobs.algorithm_version | Pinned engine and policy version |
| AG-IN-027 | job ID | question_generation_jobs.id | Server UUID; authorized scope |
| AG-IN-028 | candidate/outcome | proposed result binding / question_generation_issues | Typed status; exact candidate checksum |
| AG-IN-029 | candidate set hash | proposed operation binding | Verified immutable candidate; no user override |
| AG-IN-030 | replacement version | M18 paper_questions.question_version_id | Exact eligible version; revalidate whole blueprint |
| AG-IN-031 | diagnostic filter | query only | Job/set/section/rule; scope; no raw answers |
| AG-IN-032 | draft ID/revision | M18 canonical paper service | Exact authorized draft; owner revalidate and submit |
| AG-CTX-001 | school context | M05 actor/session; not client-authoritative | Server-derived school ID; deny cross-school access |
| AG-CTX-002 | expected revision | shared concurrency contract; storage mapping gap if absent | Required mutable action; stale -> conflict, no write |
| AG-CTX-003 | operation ID | shared idempotency receipt; canonical contract | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| AG-CTX-004 | decision/reason | shared approval/audit where applicable | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Relationship register
| From | Column | To | Integrity |
| --- | --- | --- | --- |
| exam_blueprints | class_id | classes.id | Same school; historical/reference protection |
| exam_blueprints | subject_id | subjects.id | Same school; historical/reference protection |
| blueprint_sections | blueprint_id | exam_blueprints.id | Same school; historical/reference protection |
| blueprint_sections | question_type_id | question_types.id | Same school; historical/reference protection |
| blueprint_chapter_rules | blueprint_section_id | blueprint_sections.id | Same school; historical/reference protection |
| blueprint_chapter_rules | chapter_id | chapters.id | Same school; historical/reference protection |
| blueprint_difficulty_rules | blueprint_section_id | blueprint_sections.id | Same school; historical/reference protection |
| question_generation_jobs | exam_subject_id | exam_subjects.id | Same school; historical/reference protection |
| question_generation_jobs | blueprint_id | exam_blueprints.id | Same school; historical/reference protection |
| question_generation_jobs | requested_by | users.id | Same school; historical/reference protection |
| question_generation_inputs | job_id | question_generation_jobs.id | Same school; historical/reference protection |
| generation_excluded_exams | job_id | question_generation_jobs.id | Same school; historical/reference protection |
| generation_excluded_exams | exam_id | exams.id | Same school; historical/reference protection |
| question_generation_issues | job_id | question_generation_jobs.id | Same school; historical/reference protection |

## Unresolved physical design (not silently implemented)
Blueprint topic/cross-set policy persistence, candidate and solver status/time/cancellation metadata, exact seed/replay receipt; M20 authority and exclusion source.

Changes must be proposed in STEP 00.06 with impact on earlier modules and exact DDL/test strategy. Existing shared objects must be reused. No invented approved columns for mapping gaps.
