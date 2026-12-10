# M12-01 — Function List | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Scope and ownership
Canonical year-scoped academic master: class, section, shift, group, subject, class-section, class-subject, room, capacity, weekly periods and M07 teacher assignment service. No new student roster, timetable solver, marks or admission quota owner.

M12 is the canonical class/subject/room/physical capacity provider for M06/M07/M10/M11/M13 and later routines/exams/promotion. M04 owns year/medium/period configuration, M07 owns assignment writes, M06 occupancy/enrollment, M10 quotas/holds. Resolve academic dimension policy before M11/M13 finalize. Future services may be missing in Phase00: record carry-forward dependencies and fail closed for unsafe operations in implementation.

## Function register
| Function ID | Page | Function | Owner / source | Workflow | Acceptance fixture |
| --- | --- | --- | --- | --- | --- |
| AC-F-001 | P01 | Resolve academic year context | M04 SC-INT-002/003 | Load selected year and enabled medium; explicit year for mutations | Changing default year does not rewrite old structures |
| AC-F-002 | P01 | Show readiness by class | M12 master and combinations | Summarize valid sections, subjects and missing required configured dimensions | Missing data marked incomplete, not zero/ready |
| AC-F-003 | P02 | Create class identity | classes | Validate code uniqueness when present and level_order unique per school | Duplicate level rejected |
| AC-F-004 | P02 | Edit class descriptive metadata | classes and dependency guard | Allow authorized label correction with history protection; structural change requires review | Old issued artifacts remain unchanged |
| AC-F-005 | P02 | Archive class | Dependency guard | Block new combinations; reject unsafe archive if active dependencies require it | Referenced class not deleted |
| AC-F-006 | P03 | Maintain section master | sections | Unique normalized school-scoped name, explicit active state | Duplicate normalized name rejected |
| AC-F-007 | P03 | Maintain shift master | shifts | Validate start/end within same configured day; end strictly after start | End before start rejected |
| AC-F-008 | P03 | Maintain academic group master | academic_groups | Unique scoped name; optional code; archive restrictions | Invalid group not offered in new combinations |
| AC-F-009 | P03 | Preview dimension usage | class_sections/class_subjects, M04/M06/M10/M14/M20 | List active/historical references; missing required dependency fails closed | Referenced old data remains readable |
| AC-F-010 | P04 | Create subject master | subjects | Unique school-scoped subject_code; required Bengali name | Duplicate subject code rejected |
| AC-F-011 | P04 | Edit subject metadata | subjects | Protect referenced identity; correction logged and issued documents unchanged | Past question mapping unchanged |
| AC-F-012 | P04 | Archive subject | Dependency guard | Disable new combinations, preserve historical references; reject unsafe active removal | Referenced subject never hard-deleted |
| AC-F-013 | P05 | Create yearly class-section combination | class_sections | Validate applicable class, medium, optional section/shift/group, unique tuple with NULLS NOT DISTINCT | Same nullable tuple cannot duplicate |
| AC-F-014 | P05 | Update unreferenced combination | class_sections | Revalidate uniqueness and references; structural edits only while safe | Referenced combination cannot silently remap |
| AC-F-015 | P05 | Set physical capacity | class_sections.capacity | Under shared locks evaluate M06 occupancy and M10 live holds; quota separate | Capacity below O+R rejected |
| AC-F-016 | P05 | Archive class-section | M06/M10/M07/M14/M20 dependency read | Check live enrollment/holds/assignments/operational references; historical view retained | Unavailable guard denies mutation |
| AC-F-017 | P05 | Show capacity measures | M12/M06/M10 | Distinguish physical, reservation-aware and session quota, no new counters | C50 O35 R8 gives 15 physical and 7 reservation-aware |
| AC-F-018 | P06 | Create class-subject combination | class_subjects | Validate year/class/medium/group/subject applicability and unique nullable tuple | Duplicate subject in same tuple rejected |
| AC-F-019 | P06 | Set compulsory/optional type | class_subjects.subject_type | Use approved school policy; do not invent subject eligibility | Conflicting applicable type requires review |
| AC-F-020 | P06 | Set weekly period requirement | class_subjects.weekly_periods | Explicit nonnegative integer or NULL unknown; not auto timetable | NULL remains unknown; 0 explicit |
| AC-F-021 | P06 | Validate optional subject selection context | M06 ST-INT-007 / M12 | Return compatible class-subject IDs and type; exact medium/group context | Out-of-context optional subject rejected |
| AC-F-022 | P06 | Archive or revise subject combination | class_subjects + dependency guard | Prevent orphaned current enrollments/assignments/exam refs; use new authorized revision/year | Past records stay pinned |
| AC-F-023 | P07 | Create classroom | classrooms | Unique room_code, nonnegative capacity, optional type | Duplicate room code rejected |
| AC-F-024 | P07 | Edit room details/capacity | classrooms + M14/M20/M24 dependencies | Review live published schedule/seat layout; no automatic destructive reassignment | Unsafe capacity reduction rejected |
| AC-F-025 | P07 | Archive classroom | M14/M20/M24 | Prevent new use; block active conflicting references; retain history | Published room mapping not silently deleted |
| AC-F-026 | P08 | List compatible teacher assignments | M07 canonical read | Join actual class-section + class-subject pair and effective interval | Teacher expertise alone is not actual assignment |
| AC-F-027 | P08 | Create subject teacher assignment | M07 service B-04 | Delegate M07 authorization, eligibility and non-overlap | Two distinct approved co-teachers allowed |
| AC-F-028 | P08 | Set class teacher | M07 service B-04 | One effective class teacher per section; M07 authority | Overlapping second class teacher denied |
| AC-F-029 | P08 | End or correct teacher assignment | M07 service | Effective-date correction with dependency and M05 grant refresh | No retroactive historical overwrite |
| AC-F-030 | P09 | Preview annual mapping | Source and target year via M04 | Copy eligible combinations into preview; show conflicts, not write | Target existing tuple not overwritten |
| AC-F-031 | P09 | Apply annual mapping | M12 write service | Recheck target, fingerprint, references; atomic approved mapping; no enrollments or teacher auto-copy | Retry no duplicates; existing target preserved |
| AC-F-032 | P09 | Report mapping conflicts | M12 preview receipt | Show exact skipped/blocked combinations and reasons | Changed target invalidates preview |
| AC-F-033 | P10 | Academic structure report | Canonical M12 tables | Year/class/medium/group/shift filters, authorized current/historical labels | No cross-school records |
| AC-F-034 | P10 | Capacity and weekly requirements report | M12/M06/M10 | Physical and reservation-aware counts with as-of and unknown handling | Unknown occupancy not displayed as zero |
| AC-F-035 | P10 | Export authorized academic report | M04/M05 shared report | PDF/Excel allowed, stable sort and snapshot context | Export authorization enforced |

## Proposed decisions and dependencies
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| AC-D01 | Master names and normalization | Follow master DB nullable English name; Bengali required. Preserve existing IDs. Normalize trim and approved case handling, no invented official class code | Master SRS wording BN/EN required ambiguous vs DB nullable | Owner confirm, collation and legacy cleanup STEP00.06 |
| AC-D02 | Master/dimension lifecycle | Use guarded archive/reactivate, no referenced deletion; structural edits protected by dependency read and audit | History and original approved M04/M06 policy | Exact archive states and change permission STEP00.07 |
| AC-D03 | Nullable academic dimensions and group applicability | Section/shift nullable only when institution explicitly declares not applicable; NULL group means ungrouped; no generic-to-group inheritance until explicitly approved. Ambiguous combination blocked | Master SRS section/shift R vs DB nullable; M06 historical context | Owner confirm applicability and general/group subject mapping before implementation |
| AC-D04 | Capacity guard and structural corrections | Reject capacity below current occupancy + all live holds; use B-11 lock order and B-14 separate metrics. Referenced combinations not edited in place for identity changes | M06/M10 dependencies | Exact future effective capacity/version model STEP00.06 |
| AC-D05 | Subject type/weekly requirements | School-approved type vocabulary, explicit period value or unknown; no implied eligibility or routine publication | M14/M15 consume requirements | School policy and period bounds later; solver distribution separately approved |
| AC-D06 | Room capacity and dependency | Room capacity separate from class capacity; published routine/exam/layout refs block unsafe structural change | M14/M20/M24 ownership | Review exact historical room snapshot/room type policy |
| AC-D07 | Annual mapping | Copy only selected valid class-section/class-subject combinations to target year through preview + authorized idempotent apply; existing rows preserved; no teacher/enrollment copy | Master annual mapping scope | Confirm target-year lifecycle, conflict strategy, preview storage STEP00.06 |

## Common guard
All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 scope acceptance boundary

The 10-step register preserves every R1 function ID. The candidate action matrix in 02 is normative for this R2 review. No new business function is introduced by the added guard, test or contract detail. Shared owner mutation stays with the approved owner; no duplicate write service.
