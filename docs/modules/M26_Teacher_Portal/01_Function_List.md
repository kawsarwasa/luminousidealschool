> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-01 — Function List | Teacher Portal

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M05,M07,M09,M12,M14,M17,M18,M19,M20,M21,M02. Master table inventory: `None; shared services and M05 preferences`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
| --- | --- | --- | --- | --- | --- |
| TEP-F-001 | Login and establish teacher scope | TEP-P-01 | login | M05 auth / M07 staff identity | Active staff and scoped grants required |
| TEP-F-002 | View own profile | TEP-P-01 | read_profile | M07 teacher profile | Private fields limited to authorized own access |
| TEP-F-003 | View assigned classes and subjects | TEP-P-01 | read_assignments | M07 assignment | Effective date and scope |
| TEP-F-004 | View assigned student lists | TEP-P-01 | read_students | M06 scoped student list / M07 grant | Only assigned class/subject access |
| TEP-F-005 | View personal routine | TEP-P-02 | read_routine | M14 routine | Published version and authorized overlays |
| TEP-F-006 | View workload | TEP-P-02 | read_workload | M07/M14 workload | Actual assigned teaching slots |
| TEP-F-007 | View notices | TEP-P-02 | read_notices | M02 notices | Published relevant audience |
| TEP-F-008 | Author question | TEP-P-03 | create_question | M17 question authoring | Reuse M17 validation and assignment scope |
| TEP-F-009 | View own question review status | TEP-P-03 | read_review | M17 review status | No unauthorized key or bank export |
| TEP-F-010 | Build authorized paper | TEP-P-03 | build_paper | M18 paper builder | Reuse M18 and exact M20 context |
| TEP-F-011 | Generate approved-bank paper proposal | TEP-P-03 | generate_paper | M19 generator | Reuse M19 policy and no AI |
| TEP-F-012 | View permitted paper | TEP-P-03 | read_paper | M18 artifact service | Action-specific question/key access, private export only |
| TEP-F-013 | View exam duty | TEP-P-04 | read_duty | M20 exam duties | Own assigned duty |
| TEP-F-014 | Enter permitted marks | TEP-P-04 | enter_marks | M20 marks | Reuse M20 assigned teacher and component validation |
| TEP-F-015 | View marks progress | TEP-P-04 | read_marks | M20 marks progress | Authorized class/subject only |
| TEP-F-016 | View permitted class results | TEP-P-04 | read_results | M21 scoped results | M21 publication and permission scope |
| TEP-F-017 | View leave balance | TEP-P-05 | read_leave | M09 leave balance | Own M09 authoritative balance |
| TEP-F-018 | Request leave | TEP-P-05 | request_leave | M09 leave request | Reuse M09 approval and overlap policy |
| TEP-F-019 | View leave status | TEP-P-05 | read_leave_status | M09 leave status | Own request history |
| TEP-F-020 | Change password or language | TEP-P-05 | change_preferences | M05 password/preferences | Reuse M05 validation |
| TEP-F-021 | Logout | TEP-P-05 | logout | M05 session | Revoke session per M05 |

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.

## R1 owner reconciliation
| Function | Initial page-group label | Canonical provider proposal |
| --- | --- | --- |
| TEP-F-001 | M05/M07 portal facade | M05 auth / M07 staff identity |
| TEP-F-002 | M05/M07 portal facade | M07 teacher profile |
| TEP-F-003 | M05/M07 portal facade | M07 assignment |
| TEP-F-004 | M05/M07 portal facade | M06 scoped student list / M07 grant |
| TEP-F-005 | M14/M07 shared read | M14 routine |
| TEP-F-006 | M14/M07 shared read | M07/M14 workload |
| TEP-F-007 | M14/M07 shared read | M02 notices |
| TEP-F-008 | M17/M18/M19 services | M17 question authoring |
| TEP-F-009 | M17/M18/M19 services | M17 review status |
| TEP-F-010 | M17/M18/M19 services | M18 paper builder |
| TEP-F-011 | M17/M18/M19 services | M19 generator |
| TEP-F-012 | M17/M18/M19 services | M18 artifact service |
| TEP-F-013 | M20/M21 services | M20 exam duties |
| TEP-F-014 | M20/M21 services | M20 marks |
| TEP-F-015 | M20/M21 services | M20 marks progress |
| TEP-F-016 | M20/M21 services | M21 scoped results |
| TEP-F-017 | M09/M05 services | M09 leave balance |
| TEP-F-018 | M09/M05 services | M09 leave request |
| TEP-F-019 | M09/M05 services | M09 leave status |
| TEP-F-020 | M09/M05 services | M05 password/preferences |
| TEP-F-021 | M09/M05 services | M05 session |

