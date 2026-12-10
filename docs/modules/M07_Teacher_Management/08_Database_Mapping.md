# M07-08 — Database Mapping

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Database object register
Existing baseline objects below are design references, not actual tables. Shared M07–M09 staff objects defined once; M07/M12 shared assignment objects once; M10/M11 shared admission objects once.

| ID | Table | Classification | Baseline constraints | Index candidates (deduplicate) |
| --- | --- | --- | --- | --- |
| TC-DB-001 | teachers | Module-specific baseline | U(staff_id); teacher type; positive limits when set | staff_id (unique) |
| TC-DB-002 | teacher_expertise | Module-specific baseline | U(teacher_id,subject_id) | teacher_id,subject_id (unique); school_id,subject_id |
| TC-DB-003 | teacher_assignments | Module-specific baseline | No duplicate overlapping assignment; class-subject matches class-section | school_id,teacher_id,effective_from; school_id,class_section_id,class_subject_id,effective_from |
| TC-DB-004 | class_teacher_assignments | Module-specific baseline | One effective class teacher per class-section unless approved policy | school_id,class_section_id,effective_from; school_id,teacher_id |
| TC-DB-005 | teacher_availability | Module-specific baseline | M04 zero-based weekday 0..6 (Mon=0, Sun=6); end>start; overlap validation | school_id,teacher_id,academic_year_id,weekday,start_time |
| TC-DB-006 | staff | Shared baseline; reuse | U(school_id,staff_code); restrict NID; designation type matches | school_id,staff_code (unique); school_id,staff_type,status; school_id,designation_id; scoped normalized names |
| TC-DB-007 | staff_qualifications | Shared baseline; reuse | Valid year | school_id,staff_id,passing_year |
| TC-DB-008 | staff_experiences | Shared baseline; reuse | End >= start | school_id,staff_id,start_date |
| TC-DB-009 | staff_documents | Shared baseline; reuse | Private | school_id,staff_id,document_type |

## Baseline column specification
Common tenant-scoped UUID id, school_id, created_at/updated_at, nullable applicable created_by/updated_by per approved common convention. Composite tenant-safe FK/equivalent and referenced history protection; exact DDL pending.

### TC-DB-001 — `teachers`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| mpo_index | VARCHAR(40) | NULL | — |
| ntrca_registration | VARCHAR(40) | NULL | — |
| max_daily_periods | SMALLINT | NULL | — |
| max_weekly_periods | SMALLINT | NULL | — |

### TC-DB-002 — `teacher_expertise`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| teacher_id | UUID | R | teachers.id |
| subject_id | UUID | R | subjects.id |

### TC-DB-003 — `teacher_assignments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| teacher_id | UUID | R | teachers.id |
| class_section_id | UUID | R | class_sections.id |
| class_subject_id | UUID | R | class_subjects.id |
| effective_from | DATE | R | — |
| effective_to | DATE | NULL | — |

### TC-DB-004 — `class_teacher_assignments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| teacher_id | UUID | R | teachers.id |
| class_section_id | UUID | R | class_sections.id |
| effective_from | DATE | R | — |
| effective_to | DATE | NULL | — |

### TC-DB-005 — `teacher_availability`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| teacher_id | UUID | R | teachers.id |
| academic_year_id | UUID | R | academic_years.id |
| weekday | SMALLINT | R | — |
| start_time | TIME | R | — |
| end_time | TIME | R | — |
| availability_type | VARCHAR(20) | R | — |

### TC-DB-006 — `staff`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_code | VARCHAR(40) | R | — |
| staff_type | VARCHAR(20) | R | — |
| name_bn | VARCHAR(200) | R | — |
| name_en | VARCHAR(200) | R | — |
| dob | DATE | NULL | — |
| gender | VARCHAR(20) | NULL | — |
| photo_id | UUID | NULL | media_files.id |
| phone | VARCHAR(32) | R | — |
| email | VARCHAR(254) | NULL | — |
| address | TEXT | NULL | — |
| nid | VARCHAR(32) | NULL | — |
| designation_id | UUID | R | designations.id |
| employment_type_id | UUID | R | employment_types.id |
| joining_date | DATE | R | — |
| status | VARCHAR(20) | R default active | — |

### TC-DB-007 — `staff_qualifications`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| degree | VARCHAR(160) | R | — |
| institution | VARCHAR(200) | R | — |
| subject | VARCHAR(160) | NULL | — |
| passing_year | SMALLINT | NULL | — |
| result | VARCHAR(80) | NULL | — |

### TC-DB-008 — `staff_experiences`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| institution | VARCHAR(200) | R | — |
| designation | VARCHAR(120) | R | — |
| start_date | DATE | R | — |
| end_date | DATE | NULL | — |

### TC-DB-009 — `staff_documents`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| document_type | VARCHAR(40) | R | — |
| file_id | UUID | R | media_files.id |

## Proposed extensions / schema gaps (not approved)
| ID | Object | Candidate change | Reason |
| --- | --- | --- | --- |
| TC-DDF-001 | staff | revision BIGINT default 1 proposed | Aggregate stale edit guard; common M07/M08/M09 ownership |
| TC-DDF-002 | teacher_availability | Effective version mechanism pending | Baseline only year/day/time/type; historical routine snapshot cannot depend on mutable current rows |
| TC-DDF-003 | staff_documents | supersedes_document_id UUID NULL; archived_at TIMESTAMPTZ NULL proposed | Shared document history; no M06 schema change |
| TC-DDF-004 | staff_code_sequences | NEW shared candidate: school_id unique; last_allocated NUMERIC(37,0) >=0 | Shared school-wide allocation; exact prefix/type transition pending |
| TC-DDF-005 | staff_identity_reviews | NEW shared candidate: operation_reference UUID, candidate_staff_id UUID NULL, decision VARCHAR(30), protected input fingerprint, reason, reviewer, reviewed_at | Evidence-bound duplicate decision; exact schema/privacy review before approval |

## Input-to-storage traceability
| ID | Field | Storage / service |
| --- | --- | --- |
| TC-IN-001 | Bangla name | staff.name_bn |
| TC-IN-002 | English name | staff.name_en |
| TC-IN-003 | DOB | staff.dob |
| TC-IN-004 | Gender | staff.gender |
| TC-IN-005 | Photo | staff.photo_id |
| TC-IN-006 | Phone | staff.phone |
| TC-IN-007 | Email | staff.email |
| TC-IN-008 | Address | staff.address |
| TC-IN-009 | Designation | staff.designation_id / M09 appointment |
| TC-IN-010 | Employment type | staff.employment_type_id |
| TC-IN-011 | Joining date | staff.joining_date |
| TC-IN-012 | NID | staff.nid |
| TC-IN-013 | MPO index | teachers.mpo_index |
| TC-IN-014 | NTRCA registration | teachers.ntrca_registration |
| TC-IN-015 | Qualification degree | staff_qualifications.degree |
| TC-IN-016 | Qualification institution | staff_qualifications.institution |
| TC-IN-017 | Qualification subject | staff_qualifications.subject |
| TC-IN-018 | Passing year | staff_qualifications.passing_year |
| TC-IN-019 | Qualification result | staff_qualifications.result |
| TC-IN-020 | Experience employer | staff_experiences.institution |
| TC-IN-021 | Experience designation | staff_experiences.designation |
| TC-IN-022 | Experience start | staff_experiences.start_date |
| TC-IN-023 | Experience end | staff_experiences.end_date |
| TC-IN-024 | Subject expertise | teacher_expertise.subject_id |
| TC-IN-025 | Assigned class-section | teacher_assignments.class_section_id |
| TC-IN-026 | Assigned subject | teacher_assignments.class_subject_id |
| TC-IN-027 | Assignment academic year | class_sections.academic_year_id |
| TC-IN-028 | Class teacher assignment | class_teacher_assignments.class_section_id |
| TC-IN-029 | Availability day | teacher_availability.weekday |
| TC-IN-030 | Availability start | teacher_availability.start_time |
| TC-IN-031 | Availability end | teacher_availability.end_time |
| TC-IN-032 | Availability type | teacher_availability.availability_type |
| TC-IN-033 | Maximum daily periods | teachers.max_daily_periods |
| TC-IN-034 | Maximum weekly periods | teachers.max_weekly_periods |
| TC-IN-035 | Documents | staff_documents.file_id |
| TC-IN-036 | Staff status | staff.status (HR controlled) |
| TC-X-001 | Existing staff reference | staff.id |
| TC-X-002 | Duplicate review decision | Shared protected staff_identity_reviews (B-02 candidate) |
| TC-X-003 | Review/change reason | audit or appropriate record |
| TC-X-004 | Effective from | teacher_assignments/class_teacher_assignments.effective_from |
| TC-X-005 | Effective to | teacher_assignments/class_teacher_assignments.effective_to |
| TC-X-006 | Qualification reference | staff_qualifications.id |
| TC-X-007 | Experience reference | staff_experiences.id |
| TC-X-008 | Availability year | teacher_availability.academic_year_id |
| TC-X-009 | Document type | staff_documents.document_type |
| TC-X-010 | Document reference | staff_documents.id |
| TC-X-011 | Target routine slot | M14 published slot reference |
| TC-X-012 | Report format | transient |
| TC-X-013 | Confirm action | transient |

## Output-to-source traceability
| ID | Output | Source |
| --- | --- | --- |
| TC-OUT-001 | Teacher list | staff,teachers, M09, M12 |
| TC-OUT-002 | Teacher editor outcome | staff,teachers,qualification/experience |
| TC-OUT-003 | Teacher profile | staff,teachers,M09,M05 |
| TC-OUT-004 | Qualifications/experience | staff_qualifications,staff_experiences |
| TC-OUT-005 | Expertise list | teacher_expertise,subjects |
| TC-OUT-006 | Assignment roster | teacher_assignments,class_teacher_assignments,M12 |
| TC-OUT-007 | Availability/workload | teacher_availability,teachers,M14/M15,M09 |
| TC-OUT-008 | Academic activity | M14/M15,M20,M17 |
| TC-OUT-009 | Document list | staff_documents,media_files |
| TC-OUT-010 | Service history | M09 staff_appointments/staff_service_events; M07 assignments |
| TC-OUT-011 | Report preview | Applicable dataset,M04 |
| TC-OUT-012 | Total teachers | teachers + staff |
| TC-OUT-013 | Active teachers | staff + effective HR |
| TC-OUT-014 | Non-active teachers | staff + effective HR |
| TC-OUT-015 | Teachers on leave | M09 approved leave |
| TC-OUT-016 | Assigned classes/subjects | teacher_assignments |
| TC-OUT-017 | Service duration | staff.joining_date,M09 |
| TC-OUT-018 | Daily/weekly scheduled periods | M14/M15 published version |
| TC-OUT-019 | Substitute candidates | M07,M09,M14/M15,M12 |
| TC-OUT-020 | Question contribution count | M17 |
| TC-OUT-021 | Account status | M05 |

## Relationship and constraint enforcement
For each FK in column register, enforce matching school; nullable references only when explicitly applicable. Unique constraints enforce identity and canonical operation; range/overlap and aggregate checks use DB-enforced constraints where feasible, coordinated service locks otherwise. Do not claim executable SQL or exact index/exclusion compatibility.

### Registration and assignment
1. Validate trusted school/actor, M05 permission, compatible M09 designation and employment type, initial appointment authority, staff identity review and expected revision.
2. Acquire agreed shared staff identity/sequence lock and M05 guard in deterministic project-wide order. Create/reuse staff only if review permits; create teacher extension, initial HR appointment, qualifications/experience/expertise as applicable, validated file references. All required writes and audit/outbox atomic. Do not create user automatically.
3. For teaching assignment, lock affected teacher and academic context, re-read eligibility, year/class/medium/group/class-subject and existing intervals; apply only authorized effective change. Update applicable M05 authorization revision in same transaction. Dispatch canonical TeacherAssignmentChanged after commit.
4. M14/M15 consume fresh authorized constraint context and review affected future routine. Published historical routine/exam never automatically rewritten.

### Calculation examples
Five configured daily limits of 5, published slot counts 5+4+5+3+4=21, weekly limit 25 gives 4 remaining weekly; with 4 today, min(5−4,25−21)=1 additional slot within both numeric limits. This is not eligibility until availability, approved leave, actual assignment and collision checks pass. If a limit is missing, display unresolved policy rather than unlimited.
Subject expertise Mathematics + Physics does not confer VI-A Physics when actual assignments are VI-A Mathematics and IX-B Physics. Class teacher access is independently scoped.
## Planned database tests
| Test ID | Object | Expected |
| --- | --- | --- |
| TC-DT-001 | teachers | U(staff_id); teacher type; positive limits when set; cross-school references denied; referenced history retained |
| TC-DT-002 | teacher_expertise | U(teacher_id,subject_id); cross-school references denied; referenced history retained |
| TC-DT-003 | teacher_assignments | No duplicate overlapping assignment; class-subject matches class-section; cross-school references denied; referenced history retained |
| TC-DT-004 | class_teacher_assignments | One effective class teacher per class-section unless approved policy; cross-school references denied; referenced history retained |
| TC-DT-005 | teacher_availability | M04 zero-based weekday 0..6 (Mon=0, Sun=6); end>start; overlap validation; cross-school references denied; referenced history retained |
| TC-DT-006 | staff | U(school_id,staff_code); restrict NID; designation type matches; cross-school references denied; referenced history retained |
| TC-DT-007 | staff_qualifications | Valid year; cross-school references denied; referenced history retained |
| TC-DT-008 | staff_experiences | End >= start; cross-school references denied; referenced history retained |
| TC-DT-009 | staff_documents | Private; cross-school references denied; referenced history retained |

## Migration dependencies
Phase 01 core schools, custom user before initial migrations, shared media/audit/outbox. Phase 02 M04/M05. Phase 03 M12 academic masters, staged cross-module FKs. Phase 04 common staff/HR master bootstrap then M07/M08 and M09 shared service with no circular initial appointment requirement. Phase 05 M10/M11 after M06/M12/M05. Exact migration order unresolved at implementation; no code/migration now.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| TC-SC-001 | staff_code_sequences | NEW shared M07/M08; single owner staff core | last_allocated NUMERIC(36,0) NOT NULL DEFAULT 0 | U(school_id); >=0; prefix STF- leaves 36 digits; sequence overflow fails; legacy collision scan | B-01 |
| TC-SC-002 | staff_identity_reviews | NEW shared staff core | operation_reference UUID R; candidate_staff_id UUID NULL; resolved_staff_id UUID NULL; decision VARCHAR(30) R default pending; input_fingerprint VARCHAR(128) R; reason VARCHAR(1000) C; evidence_file_id UUID NULL; reviewed_by UUID NULL; reviewed_at TIMESTAMPTZ NULL | Tenant-safe refs; unique operation/reference/candidate as applicable; decision and actor/time coherent; protected fingerprint/evidence; no NID copied | B-02 |
| TC-SC-003 | staff_operation_receipts | NEW shared staff core | operation_reference UUID R; operation_type VARCHAR(40) R; request_fingerprint VARCHAR(128) R; staff_id UUID R; committed_at TIMESTAMPTZ R; safe_result_summary JSONB R | U(school_id,operation_type,operation_reference); committed success only; changed fingerprint conflict | B-03/B-16 |
| TC-SC-004 | staff | EXTEND shared | revision BIGINT R default 1 | Positive; staff_code immutable; same-school references; verified staff_type mutually exclusive with extension; normalized NID unique nonblank after legacy cleanup | B-01/B-02/B-03 |
| TC-SC-005 | staff_qualifications / staff_experiences | EXTEND shared | revision BIGINT R default 1; archived_at TIMESTAMPTZ NULL; supersedes_id UUID NULL self-FK per table | No cross-staff predecessor/cycle; prior referenced rows preserved; valid qualification/year and experience end>=start | B-03 |
| TC-SC-006 | staff_documents | EXTEND shared | supersedes_document_id UUID NULL; archived_at TIMESTAMPTZ NULL | Same staff replacement; no cycle; private refs | B-15/B-16 |
| TC-SC-007 | teacher_availability | EXTEND M07 | effective_from DATE R; effective_to DATE NULL; revision BIGINT R default 1 | Year bounds; date interval [from,to), time [start,end); exclude overlap in same teacher/year/weekday/effective dates, DB range or equivalent | B-05 |
| TC-SC-008 | teacher_workload_policies | NEW M07 | teacher_id UUID R; academic_year_id UUID R; max_daily_periods SMALLINT NULL; max_weekly_periods SMALLINT NULL; effective_from DATE R; effective_to DATE NULL | Positive when set; daily<=weekly when both; nonoverlap teacher/year; teachers limits current projection, history resolver authoritative | B-05 |
| TC-SC-009 | teacher_assignments / class_teacher_assignments | RETAIN M07/M12 shared | Existing effective_from/to; no new duplicate assignment master | Same-year/medium/class/group subject match; exclude overlapping same teacher/pair; at most one class teacher per section | B-04 |

## R2 input and output storage traceability
| Control | Field | Storage/handling |
| --- | --- | --- |
| TC-IN-001 | Bangla name | staff.name_bn |
| TC-IN-002 | English name | staff.name_en |
| TC-IN-003 | DOB | staff.dob |
| TC-IN-004 | Gender | staff.gender |
| TC-IN-005 | Photo | staff.photo_id |
| TC-IN-006 | Phone | staff.phone |
| TC-IN-007 | Email | staff.email |
| TC-IN-008 | Address | staff.address |
| TC-IN-009 | Designation | staff.designation_id / M09 appointment |
| TC-IN-010 | Employment type | staff.employment_type_id |
| TC-IN-011 | Joining date | staff.joining_date |
| TC-IN-012 | NID | staff.nid |
| TC-IN-013 | MPO index | teachers.mpo_index |
| TC-IN-014 | NTRCA registration | teachers.ntrca_registration |
| TC-IN-015 | Qualification degree | staff_qualifications.degree |
| TC-IN-016 | Qualification institution | staff_qualifications.institution |
| TC-IN-017 | Qualification subject | staff_qualifications.subject |
| TC-IN-018 | Passing year | staff_qualifications.passing_year |
| TC-IN-019 | Qualification result | staff_qualifications.result |
| TC-IN-020 | Experience employer | staff_experiences.institution |
| TC-IN-021 | Experience designation | staff_experiences.designation |
| TC-IN-022 | Experience start | staff_experiences.start_date |
| TC-IN-023 | Experience end | staff_experiences.end_date |
| TC-IN-024 | Subject expertise | teacher_expertise.subject_id |
| TC-IN-025 | Assigned class-section | teacher_assignments.class_section_id |
| TC-IN-026 | Assigned subject | teacher_assignments.class_subject_id |
| TC-IN-027 | Assignment academic year | class_sections.academic_year_id |
| TC-IN-028 | Class teacher assignment | class_teacher_assignments.class_section_id |
| TC-IN-029 | Availability day | teacher_availability.weekday |
| TC-IN-030 | Availability start | teacher_availability.start_time |
| TC-IN-031 | Availability end | teacher_availability.end_time |
| TC-IN-032 | Availability type | teacher_availability.availability_type |
| TC-IN-033 | Maximum daily periods | teachers.max_daily_periods |
| TC-IN-034 | Maximum weekly periods | teachers.max_weekly_periods |
| TC-IN-035 | Documents | staff_documents.file_id |
| TC-IN-036 | Staff status | staff.status (HR controlled) |
| TC-X-001 | Existing staff reference | staff.id |
| TC-X-002 | Duplicate review decision | Shared protected staff_identity_reviews (B-02 candidate) |
| TC-X-003 | Review/change reason | audit or appropriate record |
| TC-X-004 | Effective from | teacher_assignments/class_teacher_assignments.effective_from |
| TC-X-005 | Effective to | teacher_assignments/class_teacher_assignments.effective_to |
| TC-X-006 | Qualification reference | staff_qualifications.id |
| TC-X-007 | Experience reference | staff_experiences.id |
| TC-X-008 | Availability year | teacher_availability.academic_year_id |
| TC-X-009 | Document type | staff_documents.document_type |
| TC-X-010 | Document reference | staff_documents.id |
| TC-X-011 | Target routine slot | M14 published slot reference |
| TC-X-012 | Report format | transient |
| TC-X-013 | Confirm action | transient |
| TC-NX-001 | Availability effective from/to | teacher_availability effective_from/to |
| TC-NX-002 | Workload policy effective from/to | teacher_workload_policies |
| TC-NX-003 | Staff operation reference | staff_operation_receipts |
| TC-NX-004 | Identity review evidence | staff_identity_reviews.evidence_file_id |
| TC-FLT-001 | Search | Transient authorized query |
| TC-FLT-002 | Designation | Transient authorized query |
| TC-FLT-003 | Employment type | Transient authorized query |
| TC-FLT-004 | Staff status | Transient authorized query |
| TC-FLT-005 | Academic year | Transient authorized query |
| TC-FLT-006 | Medium | Transient authorized query |
| TC-FLT-007 | Class-section | Transient authorized query |
| TC-FLT-008 | Expertise subject | Transient authorized query |
| TC-FLT-009 | Assigned subject | Transient authorized query |
| TC-FLT-010 | Reference date | Transient authorized query |
| TC-FLT-011 | Teacher reference | Transient authorized query |
| TC-FLT-012 | Report type | Transient authorized query |
| TC-FLT-013 | Pagination/sort | Transient authorized query |
| TC-A-001 | Institution/actor | Server-derived / protected |
| TC-A-002 | Teacher/staff ID and code | Server-derived / protected |
| TC-A-003 | Service duration | Server-derived / protected |
| TC-A-004 | Assignment scope | Server-derived / protected |
| TC-A-005 | Current account link | Server-derived / protected |
| TC-A-006 | Workload | Server-derived / protected |
| TC-A-007 | Substitute eligibility result | Server-derived / protected |
| TC-A-008 | Revision and dependencies | Server-derived / protected |
| TC-A-009 | Audit timestamps | Server-derived / protected |

| Output/report | Name | Source |
| --- | --- | --- |
| TC-OUT-001 | Teacher list | staff,teachers, M09, M12 |
| TC-OUT-002 | Teacher editor outcome | staff,teachers,qualification/experience |
| TC-OUT-003 | Teacher profile | staff,teachers,M09,M05 |
| TC-OUT-004 | Qualifications/experience | staff_qualifications,staff_experiences |
| TC-OUT-005 | Expertise list | teacher_expertise,subjects |
| TC-OUT-006 | Assignment roster | teacher_assignments,class_teacher_assignments,M12 |
| TC-OUT-007 | Availability/workload | teacher_availability,teachers,M14/M15,M09 |
| TC-OUT-008 | Academic activity | M14/M15,M20,M17 |
| TC-OUT-009 | Document list | staff_documents,media_files |
| TC-OUT-010 | Service history | M09 staff_appointments/staff_service_events; M07 assignments |
| TC-OUT-011 | Report preview | Applicable dataset,M04 |
| TC-OUT-012 | Total teachers | teachers + staff |
| TC-OUT-013 | Active teachers | staff + effective HR |
| TC-OUT-014 | Non-active teachers | staff + effective HR |
| TC-OUT-015 | Teachers on leave | M09 approved leave |
| TC-OUT-016 | Assigned classes/subjects | teacher_assignments |
| TC-OUT-017 | Service duration | staff.joining_date,M09 |
| TC-OUT-018 | Daily/weekly scheduled periods | M14/M15 published version |
| TC-OUT-019 | Substitute candidates | M07,M09,M14/M15,M12 |
| TC-OUT-020 | Question contribution count | M17 |
| TC-OUT-021 | Account status | M05 |
| TC-RPT-001 | Teacher Directory | Applicable source and M04/M05 |
| TC-RPT-002 | Qualification Report | Applicable source and M04/M05 |
| TC-RPT-003 | Service History Report | Applicable source and M04/M05 |
| TC-RPT-004 | Subject-wise Teacher List | Applicable source and M04/M05 |

## R2 constraint and index candidates
| Constraint group ID | Object | Constraint/enforcement | Index consideration |
| --- | --- | --- | --- |
| TC-DCX-001 | staff_code_sequences | U(school_id); >=0; prefix STF- leaves 36 digits; sequence overflow fails; legacy collision scan | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-002 | staff_identity_reviews | Tenant-safe refs; unique operation/reference/candidate as applicable; decision and actor/time coherent; protected fingerprint/evidence; no NID copied | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-003 | staff_operation_receipts | U(school_id,operation_type,operation_reference); committed success only; changed fingerprint conflict | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-004 | staff | Positive; staff_code immutable; same-school references; verified staff_type mutually exclusive with extension; normalized NID unique nonblank after legacy cleanup | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-005 | staff_qualifications / staff_experiences | No cross-staff predecessor/cycle; prior referenced rows preserved; valid qualification/year and experience end>=start | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-006 | staff_documents | Same staff replacement; no cycle; private refs | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-007 | teacher_availability | Year bounds; date interval [from,to), time [start,end); exclude overlap in same teacher/year/weekday/effective dates, DB range or equivalent | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-008 | teacher_workload_policies | Positive when set; daily<=weekly when both; nonoverlap teacher/year; teachers limits current projection, history resolver authoritative | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| TC-DCX-009 | teacher_assignments / class_teacher_assignments | Same-year/medium/class/group subject match; exclude overlapping same teacher/pair; at most one class teacher per section | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| TC-WFLOW-001 | Staff registration | new → committed | M05 registration and initial HR appointment authority; compatible type, evidence-reviewed identity, required expertise | staff/teachers/shared records + appointment + receipt/audit/outbox | Any write failure rolls back; no account auto-create |
| TC-WFLOW-002 | Existing staff reuse | review pending → reuse/correct/cancel | Same school, verified same-type identity, current fingerprint; no new overlapping appointment | Use existing UUID/code; attach missing valid extension or return prior outcome | Opposite type or stale fingerprint blocks |
| TC-WFLOW-003 | Teaching assignment | proposed → effective → ended | Actual valid pair, approved effective appointment, no duplicate overlapping interval, M05 scope | Create/close interval; coordinate auth revision; publish canonical event after commit | No past routine/exam rewrite |
| TC-WFLOW-004 | Class teacher replacement | effective A → ended A + effective B | One effective class teacher per section; B eligible; review impact, same boundary date | Close A and create B atomically; retain history | Concurrent competing replacement blocked |
| TC-WFLOW-005 | Availability update | proposed → validated → effective | Academic year, date and time ranges, no overlap; impact review | Close old effective interval; create successor; event to routine | Missing policy unknown, no solver write |
| TC-WFLOW-006 | Substitute screening | target selected → candidates / unavailable | M14 effective slot, required subject, M09 approved leave, exact pair or authorized temporary assignment path, availability, workload | Read-only candidate reasons; M14 handoff | Busy/unavailable/unknown candidate not called eligible |
| TC-WFLOW-007 | Account link | unlinked → authorized M05 link | Verified staff identity, current authority, unique staff link | M05 owns link; no student-only provisioning record | Failure retains staff, no false active account |
| TC-WFLOW-008 | Employment change | HR proposed → approved → applied effective | M09 owns approval/application; effective dates | M07 reads current HR source and impacts, M05 guard | No direct status bypass; historical records preserved |

New objects are candidate designs only; shared staff objects defined once in M07, HR owns effective appointments/leave, M10/M11 share admission. Existing M06/M05 tables are reused without schema amendment. PostgreSQL composite tenant-safe FKs, exclusion constraints or equivalent service locks verified in Phase 01. Never store files binary in DB; protected media stage and reconcile.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
