# M16-10 — Final Specification V1.0 DRAFT | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative register and traceability
Ten files form one specification. Step01–09 normative in this review candidate; this consolidation does not override precise rules or introduce new features. Owner Final Acceptance required.

| Step | File |
| --- | --- |
| 1 | 01_Function_List.md |
| 2 | 02_Page_Inventory.md |
| 3 | 03_Page_Structure.md |
| 4 | 04_Input_Specification.md |
| 5 | 05_Output_Specification.md |
| 6 | 06_Business_Rules.md |
| 7 | 07_Module_Integration.md |
| 8 | 08_Database_Mapping.md |
| 9 | 09_UI_UX_Wireframe.md |

| Functions | Pages | Sections | Inputs/context | Outputs | Rules | Contracts | Owned tables | Dialogs proposed | Planned tests |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 23 | 7 | 28 | 27 | 23 | 33 | 6 | 2 | 13 | 33 |

## Function-to-page/output/rule/test map
| Function | Page | Action | Output | Rule | Test |
| --- | --- | --- | --- | --- | --- |
| ID-F-001 | ID-P-01 | read | ID-OUT-001 | ID-BR-001 | ID-T-001 |
| ID-F-002 | ID-P-01 | create | ID-OUT-002 | ID-BR-002 | ID-T-002 |
| ID-F-003 | ID-P-01 | clone | ID-OUT-003 | ID-BR-003 | ID-T-003 |
| ID-F-004 | ID-P-01 | archive | ID-OUT-004 | ID-BR-004 | ID-T-004 |
| ID-F-005 | ID-P-02 | edit | ID-OUT-005 | ID-BR-005 | ID-T-005 |
| ID-F-006 | ID-P-02 | read | ID-OUT-006 | ID-BR-006 | ID-T-006 |
| ID-F-007 | ID-P-02 | preview | ID-OUT-007 | ID-BR-007 | ID-T-007 |
| ID-F-008 | ID-P-02 | preview | ID-OUT-008 | ID-BR-008 | ID-T-008 |
| ID-F-009 | ID-P-03 | submit | ID-OUT-009 | ID-BR-009 | ID-T-009 |
| ID-F-010 | ID-P-03 | review | ID-OUT-010 | ID-BR-010 | ID-T-010 |
| ID-F-011 | ID-P-04 | read | ID-OUT-011 | ID-BR-011 | ID-T-011 |
| ID-F-012 | ID-P-04 | read | ID-OUT-012 | ID-BR-012 | ID-T-012 |
| ID-F-013 | ID-P-04 | validate | ID-OUT-013 | ID-BR-013 | ID-T-013 |
| ID-F-014 | ID-P-05 | preview | ID-OUT-014 | ID-BR-014 | ID-T-014 |
| ID-F-015 | ID-P-05 | issue | ID-OUT-015 | ID-BR-015 | ID-T-015 |
| ID-F-016 | ID-P-05 | render | ID-OUT-016 | ID-BR-016 | ID-T-016 |
| ID-F-017 | ID-P-05 | export | ID-OUT-017 | ID-BR-017 | ID-T-017 |
| ID-F-018 | ID-P-06 | preview_bulk | ID-OUT-018 | ID-BR-018 | ID-T-018 |
| ID-F-019 | ID-P-06 | issue_bulk | ID-OUT-019 | ID-BR-019 | ID-T-019 |
| ID-F-020 | ID-P-06 | read | ID-OUT-020 | ID-BR-020 | ID-T-020 |
| ID-F-021 | ID-P-07 | read_history | ID-OUT-021 | ID-BR-021 | ID-T-021 |
| ID-F-022 | ID-P-07 | reprint | ID-OUT-022 | ID-BR-022 | ID-T-022 |
| ID-F-023 | ID-P-07 | replace | ID-OUT-023 | ID-BR-023 | ID-T-023 |

## Business decisions and dependency closure
| ID | Proposed resolution | Unresolved technical verification |
| --- | --- | --- |
| I-01 | Propose standard CR80 85.60×53.98 mm, landscape/portrait allowed by approved layout, single-sided template baseline; use mm units with minimum safe margin 2 mm (proposal). Student fields: school/logo, name, student code, class/section, photo if template requires; staff: school/logo, name, staff code, designation, optional photo. Document no and issue/expiry if applicable. NID, address, phone, guardian private details, salary excluded. Required photo missing blocks issue; never invent photo. | Exact print calibration and Bengali font verified Phase06; alternative sizes/duplex not assumed. |
| I-02 | Use school-scoped sequential document code proposal ID-YYYY-###### (immutable), allocate under lock only on issue; number never reused. Exactly one holder; approved template version, dates and authoritative eligible holder captured. Bulk preview lists failures; confirm only fully valid selected batch, atomic DB issue; artifact render retry separate, no new card on retry. Controlled replacement issues new number and marks old superseded using audit lineage, not deleting. Reprint same bytes if available, otherwise pinned snapshot and verified renderer, no current data. | Sequence, replacement lineage, artifact retry schema in 00.06; no QR/RFID or public lookup. |

## Implementation entry criteria
STEP 00.06 database dictionary, 00.07 permissions/fixtures, Phase01 foundation, applicable implementation phase and explicit approval remain required. Template approval revision, card-number allocation, replacement lineage and idempotent bulk receipt, artifact checksum/retry state; no RFID objects.

No runtime verification, no physical migrations, no source changes; approval is requirements-only. M06 exact per-dialog control placement, canonical integration event mapping, detailed index definition and visual proof are not fully at parity; carry forward or deepen before implementation.
