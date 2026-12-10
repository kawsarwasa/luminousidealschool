# M12-10 — Final Specification V1.0 | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Final review status and counts
| Register | Count |
| --- | --- |
| functions | 35 |
| pages | 10 |
| sections | 42 |
| dialogs | 14 |
| inputs | 49 |
| outputs | 23 |
| rules | 38 |
| contracts | 12 |
| db_objects | 14 |
| event_rows | 4 |
| decisions | 7 |
| planned_tests | 73 |

## Scope / ownership
Canonical year-scoped academic master: class, section, shift, group, subject, class-section, class-subject, room, capacity, weekly periods and M07 teacher assignment service. No new student roster, timetable solver, marks or admission quota owner.

M12 is the canonical class/subject/room/physical capacity provider for M06/M07/M10/M11/M13 and later routines/exams/promotion. M04 owns year/medium/period configuration, M07 owns assignment writes, M06 occupancy/enrollment, M10 quotas/holds. Resolve academic dimension policy before M11/M13 finalize. Future services may be missing in Phase00: record carry-forward dependencies and fail closed for unsafe operations in implementation.

## Normative component documents
| Step | File |
| --- | --- |
| 1 | [01_Function_List.md](01_Function_List.md) |
| 2 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| 3 | [03_Page_Structure.md](03_Page_Structure.md) |
| 4 | [04_Input_Specification.md](04_Input_Specification.md) |
| 5 | [05_Output_Specification.md](05_Output_Specification.md) |
| 6 | [06_Business_Rules.md](06_Business_Rules.md) |
| 7 | [07_Module_Integration.md](07_Module_Integration.md) |
| 8 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| 9 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Function-to-page and field/output map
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

## Lifecycle and transaction
Independent master active/inactive flag (guarded transitions), yearly class-section status active/archive candidate, class-subject archive status proposal. No hard delete of referenced records. Read historical inactive record by existing stable ID; new combination validation requires applicable active source. Annual mapping preview → validated → applied or conflict; preview is not a database update. M07 assignment lifecycle remains authoritative; no duplicate status master. Exact archive/current versus future-effective policy remains AC-D02/04.

Mutation: M05 trusted authorization guard where applicable → canonical academic operation/revision → lock affected sections in sorted order → quota rows only if required, sorted → dependent/child rows. Capacity reduction reads effective M06 occupancy and all M10 live holds under shared section lock, not outside the transaction. Never obtain application/identity locks after section; if a change needs to alter a hold/application, use M10 coordinated workflow starting with application. Validate references and uniqueness, write source record + audit + outbox atomically; no automatic cascading changes. Annual mapping: preview read-only with exact source/target IDs and fingerprints; apply under target scope/tuple locks, revalidate all selected rows, preserve pre-existing rows, write actual outcome receipt once; conflicts require a fresh preview. M07 assignments always delegate service; do not acquire locks in an incompatible nested order. Exact lock graph/deadlock/retry tests Phase01/03/04/05.

## Business decisions awaiting owner review
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| AC-D01 | Master names and normalization | Follow master DB nullable English name; Bengali required. Preserve existing IDs. Normalize trim and approved case handling, no invented official class code | Master SRS wording BN/EN required ambiguous vs DB nullable | Owner confirm, collation and legacy cleanup STEP00.06 |
| AC-D02 | Master/dimension lifecycle | Use guarded archive/reactivate, no referenced deletion; structural edits protected by dependency read and audit | History and original approved M04/M06 policy | Exact archive states and change permission STEP00.07 |
| AC-D03 | Nullable academic dimensions and group applicability | Section/shift nullable only when institution explicitly declares not applicable; NULL group means ungrouped; no generic-to-group inheritance until explicitly approved. Ambiguous combination blocked | Master SRS section/shift R vs DB nullable; M06 historical context | Owner confirm applicability and general/group subject mapping before implementation |
| AC-D04 | Capacity guard and structural corrections | Reject capacity below current occupancy + all live holds; use B-11 lock order and B-14 separate metrics. Referenced combinations not edited in place for identity changes | M06/M10 dependencies | Exact future effective capacity/version model STEP00.06 |
| AC-D05 | Subject type/weekly requirements | School-approved type vocabulary, explicit period value or unknown; no implied eligibility or routine publication | M14/M15 consume requirements | School policy and period bounds later; solver distribution separately approved |
| AC-D06 | Room capacity and dependency | Room capacity separate from class capacity; published routine/exam/layout refs block unsafe structural change | M14/M20/M24 ownership | Review exact historical room snapshot/room type policy |
| AC-D07 | Annual mapping | Copy only selected valid class-section/class-subject combinations to target year through preview + authorized idempotent apply; existing rows preserved; no teacher/enrollment copy | Master annual mapping scope | Confirm target-year lifecycle, conflict strategy, preview storage STEP00.06 |

## Integration summary
| Contract ID | Source/consumer | Existing contract or proposal | Minimum payload | Enforcement | Output context | Failure/ownership |
| --- | --- | --- | --- | --- | --- | --- |
| AC-INT-001 | M04 | SC-INT-002/003/005/013/015 | Year lifecycle, medium enabled, shift/context/period defaults | No duplicate M04 configuration; historical disabled label retained | Academic overview, choices | Unavailable blocks unsafe mutation |
| AC-INT-002 | M05 | Current grant, scope, authorization revision | Actor/action/target/class/subject/school scope | Current server-side permission, class-subject context and guard | All writes/reports | Default deny |
| AC-INT-003 | M06 | ST-INT-005/007, ST-EVT-016 | Class-section/subject applicability, capacity and effective occupancy | M12 owns combination, M06 owns enrollment/subjects; exact pair valid | Capacity/subject lists | No duplicate student records |
| AC-INT-004 | M07 | B-04 canonical teacher assignment service | Teacher, exact pair, effective range, eligibility, current grant | M07 only writer; separate class teacher; M05 grant refresh | Assignment roster and outcome | No duplicate assignment table |
| AC-INT-005 | M10/M11 | AD-INT-006; B-11/B-14 | Physical section capacity, quotas/holds/confirmed counts | M12 owns C; M10 owns S/A/R; ordered locks; no application lock after section | Capacity and offered choices | Unknown dependency fails closed |
| AC-INT-006 | M03 | DASH-KPI-018; academic filters | Physical C and M06 O; explicit date/year | Keep physical vacancy; aware separate | Dashboard source context | No KPI amendment |
| AC-INT-007 | M13 | Curriculum subject compatibility | Class/subject/medium, applicable year context | M13 owns curricula; M12 validates active academic combinations | Curriculum selectors | No duplicate subject master |
| AC-INT-008 | M14/M15 | Routine inputs and published dependency | Class-section, applicable subject, explicit weekly periods, room, shift, M07 assignment refs | Unknown weekly requirement not unlimited; M04 periods separate; no solver here | Weekly requirement and room list | Published routine unchanged by master edit |
| AC-INT-009 | M17–M21 | Question/exam/result academic references | Class/subject/curriculum applicability, historical refs | Do not remap existing question/exam/mark history; use actual version | Dependency guard | Unavailable not clear |
| AC-INT-010 | M23/M24 | Room/candidate academic reference | Rooms capacity, class-section context | M24 owns exam seat layout, physical room cap separate | Room report | No automatic reallocation |
| AC-INT-011 | M25/M26/M27 | Historical roster / promotion context | Year/class/subject refs and authorized eligibility | M06/M07 canonical student/teacher reads; M27 promotion owns actual enrollment | Annual mapping preview | No automatic promotion or portal scope grant |
| AC-INT-012 | Shared audit/outbox | B-16, ST-EVT-016 AcademicStructureChanged | Safe entity ID, scope, changed field names, revision | After commit; re-read source, at least once/idempotent | All changed academic references | No raw private payload |

## Database objects / schema decisions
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

## Planned function acceptance fixtures
| Test ID | Function ID | Scenario | Expected | Execution status |
| --- | --- | --- | --- | --- |
| AC-FT-001 | AC-F-001 | Resolve academic year context | Changing default year does not rewrite old structures | Planned; not executed |
| AC-FT-002 | AC-F-002 | Show readiness by class | Missing data marked incomplete, not zero/ready | Planned; not executed |
| AC-FT-003 | AC-F-003 | Create class identity | Duplicate level rejected | Planned; not executed |
| AC-FT-004 | AC-F-004 | Edit class descriptive metadata | Old issued artifacts remain unchanged | Planned; not executed |
| AC-FT-005 | AC-F-005 | Archive class | Referenced class not deleted | Planned; not executed |
| AC-FT-006 | AC-F-006 | Maintain section master | Duplicate normalized name rejected | Planned; not executed |
| AC-FT-007 | AC-F-007 | Maintain shift master | End before start rejected | Planned; not executed |
| AC-FT-008 | AC-F-008 | Maintain academic group master | Invalid group not offered in new combinations | Planned; not executed |
| AC-FT-009 | AC-F-009 | Preview dimension usage | Referenced old data remains readable | Planned; not executed |
| AC-FT-010 | AC-F-010 | Create subject master | Duplicate subject code rejected | Planned; not executed |
| AC-FT-011 | AC-F-011 | Edit subject metadata | Past question mapping unchanged | Planned; not executed |
| AC-FT-012 | AC-F-012 | Archive subject | Referenced subject never hard-deleted | Planned; not executed |
| AC-FT-013 | AC-F-013 | Create yearly class-section combination | Same nullable tuple cannot duplicate | Planned; not executed |
| AC-FT-014 | AC-F-014 | Update unreferenced combination | Referenced combination cannot silently remap | Planned; not executed |
| AC-FT-015 | AC-F-015 | Set physical capacity | Capacity below O+R rejected | Planned; not executed |
| AC-FT-016 | AC-F-016 | Archive class-section | Unavailable guard denies mutation | Planned; not executed |
| AC-FT-017 | AC-F-017 | Show capacity measures | C50 O35 R8 gives 15 physical and 7 reservation-aware | Planned; not executed |
| AC-FT-018 | AC-F-018 | Create class-subject combination | Duplicate subject in same tuple rejected | Planned; not executed |
| AC-FT-019 | AC-F-019 | Set compulsory/optional type | Conflicting applicable type requires review | Planned; not executed |
| AC-FT-020 | AC-F-020 | Set weekly period requirement | NULL remains unknown; 0 explicit | Planned; not executed |
| AC-FT-021 | AC-F-021 | Validate optional subject selection context | Out-of-context optional subject rejected | Planned; not executed |
| AC-FT-022 | AC-F-022 | Archive or revise subject combination | Past records stay pinned | Planned; not executed |
| AC-FT-023 | AC-F-023 | Create classroom | Duplicate room code rejected | Planned; not executed |
| AC-FT-024 | AC-F-024 | Edit room details/capacity | Unsafe capacity reduction rejected | Planned; not executed |
| AC-FT-025 | AC-F-025 | Archive classroom | Published room mapping not silently deleted | Planned; not executed |
| AC-FT-026 | AC-F-026 | List compatible teacher assignments | Teacher expertise alone is not actual assignment | Planned; not executed |
| AC-FT-027 | AC-F-027 | Create subject teacher assignment | Two distinct approved co-teachers allowed | Planned; not executed |
| AC-FT-028 | AC-F-028 | Set class teacher | Overlapping second class teacher denied | Planned; not executed |
| AC-FT-029 | AC-F-029 | End or correct teacher assignment | No retroactive historical overwrite | Planned; not executed |
| AC-FT-030 | AC-F-030 | Preview annual mapping | Target existing tuple not overwritten | Planned; not executed |
| AC-FT-031 | AC-F-031 | Apply annual mapping | Retry no duplicates; existing target preserved | Planned; not executed |
| AC-FT-032 | AC-F-032 | Report mapping conflicts | Changed target invalidates preview | Planned; not executed |
| AC-FT-033 | AC-F-033 | Academic structure report | No cross-school records | Planned; not executed |
| AC-FT-034 | AC-F-034 | Capacity and weekly requirements report | Unknown occupancy not displayed as zero | Planned; not executed |
| AC-FT-035 | AC-F-035 | Export authorized academic report | Export authorization enforced | Planned; not executed |

## Planned rule acceptance fixtures
| Test ID | Rule ID | Scenario | Expected | Execution status |
| --- | --- | --- | --- | --- |
| AC-T-001 | AC-BR-001 | Duplicate level or code | Reject; no second row | Planned; not executed |
| AC-T-002 | AC-BR-002 | Blank Bengali name | Reject; no invented translation | Planned; not executed |
| AC-T-003 | AC-BR-003 | Rename referenced class | Existing issued snapshot unchanged | Planned; not executed |
| AC-T-004 | AC-BR-004 | Start 15:00 end 09:00 | Reject | Planned; not executed |
| AC-T-005 | AC-BR-005 | Whitespace or case equivalent duplicate | Reject according approved collation policy | Planned; not executed |
| AC-T-006 | AC-BR-006 | Subject in approved exam | Archive only if policy permits safe new-use disable; no hard delete | Planned; not executed |
| AC-T-007 | AC-BR-007 | Two rows with same null dimensions | Only one allowed | Planned; not executed |
| AC-T-008 | AC-BR-008 | Blank shift for shift-required class | Reject | Planned; not executed |
| AC-T-009 | AC-BR-009 | Group G and generic subject duplicate with conflicting type | Block ambiguous configuration; choose owner-approved explicit policy | Planned; not executed |
| AC-T-010 | AC-BR-010 | Disabled M04 medium selected | Reject new; historical label readable | Planned; not executed |
| AC-T-011 | AC-BR-011 | Same class UUID in another school | Reject | Planned; not executed |
| AC-T-012 | AC-BR-012 | Change class/medium after student enrolled | Reject direct remap; use approved new mapping/correction path | Planned; not executed |
| AC-T-013 | AC-BR-013 | Guard source unavailable | Fail closed, not clear | Planned; not executed |
| AC-T-014 | AC-BR-014 | O35 R8 new C42 | Reject; minimum current guard43 | Planned; not executed |
| AC-T-015 | AC-BR-015 | C=0 O=0 R=0 | Allowed after dependency/authorization check | Planned; not executed |
| AC-T-016 | AC-BR-016 | C50 O35 R8 | 15 and 7, not relabeled | Planned; not executed |
| AC-T-017 | AC-BR-017 | M12 capacity update concurrent M10 conversion | Recheck actual counts; no oversubscription/deadlock fixture planned | Planned; not executed |
| AC-T-018 | AC-BR-018 | Change C to 45, quota S20 | Quota unchanged; effective capacity recalculated | Planned; not executed |
| AC-T-019 | AC-BR-019 | Duplicate subject tuple | Reject | Planned; not executed |
| AC-T-020 | AC-BR-020 | Unrecognized type | Reject; no guessed option | Planned; not executed |
| AC-T-021 | AC-BR-021 | NULL/0/−1 input | Unknown/zero/reject respectively | Planned; not executed |
| AC-T-022 | AC-BR-022 | Edit weekly requirement with published routine | Emit safe dependency notification; existing published unchanged | Planned; not executed |
| AC-T-023 | AC-BR-023 | Student selects out-of-medium subject | Reject via canonical service | Planned; not executed |
| AC-T-024 | AC-BR-024 | User submits direct M12 teacher assignment | Delegate M07; no second writer | Planned; not executed |
| AC-T-025 | AC-BR-025 | VI-A Maths plus IX-B Physics | VI-A Physics not granted | Planned; not executed |
| AC-T-026 | AC-BR-026 | Two co-teachers plus overlapping duplicate | Two valid; duplicate rejected | Planned; not executed |
| AC-T-027 | AC-BR-027 | Second overlap | Reject; no grant escalation | Planned; not executed |
| AC-T-028 | AC-BR-028 | No workload policy | Do not assert routine candidate eligible | Planned; not executed |
| AC-T-029 | AC-BR-029 | Room capacity 30, section capacity 40 | No silent update of section | Planned; not executed |
| AC-T-030 | AC-BR-030 | Room in approved exam layout | Block unsafe reduction; preserve published state | Planned; not executed |
| AC-T-031 | AC-BR-031 | Same year | Reject | Planned; not executed |
| AC-T-032 | AC-BR-032 | Target changed since preview | Conflict; re-preview | Planned; not executed |
| AC-T-033 | AC-BR-033 | Apply same operation twice | One set of created rows | Planned; not executed |
| AC-T-034 | AC-BR-034 | Annual mapping apply | Only intended M12 combination rows created | Planned; not executed |
| AC-T-035 | AC-BR-035 | Revoked authorization while modal open | Denied; no write | Planned; not executed |
| AC-T-036 | AC-BR-036 | Injected rollback or retry | No success event on rollback; idempotent consumer | Planned; not executed |
| AC-T-037 | AC-BR-037 | Read past class after archive | Authorized past record still resolves | Planned; not executed |
| AC-T-038 | AC-BR-038 | M06 unavailable | N/A with safe explanation, not 0 | Planned; not executed |

## Carry-forward findings
- Explicit section and dialog mapping is present below; its semantic completeness, permission action matrix, endpoint schemas, database column and constraint normalization, and independent parity with M06 remain to be verified. Page-level mappings and explicit functional registers are included; no claim that they reach full M06 depth.
- Reconcile proposed decisions with institution-specific policy and STEP00.06/00.07 before implementation. No automatic approval of proposed new schema or status vocabulary.
- Original CSS and browser-computed style verification deferred to approved implementation. Runtime/concurrency/security/load tests are planned, not executed.
- GitHub checkpoint for owner-accepted M07–M10 remains blocked; M11–M13 prepared locally under later owner request, not canonical accepted repo baseline. Do not mark STEP00.03 complete until owner acceptance and verified docs-only push.

## R1 supplemental explicit section/dialog placement — controlling mapping
| Section ID | Section | Input/control IDs | Output IDs |
| --- | --- | --- | --- |
| AC-P01-S01 | Year context | AC-IN-001, AC-IN-042 | — |
| AC-P01-S02 | readiness summary | — | AC-OUT-001 |
| AC-P01-S03 | dependencies | — | AC-OUT-001 |
| AC-P01-S04 | quick links | — | — |
| AC-P02-S01 | List | AC-IN-046, AC-IN-047 | AC-OUT-002 |
| AC-P02-S02 | class form | AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-041 | — |
| AC-P02-S03 | level order | AC-IN-005 | AC-OUT-002 |
| AC-P02-S04 | dependency history | AC-IN-040 | — |
| AC-P03-S01 | Sections | AC-IN-006, AC-IN-007 | AC-OUT-003 |
| AC-P03-S02 | shifts | AC-IN-006, AC-IN-008, AC-IN-009, AC-IN-010 | AC-OUT-003 |
| AC-P03-S03 | groups | AC-IN-006, AC-IN-011, AC-IN-012 | AC-OUT-003 |
| AC-P03-S04 | applicability | AC-IN-046, AC-IN-047 | — |
| AC-P03-S05 | dependency view | AC-IN-040, AC-IN-041 | AC-OUT-004 |
| AC-P04-S01 | List | AC-IN-046, AC-IN-047 | AC-OUT-005 |
| AC-P04-S02 | subject editor | AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-041 | — |
| AC-P04-S03 | reference history | — | AC-OUT-005 |
| AC-P04-S04 | archive | AC-IN-006, AC-IN-040 | — |
| AC-P05-S01 | Year/class filters | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 | — |
| AC-P05-S02 | combinations | — | AC-OUT-006, AC-OUT-007, AC-OUT-008, AC-OUT-009 |
| AC-P05-S03 | create/edit | AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-041 | — |
| AC-P05-S04 | dependency preview | AC-IN-040 | AC-OUT-010 |
| AC-P06-S01 | Year/medium/group filters | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-046, AC-IN-047 | — |
| AC-P06-S02 | subject matrix | — | AC-OUT-011, AC-OUT-012, AC-OUT-013 |
| AC-P06-S03 | editor | AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-041 | — |
| AC-P06-S04 | impact preview | AC-IN-040 | AC-OUT-012 |
| AC-P07-S01 | Room list | AC-IN-046, AC-IN-047 | AC-OUT-014 |
| AC-P07-S02 | room editor | AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-030, AC-IN-041 | — |
| AC-P07-S03 | capacity | AC-IN-029 | AC-OUT-014 |
| AC-P07-S04 | dependency preview | AC-IN-040 | AC-OUT-015 |
| AC-P08-S01 | Class section | AC-IN-001, AC-IN-032, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047 | — |
| AC-P08-S02 | compatible subjects | AC-IN-033 | AC-OUT-016 |
| AC-P08-S03 | teacher assignments | AC-IN-031, AC-IN-034, AC-IN-035, AC-IN-041 | AC-OUT-016, AC-OUT-017 |
| AC-P08-S04 | class teacher | AC-IN-031, AC-IN-034, AC-IN-035 | AC-OUT-016, AC-OUT-017 |
| AC-P08-S05 | history | AC-IN-040 | AC-OUT-016 |
| AC-P09-S01 | Source and target year | AC-IN-036, AC-IN-037 | — |
| AC-P09-S02 | mapping preview | AC-IN-038 | AC-OUT-018 |
| AC-P09-S03 | conflicts | — | AC-OUT-018 |
| AC-P09-S04 | apply outcome | AC-IN-039, AC-IN-040, AC-IN-041 | AC-OUT-019 |
| AC-P10-S01 | Filters | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 | — |
| AC-P10-S02 | summaries | — | AC-OUT-021, AC-OUT-022 |
| AC-P10-S03 | result tables | — | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |
| AC-P10-S04 | exports | AC-IN-048 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |

| Dialog ID | Page | Dialog | Applicable input IDs | Applicable output IDs |
| --- | --- | --- | --- | --- |
| AC-DLG-01 | AC-P02 | Class editor | AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-040, AC-IN-041 | AC-OUT-002 |
| AC-DLG-02 | AC-P02 | Archive confirmation | AC-IN-040, AC-IN-041 | AC-OUT-002 |
| AC-DLG-03 | AC-P03 | Section | AC-IN-006, AC-IN-007, AC-IN-040, AC-IN-041 | AC-OUT-003, AC-OUT-004 |
| AC-DLG-04 | AC-P03 | Shift | AC-IN-006, AC-IN-008, AC-IN-009, AC-IN-010, AC-IN-040, AC-IN-041 | AC-OUT-003, AC-OUT-004 |
| AC-DLG-05 | AC-P03 | Group | AC-IN-006, AC-IN-011, AC-IN-012, AC-IN-040, AC-IN-041 | AC-OUT-003, AC-OUT-004 |
| AC-DLG-06 | AC-P04 | Subject editor | AC-IN-006, AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-040, AC-IN-041 | AC-OUT-005 |
| AC-DLG-07 | AC-P05 | Combination editor | AC-IN-001, AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-040, AC-IN-041 | AC-OUT-006, AC-OUT-010 |
| AC-DLG-08 | AC-P05 | Capacity adjustment | AC-IN-022, AC-IN-040, AC-IN-041, AC-IN-049 | AC-OUT-007, AC-OUT-008, AC-OUT-009, AC-OUT-010 |
| AC-DLG-09 | AC-P06 | Combination editor | AC-IN-001, AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-040, AC-IN-041 | AC-OUT-011, AC-OUT-012, AC-OUT-013 |
| AC-DLG-10 | AC-P07 | Room editor | AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-029, AC-IN-030, AC-IN-040, AC-IN-041 | AC-OUT-014, AC-OUT-015 |
| AC-DLG-11 | AC-P08 | M07 assignment | AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041 | AC-OUT-016, AC-OUT-017 |
| AC-DLG-12 | AC-P08 | End assignment | AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041 | AC-OUT-016, AC-OUT-017 |
| AC-DLG-13 | AC-P09 | Apply annual mapping | AC-IN-036, AC-IN-037, AC-IN-038, AC-IN-039, AC-IN-040, AC-IN-041 | AC-OUT-018, AC-OUT-019 |
| AC-DLG-14 | AC-P10 | Export | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-048, AC-IN-049 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |

Server-owned inputs shown here are display/context or request guards, not editable form fields. Empty mappings are navigation/text/actions only. Dialog cancellation never commits. Conditional subset and permission rules in Step04/06 apply. Exact physical screen/DOM layout and browser visual verification remain pending.


## R2 consolidation and acceptance gate

Verified predecessor: [M07–M10 checkpoint](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). The 19 decisions across this batch remain owner-review candidates, including explicitly deferred institutional parameters. Read 02 candidate action matrix, 06 R2 decision enforcement, 07 typed operation contracts, 08 database clarification, and 09 state/regression acceptance as the controlling R2 supplements. No physical schema, API or implementation approval implied.

| Decision | Topic | Controlling proposed enforcement | Function refs | Acceptance / pending policy |
| --- | --- | --- | --- | --- |
| AC-D01 | Names and codes | Use exact Master lengths/nullable fields, Bengali name required; English optional until institution chooses otherwise. Trim input; preserve stable IDs and old issued labels. Case/Unicode collation must be fixed before unique-index migration. | AC-F-003/004/010/011 | Missing Bengali name rejected; empty English stored NULL; duplicate school level/code rejected; unrelated school unaffected. |
| AC-D02 | Archive/reactivate | Guard lifecycle under current M05 permission; dependency preview is advisory, recheck on commit. Archive disables new use, does not delete historical FK. Do not allow archive while an active mandatory dependency would become invalid. Reactivation revalidates uniqueness/context. | AC-F-005/006/007/008/009/012/016/022/025 | Published history remains readable after allowed archive; live dependency prevents unsafe archive. Unknown dependency is not zero. |
| AC-D03 | Exact academic context | Resolve year/class/medium/section/shift/group explicitly. NULL only approved not-applicable; generic NULL group is not wildcard. No implicit inheritance or fallback between group contexts. Use null-safe uniqueness. | AC-F-013/018/021 | Two identical null tuples conflict; group G cannot consume NULL-group subject without approved applicability. Missing policy blocks new placement. |
| AC-D04 | Capacity and structural changes | C from M12, O from M06, R from M10. Under B-16 locks re-read authoritative sources; reject Cnew below O+live R. Keep historical combination stable; identity change needs new valid tuple or explicit authorized unreferenced correction. | AC-F-014/015/016/017 | O35 R8 Cnew42 rejected, Cnew43 allowed if no other dependency. Missing O/R => SOURCE_UNAVAILABLE; no mutation. |
| AC-D05 | Weekly periods / subject type | School-approved type vocabulary required, weekly periods NULL=unknown distinct from 0=explicit zero. Revalidate exact group/medium and effective year; M14/M15 consumes requirement but no automatic scheduling/publishing. | AC-F-018/019/020/021/022 | Unknown periods blocks automatic routine readiness; zero is not unknown. Archived subject cannot be new optional choice. |
| AC-D06 | Room capacity | Room cap is independent of section cap. Recheck current published routine/exam/layout dependencies before edit/archive; immutable historical references remain. No automatic reseating or routine republish. | AC-F-023/024/025 | Room cap 30 cannot imply class cap 30; current exam layout with 40 seats blocks unsafe reduction. |
| AC-D07 | Annual mapping | Preview selected source IDs and target tuple conflicts; explicit target year and selection; apply atomic with target lock, revision/fingerprint and operation receipt; no enrollment, teacher assignment or curriculum copy. | AC-F-030/031/032 | Same operation replay returns original result; stale target conflict rolls back; source year unchanged. |
