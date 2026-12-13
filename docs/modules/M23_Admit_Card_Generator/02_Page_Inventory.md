> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-02 — Page Inventory | Admit Card Generator

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| AD-P-01 | Candidate selection | year / exam / class / section / eligibility | M23 issue service | AD-F-001, AD-F-002, AD-F-003 | Proposed scoped access to AD-P-01; M05 action grants |
| AD-P-02 | Template and preview | template version / language / issue date | M23 preview with M04 | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 | Proposed scoped access to AD-P-02; M05 action grants |
| AD-P-03 | Issue and print | year / exam / class / batch | M23 issue service | AD-F-009, AD-F-010, AD-F-011, AD-F-012 | Proposed scoped access to AD-P-03; M05 action grants |
| AD-P-04 | History and reissue | year / exam / document number / status | M23 revision service | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 | Proposed scoped access to AD-P-04; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| AD-DLG-001 | AD-P-02 | AD-F-006 | Set instructions and schedule inclusion | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-002 | AD-P-03 | AD-F-009 | Issue individual card | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-003 | AD-P-03 | AD-F-010 | Issue bulk cards | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-004 | AD-P-03 | AD-F-011 | Render and retry PDF | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-005 | AD-P-03 | AD-F-012 | Download or print | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-006 | AD-P-04 | AD-F-015 | Request authorized reissue | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-007 | AD-P-04 | AD-F-016 | Supersede or revoke previous card | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-008 | AD-P-04 | AD-F-017 | Serve student portal | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

