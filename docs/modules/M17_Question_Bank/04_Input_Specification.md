# M17-04 — Input Specification | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Input register
R required; O optional; C conditional; A automatic read-only. No implicit default except explicitly stated. IDs identify controls, not permission grants. FK selects must use M05 scoped query and server validation; all text is safely encoded. Action mapping identifies registered fields; extra action context such as selected record ID, filter state, review ID and fingerprint remains explicitly listed in Step01/04. Context controls apply when required, not universally mandatory.

| Field ID | Page | Field | Storage/authority | Req | Validation / source |
| --- | --- | --- | --- | --- | --- |
| QB-001 | QB-P-01 | curriculum | curriculum_subjects.curriculum_id (derived selection) | R | Approved version; compatible class and medium |
| QB-002 | QB-P-01 | class | curriculum_subjects.class_id (derived selection) | R | Exact M12 class scope |
| QB-003 | QB-P-01 | subject | curriculum_subjects.subject_id (derived selection) | R | Exact curriculum subject |
| QB-004 | QB-P-02 | chapter | question_versions.chapter_id | R | Belongs to exact curriculum subject |
| QB-005 | QB-P-02 | topic | question_versions.topic_id | O | Belongs to selected chapter |
| QB-006 | QB-P-02 | question type | question_versions.question_type_id | R | Approved type policy |
| QB-007 | QB-P-02 | question content | question_versions.content_json | R | Safe typed rich content, nonempty |
| QB-008 | QB-P-03 | stimulus | question_stimulus_links.stimulus_id / question_stimuli.content_json | C | Required by stimulus type; immutable version link |
| QB-009 | QB-P-02 | marks | question_versions.marks | R | Decimal positive; max 999999.99; 2dp |
| QB-010 | QB-P-02 | difficulty | question_versions.difficulty | R | easy/medium/hard; human label |
| QB-011 | QB-P-03 | option A | question_options.content_json | C | Type policy; nonempty safe content; stable label |
| QB-012 | QB-P-03 | option B | question_options.content_json | C | Type policy; nonempty safe content; stable label |
| QB-013 | QB-P-03 | option C | question_options.content_json | C | Type policy; nonempty safe content; stable label |
| QB-014 | QB-P-03 | option D | question_options.content_json | C | Type policy; nonempty safe content; stable label |
| QB-015 | QB-P-03 | correct option | question_options.is_correct | C | Selected stable option ID; correct count by type |
| QB-016 | QB-P-03 | answer | question_answers.answer_json | C | Required according to type; scoped answer permission |
| QB-017 | QB-P-03 | explanation | question_answers.explanation_json | O | Safe structured rich text |
| QB-018 | QB-P-03 | subpart label | question_subparts.label | C | Unique within question version; <=12 |
| QB-019 | QB-P-03 | subpart content | question_subparts.content_json | C | Safe nonempty structured content |
| QB-020 | QB-P-03 | subpart marks | question_subparts.marks | C | Positive Decimal; exact sum equals total |
| QB-021 | QB-P-03 | subpart answer | question_answers.answer_json / subpart_id | C | Correct parent/version; expected answer required per type |
| QB-022 | QB-P-03 | marking scheme | question_answers.marking_scheme_json | O/C | Required per type policy; totals match marks |
| QB-023 | QB-P-03 | image | question_media.file_id | O | Private scoped file; validated media and upload limits |
| QB-024 | QB-P-03 | graph | question_versions.content_json | O | Typed axes/series/table values; finite bounded data |
| QB-025 | QB-P-03 | equation | question_versions.content_json | O | Safe LaTeX component; no external fetch/shell |
| QB-026 | QB-P-02 | source | question_sources.source_name | O | <=200, factual input only |
| QB-027 | QB-P-02 | source year | question_sources.source_year | O | Valid year; no assumed provenance |
| QB-028 | QB-P-02 | language | question_versions.language | R | Supported approved language enum |
| QB-029 | QB-P-02 | tags | question_tag_links.tag_id | O | Authorized unique tag IDs |
| QB-030 | QB-P-05 | review comment | question_reviews.comments | C | Required return/reject reason; bounded plain text |
| QB-IN-031 | QB-P-02 | curriculum subject ID | question_versions.curriculum_subject_id | A | Resolve exact curriculum/class/subject tuple |
| QB-IN-032 | QB-P-02 | question code/version | questions.question_code / question_versions.version | A | Unique school code, immutable version sequence |
| QB-IN-033 | QB-P-03 | component order | question_options.sort_order / question_subparts.sort_order | R | Stable positive order; no duplicate |
| QB-IN-034 | QB-P-04 | preview mode | query only | R | Question only or separately authorized answer view |
| QB-IN-035 | QB-P-05 | review decision | question_reviews.decision | R | Scoped human review; exact revision binding |
| QB-IN-036 | QB-P-06 | exact version ID | question_versions.id | R | Version-specific; never silently resolve latest |
| QB-IN-037 | QB-P-07 | type policy | question_types.configuration | C | Typed rules; referenced policy immutable/versioned gap |
| QB-IN-038 | QB-P-08 | export scope/format | query only | R | Authorized exact versions; answer export separate |
| QB-CTX-001 | All applicable pages | school context | M05 actor/session; not client-authoritative | A | Server-derived school ID; deny cross-school access |
| QB-CTX-002 | All applicable pages | expected revision | shared concurrency contract; storage mapping gap if absent | C | Required mutable action; stale -> conflict, no write |
| QB-CTX-003 | All applicable pages | operation ID | shared idempotency receipt; canonical contract | C | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| QB-CTX-004 | All applicable pages | decision/reason | shared approval/audit where applicable | C | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Action input and placement
| Function | Page | Action | Required action-specific context (from Step01) | Mapped registered fields (plus applicable CTX-001–004) |
| --- | --- | --- | --- | --- |
| QB-F-001 | QB-P-01 | read | curriculum; class; subject; chapter/topic; type; difficulty; state | QB-001, QB-002, QB-003, QB-004, QB-005, QB-006, QB-010, QB-029 |
| QB-F-002 | QB-P-01 | read | question ID; version ID | QB-IN-036 |
| QB-F-003 | QB-P-02 | create | academic hierarchy; question type | QB-001, QB-002, QB-003, QB-004, QB-005, QB-006, QB-IN-031, QB-IN-032 |
| QB-F-004 | QB-P-02 | edit | rich content; language; revision | QB-IN-036, QB-007, QB-028 |
| QB-F-005 | QB-P-02 | edit | decimal marks; allowed difficulty | QB-IN-036, QB-009, QB-010 |
| QB-F-006 | QB-P-02 | edit | source/year; tags | QB-IN-036, QB-026, QB-027, QB-029 |
| QB-F-007 | QB-P-02 | edit | chapter/topic IDs | QB-IN-036, QB-004, QB-005 |
| QB-F-008 | QB-P-03 | edit_components | ordered option content; correct choice | QB-IN-036, QB-011, QB-012, QB-013, QB-014, QB-015, QB-IN-033 |
| QB-F-009 | QB-P-03 | edit_components | labels; content; marks | QB-IN-036, QB-018, QB-019, QB-020, QB-IN-033 |
| QB-F-010 | QB-P-03 | edit_answer | question/subpart; answer; explanation | QB-IN-036, QB-016, QB-017, QB-021 |
| QB-F-011 | QB-P-03 | edit_answer | scheme; component refs | QB-IN-036, QB-022 |
| QB-F-012 | QB-P-03 | edit_components | approved/referenceable stimulus ID | QB-IN-036, QB-008 |
| QB-F-013 | QB-P-03 | edit_media | file; purpose; revision | QB-IN-036, QB-023 |
| QB-F-014 | QB-P-03 | edit_components | validated structured data | QB-IN-036, QB-024 |
| QB-F-015 | QB-P-03 | edit_components | equation markup | QB-IN-036, QB-025 |
| QB-F-016 | QB-P-04 | validate | version; type policy | QB-IN-036, QB-006 |
| QB-F-017 | QB-P-04 | preview | version; authorized view type | QB-IN-036, QB-IN-034 |
| QB-F-018 | QB-P-04 | read | content fingerprint; scope | QB-IN-036, QB-007 |
| QB-F-019 | QB-P-05 | submit | draft revision; validation fingerprint | QB-IN-036, QB-030 |
| QB-F-020 | QB-P-05 | review | review; reason; revision | QB-IN-036, QB-030, QB-IN-035 |
| QB-F-021 | QB-P-05 | approve | review; exact revision | QB-IN-036, QB-IN-035 |
| QB-F-022 | QB-P-06 | revise | approved source version | QB-IN-036, QB-IN-032 |
| QB-F-023 | QB-P-06 | archive | question/version; reason; revision | QB-IN-036 |
| QB-F-024 | QB-P-06 | read_history | question version; permitted usage scope | QB-IN-036 |
| QB-F-025 | QB-P-07 | configure | type code; component rules | QB-006, QB-IN-037 |
| QB-F-026 | QB-P-07 | configure | metadata; archive reason | QB-026, QB-027, QB-029 |
| QB-F-027 | QB-P-08 | report | academic/type/status scope | QB-001, QB-002, QB-003, QB-004, QB-006 |
| QB-F-028 | QB-P-08 | report | teacher/date/academic scope | QB-001, QB-002, QB-003 |
| QB-F-029 | QB-P-08 | export | exact version selection; purpose; format | QB-IN-036, QB-IN-038 |

## Error contract
INVALID_INPUT: field-level errors; FORBIDDEN: no sensitive data; CONFLICT: stale/duplicate; DEPENDENCY_UNAVAILABLE: source cannot verify; successful mutation returns authoritative revision/receipt. No write on failure.
