# M12-05 — Output Specification | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Output register
| Output ID | Page | Output | Authoritative source | Calculation / fields | Authority | Format |
| --- | --- | --- | --- | --- | --- | --- |
| AC-OUT-001 | P01 | Academic readiness overview | M04 + classes/class_sections/class_subjects | Counts of valid configured combinations by year, missing dependencies marked unknown | Office | Dashboard |
| AC-OUT-002 | P02 | Class list | classes | Code, names, level_order, active state; stable level/id order | Office | Table |
| AC-OUT-003 | P03 | Dimension lists | sections/shifts/academic_groups | Name, code where applicable, active, start/end for shift | Office | Table |
| AC-OUT-004 | P03 | Dimension impact | Class/subject combinations and dependent services | Actual active and historical references, blocked/unavailable reasons | Authorized editor | Detail |
| AC-OUT-005 | P04 | Subject list | subjects | Code/name/short name/active; authorized scope | Office | Table |
| AC-OUT-006 | P05 | Class-section grid | class_sections + master labels | Year/class/section/shift/medium/group/capacity/status; NULL as not applicable, not wildcard | Office | Table |
| AC-OUT-007 | P05 | Physical vacancy | class_sections.capacity + M06 occupancy | max(0,C−O); if missing C or O show N/A; DASH-KPI-018 preserved | Office | Metric |
| AC-OUT-008 | P05 | Reservation-aware vacancy | M10 live holds + physical source | max(0,C−O−R); all live holds across sessions for same section/date | Office | Metric |
| AC-OUT-009 | P05 | Session quota reference | M10 quota/confirmed/holds | max(0,S−A−Rs); effective min of aware and quota only when session selected | Office | Metric |
| AC-OUT-010 | P05 | Capacity change preview | Locked dependency read | Current C/O/R, proposed C, blocking records and conflict reason | Authorized editor | Detail |
| AC-OUT-011 | P06 | Class-subject matrix | class_subjects + class/subject labels | Year/class/medium/group, subject code, type, weekly periods; NULL unknown | Office | Table |
| AC-OUT-012 | P06 | Optional subject choices | Compatible class_subjects | Exact context applicable IDs; no silent fallback where ambiguous | Authorized M06/M10 consumer | Data |
| AC-OUT-013 | P06 | Weekly requirements summary | class_subjects.weekly_periods | Sum only resolved applicable combinations; any missing values flagged, not complete total | Office | Table |
| AC-OUT-014 | P07 | Classroom list | classrooms | Code/name/capacity/type/active; sort code/id | Office | Table |
| AC-OUT-015 | P07 | Room dependency preview | M14/M20/M24 current published refs | Conflicts and safe unavailable result; no automatic schedule mutation | Authorized editor | Detail |
| AC-OUT-016 | P08 | Teacher assignment roster | M07 canonical assignments + M12 labels | Exact pair, effective dates, current eligible status, class teacher separately | Scoped office | Table |
| AC-OUT-017 | P08 | Assignment service result | M07/M05 | Applied/rejected/stale/denied, actual new revision; no duplicate write | Authorized editor | Detail |
| AC-OUT-018 | P09 | Annual mapping preview | Source/target canonical read | Rows proposed, existing conflict, invalid refs, dependency unknown; fingerprint | Authorized editor | Table |
| AC-OUT-019 | P09 | Annual mapping outcome | Shared receipt and target records | Actual created/skipped/rejected counts; repeat same request returns same actual result | Authorized editor | Detail |
| AC-OUT-020 | P10 | Academic combination report | class_sections/class_subjects | Year/class/medium/group/shift filter and historical labels, distinct records | Office | PDF/Excel |
| AC-OUT-021 | P10 | Subject and weekly period report | class_subjects | Applicable subject type, explicit periods/unknown, correct grouping | Office | PDF/Excel |
| AC-OUT-022 | P10 | Physical capacity report | M12 + M06 + M10 | Capacity and separate vacancy/hold/quota measures with as-of context | Office | PDF/Excel |
| AC-OUT-023 | P10 | Room and assignment report | M12 rooms, M07 assignments | Separate room capacity and current class assignment; no unsupported inference of room allocation | Office | PDF/Excel |

## Page output mapping
| Page | Outputs |
| --- | --- |
| AC-P01 | AC-OUT-001 |
| AC-P02 | AC-OUT-002 |
| AC-P03 | AC-OUT-003, AC-OUT-004 |
| AC-P04 | AC-OUT-005 |
| AC-P05 | AC-OUT-006, AC-OUT-007, AC-OUT-008, AC-OUT-009, AC-OUT-010 |
| AC-P06 | AC-OUT-011, AC-OUT-012, AC-OUT-013 |
| AC-P07 | AC-OUT-014, AC-OUT-015 |
| AC-P08 | AC-OUT-016, AC-OUT-017 |
| AC-P09 | AC-OUT-018, AC-OUT-019 |
| AC-P10 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |

## Reports and exports
| Output | Source | Filters/fields/calculation | Permission | Format |
| --- | --- | --- | --- | --- |
| AC-OUT-020 | class_sections/class_subjects | Year/class/medium/group/shift filter and historical labels, distinct records | Office | PDF/Excel |
| AC-OUT-021 | class_subjects | Applicable subject type, explicit periods/unknown, correct grouping | Office | PDF/Excel |
| AC-OUT-022 | M12 + M06 + M10 | Capacity and separate vacancy/hold/quota measures with as-of context | Office | PDF/Excel |
| AC-OUT-023 | M12 rooms, M07 assignments | Separate room capacity and current class assignment; no unsupported inference of room allocation | Office | PDF/Excel |

Reports use explicit effective date/year/version and authorized dataset; recheck scope on download, apply approved M04 branding, preserve issued snapshots where applicable. No result counts may be invented on unavailable source.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 capacity output calculation contract
| Measure | Formula | Source |
|---|---|---|
| Physical capacity | C | M12 class_sections.capacity |
| Occupancy | O | M06 effective enrollment for exact section/as-of |
| Physical vacancy (DASH-KPI-018) | max(0,C−O) | C and O |
| Reservation-aware vacancy | max(0,C−O−R) | M10 live holds R, same section/as-of |
| Session quota vacancy | max(0,S−A−Rs) | M10 quota S, unreversed conversions A, live session holds Rs |
| Effective new admission availability | min(reservation-aware,quota vacancy) | both known, same scope |
Unknown any required source => N/A; not 0. For valid own hold convert, exclude own hold from competing holds and consume it atomically. Room capacity never substitutes for C. Example C50,O35,R8,S20,A12,Rs3 gives physical15, aware7, quota5, effective5. After own conversion O36,R7,A13,Rs2 => physical14, aware7, quota5.
