# M12-02 — Page Inventory | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Page inventory and complete function/input/output mapping
| Page ID | Title | Proposed route | Actor | Purpose | Functions | Inputs | Outputs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC-P01 | Academic overview | /admin/academics/ | Authorized academic admin | Read year and academic structure readiness | AC-F-001, AC-F-002 | AC-IN-001, AC-IN-042 | AC-OUT-001 |
| AC-P02 | Class master | /admin/academics/classes/ | Authorized academic admin | Create/edit/archive class identity | AC-F-003, AC-F-004, AC-F-005 | AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-002 |
| AC-P03 | Sections, shifts and groups | /admin/academics/dimensions/ | Authorized academic admin | Manage independent academic dimensions | AC-F-006, AC-F-007, AC-F-008, AC-F-009 | AC-IN-006, AC-IN-007, AC-IN-008, AC-IN-009, AC-IN-010, AC-IN-011, AC-IN-012, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-003, AC-OUT-004 |
| AC-P04 | Subject master | /admin/academics/subjects/ | Authorized academic admin | Manage unique subject code and names | AC-F-010, AC-F-011, AC-F-012 | AC-IN-006, AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-005 |
| AC-P05 | Yearly class-section setup | /admin/academics/class-sections/ | Authorized academic admin | Define academic combinations and physical capacity | AC-F-013, AC-F-014, AC-F-015, AC-F-016, AC-F-017 | AC-IN-001, AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 | AC-OUT-006, AC-OUT-007, AC-OUT-008, AC-OUT-009, AC-OUT-010 |
| AC-P06 | Class-subject setup | /admin/academics/class-subjects/ | Authorized academic admin | Define subject combinations and weekly periods | AC-F-018, AC-F-019, AC-F-020, AC-F-021, AC-F-022 | AC-IN-001, AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-046, AC-IN-047 | AC-OUT-011, AC-OUT-012, AC-OUT-013 |
| AC-P07 | Classroom setup | /admin/academics/rooms/ | Authorized academic admin | Manage rooms for routines/exams | AC-F-023, AC-F-024, AC-F-025 | AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-029, AC-IN-030, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-014, AC-OUT-015 |
| AC-P08 | Teacher assignment context | /admin/academics/assignments/ | M05 authorized academic/assignment role | View and invoke M07 canonical assignment service | AC-F-026, AC-F-027, AC-F-028, AC-F-029 | AC-IN-001, AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047 | AC-OUT-016, AC-OUT-017 |
| AC-P09 | Annual mapping | /admin/academics/annual-mapping/ | Authorized academic admin | Preview and create target-year combinations from approved source | AC-F-030, AC-F-031, AC-F-032 | AC-IN-036, AC-IN-037, AC-IN-038, AC-IN-039, AC-IN-040, AC-IN-041 | AC-OUT-018, AC-OUT-019 |
| AC-P10 | Academic reports | /admin/academics/reports/ | Authorized reporting role | Generate authoritative structure/capacity/weekly requirement reports | AC-F-033, AC-F-034, AC-F-035 | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-048, AC-IN-049 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |

Routes are candidate requirements, not existing implemented URLs. Query filter variants reuse existing service/routes where applicable. Menu access follows M05; public routes do not expose office actions.

## Dialog inventory
| Dialog ID | Page | Purpose | Guard and behavior |
| --- | --- | --- | --- |
| AC-DLG-01 | AC-P02 | Class editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-02 | AC-P02 | Archive confirmation | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-03 | AC-P03 | Section | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-04 | AC-P03 | Shift | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-05 | AC-P03 | Group | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-06 | AC-P04 | Subject editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-07 | AC-P05 | Combination editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-08 | AC-P05 | Capacity adjustment | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-09 | AC-P06 | Combination editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-10 | AC-P07 | Room editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-11 | AC-P08 | M07 assignment | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-12 | AC-P08 | End assignment | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-13 | AC-P09 | Apply annual mapping | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-14 | AC-P10 | Export | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 — Candidate action/permission matrix

Names below are logical action families, not approved M05 registry keys or new role grants. Each mutating action needs explicit M05 action-level permission and current scope; UI visibility is not authorization. Public or tracking-only contexts cannot inherit office authority.

| Function | Page | Action | Candidate family | Context | Owner | Guard |
| --- | --- | --- | --- | --- | --- | --- |
| AC-F-001 | AC-P01 | Resolve academic year context | academic.read | M05 | M04 SC-INT-002/003 | Year/context read |
| AC-F-002 | AC-P01 | Show readiness by class | academic.read | M05 | M12 master and combinations | Year/context read |
| AC-F-003 | AC-P02 | Create class identity | class.edit | M05 | classes | Class identity/metadata |
| AC-F-004 | AC-P02 | Edit class descriptive metadata | class.edit | M05 | classes and dependency guard | Class identity/metadata |
| AC-F-005 | AC-P02 | Archive class | class.archive | M05 | Dependency guard | Dependency guard |
| AC-F-006 | AC-P03 | Maintain section master | dimension.manage | M05 | sections | Separate create/edit/archive action per master |
| AC-F-007 | AC-P03 | Maintain shift master | dimension.manage | M05 | shifts | Separate create/edit/archive action per master |
| AC-F-008 | AC-P03 | Maintain academic group master | dimension.manage | M05 | academic_groups | Separate create/edit/archive action per master |
| AC-F-009 | AC-P03 | Preview dimension usage | dependency.read | M05 | class_sections/class_subjects, M04/M06/M10/M14/M20 | Usage only |
| AC-F-010 | AC-P04 | Create subject master | subject.edit | M05 | subjects | Subject identity/metadata |
| AC-F-011 | AC-P04 | Edit subject metadata | subject.edit | M05 | subjects | Subject identity/metadata |
| AC-F-012 | AC-P04 | Archive subject | subject.archive | M05 | Dependency guard | Dependency guard |
| AC-F-013 | AC-P05 | Create yearly class-section combination | section.manage | M05 | class_sections | Exact year and tuple |
| AC-F-014 | AC-P05 | Update unreferenced combination | section.manage | M05 | class_sections | Exact year and tuple |
| AC-F-015 | AC-P05 | Set physical capacity | capacity.change | M05 | class_sections.capacity | Lock C/O/R |
| AC-F-016 | AC-P05 | Archive class-section | section.archive | M05 | M06/M10/M07/M14/M20 dependency read | Dependency guard |
| AC-F-017 | AC-P05 | Show capacity measures | capacity.read | M05 | M12/M06/M10 | Distinct metrics |
| AC-F-018 | AC-P06 | Create class-subject combination | class_subject.manage | M05 | class_subjects | Exact applicability; type and period actions |
| AC-F-019 | AC-P06 | Set compulsory/optional type | class_subject.manage | M05 | class_subjects.subject_type | Exact applicability; type and period actions |
| AC-F-020 | AC-P06 | Set weekly period requirement | class_subject.manage | M05 | class_subjects.weekly_periods | Exact applicability; type and period actions |
| AC-F-021 | AC-P06 | Validate optional subject selection context | optional.validate | M05 | M06 ST-INT-007 / M12 | No enrollment write |
| AC-F-022 | AC-P06 | Archive or revise subject combination | class_subject.archive | M05 | class_subjects + dependency guard | Version/history guard |
| AC-F-023 | AC-P07 | Create classroom | room.manage | M05 | classrooms | Current dependencies |
| AC-F-024 | AC-P07 | Edit room details/capacity | room.manage | M05 | classrooms + M14/M20/M24 dependencies | Current dependencies |
| AC-F-025 | AC-P07 | Archive classroom | room.archive | M05 | M14/M20/M24 | Dependency guard |
| AC-F-026 | AC-P08 | List compatible teacher assignments | assignment.read | M05 | M07 canonical read | M07 scope |
| AC-F-027 | AC-P08 | Create subject teacher assignment | assignment.delegate | M05 | M07 service B-04 | M07 owns mutation; end vs create distinct actions |
| AC-F-028 | AC-P08 | Set class teacher | assignment.delegate | M05 | M07 service B-04 | M07 owns mutation; end vs create distinct actions |
| AC-F-029 | AC-P08 | End or correct teacher assignment | assignment.delegate | M05 | M07 service | M07 owns mutation; end vs create distinct actions |
| AC-F-030 | AC-P09 | Preview annual mapping | annual.preview | M05 | Source and target year via M04 | Source and target scope; no writes |
| AC-F-031 | AC-P09 | Apply annual mapping | annual.apply | M05 | M12 write service | Target permission and fresh revision |
| AC-F-032 | AC-P09 | Report mapping conflicts | report.read | M05 | M12 preview receipt | Authorized source |
| AC-F-033 | AC-P10 | Academic structure report | report.read | M05 | Canonical M12 tables | Authorized source |
| AC-F-034 | AC-P10 | Capacity and weekly requirements report | report.read | M05 | M12/M06/M10 | Authorized source |
| AC-F-035 | AC-P10 | Export authorized academic report | report.export | M05 | M04/M05 shared report | Independent export permission |
