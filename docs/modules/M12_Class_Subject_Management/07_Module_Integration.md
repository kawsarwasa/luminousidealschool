# M12-07 — Module Integration | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Ownership / integration contract register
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

## Events and consumer mapping
| Event ID | Family | Canonical mapping/status | Trigger | Consumer behavior | Safety |
| --- | --- | --- | --- | --- | --- |
| AC-EV-001 | AcademicStructureChanged | ST-EVT-016 accepted M06 consumer reference; M12 owner | Committed class/section/subject/medium combination or capacity change | M06/M10/M11 revalidate academic context; M03 filters | No implicit enrollment or quota change |
| AC-EV-002 | AcademicStructureChanged | Same family, room/weekly-period change context | Committed room/period requirements changed | M14/M15/M20 dependency warning/re-read | No automatic publication |
| AC-EV-003 | TeacherAssignmentChanged | M07 existing candidate; M12 not emitter | Canonical M07 assignment commit | M05 grant revision, M12/M14/M15 re-read | Do not emit duplicate M12 event |
| AC-EV-004 | AcademicYearLifecycleChanged / AcademicMediumAvailabilityChanged | M04 ST-EVT-012/013 | M04 config commit | M12 new-choice and dependency refresh | Historical context unchanged |

## Shared envelope and service contract
Reuse approved 14 fields: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. Reuse current M05 trusted request context, actor/action/object/scope, auth revision, expected source revision, operation reference, fingerprint and correlation. Response includes contract ID/status, authorization decision, safe data, applied scope, revision, reference date, safe dependency/error code and message. Reuse approved statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. No duplicate owner writes or duplicate event emissions. Exact endpoint/action registry and final payload types are STEP00.07/implementation work; candidates here are not new approved APIs.

## Ordered transaction design
Mutation: M05 trusted authorization guard where applicable → canonical academic operation/revision → lock affected sections in sorted order → quota rows only if required, sorted → dependent/child rows. Capacity reduction reads effective M06 occupancy and all M10 live holds under shared section lock, not outside the transaction. Never obtain application/identity locks after section; if a change needs to alter a hold/application, use M10 coordinated workflow starting with application. Validate references and uniqueness, write source record + audit + outbox atomically; no automatic cascading changes. Annual mapping: preview read-only with exact source/target IDs and fingerprints; apply under target scope/tuple locks, revalidate all selected rows, preserve pre-existing rows, write actual outcome receipt once; conflicts require a fresh preview. M07 assignments always delegate service; do not acquire locks in an incompatible nested order. Exact lock graph/deadlock/retry tests Phase01/03/04/05.

## Contract test requirements
| Contract | Verify | Expected failure/guard |
| --- | --- | --- |
| AC-INT-001 | No duplicate M04 configuration; historical disabled label retained | Unavailable blocks unsafe mutation |
| AC-INT-002 | Current server-side permission, class-subject context and guard | Default deny |
| AC-INT-003 | M12 owns combination, M06 owns enrollment/subjects; exact pair valid | No duplicate student records |
| AC-INT-004 | M07 only writer; separate class teacher; M05 grant refresh | No duplicate assignment table |
| AC-INT-005 | M12 owns C; M10 owns S/A/R; ordered locks; no application lock after section | Unknown dependency fails closed |
| AC-INT-006 | Keep physical vacancy; aware separate | No KPI amendment |
| AC-INT-007 | M13 owns curricula; M12 validates active academic combinations | No duplicate subject master |
| AC-INT-008 | Unknown weekly requirement not unlimited; M04 periods separate; no solver here | Published routine unchanged by master edit |
| AC-INT-009 | Do not remap existing question/exam/mark history; use actual version | Unavailable not clear |
| AC-INT-010 | M24 owns exam seat layout, physical room cap separate | No automatic reallocation |
| AC-INT-011 | M06/M07 canonical student/teacher reads; M27 promotion owns actual enrollment | No automatic promotion or portal scope grant |
| AC-INT-012 | After commit; re-read source, at least once/idempotent | No raw private payload |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 typed operation contracts (candidate)
| Operation | Required request fields | Response | Guard |
|---|---|---|---|
| AC.resolve / AC-INT-001/003/007 | trusted school UUID; year/class/medium UUIDs; nullable exact group/section/shift per policy; subject UUID if applicable; as_of date | status, exact class_section/class_subject refs, source revision | Missing/ambiguous context denied; no generic fallback |
| AC.capacity.change / AC-INT-005 | M05 actor/action, section UUID, requested capacity int, expected revision, operation UUID/fingerprint | committed C and safe capacity metrics | Lock ordered shared section/quotas, read O/R; reject below O+R; never modify quota or enrollment |
| AC.assignment.delegate / AC-INT-004 | actor/scope, teacher UUID, exact section/subject pair, effective dates, operation UUID | M07 canonical result | M07 validates eligibility, overlap and authorization; no AC write |
| AC.annual.preview/apply / AC-INT-012 | source/target year UUIDs, selected source refs, normalized tuples, preview fingerprint, expected target revisions, operation UUID at apply | conflict list or committed target IDs | Atomic apply; no duplicate mapping, no teacher/enrollment copy |
| AC.room.change / AC-INT-008/010 | actor, room UUID, requested capacity/type, expected revision | status, committed room revision | Dependency guard for published routine/exam/layout; no reseating |
Use M05 status registry and approved 14-field event envelope. M12 emits AcademicStructureChanged once after commit; M07 owns assignment events. M14/M15/M20 consume exact refs later; unavailable future services must not be treated as approved clearance. Capacity-only action does not lock application after section; B-16 shared-resource order retained.
