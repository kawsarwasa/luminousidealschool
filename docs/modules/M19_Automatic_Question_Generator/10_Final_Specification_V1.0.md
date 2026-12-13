# M19-10 — Final Specification V1.0 DRAFT | Automatic Question Generator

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
| 30 | 8 | 32 | 36 | 30 | 44 | 7 | 8 | 10 | 44 |

## Function-to-page/output/rule/test map
| Function | Page | Action | Output | Rule | Test |
| --- | --- | --- | --- | --- | --- |
| AG-F-001 | AG-P-01 | read | AG-OUT-001 | AG-BR-001 | AG-T-001 |
| AG-F-002 | AG-P-01 | create | AG-OUT-002 | AG-BR-002 | AG-T-002 |
| AG-F-003 | AG-P-01 | clone | AG-OUT-003 | AG-BR-003 | AG-T-003 |
| AG-F-004 | AG-P-01 | review | AG-OUT-004 | AG-BR-004 | AG-T-004 |
| AG-F-005 | AG-P-02 | configure | AG-OUT-005 | AG-BR-005 | AG-T-005 |
| AG-F-006 | AG-P-02 | configure | AG-OUT-006 | AG-BR-006 | AG-T-006 |
| AG-F-007 | AG-P-02 | configure | AG-OUT-007 | AG-BR-007 | AG-T-007 |
| AG-F-008 | AG-P-02 | validate | AG-OUT-008 | AG-BR-008 | AG-T-008 |
| AG-F-009 | AG-P-03 | read | AG-OUT-009 | AG-BR-009 | AG-T-009 |
| AG-F-010 | AG-P-03 | read | AG-OUT-010 | AG-BR-010 | AG-T-010 |
| AG-F-011 | AG-P-03 | configure | AG-OUT-011 | AG-BR-011 | AG-T-011 |
| AG-F-012 | AG-P-03 | validate | AG-OUT-012 | AG-BR-012 | AG-T-012 |
| AG-F-013 | AG-P-04 | configure | AG-OUT-013 | AG-BR-013 | AG-T-013 |
| AG-F-014 | AG-P-04 | configure | AG-OUT-014 | AG-BR-014 | AG-T-014 |
| AG-F-015 | AG-P-04 | validate | AG-OUT-015 | AG-BR-015 | AG-T-015 |
| AG-F-016 | AG-P-05 | prepare | AG-OUT-016 | AG-BR-016 | AG-T-016 |
| AG-F-017 | AG-P-05 | generate | AG-OUT-017 | AG-BR-017 | AG-T-017 |
| AG-F-018 | AG-P-05 | read | AG-OUT-018 | AG-BR-018 | AG-T-018 |
| AG-F-019 | AG-P-05 | cancel | AG-OUT-019 | AG-BR-019 | AG-T-019 |
| AG-F-020 | AG-P-05 | validate | AG-OUT-020 | AG-BR-020 | AG-T-020 |
| AG-F-021 | AG-P-06 | apply_draft | AG-OUT-021 | AG-BR-021 | AG-T-021 |
| AG-F-022 | AG-P-06 | regenerate | AG-OUT-022 | AG-BR-022 | AG-T-022 |
| AG-F-023 | AG-P-06 | replace_via_owner | AG-OUT-023 | AG-BR-023 | AG-T-023 |
| AG-F-024 | AG-P-06 | read | AG-OUT-024 | AG-BR-024 | AG-T-024 |
| AG-F-025 | AG-P-07 | report | AG-OUT-025 | AG-BR-025 | AG-T-025 |
| AG-F-026 | AG-P-07 | report | AG-OUT-026 | AG-BR-026 | AG-T-026 |
| AG-F-027 | AG-P-07 | report | AG-OUT-027 | AG-BR-027 | AG-T-027 |
| AG-F-028 | AG-P-07 | export | AG-OUT-028 | AG-BR-028 | AG-T-028 |
| AG-F-029 | AG-P-08 | validate | AG-OUT-029 | AG-BR-029 | AG-T-029 |
| AG-F-030 | AG-P-08 | submit_via_owner | AG-OUT-030 | AG-BR-030 | AG-T-030 |

## Business decisions and dependency closure
| ID | Proposed resolution | Unresolved technical verification |
| --- | --- | --- |
| Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Define version-specific archive vs identity-level lifecycle in 00.06; do not delete pinned version. |
| P-01 | M20 exact authorized exam_subject + year/class/subject/medium/group, marks, duration, status and pinned M13 syllabus link must be present. Multiple syllabus mappings require explicit authorized chosen combination by M20; no assumed union. Block creation/import/approval if missing, changed or inaccessible. Blueprint may be authored before M20 context; paper/generation execution cannot. | M20 contract finalization STEP00.05; no dummy exam rows or M20 implementation now. |
| P-02 | Use Decimal(8,2) and exact section rule. Required count k of n, equal marks m: answerable=k*m, printed=n*m. For unequal optional marks only explicit approved answer_rule defining permitted subsets and invariant total; default block. Each section actual count equals printed count; each answerable sum matches M20 target exactly. No float or arbitrary rounding. | Exceptional unequal-mark rule and scheme approval later, not inferred. |
| P-03 | For percentage-of-question-count profile use largest remainder on printed count per section; floor each exact quota, allocate remaining by descending remainder and fixed easy/medium/hard order on tie. Percentage sum=100; count and marks constraints both enforced if supplied. Topic targets require pinned validated scope in snapshot; no weakening. Default prohibit duplicate question identity within a set. Across sets allow overlap only if explicit approved blueprint policy; absent policy default disallow, shortage reported. No claim of psychometric equivalence. | Percentage-of-marks not implied; if required, explicit marks target instead. Persist typed policy/seed in 00.06. |
| P-04 | Pin question version IDs, stable option IDs, ordered display mappings, blueprint/exam/pool revisions, lock set, algorithm version and seed. Shuffle only eligible MCQ display order; preserve correct identity; answer key resolves display position. Validate all sets independently then import all drafts atomically via M18; same op returns same result. Re-run is not guaranteed identical across engine versions; exact replay means read stored candidate/mapping. | Candidate storage/receipt and job outcome metadata 00.06/Phase10; no partial publication. |
| P-05 | M18 owns exact approved paper, question-only output, separate key/scheme permission, protected storage, per-request access and checksum; no public link. Approval binds content, option order, exam/syllabus and template revision. Render failure does not invalidate content approval or allocate new version; retry same snapshot. Corrections after issuance require M20 policy and new version. Retain historical usage; student/public never receive bank or keys. | Bengali/math/graph visual validation and renderer choice Phase10/16; retention policy in 00.06/00.07. |

## Implementation entry criteria
STEP 00.06 database dictionary, 00.07 permissions/fixtures, Phase01 foundation, applicable implementation phase and explicit approval remain required. Blueprint topic/cross-set policy persistence, candidate and solver status/time/cancellation metadata, exact seed/replay receipt; M20 authority and exclusion source.

No runtime verification, no physical migrations, no source changes; approval is requirements-only. M06 exact per-dialog control placement, canonical integration event mapping, detailed index definition and visual proof are not fully at parity; carry forward or deepen before implementation.
