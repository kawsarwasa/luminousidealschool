> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-08 — Student Promotion: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

#### `promotion_batches`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `source_year_id` | UUID | NOT NULL | academic_years.id |
| `target_year_id` | UUID | NOT NULL | academic_years.id |
| `result_batch_id` | UUID | NULL | result_processing_batches.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `approved_by` | UUID | NULL | users.id |
| `effective_date` | DATE | NOT NULL | — |

**Constraints:** source!=target; target later; approval lock

#### `promotion_class_mappings`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | promotion_batches.id |
| `source_class_id` | UUID | NOT NULL | classes.id |
| `target_class_id` | UUID | NULL | classes.id |

**Constraints:** U(batch,source_class); target nullable for graduation

#### `promotion_records`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | promotion_batches.id |
| `student_id` | UUID | NOT NULL | students.id |
| `old_enrollment_id` | UUID | NOT NULL | student_enrollments.id |
| `new_enrollment_id` | UUID | NULL | student_enrollments.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `reason` | TEXT | NULL | — |
| `target_class_section_id` | UUID | NULL | class_sections.id |
| `target_roll` | INTEGER | NULL | — |

**Constraints:** U(batch,student); partial U(new_enrollment) where not null; one effective target enrollment; graduation no enrollment

#### `promotion_roll_rules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | promotion_batches.id |
| `rule_type` | VARCHAR(40) | NOT NULL | — |
| `configuration` | JSONB | NOT NULL | — |

**Constraints:** U(batch); deterministic approved order

## Reused sources
M04 academic_years; M06 students/student_enrollments/student_subjects; M12 class_sections/class_subjects; M10 active seat reservations; M21 result_processing_batches/results; M05 approval/audit

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| PR-IN-001 | source year | promotion_batches.source_year_id | authorized M04 year |
| PR-IN-002 | target year | promotion_batches.target_year_id | later than source |
| PR-IN-003 | source class | promotion_class_mappings.source_class_id | valid source M12 |
| PR-IN-004 | target class | promotion_class_mappings.target_class_id | null only graduation |
| PR-IN-005 | result batch | promotion_batches.result_batch_id | published applicable result, manual policy exception explicit |
| PR-IN-006 | roll rule type | promotion_roll_rules.rule_type | approved deterministic order |
| PR-IN-007 | roll configuration | promotion_roll_rules.configuration | tie rule and scope explicit |
| PR-IN-008 | effective date | promotion_batches.effective_date | target year policy |
| PR-IN-009 | Context filters: source year / target year / source class / batch status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| PR-IN-010 | source enrollment | promotion_records.old_enrollment_id | effective source M06 record |
| PR-IN-011 | student | promotion_records.student_id | derive same source enrollment |
| PR-IN-012 | decision | promotion_records.decision | promote/repeat/graduate/exception; explicit policy |
| PR-IN-013 | reason | promotion_records.reason | required on override/exception |
| PR-IN-014 | selected candidates | promotion_records | explicit scope, dedupe by student |
| PR-IN-015 | Context filters: source year / source class / decision type | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| PR-IN-016 | target class section | promotion_records.target_class_section_id | M12 year/class/section/medium/group/shift |
| PR-IN-017 | target roll | promotion_records.target_roll | positive, no duplicate M06 scope |
| PR-IN-018 | subjects | M06 student_subjects service | M12 applicability and optional policy |
| PR-IN-019 | capacity | M12/M06/M10 shared read | physical and reservation-aware capacity, recheck at execution |
| PR-IN-020 | Context filters: target year / class / section / shift / group | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| PR-IN-021 | batch revision | proposed immutable plan receipt G07 | exact preview fingerprint |
| PR-IN-022 | review decision | M05 approval; promotion_batches.approved_by | scoped reviewer |
| PR-IN-023 | execute confirmation | M27/M06 transaction | approved unchanged batch; idempotency key |
| PR-IN-024 | new enrollment | promotion_records.new_enrollment_id | M06 returns identity; null for graduation |
| PR-IN-025 | Context filters: source/target year / batch / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| PR-IN-026 | promotion record | promotion_records.id | same authorized school/year |
| PR-IN-027 | correction reason | M05 audit and M06 correction | reason and version required |
| PR-IN-028 | report type | read projection | promoted/repeat/graduated/exceptions/roll |
| PR-IN-029 | format | render request | PDF/XLSX scope rechecked |
| PR-IN-030 | Context filters: source/target year / class / student / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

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

Unique batch/source enrollment, target year uniqueness via M06, target enrollment link null for graduation, old/new same student consistency. New receipt/fingerprint and correction lineage proposed 00.06, not silently created. Index batches(source_year_id,target_year_id,status), promotion_records(source_enrollment_id), target enrollment link.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
