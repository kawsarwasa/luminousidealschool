# M13-07 — Module Integration | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Ownership / integration contract register
| Contract ID | Source/consumer | Existing contract or proposal | Minimum payload | Enforcement | Output context | Failure/ownership |
| --- | --- | --- | --- | --- | --- | --- |
| CS-INT-001 | M04 | SC-INT-002/003/008/010 | Academic year, medium, approved document template/localization | New valid year and medium; old references readable; issued template snapshot | Curriculum, syllabus reports | Missing config not approved |
| CS-INT-002 | M05 | Current grant/scope/approval/revision | Actor, school, action, class/subject, auth revision, approval authority | Default deny, independent approval where applicable; no self-approval by default | Review, publish, export | Recheck at apply/download |
| CS-INT-003 | M12 | Canonical academic compatibility | Class, subject, medium, group applicability for year | No duplicate class/subject; no implicit generic/group mapping | Curriculum subject, syllabus, exam choices | Ambiguous context blocked |
| CS-INT-004 | M01/M02 | Approved public projection | Published syllabus exact version and safe fields/file derivative | Public only if existing publication scope permits; no draft/private files | Published syllabus view | Withdraw projection without deleting history |
| CS-INT-005 | M17 | Question curriculum reference | Exact curriculum_subject_id/chapter_id/topic_id and version/status | Immutable hierarchy once approved/referenced; old questions unchanged | Dependency preview | No silent remap |
| CS-INT-006 | M18/M19 | Approved question/paper reference | Pinned question and curriculum version | Paper generation uses approved bank later; no question generation in M13 | Historical report context | No source mutation |
| CS-INT-007 | M20 | Exam syllabus link | Exam subject/year/class/medium/subject and editable state; exact syllabus_id | M20 owns exam context and apply; block published unsafe changes; one intended current link policy CS-D05 | Exam link result | Until M20 available show unavailable; no fake exam rows |
| CS-INT-008 | M21/M22/M23 | Historical exam/result reference | Exact linked syllabus where needed | No changing approved exam/result/issued snapshot | Historical context | Read only authorized |
| CS-INT-009 | M25/M26 | Authorized syllabus read | Own enrollment/actual teacher assignment context, published exact version | M06/M07/M05 determine scope; portal reads shared source; no duplicate content | Published syllabus view | No unapproved portal exposure |
| CS-INT-010 | Shared media/audit/outbox | ST-INT-016/018, B-16 | Opaque file refs, safe entity ID/version/review reference, correlation | Private staged files; append evidence; after-commit event; idempotent consumer | Review/PDF/publication | Rollback no success event |

## Events and consumer mapping
| Event ID | Family | Canonical mapping/status | Trigger | Consumer behavior | Safety |
| --- | --- | --- | --- | --- | --- |
| CS-EV-001 | CurriculumVersionChanged | M13 proposed family, registry pending | Committed version review/approval/archive | M17/M18/M19 verify exact reference, new-choice refresh | No silent remap |
| CS-EV-002 | SyllabusVersionPublished | M13 proposed family, registry pending | Exact reviewed syllabus published/superseded | M01/M02/M25/M26 re-read authorized projection | No automatic exam relink |
| CS-EV-003 | ExamSyllabusLinked | M20-owned proposed family, registry pending | Canonical M20 link/correction committed | Authorized exam/syllabus views refresh | M13 must not emit duplicate link event |
| CS-EV-004 | AcademicStructureChanged | M12 ST-EVT-016 | Canonical academic source changed | M13 applicability recheck for future writes | Approved historical content not edited |

## Shared envelope and service contract
Reuse approved 14 fields: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. Reuse current M05 trusted request context, actor/action/object/scope, auth revision, expected source revision, operation reference, fingerprint and correlation. Response includes contract ID/status, authorization decision, safe data, applied scope, revision, reference date, safe dependency/error code and message. Reuse approved statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. No duplicate owner writes or duplicate event emissions. Exact endpoint/action registry and final payload types are STEP00.07/implementation work; candidates here are not new approved APIs.

## Ordered transaction design
Draft save: M05 guard → canonical version/operation lock → current revision and valid hierarchy → validate selected chapter/topic ancestry and private file reference → atomic parent and child writes, audit receipt. Review: bind exact normalized hierarchy/selection/PDF ID fingerprint and revision; material edit invalidates review, cannot approve stale content. Publish: current authorization + series/context lock → re-read approved fingerprint/version → update lifecycle/current projection atomically with protected audit and outbox; old content and references retained. New version clone: source immutable read, lock version series, allocate next unique version, copy children to new identities and provenance; no old question/exam mutation. Exam link: M20 authoritative context/lock/service; no write until available; verify exact year/class/subject/medium and approved version, reject locked exam unless separately approved correction. Shared audit and event envelope; exact physical lock/index designs and tests deferred.

## Contract test requirements
| Contract | Verify | Expected failure/guard |
| --- | --- | --- |
| CS-INT-001 | New valid year and medium; old references readable; issued template snapshot | Missing config not approved |
| CS-INT-002 | Default deny, independent approval where applicable; no self-approval by default | Recheck at apply/download |
| CS-INT-003 | No duplicate class/subject; no implicit generic/group mapping | Ambiguous context blocked |
| CS-INT-004 | Public only if existing publication scope permits; no draft/private files | Withdraw projection without deleting history |
| CS-INT-005 | Immutable hierarchy once approved/referenced; old questions unchanged | No silent remap |
| CS-INT-006 | Paper generation uses approved bank later; no question generation in M13 | No source mutation |
| CS-INT-007 | M20 owns exam context and apply; block published unsafe changes; one intended current link policy CS-D05 | Until M20 available show unavailable; no fake exam rows |
| CS-INT-008 | No changing approved exam/result/issued snapshot | Read only authorized |
| CS-INT-009 | M06/M07/M05 determine scope; portal reads shared source; no duplicate content | No unapproved portal exposure |
| CS-INT-010 | Private staged files; append evidence; after-commit event; idempotent consumer | Rollback no success event |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 typed operation contracts (candidate)
| Operation | Required request fields | Response | Atomic guard |
|---|---|---|---|
| CS.validate / CS-INT-003 | school/year/class/subject/medium/group context UUIDs as applicable, curriculum_subject UUID | status and exact compatible refs | M12 exact context; no group inheritance |
| CS.clone / CS-INT-005 | M05 actor, source curriculum UUID, desired version label, expected revision, operation UUID | new curriculum UUID and lineage ref | New child IDs; preserve original question refs; atomic deep clone |
| CS.review / CS-INT-002/010 | actor, entity UUID/type, expected revision, exact fingerprint/file UUID, decision/reason, operation UUID | review ref and lifecycle state | Authorized reviewer; no self-approval by default; stale denied |
| CS.publish / CS-INT-004/010 | actor, syllabus UUID, review ref, approved context key, expected revision/fingerprint, operation UUID | published ref/context and superseded ref | Serialize current publication context; one current version; preserve history |
| CS.exam_link / CS-INT-007 | M05 actor/scope, exam_subject UUID, exact syllabus UUID, expected M20 revision, operation UUID | M20 status/link ref | M20 owns mutation; subject/year/class/medium match and editable state |
Use shared status and 14-field event envelope. Review/clone/publish operation locks exact entity/series/context with deterministic order; no publish while another current decision is stale. M20 emits own exam link event, M13 no duplicate. Final event names and typed payload registry at 00.07. No private PDF bytes or unpublished question data in events.
