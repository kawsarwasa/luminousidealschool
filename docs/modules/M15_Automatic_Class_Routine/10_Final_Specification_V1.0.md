# M15-10 — Final Specification V1.0 DRAFT | Automatic Class Routine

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
| 26 | 7 | 28 | 28 | 26 | 38 | 7 | 4 | 6 | 38 |

## Function-to-page/output/rule/test map
| Function | Page | Action | Output | Rule | Test |
| --- | --- | --- | --- | --- | --- |
| AR-F-001 | AR-P-01 | configure | AR-OUT-001 | AR-BR-001 | AR-T-001 |
| AR-F-002 | AR-P-01 | read | AR-OUT-002 | AR-BR-002 | AR-T-002 |
| AR-F-003 | AR-P-01 | read | AR-OUT-003 | AR-BR-003 | AR-T-003 |
| AR-F-004 | AR-P-01 | read | AR-OUT-004 | AR-BR-004 | AR-T-004 |
| AR-F-005 | AR-P-01 | validate | AR-OUT-005 | AR-BR-005 | AR-T-005 |
| AR-F-006 | AR-P-02 | configure | AR-OUT-006 | AR-BR-006 | AR-T-006 |
| AR-F-007 | AR-P-02 | configure | AR-OUT-007 | AR-BR-007 | AR-T-007 |
| AR-F-008 | AR-P-02 | configure | AR-OUT-008 | AR-BR-008 | AR-T-008 |
| AR-F-009 | AR-P-02 | configure | AR-OUT-009 | AR-BR-009 | AR-T-009 |
| AR-F-010 | AR-P-03 | configure | AR-OUT-010 | AR-BR-010 | AR-T-010 |
| AR-F-011 | AR-P-03 | validate | AR-OUT-011 | AR-BR-011 | AR-T-011 |
| AR-F-012 | AR-P-04 | prepare | AR-OUT-012 | AR-BR-012 | AR-T-012 |
| AR-F-013 | AR-P-04 | generate | AR-OUT-013 | AR-BR-013 | AR-T-013 |
| AR-F-014 | AR-P-04 | read | AR-OUT-014 | AR-BR-014 | AR-T-014 |
| AR-F-015 | AR-P-04 | cancel | AR-OUT-015 | AR-BR-015 | AR-T-015 |
| AR-F-016 | AR-P-04 | process_result | AR-OUT-016 | AR-BR-016 | AR-T-016 |
| AR-F-017 | AR-P-05 | read | AR-OUT-017 | AR-BR-017 | AR-T-017 |
| AR-F-018 | AR-P-05 | apply_draft | AR-OUT-018 | AR-BR-018 | AR-T-018 |
| AR-F-019 | AR-P-05 | regenerate | AR-OUT-019 | AR-BR-019 | AR-T-019 |
| AR-F-020 | AR-P-05 | edit_via_owner | AR-OUT-020 | AR-BR-020 | AR-T-020 |
| AR-F-021 | AR-P-06 | read | AR-OUT-021 | AR-BR-021 | AR-T-021 |
| AR-F-022 | AR-P-06 | read | AR-OUT-022 | AR-BR-022 | AR-T-022 |
| AR-F-023 | AR-P-06 | report | AR-OUT-023 | AR-BR-023 | AR-T-023 |
| AR-F-024 | AR-P-06 | export | AR-OUT-024 | AR-BR-024 | AR-T-024 |
| AR-F-025 | AR-P-07 | validate | AR-OUT-025 | AR-BR-025 | AR-T-025 |
| AR-F-026 | AR-P-07 | submit_via_owner | AR-OUT-026 | AR-BR-026 | AR-T-026 |

## Business decisions and dependency closure
| ID | Proposed resolution | Unresolved technical verification |
| --- | --- | --- |
| R-01 | Use exact M12 class_section IDs as coverage, one active published occurrence per section/date/time. Effective ranges inclusive dates; intervals [start,end), Asia/Dhaka school date, weekday Mon=0. Copy approved M04 periods into version and retain source revision; no inferred times. Serialize publication at school/year then affected scope/resource IDs in stable order; compare intersecting effective ranges and real times across shifts. No overwrite of old version; supersession requires explicit boundary and no retroactive rewrite. | Coverage/version supersession schema and exclusion mechanism design in 00.06/Phase07; no invented physical constraint. |
| R-02 | Every applicable class_subject has explicit weekly_periods; NULL blocks readiness; zero is explicit, not missing. Count base weekly teaching slots (not breaks); evaluate approved holiday and dated leave against occurrences separately; do not shrink target automatically. Proposed dated replacement only, exact occurrence on working nonholiday date, assigned/available teacher within workload and no collision; same-slot/date one effective overlay. Approval and apply separate with audit. | School holiday makeup and exceptional substitution eligibility require explicit future policy; no bypass by default. |
| R-03 | Hard: real-time teacher/class/room overlap, period/day, scope/subject/teacher eligibility, availability/workload, room capacity, weekly requirements and locks. Soft only approved preferences e.g. minimize idle gaps or distribute workload. Job time and size positive and bounded by deployment configuration; block if not configured. Timeout/unknown never implies infeasible; independently validate candidates before import. Solver library selection deferred. | Exact resource limits/solver engine Phase07, no new package now. |
| R-04 | Use a new job and immutable source revision; fixed/locked and out-of-scope slots frozen by exact identity and values. A partial candidate may be displayed with explicit unassigned lessons; never imported as ready if hard conflicts or missing required lessons. M14 owner may accept only complete validated candidate as draft; any subsequent edits revalidate. | No automatic publication or silent constraint relaxation. |

## Implementation entry criteria
STEP 00.06 database dictionary, 00.07 permissions/fixtures, Phase01 foundation, applicable implementation phase and explicit approval remain required. Candidate storage/immutable hash and cancellation receipt, validated constraint schema, solver version and job limits; no new physical columns assumed.

No runtime verification, no physical migrations, no source changes; approval is requirements-only. M06 exact per-dialog control placement, canonical integration event mapping, detailed index definition and visual proof are not fully at parity; carry forward or deepen before implementation.
