> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-08 — Student Portal: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

No new owned domain tables. Reuse canonical source services and M05 preferences.

## Reused sources
M05 users/user_profiles/user_preferences; M06 students/student_enrollments/student_subjects; M14 routine_slots; M13 syllabuses; M20 exams/candidates/schedules; M21 results; M22 marksheets; M23 admit_cards; M24 seat_assignments; M02 cms_notices; M27 promotion history

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| STP-IN-001 | username/student ID | M05 authentication service | no credential log or portal-specific user record |
| STP-IN-002 | password | M05 authentication service | transient only; policy and rate limit |
| STP-IN-003 | academic year | M06 own enrollment query | own historical scope, server identity |
| STP-IN-004 | Context filters: own identity / authorized academic year | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| STP-IN-005 | own enrollment | M06 student_enrollments (read) | derive from identity; no arbitrary student selector |
| STP-IN-006 | date | M14 published routine read | within relevant year |
| STP-IN-007 | language | M05 preference | enabled language |
| STP-IN-008 | Context filters: own enrollment / year / date | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| STP-IN-009 | exam | M20 candidate query | own candidate only |
| STP-IN-010 | admit reference | M23 private download | published schedule, valid own issue |
| STP-IN-011 | session | M24 published plan read | own seat only |
| STP-IN-012 | Context filters: own enrollment / exam | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| STP-IN-013 | exam | M21 published result query | own result only |
| STP-IN-014 | result revision | M21 results read | authorized published historical state |
| STP-IN-015 | marksheet | M22 private download | own eligible published result |
| STP-IN-016 | Context filters: own enrollment / exam / published version | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| STP-IN-017 | current password | M05 password service | reauthenticate; never log |
| STP-IN-018 | new password | M05 password service | approved policy |
| STP-IN-019 | confirm password | transient | matches new password |
| STP-IN-020 | language | M05 user_preferences | enabled values |
| STP-IN-021 | logout | M05 session service | revoke per approved policy |
| STP-IN-022 | Context filters: own account / language | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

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

Reuse canonical owner tables; do not copy student data, results or documents. Query paths/index candidates belong to M06/M20–24; M05 session and authorization revision checks.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
