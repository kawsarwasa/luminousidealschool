> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-02 — Page Inventory | Automatic Seat Plan

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

Logical pages only; route and file names not implementation. Preserve original dashboard shell; portals use own authorized navigation, not a second source of truth.

| Page ID | Page | Context/filter applicability | Service | Function IDs | Access boundary |
| --- | --- | --- | --- | --- | --- |
| SP-P-01 | Room layout | room / layout status / version | M24 layout with M12 | SP-F-001, SP-F-002, SP-F-003 | Proposed scoped access to SP-P-01; M05 action grants |
| SP-P-02 | Seat plan setup | year / exam / exact session / class / room | M24 planning | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 | Proposed scoped access to SP-P-02; M05 action grants |
| SP-P-03 | Generation and adjustment | year / exam / session / plan / job status | M24 generation | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 | Proposed scoped access to SP-P-03; M05 action grants |
| SP-P-04 | Approval and publication | year / exam / session / plan status | M24 approval | SP-F-015, SP-F-016, SP-F-017, SP-F-018 | Proposed scoped access to SP-P-04; M05 action grants |
| SP-P-05 | Reports | year / exam / session / room / class | M24 reporting | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 | Proposed scoped access to SP-P-05; M05 action grants |

## Dialog candidates

Destructive, approval, issuance, import-confirmation and revision actions use explicit confirmation with source revision, reason if required, permission recheck and actionable errors. Proposed dialog IDs and control mapping follow; exact dialog-specific field applicability still requires independent review.

| Dialog | Page | Function | Purpose | Candidate controls (page context) | Behavior |
| --- | --- | --- | --- | --- | --- |
| SP-DLG-001 | SP-P-01 | SP-F-001 | Create room layout version | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-002 | SP-P-01 | SP-F-002 | Mark unavailable seats | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-003 | SP-P-01 | SP-F-003 | Review layout | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-004 | SP-P-02 | SP-F-006 | Configure mixing and allocation order | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-005 | SP-P-02 | SP-F-007 | Record special seats | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-006 | SP-P-03 | SP-F-009 | Generate seat proposal | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-007 | SP-P-03 | SP-F-011 | Lock existing seats | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-008 | SP-P-03 | SP-F-012 | Rearrange seats | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-009 | SP-P-03 | SP-F-013 | Regenerate | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-010 | SP-P-04 | SP-F-015 | Submit plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-011 | SP-P-04 | SP-F-016 | Approve or reject plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-012 | SP-P-04 | SP-F-017 | Publish plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-013 | SP-P-04 | SP-F-018 | Revise published plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-014 | SP-P-05 | SP-F-021 | Produce door and bench sheets | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-015 | SP-P-05 | SP-F-022 | Produce invigilator list | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-016 | SP-P-05 | SP-F-023 | Export and print | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

