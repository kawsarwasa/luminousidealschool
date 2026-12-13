> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-08 — Teacher Portal: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

No new owned domain tables. Reuse canonical source services and M05 preferences.

## Reused sources
M05 users/user_preferences; M07 staff/teachers/teacher_assignments; M09 leave_applications; M14 routine_slots; M17 questions/question_versions; M18 question_papers; M19 generator; M20 marks/exam_duties; M21 results; M02 cms_notices

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| TEP-IN-001 | username | M05 authentication service | active authorized staff |
| TEP-IN-002 | password | M05 authentication service | transient never log |
| TEP-IN-003 | year | M07 teacher assignment query | scope by effective assignment |
| TEP-IN-004 | Context filters: own staff identity / authorized year | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| TEP-IN-005 | date | M14 routine service | own effective schedule |
| TEP-IN-006 | class/subject | M07 assignments (read) | only granted scope |
| TEP-IN-007 | Context filters: year / date / assigned class/subject | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| TEP-IN-008 | class/subject | M07 assignment + M12 | effective scope |
| TEP-IN-009 | question inputs | M17 input spec (reuse all IDs) | same validation/permission, no local bank |
| TEP-IN-010 | paper inputs | M18 input spec | exact M20 context, action-specific access |
| TEP-IN-011 | generation inputs | M19 input spec | approved bank only; no AI |
| TEP-IN-012 | paper reference | M18 paper service | authorized artifact type |
| TEP-IN-013 | Context filters: year / assigned class / subject / exam / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| TEP-IN-014 | exam/subject | M20 scope | assigned teacher and exact exam subject |
| TEP-IN-015 | marks inputs | M20 EX/MK fields | reuse validation; no duplicated writes |
| TEP-IN-016 | duty date | M20 exam_duties query | own duties |
| TEP-IN-017 | result batch | M21 scoped published read | authorized class/subject |
| TEP-IN-018 | Context filters: year / exam / class / subject / duty date | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| TEP-IN-019 | leave type/dates/reason | M09 leave service | use approved balance and policy |
| TEP-IN-020 | current/new/confirm password | M05 service | reauthentication and policy |
| TEP-IN-021 | language | M05 user_preferences | enabled values |
| TEP-IN-022 | logout | M05 session service | revoke per policy |
| TEP-IN-023 | Context filters: own identity / leave year / status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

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

No new domain table. Reference staff/teachers and grant-specific scope, M07 assignments, M20 candidate subject and component, M09 leave. Coordinate security guard and owner transactions; no duplicate data writes.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
