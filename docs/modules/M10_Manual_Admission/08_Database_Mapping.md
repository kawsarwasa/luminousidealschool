# M10-08 — Database Mapping

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Database object register
Existing baseline objects below are design references, not actual tables. Shared M07–M09 staff objects defined once; M07/M12 shared assignment objects once; M10/M11 shared admission objects once.

| ID | Table | Classification | Baseline constraints | Index candidates (deduplicate) |
| --- | --- | --- | --- | --- |
| AD-DB-001 | admission_sessions | Module-specific baseline | End>=start; U(year,title) | academic_year_id,title (unique); school_id,status,start_date |
| AD-DB-002 | admission_class_capacity | Module-specific baseline | U(session_id,class_section_id); >=0; seat lock; year match | session_id,class_section_id (unique) |
| AD-DB-003 | admission_applications | Module-specific baseline | U(school_id,application_no); source MANUAL/ONLINE; approved only convert | school_id,application_no (unique); school_id,session_id,status,source; school_id,existing_student_id |
| AD-DB-004 | admission_application_profiles | Module-specific baseline | U(application_id); reviewed snapshot before conversion | application_id (unique); protected normalized registration search only if approved |
| AD-DB-005 | admission_application_guardians | Module-specific baseline | One primary; phone required for primary | school_id,application_id,is_primary |
| AD-DB-006 | admission_documents | Module-specific baseline | Private | school_id,application_id,document_type |
| AD-DB-007 | admission_decisions | Module-specific baseline | Append-only decisions; valid transition | school_id,application_id,decided_at |
| AD-DB-008 | admission_enrollments | Module-specific baseline | U(application_id); U(enrollment_id); transactional conversion | application_id (unique); enrollment_id (unique); school_id,student_id |
| AD-DB-009 | students | Reuse accepted M06 object | M06-08 exact schema and constraints authoritative | Reuse existing indexes |
| AD-DB-010 | student_enrollments | Reuse accepted M06 object | M06-08 exact schema and constraints authoritative | Reuse existing indexes |
| AD-DB-011 | student_roll_reservations | Reuse accepted M06 object | M06-08 exact schema and constraints authoritative | Reuse existing indexes |
| AD-DB-012 | student_subjects | Reuse accepted M06 object | M06-08 exact schema and constraints authoritative | Reuse existing indexes |
| AD-DB-013 | student_guardians | Reuse accepted M06 object | M06-08 exact schema and constraints authoritative | Reuse existing indexes |
| AD-DB-014 | student_operation_receipts | Reuse accepted M06 object | M06-08 exact schema and constraints authoritative | Reuse existing indexes |

## Baseline column specification
Common tenant-scoped UUID id, school_id, created_at/updated_at, nullable applicable created_by/updated_by per approved common convention. Composite tenant-safe FK/equivalent and referenced history protection; exact DDL pending.

### AD-DB-001 — `admission_sessions`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| academic_year_id | UUID | R | academic_years.id |
| title | VARCHAR(160) | R | — |
| start_date | DATE | R | — |
| end_date | DATE | R | — |
| status | VARCHAR(20) | R default draft | — |

### AD-DB-002 — `admission_class_capacity`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| session_id | UUID | R | admission_sessions.id |
| class_section_id | UUID | R | class_sections.id |
| seat_limit | INTEGER | R | — |

### AD-DB-003 — `admission_applications`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| application_no | VARCHAR(40) | R | — |
| session_id | UUID | R | admission_sessions.id |
| source | VARCHAR(12) | R | — |
| applied_class_id | UUID | R | classes.id |
| medium_id | UUID | NULL | school_mediums.id |
| shift_id | UUID | NULL | shifts.id |
| status | VARCHAR(30) | R default submitted | — |
| submitted_at | TIMESTAMPTZ | R | — |
| declaration_accepted | BOOLEAN | R default false | — |
| existing_student_id | UUID | NULL | students.id |

### AD-DB-004 — `admission_application_profiles`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| application_id | UUID | R | admission_applications.id |
| name_bn | VARCHAR(200) | R | — |
| name_en | VARCHAR(200) | R | — |
| dob | DATE | R | — |
| birth_registration_no | VARCHAR(32) | NULL | — |
| gender | VARCHAR(20) | R | — |
| blood_group | VARCHAR(8) | NULL | — |
| religion | VARCHAR(60) | NULL | — |
| photo_id | UUID | NULL | media_files.id |
| present_address | TEXT | R | — |
| permanent_address | TEXT | NULL | — |
| previous_school | VARCHAR(200) | NULL | — |

### AD-DB-005 — `admission_application_guardians`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| application_id | UUID | R | admission_applications.id |
| name | VARCHAR(200) | R | — |
| relationship | VARCHAR(30) | R | — |
| phone | VARCHAR(32) | NULL | — |
| occupation | VARCHAR(120) | NULL | — |
| is_primary | BOOLEAN | R default false | — |
| is_emergency_contact | BOOLEAN | R default false | — |

### AD-DB-006 — `admission_documents`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| application_id | UUID | R | admission_applications.id |
| file_id | UUID | R | media_files.id |
| document_type | VARCHAR(40) | R | — |

### AD-DB-007 — `admission_decisions`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| application_id | UUID | R | admission_applications.id |
| decision | VARCHAR(30) | R | — |
| decided_by | UUID | R | users.id |
| decided_at | TIMESTAMPTZ | R | — |
| remarks | TEXT | NULL | — |

### AD-DB-008 — `admission_enrollments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| application_id | UUID | R | admission_applications.id |
| student_id | UUID | R | students.id |
| enrollment_id | UUID | R | student_enrollments.id |

### AD-DB-009 — `students`
Reuse exact [M06-08](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/08_Database_Mapping.md) schema, no copy or extension proposed here.

### AD-DB-010 — `student_enrollments`
Reuse exact [M06-08](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/08_Database_Mapping.md) schema, no copy or extension proposed here.

### AD-DB-011 — `student_roll_reservations`
Reuse exact [M06-08](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/08_Database_Mapping.md) schema, no copy or extension proposed here.

### AD-DB-012 — `student_subjects`
Reuse exact [M06-08](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/08_Database_Mapping.md) schema, no copy or extension proposed here.

### AD-DB-013 — `student_guardians`
Reuse exact [M06-08](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/08_Database_Mapping.md) schema, no copy or extension proposed here.

### AD-DB-014 — `student_operation_receipts`
Reuse exact [M06-08](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/08_Database_Mapping.md) schema, no copy or extension proposed here.

## Proposed extensions / schema gaps (not approved)
| ID | Object | Candidate change | Reason |
| --- | --- | --- | --- |
| AD-DDF-001 | admission_applications | Proposed revision BIGINT default1; reviewed revision/fingerprint and admission_date DATE candidate | Review invalidation, explicit admission date; exact field placement and source applicability pending |
| AD-DDF-002 | admission_application_guardians | emergency_phone VARCHAR(32) NULL proposed | M06 ST-023 relationship-specific, not shared guardian overwrite |
| AD-DDF-003 | admission_application_profiles / applications | Proposed applied section/group preferences; target placement and optional subject reviewed references | Do not conflate requested class with final approved placement; exact normalized representation pending |
| AD-DDF-004 | admission_documents | Proposed verification state, verified_by/at, review revision, supersedes/archive refs | Upload not verification; private history |
| AD-DDF-005 | admission_review_records | NEW candidate: application_id UUID, review_kind, candidate reference, decision, input fingerprint, reviewer, reviewed_at, reason/evidence | Evidence-bound verification/duplicate/eligibility review; possible shared M06 review reuse, no duplicate master |
| AD-DDF-006 | admission_seat_reservations | NEW candidate: application_id UUID, session_id UUID, class_section_id UUID, reserved_at/expires_at TIMESTAMPTZ, state, consumed_at | Single valid owned hold; exact lifecycle/quota release pending; separate from M06 academic roll reservation |
| AD-DDF-007 | admission_application_sequences | NEW candidate: unique school_id, last_allocated NUMERIC(37,0) | Atomic MANUAL/ONLINE common number; prefix/format pending |
| AD-DDF-008 | admission_enrollments | Proposed confirmation timestamp / reviewed operation reference if not already resolved through audit/receipt | M03 confirmation date, unique canonical application/enrollment; reuse M06 receipt if adequate |

## Input-to-storage traceability
| ID | Field | Storage / service |
| --- | --- | --- |
| AD-IN-001 | Admission session | admission_applications.session_id |
| AD-IN-002 | Admission date | Proposed reviewed conversion input; students.admission_date for new student |
| AD-IN-003 | Bangla name | admission_application_profiles.name_bn |
| AD-IN-004 | English name | admission_application_profiles.name_en |
| AD-IN-005 | DOB | admission_application_profiles.dob |
| AD-IN-006 | Birth registration | admission_application_profiles.birth_registration_no |
| AD-IN-007 | Gender | admission_application_profiles.gender |
| AD-IN-008 | Blood group | admission_application_profiles.blood_group |
| AD-IN-009 | Religion | admission_application_profiles.religion |
| AD-IN-010 | Photo | admission_application_profiles.photo_id |
| AD-IN-011 | Father name | admission_application_guardians.name with father relation |
| AD-IN-012 | Father occupation | admission_application_guardians.occupation |
| AD-IN-013 | Mother name | admission_application_guardians.name with mother relation |
| AD-IN-014 | Mother occupation | admission_application_guardians.occupation |
| AD-IN-015 | Guardian phone | admission_application_guardians.phone |
| AD-IN-016 | Present address | admission_application_profiles.present_address |
| AD-IN-017 | Permanent address | admission_application_profiles.permanent_address |
| AD-IN-018 | Guardian name | admission_application_guardians.name |
| AD-IN-019 | Relationship | admission_application_guardians.relationship |
| AD-IN-020 | Emergency contact | Proposed admission_application_guardians.emergency_phone |
| AD-IN-021 | Applied class | admission_applications.applied_class_id |
| AD-IN-022 | Applied medium | admission_applications.medium_id |
| AD-IN-023 | Applied shift | admission_applications.shift_id |
| AD-IN-024 | Applied section | Proposed preference or resolved target context |
| AD-IN-025 | Applied group | Proposed preference or resolved target context |
| AD-IN-026 | Optional subject | Proposed reviewed assignment selection |
| AD-IN-027 | Roll | M06 student_enrollments.roll_no on conversion |
| AD-IN-028 | Previous school | admission_application_profiles.previous_school |
| AD-IN-029 | Documents | admission_documents.file_id |
| AD-IN-030 | Decision | admission_decisions.decision |
| AD-IN-031 | Remarks | admission_decisions.remarks |
| AD-X-001 | Session academic year | admission_sessions.academic_year_id |
| AD-X-002 | Session title | admission_sessions.title |
| AD-X-003 | Session start | admission_sessions.start_date |
| AD-X-004 | Session end | admission_sessions.end_date |
| AD-X-005 | Session state | admission_sessions.status |
| AD-X-006 | Capacity class-section | admission_class_capacity.class_section_id |
| AD-X-007 | Session seat limit | admission_class_capacity.seat_limit |
| AD-X-008 | Primary guardian | admission_application_guardians.is_primary |
| AD-X-009 | Emergency designation | admission_application_guardians.is_emergency_contact |
| AD-X-010 | Declaration acknowledgement | admission_applications.declaration_accepted |
| AD-X-011 | Document type | admission_documents.document_type |
| AD-X-012 | Document verification result | Proposed verification metadata / review record |
| AD-X-013 | Existing student candidate | admission_applications.existing_student_id |
| AD-X-014 | Duplicate review decision | Proposed review record linked to reviewed revision |
| AD-X-015 | Review/change reason | Applicable decision/review/audit |
| AD-X-016 | Target class-section | M06 enrollment and proposed reviewed placement record |
| AD-X-017 | Roll mode | transient reviewed request |
| AD-X-018 | Effective enrollment date | M06 student_enrollments.effective_from |
| AD-X-019 | Reservation reference | Proposed admission_seat_reservations.id |
| AD-X-020 | Confirmation | transient protected context |
| AD-X-021 | Report format | transient |

## Output-to-source traceability
| ID | Output | Source |
| --- | --- | --- |
| AD-OUT-001 | Admission list | admission_applications,admission_sessions |
| AD-OUT-002 | Session list/editor | admission_sessions |
| AD-OUT-003 | Seat capacity view | admission_class_capacity,class_sections,student_enrollments,proposed reservations |
| AD-OUT-004 | Application editor outcome | admission_applications,profiles,guardians,documents |
| AD-OUT-005 | Application profile | application snapshot,documents,decisions |
| AD-OUT-006 | Identity/eligibility review | M06 identity context,review evidence |
| AD-OUT-007 | Admission decision | admission_decisions,application status |
| AD-OUT-008 | Conversion preview/outcome | M06,M12,capacity,admission_enrollments |
| AD-OUT-009 | Confirmed admission | admission_enrollments,students,student_enrollments,M05 |
| AD-OUT-010 | Reports | Applicable shared admission dataset,M04 |
| AD-OUT-011 | Total applications | admission_applications |
| AD-OUT-012 | Pending applications | application current review/decision state |
| AD-OUT-013 | Approved not confirmed | admission_applications minus confirmed link |
| AD-OUT-014 | Rejected applications | admission_applications,decisions |
| AD-OUT-015 | Confirmed admissions | admission_enrollments |
| AD-OUT-016 | Reservation-aware physical available | M12 capacity, M06 occupancy, reservations |
| AD-OUT-017 | Session remaining | seat_limit,confirmed conversion count, active reservations |
| AD-OUT-018 | Effective available | Both remaining figures |
| AD-OUT-019 | New student KPI context | M06 new identity and original admission date |
| AD-OUT-020 | Account state | M05 provisioning record |

## Relationship and constraint enforcement
For each FK in column register, enforce matching school; nullable references only when explicitly applicable. Unique constraints enforce identity and canonical operation; range/overlap and aggregate checks use DB-enforced constraints where feasible, coordinated service locks otherwise. Do not claim executable SQL or exact index/exclusion compatibility.

### Admission decision and canonical conversion
1. Office saves MANUAL application snapshot only. Verify document state and identity review against exact application revision. Approval requires current M05 authority and applicable session/selection policy. Append decision and approved status, not enrollment. If material input changes, invalidate approval/review; confirmed record not directly editable.
2. Resolve target class-section, M04 year/M12 medium and optional dimensions, M06 verified existing identity or new permanent record. Determine subject combination, effective date and provisional roll.
3. Under project-wide deterministic locks (M05 guard, canonical application/operation, staff/student identity as applicable, class-section capacity, session quota, reservation and final M06 roll allocation; exact order Phase 01), re-read approval/revision, identity, current occupancy and valid reservations. Canonical application unique; reject changed payload for same operation, return existing authorized outcome on retry.
4. Commit M06 profile/guardian/enrollment/roll/subjects/status/audit/receipt and M10 admission_enrollments + confirmed application + shared outbox together. For verified re-admission reuse ID, preserve original admission_date and existing history. Consume applicable valid reservation atomically. Fail any required write -> rollback, no partial confirmed/student record.
5. After commit, authorized M05 provisioning/activation, separately reported result. Retry same linked account, no plaintext credentials. Print actual confirmed admission only; M04 branding and approved snapshot policy.

### Capacity formula and examples
Reservation-aware physical available = max(0,C−O−R_all), C M12 physical capacity, O M06 effective occupancy, R_all valid unconsumed reservations across sessions for same section/date. Proposed session remaining=max(0,S−A−R_s), S session seat_limit, A applicable canonical confirmed conversions (unreversed canonical confirmed conversions under B-13), R_s valid session reservations. Display both; proposed effective available=min(physical,session remaining). Unknown source=N/A, not unlimited. For C50 O35 R8 physical=7; S20 A12 R_s3 session=5; effective=5. On conversion of one valid own reservation, O36 R7 and A13 R_s2, figures unchanged. If zero general availability but valid own hold, validate that hold and actual quota/physical consistency; do not subtract it twice. An unreserved applicant competes for remaining capacity and cannot consume someone else's hold. All sums rechecked under locks. M03 KPI018 earlier definition distinguishes physical capacity and session limit; reservation-aware display is proposed extension, not silent replacement.
## Planned database tests
| Test ID | Object | Expected |
| --- | --- | --- |
| AD-DT-001 | admission_sessions | End>=start; U(year,title); cross-school references denied; referenced history retained |
| AD-DT-002 | admission_class_capacity | U(session_id,class_section_id); >=0; seat lock; year match; cross-school references denied; referenced history retained |
| AD-DT-003 | admission_applications | U(school_id,application_no); source MANUAL/ONLINE; approved only convert; cross-school references denied; referenced history retained |
| AD-DT-004 | admission_application_profiles | U(application_id); reviewed snapshot before conversion; cross-school references denied; referenced history retained |
| AD-DT-005 | admission_application_guardians | One primary; phone required for primary; cross-school references denied; referenced history retained |
| AD-DT-006 | admission_documents | Private; cross-school references denied; referenced history retained |
| AD-DT-007 | admission_decisions | Append-only decisions; valid transition; cross-school references denied; referenced history retained |
| AD-DT-008 | admission_enrollments | U(application_id); U(enrollment_id); transactional conversion; cross-school references denied; referenced history retained |
| AD-DT-009 | students | M06-08 exact schema and constraints authoritative; cross-school references denied; referenced history retained |
| AD-DT-010 | student_enrollments | M06-08 exact schema and constraints authoritative; cross-school references denied; referenced history retained |
| AD-DT-011 | student_roll_reservations | M06-08 exact schema and constraints authoritative; cross-school references denied; referenced history retained |
| AD-DT-012 | student_subjects | M06-08 exact schema and constraints authoritative; cross-school references denied; referenced history retained |
| AD-DT-013 | student_guardians | M06-08 exact schema and constraints authoritative; cross-school references denied; referenced history retained |
| AD-DT-014 | student_operation_receipts | M06-08 exact schema and constraints authoritative; cross-school references denied; referenced history retained |

## Migration dependencies
Phase 01 core schools, custom user before initial migrations, shared media/audit/outbox. Phase 02 M04/M05. Phase 03 M12 academic masters, staged cross-module FKs. Phase 04 common staff/HR master bootstrap then M07/M08 and M09 shared service with no circular initial appointment requirement. Phase 05 M10/M11 after M06/M12/M05. Exact migration order unresolved at implementation; no code/migration now.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| AD-SC-001 | admission_sessions | EXTEND M10/M11 shared | revision BIGINT R default 1; closed_at/finalized_at TIMESTAMPTZ NULL | Status lifecycle, date bounds, same school/year; finalization blocks unresolved states/holds | B-10 |
| AD-SC-002 | admission_code_sequences | NEW shared M10/M11 | last_allocated NUMERIC(36,0) R default 0 | U(school_id); ADM- minimum six digits, max40; atomic; no reuse | B-12 |
| AD-SC-003 | admission_applications | EXTEND shared | revision BIGINT R default 1; admission_date DATE C (required reviewed conversion); preferred_section_id UUID NULL; preferred_group_id UUID NULL; preferred_optional_subject_id UUID NULL | MANUAL medium required at submission; conditional preferences; material edits invalidate review/hold; draft submitted_at NULL until submission (baseline definition change proposed); source immutable | B-12 |
| AD-SC-004 | admission_application_guardians | EXTEND shared | emergency_phone VARCHAR(32) NULL | At most one primary row; exactly one valid primary before approval; M06 student-specific contact mapping | B-12 |
| AD-SC-005 | admission_documents | EXTEND shared | supersedes_document_id UUID NULL; archived_at TIMESTAMPTZ NULL | Same app replacement, no cycle; private; review bound to revision/file | B-12 |
| AD-SC-006 | admission_reviews | NEW shared | application_id UUID R; review_type VARCHAR(30) R; document_id UUID NULL; candidate_student_id UUID NULL; candidate_application_id UUID NULL; decision VARCHAR(30) R; reviewed_revision BIGINT R; input_fingerprint VARCHAR(128) R; reason VARCHAR(1000) C; evidence_file_id UUID NULL; reviewed_by UUID R; reviewed_at TIMESTAMPTZ R | Append-only per exact app revision; same-school refs; document same app; match not auto merge; current valid review required | B-12 |
| AD-SC-007 | admission_placement_plans | NEW shared | application_id UUID R; reviewed_revision BIGINT R; class_section_id UUID R; optional_class_subject_id UUID NULL; roll_mode VARCHAR(12) R; proposed_roll INTEGER NULL; effective_from DATE R; admission_date DATE R; fingerprint VARCHAR(128) R; reviewed_by UUID R; reviewed_at TIMESTAMPTZ R | U(application_id,reviewed_revision,fingerprint); valid M12 context; approved exact revision; provisional only; no duplicate enrollment | B-11/B-12 |
| AD-SC-008 | admission_seat_reservations | NEW shared | application_id UUID R; session_id UUID R; class_section_id UUID R; placement_plan_id UUID R; reviewed_revision BIGINT R; status VARCHAR(20) R default held; expires_at TIMESTAMPTZ R; consumed_at/released_at TIMESTAMPTZ NULL | At most one stored held row per application; expired row marked before replacement; live expiry DB clock; session/plan/year match; quota/capacity guard; consumed once | B-11 |
| AD-SC-009 | admission_decisions | EXTEND shared | reviewed_revision BIGINT R; operation_reference UUID R; prior_decision_id UUID NULL; reason_code VARCHAR(40) NULL | Append-only; U(school_id,operation_reference); same app predecessor; actor/revision; reversal authorization; no raw sensitive payload | B-10/B-12/B-13 |
| AD-SC-010 | admission_enrollments | EXTEND shared | confirmed_at TIMESTAMPTZ R; reviewed_revision BIGINT R; placement_plan_id UUID R; request_fingerprint VARCHAR(128) R; reversed_at TIMESTAMPTZ NULL; reversal_reference UUID NULL; confirmation_snapshot JSONB R protected | U(application_id), U(enrollment_id); immutable original link, snapshot and fingerprint; valid reversal evidence; quota uses unreversed original placement; historical roll retained | B-13 |

## R2 input and output storage traceability
| Control | Field | Storage/handling |
| --- | --- | --- |
| AD-IN-001 | Admission session | admission_applications.session_id |
| AD-IN-002 | Admission date | Proposed reviewed conversion input; students.admission_date for new student |
| AD-IN-003 | Bangla name | admission_application_profiles.name_bn |
| AD-IN-004 | English name | admission_application_profiles.name_en |
| AD-IN-005 | DOB | admission_application_profiles.dob |
| AD-IN-006 | Birth registration | admission_application_profiles.birth_registration_no |
| AD-IN-007 | Gender | admission_application_profiles.gender |
| AD-IN-008 | Blood group | admission_application_profiles.blood_group |
| AD-IN-009 | Religion | admission_application_profiles.religion |
| AD-IN-010 | Photo | admission_application_profiles.photo_id |
| AD-IN-011 | Father name | admission_application_guardians.name with father relation |
| AD-IN-012 | Father occupation | admission_application_guardians.occupation |
| AD-IN-013 | Mother name | admission_application_guardians.name with mother relation |
| AD-IN-014 | Mother occupation | admission_application_guardians.occupation |
| AD-IN-015 | Guardian phone | admission_application_guardians.phone |
| AD-IN-016 | Present address | admission_application_profiles.present_address |
| AD-IN-017 | Permanent address | admission_application_profiles.permanent_address |
| AD-IN-018 | Guardian name | admission_application_guardians.name |
| AD-IN-019 | Relationship | admission_application_guardians.relationship |
| AD-IN-020 | Emergency contact | Proposed admission_application_guardians.emergency_phone |
| AD-IN-021 | Applied class | admission_applications.applied_class_id |
| AD-IN-022 | Applied medium | admission_applications.medium_id |
| AD-IN-023 | Applied shift | admission_applications.shift_id |
| AD-IN-024 | Applied section | Proposed preference or resolved target context |
| AD-IN-025 | Applied group | Proposed preference or resolved target context |
| AD-IN-026 | Optional subject | Proposed reviewed assignment selection |
| AD-IN-027 | Roll | M06 student_enrollments.roll_no on conversion |
| AD-IN-028 | Previous school | admission_application_profiles.previous_school |
| AD-IN-029 | Documents | admission_documents.file_id |
| AD-IN-030 | Decision | admission_decisions.decision |
| AD-IN-031 | Remarks | admission_decisions.remarks |
| AD-X-001 | Session academic year | admission_sessions.academic_year_id |
| AD-X-002 | Session title | admission_sessions.title |
| AD-X-003 | Session start | admission_sessions.start_date |
| AD-X-004 | Session end | admission_sessions.end_date |
| AD-X-005 | Session state | admission_sessions.status |
| AD-X-006 | Capacity class-section | admission_class_capacity.class_section_id |
| AD-X-007 | Session seat limit | admission_class_capacity.seat_limit |
| AD-X-008 | Primary guardian | admission_application_guardians.is_primary |
| AD-X-009 | Emergency designation | admission_application_guardians.is_emergency_contact |
| AD-X-010 | Declaration acknowledgement | admission_applications.declaration_accepted |
| AD-X-011 | Document type | admission_documents.document_type |
| AD-X-012 | Document verification result | Proposed verification metadata / review record |
| AD-X-013 | Existing student candidate | admission_applications.existing_student_id |
| AD-X-014 | Duplicate review decision | Proposed review record linked to reviewed revision |
| AD-X-015 | Review/change reason | Applicable decision/review/audit |
| AD-X-016 | Target class-section | M06 enrollment and proposed reviewed placement record |
| AD-X-017 | Roll mode | transient reviewed request |
| AD-X-018 | Effective enrollment date | M06 student_enrollments.effective_from |
| AD-X-019 | Reservation reference | Proposed admission_seat_reservations.id |
| AD-X-020 | Confirmation | transient protected context |
| AD-X-021 | Report format | transient |
| AD-NX-001 | Application revision | admission_applications.revision |
| AD-NX-002 | Review evidence reference | admission_reviews.evidence_file_id |
| AD-NX-003 | Placement plan reference | admission_placement_plans.id |
| AD-NX-004 | Hold expiry | admission_seat_reservations.expires_at |
| AD-NX-005 | Reversal reason/evidence | admission_decisions / protected review evidence |
| AD-NX-006 | Decision operation reference | admission_decisions.operation_reference |
| AD-FLT-001 | Search | Transient authorized query |
| AD-FLT-002 | Session | Transient authorized query |
| AD-FLT-003 | Academic year | Transient authorized query |
| AD-FLT-004 | Source | Transient authorized query |
| AD-FLT-005 | Applied class | Transient authorized query |
| AD-FLT-006 | Medium | Transient authorized query |
| AD-FLT-007 | Shift/section/group | Transient authorized query |
| AD-FLT-008 | Application status | Transient authorized query |
| AD-FLT-009 | Date range | Transient authorized query |
| AD-FLT-010 | Application reference | Transient authorized query |
| AD-FLT-011 | Report type | Transient authorized query |
| AD-FLT-012 | Pagination/sort | Transient authorized query |
| AD-A-001 | Institution/actor | Server-derived / protected |
| AD-A-002 | Application ID/number | Server-derived / protected |
| AD-A-003 | Source | Server-derived / protected |
| AD-A-004 | Submitted date | Server-derived / protected |
| AD-A-005 | Reviewed revision/fingerprint | Server-derived / protected |
| AD-A-006 | Academic context | Server-derived / protected |
| AD-A-007 | Physical occupancy | Server-derived / protected |
| AD-A-008 | Session usage | Server-derived / protected |
| AD-A-009 | Available seats | Server-derived / protected |
| AD-A-010 | Proposed roll | Server-derived / protected |
| AD-A-011 | Canonical converted link | Server-derived / protected |
| AD-A-012 | Account outcome | Server-derived / protected |
| AD-A-013 | Audit decision metadata | Server-derived / protected |

| Output/report | Name | Source |
| --- | --- | --- |
| AD-OUT-001 | Admission list | admission_applications,admission_sessions |
| AD-OUT-002 | Session list/editor | admission_sessions |
| AD-OUT-003 | Seat capacity view | admission_class_capacity,class_sections,student_enrollments,proposed reservations |
| AD-OUT-004 | Application editor outcome | admission_applications,profiles,guardians,documents |
| AD-OUT-005 | Application profile | application snapshot,documents,decisions |
| AD-OUT-006 | Identity/eligibility review | M06 identity context,review evidence |
| AD-OUT-007 | Admission decision | admission_decisions,application status |
| AD-OUT-008 | Conversion preview/outcome | M06,M12,capacity,admission_enrollments |
| AD-OUT-009 | Confirmed admission | admission_enrollments,students,student_enrollments,M05 |
| AD-OUT-010 | Reports | Applicable shared admission dataset,M04 |
| AD-OUT-011 | Total applications | admission_applications |
| AD-OUT-012 | Pending applications | application current review/decision state |
| AD-OUT-013 | Approved not confirmed | admission_applications minus confirmed link |
| AD-OUT-014 | Rejected applications | admission_applications,decisions |
| AD-OUT-015 | Confirmed admissions | admission_enrollments |
| AD-OUT-016 | Reservation-aware physical available | M12 capacity, M06 occupancy, reservations |
| AD-OUT-017 | Session remaining | seat_limit,confirmed conversion count, active reservations |
| AD-OUT-018 | Effective available | Both remaining figures |
| AD-OUT-019 | New student KPI context | M06 new identity and original admission date |
| AD-OUT-020 | Account state | M05 provisioning record |
| AD-RPT-001 | Admission Register | Applicable source and M04/M05 |
| AD-RPT-002 | Class-wise Admitted List | Applicable source and M04/M05 |
| AD-RPT-003 | Available Seat Report | Applicable source and M04/M05 |
| AD-RPT-004 | Admission Confirmation | Applicable source and M04/M05 |

## R2 constraint and index candidates
| Constraint group ID | Object | Constraint/enforcement | Index consideration |
| --- | --- | --- | --- |
| AD-DCX-001 | admission_sessions | Status lifecycle, date bounds, same school/year; finalization blocks unresolved states/holds | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-002 | admission_code_sequences | U(school_id); ADM- minimum six digits, max40; atomic; no reuse | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-003 | admission_applications | MANUAL medium required at submission; conditional preferences; material edits invalidate review/hold; draft submitted_at NULL until submission (baseline definition change proposed); source immutable | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-004 | admission_application_guardians | At most one primary row; exactly one valid primary before approval; M06 student-specific contact mapping | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-005 | admission_documents | Same app replacement, no cycle; private; review bound to revision/file | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-006 | admission_reviews | Append-only per exact app revision; same-school refs; document same app; match not auto merge; current valid review required | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-007 | admission_placement_plans | U(application_id,reviewed_revision,fingerprint); valid M12 context; approved exact revision; provisional only; no duplicate enrollment | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-008 | admission_seat_reservations | At most one stored held row per application; expired row marked before replacement; live expiry DB clock; session/plan/year match; quota/capacity guard; consumed once | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-009 | admission_decisions | Append-only; U(school_id,operation_reference); same app predecessor; actor/revision; reversal authorization; no raw sensitive payload | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| AD-DCX-010 | admission_enrollments | U(application_id), U(enrollment_id); immutable original link, snapshot and fingerprint; valid reversal evidence; quota uses unreversed original placement; historical roll retained | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| AD-WFLOW-001 | Session | draft → open → closed → finalized | Valid year/dates; close date policy; finalize only no unresolved applications or live holds | Session status/revision/audit; no implicit reopen | New after close denied; finalized immutable |
| AD-WFLOW-002 | Session cancellation | draft/open/closed → cancelled | No confirmed admissions; resolve all pending/approved and live holds; authority | Append audit and release eligible holds | Confirmed session cannot be cancelled |
| AD-WFLOW-003 | Application | draft → submitted → under_review | MANUAL source server-assigned; open session/date and M06 required fields | Snapshot, immutable app no, submitted_at only on submit | No M06 student created; invalid data stays unsaved or leaves last valid draft unchanged |
| AD-WFLOW-004 | Review | under_review → verified / returned | Valid doc, identity, eligibility reviews bound to exact revision; primary contact | Append review evidence refs and current state | Changed file/revision invalidates review; return for correction |
| AD-WFLOW-005 | Decision | verified → approved/rejected | Current M05 action/revision and applicable independent review | Append decision; approved unconfirmed only | No enrollment or permanent account created at approval |
| AD-WFLOW-006 | Material correction | returned → under_review | Returned only; rejected terminal, new application via explicit authorized workflow. Approved material edit must first return and release hold | New revision + invalidate stale reviews/placement | No silent approved snapshot edit |
| AD-WFLOW-007 | Seat hold | approved → held → consumed/released/expired | Valid plan, physical and quota free, lock, DB clock; one live hold | Persist expiry and owner; consume only in conversion transaction | No preview guarantee; expiry no entitlement |
| AD-WFLOW-008 | Conversion | approved → confirmed | Current approval/review/plan, eligible M06 identity, M12 context, capacity/roll/subjects, no existing conversion | Atomic M06 records + admission link/snapshot + audit/outbox; M05 later | Rollback leaves no confirmed student; retry same fingerprint returns link; changed payload conflict |
| AD-WFLOW-009 | Account provisioning | confirmed → pending/succeeded/failed (separate account state) | M05 authority and canonical student conversion; current link | UP-DB-018 actual result, retry only same canonical reference | Failure no undo valid admission, no duplicate account |
| AD-WFLOW-010 | Reversal | confirmed → reversed | Independent review if required; M06 downstream dependency resolution; preserve old link | Atomic authorized correction/cancelled enrollment + reversal evidence; quota released if successful; eligibility reevaluation | Exam/published dependency blocks unresolved reversal; original roll stays owned; no reconvert |

New objects are candidate designs only; shared staff objects defined once in M07, HR owns effective appointments/leave, M10/M11 share admission. Existing M06/M05 tables are reused without schema amendment. PostgreSQL composite tenant-safe FKs, exclusion constraints or equivalent service locks verified in Phase 01. Never store files binary in DB; protected media stage and reconcile.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
