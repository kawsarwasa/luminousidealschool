# M13-04 — Input Specification | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

R=required, O=optional, C=conditional, A=automatic/server controlled. Conditional fields are required only when their documented applicability is satisfied. A fields never accepted as authoritative client input. Logical types do not authorize migrations.

## Input register
| Input ID | Page(s) | Label | Type | R/O/C/A | Storage or command | Validation | Authority / source | Default |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CS-IN-001 | P01 | Curriculum name | VARCHAR(160) | R | curricula.name | Trim, nonempty; scoped unique tuple | Curriculum editor | — |
| CS-IN-002 | P01 | Curriculum version | VARCHAR(40) | R | curricula.version | Explicit school-defined label; unique within name/medium | Curriculum editor | — |
| CS-IN-003 | P01,P02 | Medium | UUID FK | R | curricula.medium_id | M04 valid enabled for new version; historical refs readable | Curriculum editor | — |
| CS-IN-004 | P01,P07 | Curriculum status | VARCHAR(20) | A | curricula.status | Guarded draft/review/approved/archive lifecycle proposal | Server | draft |
| CS-IN-005 | P02,P03,P04,P06 | Curriculum reference | UUID FK | R | curriculum_subjects.curriculum_id or query | Same school/version; mutable for content write | Curriculum editor | — |
| CS-IN-006 | P02 | Class | UUID FK | R | curriculum_subjects.class_id | M12 valid class and medium applicability | Curriculum editor | — |
| CS-IN-007 | P02 | Subject | UUID FK | R | curriculum_subjects.subject_id | M12 valid subject; context checked; no duplicate master | Curriculum editor | — |
| CS-IN-008 | P03,P05,P06 | Curriculum subject | UUID FK | R | chapters.curriculum_subject_id / syllabuses.curriculum_subject_id | Exact parent version; school and context | Curriculum editor | — |
| CS-IN-009 | P03 | Chapter number | VARCHAR(20) | R | chapters.chapter_no | Unique per curriculum subject; text supports nonnumeric school labels | Curriculum editor | — |
| CS-IN-010 | P03 | Chapter title | VARCHAR(200) | R | chapters.title | Trim; nonempty | Curriculum editor | — |
| CS-IN-011 | P03 | Chapter sort order | INTEGER | R | chapters.sort_order | >=0 proposed; deterministic tie by stable ID; reorder exact set | Curriculum editor | 0 |
| CS-IN-012 | P04 | Chapter | UUID FK | R | topics.chapter_id | Exact valid parent; cannot silently reparent approved topic | Curriculum editor | — |
| CS-IN-013 | P04 | Topic title | VARCHAR(200) | R | topics.title | Trim nonempty; unique normalized title within chapter | Curriculum editor | — |
| CS-IN-014 | P04 | Topic sort order | INTEGER | R | topics.sort_order | >=0 proposed; stable tie handling | Curriculum editor | 0 |
| CS-IN-015 | P05,P06 | Academic year | UUID FK | R | syllabuses.academic_year_id | M04 valid year; exact M12 applicability for selected class/subject/medium | Curriculum editor | — |
| CS-IN-016 | P05 | Syllabus title | VARCHAR(160) | R | syllabuses.title | Trim; nonempty; unique version tuple | Curriculum editor | — |
| CS-IN-017 | P05 | Syllabus version | INTEGER | A | syllabuses.version | Positive, atomically allocate next within series under lock; no MAX+1 without lock | Server | 1 first version |
| CS-IN-018 | P06 | Selected chapter IDs | UUID[] | C | syllabus_chapters.chapter_id | Exact curriculum_subject ancestry; no duplicates; explicit coverage rules | Curriculum editor | — |
| CS-IN-019 | P06 | Selected topic IDs | UUID[] | C | syllabus_topics.topic_id | Exact ancestry; partial topic selection semantics CS-D03 | Curriculum editor | — |
| CS-IN-020 | P06 | Syllabus PDF | UUID media FK | O | syllabuses.file_id | Private validated PDF; approved replacement creates new reviewed version | Curriculum editor | NULL |
| CS-IN-021 | P05,P07 | Syllabus status | VARCHAR(20) | A | syllabuses.status | Guarded draft/review/approved/published/superseded states proposed | Server | draft |
| CS-IN-022 | P01,P02,P03,P04,P05,P06,P07 | Expected revision/fingerprint | BIGINT / text | A | Proposed revision guard + shared approval evidence | Exact current content hash; stale denied | Server | — |
| CS-IN-023 | P07 | Review decision | Enum | R | Proposed curriculum_syllabus_reviews.decision / shared workflow | Approve, reject, return only authorized transitions; reason if required | Reviewer | — |
| CS-IN-024 | P07 | Review reason | VARCHAR(1000) | C | Proposed review / protected audit | Required for reject, return, supersede; no unsafe public copy | Reviewer | — |
| CS-IN-025 | P07 | Publication context | UUID / policy ref | C | Proposed publication evidence / M02 published projection | School-approved effective audience/context; no invented public scope | Publisher | — |
| CS-IN-026 | P08 | Exam | UUID FK | C | Query via M20 exam read | M20 service present and authorized; no M13 exam master | Exam role | — |
| CS-IN-027 | P08 | Exam subject | UUID FK | R | exam_syllabuses.exam_subject_id | Year/class/subject/medium exact match; editable context via M20 | Exam role | — |
| CS-IN-028 | P08 | Syllabus version reference | UUID FK | R | exam_syllabuses.syllabus_id | Exact approved/published compatible version; no latest pointer | Exam role | — |
| CS-IN-029 | P08 | Link reason | VARCHAR(1000) | C | M20 protected audit/approval evidence | Required replacement/correction; approved state; no silent remap | Exam role | — |
| CS-IN-030 | P01,P05,P07,P09 | Status filter | Enum | O | Query only | Applicable lifecycle statuses; authorized drafts only | Office | all authorized |
| CS-IN-031 | P02,P03,P04,P05,P09 | Class filter | UUID FK | O | Query only | Valid academic context and scope | Office | all authorized |
| CS-IN-032 | P02,P03,P04,P05,P09 | Subject filter | UUID FK | O | Query only | Compatible class/subject scope | Office | all authorized |
| CS-IN-033 | P01,P05,P09 | Medium filter | UUID FK | O | Query only | Current or historical valid context | Office | all authorized |
| CS-IN-034 | P05,P09 | Year filter | UUID FK | O | Query only | M04 year; historical read permitted | Office | all authorized |
| CS-IN-035 | P01,P02,P03,P04,P05,P09 | Search | TEXT | O | Query only | Allowlisted labels/codes, bounded length | Office | — |
| CS-IN-036 | P01,P02,P03,P04,P05,P07,P09 | Page size | INTEGER | O | Query only | 10/25/50; deterministic stable order | Office | 25 |
| CS-IN-037 | P09 | Export format | Enum | C | Shared report request | PDF/Excel as approved, authorized scope | Office | — |

## Validation and acceptance
| Field | Required validation/condition | Source authority |
| --- | --- | --- |
| CS-IN-001 | Trim, nonempty; scoped unique tuple | Curriculum editor |
| CS-IN-002 | Explicit school-defined label; unique within name/medium | Curriculum editor |
| CS-IN-003 | M04 valid enabled for new version; historical refs readable | Curriculum editor |
| CS-IN-004 | Guarded draft/review/approved/archive lifecycle proposal | Server |
| CS-IN-005 | Same school/version; mutable for content write | Curriculum editor |
| CS-IN-006 | M12 valid class and medium applicability | Curriculum editor |
| CS-IN-007 | M12 valid subject; context checked; no duplicate master | Curriculum editor |
| CS-IN-008 | Exact parent version; school and context | Curriculum editor |
| CS-IN-009 | Unique per curriculum subject; text supports nonnumeric school labels | Curriculum editor |
| CS-IN-010 | Trim; nonempty | Curriculum editor |
| CS-IN-011 | >=0 proposed; deterministic tie by stable ID; reorder exact set | Curriculum editor |
| CS-IN-012 | Exact valid parent; cannot silently reparent approved topic | Curriculum editor |
| CS-IN-013 | Trim nonempty; unique normalized title within chapter | Curriculum editor |
| CS-IN-014 | >=0 proposed; stable tie handling | Curriculum editor |
| CS-IN-015 | M04 valid year; exact M12 applicability for selected class/subject/medium | Curriculum editor |
| CS-IN-016 | Trim; nonempty; unique version tuple | Curriculum editor |
| CS-IN-017 | Positive, atomically allocate next within series under lock; no MAX+1 without lock | Server |
| CS-IN-018 | Exact curriculum_subject ancestry; no duplicates; explicit coverage rules | Curriculum editor |
| CS-IN-019 | Exact ancestry; partial topic selection semantics CS-D03 | Curriculum editor |
| CS-IN-020 | Private validated PDF; approved replacement creates new reviewed version | Curriculum editor |
| CS-IN-021 | Guarded draft/review/approved/published/superseded states proposed | Server |
| CS-IN-022 | Exact current content hash; stale denied | Server |
| CS-IN-023 | Approve, reject, return only authorized transitions; reason if required | Reviewer |
| CS-IN-024 | Required for reject, return, supersede; no unsafe public copy | Reviewer |
| CS-IN-025 | School-approved effective audience/context; no invented public scope | Publisher |
| CS-IN-026 | M20 service present and authorized; no M13 exam master | Exam role |
| CS-IN-027 | Year/class/subject/medium exact match; editable context via M20 | Exam role |
| CS-IN-028 | Exact approved/published compatible version; no latest pointer | Exam role |
| CS-IN-029 | Required replacement/correction; approved state; no silent remap | Exam role |
| CS-IN-030 | Applicable lifecycle statuses; authorized drafts only | Office |
| CS-IN-031 | Valid academic context and scope | Office |
| CS-IN-032 | Compatible class/subject scope | Office |
| CS-IN-033 | Current or historical valid context | Office |
| CS-IN-034 | M04 year; historical read permitted | Office |
| CS-IN-035 | Allowlisted labels/codes, bounded length | Office |
| CS-IN-036 | 10/25/50; deterministic stable order | Office |
| CS-IN-037 | PDF/Excel as approved, authorized scope | Office |

Server validates complete snapshot and dependency context before writes; exact payload/API schemas, institution-specific configuration limits and modal-specific field grouping remain verification findings.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 exact version inputs
- CS-IN-005/008/012 and selected chapter/topic IDs must resolve one canonical parent chain; reject foreign parent, cross-school, archived new-use or stale revision. No implicit clone based on label.
- CS-IN-017 version allocated under series lock, positive integer, not client authority. CS-IN-022 revision/fingerprint verified against current structured content and exact file ID; cannot accept browser-calculated hash as approval evidence.
- CS-IN-018/019 full chapter vs topic subset per CS-D03; duplicate links normalized only in preview, cross-parent rejected. CS-IN-020 private PDF optional; no publication based solely on upload.
- CS-IN-026–029 exam link uses M20 exact authorized exam subject; absent service unavailable. Never create placeholder exam records.
