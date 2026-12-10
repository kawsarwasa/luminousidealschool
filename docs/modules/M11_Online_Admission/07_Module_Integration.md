# M11-07 — Module Integration | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Ownership / integration contract register
| Contract ID | Source/consumer | Existing contract or proposal | Minimum payload | Enforcement | Output context | Failure/ownership |
| --- | --- | --- | --- | --- | --- | --- |
| OA-INT-001 | M01/M02 | Read published admission projection | Only approved publication revision, session link, class/medium labels | Public whitelist and effective window; no private source data | OA public availability, published instruction | No write to CMS outside approved service |
| OA-INT-002 | M04 | SC-INT-002/003/008/010 | Year/medium/context/template/timezone | Validate local date with school timezone; historical labels retained | Form and receipts | Missing config => unavailable |
| OA-INT-003 | M05 | Current grant/approval/security context | Actor, school, action, object, scope, auth revision | Current permission on each office action/export; security guard before workflow locks | Office queue, tracking admin | No duplicate role store |
| OA-INT-004 | M10 | AD-INT-005, canonical application/decision/placement/hold workflow | Session, ONLINE source, normalized snapshot, revision, operation key/fingerprint | Same ADM sequence, tables, B-10–B-14 lock order; M11 delegates shared writes | All office workflow outcomes | Idempotent retry, changed payload conflict |
| OA-INT-005 | M06 | ST-INT-003/004/005/006/007/009/010/016/018 | Reviewed identity/guardian, approved placement, canonical conversion ref | Only M06 creates permanent student/enrollment/roll; M05 account separate | Actual conversion outcome | Rollback shared conversion |
| OA-INT-006 | M12 | ST-INT-005 via canonical academic service | Year/class/section/medium/group/shift/subject/capacity | Reject invalid or archived new placement; capacity rechecked under shared locks | Class choices and capacity | Missing source not unlimited |
| OA-INT-007 | M03 | DASH-INT-010 / DASH-INT-009; DASH-KPI-018 | Application/session/source/date/status/confirmation safe references | Same shared data, source-filter only; no double count; KPI018 physical vacancy unchanged | Status report, dashboard refresh | No new KPI without amendment |
| OA-INT-008 | M25 | M06/M05 own profile context | Confirmed student and actual authorized account link | Applicant token never authorizes portal; no student access prior to confirmation/eligibility | Conversion follow-up | Deny unauthorized access |
| OA-INT-009 | Shared media / outbox | ST-INT-016/018, B-16 | Opaque file refs, audit/event/operation ref | Private storage, no sensitive payload, after-commit delivery | Upload, token and workflow outcomes | Rollback no committed event |

## Events and consumer mapping
| Event ID | Family | Canonical mapping/status | Trigger | Consumer behavior | Safety |
| --- | --- | --- | --- | --- | --- |
| OA-EV-001 | AdmissionApplicationChanged | M10/M11 canonical candidate from R3 | Submission/correction committed | M03 rereads canonical status; M10 queue refresh | No new second event for same change |
| OA-EV-002 | AdmissionSeatReservationChanged | M10 canonical R3 candidate | Hold/consume/release/expiry via M10 | M06/M12 capacity source refresh | No applicant token or guardian payload |
| OA-EV-003 | AdmissionConfirmedOrReversed | ST-EVT-017 / DASH-EVT-012 | M10 shared canonical confirmation/reversal | M03/M06 read committed link | M06 emits own StudentEnrollmentChanged if applicable |
| OA-EV-004 | TrackingCredentialChanged | M11 proposed candidate; audit-only preferred if no consumer | Reissue/revocation committed | Invalidate tracking sessions / security audit | No token/hash in envelope; registry pending STEP00.07 |

## Shared envelope and service contract
Reuse approved 14 fields: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. Reuse current M05 trusted request context, actor/action/object/scope, auth revision, expected source revision, operation reference, fingerprint and correlation. Response includes contract ID/status, authorization decision, safe data, applied scope, revision, reference date, safe dependency/error code and message. Reuse approved statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. No duplicate owner writes or duplicate event emissions. Exact endpoint/action registry and final payload types are STEP00.07/implementation work; candidates here are not new approved APIs.

## Ordered transaction design
Submit: trusted school/session context → public request/resource validation → stage private media → canonical operation lock and session validation → M10 application sequence + snapshot + declaration evidence + token hash + safe audit/outbox in a single DB transaction. Media promotion must be idempotent and protected; orphan cleanup does not delete committed media. Public secret is returned once after commit; lost response requires verified recovery, not automatic plaintext replay. Correction: verified session → application lock/current revision → check permitted fields → atomically replace snapshot references, increment revision and invalidate affected reviews/hold; follow B-11 order before section/quota/reservation locks. Tracking: validate hash, expiration and revocation, issue scoped protected session; no app data before authentication. Reissue: office security guard → application → token rows; revoke old credential and sessions atomically before issuing new secret. Office conversion/reversal delegate B-10–B-14; M06 owns enrollment and roll; M05 provisioning separate. No applicant can call approval or conversion endpoint.

## Contract test requirements
| Contract | Verify | Expected failure/guard |
| --- | --- | --- |
| OA-INT-001 | Public whitelist and effective window; no private source data | No write to CMS outside approved service |
| OA-INT-002 | Validate local date with school timezone; historical labels retained | Missing config => unavailable |
| OA-INT-003 | Current permission on each office action/export; security guard before workflow locks | No duplicate role store |
| OA-INT-004 | Same ADM sequence, tables, B-10–B-14 lock order; M11 delegates shared writes | Idempotent retry, changed payload conflict |
| OA-INT-005 | Only M06 creates permanent student/enrollment/roll; M05 account separate | Rollback shared conversion |
| OA-INT-006 | Reject invalid or archived new placement; capacity rechecked under shared locks | Missing source not unlimited |
| OA-INT-007 | Same shared data, source-filter only; no double count; KPI018 physical vacancy unchanged | No new KPI without amendment |
| OA-INT-008 | Applicant token never authorizes portal; no student access prior to confirmation/eligibility | Deny unauthorized access |
| OA-INT-009 | Private storage, no sensitive payload, after-commit delivery | Rollback no committed event |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 typed operation contracts (candidate, not endpoint implementation)
| Operation | Required request fields | Response | Atomic invariant |
|---|---|---|---|
| OA.submit / OA-INT-004 | school UUID from trusted context; session UUID; operation UUID; fingerprint; normalized snapshot; staged file UUIDs; declaration ref | status, application UUID/reference, revision bigint, submitted_at timestamptz, initial credential only first commit | Same M10 sequence/snapshot and token/evidence in one commit; duplicate operation no new credential |
| OA.track / OA-INT-009 | trusted context; application reference string; secret body; resource policy | generic denial or scoped session, safe status | Hash check, expiry, revocation, session binding; no credential in logs |
| OA.correct / OA-INT-004 | scoped tracking session; app UUID resolved server; review UUID; expected revision bigint; allowed patch; operation UUID/fingerprint | current revision, safe state, correction result | All fields validated; shared review/hold invalidation under locks |
| OA.reissue / OA-INT-003/009 | M05 actor/scope, app UUID, verified identity evidence ref, expected revision, operation UUID | safe audit ref and one-time new credential | Lock app then token children; revoke old tokens and sessions in same transaction |
| OA.convert / OA-INT-005 | authorized actor, application UUID, reviewed revision, approved placement UUID, operation UUID/fingerprint | M06 canonical enrollment result | B-16 lock order; no M11 direct student/account writes |
All responses reuse shared status registry. Public calls use generic failure responses; detailed error code visible only to permitted office actor. Transport/serialization/version checks in STEP00.07. M10 canonical events reused, tracking audit-only unless consumer registry approves new family.

Lock order: applicable M05 security guard → operation/application → student identity (if needed) → section IDs sorted → quota IDs sorted → reservation/token/document children → canonical M06 roll allocation as defined in accepted B-11/B-16. Do not acquire application lock after section lock; expiry/reversal use same order. If a shared source is unavailable, rollback and emit no success event.
