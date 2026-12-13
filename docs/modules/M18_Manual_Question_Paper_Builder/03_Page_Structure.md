# M18-03 — Page Structure & Filter Applicability | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M18 owns paper lifecycle, ordered selection, rendering and approval. M19 uses same service for generated drafts. Exact approved M17 version only. No fabricated M20 exam context, no AI or student access.

**Dependencies:** M04,M05,M07,M13,M17; M20 examination foundation required before real exam linkage; M19 shares paper owner.

**Master database baseline (logical; not migration):** question_papers, paper_sections, paper_questions, paper_question_options, paper_approvals, paper_artifacts.

Proposed layout: preserve original dashboard shell, topbar, sidebar, red/gold/blue palette, CSS cascade, mobile drawer and original logo. No redesign. Per-page filter applicability below is restricted to authorized data. Context changes revalidate dependent filters; no unauthorized totals. Exact field widgets, dialogs, outputs and component IDs are specified in Steps 04–09.

## MP-P-01 — Paper workspace

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-01-S01 | Context and breadcrumb | Exam subject, state, set, version |
| MP-P-01-S02 | Authorized action bar | Create, clone, inspect history |
| MP-P-01-S03 | Primary work area | Paper register and dependency readiness |
| MP-P-01-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-001 | read | exam subject; set; status; search | M05 confidentiality; M20 context unavailable explicitly |
| MP-F-002 | create | exact M20 exam subject; set; title | Real authorized editable exam context required; no fabricated exam |
| MP-F-003 | clone | source version; target context | Revalidate all pinned questions and target context |


## MP-P-02 — Paper context and sections

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-02-S01 | Context and breadcrumb | Paper, subject, language, template |
| MP-P-02-S02 | Authorized action bar | Set duration, instructions, section counts |
| MP-P-02-S03 | Primary work area | Draft context and section blueprint |
| MP-P-02-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-004 | read | exam subject ID | M20 authoritative; CS-D05 pinned syllabus |
| MP-F-005 | edit | title; language; duration; template; revision | Positive duration; approved branding/template policy |
| MP-F-006 | edit_section | section name/type; printed/answer counts; marks | 0<=answer<=printed; no unapproved optional mark policy |
| MP-F-007 | edit | rich instructions; revision | No script; consistency with section choices |


## MP-P-03 — Question selection and ordering

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-03-S01 | Context and breadcrumb | Section, approved bank filters |
| MP-P-03-S02 | Authorized action bar | Select, replace, reorder, remove |
| MP-P-03-S03 | Primary work area | Pinned questions and ordering |
| MP-P-03-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-008 | read | curriculum/syllabus; section/type; scope | M17 exact version; M13 pinned hierarchy; M05 scope |
| MP-F-009 | add_questions | section; selected version IDs; revision | Eligibility and duplicate policy across paper |
| MP-F-010 | replace | paper question; new version; revision | Approved compatible version, revalidate marks |
| MP-F-011 | reorder | section; ordered row IDs; revision | No duplicate/missing row; stable identity |
| MP-F-012 | remove | row; revision | Only editable draft; no approved mutation |


## MP-P-04 — Validation and preview

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-04-S01 | Context and breadcrumb | Paper version, section, issue severity |
| MP-P-04-S02 | Authorized action bar | Validate, inspect question/answer preview |
| MP-P-04-S03 | Primary work area | Marks, numbering, answer/marking consistency |
| MP-P-04-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-013 | validate | sections; selection; optional policy | Answerable not printed total; unequal optional blocked absent policy |
| MP-F-014 | validate | version; exact exam/syllabus context | Revalidate M17 approved versions, counts, type, duplicates |
| MP-F-015 | preview | draft or approved version; view mode | No answer leakage; section numbering deterministic |
| MP-F-016 | preview_answers | version; answer permission | Exact question version and option display mapping |


## MP-P-05 — Paper review

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-05-S01 | Context and breadcrumb | State, assigned reviewer, paper revision |
| MP-P-05-S02 | Authorized action bar | Submit, return, approve |
| MP-P-05-S03 | Primary work area | Review record and approved snapshot |
| MP-P-05-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-017 | submit | draft revision; validation fingerprint | All hard checks pass; bind exact content/option order |
| MP-F-018 | review | review; decision; reason | No default self approval; exact approved snapshot |


## MP-P-06 — Artifact rendering and export

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-06-S01 | Context and breadcrumb | Approved version, artifact type |
| MP-P-06-S02 | Authorized action bar | Render, download, print |
| MP-P-06-S03 | Primary work area | Private PDF/DOCX/answer key |
| MP-P-06-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-019 | render | approved version; artifact type | Pinned version; no re-read latest bank; Bengali/math layout check deferred |
| MP-F-020 | render | approved version; artifact type | Same canonical content as PDF; no unapproved file |
| MP-F-021 | export_answers | approved version; answer permission | Separate permission and artifact type |
| MP-F-022 | export | artifact ID; authority | Current authorization each request; no public raw URL |


## MP-P-07 — Paper history and usage

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| MP-P-07-S01 | Context and breadcrumb | Paper series, version, exam/set, scope |
| MP-P-07-S02 | Authorized action bar | Read history, create revision |
| MP-P-07-S03 | Primary work area | Immutable issued content and usage summary |
| MP-P-07-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| MP-F-023 | read_history | paper/version ID | Immutable approved content |
| MP-F-024 | revise | approved source; reason | No overwrite; M20 correction gate if issued |
| MP-F-025 | report | authorized paper/exam scope | Share authorized usage back to M17; no exam fabricated |

