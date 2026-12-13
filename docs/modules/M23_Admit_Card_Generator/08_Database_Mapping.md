> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-08 — Admit Card Generator: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

#### `admit_cards`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `template_version_id` | UUID | NOT NULL | document_templates.id |
| `document_no` | VARCHAR(40) | NOT NULL | — |
| `issue_date` | DATE | NOT NULL | — |
| `language` | VARCHAR(10) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default issued | — |

**Constraints:** U(school_id,document_no); eligible candidate; reissue new record

#### `admit_card_snapshots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `admit_card_id` | UUID | NOT NULL | admit_cards.id |
| `candidate_data` | JSONB | NOT NULL | — |
| `schedule_data` | JSONB | NOT NULL | — |
| `school_data` | JSONB | NOT NULL | — |
| `template_data` | JSONB | NOT NULL | — |

**Constraints:** U(admit_card_id); immutable

#### `admit_card_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `admit_card_id` | UUID | NOT NULL | admit_cards.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `generated_at` | TIMESTAMPTZ | NOT NULL | — |
| `checksum` | VARCHAR(64) | NOT NULL | — |

**Constraints:** private; checksum

## Reused sources
M04 document_templates/signatory; M05 media_files; M06 enrollment/photo; M20 exam_candidates/exam_schedules; M24 published seat (not automatic card field)

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| AD-IN-001 | exam/class/section | M20/M06 source query | historical candidate scope |
| AD-IN-002 | candidates | admit_cards.candidate_id | eligible exact exam roster |
| AD-IN-003 | schedule revision | admit_card_snapshots.schedule_data | published exact schedule, G01 |
| AD-IN-004 | Context filters: year / exam / class / section / eligibility | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| AD-IN-005 | template | admit_cards.template_version_id | approved M04 admit type |
| AD-IN-006 | language | admit_cards.language | enabled language |
| AD-IN-007 | issue date | admit_cards.issue_date | authorized date |
| AD-IN-008 | signature | admit_card_snapshots.template_data | effective authorized M04 signatory |
| AD-IN-009 | instructions | admit_card_snapshots.template_data | safe text |
| AD-IN-010 | include schedule | admit_card_snapshots.template_data | omit only approved layout; underlying published schedule pinned |
| AD-IN-011 | Context filters: template version / language / issue date | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| AD-IN-012 | issue confirmation | M23 service | validate all selected and preview fingerprint |
| AD-IN-013 | number | admit_cards.document_no | unique school |
| AD-IN-014 | artifact | admit_card_artifacts.file_id | private PDF |
| AD-IN-015 | retry reference | admit_cards.id | same issue number |
| AD-IN-016 | Context filters: year / exam / class / batch | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| AD-IN-017 | prior card | admit_cards.id | authorized historical issue |
| AD-IN-018 | revision reason | M05 audit; proposed lineage G05 | required on reissue/revoke |
| AD-IN-019 | new schedule revision | admit_card_snapshots.schedule_data | published current version |
| AD-IN-020 | status | admit_cards.status | issued/superseded/revoked per approved transitions |
| AD-IN-021 | Context filters: year / exam / document number / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

## Carry-forward gaps
| Gap | Finding | Target milestone |
| --- | --- | --- |
| G01 | Exam schedule/eligibility lineage | Master exam_schedules lacks explicit revision/effective lineage and exam candidate eligibility decision history; propose version/lineage in 00.06, not silent columns. M20 current schedule and session contract must resolve before M23/M24 issue. | 00.06, Phase11 |
| G02 | Exam automatic scheduling | Master no dedicated exam solver job/room booking table. Need approved scheduling job, resource allocation authority and conflict/transaction design; no invented routine table reuse. | 00.06, Phase11 |
| G05 | Issued documents | Confirm M04 document-number service, artifact retry receipt, issue supersession/revocation lineage, signed template and rendering metadata, actual Bengali print calibration. | 00.06/00.07, Phase11/12/16 |
| G08 | Cross-module security and rendering | Exact accepted permission IDs, event names and envelopes, server endpoints, private files, session revocation, scoped imports, visual regression and performance need independent verification. No new permission role hardcoding. | 00.07, Phase01/02/16 |

## Transaction boundary
Read only until owner command. Scope and expected revision validated again under canonical locks; stable IDs, no competing lock order; approval and execution separate; idempotent retry returns receipt. Reconcile exact DB constraints, revision columns, indexes, rollback and migrations in 00.06; do not introduce undocumented columns in implementation.

## R2 logical constraints and index candidates

Unique school document_no, candidate FK, one immutable snapshot per issue, checksum required for ready. Current issue uniqueness/lineage and stale status candidate design at 00.06, not assumed existing. Index candidate_id/status, artifact FK.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
