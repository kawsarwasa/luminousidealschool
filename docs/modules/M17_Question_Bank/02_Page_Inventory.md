# M17-02 — Page Inventory | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M17 owns question identity, immutable approved version, answers and media; M18/M19 pin approved versions. No student access, AI question generation, or external AI API. Preserve Master QB-001–030 input IDs for Step04.

**Dependencies:** M05,M07,M12,M13; M18/M19 consumers; M20/M26 future.

**Master database baseline (logical; not migration):** question_types, questions, question_versions, question_options, question_subparts, question_answers, question_stimuli, question_stimulus_links, question_media, question_sources, question_tags, question_tag_links, question_reviews.

Logical page IDs are stable within this draft; actual route names and file ownership remain proposals until architecture reconciliation. One authorized page may host a drawer/modal; no new top-level module implied. Filters are permission-aware and only applicable to relevant sources.

| Page ID | Page | Context / filters | Action families | Primary output | Function IDs |
| --- | --- | --- | --- | --- | --- |
| QB-P-01 | Question bank list | Curriculum, class, subject, chapter/topic, type, status, difficulty, tag | Search, view, create | Scoped rows and approval/usage counts | QB-F-001, QB-F-002 |
| QB-P-02 | Question editor | Draft/version, question type, parent hierarchy | Edit content, metadata, answer structure | Question revision and validation | QB-F-003, QB-F-004, QB-F-005, QB-F-006, QB-F-007 |
| QB-P-03 | Question components and media | Version, component kind, media state | Options, subparts, stimulus, equation/graph, attachment | Structured content and safe preview | QB-F-008, QB-F-009, QB-F-010, QB-F-011, QB-F-012, QB-F-013, QB-F-014, QB-F-015 |
| QB-P-04 | Validation and preview | Version, type, scope | Check marks, duplicate hint, preview | Errors, answer/marking scheme preview | QB-F-016, QB-F-017, QB-F-018 |
| QB-P-05 | Review queue | Status, reviewer scope, author | Submit, return, approve | Review evidence and immutable version | QB-F-019, QB-F-020, QB-F-021 |
| QB-P-06 | Question history and usage | Question ID/version, exam/paper usage scope | Inspect, create revision, archive | Version lineage and authorized usage | QB-F-022, QB-F-023, QB-F-024 |
| QB-P-07 | Types, tags and sources | Type, tag, status, source | Configure authorized classification | Type policy and metadata | QB-F-025, QB-F-026 |
| QB-P-08 | Reports and restricted export | Scope, status, author, type, date | Report, preview, export | Authorized contribution and bank analytics | QB-F-027, QB-F-028, QB-F-029 |

Total: 8 pages, 29 functions mapped. Empty, denied, stale, source-unavailable and error states are distinct. Sensitive content never appears in public lists, error details or cached cross-user projections.
