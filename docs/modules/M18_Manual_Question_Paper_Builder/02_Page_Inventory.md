# M18-02 — Page Inventory | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M18 owns paper lifecycle, ordered selection, rendering and approval. M19 uses same service for generated drafts. Exact approved M17 version only. No fabricated M20 exam context, no AI or student access.

**Dependencies:** M04,M05,M07,M13,M17; M20 examination foundation required before real exam linkage; M19 shares paper owner.

**Master database baseline (logical; not migration):** question_papers, paper_sections, paper_questions, paper_question_options, paper_approvals, paper_artifacts.

Logical page IDs are stable within this draft; actual route names and file ownership remain proposals until architecture reconciliation. One authorized page may host a drawer/modal; no new top-level module implied. Filters are permission-aware and only applicable to relevant sources.

| Page ID | Page | Context / filters | Action families | Primary output | Function IDs |
| --- | --- | --- | --- | --- | --- |
| MP-P-01 | Paper workspace | Exam subject, state, set, version | Create, clone, inspect history | Paper register and dependency readiness | MP-F-001, MP-F-002, MP-F-003 |
| MP-P-02 | Paper context and sections | Paper, subject, language, template | Set duration, instructions, section counts | Draft context and section blueprint | MP-F-004, MP-F-005, MP-F-006, MP-F-007 |
| MP-P-03 | Question selection and ordering | Section, approved bank filters | Select, replace, reorder, remove | Pinned questions and ordering | MP-F-008, MP-F-009, MP-F-010, MP-F-011, MP-F-012 |
| MP-P-04 | Validation and preview | Paper version, section, issue severity | Validate, inspect question/answer preview | Marks, numbering, answer/marking consistency | MP-F-013, MP-F-014, MP-F-015, MP-F-016 |
| MP-P-05 | Paper review | State, assigned reviewer, paper revision | Submit, return, approve | Review record and approved snapshot | MP-F-017, MP-F-018 |
| MP-P-06 | Artifact rendering and export | Approved version, artifact type | Render, download, print | Private PDF/DOCX/answer key | MP-F-019, MP-F-020, MP-F-021, MP-F-022 |
| MP-P-07 | Paper history and usage | Paper series, version, exam/set, scope | Read history, create revision | Immutable issued content and usage summary | MP-F-023, MP-F-024, MP-F-025 |

Total: 7 pages, 25 functions mapped. Empty, denied, stale, source-unavailable and error states are distinct. Sensitive content never appears in public lists, error details or cached cross-user projections.
