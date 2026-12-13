# M17-10 — Final Specification V1.0 DRAFT | Question Bank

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
| 29 | 8 | 32 | 42 | 29 | 39 | 7 | 13 | 7 | 39 |

## Function-to-page/output/rule/test map
| Function | Page | Action | Output | Rule | Test |
| --- | --- | --- | --- | --- | --- |
| QB-F-001 | QB-P-01 | read | QB-OUT-001 | QB-BR-001 | QB-T-001 |
| QB-F-002 | QB-P-01 | read | QB-OUT-002 | QB-BR-002 | QB-T-002 |
| QB-F-003 | QB-P-02 | create | QB-OUT-003 | QB-BR-003 | QB-T-003 |
| QB-F-004 | QB-P-02 | edit | QB-OUT-004 | QB-BR-004 | QB-T-004 |
| QB-F-005 | QB-P-02 | edit | QB-OUT-005 | QB-BR-005 | QB-T-005 |
| QB-F-006 | QB-P-02 | edit | QB-OUT-006 | QB-BR-006 | QB-T-006 |
| QB-F-007 | QB-P-02 | edit | QB-OUT-007 | QB-BR-007 | QB-T-007 |
| QB-F-008 | QB-P-03 | edit_components | QB-OUT-008 | QB-BR-008 | QB-T-008 |
| QB-F-009 | QB-P-03 | edit_components | QB-OUT-009 | QB-BR-009 | QB-T-009 |
| QB-F-010 | QB-P-03 | edit_answer | QB-OUT-010 | QB-BR-010 | QB-T-010 |
| QB-F-011 | QB-P-03 | edit_answer | QB-OUT-011 | QB-BR-011 | QB-T-011 |
| QB-F-012 | QB-P-03 | edit_components | QB-OUT-012 | QB-BR-012 | QB-T-012 |
| QB-F-013 | QB-P-03 | edit_media | QB-OUT-013 | QB-BR-013 | QB-T-013 |
| QB-F-014 | QB-P-03 | edit_components | QB-OUT-014 | QB-BR-014 | QB-T-014 |
| QB-F-015 | QB-P-03 | edit_components | QB-OUT-015 | QB-BR-015 | QB-T-015 |
| QB-F-016 | QB-P-04 | validate | QB-OUT-016 | QB-BR-016 | QB-T-016 |
| QB-F-017 | QB-P-04 | preview | QB-OUT-017 | QB-BR-017 | QB-T-017 |
| QB-F-018 | QB-P-04 | read | QB-OUT-018 | QB-BR-018 | QB-T-018 |
| QB-F-019 | QB-P-05 | submit | QB-OUT-019 | QB-BR-019 | QB-T-019 |
| QB-F-020 | QB-P-05 | review | QB-OUT-020 | QB-BR-020 | QB-T-020 |
| QB-F-021 | QB-P-05 | approve | QB-OUT-021 | QB-BR-021 | QB-T-021 |
| QB-F-022 | QB-P-06 | revise | QB-OUT-022 | QB-BR-022 | QB-T-022 |
| QB-F-023 | QB-P-06 | archive | QB-OUT-023 | QB-BR-023 | QB-T-023 |
| QB-F-024 | QB-P-06 | read_history | QB-OUT-024 | QB-BR-024 | QB-T-024 |
| QB-F-025 | QB-P-07 | configure | QB-OUT-025 | QB-BR-025 | QB-T-025 |
| QB-F-026 | QB-P-07 | configure | QB-OUT-026 | QB-BR-026 | QB-T-026 |
| QB-F-027 | QB-P-08 | report | QB-OUT-027 | QB-BR-027 | QB-T-027 |
| QB-F-028 | QB-P-08 | report | QB-OUT-028 | QB-BR-028 | QB-T-028 |
| QB-F-029 | QB-P-08 | export | QB-OUT-029 | QB-BR-029 | QB-T-029 |

## Business decisions and dependency closure
| ID | Proposed resolution | Unresolved technical verification |
| --- | --- | --- |
| Q-01 | Use existing type policies: single-answer MCQ four options by default (other count requires approved configuration), true/false two, creative subparts unique labels and sum, short/written/practical expected answer and rubric, fill blank answer per blank, matching explicit pairs, math/graph/table/stimulus use safe typed components with answer/rubric according to base type. Difficulty easy/medium/hard human-assigned. Exact positive Decimal 2dp; human review required. Duplicate fingerprint advisory only. Sanitize rich text, allowlisted math macros, no external fetch or executable payload; limits from approved deployment config. | Versioned type policy, bounds and renderer fixtures 00.06/Phase09; human subject review required. |
| Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Define version-specific archive vs identity-level lifecycle in 00.06; do not delete pinned version. |

## Implementation entry criteria
STEP 00.06 database dictionary, 00.07 permissions/fixtures, Phase01 foundation, applicable implementation phase and explicit approval remain required. Question author/actor provenance from shared audit or explicit schema, per-version type policy, review fingerprint, version-specific archival and secure graph/math rendering limits.

No runtime verification, no physical migrations, no source changes; approval is requirements-only. M06 exact per-dialog control placement, canonical integration event mapping, detailed index definition and visual proof are not fully at parity; carry forward or deepen before implementation.
