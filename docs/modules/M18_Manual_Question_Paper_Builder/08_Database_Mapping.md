# M18-08 — Database Mapping | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative master column register
Logical baseline copied from Master SRS/DB (routine lines 1913 onward, ID replacement approved, question/paper families through M19). Inherited school-scoped UUID PK and audit columns follow approved master common convention; exact physical changes deferred. FK tenant equality, referenced history PROTECT/RESTRICT. No migrations.

| Table | Column | Type | Nullability | Default | FK target |
| --- | --- | --- | --- | --- | --- |
| question_papers | exam_subject_id | UUID | NOT NULL | — | exam_subjects.id |
| question_papers | title | VARCHAR(200) | NOT NULL | — | — |
| question_papers | set_code | VARCHAR(20) | NOT NULL | — | — |
| question_papers | source_type | VARCHAR(20) | NOT NULL | — | — |
| question_papers | version | INTEGER | NOT NULL | — | — |
| question_papers | duration_minutes | INTEGER | NOT NULL | — | — |
| question_papers | total_marks | NUMERIC(8,2) | NOT NULL | — | — |
| question_papers | template_version_id | UUID | NOT NULL | — | document_templates.id |
| question_papers | generation_job_id | UUID | NULL | — | question_generation_jobs.id |
| question_papers | language | VARCHAR(10) | NOT NULL | — | — |
| question_papers | status | VARCHAR(20) | NOT NULL | draft | — |
| paper_sections | paper_id | UUID | NOT NULL | — | question_papers.id |
| paper_sections | title | VARCHAR(120) | NOT NULL | — | — |
| paper_sections | question_type_id | UUID | NOT NULL | — | question_types.id |
| paper_sections | printed_count | INTEGER | NOT NULL | — | — |
| paper_sections | answer_count | INTEGER | NOT NULL | — | — |
| paper_sections | instructions | JSONB | NULL | — | — |
| paper_sections | answer_rule | JSONB | NULL | — | — |
| paper_sections | sort_order | INTEGER | NOT NULL | — | — |
| paper_questions | section_id | UUID | NOT NULL | — | paper_sections.id |
| paper_questions | question_version_id | UUID | NOT NULL | — | question_versions.id |
| paper_questions | question_number | VARCHAR(20) | NOT NULL | — | — |
| paper_questions | marks | NUMERIC(8,2) | NOT NULL | — | — |
| paper_questions | sort_order | INTEGER | NOT NULL | — | — |
| paper_questions | is_locked | BOOLEAN | NOT NULL | false | — |
| paper_question_options | paper_question_id | UUID | NOT NULL | — | paper_questions.id |
| paper_question_options | question_option_id | UUID | NOT NULL | — | question_options.id |
| paper_question_options | display_order | INTEGER | NOT NULL | — | — |
| paper_approvals | paper_id | UUID | NOT NULL | — | question_papers.id |
| paper_approvals | reviewer_id | UUID | NOT NULL | — | users.id |
| paper_approvals | decision | VARCHAR(20) | NOT NULL | — | — |
| paper_approvals | comments | TEXT | NULL | — | — |
| paper_approvals | reviewed_at | TIMESTAMPTZ | NOT NULL | — | — |
| paper_artifacts | paper_id | UUID | NOT NULL | — | question_papers.id |
| paper_artifacts | artifact_type | VARCHAR(30) | NOT NULL | — | — |
| paper_artifacts | file_id | UUID | NOT NULL | — | media_files.id |
| paper_artifacts | generated_at | TIMESTAMPTZ | NOT NULL | — | — |
| paper_artifacts | checksum | VARCHAR(64) | NOT NULL | — | — |

## Constraint and index register
| Table | Master/derived constraint | Index candidate (proposal; no duplicate unique index) |
| --- | --- | --- |
| question_papers | U(exam_subject,set_code,version); approved immutable; duration>0 | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| paper_sections | U(paper,sort_order); 0<=answer_count<=printed_count; explicit answer rule | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| paper_questions | U(section,sort_order); approved version; duplicate identity check across paper | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| paper_question_options | U(paper_question,display_order); U(paper_question,question_option); same version | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| paper_approvals | Append-only | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| paper_artifacts | Private; pinned version and checksum | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |

## Input-to-storage mapping
| ID | Field | Authority/storage | Rule |
| --- | --- | --- | --- |
| MP-IN-001 | exam subject ID | question_papers.exam_subject_id | M20 real authorized editable context; no placeholder |
| MP-IN-002 | set code | question_papers.set_code | <=20; unique version scope; required even single set |
| MP-IN-003 | source version | question_papers.id | Exact historical version; clone only |
| MP-IN-004 | title | question_papers.title | Nonblank <=200 |
| MP-IN-005 | duration minutes | question_papers.duration_minutes | Positive int; M20 authoritative; no conflicting override |
| MP-IN-006 | answerable total marks | question_papers.total_marks | Exact M20 Decimal target |
| MP-IN-007 | template | question_papers.template_version_id | Approved pinned document template |
| MP-IN-008 | language | question_papers.language | Approved enum, <=10 |
| MP-IN-009 | section name | paper_sections.title | Nonblank <=120 |
| MP-IN-010 | section type | paper_sections.question_type_id | Approved type policy |
| MP-IN-011 | printed count | paper_sections.printed_count | Nonnegative integer; positive for nonempty section |
| MP-IN-012 | answer count | paper_sections.answer_count | 0<=k<=n; nonempty section rules |
| MP-IN-013 | instructions | paper_sections.instructions | Safe typed content; consistent with answer rule |
| MP-IN-014 | answer rule | paper_sections.answer_rule | Explicit approved unequal-mark policy or equal-mark default |
| MP-IN-015 | selected versions | paper_questions.question_version_id | Approved exact eligible IDs; no duplicate identity |
| MP-IN-016 | ordered selection IDs | paper_questions.sort_order | Permutation of rows; unique stable order |
| MP-IN-017 | question number | paper_questions.question_number | Deterministic numbering; not user editable |
| MP-IN-018 | question marks | paper_questions.marks | Pinned question marks; no silent override |
| MP-IN-019 | option order | paper_question_options.display_order | Stable option ID permutation; exact same version |
| MP-IN-020 | preview type | query only | Question-only or authorized answer preview |
| MP-IN-021 | review decision/comment | paper_approvals.decision / comments | Scope, exact review revision; return reason required |
| MP-IN-022 | artifact type | paper_artifacts.artifact_type | Question PDF/DOCX or separately authorized key/scheme |
| MP-IN-023 | artifact file/hash | paper_artifacts.file_id / checksum | Private media, verified hash |
| MP-IN-024 | correction reason | shared audit/lineage (mapping gap) | Mandatory; M20 correction policy if issued |
| MP-CTX-001 | school context | M05 actor/session; not client-authoritative | Server-derived school ID; deny cross-school access |
| MP-CTX-002 | expected revision | shared concurrency contract; storage mapping gap if absent | Required mutable action; stale -> conflict, no write |
| MP-CTX-003 | operation ID | shared idempotency receipt; canonical contract | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| MP-CTX-004 | decision/reason | shared approval/audit where applicable | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Relationship register
| From | Column | To | Integrity |
| --- | --- | --- | --- |
| question_papers | exam_subject_id | exam_subjects.id | Same school; historical/reference protection |
| question_papers | template_version_id | document_templates.id | Same school; historical/reference protection |
| question_papers | generation_job_id | question_generation_jobs.id | Same school; historical/reference protection |
| paper_sections | paper_id | question_papers.id | Same school; historical/reference protection |
| paper_sections | question_type_id | question_types.id | Same school; historical/reference protection |
| paper_questions | section_id | paper_sections.id | Same school; historical/reference protection |
| paper_questions | question_version_id | question_versions.id | Same school; historical/reference protection |
| paper_question_options | paper_question_id | paper_questions.id | Same school; historical/reference protection |
| paper_question_options | question_option_id | question_options.id | Same school; historical/reference protection |
| paper_approvals | paper_id | question_papers.id | Same school; historical/reference protection |
| paper_approvals | reviewer_id | users.id | Same school; historical/reference protection |
| paper_artifacts | paper_id | question_papers.id | Same school; historical/reference protection |
| paper_artifacts | file_id | media_files.id | Same school; historical/reference protection |

## Unresolved physical design (not silently implemented)
Approval content/template/exam fingerprint, correction lineage and operation receipts; exact M20 authority and shared document template version semantics; artifact render state.

Changes must be proposed in STEP 00.06 with impact on earlier modules and exact DDL/test strategy. Existing shared objects must be reused. No invented approved columns for mapping gaps.
