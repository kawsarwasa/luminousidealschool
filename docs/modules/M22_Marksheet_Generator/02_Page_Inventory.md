> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-02 — Page Inventory | Marksheet Generator

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| MS-P-01 | Marksheet selection | year / exam / class / section / result version | M22 issue service | MS-F-001, MS-F-002, MS-F-003 | Proposed scoped access to MS-P-01; M05 action grants |
| MS-P-02 | Template and preview | template version / language / issue date | M22 preview with M04 | MS-F-004, MS-F-005, MS-F-006, MS-F-007 | Proposed scoped access to MS-P-02; M05 action grants |
| MS-P-03 | Issuance | year / exam / class / batch | M22 issue service | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 | Proposed scoped access to MS-P-03; M05 action grants |
| MS-P-04 | History and revision | year / exam / class / document number / status | M22 revision service | MS-F-013, MS-F-014, MS-F-015, MS-F-016 | Proposed scoped access to MS-P-04; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| MS-DLG-001 | MS-P-03 | MS-F-008 | Issue individual marksheet | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-002 | MS-P-03 | MS-F-009 | Issue selected bulk | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-003 | MS-P-03 | MS-F-010 | Render PDF | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-004 | MS-P-03 | MS-F-011 | Retry failed artifact | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-005 | MS-P-03 | MS-F-012 | Print or download | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-006 | MS-P-04 | MS-F-014 | Request reissue | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-007 | MS-P-04 | MS-F-015 | Issue authorized new revision | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-008 | MS-P-04 | MS-F-016 | Serve portal download | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

