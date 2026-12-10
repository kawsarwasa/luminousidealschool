# M10-04 — Input Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

R required, O optional, C conditional; repeating row requiredness applies only within entered rows. All types/limits beyond explicit master baseline are proposed; M06 reused values retain accepted requirements. Server validates, client feedback not sole enforcement.

## Baseline logical fields
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| AD-IN-001 | Admission session | FK | R | admission_applications.session_id | P04 | Valid open session and school |
| AD-IN-002 | Admission date | date | R | Proposed reviewed conversion input; students.admission_date for new student | P04,P08 | Valid policy date; existing student original admission date preserved |
| AD-IN-003 | Bangla name | text | R | admission_application_profiles.name_bn | P04 | M06 ST-001 max200 |
| AD-IN-004 | English name | text | R | admission_application_profiles.name_en | P04 | M06 ST-002 max200 |
| AD-IN-005 | DOB | date | R | admission_application_profiles.dob | P04 | M06 ST-003 valid, not future |
| AD-IN-006 | Birth registration | text | C | admission_application_profiles.birth_registration_no | P04 | M06 ST-004 max32 normalization pending |
| AD-IN-007 | Gender | select | R | admission_application_profiles.gender | P04 | M06 ST-005 registry pending |
| AD-IN-008 | Blood group | select | O | admission_application_profiles.blood_group | P04 | M06 ST-006 approved values |
| AD-IN-009 | Religion | select | O | admission_application_profiles.religion | P04 | M06 ST-007 no fabricated default |
| AD-IN-010 | Photo | image | O/C | admission_application_profiles.photo_id | P04 | M06 ST-008 validated private image max5MB |
| AD-IN-011 | Father name | text | C | admission_application_guardians.name with father relation | P04 | M06 ST-009 conditional |
| AD-IN-012 | Father occupation | text | O | admission_application_guardians.occupation | P04 | M06 ST-010 max120 |
| AD-IN-013 | Mother name | text | C | admission_application_guardians.name with mother relation | P04 | M06 ST-011 conditional |
| AD-IN-014 | Mother occupation | text | O | admission_application_guardians.occupation | P04 | M06 ST-012 max120 |
| AD-IN-015 | Guardian phone | text | R primary | admission_application_guardians.phone | P04 | M06 ST-013 valid max32 text |
| AD-IN-016 | Present address | textarea | R | admission_application_profiles.present_address | P04 | M06 ST-014 required max2000 |
| AD-IN-017 | Permanent address | textarea | O | admission_application_profiles.permanent_address | P04 | M06 ST-015 max2000 |
| AD-IN-018 | Guardian name | text | R | admission_application_guardians.name | P04 | M06 ST-021 required max200 |
| AD-IN-019 | Relationship | select | R | admission_application_guardians.relationship | P04 | M06 ST-022 approved registry |
| AD-IN-020 | Emergency contact | text | O | Proposed admission_application_guardians.emergency_phone | P04 | M06 ST-023 student-specific; do not overwrite guardian master |
| AD-IN-021 | Applied class | FK | R | admission_applications.applied_class_id | P04 | M06 class master/M12 valid session context |
| AD-IN-022 | Applied medium | FK | R | admission_applications.medium_id | P04 | Master M10 requires medium despite nullable shared baseline; enforce manual applicability |
| AD-IN-023 | Applied shift | FK | C | admission_applications.shift_id | P04 | Only configured applicable shift |
| AD-IN-024 | Applied section | FK | C | Proposed preference or resolved target context | P04,P08 | M12 valid; preference not final placement |
| AD-IN-025 | Applied group | FK | C | Proposed preference or resolved target context | P04,P08 | Only applicable group |
| AD-IN-026 | Optional subject | FK | C | Proposed reviewed assignment selection | P04,P08 | M12 valid combination; M06 final assignment |
| AD-IN-027 | Roll | integer | C/A | M06 student_enrollments.roll_no on conversion | P08 | Positive int <=2147483647; provisional until commit |
| AD-IN-028 | Previous school | text | O | admission_application_profiles.previous_school | P04 | M06 ST-020 max200 |
| AD-IN-029 | Documents | file | O/C | admission_documents.file_id | P04,P05 | Private PDF/JPEG/PNG max10MB/file; required by approved policy only |
| AD-IN-030 | Decision | select | R | admission_decisions.decision | P07 | Authorized approve/reject, exact selection policy pending |
| AD-IN-031 | Remarks | textarea | O | admission_decisions.remarks | P07 | Private max1000 proposed; reason conditional |

## Additional controls
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| AD-X-001 | Session academic year | FK | R | admission_sessions.academic_year_id | P02 | Valid M04 year |
| AD-X-002 | Session title | text | R | admission_sessions.title | P02 | Nonblank max160; unique year/title |
| AD-X-003 | Session start | date | R | admission_sessions.start_date | P02 | Valid date |
| AD-X-004 | Session end | date | R | admission_sessions.end_date | P02 | >= start |
| AD-X-005 | Session state | select | C | admission_sessions.status | P02 | B-10: draft→open→closed→finalized; authorized cancel/reopen only within defined guards; no arbitrary status write |
| AD-X-006 | Capacity class-section | FK | R | admission_class_capacity.class_section_id | P03 | Year matches session, M12 applicable |
| AD-X-007 | Session seat limit | integer | R | admission_class_capacity.seat_limit | P03 | >=0; revalidate existing committed/reserved usage |
| AD-X-008 | Primary guardian | bool | R primary | admission_application_guardians.is_primary | P04 | Exactly one current primary before conversion |
| AD-X-009 | Emergency designation | bool | O | admission_application_guardians.is_emergency_contact | P04 | Student-specific contact context |
| AD-X-010 | Declaration acknowledgement | bool | C | admission_applications.declaration_accepted | P04 | Office workflow semantics pending; online M11 separate |
| AD-X-011 | Document type | select | C | admission_documents.document_type | P04,P05 | Approved type max40 |
| AD-X-012 | Document verification result | select | C | Proposed verification metadata / review record | P05 | Evidence/actor/date; cannot infer from upload |
| AD-X-013 | Existing student candidate | FK | C | admission_applications.existing_student_id | P06 | Verified same-school M06 ID, no auto merge |
| AD-X-014 | Duplicate review decision | select | C | Proposed review record linked to reviewed revision | P06 | Evidence-bound, changes invalidate |
| AD-X-015 | Review/change reason | textarea | C | Applicable decision/review/audit | P05,P06,P07,P08 | Required where applicable, max1000 proposed |
| AD-X-016 | Target class-section | FK | R conversion | M06 enrollment and proposed reviewed placement record | P08 | Session/year/class/medium/group compatibility |
| AD-X-017 | Roll mode | select | C | transient reviewed request | P08 | Manual/auto per M06 |
| AD-X-018 | Effective enrollment date | date | R conversion | M06 student_enrollments.effective_from | P08 | Valid year, no overlapping placement |
| AD-X-019 | Reservation reference | UUID | C | Proposed admission_seat_reservations.id | P08 | B-11: owned approved-revision unconsumed unexpired hold; expired hold gives no entitlement; final allocation rechecks both capacity limits |
| AD-X-020 | Confirmation | bool | C | transient protected context | P08,P09 | Not authorization; revalidate on server |
| AD-X-021 | Report format | select | C | transient | P10 | PDF/XLSX/print as applicable |

## Filter controls
| ID | Control | Pages | Validation/source |
| --- | --- | --- | --- |
| AD-FLT-001 | Search | P01,P10 | Application ID/name; scoped, max200 |
| AD-FLT-002 | Session | P01,P03,P10 | Authorized session |
| AD-FLT-003 | Academic year | P01,P02,P10 | M04 explicit year |
| AD-FLT-004 | Source | P01,P10 | MANUAL/ONLINE shared; M11 readiness distinct |
| AD-FLT-005 | Applied class | P01,P10 | M12 class |
| AD-FLT-006 | Medium | P01,P03,P10 | M04/M12 |
| AD-FLT-007 | Shift/section/group | P03,P08,P10 | Applicable academic context, reset dependent fields |
| AD-FLT-008 | Application status | P01,P10 | Distinct submitted/review/approved/rejected/confirmed; exact enum pending |
| AD-FLT-009 | Date range | P01,P10 | Submitted/decision/confirmation date explicitly distinguished |
| AD-FLT-010 | Application reference | P05,P06,P07,P08,P09 | Trusted authorized application |
| AD-FLT-011 | Report type | P10 | Approved registry |
| AD-FLT-012 | Pagination/sort | P01,P02,P03,P10 | Default25, stable sort |

## Automatic protected fields
| ID | Control | Pages | Source |
| --- | --- | --- | --- |
| AD-A-001 | Institution/actor | All | Trusted M05 context |
| AD-A-002 | Application ID/number | P04,P05 | Server allocated, immutable after commit |
| AD-A-003 | Source | P04 | MANUAL server-side, not client switch |
| AD-A-004 | Submitted date | P05 | Server timestamp |
| AD-A-005 | Reviewed revision/fingerprint | P05,P06,P07,P08 | Protected proposed storage; changed input invalidates review |
| AD-A-006 | Academic context | P03,P04,P08 | M04/M12 resolved year/class-section/subject references |
| AD-A-007 | Physical occupancy | P03,P08 | M06 effective active enrollment count |
| AD-A-008 | Session usage | P03,P08 | admission_enrollments and valid reservations; B-13: count unreversed confirmed conversions; release only on successful reversal |
| AD-A-009 | Available seats | P03,P08 | min of remaining physical and session quota under locks |
| AD-A-010 | Proposed roll | P08 | M06 historical reservation; not committed yet |
| AD-A-011 | Canonical converted link | P09 | admission_enrollments and M06 refs only after commit |
| AD-A-012 | Account outcome | P09 | M05 actual provisioning/activation state |
| AD-A-013 | Audit decision metadata | P05,P07 | Trusted actor/time/revision |

## Validation test register
| Test ID | Field | Expected |
| --- | --- | --- |
| AD-IT-001 | AD-IN-001 | Valid open session and school; invalid/unauthorized submission fails without partial mutation |
| AD-IT-002 | AD-IN-002 | Valid policy date; existing student original admission date preserved; invalid/unauthorized submission fails without partial mutation |
| AD-IT-003 | AD-IN-003 | M06 ST-001 max200; invalid/unauthorized submission fails without partial mutation |
| AD-IT-004 | AD-IN-004 | M06 ST-002 max200; invalid/unauthorized submission fails without partial mutation |
| AD-IT-005 | AD-IN-005 | M06 ST-003 valid, not future; invalid/unauthorized submission fails without partial mutation |
| AD-IT-006 | AD-IN-006 | M06 ST-004 max32 normalization pending; invalid/unauthorized submission fails without partial mutation |
| AD-IT-007 | AD-IN-007 | M06 ST-005 registry pending; invalid/unauthorized submission fails without partial mutation |
| AD-IT-008 | AD-IN-008 | M06 ST-006 approved values; invalid/unauthorized submission fails without partial mutation |
| AD-IT-009 | AD-IN-009 | M06 ST-007 no fabricated default; invalid/unauthorized submission fails without partial mutation |
| AD-IT-010 | AD-IN-010 | M06 ST-008 validated private image max5MB; invalid/unauthorized submission fails without partial mutation |
| AD-IT-011 | AD-IN-011 | M06 ST-009 conditional; invalid/unauthorized submission fails without partial mutation |
| AD-IT-012 | AD-IN-012 | M06 ST-010 max120; invalid/unauthorized submission fails without partial mutation |
| AD-IT-013 | AD-IN-013 | M06 ST-011 conditional; invalid/unauthorized submission fails without partial mutation |
| AD-IT-014 | AD-IN-014 | M06 ST-012 max120; invalid/unauthorized submission fails without partial mutation |
| AD-IT-015 | AD-IN-015 | M06 ST-013 valid max32 text; invalid/unauthorized submission fails without partial mutation |
| AD-IT-016 | AD-IN-016 | M06 ST-014 required max2000; invalid/unauthorized submission fails without partial mutation |
| AD-IT-017 | AD-IN-017 | M06 ST-015 max2000; invalid/unauthorized submission fails without partial mutation |
| AD-IT-018 | AD-IN-018 | M06 ST-021 required max200; invalid/unauthorized submission fails without partial mutation |
| AD-IT-019 | AD-IN-019 | M06 ST-022 approved registry; invalid/unauthorized submission fails without partial mutation |
| AD-IT-020 | AD-IN-020 | M06 ST-023 student-specific; do not overwrite guardian master; invalid/unauthorized submission fails without partial mutation |
| AD-IT-021 | AD-IN-021 | M06 class master/M12 valid session context; invalid/unauthorized submission fails without partial mutation |
| AD-IT-022 | AD-IN-022 | Master M10 requires medium despite nullable shared baseline; enforce manual applicability; invalid/unauthorized submission fails without partial mutation |
| AD-IT-023 | AD-IN-023 | Only configured applicable shift; invalid/unauthorized submission fails without partial mutation |
| AD-IT-024 | AD-IN-024 | M12 valid; preference not final placement; invalid/unauthorized submission fails without partial mutation |
| AD-IT-025 | AD-IN-025 | Only applicable group; invalid/unauthorized submission fails without partial mutation |
| AD-IT-026 | AD-IN-026 | M12 valid combination; M06 final assignment; invalid/unauthorized submission fails without partial mutation |
| AD-IT-027 | AD-IN-027 | Positive int <=2147483647; provisional until commit; invalid/unauthorized submission fails without partial mutation |
| AD-IT-028 | AD-IN-028 | M06 ST-020 max200; invalid/unauthorized submission fails without partial mutation |
| AD-IT-029 | AD-IN-029 | Private PDF/JPEG/PNG max10MB/file; required by approved policy only; invalid/unauthorized submission fails without partial mutation |
| AD-IT-030 | AD-IN-030 | Authorized approve/reject, exact selection policy pending; invalid/unauthorized submission fails without partial mutation |
| AD-IT-031 | AD-IN-031 | Private max1000 proposed; reason conditional; invalid/unauthorized submission fails without partial mutation |
| AD-IT-032 | AD-X-001 | Valid M04 year; invalid/unauthorized submission fails without partial mutation |
| AD-IT-033 | AD-X-002 | Nonblank max160; unique year/title; invalid/unauthorized submission fails without partial mutation |
| AD-IT-034 | AD-X-003 | Valid date; invalid/unauthorized submission fails without partial mutation |
| AD-IT-035 | AD-X-004 | >= start; invalid/unauthorized submission fails without partial mutation |
| AD-IT-036 | AD-X-005 | B-10: draft→open→closed→finalized; authorized cancel/reopen only within defined guards; no arbitrary status write; invalid/unauthorized submission fails without partial mutation |
| AD-IT-037 | AD-X-006 | Year matches session, M12 applicable; invalid/unauthorized submission fails without partial mutation |
| AD-IT-038 | AD-X-007 | >=0; revalidate existing committed/reserved usage; invalid/unauthorized submission fails without partial mutation |
| AD-IT-039 | AD-X-008 | Exactly one current primary before conversion; invalid/unauthorized submission fails without partial mutation |
| AD-IT-040 | AD-X-009 | Student-specific contact context; invalid/unauthorized submission fails without partial mutation |
| AD-IT-041 | AD-X-010 | Office workflow semantics pending; online M11 separate; invalid/unauthorized submission fails without partial mutation |
| AD-IT-042 | AD-X-011 | Approved type max40; invalid/unauthorized submission fails without partial mutation |
| AD-IT-043 | AD-X-012 | Evidence/actor/date; cannot infer from upload; invalid/unauthorized submission fails without partial mutation |
| AD-IT-044 | AD-X-013 | Verified same-school M06 ID, no auto merge; invalid/unauthorized submission fails without partial mutation |
| AD-IT-045 | AD-X-014 | Evidence-bound, changes invalidate; invalid/unauthorized submission fails without partial mutation |
| AD-IT-046 | AD-X-015 | Required where applicable, max1000 proposed; invalid/unauthorized submission fails without partial mutation |
| AD-IT-047 | AD-X-016 | Session/year/class/medium/group compatibility; invalid/unauthorized submission fails without partial mutation |
| AD-IT-048 | AD-X-017 | Manual/auto per M06; invalid/unauthorized submission fails without partial mutation |
| AD-IT-049 | AD-X-018 | Valid year, no overlapping placement; invalid/unauthorized submission fails without partial mutation |
| AD-IT-050 | AD-X-019 | B-11: owned approved-revision unconsumed unexpired hold; expired hold gives no entitlement; final allocation rechecks both capacity limits; invalid/unauthorized submission fails without partial mutation |
| AD-IT-051 | AD-X-020 | Not authorization; revalidate on server; invalid/unauthorized submission fails without partial mutation |
| AD-IT-052 | AD-X-021 | PDF/XLSX/print as applicable; invalid/unauthorized submission fails without partial mutation |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 supplemental control register
| ID | Field | Type | Applicability | Storage | Pages | Validation | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD-NX-001 | Application revision | BIGINT | A | admission_applications.revision | P04,P05,P06,P07,P08 | Positive; expected revision must match | B-12 |
| AD-NX-002 | Review evidence reference | UUID | C | admission_reviews.evidence_file_id | P05,P06 | Private, verified same school | B-12 |
| AD-NX-003 | Placement plan reference | UUID | A | admission_placement_plans.id | P08 | Exact reviewed revision, fingerprint | B-12 |
| AD-NX-004 | Hold expiry | TIMESTAMPTZ | A | admission_seat_reservations.expires_at | P08 | Server clock; no client override | B-11 |
| AD-NX-005 | Reversal reason/evidence | text/file | C | admission_decisions / protected review evidence | P09 | Mandatory for reversal; M05 authority, dependency review | B-13 |
| AD-NX-006 | Decision operation reference | UUID | A | admission_decisions.operation_reference | P07,P09 | Server operation, canonical idempotency | B-13 |

## R2 full field-to-section-to-storage register
| Input/control ID | Field | Section placement | Storage/handling | Validation/source |
| --- | --- | --- | --- | --- |
| AD-IN-001 | Admission session | AD-P04-S01 | admission_applications.session_id | Valid open session and school |
| AD-IN-002 | Admission date | AD-P04-S04, AD-P08-S02 | Proposed reviewed conversion input; students.admission_date for new student | Valid policy date; existing student original admission date preserved |
| AD-IN-003 | Bangla name | AD-P04-S02 | admission_application_profiles.name_bn | M06 ST-001 max200 |
| AD-IN-004 | English name | AD-P04-S02 | admission_application_profiles.name_en | M06 ST-002 max200 |
| AD-IN-005 | DOB | AD-P04-S02 | admission_application_profiles.dob | M06 ST-003 valid, not future |
| AD-IN-006 | Birth registration | AD-P04-S02 | admission_application_profiles.birth_registration_no | M06 ST-004 max32 normalization pending |
| AD-IN-007 | Gender | AD-P04-S02 | admission_application_profiles.gender | M06 ST-005 registry pending |
| AD-IN-008 | Blood group | AD-P04-S02 | admission_application_profiles.blood_group | M06 ST-006 approved values |
| AD-IN-009 | Religion | AD-P04-S02 | admission_application_profiles.religion | M06 ST-007 no fabricated default |
| AD-IN-010 | Photo | AD-P04-S02 | admission_application_profiles.photo_id | M06 ST-008 validated private image max5MB |
| AD-IN-011 | Father name | AD-P04-S03 | admission_application_guardians.name with father relation | M06 ST-009 conditional |
| AD-IN-012 | Father occupation | AD-P04-S03 | admission_application_guardians.occupation | M06 ST-010 max120 |
| AD-IN-013 | Mother name | AD-P04-S03 | admission_application_guardians.name with mother relation | M06 ST-011 conditional |
| AD-IN-014 | Mother occupation | AD-P04-S03 | admission_application_guardians.occupation | M06 ST-012 max120 |
| AD-IN-015 | Guardian phone | AD-P04-S03 | admission_application_guardians.phone | M06 ST-013 valid max32 text |
| AD-IN-016 | Present address | AD-P04-S02 | admission_application_profiles.present_address | M06 ST-014 required max2000 |
| AD-IN-017 | Permanent address | AD-P04-S02 | admission_application_profiles.permanent_address | M06 ST-015 max2000 |
| AD-IN-018 | Guardian name | AD-P04-S03 | admission_application_guardians.name | M06 ST-021 required max200 |
| AD-IN-019 | Relationship | AD-P04-S03 | admission_application_guardians.relationship | M06 ST-022 approved registry |
| AD-IN-020 | Emergency contact | AD-P04-S03 | Proposed admission_application_guardians.emergency_phone | M06 ST-023 student-specific; do not overwrite guardian master |
| AD-IN-021 | Applied class | AD-P04-S04 | admission_applications.applied_class_id | M06 class master/M12 valid session context |
| AD-IN-022 | Applied medium | AD-P04-S04 | admission_applications.medium_id | Master M10 requires medium despite nullable shared baseline; enforce manual applicability |
| AD-IN-023 | Applied shift | AD-P04-S04 | admission_applications.shift_id | Only configured applicable shift |
| AD-IN-024 | Applied section | AD-P04-S04, AD-P08-S02 | Proposed preference or resolved target context | M12 valid; preference not final placement |
| AD-IN-025 | Applied group | AD-P04-S04, AD-P08-S02 | Proposed preference or resolved target context | Only applicable group |
| AD-IN-026 | Optional subject | AD-P04-S04, AD-P08-S04 | Proposed reviewed assignment selection | M12 valid combination; M06 final assignment |
| AD-IN-027 | Roll | AD-P08-S04 | M06 student_enrollments.roll_no on conversion | Positive int <=2147483647; provisional until commit |
| AD-IN-028 | Previous school | AD-P04-S02 | admission_application_profiles.previous_school | M06 ST-020 max200 |
| AD-IN-029 | Documents | AD-P04-S05, AD-P05-S03 | admission_documents.file_id | Private PDF/JPEG/PNG max10MB/file; required by approved policy only |
| AD-IN-030 | Decision | AD-P07-S03 | admission_decisions.decision | Authorized approve/reject, exact selection policy pending |
| AD-IN-031 | Remarks | AD-P07-S03 | admission_decisions.remarks | Private max1000 proposed; reason conditional |
| AD-X-001 | Session academic year | AD-P02-S03 | admission_sessions.academic_year_id | Valid M04 year |
| AD-X-002 | Session title | AD-P02-S03 | admission_sessions.title | Nonblank max160; unique year/title |
| AD-X-003 | Session start | AD-P02-S03 | admission_sessions.start_date | Valid date |
| AD-X-004 | Session end | AD-P02-S03 | admission_sessions.end_date | >= start |
| AD-X-005 | Session state | AD-P02-S03 | admission_sessions.status | B-10: draft→open→closed→finalized; authorized cancel/reopen only within defined guards; no arbitrary status write |
| AD-X-006 | Capacity class-section | AD-P03-S03 | admission_class_capacity.class_section_id | Year matches session, M12 applicable |
| AD-X-007 | Session seat limit | AD-P03-S01 | admission_class_capacity.seat_limit | >=0; revalidate existing committed/reserved usage |
| AD-X-008 | Primary guardian | AD-P04-S03 | admission_application_guardians.is_primary | Exactly one current primary before conversion |
| AD-X-009 | Emergency designation | AD-P04-S03 | admission_application_guardians.is_emergency_contact | Student-specific contact context |
| AD-X-010 | Declaration acknowledgement | AD-P04-S04 | admission_applications.declaration_accepted | Office workflow semantics pending; online M11 separate |
| AD-X-011 | Document type | AD-P04-S05, AD-P05-S03 | admission_documents.document_type | Approved type max40 |
| AD-X-012 | Document verification result | AD-P05-S03 | Proposed verification metadata / review record | Evidence/actor/date; cannot infer from upload |
| AD-X-013 | Existing student candidate | AD-P06-S03 | admission_applications.existing_student_id | Verified same-school M06 ID, no auto merge |
| AD-X-014 | Duplicate review decision | AD-P06-S03 | Proposed review record linked to reviewed revision | Evidence-bound, changes invalidate |
| AD-X-015 | Review/change reason | AD-P05-S05, AD-P06-S03, AD-P07-S04, AD-P08-S05 | Applicable decision/review/audit | Required where applicable, max1000 proposed |
| AD-X-016 | Target class-section | AD-P08-S02 | M06 enrollment and proposed reviewed placement record | Session/year/class/medium/group compatibility |
| AD-X-017 | Roll mode | AD-P08-S04 | transient reviewed request | Manual/auto per M06 |
| AD-X-018 | Effective enrollment date | AD-P08-S04 | M06 student_enrollments.effective_from | Valid year, no overlapping placement |
| AD-X-019 | Reservation reference | AD-P08-S03 | Proposed admission_seat_reservations.id | B-11: owned approved-revision unconsumed unexpired hold; expired hold gives no entitlement; final allocation rechecks both capacity limits |
| AD-X-020 | Confirmation | AD-P08-S05, AD-P09-S05 | transient protected context | Not authorization; revalidate on server |
| AD-X-021 | Report format | AD-P10-S04 | transient | PDF/XLSX/print as applicable |
| AD-NX-001 | Application revision | AD-P04-S04, AD-P05-S05, AD-P06-S01, AD-P07-S01, AD-P08-S02 | admission_applications.revision | Positive; expected revision must match |
| AD-NX-002 | Review evidence reference | AD-P05-S03, AD-P06-S03 | admission_reviews.evidence_file_id | Private, verified same school |
| AD-NX-003 | Placement plan reference | AD-P08-S02 | admission_placement_plans.id | Exact reviewed revision, fingerprint |
| AD-NX-004 | Hold expiry | AD-P08-S03 | admission_seat_reservations.expires_at | Server clock; no client override |
| AD-NX-005 | Reversal reason/evidence | AD-P09-S05 | admission_decisions / protected review evidence | Mandatory for reversal; M05 authority, dependency review |
| AD-NX-006 | Decision operation reference | AD-P07-S04, AD-P09-S05 | admission_decisions.operation_reference | Server operation, canonical idempotency |
| AD-FLT-001 | Search | AD-P01-S03, AD-P10-S02 | Transient authorized query | Application ID/name; scoped, max200 |
| AD-FLT-002 | Session | AD-P01-S03, AD-P03-S01, AD-P10-S02 | Transient authorized query | Authorized session |
| AD-FLT-003 | Academic year | AD-P01-S03, AD-P02-S01, AD-P10-S02 | Transient authorized query | M04 explicit year |
| AD-FLT-004 | Source | AD-P01-S03, AD-P10-S02 | Transient authorized query | MANUAL/ONLINE shared; M11 readiness distinct |
| AD-FLT-005 | Applied class | AD-P01-S03, AD-P10-S02 | Transient authorized query | M12 class |
| AD-FLT-006 | Medium | AD-P01-S03, AD-P03-S01, AD-P10-S02 | Transient authorized query | M04/M12 |
| AD-FLT-007 | Shift/section/group | AD-P03-S01, AD-P08-S02, AD-P10-S02 | Transient authorized query | Applicable academic context, reset dependent fields |
| AD-FLT-008 | Application status | AD-P01-S03, AD-P10-S02 | Transient authorized query | Distinct submitted/review/approved/rejected/confirmed; exact enum pending |
| AD-FLT-009 | Date range | AD-P01-S03, AD-P10-S02 | Transient authorized query | Submitted/decision/confirmation date explicitly distinguished |
| AD-FLT-010 | Application reference | AD-P05-S01, AD-P06-S01, AD-P07-S01, AD-P08-S02, AD-P09-S05 | Transient authorized query | Trusted authorized application |
| AD-FLT-011 | Report type | AD-P10-S01 | Transient authorized query | Approved registry |
| AD-FLT-012 | Pagination/sort | AD-P01-S06, AD-P02-S05, AD-P03-S06, AD-P10-S05 | Transient authorized query | Default25, stable sort |
| AD-A-001 | Institution/actor | Shared protected page context (not a visible editable input) | Server-derived / protected | Trusted M05 context |
| AD-A-002 | Application ID/number | AD-P04-S04, AD-P05-S01 | Server-derived / protected | Server allocated, immutable after commit |
| AD-A-003 | Source | AD-P04-S04 | Server-derived / protected | MANUAL server-side, not client switch |
| AD-A-004 | Submitted date | AD-P05-S01 | Server-derived / protected | Server timestamp |
| AD-A-005 | Reviewed revision/fingerprint | AD-P05-S01, AD-P06-S01, AD-P07-S01, AD-P08-S02 | Server-derived / protected | Protected proposed storage; changed input invalidates review |
| AD-A-006 | Academic context | AD-P03-S01, AD-P04-S04, AD-P08-S02 | Server-derived / protected | M04/M12 resolved year/class-section/subject references |
| AD-A-007 | Physical occupancy | AD-P03-S05, AD-P08-S03 | Server-derived / protected | M06 effective active enrollment count |
| AD-A-008 | Session usage | AD-P03-S05, AD-P08-S03 | Server-derived / protected | admission_enrollments and valid reservations; B-13: count unreversed confirmed conversions; release only on successful reversal |
| AD-A-009 | Available seats | AD-P03-S05, AD-P08-S03 | Server-derived / protected | min of remaining physical and session quota under locks |
| AD-A-010 | Proposed roll | AD-P08-S02 | Server-derived / protected | M06 historical reservation; not committed yet |
| AD-A-011 | Canonical converted link | AD-P09-S03 | Server-derived / protected | admission_enrollments and M06 refs only after commit |
| AD-A-012 | Account outcome | AD-P09-S03 | Server-derived / protected | M05 actual provisioning/activation state |
| AD-A-013 | Audit decision metadata | AD-P05-S01, AD-P07-S01 | Server-derived / protected | Trusted actor/time/revision |

## R2 dialog placement
| Dialog | Name | Page | Input IDs | Content | Guard |
| --- | --- | --- | --- | --- | --- |
| AD-MD-001 | Session Editor | P02 | AD-X-001, AD-X-002, AD-X-003, AD-X-004, AD-X-005 | Year,title,dates,status request, impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-002 | Session Capacity Editor | P03 | AD-X-006, AD-X-007 | Class-section, seat limit, physical capacity, reservations | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-003 | Photo/Document Upload | P04,P05 | AD-IN-010, AD-IN-029, AD-X-011 | Private validated file/type/reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-004 | Document Verification | P05 | AD-X-011, AD-X-012, AD-X-015, AD-NX-002 | Document, result, reason, actor/time | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-005 | Duplicate Review | P06 | AD-X-013, AD-X-014, AD-X-015, AD-NX-002 | Candidate student/application, evidence, decision, reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-006 | Approval/Rejection | P07 | AD-IN-030, AD-IN-031, AD-X-015, AD-NX-001, AD-NX-006 | Reviewed revision, decision, remarks, dependency impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-007 | Target Placement | P08 | AD-IN-002, AD-IN-024, AD-IN-025, AD-IN-026, AD-X-016, AD-X-018, AD-NX-003 | Valid year/class-section and academic dimensions | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-008 | Seat Reservation Review | P08 | AD-X-019, AD-NX-004, AD-NX-003 | B-11: enforce current quota, physical capacity, revision, ownership and expiry under B-16 locks | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-009 | Roll/Subject Assignment | P08 | AD-IN-026, AD-IN-027, AD-X-017, AD-NX-003 | Manual/auto, proposed roll, optional subjects, M06/M12 checks | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-010 | Confirm Conversion | P08 | AD-X-016, AD-X-017, AD-X-018, AD-X-019, AD-X-020, AD-IN-002, AD-IN-026, AD-IN-027, AD-NX-001, AD-NX-003 | Canonical application, reviewed input fingerprint, current checks, confirmation | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-011 | Account Provisioning | P09 | AD-X-020 | Verified student link, authorized M05 handoff, actual retry status | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-012 | Report Export/Print | P09,P10 | AD-X-020, AD-X-021 | Authorized report/confirmation and filter/snapshot/format | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-013 | Confirmed Admission Reversal Review | P09 | AD-NX-005, AD-NX-006, AD-X-020 | Original confirmation ref, M06 dependency review, evidence/reason, approval/apply outcome; never reconvert same app | Separate current review/approve/apply, locked source and revision, no deletion; return to P09 original snapshot |

Protected controls A/NX-A remain server-owned, never client-editable. Validate presence, type, size, FK ownership, current revision and cross-field rules under lock. A missing optional input is NULL/not applicable, not invented. M05 role/permission is never granted by form field.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
