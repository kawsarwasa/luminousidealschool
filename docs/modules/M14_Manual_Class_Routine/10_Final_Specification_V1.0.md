# M14-10 — Final Specification V1.0 DRAFT | Manual Class Routine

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
| 29 | 7 | 28 | 33 | 29 | 39 | 7 | 4 | 13 | 39 |

## Function-to-page/output/rule/test map
| Function | Page | Action | Output | Rule | Test |
| --- | --- | --- | --- | --- | --- |
| MR-F-001 | MR-P-01 | read | MR-OUT-001 | MR-BR-001 | MR-T-001 |
| MR-F-002 | MR-P-01 | create | MR-OUT-002 | MR-BR-002 | MR-T-002 |
| MR-F-003 | MR-P-01 | clone | MR-OUT-003 | MR-BR-003 | MR-T-003 |
| MR-F-004 | MR-P-01 | read_history | MR-OUT-004 | MR-BR-004 | MR-T-004 |
| MR-F-005 | MR-P-01 | archive | MR-OUT-005 | MR-BR-005 | MR-T-005 |
| MR-F-006 | MR-P-02 | read | MR-OUT-006 | MR-BR-006 | MR-T-006 |
| MR-F-007 | MR-P-02 | configure | MR-OUT-007 | MR-BR-007 | MR-T-007 |
| MR-F-008 | MR-P-02 | read | MR-OUT-008 | MR-BR-008 | MR-T-008 |
| MR-F-009 | MR-P-03 | read | MR-OUT-009 | MR-BR-009 | MR-T-009 |
| MR-F-010 | MR-P-03 | create_slot | MR-OUT-010 | MR-BR-010 | MR-T-010 |
| MR-F-011 | MR-P-03 | move_slot | MR-OUT-011 | MR-BR-011 | MR-T-011 |
| MR-F-012 | MR-P-03 | edit_slot | MR-OUT-012 | MR-BR-012 | MR-T-012 |
| MR-F-013 | MR-P-03 | remove_slot | MR-OUT-013 | MR-BR-013 | MR-T-013 |
| MR-F-014 | MR-P-03 | lock_slot | MR-OUT-014 | MR-BR-014 | MR-T-014 |
| MR-F-015 | MR-P-03 | copy_slots | MR-OUT-015 | MR-BR-015 | MR-T-015 |
| MR-F-016 | MR-P-04 | validate | MR-OUT-016 | MR-BR-016 | MR-T-016 |
| MR-F-017 | MR-P-04 | validate | MR-OUT-017 | MR-BR-017 | MR-T-017 |
| MR-F-018 | MR-P-04 | read | MR-OUT-018 | MR-BR-018 | MR-T-018 |
| MR-F-019 | MR-P-04 | validate | MR-OUT-019 | MR-BR-019 | MR-T-019 |
| MR-F-020 | MR-P-04 | read | MR-OUT-020 | MR-BR-020 | MR-T-020 |
| MR-F-021 | MR-P-05 | submit | MR-OUT-021 | MR-BR-021 | MR-T-021 |
| MR-F-022 | MR-P-05 | review | MR-OUT-022 | MR-BR-022 | MR-T-022 |
| MR-F-023 | MR-P-05 | publish | MR-OUT-023 | MR-BR-023 | MR-T-023 |
| MR-F-024 | MR-P-06 | create_exception | MR-OUT-024 | MR-BR-024 | MR-T-024 |
| MR-F-025 | MR-P-06 | review_exception | MR-OUT-025 | MR-BR-025 | MR-T-025 |
| MR-F-026 | MR-P-06 | apply_exception | MR-OUT-026 | MR-BR-026 | MR-T-026 |
| MR-F-027 | MR-P-07 | read_published | MR-OUT-027 | MR-BR-027 | MR-T-027 |
| MR-F-028 | MR-P-07 | export | MR-OUT-028 | MR-BR-028 | MR-T-028 |
| MR-F-029 | MR-P-07 | report | MR-OUT-029 | MR-BR-029 | MR-T-029 |

## Business decisions and dependency closure
| ID | Proposed resolution | Unresolved technical verification |
| --- | --- | --- |
| R-01 | Use exact M12 class_section IDs as coverage, one active published occurrence per section/date/time. Effective ranges inclusive dates; intervals [start,end), Asia/Dhaka school date, weekday Mon=0. Copy approved M04 periods into version and retain source revision; no inferred times. Serialize publication at school/year then affected scope/resource IDs in stable order; compare intersecting effective ranges and real times across shifts. No overwrite of old version; supersession requires explicit boundary and no retroactive rewrite. | Coverage/version supersession schema and exclusion mechanism design in 00.06/Phase07; no invented physical constraint. |
| R-02 | Every applicable class_subject has explicit weekly_periods; NULL blocks readiness; zero is explicit, not missing. Count base weekly teaching slots (not breaks); evaluate approved holiday and dated leave against occurrences separately; do not shrink target automatically. Proposed dated replacement only, exact occurrence on working nonholiday date, assigned/available teacher within workload and no collision; same-slot/date one effective overlay. Approval and apply separate with audit. | School holiday makeup and exceptional substitution eligibility require explicit future policy; no bypass by default. |

## Implementation entry criteria
STEP 00.06 database dictionary, 00.07 permissions/fixtures, Phase01 foundation, applicable implementation phase and explicit approval remain required. Explicit version coverage/series lineage, review fingerprint and dated publication/supersession, lock order and exclusion design; M04 exact period policy binding; M14 exception approval/apply metadata.

No runtime verification, no physical migrations, no source changes; approval is requirements-only. M06 exact per-dialog control placement, canonical integration event mapping, detailed index definition and visual proof are not fully at parity; carry forward or deepen before implementation.
