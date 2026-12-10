# M12-08 — Database Mapping | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Database register
| DB ID | Table or logical object | Status / owner | Columns (R required/O nullable/C conditional) | Constraints / enforcement | Source / decision |
| --- | --- | --- | --- | --- | --- |
| AC-DB-001 | classes | M12 baseline | name_bn VARCHAR80 R; name_en VARCHAR80 O; class_code VARCHAR20 O; level_order SMALLINT R; is_active BOOL R default true | U(school_id,level_order); code unique when supplied; historical refs protected | Master / AC-D01 |
| AC-DB-002 | shifts | M12 baseline | name VARCHAR80 R; start_time TIME R; end_time TIME R; is_active BOOL R default true | U(school_id,name); end>start | Master / AC-D02 |
| AC-DB-003 | sections | M12 baseline | name VARCHAR40 R; is_active BOOL R default true | U(school_id,name) | Master / AC-D02 |
| AC-DB-004 | academic_groups | M12 baseline | name VARCHAR80 R; code VARCHAR20 O; is_active BOOL R default true | U(school_id,name); optional code uniqueness not presumed | Master / AC-D02 |
| AC-DB-005 | subjects | M12 baseline | subject_code VARCHAR30 R; name_bn VARCHAR160 R; name_en VARCHAR160 O; short_name VARCHAR40 O; is_active BOOL R default true | U(school_id,subject_code) | Master / AC-D01 |
| AC-DB-006 | class_sections | M12 baseline | academic_year_id UUID FK R; class_id UUID FK R; section_id UUID FK O; shift_id UUID FK O; medium_id UUID FK R; group_id UUID FK O; capacity INTEGER R; status VARCHAR20 R default active | U(year,class,section,shift,medium,group) NULLS NOT DISTINCT; capacity>=0; same school; applicable NULLs only | Master / AC-D03,D04 |
| AC-DB-007 | class_subjects | M12 baseline | academic_year_id UUID FK R; class_id UUID FK R; medium_id UUID FK R; group_id UUID FK O; subject_id UUID FK R; subject_type VARCHAR20 R; weekly_periods SMALLINT O | U(year,class,medium,group,subject) NULLS NOT DISTINCT; weekly_periods>=0 when set | Master / AC-D05 |
| AC-DB-008 | classrooms | M12 baseline | room_code VARCHAR40 R; room_name VARCHAR100 R; capacity INTEGER R; room_type VARCHAR30 O; is_active BOOL R default true | U(school_id,room_code); capacity>=0; guard published refs | Master / AC-D06 |
| AC-DB-009 | teacher_assignments | M07 accepted R3 shared, read/delegate | Use exact M07 R3 assignment columns and service; actual teacher/class_section/class_subject and effective range | B-04 nonoverlapping same teacher/pair; co-teachers allowed; no direct M12 write | M07 R3 08, B-04 |
| AC-DB-010 | class_teacher_assignments | M07 accepted R3 shared, read/delegate | Use exact M07 R3 class-teacher service and effective range | One effective teacher per section; no implied subject grant | B-04 |
| AC-DB-011 | class_subjects.status / revision guard | Proposed additive definition change, not approved | status VARCHAR20 R default active; revision guard design candidate (BIGINT default1 if shared standard selected) | Archive new-use without deleting historical subject combinations; exact migration/backfill STEP00.06 | AC-D04/D05 |
| AC-DB-012 | academic applicability policy | Proposed logical policy, not physical table approved | Institution-approved year/class/medium section, shift and group applicability; reference existing M04 or approved M12 config; exact object unresolved | Explicit NULL semantics, no generic group inheritance until approved | AC-D03 |
| AC-DB-013 | Annual mapping preview / receipt | Existing shared receipt, proposed evidence only if needed | Operation UUID, source/target year refs, selected source IDs, normalized target tuple fingerprint, result refs | Preview no durable target changes; apply idempotent and atomic | AC-D07 / B-16 |
| AC-DB-014 | academic_years / school_mediums / students / student_enrollments / admission_* | Read existing owners | M04 year/medium, M06 effective occupancy, M10 quota/holds; no new copy | Canonical sources, school scope, sorted section/quota locks | B-11/B-14, ST-INT-005 |

Common PK/FK/audit columns use approved Master/M06 conventions; no new tenant model. All FKs target authoritative IDs, enforce same-school scope and PROTECT/RESTRICT on referenced history. No destructive migration. R3 shared object fields remain authoritative; baseline shorthand above does not override its extensions. Candidate objects and columns are not approved and must be reconciled with existing shared workflow before SQL/Django migration.

## Input storage traceability
| Input ID | Storage/command | Validation |
| --- | --- | --- |
| AC-IN-001 | class_sections.academic_year_id / class_subjects.academic_year_id or query | M04 year valid; explicit on write; historical read allowed |
| AC-IN-002 | classes.name_bn | Trim, nonempty, length limit |
| AC-IN-003 | classes.name_en | Master DB nullable; SRS ambiguity AC-D01 proposed |
| AC-IN-004 | classes.class_code | Normalized nonblank unique when supplied; no fake code |
| AC-IN-005 | classes.level_order | Unique school-wide; approved school order, no inferred grade labels |
| AC-IN-006 | classes/sections/shifts/academic_groups/subjects/classrooms.is_active | Lifecycle through guarded archive/reactivate; no direct unsafe toggle |
| AC-IN-007 | sections.name | Trim; school scoped unique normalized name |
| AC-IN-008 | shifts.name | Trim; school scoped unique |
| AC-IN-009 | shifts.start_time | Valid local time, same-day convention |
| AC-IN-010 | shifts.end_time | Strictly greater than start |
| AC-IN-011 | academic_groups.name | Trim; unique within school |
| AC-IN-012 | academic_groups.code | Trim, optional; no uniqueness beyond approved policy |
| AC-IN-013 | subjects.subject_code | Trim, unique school scoped; referenced code change reviewed |
| AC-IN-014 | subjects.name_bn | Trim; nonempty |
| AC-IN-015 | subjects.name_en | Optional per DB; validate length |
| AC-IN-016 | subjects.short_name | Optional display label |
| AC-IN-017 | class_sections.class_id / class_subjects.class_id | M12 active on new record; school scoped |
| AC-IN-018 | class_sections.section_id | NULL only for approved sectionless applicability; NULL not arbitrary wildcard |
| AC-IN-019 | class_sections.shift_id | NULL only for approved shiftless applicability |
| AC-IN-020 | class_sections.medium_id / class_subjects.medium_id | M04 enabled and valid applicability |
| AC-IN-021 | class_sections.group_id / class_subjects.group_id | Applicable group or explicit NULL, policy AC-D03 |
| AC-IN-022 | class_sections.capacity | >=0; current occupancy + live holds guarded under locks |
| AC-IN-023 | class_sections.status | Guarded active/archive transition, not arbitrary client flag |
| AC-IN-024 | class_subjects.subject_id | Active subject for new combinations; same school |
| AC-IN-025 | class_subjects.subject_type | Approved compulsory/optional policy; no inferred national rules |
| AC-IN-026 | class_subjects.weekly_periods | >=0 if supplied; NULL unknown; no default |
| AC-IN-027 | classrooms.room_code | Unique within school |
| AC-IN-028 | classrooms.room_name | Trim; nonempty |
| AC-IN-029 | classrooms.capacity | >=0, published dependency review before reduction |
| AC-IN-030 | classrooms.room_type | Approved list if configured, else optional text |
| AC-IN-031 | teacher_assignments.teacher_id / class_teacher_assignments.teacher_id via M07 | M07 current eligible teacher; no separate write in M12 |
| AC-IN-032 | teacher_assignments.class_section_id / class_teacher_assignments.class_section_id via M07 | Valid exact context and role scope |
| AC-IN-033 | teacher_assignments.class_subject_id via M07 | Matches actual class section/medium/group; not class teacher field |
| AC-IN-034 | M07 assignment service effective_from | M07 approved date bounds and non-overlap |
| AC-IN-035 | M07 assignment service effective_to | Half-open interval; greater than from when set |
| AC-IN-036 | Annual mapping command only | Valid source year; readable historical context |
| AC-IN-037 | Annual mapping command only | M04 valid writable year; different from source |
| AC-IN-038 | Annual mapping preview command | Server scoped source IDs; no arbitrary foreign refs |
| AC-IN-039 | Shared operation receipt / proposed preview evidence | Bind exact source/target/revisions and normalized mapping |
| AC-IN-040 | Shared protected audit/approval evidence | Required for archive, correction, capacity reduction, apply |
| AC-IN-041 | Canonical concurrency guard (STEP00.06) | Reject stale writes; current locked snapshot |
| AC-IN-042 | Query only | School/year scope |
| AC-IN-043 | Query only | Valid applicable medium; historical disabled readable |
| AC-IN-044 | Query only | All vs NULL distinguished |
| AC-IN-045 | Query only | All vs NULL distinguished |
| AC-IN-046 | Query only | Allowlisted names/codes; bounded length |
| AC-IN-047 | Query only | 10/25/50; stable order |
| AC-IN-048 | Shared export request | PDF/Excel, authorized generation/download |
| AC-IN-049 | Query only | As-of occupancy/assignment context; school timezone |

## Output source traceability
| Output ID | Source | Calculation |
| --- | --- | --- |
| AC-OUT-001 | M04 + classes/class_sections/class_subjects | Counts of valid configured combinations by year, missing dependencies marked unknown |
| AC-OUT-002 | classes | Code, names, level_order, active state; stable level/id order |
| AC-OUT-003 | sections/shifts/academic_groups | Name, code where applicable, active, start/end for shift |
| AC-OUT-004 | Class/subject combinations and dependent services | Actual active and historical references, blocked/unavailable reasons |
| AC-OUT-005 | subjects | Code/name/short name/active; authorized scope |
| AC-OUT-006 | class_sections + master labels | Year/class/section/shift/medium/group/capacity/status; NULL as not applicable, not wildcard |
| AC-OUT-007 | class_sections.capacity + M06 occupancy | max(0,C−O); if missing C or O show N/A; DASH-KPI-018 preserved |
| AC-OUT-008 | M10 live holds + physical source | max(0,C−O−R); all live holds across sessions for same section/date |
| AC-OUT-009 | M10 quota/confirmed/holds | max(0,S−A−Rs); effective min of aware and quota only when session selected |
| AC-OUT-010 | Locked dependency read | Current C/O/R, proposed C, blocking records and conflict reason |
| AC-OUT-011 | class_subjects + class/subject labels | Year/class/medium/group, subject code, type, weekly periods; NULL unknown |
| AC-OUT-012 | Compatible class_subjects | Exact context applicable IDs; no silent fallback where ambiguous |
| AC-OUT-013 | class_subjects.weekly_periods | Sum only resolved applicable combinations; any missing values flagged, not complete total |
| AC-OUT-014 | classrooms | Code/name/capacity/type/active; sort code/id |
| AC-OUT-015 | M14/M20/M24 current published refs | Conflicts and safe unavailable result; no automatic schedule mutation |
| AC-OUT-016 | M07 canonical assignments + M12 labels | Exact pair, effective dates, current eligible status, class teacher separately |
| AC-OUT-017 | M07/M05 | Applied/rejected/stale/denied, actual new revision; no duplicate write |
| AC-OUT-018 | Source/target canonical read | Rows proposed, existing conflict, invalid refs, dependency unknown; fingerprint |
| AC-OUT-019 | Shared receipt and target records | Actual created/skipped/rejected counts; repeat same request returns same actual result |
| AC-OUT-020 | class_sections/class_subjects | Year/class/medium/group/shift filter and historical labels, distinct records |
| AC-OUT-021 | class_subjects | Applicable subject type, explicit periods/unknown, correct grouping |
| AC-OUT-022 | M12 + M06 + M10 | Capacity and separate vacancy/hold/quota measures with as-of context |
| AC-OUT-023 | M12 rooms, M07 assignments | Separate room capacity and current class assignment; no unsupported inference of room allocation |

## Logical ERD (baseline and shared canonical refs; proposed extensions in object register)
```mermaid
erDiagram
academic_years ||--o{ class_sections : year
classes ||--o{ class_sections : class
sections o|--o{ class_sections : optional_section
shifts o|--o{ class_sections : optional_shift
school_mediums ||--o{ class_sections : medium
academic_groups o|--o{ class_sections : optional_group
academic_years ||--o{ class_subjects : year
classes ||--o{ class_subjects : class
subjects ||--o{ class_subjects : subject
school_mediums ||--o{ class_subjects : medium
academic_groups o|--o{ class_subjects : group
class_sections ||--o{ teacher_assignments : assignment
class_subjects ||--o{ teacher_assignments : exact_pair
class_sections ||--o{ class_teacher_assignments : class_teacher
class_sections ||--o{ student_enrollments : occupancy
class_sections ||--o{ admission_class_capacity : quota
```

## Constraint and index candidates
- Reuse unique indexes for class level/code, dimension name, subject code, room code and NULL-safe combination tuples; verify actual database supported version before migration.
- Candidate class_sections(school_id,academic_year_id,class_id,medium_id,status) and class_subjects(school_id,academic_year_id,class_id,medium_id,group_id); inspect query plans and existing unique prefixes first.
- M06 occupancy index and M10 live hold/quota indexes remain their owners' responsibility; no extra derived count master.
- M07 assignment overlap/exclusion and effective range index reused; no new M12 assignment constraints competing with accepted R3.

## Transaction / migration sequencing
Mutation: M05 trusted authorization guard where applicable → canonical academic operation/revision → lock affected sections in sorted order → quota rows only if required, sorted → dependent/child rows. Capacity reduction reads effective M06 occupancy and all M10 live holds under shared section lock, not outside the transaction. Never obtain application/identity locks after section; if a change needs to alter a hold/application, use M10 coordinated workflow starting with application. Validate references and uniqueness, write source record + audit + outbox atomically; no automatic cascading changes. Annual mapping: preview read-only with exact source/target IDs and fingerprints; apply under target scope/tuple locks, revalidate all selected rows, preserve pre-existing rows, write actual outcome receipt once; conflicts require a fresh preview. M07 assignments always delegate service; do not acquire locks in an incompatible nested order. Exact lock graph/deadlock/retry tests Phase01/03/04/05.

All DB proposals reviewed during STEP00.06. Phase01 foundations precede migration; M12 Phase03 academic masters precede Phase04 student/staff and Phase05 admission implementation; M13 Phase03 curriculum; M20 exam FK link staged until exam implementation. No DDL or migrations in Phase00.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 baseline exact FK and constraint normalization (Master lines 1165–1268)
| Table | Explicit FK targets (UUID) | DB unique/check |
|---|---|---|
| classes | — | U(school_id,level_order); optional class_code unique when supplied |
| shifts | — | U(school_id,name); end_time>start_time |
| sections | — | U(school_id,name) |
| academic_groups | — | U(school_id,name); code nullable |
| subjects | — | U(school_id,subject_code) |
| class_sections | academic_year_id→academic_years.id; class_id→classes.id; section_id→sections.id nullable; shift_id→shifts.id nullable; medium_id→school_mediums.id; group_id→academic_groups.id nullable | null-safe U(year,class,section,shift,medium,group); capacity>=0 |
| class_subjects | academic_year_id→academic_years.id; class_id→classes.id; medium_id→school_mediums.id; group_id→academic_groups.id nullable; subject_id→subjects.id | null-safe U(year,class,medium,group,subject); weekly_periods>=0 when non-null |
| classrooms | — | U(school_id,room_code); capacity>=0 |
Existing exact length/type/defaults in AC-DB-001–008 match master baseline. Apply same-school FK checks and protected historical deletion. Candidate indexes on class_sections(school_id,academic_year_id,class_id,medium_id,status), class_subjects(school_id,academic_year_id,class_id,medium_id,group_id), and applicable FK columns; do not duplicate unique indexes. Subject status/revision and applicability policy remain candidate extensions, no physical migration until 00.06. M07 assignment table definitions authoritative.
