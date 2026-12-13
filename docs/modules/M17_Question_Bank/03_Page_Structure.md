# M17-03 — Page Structure & Filter Applicability | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M17 owns question identity, immutable approved version, answers and media; M18/M19 pin approved versions. No student access, AI question generation, or external AI API. Preserve Master QB-001–030 input IDs for Step04.

**Dependencies:** M05,M07,M12,M13; M18/M19 consumers; M20/M26 future.

**Master database baseline (logical; not migration):** question_types, questions, question_versions, question_options, question_subparts, question_answers, question_stimuli, question_stimulus_links, question_media, question_sources, question_tags, question_tag_links, question_reviews.

Proposed layout: preserve original dashboard shell, topbar, sidebar, red/gold/blue palette, CSS cascade, mobile drawer and original logo. No redesign. Per-page filter applicability below is restricted to authorized data. Context changes revalidate dependent filters; no unauthorized totals. Exact field widgets, dialogs, outputs and component IDs are specified in Steps 04–09.

## QB-P-01 — Question bank list

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-01-S01 | Context and breadcrumb | Curriculum, class, subject, chapter/topic, type, status, difficulty, tag |
| QB-P-01-S02 | Authorized action bar | Search, view, create |
| QB-P-01-S03 | Primary work area | Scoped rows and approval/usage counts |
| QB-P-01-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-001 | read | curriculum; class; subject; chapter/topic; type; difficulty; state | M05 class/subject permission and private question scope |
| QB-F-002 | read | question ID; version ID | Do not silently use latest version |


## QB-P-02 — Question editor

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-02-S01 | Context and breadcrumb | Draft/version, question type, parent hierarchy |
| QB-P-02-S02 | Authorized action bar | Edit content, metadata, answer structure |
| QB-P-02-S03 | Primary work area | Question revision and validation |
| QB-P-02-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-003 | create | academic hierarchy; question type | M13 approved hierarchy and M12 exact applicability |
| QB-F-004 | edit | rich content; language; revision | Sanitize rich content; no script/unsafe external fetch |
| QB-F-005 | edit | decimal marks; allowed difficulty | Marks>0 exact Decimal; difficulty is human tag |
| QB-F-006 | edit | source/year; tags | Do not infer source or provenance; valid year |
| QB-F-007 | edit | chapter/topic IDs | Topic belongs to exact chapter/version |


## QB-P-03 — Question components and media

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-03-S01 | Context and breadcrumb | Version, component kind, media state |
| QB-P-03-S02 | Authorized action bar | Options, subparts, stimulus, equation/graph, attachment |
| QB-P-03-S03 | Primary work area | Structured content and safe preview |
| QB-P-03-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-008 | edit_components | ordered option content; correct choice | Unique order; type policy correct count; stable identities |
| QB-F-009 | edit_components | labels; content; marks | Unique labels; exact mark sum |
| QB-F-010 | edit_answer | question/subpart; answer; explanation | Parent matches; distinct permission |
| QB-F-011 | edit_answer | scheme; component refs | Consistent with exact marks and type |
| QB-F-012 | edit_components | approved/referenceable stimulus ID | Referenced stimulus immutable |
| QB-F-013 | edit_media | file; purpose; revision | Type/size/scan policy; no raw public URL |
| QB-F-014 | edit_components | validated structured data | Schema bounds and safe renderer; no executable payload |
| QB-F-015 | edit_components | equation markup | Allowlisted rendering, no shell/network |


## QB-P-04 — Validation and preview

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-04-S01 | Context and breadcrumb | Version, type, scope |
| QB-P-04-S02 | Authorized action bar | Check marks, duplicate hint, preview |
| QB-P-04-S03 | Primary work area | Errors, answer/marking scheme preview |
| QB-P-04-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-016 | validate | version; type policy | Required components by approved type |
| QB-F-017 | preview | version; authorized view type | Answer permission separate; no draft public access |
| QB-F-018 | read | content fingerprint; scope | Advisory, no automatic merge or approval |


## QB-P-05 — Review queue

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-05-S01 | Context and breadcrumb | Status, reviewer scope, author |
| QB-P-05-S02 | Authorized action bar | Submit, return, approve |
| QB-P-05-S03 | Primary work area | Review evidence and immutable version |
| QB-P-05-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-019 | submit | draft revision; validation fingerprint | Exact content/media fingerprint; assigned reviewer scope |
| QB-F-020 | review | review; reason; revision | Append-only reviewer evidence |
| QB-F-021 | approve | review; exact revision | Human correctness review, no default self approval |


## QB-P-06 — Question history and usage

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-06-S01 | Context and breadcrumb | Question ID/version, exam/paper usage scope |
| QB-P-06-S02 | Authorized action bar | Inspect, create revision, archive |
| QB-P-06-S03 | Primary work area | Version lineage and authorized usage |
| QB-P-06-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-022 | revise | approved source version | Old version and usages remain intact |
| QB-F-023 | archive | question/version; reason; revision | No new selection; old pinned paper history kept |
| QB-F-024 | read_history | question version; permitted usage scope | M18/M19 usage; M20 future source unavailable not zero |


## QB-P-07 — Types, tags and sources

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-07-S01 | Context and breadcrumb | Type, tag, status, source |
| QB-P-07-S02 | Authorized action bar | Configure authorized classification |
| QB-P-07-S03 | Primary work area | Type policy and metadata |
| QB-P-07-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-025 | configure | type code; component rules | No extra generation capability; policy changes versioned |
| QB-F-026 | configure | metadata; archive reason | Protect historical references |


## QB-P-08 — Reports and restricted export

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| QB-P-08-S01 | Context and breadcrumb | Scope, status, author, type, date |
| QB-P-08-S02 | Authorized action bar | Report, preview, export |
| QB-P-08-S03 | Primary work area | Authorized contribution and bank analytics |
| QB-P-08-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| QB-F-027 | report | academic/type/status scope | Authorized count and data freshness |
| QB-F-028 | report | teacher/date/academic scope | Distinct author/reviewer and version definition |
| QB-F-029 | export | exact version selection; purpose; format | Export authorization; answers separate; no student access |

