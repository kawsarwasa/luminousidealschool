# M11-04 — Input Specification | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

R=required, O=optional, C=conditional, A=automatic/server controlled. Conditional fields are required only when their documented applicability is satisfied. A fields never accepted as authoritative client input. Logical types do not authorize migrations.

## Input register
| Input ID | Page(s) | Label | Type | R/O/C/A | Storage or command | Validation | Authority / source | Default |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OA-IN-001 | P01,P02 | Session | UUID FK | R | admission_applications.session_id | M10 open published session; local date within window; current year | Public choice | — |
| OA-IN-002 | P02 | Class | UUID FK | R | admission_applications.applied_class_id | M12 valid offered class for session | Public choice | — |
| OA-IN-003 | P02 | Medium | UUID FK | C | admission_applications.medium_id | Explicit required if policy/choice requires; no implicit default; resolve before placement | Public choice | — |
| OA-IN-004 | P02 | Shift preference | UUID FK | C | admission_applications.shift_id | Applicable to offered combination; preference not guaranteed placement | Public choice | — |
| OA-IN-005 | P02,P05 | Student name বাংলা | VARCHAR(200) | R | admission_application_profiles.name_bn | Trim; M06 canonical name validator; nonempty | Applicant | — |
| OA-IN-006 | P02,P05 | Student name English | VARCHAR(200) | R | admission_application_profiles.name_en | Trim; M06 canonical name validator; nonempty | Applicant | — |
| OA-IN-007 | P02,P05 | Date of birth | DATE | R | admission_application_profiles.dob | Valid calendar date; not future; school eligibility policy separate | Applicant | — |
| OA-IN-008 | P02,P05 | Gender | VARCHAR(20) | R | admission_application_profiles.gender | Approved M06 vocabulary only | Applicant | — |
| OA-IN-009 | P02,P05 | Birth registration number | VARCHAR(32) | C | admission_application_profiles.birth_registration_no | M06 protected text normalization; applicable policy; do not infer official validity | Applicant private | NULL |
| OA-IN-010 | P02,P05 | Student photo | UUID media FK | C | admission_application_profiles.photo_id | Approved file policy; private; belongs to staging context | Applicant private | NULL |
| OA-IN-011 | P02,P05 | Present address | TEXT | R | admission_application_profiles.present_address | Nonblank; length and sanitization policy; no public display | Applicant private | — |
| OA-IN-012 | P02,P05 | Permanent address | TEXT | O | admission_application_profiles.permanent_address | Explicit supplied value; no automatic copy without user selection | Applicant private | NULL |
| OA-IN-013 | P02,P05 | Previous school | VARCHAR(200) | O | admission_application_profiles.previous_school | Trim; free text, not auto-match | Applicant | NULL |
| OA-IN-014 | P02,P05 | Guardian name | VARCHAR(200) | R | admission_application_guardians.name | M06 validator; nonblank | Applicant private | — |
| OA-IN-015 | P02,P05 | Guardian relationship | VARCHAR(30) | R | admission_application_guardians.relationship | Approved relationship vocabulary; no inferred legal authority | Applicant private | — |
| OA-IN-016 | P02,P05 | Primary guardian phone | VARCHAR(32) | R | admission_application_guardians.phone | M06 normalized text; required for primary; not proof of identity | Applicant private | — |
| OA-IN-017 | P02,P05 | Primary contact flag | BOOLEAN | R | admission_application_guardians.is_primary | Exactly one explicitly designated primary | Applicant | — |
| OA-IN-018 | P02,P05 | Emergency phone | VARCHAR(32) | C | admission_application_guardians.emergency_phone | Accepted R3 AD-SC-004; separate from primary phone | Applicant private | NULL |
| OA-IN-019 | P02,P05 | Guardian occupation | VARCHAR(120) | O | admission_application_guardians.occupation | Trim; no public display | Applicant private | NULL |
| OA-IN-020 | P02,P05 | Document type | VARCHAR(40) | C | admission_documents.document_type | Required by approved session checklist; valid enum/config reference | Applicant | — |
| OA-IN-021 | P02,P05 | Document upload | UUID media FK | C | admission_documents.file_id | Private validated staged object; correct type; size policy | Applicant private | — |
| OA-IN-022 | P02,P05 | Declaration accepted | BOOLEAN | R | admission_applications.declaration_accepted | Explicit true for submission; never prechecked | Applicant | false |
| OA-IN-023 | P02,P05 | Declaration version | VARCHAR(80) | R | Proposed admission_public_submission_evidence.declaration_version_ref | Server resolves currently displayed approved M02 revision; stale version requires redisplay | Server | — |
| OA-IN-024 | P02,P05 | Operation key | UUID | R | M10/shared operation receipt | Server-issued nonce; same context and fingerprint; no client-controlled identity | Server | — |
| OA-IN-025 | P03,P04,P07 | Application reference | VARCHAR(40) | R | admission_applications.application_no | ADM sequence from B-12; reference alone never authenticates | Server / tracking input | — |
| OA-IN-026 | P03,P04 | Tracking secret | Secret text | R | admission_tracking_tokens.token_hash (hash only) | High entropy; exact comparison through protected verifier; no URL/log/analytics | Credential | — |
| OA-IN-027 | P07 | Tracking expiration | TIMESTAMPTZ | A | admission_tracking_tokens.expires_at | Server policy; do not silently extend | Server | — |
| OA-IN-028 | P05,P06 | Application revision | BIGINT | A | admission_applications.revision | Current revision under lock; stale rejected | Server | 1 |
| OA-IN-029 | P05 | Correction reason/reference | UUID | A | admission_reviews.id | Current authorized correction context; no arbitrary free edits | Server | — |
| OA-IN-030 | P06 | Selection result | VARCHAR(30) | C | admission_decisions.decision | Existing approved transition; school-specific selection policy | Office | — |
| OA-IN-031 | P06 | Selection batch file | Private file | C | Shared import staging; no new selection master | Preview, matching unique reference, scope, revision, row errors | Office | — |
| OA-IN-032 | P06,P07 | Review/reissue reason | VARCHAR(1000) | C | admission_reviews.reason / protected audit | Required for exceptional reissue/revoke; evidence restricted | Office | — |
| OA-IN-033 | P06,P08 | Session filter | UUID FK | C | Query only | Authorized session, no writes | Office | — |
| OA-IN-034 | P06,P08 | Status filter | Enum | O | Query only | Canonical status; empty means all authorized | Office | — |
| OA-IN-035 | P06,P08 | Date from | DATE | O | Query only | Valid date; use stated submitted date context | Office | — |
| OA-IN-036 | P06,P08 | Date to | DATE | O | Query only | >= date from; inclusive local date | Office | — |
| OA-IN-037 | P06,P08 | Search | TEXT | O | Query only | Allowlisted normalized reference/name; private matching restricted | Office | — |
| OA-IN-038 | P06,P08 | Page size | INTEGER | O | Query only | 10/25/50; authorized stable order | Office | 25 |
| OA-IN-039 | P08 | Export format | Enum | C | Shared report request | PDF/Excel only, permission checked on generation/download | Office | — |
| OA-IN-040 | P02,P03,P06 | Source | VARCHAR(12) | A | admission_applications.source | Server hardcodes ONLINE; immutable | Server | ONLINE |
| OA-IN-041 | P03,P06 | Submitted timestamp | TIMESTAMPTZ | A | admission_applications.submitted_at | Database clock; not browser clock | Server | — |

## Validation and acceptance
| Field | Required validation/condition | Source authority |
| --- | --- | --- |
| OA-IN-001 | M10 open published session; local date within window; current year | Public choice |
| OA-IN-002 | M12 valid offered class for session | Public choice |
| OA-IN-003 | Explicit required if policy/choice requires; no implicit default; resolve before placement | Public choice |
| OA-IN-004 | Applicable to offered combination; preference not guaranteed placement | Public choice |
| OA-IN-005 | Trim; M06 canonical name validator; nonempty | Applicant |
| OA-IN-006 | Trim; M06 canonical name validator; nonempty | Applicant |
| OA-IN-007 | Valid calendar date; not future; school eligibility policy separate | Applicant |
| OA-IN-008 | Approved M06 vocabulary only | Applicant |
| OA-IN-009 | M06 protected text normalization; applicable policy; do not infer official validity | Applicant private |
| OA-IN-010 | Approved file policy; private; belongs to staging context | Applicant private |
| OA-IN-011 | Nonblank; length and sanitization policy; no public display | Applicant private |
| OA-IN-012 | Explicit supplied value; no automatic copy without user selection | Applicant private |
| OA-IN-013 | Trim; free text, not auto-match | Applicant |
| OA-IN-014 | M06 validator; nonblank | Applicant private |
| OA-IN-015 | Approved relationship vocabulary; no inferred legal authority | Applicant private |
| OA-IN-016 | M06 normalized text; required for primary; not proof of identity | Applicant private |
| OA-IN-017 | Exactly one explicitly designated primary | Applicant |
| OA-IN-018 | Accepted R3 AD-SC-004; separate from primary phone | Applicant private |
| OA-IN-019 | Trim; no public display | Applicant private |
| OA-IN-020 | Required by approved session checklist; valid enum/config reference | Applicant |
| OA-IN-021 | Private validated staged object; correct type; size policy | Applicant private |
| OA-IN-022 | Explicit true for submission; never prechecked | Applicant |
| OA-IN-023 | Server resolves currently displayed approved M02 revision; stale version requires redisplay | Server |
| OA-IN-024 | Server-issued nonce; same context and fingerprint; no client-controlled identity | Server |
| OA-IN-025 | ADM sequence from B-12; reference alone never authenticates | Server / tracking input |
| OA-IN-026 | High entropy; exact comparison through protected verifier; no URL/log/analytics | Credential |
| OA-IN-027 | Server policy; do not silently extend | Server |
| OA-IN-028 | Current revision under lock; stale rejected | Server |
| OA-IN-029 | Current authorized correction context; no arbitrary free edits | Server |
| OA-IN-030 | Existing approved transition; school-specific selection policy | Office |
| OA-IN-031 | Preview, matching unique reference, scope, revision, row errors | Office |
| OA-IN-032 | Required for exceptional reissue/revoke; evidence restricted | Office |
| OA-IN-033 | Authorized session, no writes | Office |
| OA-IN-034 | Canonical status; empty means all authorized | Office |
| OA-IN-035 | Valid date; use stated submitted date context | Office |
| OA-IN-036 | >= date from; inclusive local date | Office |
| OA-IN-037 | Allowlisted normalized reference/name; private matching restricted | Office |
| OA-IN-038 | 10/25/50; authorized stable order | Office |
| OA-IN-039 | PDF/Excel only, permission checked on generation/download | Office |
| OA-IN-040 | Server hardcodes ONLINE; immutable | Server |
| OA-IN-041 | Database clock; not browser clock | Server |

Server validates complete snapshot and dependency context before writes; exact payload/API schemas, institution-specific configuration limits and modal-specific field grouping remain verification findings.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.

## Correction applicability — controlling clarification
OA-IN-005–021 are reusable on OA-P05 only when explicitly included in the exact current-revision office correction allowlist; required/conditional rules are re-evaluated on the complete candidate snapshot, not treated as a requirement to re-enter all fields. Existing values outside the allowed set remain server-controlled. Never accept applicant changes to source, decision, seat, placement, student identity link or review evidence. P05 has no free edit of an approved/confirmed application.


## R2 input trust and correction boundary
- OA-IN-025/026: reference is an identifier, not proof; secret only in verified POST request body. The stored hash is a server-derived value, never a client-editable field. OA-IN-040 source and OA-IN-041 submitted time are server-only; reject any attempt to override.
- OA-IN-023 declaration version is an untrusted submitted assertion; validate against current approved M02 publication and bind to accepted fingerprint. No matching version = reload declaration. OA-IN-024 operation key must be scoped to trusted application/session and normalized request; same key/different fingerprint = CONFLICT.
- OA-IN-029 is a returned-request reference, not authority; resolve exact current review, app and revision. Effective correction mask is intersection of P05 allowlist and reviewed mask. No mass-assignment; reject unexpected keys. Material change invalidates affected review/hold via canonical M10 workflow.
- OA-IN-027 expiry is derived from policy for initial issue; office cannot extend beyond approved policy. Required resource/expiry policy missing => SOURCE_UNAVAILABLE before enabling public mutation.
