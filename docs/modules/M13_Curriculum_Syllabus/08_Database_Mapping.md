# M13-08 — Database Mapping | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Database register
| DB ID | Table or logical object | Status / owner | Columns (R required/O nullable/C conditional) | Constraints / enforcement | Source / decision |
| --- | --- | --- | --- | --- | --- |
| CS-DB-001 | curricula | M13 baseline | name VARCHAR160 R; version VARCHAR40 R; medium_id UUID FK R; status VARCHAR20 R default draft | U(school_id,name,version,medium_id); approved hierarchy immutable | Master / CS-D01 |
| CS-DB-002 | curriculum_subjects | M13 baseline | curriculum_id UUID FK R; class_id UUID FK R; subject_id UUID FK R | U(curriculum_id,class_id,subject_id); valid M12 applicability | Master / CS-D02 |
| CS-DB-003 | chapters | M13 baseline | curriculum_subject_id UUID FK R; chapter_no VARCHAR20 R; title VARCHAR200 R; sort_order INTEGER R default0 | U(curriculum_subject_id,chapter_no); proposed sort>=0 | Master / CS-D02 |
| CS-DB-004 | topics | M13 baseline | chapter_id UUID FK R; title VARCHAR200 R; sort_order INTEGER R default0 | U(chapter_id,title); exact parent; proposed sort>=0 | Master / CS-D02 |
| CS-DB-005 | syllabuses | M13 baseline | academic_year_id UUID FK R; curriculum_subject_id UUID FK R; title VARCHAR160 R; file_id UUID FK O; version INTEGER R; status VARCHAR20 R default draft | U(year,curriculum_subject,title,version); published immutable; proposed version>0 | Master / CS-D03,D04 |
| CS-DB-006 | syllabus_chapters | M13 baseline | syllabus_id UUID FK R; chapter_id UUID FK R | U(syllabus_id,chapter_id); exact curriculum subject match | Master / CS-D03 |
| CS-DB-007 | syllabus_topics | M13 baseline | syllabus_id UUID FK R; topic_id UUID FK R | U(syllabus_id,topic_id); parent curriculum match | Master / CS-D03 |
| CS-DB-008 | exam_syllabuses | Master baseline; M20 owns apply, M13 shares read | exam_subject_id UUID FK R; syllabus_id UUID FK R | U(exam_subject_id,syllabus_id) baseline; proposed one current link, history design later; subject/year match | Master / CS-D05 |
| CS-DB-009 | curricula / syllabuses version provenance | Proposed extension, not approved | parent_version_id UUID FK O; revision BIGINT R default1 if approved; review_fingerprint VARCHAR128 O | Same series/medium or year/context; no cycles; exact version immutable after approved state | CS-D01/D04, STEP00.06 |
| CS-DB-010 | curriculum_syllabus_reviews | Proposed shared workflow evidence, not approved | entity_kind VARCHAR20 R; curriculum_id UUID FK C; syllabus_id UUID FK C; reviewed_revision BIGINT R; fingerprint VARCHAR128 R; decision VARCHAR30 R; reason VARCHAR1000 C; reviewed_by UUID FK R; reviewed_at TIMESTAMPTZ R; operation_ref UUID R | Exactly one entity reference; append only; U(school_id,operation_ref); reuse shared approval if sufficient | CS-D04, STEP00.06 |
| CS-DB-011 | Publication context/history | Proposed logical register, no physical table approved | Series/context key, exact syllabus_id, review_ref, published_by/at, superseded_ref; approved public projection reference if applicable | One current version per approved context; preserve old links; normalize against M02/shared audit | CS-D04, STEP00.06 |
| CS-DB-012 | classes / subjects / academic_years / school_mediums / media_files / exam_subjects | Existing owner references, no copies | M12 class/subject, M04 year/medium, shared private media, M20 exam subject | Same school; historical refs protected; M20 unavailable blocks exam link | Master / B-16 |

Common PK/FK/audit columns use approved Master/M06 conventions; no new tenant model. All FKs target authoritative IDs, enforce same-school scope and PROTECT/RESTRICT on referenced history. No destructive migration. R3 shared object fields remain authoritative; baseline shorthand above does not override its extensions. Candidate objects and columns are not approved and must be reconciled with existing shared workflow before SQL/Django migration.

## Input storage traceability
| Input ID | Storage/command | Validation |
| --- | --- | --- |
| CS-IN-001 | curricula.name | Trim, nonempty; scoped unique tuple |
| CS-IN-002 | curricula.version | Explicit school-defined label; unique within name/medium |
| CS-IN-003 | curricula.medium_id | M04 valid enabled for new version; historical refs readable |
| CS-IN-004 | curricula.status | Guarded draft/review/approved/archive lifecycle proposal |
| CS-IN-005 | curriculum_subjects.curriculum_id or query | Same school/version; mutable for content write |
| CS-IN-006 | curriculum_subjects.class_id | M12 valid class and medium applicability |
| CS-IN-007 | curriculum_subjects.subject_id | M12 valid subject; context checked; no duplicate master |
| CS-IN-008 | chapters.curriculum_subject_id / syllabuses.curriculum_subject_id | Exact parent version; school and context |
| CS-IN-009 | chapters.chapter_no | Unique per curriculum subject; text supports nonnumeric school labels |
| CS-IN-010 | chapters.title | Trim; nonempty |
| CS-IN-011 | chapters.sort_order | >=0 proposed; deterministic tie by stable ID; reorder exact set |
| CS-IN-012 | topics.chapter_id | Exact valid parent; cannot silently reparent approved topic |
| CS-IN-013 | topics.title | Trim nonempty; unique normalized title within chapter |
| CS-IN-014 | topics.sort_order | >=0 proposed; stable tie handling |
| CS-IN-015 | syllabuses.academic_year_id | M04 valid year; exact M12 applicability for selected class/subject/medium |
| CS-IN-016 | syllabuses.title | Trim; nonempty; unique version tuple |
| CS-IN-017 | syllabuses.version | Positive, atomically allocate next within series under lock; no MAX+1 without lock |
| CS-IN-018 | syllabus_chapters.chapter_id | Exact curriculum_subject ancestry; no duplicates; explicit coverage rules |
| CS-IN-019 | syllabus_topics.topic_id | Exact ancestry; partial topic selection semantics CS-D03 |
| CS-IN-020 | syllabuses.file_id | Private validated PDF; approved replacement creates new reviewed version |
| CS-IN-021 | syllabuses.status | Guarded draft/review/approved/published/superseded states proposed |
| CS-IN-022 | Proposed revision guard + shared approval evidence | Exact current content hash; stale denied |
| CS-IN-023 | Proposed curriculum_syllabus_reviews.decision / shared workflow | Approve, reject, return only authorized transitions; reason if required |
| CS-IN-024 | Proposed review / protected audit | Required for reject, return, supersede; no unsafe public copy |
| CS-IN-025 | Proposed publication evidence / M02 published projection | School-approved effective audience/context; no invented public scope |
| CS-IN-026 | Query via M20 exam read | M20 service present and authorized; no M13 exam master |
| CS-IN-027 | exam_syllabuses.exam_subject_id | Year/class/subject/medium exact match; editable context via M20 |
| CS-IN-028 | exam_syllabuses.syllabus_id | Exact approved/published compatible version; no latest pointer |
| CS-IN-029 | M20 protected audit/approval evidence | Required replacement/correction; approved state; no silent remap |
| CS-IN-030 | Query only | Applicable lifecycle statuses; authorized drafts only |
| CS-IN-031 | Query only | Valid academic context and scope |
| CS-IN-032 | Query only | Compatible class/subject scope |
| CS-IN-033 | Query only | Current or historical valid context |
| CS-IN-034 | Query only | M04 year; historical read permitted |
| CS-IN-035 | Query only | Allowlisted labels/codes, bounded length |
| CS-IN-036 | Query only | 10/25/50; deterministic stable order |
| CS-IN-037 | Shared report request | PDF/Excel as approved, authorized scope |

## Output source traceability
| Output ID | Source | Calculation |
| --- | --- | --- |
| CS-OUT-001 | curricula | Name/version/medium/status; exact version ID, current vs historical |
| CS-OUT-002 | M12 + hierarchy + dependency review | Actual valid mappings and unresolved reference flags; no invented official required counts |
| CS-OUT-003 | curriculum_subjects + M12 labels | Exact curriculum version/class/subject; medium inherited from curriculum |
| CS-OUT-004 | M17/M20 references | Actual reference counts/status; unavailable marked blocked for unsafe mutation |
| CS-OUT-005 | chapters | Chapter number/title/order; stable order by sort_order, chapter_no, ID |
| CS-OUT-006 | topics | Parent chapter, title/order; stable sort |
| CS-OUT-007 | syllabuses | Year/title/curriculum subject/version/status; exact historical ID |
| CS-OUT-008 | syllabus_chapters/syllabus_topics | Distinguish full chapter vs selected topics by approved CS-D03; no inferred hidden coverage |
| CS-OUT-009 | syllabuses.file_id + private media | Safe name/status; authorized download only; no private URL leak |
| CS-OUT-010 | Syllabus and links committed | Actual revision/fingerprint and status; rollback yields error |
| CS-OUT-011 | Canonical review records and source state | Version/status/review fingerprint/allowed actions, scoped actor |
| CS-OUT-012 | Proposed review evidence/shared audit | Actor/time/decision/reason restricted, exact fingerprint |
| CS-OUT-013 | Exact published syllabus + authorized public projection | Approved chapter/topic coverage, version/date; file only explicitly approved derivative |
| CS-OUT-014 | Source state and audit/outbox | Actual published version, superseded prior reference; no assumed public availability |
| CS-OUT-015 | M20 exam subject + M12 + syllabus | Exact year/class/subject/medium compatibility, editable state |
| CS-OUT-016 | exam_syllabuses / M20 service | Actual linked immutable version, status and safe error |
| CS-OUT-017 | M20 exact historical refs | Pinned version and prior effective link; no live latest pointer |
| CS-OUT-018 | Curriculum version and children | Class/subject/chapter/topic/order and status, exact version |
| CS-OUT-019 | Syllabus selections + template | Year/title/version, structured chapter/topic selection and approved PDF reference separately |
| CS-OUT-020 | Curriculum/syllabus versions + review evidence | Version/status/decision date, restricted reason if authorized |

## Logical ERD (baseline and shared canonical refs; proposed extensions in object register)
```mermaid
erDiagram
school_mediums ||--o{ curricula : medium
curricula ||--o{ curriculum_subjects : mappings
classes ||--o{ curriculum_subjects : class
subjects ||--o{ curriculum_subjects : subject
curriculum_subjects ||--o{ chapters : chapters
chapters ||--o{ topics : topics
academic_years ||--o{ syllabuses : year
curriculum_subjects ||--o{ syllabuses : exact_context
syllabuses ||--o{ syllabus_chapters : selection
chapters ||--o{ syllabus_chapters : full_chapter
syllabuses ||--o{ syllabus_topics : selection
topics ||--o{ syllabus_topics : partial_topics
media_files o|--o{ syllabuses : pdf
exam_subjects ||--o{ exam_syllabuses : exam_link
syllabuses ||--o{ exam_syllabuses : exact_version
```

## Constraint and index candidates
- Reuse unique curriculum series, curriculum-subject, chapter, topic, syllabus version and link tuple indexes.
- Candidate chapters(curriculum_subject_id,sort_order,id), topics(chapter_id,sort_order,id), syllabuses(school_id,academic_year_id,curriculum_subject_id,status,version) for authorized listing/preview.
- Candidate exact-version reverse references on syllabus_chapters.chapter_id, syllabus_topics.topic_id and exam_syllabuses.syllabus_id if not already covered.
- Current publication uniqueness and version-series lock design need STEP00.06; don't implement a partial index until lifecycle/context agreed.

## Transaction / migration sequencing
Draft save: M05 guard → canonical version/operation lock → current revision and valid hierarchy → validate selected chapter/topic ancestry and private file reference → atomic parent and child writes, audit receipt. Review: bind exact normalized hierarchy/selection/PDF ID fingerprint and revision; material edit invalidates review, cannot approve stale content. Publish: current authorization + series/context lock → re-read approved fingerprint/version → update lifecycle/current projection atomically with protected audit and outbox; old content and references retained. New version clone: source immutable read, lock version series, allocate next unique version, copy children to new identities and provenance; no old question/exam mutation. Exam link: M20 authoritative context/lock/service; no write until available; verify exact year/class/subject/medium and approved version, reject locked exam unless separately approved correction. Shared audit and event envelope; exact physical lock/index designs and tests deferred.

All DB proposals reviewed during STEP00.06. Phase01 foundations precede migration; M12 Phase03 academic masters precede Phase04 student/staff and Phase05 admission implementation; M13 Phase03 curriculum; M20 exam FK link staged until exam implementation. No DDL or migrations in Phase00.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 baseline exact FK and constraints (Master lines 1270–1374)
| Table | Explicit FK targets | DB unique/check |
|---|---|---|
| curricula | medium_id→school_mediums.id | U(school_id,name,version,medium_id) |
| curriculum_subjects | curriculum_id→curricula.id; class_id→classes.id; subject_id→subjects.id | U(curriculum_id,class_id,subject_id) |
| chapters | curriculum_subject_id→curriculum_subjects.id | U(curriculum_subject_id,chapter_no) |
| topics | chapter_id→chapters.id | U(chapter_id,title) |
| syllabuses | academic_year_id→academic_years.id; curriculum_subject_id→curriculum_subjects.id; file_id→media_files.id nullable | U(year,curriculum_subject,title,version); published immutable |
| syllabus_chapters | syllabus_id→syllabuses.id; chapter_id→chapters.id | U(syllabus_id,chapter_id); same curriculum chain |
| syllabus_topics | syllabus_id→syllabuses.id; topic_id→topics.id | U(syllabus_id,topic_id); same curriculum chain |
| exam_syllabuses | exam_subject_id→exam_subjects.id; syllabus_id→syllabuses.id | U(exam_subject_id,syllabus_id); subject/year match |
All baseline FK types UUID. CS-DB-001–008 baseline lengths and defaults remain authoritative; positive version and nonnegative sort are proposals. Candidate indexes syllabuses(school_id,academic_year_id,curriculum_subject_id,status), chapters(curriculum_subject_id,sort_order), topics(chapter_id,sort_order); avoid redundant unique indexes. Review/provenance/publication history candidate definitions require shared approval evidence normalization and exact context key at 00.06. Do not impose one-current exam link constraint before M20 design. Cross-row ancestry and review immutability transactional enforcement; no executable schema.
