> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-02 — Page Inventory | Student Promotion

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| PR-P-01 | Promotion setup | source year / target year / source class / batch status | M27 planning | PR-F-001, PR-F-002, PR-F-003, PR-F-004 | Proposed scoped access to PR-P-01; M05 action grants |
| PR-P-02 | Candidate review | source year / source class / decision type | M27 candidate service | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 | Proposed scoped access to PR-P-02; M05 action grants |
| PR-P-03 | Placement preview | target year / class / section / shift / group | M27/M06/M12 | PR-F-010, PR-F-011, PR-F-012, PR-F-013 | Proposed scoped access to PR-P-03; M05 action grants |
| PR-P-04 | Approval and execution | source/target year / batch / status | M27 approval with M06 | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 | Proposed scoped access to PR-P-04; M05 action grants |
| PR-P-05 | History and correction | source/target year / class / student / status | M27 history with M06 | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 | Proposed scoped access to PR-P-05; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| PR-DLG-001 | PR-P-01 | PR-F-001 | Create promotion batch | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-002 | PR-P-01 | PR-F-002 | Configure class mapping | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-003 | PR-P-01 | PR-F-003 | Configure roll rule | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-004 | PR-P-02 | PR-F-005 | Generate recommendation | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-005 | PR-P-02 | PR-F-007 | Set manual override | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-006 | PR-P-02 | PR-F-008 | Assign repeat or graduation | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-007 | PR-P-04 | PR-F-014 | Submit promotion plan | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-008 | PR-P-04 | PR-F-015 | Approve or reject | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-009 | PR-P-04 | PR-F-016 | Execute approved promotion | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-010 | PR-P-04 | PR-F-017 | Retry batch | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-011 | PR-P-05 | PR-F-020 | Request correction | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-012 | PR-P-05 | PR-F-021 | Apply authorized correction | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-013 | PR-P-05 | PR-F-023 | Export report | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

