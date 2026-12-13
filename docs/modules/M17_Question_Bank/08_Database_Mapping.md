# M17-08 — Database Mapping | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative master column register
Logical baseline copied from Master SRS/DB (routine lines 1913 onward, ID replacement approved, question/paper families through M19). Inherited school-scoped UUID PK and audit columns follow approved master common convention; exact physical changes deferred. FK tenant equality, referenced history PROTECT/RESTRICT. No migrations.

| Table | Column | Type | Nullability | Default | FK target |
| --- | --- | --- | --- | --- | --- |
| question_types | name | VARCHAR(100) | NOT NULL | — | — |
| question_types | code | VARCHAR(40) | NOT NULL | — | — |
| question_types | configuration | JSONB | NULL | — | — |
| questions | question_code | VARCHAR(40) | NOT NULL | — | — |
| questions | lifecycle_status | VARCHAR(20) | NOT NULL | active | — |
| question_versions | question_id | UUID | NOT NULL | — | questions.id |
| question_versions | version | INTEGER | NOT NULL | — | — |
| question_versions | curriculum_subject_id | UUID | NOT NULL | — | curriculum_subjects.id |
| question_versions | chapter_id | UUID | NOT NULL | — | chapters.id |
| question_versions | topic_id | UUID | NULL | — | topics.id |
| question_versions | question_type_id | UUID | NOT NULL | — | question_types.id |
| question_versions | content_json | JSONB | NOT NULL | — | — |
| question_versions | marks | NUMERIC(8,2) | NOT NULL | — | — |
| question_versions | difficulty | VARCHAR(12) | NOT NULL | — | — |
| question_versions | language | VARCHAR(10) | NOT NULL | — | — |
| question_versions | approval_status | VARCHAR(20) | NOT NULL | draft | — |
| question_options | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_options | option_label | VARCHAR(12) | NOT NULL | — | — |
| question_options | content_json | JSONB | NOT NULL | — | — |
| question_options | is_correct | BOOLEAN | NOT NULL | false | — |
| question_options | sort_order | INTEGER | NOT NULL | — | — |
| question_subparts | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_subparts | label | VARCHAR(12) | NOT NULL | — | — |
| question_subparts | content_json | JSONB | NOT NULL | — | — |
| question_subparts | marks | NUMERIC(8,2) | NOT NULL | — | — |
| question_subparts | sort_order | INTEGER | NOT NULL | — | — |
| question_answers | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_answers | subpart_id | UUID | NULL | — | question_subparts.id |
| question_answers | answer_json | JSONB | NULL | — | — |
| question_answers | explanation_json | JSONB | NULL | — | — |
| question_answers | marking_scheme_json | JSONB | NULL | — | — |
| question_stimuli | stimulus_key | UUID | NOT NULL | — | — |
| question_stimuli | version | INTEGER | NOT NULL | — | — |
| question_stimuli | content_json | JSONB | NOT NULL | — | — |
| question_stimulus_links | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_stimulus_links | stimulus_id | UUID | NOT NULL | — | question_stimuli.id |
| question_media | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_media | file_id | UUID | NOT NULL | — | media_files.id |
| question_media | media_type | VARCHAR(30) | NOT NULL | — | — |
| question_sources | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_sources | source_name | VARCHAR(200) | NOT NULL | — | — |
| question_sources | source_year | SMALLINT | NULL | — | — |
| question_tags | tag_name | VARCHAR(80) | NOT NULL | — | — |
| question_tag_links | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_tag_links | tag_id | UUID | NOT NULL | — | question_tags.id |
| question_reviews | question_version_id | UUID | NOT NULL | — | question_versions.id |
| question_reviews | reviewer_id | UUID | NOT NULL | — | users.id |
| question_reviews | decision | VARCHAR(20) | NOT NULL | — | — |
| question_reviews | comments | TEXT | NULL | — | — |
| question_reviews | reviewed_at | TIMESTAMPTZ | NOT NULL | — | — |

## Constraint and index register
| Table | Master/derived constraint | Index candidate (proposal; no duplicate unique index) |
| --- | --- | --- |
| question_types | U(school_id,code); component policy versioning gap | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| questions | U(school_id,question_code) | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_versions | U(question_id,version); marks>0; hierarchy; approved immutable | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_options | U(version,sort_order); correct count per type | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_subparts | U(version,label); sum marks equals question marks | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_answers | U(version,subpart) NULLS NOT DISTINCT; correct parent | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_stimuli | U(school_id,stimulus_key,version); immutable referenced versions | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_stimulus_links | U(version,stimulus) | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_media | Private; approved media immutable | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_sources | Valid year | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_tags | U(school_id,tag_name) | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_tag_links | U(version,tag) | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| question_reviews | Append-only; authority; no default self-approval | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |

## Input-to-storage mapping
| ID | Field | Authority/storage | Rule |
| --- | --- | --- | --- |
| QB-001 | curriculum | curriculum_subjects.curriculum_id (derived selection) | Approved version; compatible class and medium |
| QB-002 | class | curriculum_subjects.class_id (derived selection) | Exact M12 class scope |
| QB-003 | subject | curriculum_subjects.subject_id (derived selection) | Exact curriculum subject |
| QB-004 | chapter | question_versions.chapter_id | Belongs to exact curriculum subject |
| QB-005 | topic | question_versions.topic_id | Belongs to selected chapter |
| QB-006 | question type | question_versions.question_type_id | Approved type policy |
| QB-007 | question content | question_versions.content_json | Safe typed rich content, nonempty |
| QB-008 | stimulus | question_stimulus_links.stimulus_id / question_stimuli.content_json | Required by stimulus type; immutable version link |
| QB-009 | marks | question_versions.marks | Decimal positive; max 999999.99; 2dp |
| QB-010 | difficulty | question_versions.difficulty | easy/medium/hard; human label |
| QB-011 | option A | question_options.content_json | Type policy; nonempty safe content; stable label |
| QB-012 | option B | question_options.content_json | Type policy; nonempty safe content; stable label |
| QB-013 | option C | question_options.content_json | Type policy; nonempty safe content; stable label |
| QB-014 | option D | question_options.content_json | Type policy; nonempty safe content; stable label |
| QB-015 | correct option | question_options.is_correct | Selected stable option ID; correct count by type |
| QB-016 | answer | question_answers.answer_json | Required according to type; scoped answer permission |
| QB-017 | explanation | question_answers.explanation_json | Safe structured rich text |
| QB-018 | subpart label | question_subparts.label | Unique within question version; <=12 |
| QB-019 | subpart content | question_subparts.content_json | Safe nonempty structured content |
| QB-020 | subpart marks | question_subparts.marks | Positive Decimal; exact sum equals total |
| QB-021 | subpart answer | question_answers.answer_json / subpart_id | Correct parent/version; expected answer required per type |
| QB-022 | marking scheme | question_answers.marking_scheme_json | Required per type policy; totals match marks |
| QB-023 | image | question_media.file_id | Private scoped file; validated media and upload limits |
| QB-024 | graph | question_versions.content_json | Typed axes/series/table values; finite bounded data |
| QB-025 | equation | question_versions.content_json | Safe LaTeX component; no external fetch/shell |
| QB-026 | source | question_sources.source_name | <=200, factual input only |
| QB-027 | source year | question_sources.source_year | Valid year; no assumed provenance |
| QB-028 | language | question_versions.language | Supported approved language enum |
| QB-029 | tags | question_tag_links.tag_id | Authorized unique tag IDs |
| QB-030 | review comment | question_reviews.comments | Required return/reject reason; bounded plain text |
| QB-IN-031 | curriculum subject ID | question_versions.curriculum_subject_id | Resolve exact curriculum/class/subject tuple |
| QB-IN-032 | question code/version | questions.question_code / question_versions.version | Unique school code, immutable version sequence |
| QB-IN-033 | component order | question_options.sort_order / question_subparts.sort_order | Stable positive order; no duplicate |
| QB-IN-034 | preview mode | query only | Question only or separately authorized answer view |
| QB-IN-035 | review decision | question_reviews.decision | Scoped human review; exact revision binding |
| QB-IN-036 | exact version ID | question_versions.id | Version-specific; never silently resolve latest |
| QB-IN-037 | type policy | question_types.configuration | Typed rules; referenced policy immutable/versioned gap |
| QB-IN-038 | export scope/format | query only | Authorized exact versions; answer export separate |
| QB-CTX-001 | school context | M05 actor/session; not client-authoritative | Server-derived school ID; deny cross-school access |
| QB-CTX-002 | expected revision | shared concurrency contract; storage mapping gap if absent | Required mutable action; stale -> conflict, no write |
| QB-CTX-003 | operation ID | shared idempotency receipt; canonical contract | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| QB-CTX-004 | decision/reason | shared approval/audit where applicable | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Relationship register
| From | Column | To | Integrity |
| --- | --- | --- | --- |
| question_versions | question_id | questions.id | Same school; historical/reference protection |
| question_versions | curriculum_subject_id | curriculum_subjects.id | Same school; historical/reference protection |
| question_versions | chapter_id | chapters.id | Same school; historical/reference protection |
| question_versions | topic_id | topics.id | Same school; historical/reference protection |
| question_versions | question_type_id | question_types.id | Same school; historical/reference protection |
| question_options | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_subparts | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_answers | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_answers | subpart_id | question_subparts.id | Same school; historical/reference protection |
| question_stimulus_links | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_stimulus_links | stimulus_id | question_stimuli.id | Same school; historical/reference protection |
| question_media | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_media | file_id | media_files.id | Same school; historical/reference protection |
| question_sources | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_tag_links | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_tag_links | tag_id | question_tags.id | Same school; historical/reference protection |
| question_reviews | question_version_id | question_versions.id | Same school; historical/reference protection |
| question_reviews | reviewer_id | users.id | Same school; historical/reference protection |

## Unresolved physical design (not silently implemented)
Question author/actor provenance from shared audit or explicit schema, per-version type policy, review fingerprint, version-specific archival and secure graph/math rendering limits.

Changes must be proposed in STEP 00.06 with impact on earlier modules and exact DDL/test strategy. Existing shared objects must be reused. No invented approved columns for mapping gaps.
