# M11-08 — Database Mapping | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Database register
| DB ID | Table or logical object | Status / owner | Columns (R required/O nullable/C conditional) | Constraints / enforcement | Source / decision |
| --- | --- | --- | --- | --- | --- |
| OA-DB-001 | admission_sessions | M10 shared, reuse | academic_year_id UUID FK R; title VARCHAR160 R; start_date DATE R; end_date DATE R; status VARCHAR20 R default draft; R3 revision/closed_at/finalized_at | Master U(year,title), end>=start; B-10 | M10-08 AD-SC-001, R3 |
| OA-DB-002 | admission_class_capacity | M10 shared, reuse | session_id UUID FK R; class_section_id UUID FK R; seat_limit INTEGER R | U(session,class_section); >=0; same year; canonical quota lock | M10-08 / B-11 |
| OA-DB-003 | admission_applications | M10 shared, reuse | application_no VARCHAR40 R; session_id UUID FK R; source VARCHAR12 R; applied_class_id UUID FK R; medium_id UUID FK C; shift_id UUID FK C; status VARCHAR30 R; submitted_at TIMESTAMPTZ; declaration_accepted BOOL R default false; existing_student_id UUID FK C; R3 revision/placement preferences/admission_date | U(school,application_no); ONLINE immutable; R3 draft/submitted definitions; shared revision | AD-SC-003 / B-12 |
| OA-DB-004 | admission_application_profiles | M10 shared, reuse | application_id UUID FK R; name_bn/name_en VARCHAR200 R; dob DATE R; birth_registration_no VARCHAR32 O; gender VARCHAR20 R; blood_group VARCHAR8 O; religion VARCHAR60 O; photo_id UUID FK O; present_address TEXT R; permanent_address TEXT O; previous_school VARCHAR200 O | U(application_id); complete reviewed snapshot, private | M10-08 B-12 |
| OA-DB-005 | admission_application_guardians | M10 shared, reuse | application_id UUID FK R; name VARCHAR200 R; relationship VARCHAR30 R; phone VARCHAR32 C; occupation VARCHAR120 O; is_primary BOOL R false; is_emergency_contact BOOL R false; R3 emergency_phone | One explicit primary; primary phone required; private | AD-SC-004 |
| OA-DB-006 | admission_documents | M10 shared, reuse | application_id UUID FK R; file_id UUID FK R; document_type VARCHAR40 R; R3 supersedes_document_id/archived_at | Private, current-revision evidence; no cycles | AD-SC-005 |
| OA-DB-007 | admission_decisions | M10 shared, reuse | application_id UUID FK R; decision VARCHAR30 R; decided_by UUID FK R; decided_at TIMESTAMPTZ R; remarks TEXT O; R3 reviewed_revision,operation_reference,prior_decision_id,reason_code | Append-only valid transitions and unique operation | AD-SC-009 |
| OA-DB-008 | admission_enrollments | M10/M06 shared, reuse | application_id/student_id/enrollment_id UUID FK R; R3 confirmed_at,reviewed_revision,placement_plan_id,request_fingerprint,reversed_at,reversal_reference,confirmation_snapshot | U(application_id), U(enrollment_id); original link retained; reversal B-13 | AD-SC-010 |
| OA-DB-009 | admission_code_sequences | M10 R3 shared, reuse | last_allocated NUMERIC(36,0) R default 0 | U(school_id); ADM sequence; atomic | AD-SC-002 |
| OA-DB-010 | admission_reviews | M10 R3 shared, reuse | application_id UUID FK R; review_type VARCHAR30 R; document_id/candidate_student_id/candidate_application_id UUID FK O; decision VARCHAR30 R; reviewed_revision BIGINT R; input_fingerprint VARCHAR128 R; reason VARCHAR1000 C; evidence_file_id UUID FK O; reviewed_by UUID FK R; reviewed_at TIMESTAMPTZ R | Append only; exact reviewed revision | AD-SC-006 |
| OA-DB-011 | admission_placement_plans | M10 R3 shared, reuse | application_id UUID FK R; reviewed_revision BIGINT R; class_section_id UUID FK R; optional_class_subject_id UUID FK O; roll_mode VARCHAR12 R; proposed_roll INTEGER O; effective_from/admission_date DATE R; fingerprint VARCHAR128 R; reviewed_by UUID FK R; reviewed_at TIMESTAMPTZ R | U(app,revision,fingerprint); exact target context | AD-SC-007 |
| OA-DB-012 | admission_seat_reservations | M10 R3 shared, reuse | application_id/session_id/class_section_id/placement_plan_id UUID FK R; reviewed_revision BIGINT R; status VARCHAR20 R default held; expires_at TIMESTAMPTZ R; consumed_at/released_at TIMESTAMPTZ O | At most one held row/app; expiry DB clock, consume once | AD-SC-008 |
| OA-DB-013 | admission_tracking_tokens | M11 baseline master, new in Phase05 only | application_id UUID FK R; token_hash VARCHAR128 R; expires_at TIMESTAMPTZ R; revoked_at TIMESTAMPTZ O | U(token_hash); same school/app; revoke/expire under application lock | Master lines1601–1612; OA-D01/D02 |
| OA-DB-014 | admission_public_submission_evidence | Proposed shared extension, not approved | application_id UUID FK R; application_revision BIGINT R; declaration_version_ref VARCHAR80 R; accepted_at TIMESTAMPTZ R; request_fingerprint VARCHAR128 R; operation_reference UUID R | U(app,revision); unique operation; append only; normalize against existing audit/receipt first | OA-D05, STEP00.06 |
| OA-DB-015 | media_files / approved shared audit/outbox/receipts | Existing shared service references, no new table | Use exact approved private file/operation/audit/event contracts; token session store/revision is implementation design pending | No raw token, private URL or sensitive data in events; no source duplication | M05/M06/B-16 |

Common PK/FK/audit columns use approved Master/M06 conventions; no new tenant model. All FKs target authoritative IDs, enforce same-school scope and PROTECT/RESTRICT on referenced history. No destructive migration. R3 shared object fields remain authoritative; baseline shorthand above does not override its extensions. Candidate objects and columns are not approved and must be reconciled with existing shared workflow before SQL/Django migration.

## Input storage traceability
| Input ID | Storage/command | Validation |
| --- | --- | --- |
| OA-IN-001 | admission_applications.session_id | M10 open published session; local date within window; current year |
| OA-IN-002 | admission_applications.applied_class_id | M12 valid offered class for session |
| OA-IN-003 | admission_applications.medium_id | Explicit required if policy/choice requires; no implicit default; resolve before placement |
| OA-IN-004 | admission_applications.shift_id | Applicable to offered combination; preference not guaranteed placement |
| OA-IN-005 | admission_application_profiles.name_bn | Trim; M06 canonical name validator; nonempty |
| OA-IN-006 | admission_application_profiles.name_en | Trim; M06 canonical name validator; nonempty |
| OA-IN-007 | admission_application_profiles.dob | Valid calendar date; not future; school eligibility policy separate |
| OA-IN-008 | admission_application_profiles.gender | Approved M06 vocabulary only |
| OA-IN-009 | admission_application_profiles.birth_registration_no | M06 protected text normalization; applicable policy; do not infer official validity |
| OA-IN-010 | admission_application_profiles.photo_id | Approved file policy; private; belongs to staging context |
| OA-IN-011 | admission_application_profiles.present_address | Nonblank; length and sanitization policy; no public display |
| OA-IN-012 | admission_application_profiles.permanent_address | Explicit supplied value; no automatic copy without user selection |
| OA-IN-013 | admission_application_profiles.previous_school | Trim; free text, not auto-match |
| OA-IN-014 | admission_application_guardians.name | M06 validator; nonblank |
| OA-IN-015 | admission_application_guardians.relationship | Approved relationship vocabulary; no inferred legal authority |
| OA-IN-016 | admission_application_guardians.phone | M06 normalized text; required for primary; not proof of identity |
| OA-IN-017 | admission_application_guardians.is_primary | Exactly one explicitly designated primary |
| OA-IN-018 | admission_application_guardians.emergency_phone | Accepted R3 AD-SC-004; separate from primary phone |
| OA-IN-019 | admission_application_guardians.occupation | Trim; no public display |
| OA-IN-020 | admission_documents.document_type | Required by approved session checklist; valid enum/config reference |
| OA-IN-021 | admission_documents.file_id | Private validated staged object; correct type; size policy |
| OA-IN-022 | admission_applications.declaration_accepted | Explicit true for submission; never prechecked |
| OA-IN-023 | Proposed admission_public_submission_evidence.declaration_version_ref | Server resolves currently displayed approved M02 revision; stale version requires redisplay |
| OA-IN-024 | M10/shared operation receipt | Server-issued nonce; same context and fingerprint; no client-controlled identity |
| OA-IN-025 | admission_applications.application_no | ADM sequence from B-12; reference alone never authenticates |
| OA-IN-026 | admission_tracking_tokens.token_hash (hash only) | High entropy; exact comparison through protected verifier; no URL/log/analytics |
| OA-IN-027 | admission_tracking_tokens.expires_at | Server policy; do not silently extend |
| OA-IN-028 | admission_applications.revision | Current revision under lock; stale rejected |
| OA-IN-029 | admission_reviews.id | Current authorized correction context; no arbitrary free edits |
| OA-IN-030 | admission_decisions.decision | Existing approved transition; school-specific selection policy |
| OA-IN-031 | Shared import staging; no new selection master | Preview, matching unique reference, scope, revision, row errors |
| OA-IN-032 | admission_reviews.reason / protected audit | Required for exceptional reissue/revoke; evidence restricted |
| OA-IN-033 | Query only | Authorized session, no writes |
| OA-IN-034 | Query only | Canonical status; empty means all authorized |
| OA-IN-035 | Query only | Valid date; use stated submitted date context |
| OA-IN-036 | Query only | >= date from; inclusive local date |
| OA-IN-037 | Query only | Allowlisted normalized reference/name; private matching restricted |
| OA-IN-038 | Query only | 10/25/50; authorized stable order |
| OA-IN-039 | Shared report request | PDF/Excel only, permission checked on generation/download |
| OA-IN-040 | admission_applications.source | Server hardcodes ONLINE; immutable |
| OA-IN-041 | admission_applications.submitted_at | Database clock; not browser clock |

## Output source traceability
| Output ID | Source | Calculation |
| --- | --- | --- |
| OA-OUT-001 | M10 sessions + M02 publication + M12 combinations | Only published, currently open, valid choices; no raw quotas or private IDs needed in public response |
| OA-OUT-002 | M02 approved revision | School-specific approved text and checklist; empty unavailable not policy inference |
| OA-OUT-003 | Server validators | Field-specific safe errors; duplicate candidate existence never disclosed publicly |
| OA-OUT-004 | Shared media service | Accepted/rejected type and size; opaque handle, not private storage URL |
| OA-OUT-005 | admission_applications | Reference, submitted_at, public receipt disclaimer; no admission confirmation |
| OA-OUT-006 | Token issuance response | Raw secret displayed once only; separate from shareable receipt; no-store |
| OA-OUT-007 | Canonical app status mapping | Submitted/review/needs correction/decision/admitted as approved; do not reveal internal reviewer/evidence |
| OA-OUT-008 | admission_reviews + revision | Public-safe allowed changes and accepted submission timestamp |
| OA-OUT-009 | admission_applications | Distinct application, source ONLINE; date, class, status, current revision; role-limited identity |
| OA-OUT-010 | M10 shared review views | Document/duplicate review status and approved placement; no raw token |
| OA-OUT-011 | Shared staged import and decisions | Matched/invalid/stale rows, actual committed count; no fictitious lottery outcome |
| OA-OUT-012 | admission_enrollments + M06/M05 | Actual committed link + separate provisioning status; no fabricated account success |
| OA-OUT-013 | admission_tracking_tokens | Issued/expiry/revoked status; masked reference; never hash/plaintext in admin lists |
| OA-OUT-014 | Token service and audit | Revoked old credential; one-time replacement to verified intended recipient only |
| OA-OUT-015 | admission_applications | COUNT DISTINCT app ID by current canonical status, ONLINE and same filters |
| OA-OUT-016 | admission_enrollments + applications | COUNT DISTINCT unreversed canonical confirmations; separate selected vs confirmed |
| OA-OUT-017 | Canonical shared dataset | Session/date/class/status/source; allowlisted identity columns only; correct scope |
| OA-OUT-018 | M12/M06/M10 | Physical=max(0,C−O); reservation-aware=max(0,C−O−R); quota=max(0,S−A−Rs); effective=min(last two) |

## Logical ERD (baseline and shared canonical refs; proposed extensions in object register)
```mermaid
erDiagram
admission_sessions ||--o{ admission_applications : session
admission_sessions ||--o{ admission_class_capacity : quota
admission_applications ||--|| admission_application_profiles : snapshot
admission_applications ||--o{ admission_application_guardians : contacts
admission_applications ||--o{ admission_documents : private
admission_applications ||--o{ admission_tracking_tokens : credentials
admission_applications ||--o{ admission_reviews : evidence
admission_applications ||--o{ admission_placement_plans : reviewed
admission_applications ||--o{ admission_seat_reservations : hold
admission_applications ||--o{ admission_decisions : decisions
admission_applications ||--o| admission_enrollments : canonical
student_enrollments ||--o| admission_enrollments : link
class_sections ||--o{ admission_class_capacity : quota
```

## Constraint and index candidates
- Existing shared admission sequence, application_no and operation uniqueness: do not duplicate indexes.
- Candidate admission_applications(school_id,session_id,source,status,submitted_at,id) for filtered queue; compare real query plan to M10 index before adding.
- Token hash unique index supports exact lookup; candidate (application_id,revoked_at,expires_at) for invalidation/expiry. No token hash in export or logging.
- Existing M10 application/review/hold/enrollment FK and uniqueness indexes reused; no duplicate counter tables. Private duplicate search and retention design remain STEP00.06.

## Transaction / migration sequencing
Submit: trusted school/session context → public request/resource validation → stage private media → canonical operation lock and session validation → M10 application sequence + snapshot + declaration evidence + token hash + safe audit/outbox in a single DB transaction. Media promotion must be idempotent and protected; orphan cleanup does not delete committed media. Public secret is returned once after commit; lost response requires verified recovery, not automatic plaintext replay. Correction: verified session → application lock/current revision → check permitted fields → atomically replace snapshot references, increment revision and invalidate affected reviews/hold; follow B-11 order before section/quota/reservation locks. Tracking: validate hash, expiration and revocation, issue scoped protected session; no app data before authentication. Reissue: office security guard → application → token rows; revoke old credential and sessions atomically before issuing new secret. Office conversion/reversal delegate B-10–B-14; M06 owns enrollment and roll; M05 provisioning separate. No applicant can call approval or conversion endpoint.

All DB proposals reviewed during STEP00.06. Phase01 foundations precede migration; M12 Phase03 academic masters precede Phase04 student/staff and Phase05 admission implementation; M13 Phase03 curriculum; M20 exam FK link staged until exam implementation. No DDL or migrations in Phase00.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 database authority and token constraints
M10-08 baseline AD-DB-001–008 and accepted AD-SC-001–010 are authoritative for all shared columns, FK targets, nullability, constraints, indexes and revision fields. This module does not add or redefine those shared objects. In particular AD-SC-003 draft submitted_at NULL until submission and source immutable; admission medium conditional for ONLINE but resolved before placement, manual rule remains M10. Do not use R1 shorthand to override exact M10 definition.

| Table | Column | Type | Null/default | Target / enforcement |
|---|---|---|---|---|
| admission_tracking_tokens | application_id | UUID | NOT NULL | admission_applications.id; same-school protected FK |
| admission_tracking_tokens | token_hash | VARCHAR(128) | NOT NULL | UNIQUE; server-derived hash only |
| admission_tracking_tokens | expires_at | TIMESTAMPTZ | NOT NULL | policy-derived, no fake default |
| admission_tracking_tokens | revoked_at | TIMESTAMPTZ | NULL | set once on revoke/reissue; never un-revoke |
Index candidates: U(token_hash), (school_id,application_id,revoked_at,expires_at); do not encode time-varying now() in a unique predicate. Enforce one currently usable credential via app lock and revoke/replace transaction; actual session invalidation strategy and hash algorithm in security implementation. Shared PK/audit columns from Master. Proposed declaration evidence reuse before new table (OA-D05).
