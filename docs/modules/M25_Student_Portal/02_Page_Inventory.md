> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-02 — Page Inventory | Student Portal

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| STP-P-01 | Student dashboard and profile | own identity / authorized academic year | M05/M06 portal facade | STP-F-001, STP-F-002, STP-F-003, STP-F-004 | Proposed scoped access to STP-P-01; M05 action grants |
| STP-P-02 | Learning information | own enrollment / year / date | M13/M14/M02 shared read | STP-F-005, STP-F-006, STP-F-007 | Proposed scoped access to STP-P-02; M05 action grants |
| STP-P-03 | Examination | own enrollment / exam | M20/M23/M24 shared read | STP-F-008, STP-F-009, STP-F-010 | Proposed scoped access to STP-P-03; M05 action grants |
| STP-P-04 | Results | own enrollment / exam / published version | M21/M22 shared read | STP-F-011, STP-F-012, STP-F-013 | Proposed scoped access to STP-P-04; M05 action grants |
| STP-P-05 | Account preferences | own account / language | M05 shared account service | STP-F-014, STP-F-015, STP-F-016 | Proposed scoped access to STP-P-05; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| STP-DLG-001 | STP-P-03 | STP-F-009 | Download admit card | STP-IN-009, STP-IN-010, STP-IN-011, STP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-002 | STP-P-04 | STP-F-012 | Download marksheet | STP-IN-013, STP-IN-014, STP-IN-015, STP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-003 | STP-P-05 | STP-F-014 | Change password | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-004 | STP-P-05 | STP-F-015 | Change language | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

