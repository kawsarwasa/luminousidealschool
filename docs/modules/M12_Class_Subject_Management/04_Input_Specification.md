# M12-04 — Input Specification | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

R=required, O=optional, C=conditional, A=automatic/server controlled. Conditional fields are required only when their documented applicability is satisfied. A fields never accepted as authoritative client input. Logical types do not authorize migrations.

## Input register
| Input ID | Page(s) | Label | Type | R/O/C/A | Storage or command | Validation | Authority / source | Default |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AC-IN-001 | P01,P05,P06,P08,P10 | Academic year | UUID FK | R | class_sections.academic_year_id / class_subjects.academic_year_id or query | M04 year valid; explicit on write; historical read allowed | Academic admin | M04 default for query only |
| AC-IN-002 | P02 | Class Bengali name | VARCHAR(80) | R | classes.name_bn | Trim, nonempty, length limit | Academic admin | — |
| AC-IN-003 | P02 | Class English name | VARCHAR(80) | O | classes.name_en | Master DB nullable; SRS ambiguity AC-D01 proposed | Academic admin | NULL |
| AC-IN-004 | P02 | Class code | VARCHAR(20) | O | classes.class_code | Normalized nonblank unique when supplied; no fake code | Academic admin | NULL |
| AC-IN-005 | P02 | Level order | SMALLINT | R | classes.level_order | Unique school-wide; approved school order, no inferred grade labels | Academic admin | — |
| AC-IN-006 | P02,P03,P04,P07 | Active flag | BOOLEAN | A | classes/sections/shifts/academic_groups/subjects/classrooms.is_active | Lifecycle through guarded archive/reactivate; no direct unsafe toggle | Server | true |
| AC-IN-007 | P03 | Section name | VARCHAR(40) | R | sections.name | Trim; school scoped unique normalized name | Academic admin | — |
| AC-IN-008 | P03 | Shift name | VARCHAR(80) | R | shifts.name | Trim; school scoped unique | Academic admin | — |
| AC-IN-009 | P03 | Shift start | TIME | R | shifts.start_time | Valid local time, same-day convention | Academic admin | — |
| AC-IN-010 | P03 | Shift end | TIME | R | shifts.end_time | Strictly greater than start | Academic admin | — |
| AC-IN-011 | P03 | Group name | VARCHAR(80) | R | academic_groups.name | Trim; unique within school | Academic admin | — |
| AC-IN-012 | P03 | Group code | VARCHAR(20) | O | academic_groups.code | Trim, optional; no uniqueness beyond approved policy | Academic admin | NULL |
| AC-IN-013 | P04 | Subject code | VARCHAR(30) | R | subjects.subject_code | Trim, unique school scoped; referenced code change reviewed | Academic admin | — |
| AC-IN-014 | P04 | Subject Bengali name | VARCHAR(160) | R | subjects.name_bn | Trim; nonempty | Academic admin | — |
| AC-IN-015 | P04 | Subject English name | VARCHAR(160) | O | subjects.name_en | Optional per DB; validate length | Academic admin | NULL |
| AC-IN-016 | P04 | Subject short name | VARCHAR(40) | O | subjects.short_name | Optional display label | Academic admin | NULL |
| AC-IN-017 | P05,P06 | Class reference | UUID FK | R | class_sections.class_id / class_subjects.class_id | M12 active on new record; school scoped | Academic admin | — |
| AC-IN-018 | P05 | Section reference | UUID FK | C | class_sections.section_id | NULL only for approved sectionless applicability; NULL not arbitrary wildcard | Academic admin | NULL |
| AC-IN-019 | P05 | Shift reference | UUID FK | C | class_sections.shift_id | NULL only for approved shiftless applicability | Academic admin | NULL |
| AC-IN-020 | P05,P06 | Medium reference | UUID FK | R | class_sections.medium_id / class_subjects.medium_id | M04 enabled and valid applicability | Academic admin | — |
| AC-IN-021 | P05,P06 | Group reference | UUID FK | C | class_sections.group_id / class_subjects.group_id | Applicable group or explicit NULL, policy AC-D03 | Academic admin | NULL |
| AC-IN-022 | P05 | Physical capacity | INTEGER | R | class_sections.capacity | >=0; current occupancy + live holds guarded under locks | Academic admin | — |
| AC-IN-023 | P05 | Combination status | VARCHAR(20) | A | class_sections.status | Guarded active/archive transition, not arbitrary client flag | Server | active |
| AC-IN-024 | P06 | Subject reference | UUID FK | R | class_subjects.subject_id | Active subject for new combinations; same school | Academic admin | — |
| AC-IN-025 | P06 | Subject type | VARCHAR(20) | R | class_subjects.subject_type | Approved compulsory/optional policy; no inferred national rules | Academic admin | — |
| AC-IN-026 | P06 | Weekly periods | SMALLINT | C | class_subjects.weekly_periods | >=0 if supplied; NULL unknown; no default | Academic admin | NULL |
| AC-IN-027 | P07 | Room code | VARCHAR(40) | R | classrooms.room_code | Unique within school | Academic admin | — |
| AC-IN-028 | P07 | Room name | VARCHAR(100) | R | classrooms.room_name | Trim; nonempty | Academic admin | — |
| AC-IN-029 | P07 | Room capacity | INTEGER | R | classrooms.capacity | >=0, published dependency review before reduction | Academic admin | — |
| AC-IN-030 | P07 | Room type | VARCHAR(30) | O | classrooms.room_type | Approved list if configured, else optional text | Academic admin | NULL |
| AC-IN-031 | P08 | Teacher | UUID FK | R | teacher_assignments.teacher_id / class_teacher_assignments.teacher_id via M07 | M07 current eligible teacher; no separate write in M12 | Assignment role | — |
| AC-IN-032 | P08 | Class section | UUID FK | R | teacher_assignments.class_section_id / class_teacher_assignments.class_section_id via M07 | Valid exact context and role scope | Assignment role | — |
| AC-IN-033 | P08 | Class subject | UUID FK | C | teacher_assignments.class_subject_id via M07 | Matches actual class section/medium/group; not class teacher field | Assignment role | — |
| AC-IN-034 | P08 | Effective from | DATE | R | M07 assignment service effective_from | M07 approved date bounds and non-overlap | Assignment role | — |
| AC-IN-035 | P08 | Effective to | DATE | O | M07 assignment service effective_to | Half-open interval; greater than from when set | Assignment role | NULL |
| AC-IN-036 | P09 | Source year | UUID FK | R | Annual mapping command only | Valid source year; readable historical context | Academic admin | — |
| AC-IN-037 | P09 | Target year | UUID FK | R | Annual mapping command only | M04 valid writable year; different from source | Academic admin | — |
| AC-IN-038 | P09 | Selected source combinations | UUID[] | R | Annual mapping preview command | Server scoped source IDs; no arbitrary foreign refs | Academic admin | — |
| AC-IN-039 | P09 | Preview reference/fingerprint | UUID / text | A | Shared operation receipt / proposed preview evidence | Bind exact source/target/revisions and normalized mapping | Server | — |
| AC-IN-040 | P02,P03,P04,P05,P06,P07,P08,P09 | Change reason | VARCHAR(1000) | C | Shared protected audit/approval evidence | Required for archive, correction, capacity reduction, apply | Academic admin | — |
| AC-IN-041 | P02,P03,P04,P05,P06,P07,P08,P09 | Expected revision | BIGINT or approved fingerprint | A | Canonical concurrency guard (STEP00.06) | Reject stale writes; current locked snapshot | Server | — |
| AC-IN-042 | P01,P05,P06,P08,P10 | Class filter | UUID FK | O | Query only | School/year scope | Office | all authorized |
| AC-IN-043 | P05,P06,P08,P10 | Medium filter | UUID FK | O | Query only | Valid applicable medium; historical disabled readable | Office | all authorized |
| AC-IN-044 | P05,P06,P08,P10 | Group filter | UUID / explicit none | O | Query only | All vs NULL distinguished | Office | all authorized |
| AC-IN-045 | P05,P08,P10 | Shift filter | UUID / explicit none | O | Query only | All vs NULL distinguished | Office | all authorized |
| AC-IN-046 | P02,P03,P04,P05,P06,P07,P08,P10 | Search | TEXT | O | Query only | Allowlisted names/codes; bounded length | Office | — |
| AC-IN-047 | P02,P03,P04,P05,P06,P07,P08,P10 | Page size | INTEGER | O | Query only | 10/25/50; stable order | Office | 25 |
| AC-IN-048 | P10 | Report format | Enum | C | Shared export request | PDF/Excel, authorized generation/download | Office | — |
| AC-IN-049 | P05,P10 | Reference date | DATE | C | Query only | As-of occupancy/assignment context; school timezone | Office | explicit current date for live view |

## Validation and acceptance
| Field | Required validation/condition | Source authority |
| --- | --- | --- |
| AC-IN-001 | M04 year valid; explicit on write; historical read allowed | Academic admin |
| AC-IN-002 | Trim, nonempty, length limit | Academic admin |
| AC-IN-003 | Master DB nullable; SRS ambiguity AC-D01 proposed | Academic admin |
| AC-IN-004 | Normalized nonblank unique when supplied; no fake code | Academic admin |
| AC-IN-005 | Unique school-wide; approved school order, no inferred grade labels | Academic admin |
| AC-IN-006 | Lifecycle through guarded archive/reactivate; no direct unsafe toggle | Server |
| AC-IN-007 | Trim; school scoped unique normalized name | Academic admin |
| AC-IN-008 | Trim; school scoped unique | Academic admin |
| AC-IN-009 | Valid local time, same-day convention | Academic admin |
| AC-IN-010 | Strictly greater than start | Academic admin |
| AC-IN-011 | Trim; unique within school | Academic admin |
| AC-IN-012 | Trim, optional; no uniqueness beyond approved policy | Academic admin |
| AC-IN-013 | Trim, unique school scoped; referenced code change reviewed | Academic admin |
| AC-IN-014 | Trim; nonempty | Academic admin |
| AC-IN-015 | Optional per DB; validate length | Academic admin |
| AC-IN-016 | Optional display label | Academic admin |
| AC-IN-017 | M12 active on new record; school scoped | Academic admin |
| AC-IN-018 | NULL only for approved sectionless applicability; NULL not arbitrary wildcard | Academic admin |
| AC-IN-019 | NULL only for approved shiftless applicability | Academic admin |
| AC-IN-020 | M04 enabled and valid applicability | Academic admin |
| AC-IN-021 | Applicable group or explicit NULL, policy AC-D03 | Academic admin |
| AC-IN-022 | >=0; current occupancy + live holds guarded under locks | Academic admin |
| AC-IN-023 | Guarded active/archive transition, not arbitrary client flag | Server |
| AC-IN-024 | Active subject for new combinations; same school | Academic admin |
| AC-IN-025 | Approved compulsory/optional policy; no inferred national rules | Academic admin |
| AC-IN-026 | >=0 if supplied; NULL unknown; no default | Academic admin |
| AC-IN-027 | Unique within school | Academic admin |
| AC-IN-028 | Trim; nonempty | Academic admin |
| AC-IN-029 | >=0, published dependency review before reduction | Academic admin |
| AC-IN-030 | Approved list if configured, else optional text | Academic admin |
| AC-IN-031 | M07 current eligible teacher; no separate write in M12 | Assignment role |
| AC-IN-032 | Valid exact context and role scope | Assignment role |
| AC-IN-033 | Matches actual class section/medium/group; not class teacher field | Assignment role |
| AC-IN-034 | M07 approved date bounds and non-overlap | Assignment role |
| AC-IN-035 | Half-open interval; greater than from when set | Assignment role |
| AC-IN-036 | Valid source year; readable historical context | Academic admin |
| AC-IN-037 | M04 valid writable year; different from source | Academic admin |
| AC-IN-038 | Server scoped source IDs; no arbitrary foreign refs | Academic admin |
| AC-IN-039 | Bind exact source/target/revisions and normalized mapping | Server |
| AC-IN-040 | Required for archive, correction, capacity reduction, apply | Academic admin |
| AC-IN-041 | Reject stale writes; current locked snapshot | Server |
| AC-IN-042 | School/year scope | Office |
| AC-IN-043 | Valid applicable medium; historical disabled readable | Office |
| AC-IN-044 | All vs NULL distinguished | Office |
| AC-IN-045 | All vs NULL distinguished | Office |
| AC-IN-046 | Allowlisted names/codes; bounded length | Office |
| AC-IN-047 | 10/25/50; stable order | Office |
| AC-IN-048 | PDF/Excel, authorized generation/download | Office |
| AC-IN-049 | As-of occupancy/assignment context; school timezone | Office |

Server validates complete snapshot and dependency context before writes; exact payload/API schemas, institution-specific configuration limits and modal-specific field grouping remain verification findings.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 applicability examples and write guards
- AC-IN-018/019 (section/shift) and AC-IN-021 (group) may be NULL only under explicitly authorized applicability. Example: a class without a section policy may use NULL section; a section-required class may not. No wildcard semantics.
- AC-IN-022 capacity integer >=0 is not a permission to reduce below occupancy and live holds. Use B-11/B-14 under locks. AC-IN-023 lifecycle status is a command, not arbitrary client field assignment.
- Weekly periods nullable value is unknown, 0 explicit zero; reject negative; no fabricated weekly default. Use approved subject type vocabulary and exact class/medium/group. Assignment and annual preview inputs are not direct table writes; delegated M07 or fingerprint-bound apply only.
