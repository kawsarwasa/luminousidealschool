> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-01 — Function List | Admit Card Generator

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M04,M05,M06,M20. Master table inventory: `admit_cards,admit_card_snapshots,admit_card_artifacts`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
| --- | --- | --- | --- | --- | --- |
| AD-F-001 | List eligible candidates | AD-P-01 | read_eligible | M23 issue service | M20 eligibility and published schedule only |
| AD-F-002 | Select candidate | AD-P-01 | select_candidate | M23 issue service | Exact candidate and exam roll |
| AD-F-003 | Select bulk candidates | AD-P-01 | select_bulk | M23 issue service | Authorized roster and explicit selection |
| AD-F-004 | Choose approved template | AD-P-02 | select_template | M23 preview with M04 | Pin version and document type |
| AD-F-005 | Resolve authorized signatory | AD-P-02 | select_signatory | M23 preview with M04 | Effective date and permission |
| AD-F-006 | Set instructions and schedule inclusion | AD-P-02 | configure | M23 preview with M04 | Authorized instructions and pinned schedule, no fabricated timing |
| AD-F-007 | Preview admit card | AD-P-02 | preview | M23 preview with M04 | Name/photo/exam roll and schedule match source |
| AD-F-008 | Validate issue readiness | AD-P-02 | validate | M23 preview with M04 | Ineligible or stale schedule blocks issue |
| AD-F-009 | Issue individual card | AD-P-03 | issue | M23 issue service | Unique document number and immutable candidate/schedule snapshot |
| AD-F-010 | Issue bulk cards | AD-P-03 | bulk_issue | M23 issue service | Validate entire selected set, idempotent issuance |
| AD-F-011 | Render and retry PDF | AD-P-03 | render | M23 issue service | Retry same pinned issue, no duplicate |
| AD-F-012 | Download or print | AD-P-03 | download | M23 issue service | Private file authorization |
| AD-F-013 | View issue history | AD-P-04 | read_history | M23 revision service | Authorized candidate list only |
| AD-F-014 | Detect schedule correction | AD-P-04 | inspect_impact | M23 revision service | Old artifact remains unchanged and affected cards flagged |
| AD-F-015 | Request authorized reissue | AD-P-04 | request_revision | M23 revision service | Original issue and reason required |
| AD-F-016 | Supersede or revoke previous card | AD-P-04 | revise | M23 revision service | Explicit new issue and old status history |
| AD-F-017 | Serve student portal | AD-P-04 | portal_download | M23 revision service | Own eligible card and published schedule policy |

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.
