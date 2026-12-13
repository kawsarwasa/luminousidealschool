# M19-04 — Input Specification | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Input register
R required; O optional; C conditional; A automatic read-only. No implicit default except explicitly stated. IDs identify controls, not permission grants. FK selects must use M05 scoped query and server validation; all text is safely encoded. Action mapping identifies registered fields; extra action context such as selected record ID, filter state, review ID and fingerprint remains explicitly listed in Step01/04. Context controls apply when required, not universally mandatory.

| Field ID | Page | Field | Storage/authority | Req | Validation / source |
| --- | --- | --- | --- | --- | --- |
| AG-IN-001 | AG-P-01 | blueprint name | exam_blueprints.name | R | Nonblank <=160 |
| AG-IN-002 | AG-P-01 | class | exam_blueprints.class_id | R | Authorized M12 class |
| AG-IN-003 | AG-P-01 | subject | exam_blueprints.subject_id | R | Exact authorized subject applicability |
| AG-IN-004 | AG-P-01 | total marks | exam_blueprints.total_marks | R | Positive Decimal(8,2); exam target check later |
| AG-IN-005 | AG-P-01 | blueprint version | exam_blueprints.version | A | Immutable approved version sequence |
| AG-IN-006 | AG-P-02 | section title | blueprint_sections.title | R | Nonblank <=120 |
| AG-IN-007 | AG-P-02 | question type | blueprint_sections.question_type_id | R | Approved type policy |
| AG-IN-008 | AG-P-02 | printed count | blueprint_sections.printed_count | R | Positive integer per nonempty section |
| AG-IN-009 | AG-P-02 | answer count | blueprint_sections.answer_count | R | 0<=k<=n; approved answer rule |
| AG-IN-010 | AG-P-02 | marks per question | blueprint_sections.marks_per_question | C | Positive Decimal(8,2), equal-mark default |
| AG-IN-011 | AG-P-02 | answer rule | blueprint_sections.answer_rule | C | Explicit optional rule if unequal marks |
| AG-IN-012 | AG-P-02 | chapter ID | blueprint_chapter_rules.chapter_id | C | Exact pinned syllabus hierarchy |
| AG-IN-013 | AG-P-02 | target count | blueprint_chapter_rules.target_count | C | Nonnegative; at least count or marks |
| AG-IN-014 | AG-P-02 | target marks | blueprint_chapter_rules.target_marks | C | Nonnegative exact Decimal |
| AG-IN-015 | AG-P-02 | difficulty | blueprint_difficulty_rules.difficulty | C | easy/medium/hard |
| AG-IN-016 | AG-P-02 | target percentage | blueprint_difficulty_rules.target_percentage | C | 0..100; sum100; largest remainder |
| AG-IN-017 | AG-P-02 | topic IDs and policy | question_generation_inputs.rules_snapshot / blueprint persistence gap | C | Exact syllabus scope; explicit type/units |
| AG-IN-018 | AG-P-03 | exam subject | question_generation_jobs.exam_subject_id | R | Real M20 context; no invented exam rows |
| AG-IN-019 | AG-P-03 | blueprint | question_generation_jobs.blueprint_id | R | Exact approved version compatible with exam |
| AG-IN-020 | AG-P-03 | excluded exams | generation_excluded_exams.exam_id | O | Authorized historical IDs; source available |
| AG-IN-021 | AG-P-04 | set count | question_generation_jobs.set_count | R | Positive; default1 per Master; bounded policy |
| AG-IN-022 | AG-P-04 | shuffle | question_generation_jobs.shuffle_options | O | Boolean false; only eligible MCQ |
| AG-IN-023 | AG-P-04 | locked rows | question_generation_inputs.rules_snapshot.locked_versions | O | Exact source draft/version; valid eligible IDs |
| AG-IN-024 | AG-P-04 | cross-set selection policy | question_generation_inputs.rules_snapshot.selection_rule | R | Approved enum; default no overlap proposed |
| AG-IN-025 | AG-P-05 | random seed | question_generation_jobs.random_seed | A | Pinned BIGINT; server generated; audit |
| AG-IN-026 | AG-P-05 | algorithm version | question_generation_jobs.algorithm_version | A | Pinned engine and policy version |
| AG-IN-027 | AG-P-05 | job ID | question_generation_jobs.id | A | Server UUID; authorized scope |
| AG-IN-028 | AG-P-05 | candidate/outcome | proposed result binding / question_generation_issues | A | Typed status; exact candidate checksum |
| AG-IN-029 | AG-P-06 | candidate set hash | proposed operation binding | A | Verified immutable candidate; no user override |
| AG-IN-030 | AG-P-06 | replacement version | M18 paper_questions.question_version_id | C | Exact eligible version; revalidate whole blueprint |
| AG-IN-031 | AG-P-07 | diagnostic filter | query only | O | Job/set/section/rule; scope; no raw answers |
| AG-IN-032 | AG-P-08 | draft ID/revision | M18 canonical paper service | R | Exact authorized draft; owner revalidate and submit |
| AG-CTX-001 | All applicable pages | school context | M05 actor/session; not client-authoritative | A | Server-derived school ID; deny cross-school access |
| AG-CTX-002 | All applicable pages | expected revision | shared concurrency contract; storage mapping gap if absent | C | Required mutable action; stale -> conflict, no write |
| AG-CTX-003 | All applicable pages | operation ID | shared idempotency receipt; canonical contract | C | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| AG-CTX-004 | All applicable pages | decision/reason | shared approval/audit where applicable | C | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Action input and placement
| Function | Page | Action | Required action-specific context (from Step01) | Mapped registered fields (plus applicable CTX-001–004) |
| --- | --- | --- | --- | --- |
| AG-F-001 | AG-P-01 | read | class/subject; state; version | AG-IN-002, AG-IN-003, AG-IN-005 |
| AG-F-002 | AG-P-01 | create | name; class; subject; version | AG-IN-001, AG-IN-002, AG-IN-003, AG-IN-004, AG-IN-005 |
| AG-F-003 | AG-P-01 | clone | source version; new version | AG-IN-019, AG-IN-005 |
| AG-F-004 | AG-P-01 | review | revision; decision; reason | AG-IN-019, AG-IN-005 |
| AG-F-005 | AG-P-02 | configure | section type; printed/answer count; marks | AG-IN-019, AG-IN-006, AG-IN-007, AG-IN-008, AG-IN-009, AG-IN-010, AG-IN-011 |
| AG-F-006 | AG-P-02 | configure | eligible chapter/topic IDs; counts/marks | AG-IN-019, AG-IN-012, AG-IN-013, AG-IN-014, AG-IN-017 |
| AG-F-007 | AG-P-02 | configure | difficulty weights/counts | AG-IN-019, AG-IN-015, AG-IN-016 |
| AG-F-008 | AG-P-02 | validate | sections; target marks; policies | AG-IN-019, AG-IN-004, AG-IN-008, AG-IN-009, AG-IN-010, AG-IN-011 |
| AG-F-009 | AG-P-03 | read | M20 exam subject; syllabus | AG-IN-018 |
| AG-F-010 | AG-P-03 | read | blueprint; approved versions; scope | AG-IN-018, AG-IN-019 |
| AG-F-011 | AG-P-03 | configure | authorized exam IDs; policy | AG-IN-018, AG-IN-020 |
| AG-F-012 | AG-P-03 | validate | eligible pool; rule profile | AG-IN-018, AG-IN-019, AG-IN-020 |
| AG-F-013 | AG-P-04 | configure | positive set count; MCQ shuffle flag | AG-IN-021, AG-IN-022 |
| AG-F-014 | AG-P-04 | configure | source paper/set; selected row IDs | AG-IN-023 |
| AG-F-015 | AG-P-04 | validate | set count; overlap policy; pool | AG-IN-021, AG-IN-024 |
| AG-F-016 | AG-P-05 | prepare | blueprint/exam/pool refs; locks; exclusions; seed/version | AG-IN-018, AG-IN-019, AG-IN-020, AG-IN-021, AG-IN-022, AG-IN-023, AG-IN-024, AG-IN-025, AG-IN-026 |
| AG-F-017 | AG-P-05 | generate | snapshot; operation ID | AG-IN-027 |
| AG-F-018 | AG-P-05 | read | job ID | AG-IN-027 |
| AG-F-019 | AG-P-05 | cancel | job; reason | AG-IN-027 |
| AG-F-020 | AG-P-05 | validate | candidate IDs; exact option order; rules | AG-IN-027, AG-IN-028, AG-IN-029 |
| AG-F-021 | AG-P-06 | apply_draft | candidate hash; job; operation ID | AG-IN-027, AG-IN-029 |
| AG-F-022 | AG-P-06 | regenerate | source candidate/draft; locked IDs; scope | AG-IN-023, AG-IN-027, AG-IN-032 |
| AG-F-023 | AG-P-06 | replace_via_owner | draft question; approved eligible replacement | AG-IN-030, AG-IN-032 |
| AG-F-024 | AG-P-06 | read | set; paper question | AG-IN-032 |
| AG-F-025 | AG-P-07 | report | job; set; rule | AG-IN-027, AG-IN-031 |
| AG-F-026 | AG-P-07 | report | job; rule; scope | AG-IN-027, AG-IN-031 |
| AG-F-027 | AG-P-07 | report | sets; policy | AG-IN-027, AG-IN-031 |
| AG-F-028 | AG-P-07 | export | job; authorized scope | AG-IN-027, AG-IN-031 |
| AG-F-029 | AG-P-08 | validate | M18 draft; exam/blueprint/pool revisions | AG-IN-018, AG-IN-019, AG-IN-032 |
| AG-F-030 | AG-P-08 | submit_via_owner | draft ID; current revision | AG-IN-032 |

## Error contract
INVALID_INPUT: field-level errors; FORBIDDEN: no sensitive data; CONFLICT: stale/duplicate; DEPENDENCY_UNAVAILABLE: source cannot verify; successful mutation returns authoritative revision/receipt. No write on failure.
