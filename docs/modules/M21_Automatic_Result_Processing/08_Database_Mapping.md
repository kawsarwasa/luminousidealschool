> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-08 — Automatic Result Processing: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

#### `result_processing_batches`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `exam_class_id` | UUID | NOT NULL | exam_classes.id |
| `rule_snapshot` | JSONB | NOT NULL | — |
| `marks_snapshot_hash` | VARCHAR(64) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `processed_by` | UUID | NOT NULL | users.id |
| `processed_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** immutable approved batch; exact decimal rules

#### `results`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `batch_id` | UUID | NOT NULL | result_processing_batches.id |
| `version` | INTEGER | NOT NULL | — |
| `total_marks` | NUMERIC(10,2) | NULL | — |
| `gpa` | NUMERIC(5,2) | NULL | — |
| `result_status` | VARCHAR(20) | NOT NULL | — |
| `rank` | INTEGER | NULL | — |
| `publication_status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(candidate,version); one current published version; missing blocks publication

#### `subject_results`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `result_id` | UUID | NOT NULL | results.id |
| `candidate_subject_id` | UUID | NOT NULL | candidate_subjects.id |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `obtained_marks` | NUMERIC(8,2) | NULL | — |
| `percentage` | NUMERIC(8,4) | NULL | — |
| `grade` | VARCHAR(12) | NULL | — |
| `grade_point` | NUMERIC(5,2) | NULL | — |
| `pass_status` | VARCHAR(20) | NOT NULL | — |

**Constraints:** U(result,candidate_subject); same candidate; snapshot

#### `result_component_snapshots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `subject_result_id` | UUID | NOT NULL | subject_results.id |
| `component_type` | VARCHAR(40) | NOT NULL | — |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `obtained_marks` | NUMERIC(8,2) | NULL | — |
| `assessment_status` | VARCHAR(20) | NOT NULL | — |

**Constraints:** U(subject_result,component_type); immutable

#### `result_approvals`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | result_processing_batches.id |
| `reviewer_id` | UUID | NOT NULL | users.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `comments` | TEXT | NULL | — |
| `reviewed_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** append-only

#### `result_publications`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | result_processing_batches.id |
| `published_by` | UUID | NOT NULL | users.id |
| `published_at` | TIMESTAMPTZ | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL | — |

**Constraints:** one effective publication per approved batch

#### `result_revisions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `previous_result_id` | UUID | NOT NULL | results.id |
| `revised_result_id` | UUID | NOT NULL | results.id |
| `reason` | TEXT | NOT NULL | — |
| `approved_by` | UUID | NOT NULL | users.id |

**Constraints:** U(revised_result); same candidate; new version greater

## Reused sources
M04 grading_scale_versions; M05 users/approval; M20 exams/exam_classes/exam_candidates/candidate_subjects/marks_approvals; M06 historical enrollment

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| RP-IN-001 | exam | result_processing_batches.exam_id | same school/year |
| RP-IN-002 | exam class | result_processing_batches.exam_class_id | belongs to exam |
| RP-IN-003 | marks fingerprint | result_processing_batches.marks_snapshot_hash | verify M20 approval |
| RP-IN-004 | rule snapshot | result_processing_batches.rule_snapshot | approved M04/M20 versions, full precision and required policies |
| RP-IN-005 | candidate scope | exam_candidates (read) | eligible candidates only |
| RP-IN-006 | Context filters: year / exam / class / marks approval revision | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| RP-IN-007 | batch | results.batch_id | same exam class, frozen inputs |
| RP-IN-008 | component marks | result_component_snapshots.obtained_marks | read approved values, never edit |
| RP-IN-009 | component status | result_component_snapshots.assessment_status | preserve explicit source state |
| RP-IN-010 | optional/weight profile | result_processing_batches.rule_snapshot | configured complete, invalid blocks |
| RP-IN-011 | calculate confirmation | M21 batch service | idempotent; no direct result editing |
| RP-IN-012 | Context filters: year / exam / class / batch | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| RP-IN-013 | result batch | result_processing_batches.id | authorized version |
| RP-IN-014 | subject | candidate_subjects.exam_subject_id (read) | within exam class |
| RP-IN-015 | candidate | results.candidate_id | same scope |
| RP-IN-016 | format | render request only | PDF/XLSX no other scope |
| RP-IN-017 | merit policy | rule_snapshot | explicit enable/tie rule, otherwise no rank |
| RP-IN-018 | Context filters: year / exam / class / subject / batch | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| RP-IN-019 | batch | result_approvals.batch_id | exact immutable revision |
| RP-IN-020 | review decision | result_approvals.decision | M05 approval scope |
| RP-IN-021 | comments | result_approvals.comments | required on reject |
| RP-IN-022 | publish command | result_publications | approved and unchanged snapshot; server timestamp |
| RP-IN-023 | Context filters: year / exam / class / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| RP-IN-024 | prior result | result_revisions.previous_result_id | approved version for same candidate |
| RP-IN-025 | new result | result_revisions.revised_result_id | greater version; approved new batch |
| RP-IN-026 | reason | result_revisions.reason | authorized rationale |
| RP-IN-027 | source revision | result_processing_batches.marks_snapshot_hash | must use current approved corrected source |
| RP-IN-028 | Context filters: year / exam / class / candidate / revision | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

## Carry-forward gaps
| Gap | Finding | Target milestone |
| --- | --- | --- |
| G03 | Marks snapshots and approval lineage | Master hash exists but immutable snapshot payload and revision linkage, idempotency receipt, imports and correction authorization need physical design; hash alone cannot reconstruct approved marks. | 00.06/00.07, Phase11 |
| G04 | Result profile and batch revision | Confirm immutable rule JSON schema, exact rounding/weighted/optional policies, current published constraint and batch hash composition; actual school rules not verified. | 00.06/00.07, Phase12 |
| G05 | Issued documents | Confirm M04 document-number service, artifact retry receipt, issue supersession/revocation lineage, signed template and rendering metadata, actual Bengali print calibration. | 00.06/00.07, Phase11/12/16 |
| G07 | Promotion execution receipt | Resolve canonical enrollment lock order, batch fingerprint/idempotency, failure/reversal history and target year configuration with M06/M10/M12; no duplicate enrollment owner. | 00.06/00.07, Phase15 |
| G08 | Cross-module security and rendering | Exact accepted permission IDs, event names and envelopes, server endpoints, private files, session revocation, scoped imports, visual regression and performance need independent verification. No new permission role hardcoding. | 00.07, Phase01/02/16 |

## Transaction boundary
Read only until owner command. Scope and expected revision validated again under canonical locks; stable IDs, no competing lock order; approval and execution separate; idempotent retry returns receipt. Reconcile exact DB constraints, revision columns, indexes, rollback and migrations in 00.06; do not introduce undocumented columns in implementation.

## R2 logical constraints and index candidates

One current published result per candidate; exact batch/candidate/subject consistency and snapshot immutability. Partial unique current-published index candidate_id candidate for 00.06; index batches(exam_class_id,status), results(candidate_id,version), subject_results(candidate_subject_id). Rule JSON schema/version and snapshot payload hash composition require approval.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
