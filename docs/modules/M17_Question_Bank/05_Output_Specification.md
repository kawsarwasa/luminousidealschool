# M17-05 — Output Specification | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Output register
Every output is scoped to actor and exact source/version. Server generates derived values; unknown differs from zero. Read views must not allocate records. Exports check current permission, approved state, version and private artifact scope.

| Output ID | Function | Page | Result/columns | Source and enforcement |
| --- | --- | --- | --- | --- |
| QB-OUT-001 | QB-F-001 | QB-P-01 | scope-filtered rows | M05 class/subject permission and private question scope |
| QB-OUT-002 | QB-F-002 | QB-P-01 | content preview if authorized | Do not silently use latest version |
| QB-OUT-003 | QB-F-003 | QB-P-02 | question code and draft version | M13 approved hierarchy and M12 exact applicability |
| QB-OUT-004 | QB-F-004 | QB-P-02 | new draft revision | Sanitize rich content; no script/unsafe external fetch |
| QB-OUT-005 | QB-F-005 | QB-P-02 | validated values | Marks>0 exact Decimal; difficulty is human tag |
| QB-OUT-006 | QB-F-006 | QB-P-02 | metadata refs | Do not infer source or provenance; valid year |
| QB-OUT-007 | QB-F-007 | QB-P-02 | validated hierarchy | Topic belongs to exact chapter/version |
| QB-OUT-008 | QB-F-008 | QB-P-03 | option rows | Unique order; type policy correct count; stable identities |
| QB-OUT-009 | QB-F-009 | QB-P-03 | subparts and total | Unique labels; exact mark sum |
| QB-OUT-010 | QB-F-010 | QB-P-03 | private answer | Parent matches; distinct permission |
| QB-OUT-011 | QB-F-011 | QB-P-03 | marking scheme draft | Consistent with exact marks and type |
| QB-OUT-012 | QB-F-012 | QB-P-03 | version-pinned link | Referenced stimulus immutable |
| QB-OUT-013 | QB-F-013 | QB-P-03 | private media ref | Type/size/scan policy; no raw public URL |
| QB-OUT-014 | QB-F-014 | QB-P-03 | renderable graph/table | Schema bounds and safe renderer; no executable payload |
| QB-OUT-015 | QB-F-015 | QB-P-03 | safe render preview | Allowlisted rendering, no shell/network |
| QB-OUT-016 | QB-F-016 | QB-P-04 | component errors | Required components by approved type |
| QB-OUT-017 | QB-F-017 | QB-P-04 | question-only/answer preview | Answer permission separate; no draft public access |
| QB-OUT-018 | QB-F-018 | QB-P-04 | possible duplicate candidates | Advisory, no automatic merge or approval |
| QB-OUT-019 | QB-F-019 | QB-P-05 | review request | Exact content/media fingerprint; assigned reviewer scope |
| QB-OUT-020 | QB-F-020 | QB-P-05 | returned state and record | Append-only reviewer evidence |
| QB-OUT-021 | QB-F-021 | QB-P-05 | approved immutable version | Human correctness review, no default self approval |
| QB-OUT-022 | QB-F-022 | QB-P-06 | new draft version | Old version and usages remain intact |
| QB-OUT-023 | QB-F-023 | QB-P-06 | archive state | No new selection; old pinned paper history kept |
| QB-OUT-024 | QB-F-024 | QB-P-06 | paper/exam references | M18/M19 usage; M20 future source unavailable not zero |
| QB-OUT-025 | QB-F-025 | QB-P-07 | typed classification | No extra generation capability; policy changes versioned |
| QB-OUT-026 | QB-F-026 | QB-P-07 | classification list | Protect historical references |
| QB-OUT-027 | QB-F-027 | QB-P-08 | counts by approved/pending/type/chapter | Authorized count and data freshness |
| QB-OUT-028 | QB-F-028 | QB-P-08 | authored/reviewed counts | Distinct author/reviewer and version definition |
| QB-OUT-029 | QB-F-029 | QB-P-08 | private export receipt | Export authorization; answers separate; no student access |

## Page/report layout
| Page | Primary view | Filters | Actions |
| --- | --- | --- | --- |
| QB-P-01 | Scoped rows and approval/usage counts | Curriculum, class, subject, chapter/topic, type, status, difficulty, tag | Search, view, create |
| QB-P-02 | Question revision and validation | Draft/version, question type, parent hierarchy | Edit content, metadata, answer structure |
| QB-P-03 | Structured content and safe preview | Version, component kind, media state | Options, subparts, stimulus, equation/graph, attachment |
| QB-P-04 | Errors, answer/marking scheme preview | Version, type, scope | Check marks, duplicate hint, preview |
| QB-P-05 | Review evidence and immutable version | Status, reviewer scope, author | Submit, return, approve |
| QB-P-06 | Version lineage and authorized usage | Question ID/version, exam/paper usage scope | Inspect, create revision, archive |
| QB-P-07 | Type policy and metadata | Type, tag, status, source | Configure authorized classification |
| QB-P-08 | Authorized contribution and bank analytics | Scope, status, author, type, date | Report, preview, export |

## Report contract
Header: school name, authorized filters, exact version/effective date, generated timestamp, status and source freshness. Stable sorting with unique ID tie-breaker. Proposed default page size 25 (10/25/50); exports use same filters, exact snapshot and separate permission. Do not represent unavailable results as empty or zero.
