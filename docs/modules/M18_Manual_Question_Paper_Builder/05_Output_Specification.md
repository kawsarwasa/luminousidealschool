# M18-05 — Output Specification | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Output register
Every output is scoped to actor and exact source/version. Server generates derived values; unknown differs from zero. Read views must not allocate records. Exports check current permission, approved state, version and private artifact scope.

| Output ID | Function | Page | Result/columns | Source and enforcement |
| --- | --- | --- | --- | --- |
| MP-OUT-001 | MP-F-001 | MP-P-01 | authorized paper list | M05 confidentiality; M20 context unavailable explicitly |
| MP-OUT-002 | MP-F-002 | MP-P-01 | draft UUID and revision | Real authorized editable exam context required; no fabricated exam |
| MP-OUT-003 | MP-F-003 | MP-P-01 | new draft and provenance | Revalidate all pinned questions and target context |
| MP-OUT-004 | MP-F-004 | MP-P-02 | year/class/subject/syllabus, marks/duration | M20 authoritative; CS-D05 pinned syllabus |
| MP-OUT-005 | MP-F-005 | MP-P-02 | validated header | Positive duration; approved branding/template policy |
| MP-OUT-006 | MP-F-006 | MP-P-02 | section draft | 0<=answer<=printed; no unapproved optional mark policy |
| MP-OUT-007 | MP-F-007 | MP-P-02 | safe instruction content | No script; consistency with section choices |
| MP-OUT-008 | MP-F-008 | MP-P-03 | approved eligible version candidates | M17 exact version; M13 pinned hierarchy; M05 scope |
| MP-OUT-009 | MP-F-009 | MP-P-03 | pinned ordered rows | Eligibility and duplicate policy across paper |
| MP-OUT-010 | MP-F-010 | MP-P-03 | updated ordered row | Approved compatible version, revalidate marks |
| MP-OUT-011 | MP-F-011 | MP-P-03 | deterministic ordering | No duplicate/missing row; stable identity |
| MP-OUT-012 | MP-F-012 | MP-P-03 | updated draft | Only editable draft; no approved mutation |
| MP-OUT-013 | MP-F-013 | MP-P-04 | exact Decimal subtotal/total | Answerable not printed total; unequal optional blocked absent policy |
| MP-OUT-014 | MP-F-014 | MP-P-04 | blocking issues | Revalidate M17 approved versions, counts, type, duplicates |
| MP-OUT-015 | MP-F-015 | MP-P-04 | numbered question-only preview | No answer leakage; section numbering deterministic |
| MP-OUT-016 | MP-F-016 | MP-P-04 | private key/scheme | Exact question version and option display mapping |
| MP-OUT-017 | MP-F-017 | MP-P-05 | review request | All hard checks pass; bind exact content/option order |
| MP-OUT-018 | MP-F-018 | MP-P-05 | approval evidence | No default self approval; exact approved snapshot |
| MP-OUT-019 | MP-F-019 | MP-P-06 | private PDF | Pinned version; no re-read latest bank; Bengali/math layout check deferred |
| MP-OUT-020 | MP-F-020 | MP-P-06 | private DOCX | Same canonical content as PDF; no unapproved file |
| MP-OUT-021 | MP-F-021 | MP-P-06 | private key/marking scheme artifact | Separate permission and artifact type |
| MP-OUT-022 | MP-F-022 | MP-P-06 | private file receipt | Current authorization each request; no public raw URL |
| MP-OUT-023 | MP-F-023 | MP-P-07 | pinned questions and artifacts | Immutable approved content |
| MP-OUT-024 | MP-F-024 | MP-P-07 | new draft and lineage | No overwrite; M20 correction gate if issued |
| MP-OUT-025 | MP-F-025 | MP-P-07 | pinned version usage | Share authorized usage back to M17; no exam fabricated |

## Page/report layout
| Page | Primary view | Filters | Actions |
| --- | --- | --- | --- |
| MP-P-01 | Paper register and dependency readiness | Exam subject, state, set, version | Create, clone, inspect history |
| MP-P-02 | Draft context and section blueprint | Paper, subject, language, template | Set duration, instructions, section counts |
| MP-P-03 | Pinned questions and ordering | Section, approved bank filters | Select, replace, reorder, remove |
| MP-P-04 | Marks, numbering, answer/marking consistency | Paper version, section, issue severity | Validate, inspect question/answer preview |
| MP-P-05 | Review record and approved snapshot | State, assigned reviewer, paper revision | Submit, return, approve |
| MP-P-06 | Private PDF/DOCX/answer key | Approved version, artifact type | Render, download, print |
| MP-P-07 | Immutable issued content and usage summary | Paper series, version, exam/set, scope | Read history, create revision |

## Report contract
Header: school name, authorized filters, exact version/effective date, generated timestamp, status and source freshness. Stable sorting with unique ID tie-breaker. Proposed default page size 25 (10/25/50); exports use same filters, exact snapshot and separate permission. Do not represent unavailable results as empty or zero.
