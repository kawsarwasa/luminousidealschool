# M18-10 — Final Specification V1.0 DRAFT | Manual Question Paper Builder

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
| 25 | 7 | 28 | 28 | 25 | 38 | 7 | 6 | 11 | 38 |

## Function-to-page/output/rule/test map
| Function | Page | Action | Output | Rule | Test |
| --- | --- | --- | --- | --- | --- |
| MP-F-001 | MP-P-01 | read | MP-OUT-001 | MP-BR-001 | MP-T-001 |
| MP-F-002 | MP-P-01 | create | MP-OUT-002 | MP-BR-002 | MP-T-002 |
| MP-F-003 | MP-P-01 | clone | MP-OUT-003 | MP-BR-003 | MP-T-003 |
| MP-F-004 | MP-P-02 | read | MP-OUT-004 | MP-BR-004 | MP-T-004 |
| MP-F-005 | MP-P-02 | edit | MP-OUT-005 | MP-BR-005 | MP-T-005 |
| MP-F-006 | MP-P-02 | edit_section | MP-OUT-006 | MP-BR-006 | MP-T-006 |
| MP-F-007 | MP-P-02 | edit | MP-OUT-007 | MP-BR-007 | MP-T-007 |
| MP-F-008 | MP-P-03 | read | MP-OUT-008 | MP-BR-008 | MP-T-008 |
| MP-F-009 | MP-P-03 | add_questions | MP-OUT-009 | MP-BR-009 | MP-T-009 |
| MP-F-010 | MP-P-03 | replace | MP-OUT-010 | MP-BR-010 | MP-T-010 |
| MP-F-011 | MP-P-03 | reorder | MP-OUT-011 | MP-BR-011 | MP-T-011 |
| MP-F-012 | MP-P-03 | remove | MP-OUT-012 | MP-BR-012 | MP-T-012 |
| MP-F-013 | MP-P-04 | validate | MP-OUT-013 | MP-BR-013 | MP-T-013 |
| MP-F-014 | MP-P-04 | validate | MP-OUT-014 | MP-BR-014 | MP-T-014 |
| MP-F-015 | MP-P-04 | preview | MP-OUT-015 | MP-BR-015 | MP-T-015 |
| MP-F-016 | MP-P-04 | preview_answers | MP-OUT-016 | MP-BR-016 | MP-T-016 |
| MP-F-017 | MP-P-05 | submit | MP-OUT-017 | MP-BR-017 | MP-T-017 |
| MP-F-018 | MP-P-05 | review | MP-OUT-018 | MP-BR-018 | MP-T-018 |
| MP-F-019 | MP-P-06 | render | MP-OUT-019 | MP-BR-019 | MP-T-019 |
| MP-F-020 | MP-P-06 | render | MP-OUT-020 | MP-BR-020 | MP-T-020 |
| MP-F-021 | MP-P-06 | export_answers | MP-OUT-021 | MP-BR-021 | MP-T-021 |
| MP-F-022 | MP-P-06 | export | MP-OUT-022 | MP-BR-022 | MP-T-022 |
| MP-F-023 | MP-P-07 | read_history | MP-OUT-023 | MP-BR-023 | MP-T-023 |
| MP-F-024 | MP-P-07 | revise | MP-OUT-024 | MP-BR-024 | MP-T-024 |
| MP-F-025 | MP-P-07 | report | MP-OUT-025 | MP-BR-025 | MP-T-025 |

## Business decisions and dependency closure
| ID | Proposed resolution | Unresolved technical verification |
| --- | --- | --- |
| Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Define version-specific archive vs identity-level lifecycle in 00.06; do not delete pinned version. |
| P-01 | M20 exact authorized exam_subject + year/class/subject/medium/group, marks, duration, status and pinned M13 syllabus link must be present. Multiple syllabus mappings require explicit authorized chosen combination by M20; no assumed union. Block creation/import/approval if missing, changed or inaccessible. Blueprint may be authored before M20 context; paper/generation execution cannot. | M20 contract finalization STEP00.05; no dummy exam rows or M20 implementation now. |
| P-02 | Use Decimal(8,2) and exact section rule. Required count k of n, equal marks m: answerable=k*m, printed=n*m. For unequal optional marks only explicit approved answer_rule defining permitted subsets and invariant total; default block. Each section actual count equals printed count; each answerable sum matches M20 target exactly. No float or arbitrary rounding. | Exceptional unequal-mark rule and scheme approval later, not inferred. |
| P-04 | Pin question version IDs, stable option IDs, ordered display mappings, blueprint/exam/pool revisions, lock set, algorithm version and seed. Shuffle only eligible MCQ display order; preserve correct identity; answer key resolves display position. Validate all sets independently then import all drafts atomically via M18; same op returns same result. Re-run is not guaranteed identical across engine versions; exact replay means read stored candidate/mapping. | Candidate storage/receipt and job outcome metadata 00.06/Phase10; no partial publication. |
| P-05 | M18 owns exact approved paper, question-only output, separate key/scheme permission, protected storage, per-request access and checksum; no public link. Approval binds content, option order, exam/syllabus and template revision. Render failure does not invalidate content approval or allocate new version; retry same snapshot. Corrections after issuance require M20 policy and new version. Retain historical usage; student/public never receive bank or keys. | Bengali/math/graph visual validation and renderer choice Phase10/16; retention policy in 00.06/00.07. |

## Implementation entry criteria
STEP 00.06 database dictionary, 00.07 permissions/fixtures, Phase01 foundation, applicable implementation phase and explicit approval remain required. Approval content/template/exam fingerprint, correction lineage and operation receipts; exact M20 authority and shared document template version semantics; artifact render state.

No runtime verification, no physical migrations, no source changes; approval is requirements-only. M06 exact per-dialog control placement, canonical integration event mapping, detailed index definition and visual proof are not fully at parity; carry forward or deepen before implementation.
