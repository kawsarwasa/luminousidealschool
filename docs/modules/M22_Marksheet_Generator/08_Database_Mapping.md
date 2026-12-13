> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-08 — Marksheet Generator: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

#### `marksheets`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `result_id` | UUID | NOT NULL | results.id |
| `template_version_id` | UUID | NOT NULL | document_templates.id |
| `document_no` | VARCHAR(40) | NOT NULL | — |
| `issue_date` | DATE | NOT NULL | — |
| `language` | VARCHAR(10) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default issued | — |
| `generated_by` | UUID | NOT NULL | users.id |

**Constraints:** U(school_id,document_no); approved result only

#### `marksheet_snapshots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `marksheet_id` | UUID | NOT NULL | marksheets.id |
| `student_data` | JSONB | NOT NULL | — |
| `school_data` | JSONB | NOT NULL | — |
| `result_data` | JSONB | NOT NULL | — |
| `template_data` | JSONB | NOT NULL | — |

**Constraints:** U(marksheet_id); immutable

#### `marksheet_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `marksheet_id` | UUID | NOT NULL | marksheets.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `generated_at` | TIMESTAMPTZ | NOT NULL | — |
| `checksum` | VARCHAR(64) | NOT NULL | — |

**Constraints:** private; checksum

## Reused sources
M04 document_templates, signatory and branding; M05 users/media_files; M06 student/enrollment; M21 results and approved batch

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| MS-IN-001 | exam/class/section | M20/M06 source query | historical candidate scope |
| MS-IN-002 | result selection | marksheets.result_id | approved, not draft; exact version |
| MS-IN-003 | selection mode | request only | individual or bulk selected |
| MS-IN-004 | Context filters: year / exam / class / section / result version | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| MS-IN-005 | template | marksheets.template_version_id | approved M04 marksheet type |
| MS-IN-006 | language | marksheets.language | enabled template language |
| MS-IN-007 | issue date | marksheets.issue_date | server default only if authorized |
| MS-IN-008 | signature | marksheet_snapshots.template_data | effective M04 signatory type/date |
| MS-IN-009 | remarks | marksheet_snapshots.template_data (proposal) | permitted template safe text |
| MS-IN-010 | Context filters: template version / language / issue date | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| MS-IN-011 | preview fingerprint | proposed issuance receipt; G05 | bind selection/template/source versions |
| MS-IN-012 | issue confirmation | M22 issue service | atomic selected issue |
| MS-IN-013 | number | marksheets.document_no | unique school, immutable |
| MS-IN-014 | artifact | marksheet_artifacts.file_id | private PDF, checksum |
| MS-IN-015 | retry reference | marksheets.id | same issue; no new number |
| MS-IN-016 | Context filters: year / exam / class / batch | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| MS-IN-017 | issue reference | marksheets.id | authorized old issue |
| MS-IN-018 | revision reason | M05 audit and proposed lineage G05 | required for reissue |
| MS-IN-019 | replacement result | marksheets.result_id | new eligible approved version |
| MS-IN-020 | status | marksheets.status | explicit superseded/revoked lineage |
| MS-IN-021 | Context filters: year / exam / class / document number / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

## Carry-forward gaps
| Gap | Finding | Target milestone |
| --- | --- | --- |
| G03 | Marks snapshots and approval lineage | Master hash exists but immutable snapshot payload and revision linkage, idempotency receipt, imports and correction authorization need physical design; hash alone cannot reconstruct approved marks. | 00.06/00.07, Phase11 |
| G04 | Result profile and batch revision | Confirm immutable rule JSON schema, exact rounding/weighted/optional policies, current published constraint and batch hash composition; actual school rules not verified. | 00.06/00.07, Phase12 |
| G05 | Issued documents | Confirm M04 document-number service, artifact retry receipt, issue supersession/revocation lineage, signed template and rendering metadata, actual Bengali print calibration. | 00.06/00.07, Phase11/12/16 |
| G08 | Cross-module security and rendering | Exact accepted permission IDs, event names and envelopes, server endpoints, private files, session revocation, scoped imports, visual regression and performance need independent verification. No new permission role hardcoding. | 00.07, Phase01/02/16 |

## Transaction boundary
Read only until owner command. Scope and expected revision validated again under canonical locks; stable IDs, no competing lock order; approval and execution separate; idempotent retry returns receipt. Reconcile exact DB constraints, revision columns, indexes, rollback and migrations in 00.06; do not introduce undocumented columns in implementation.

## R2 logical constraints and index candidates

Master marksheets, marksheet_snapshots, marksheet_artifacts retained. Unique school document_no, one snapshot per issue; artifact checksum, status/lineage/operation receipt candidate extensions at 00.06. Index result_id/status, document_no, artifact issue FK.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
