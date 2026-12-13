> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-02 — Page Inventory | Automatic Result Processing

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| RP-P-01 | Result preparation | year / exam / class / marks approval revision | M21 result processing | RP-F-001, RP-F-002, RP-F-003, RP-F-004 | Proposed scoped access to RP-P-01; M05 action grants |
| RP-P-02 | Calculation workspace | year / exam / class / batch | M21 calculation | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 | Proposed scoped access to RP-P-02; M05 action grants |
| RP-P-03 | Tabulation and analytics | year / exam / class / subject / batch | M21 reporting | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 | Proposed scoped access to RP-P-03; M05 action grants |
| RP-P-04 | Review and publication | year / exam / class / status | M21 approval and publication | RP-F-017, RP-F-018, RP-F-019, RP-F-020 | Proposed scoped access to RP-P-04; M05 action grants |
| RP-P-05 | Result revisions | year / exam / class / candidate / revision | M21 revision service | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 | Proposed scoped access to RP-P-05; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| RP-DLG-001 | RP-P-02 | RP-F-007 | Apply optional subject policy | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-002 | RP-P-02 | RP-F-008 | Apply weighted assessment | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-003 | RP-P-03 | RP-F-016 | Export tabulation | RP-IN-013, RP-IN-014, RP-IN-015, RP-IN-016, RP-IN-017, RP-IN-018 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-004 | RP-P-04 | RP-F-017 | Submit result batch | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-005 | RP-P-04 | RP-F-018 | Approve or reject | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-006 | RP-P-04 | RP-F-019 | Publish approved result | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-007 | RP-P-05 | RP-F-022 | Request result correction | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-008 | RP-P-05 | RP-F-023 | Reprocess new revision | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-009 | RP-P-05 | RP-F-024 | Supersede after approval | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

