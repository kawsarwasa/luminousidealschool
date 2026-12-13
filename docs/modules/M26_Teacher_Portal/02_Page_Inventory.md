> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-02 — Page Inventory | Teacher Portal

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| TEP-P-01 | Teacher dashboard and profile | own staff identity / authorized year | M05/M07 portal facade | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 | Proposed scoped access to TEP-P-01; M05 action grants |
| TEP-P-02 | Routine and workload | year / date / assigned class/subject | M14/M07 shared read | TEP-F-005, TEP-F-006, TEP-F-007 | Proposed scoped access to TEP-P-02; M05 action grants |
| TEP-P-03 | Question and paper workspace | year / assigned class / subject / exam / status | M17/M18/M19 services | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 | Proposed scoped access to TEP-P-03; M05 action grants |
| TEP-P-04 | Examination workspace | year / exam / class / subject / duty date | M20/M21 services | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 | Proposed scoped access to TEP-P-04; M05 action grants |
| TEP-P-05 | Leave and account | own identity / leave year / status | M09/M05 services | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 | Proposed scoped access to TEP-P-05; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| TEP-DLG-001 | TEP-P-03 | TEP-F-008 | Author question | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-002 | TEP-P-03 | TEP-F-010 | Build authorized paper | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-003 | TEP-P-03 | TEP-F-011 | Generate approved-bank paper proposal | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-004 | TEP-P-04 | TEP-F-014 | Enter permitted marks | TEP-IN-014, TEP-IN-015, TEP-IN-016, TEP-IN-017, TEP-IN-018 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-005 | TEP-P-05 | TEP-F-018 | Request leave | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-006 | TEP-P-05 | TEP-F-020 | Change password or language | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

