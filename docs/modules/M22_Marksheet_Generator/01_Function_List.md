> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-01 — Function List | Marksheet Generator

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M04,M05,M06,M21. Master table inventory: `marksheets,marksheet_snapshots,marksheet_artifacts`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
| --- | --- | --- | --- | --- | --- |
| MS-F-001 | List eligible approved results | MS-P-01 | read_eligible | M22 issue service | No draft result; office eligibility differs from portal publication |
| MS-F-002 | Select individual student | MS-P-01 | select_student | M22 issue service | Exact candidate and approved result revision |
| MS-F-003 | Select bulk candidates | MS-P-01 | select_bulk | M22 issue service | Authorized scope and explicit selection |
| MS-F-004 | Select approved template | MS-P-02 | select_template | M22 preview with M04 | Pinned template family/version and allowed document type |
| MS-F-005 | Resolve authorized signature | MS-P-02 | select_signature | M22 preview with M04 | Effective dates and permitted document type |
| MS-F-006 | Preview marksheet | MS-P-02 | preview | M22 preview with M04 | Show exact approved result and document data, no recalculation |
| MS-F-007 | Validate issue readiness | MS-P-02 | validate | M22 preview with M04 | Missing fields or signatory blocks issue |
| MS-F-008 | Issue individual marksheet | MS-P-03 | issue | M22 issue service | Unique document number and immutable snapshot |
| MS-F-009 | Issue selected bulk | MS-P-03 | bulk_issue | M22 issue service | Validate all selected records and idempotent operation |
| MS-F-010 | Render PDF | MS-P-03 | render | M22 issue service | Use pinned snapshot and template |
| MS-F-011 | Retry failed artifact | MS-P-03 | retry_render | M22 issue service | Do not allocate another issue number |
| MS-F-012 | Print or download | MS-P-03 | download | M22 issue service | Private per-request permission |
| MS-F-013 | View issue register | MS-P-04 | read_history | M22 revision service | Filter approved access |
| MS-F-014 | Request reissue | MS-P-04 | request_revision | M22 revision service | Reason and original version required |
| MS-F-015 | Issue authorized new revision | MS-P-04 | revise | M22 revision service | Supersede old without overwrite |
| MS-F-016 | Serve portal download | MS-P-04 | portal_download | M22 revision service | Published result, own record and current access |

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.
