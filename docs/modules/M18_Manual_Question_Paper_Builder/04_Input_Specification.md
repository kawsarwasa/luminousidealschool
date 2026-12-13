# M18-04 — Input Specification | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Input register
R required; O optional; C conditional; A automatic read-only. No implicit default except explicitly stated. IDs identify controls, not permission grants. FK selects must use M05 scoped query and server validation; all text is safely encoded. Action mapping identifies registered fields; extra action context such as selected record ID, filter state, review ID and fingerprint remains explicitly listed in Step01/04. Context controls apply when required, not universally mandatory.

| Field ID | Page | Field | Storage/authority | Req | Validation / source |
| --- | --- | --- | --- | --- | --- |
| MP-IN-001 | MP-P-01 | exam subject ID | question_papers.exam_subject_id | R | M20 real authorized editable context; no placeholder |
| MP-IN-002 | MP-P-01 | set code | question_papers.set_code | R | <=20; unique version scope; required even single set |
| MP-IN-003 | MP-P-01 | source version | question_papers.id | C | Exact historical version; clone only |
| MP-IN-004 | MP-P-02 | title | question_papers.title | R | Nonblank <=200 |
| MP-IN-005 | MP-P-02 | duration minutes | question_papers.duration_minutes | A/R | Positive int; M20 authoritative; no conflicting override |
| MP-IN-006 | MP-P-02 | answerable total marks | question_papers.total_marks | A/R | Exact M20 Decimal target |
| MP-IN-007 | MP-P-02 | template | question_papers.template_version_id | R | Approved pinned document template |
| MP-IN-008 | MP-P-02 | language | question_papers.language | R | Approved enum, <=10 |
| MP-IN-009 | MP-P-02 | section name | paper_sections.title | R | Nonblank <=120 |
| MP-IN-010 | MP-P-02 | section type | paper_sections.question_type_id | R | Approved type policy |
| MP-IN-011 | MP-P-02 | printed count | paper_sections.printed_count | R | Nonnegative integer; positive for nonempty section |
| MP-IN-012 | MP-P-02 | answer count | paper_sections.answer_count | R | 0<=k<=n; nonempty section rules |
| MP-IN-013 | MP-P-02 | instructions | paper_sections.instructions | C | Safe typed content; consistent with answer rule |
| MP-IN-014 | MP-P-02 | answer rule | paper_sections.answer_rule | C | Explicit approved unequal-mark policy or equal-mark default |
| MP-IN-015 | MP-P-03 | selected versions | paper_questions.question_version_id | R | Approved exact eligible IDs; no duplicate identity |
| MP-IN-016 | MP-P-03 | ordered selection IDs | paper_questions.sort_order | R | Permutation of rows; unique stable order |
| MP-IN-017 | MP-P-03 | question number | paper_questions.question_number | A | Deterministic numbering; not user editable |
| MP-IN-018 | MP-P-03 | question marks | paper_questions.marks | A | Pinned question marks; no silent override |
| MP-IN-019 | MP-P-03 | option order | paper_question_options.display_order | A | Stable option ID permutation; exact same version |
| MP-IN-020 | MP-P-04 | preview type | query only | R | Question-only or authorized answer preview |
| MP-IN-021 | MP-P-05 | review decision/comment | paper_approvals.decision / comments | R/C | Scope, exact review revision; return reason required |
| MP-IN-022 | MP-P-06 | artifact type | paper_artifacts.artifact_type | R | Question PDF/DOCX or separately authorized key/scheme |
| MP-IN-023 | MP-P-06 | artifact file/hash | paper_artifacts.file_id / checksum | A | Private media, verified hash |
| MP-IN-024 | MP-P-07 | correction reason | shared audit/lineage (mapping gap) | C | Mandatory; M20 correction policy if issued |
| MP-CTX-001 | All applicable pages | school context | M05 actor/session; not client-authoritative | A | Server-derived school ID; deny cross-school access |
| MP-CTX-002 | All applicable pages | expected revision | shared concurrency contract; storage mapping gap if absent | C | Required mutable action; stale -> conflict, no write |
| MP-CTX-003 | All applicable pages | operation ID | shared idempotency receipt; canonical contract | C | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| MP-CTX-004 | All applicable pages | decision/reason | shared approval/audit where applicable | C | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Action input and placement
| Function | Page | Action | Required action-specific context (from Step01) | Mapped registered fields (plus applicable CTX-001–004) |
| --- | --- | --- | --- | --- |
| MP-F-001 | MP-P-01 | read | exam subject; set; status; search | MP-IN-001, MP-IN-002, MP-IN-003 |
| MP-F-002 | MP-P-01 | create | exact M20 exam subject; set; title | MP-IN-001, MP-IN-002, MP-IN-004 |
| MP-F-003 | MP-P-01 | clone | source version; target context | MP-IN-003, MP-IN-001, MP-IN-002 |
| MP-F-004 | MP-P-02 | read | exam subject ID | MP-IN-001 |
| MP-F-005 | MP-P-02 | edit | title; language; duration; template; revision | MP-IN-003, MP-IN-004, MP-IN-005, MP-IN-006, MP-IN-007, MP-IN-008 |
| MP-F-006 | MP-P-02 | edit_section | section name/type; printed/answer counts; marks | MP-IN-003, MP-IN-009, MP-IN-010, MP-IN-011, MP-IN-012, MP-IN-014 |
| MP-F-007 | MP-P-02 | edit | rich instructions; revision | MP-IN-003, MP-IN-013 |
| MP-F-008 | MP-P-03 | read | curriculum/syllabus; section/type; scope | MP-IN-001, MP-IN-010 |
| MP-F-009 | MP-P-03 | add_questions | section; selected version IDs; revision | MP-IN-003, MP-IN-015 |
| MP-F-010 | MP-P-03 | replace | paper question; new version; revision | MP-IN-003, MP-IN-015, MP-IN-016 |
| MP-F-011 | MP-P-03 | reorder | section; ordered row IDs; revision | MP-IN-003, MP-IN-016 |
| MP-F-012 | MP-P-03 | remove | row; revision | MP-IN-003, MP-IN-016 |
| MP-F-013 | MP-P-04 | validate | sections; selection; optional policy | MP-IN-003, MP-IN-011, MP-IN-012, MP-IN-014, MP-IN-018 |
| MP-F-014 | MP-P-04 | validate | version; exact exam/syllabus context | MP-IN-003, MP-IN-001, MP-IN-015 |
| MP-F-015 | MP-P-04 | preview | draft or approved version; view mode | MP-IN-003, MP-IN-017, MP-IN-020 |
| MP-F-016 | MP-P-04 | preview_answers | version; answer permission | MP-IN-003, MP-IN-019, MP-IN-020 |
| MP-F-017 | MP-P-05 | submit | draft revision; validation fingerprint | MP-IN-003 |
| MP-F-018 | MP-P-05 | review | review; decision; reason | MP-IN-003, MP-IN-021 |
| MP-F-019 | MP-P-06 | render | approved version; artifact type | MP-IN-003, MP-IN-022 |
| MP-F-020 | MP-P-06 | render | approved version; artifact type | MP-IN-003, MP-IN-022 |
| MP-F-021 | MP-P-06 | export_answers | approved version; answer permission | MP-IN-003, MP-IN-022 |
| MP-F-022 | MP-P-06 | export | artifact ID; authority | MP-IN-023 |
| MP-F-023 | MP-P-07 | read_history | paper/version ID | MP-IN-003 |
| MP-F-024 | MP-P-07 | revise | approved source; reason | MP-IN-003, MP-IN-024 |
| MP-F-025 | MP-P-07 | report | authorized paper/exam scope | MP-IN-001, MP-IN-003 |

## Error contract
INVALID_INPUT: field-level errors; FORBIDDEN: no sensitive data; CONFLICT: stale/duplicate; DEPENDENCY_UNAVAILABLE: source cannot verify; successful mutation returns authoritative revision/receipt. No write on failure.
