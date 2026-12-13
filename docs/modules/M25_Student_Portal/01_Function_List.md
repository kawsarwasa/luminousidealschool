> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-01 — Function List | Student Portal

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M05,M06,M02,M13,M14,M20,M21,M22,M23,M24,M27. Master table inventory: `None; shared reads and M05 preferences`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
| --- | --- | --- | --- | --- | --- |
| STP-F-001 | Login and establish student scope | STP-P-01 | login | M05 auth / M06 identity | Reuse M05, server-resolve linked student identity |
| STP-F-002 | View own profile | STP-P-01 | read_profile | M06 student profile | Deny arbitrary student ID |
| STP-F-003 | View academic history | STP-P-01 | read_history | M06 enrollment history | Own immutable enrollment records |
| STP-F-004 | View own subjects | STP-P-01 | read_subjects | M06 student subjects | Exact enrollment and subject list |
| STP-F-005 | View published routine | STP-P-02 | read_routine | M14 published routine | Current approved version for own section |
| STP-F-006 | View published syllabus | STP-P-02 | read_syllabus | M13 published syllabus | Applicable class/subject/medium only |
| STP-F-007 | View published notices | STP-P-02 | read_notices | M02 notices | Published and audience-appropriate |
| STP-F-008 | View exam routine and roll | STP-P-03 | read_exam | M20 examination | Own eligible candidate and published schedule |
| STP-F-009 | Download admit card | STP-P-03 | download_admit | M23 admit card | Own issue and current valid access |
| STP-F-010 | View published seat | STP-P-03 | read_seat | M24 seat plan | Only own seat from published plan |
| STP-F-011 | View published result | STP-P-04 | read_result | M21 published result | Own result only after publication |
| STP-F-012 | Download marksheet | STP-P-04 | download_marksheet | M22 marksheet | Own approved issue tied to published result |
| STP-F-013 | View historical result | STP-P-04 | read_history_result | M21 historical result | Historical own published version according to access policy |
| STP-F-014 | Change password | STP-P-05 | change_password | M05 password | Current password and M05 policy |
| STP-F-015 | Change language | STP-P-05 | change_language | M05 preferences | Supported preference only |
| STP-F-016 | Logout | STP-P-05 | logout | M05 session | Invalidate current session per M05 policy |

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.

## R1 owner reconciliation
| Function | Initial page-group label | Canonical provider proposal |
| --- | --- | --- |
| STP-F-001 | M05/M06 portal facade | M05 auth / M06 identity |
| STP-F-002 | M05/M06 portal facade | M06 student profile |
| STP-F-003 | M05/M06 portal facade | M06 enrollment history |
| STP-F-004 | M05/M06 portal facade | M06 student subjects |
| STP-F-005 | M13/M14/M02 shared read | M14 published routine |
| STP-F-006 | M13/M14/M02 shared read | M13 published syllabus |
| STP-F-007 | M13/M14/M02 shared read | M02 notices |
| STP-F-008 | M20/M23/M24 shared read | M20 examination |
| STP-F-009 | M20/M23/M24 shared read | M23 admit card |
| STP-F-010 | M20/M23/M24 shared read | M24 seat plan |
| STP-F-011 | M21/M22 shared read | M21 published result |
| STP-F-012 | M21/M22 shared read | M22 marksheet |
| STP-F-013 | M21/M22 shared read | M21 historical result |
| STP-F-014 | M05 shared account service | M05 password |
| STP-F-015 | M05 shared account service | M05 preferences |
| STP-F-016 | M05 shared account service | M05 session |

