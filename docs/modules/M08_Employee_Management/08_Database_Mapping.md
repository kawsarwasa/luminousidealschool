# M08-08 — Database Mapping

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Database object register
Existing baseline objects below are design references, not actual tables. Shared M07–M09 staff objects defined once; M07/M12 shared assignment objects once; M10/M11 shared admission objects once.

| ID | Table | Classification | Baseline constraints | Index candidates (deduplicate) |
| --- | --- | --- | --- | --- |
| EM-DB-001 | employees | Module-specific baseline | U(staff_id); employee type | staff_id (unique); school_id,department_id |
| EM-DB-002 | employee_duties | Module-specific baseline | End>=start | school_id,employee_id,start_date,end_date |
| EM-DB-003 | staff | Shared baseline; reuse | U(school_id,staff_code); restrict NID; designation type matches | school_id,staff_code (unique); school_id,staff_type,status; school_id,designation_id; scoped normalized names |
| EM-DB-004 | staff_qualifications | Shared baseline; reuse | Valid year | school_id,staff_id,passing_year |
| EM-DB-005 | staff_experiences | Shared baseline; reuse | End >= start | school_id,staff_id,start_date |
| EM-DB-006 | staff_documents | Shared baseline; reuse | Private | school_id,staff_id,document_type |

## Baseline column specification
Common tenant-scoped UUID id, school_id, created_at/updated_at, nullable applicable created_by/updated_by per approved common convention. Composite tenant-safe FK/equivalent and referenced history protection; exact DDL pending.

### EM-DB-001 — `employees`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| department_id | UUID | NULL | departments.id |

### EM-DB-002 — `employee_duties`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| employee_id | UUID | R | employees.id |
| duty_title | VARCHAR(160) | R | — |
| description | TEXT | NULL | — |
| start_date | DATE | R | — |
| end_date | DATE | NULL | — |

### EM-DB-003 — `staff`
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

### EM-DB-004 — `staff_qualifications`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| degree | VARCHAR(160) | R | — |
| institution | VARCHAR(200) | R | — |
| subject | VARCHAR(160) | NULL | — |
| passing_year | SMALLINT | NULL | — |
| result | VARCHAR(80) | NULL | — |

### EM-DB-005 — `staff_experiences`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| institution | VARCHAR(200) | R | — |
| designation | VARCHAR(120) | R | — |
| start_date | DATE | R | — |
| end_date | DATE | NULL | — |

### EM-DB-006 — `staff_documents`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| document_type | VARCHAR(40) | R | — |
| file_id | UUID | R | media_files.id |

## Proposed extensions / schema gaps (not approved)
| ID | Object | Candidate change | Reason |
| --- | --- | --- | --- |
| EM-DDF-001 | employee_duties | Revision/history correction strategy pending | Preserve duty history; no second HR duty table |
| EM-DDF-002 | employees | Department historical change representation pending | M09 effective service record; baseline only current department |
| EM-DDF-003 | staff and shared extensions | Reuse M07 candidates; no duplicate proposal | Common staff sequence, review, revision and document lifecycle |

## Input-to-storage traceability
| ID | Field | Storage / service |
| --- | --- | --- |
| EM-IN-001 | Bangla name | staff.name_bn |
| EM-IN-002 | English name | staff.name_en |
| EM-IN-003 | Photo | staff.photo_id |
| EM-IN-004 | DOB | staff.dob |
| EM-IN-005 | Gender | staff.gender |
| EM-IN-006 | NID | staff.nid |
| EM-IN-007 | Phone | staff.phone |
| EM-IN-008 | Email | staff.email |
| EM-IN-009 | Address | staff.address |
| EM-IN-010 | Designation | staff.designation_id / M09 appointment |
| EM-IN-011 | Department | employees.department_id |
| EM-IN-012 | Employment type | staff.employment_type_id |
| EM-IN-013 | Joining date | staff.joining_date |
| EM-IN-014 | Qualification degree | staff_qualifications.degree |
| EM-IN-015 | Qualification institution | staff_qualifications.institution |
| EM-IN-016 | Qualification subject | staff_qualifications.subject |
| EM-IN-017 | Passing year | staff_qualifications.passing_year |
| EM-IN-018 | Qualification result | staff_qualifications.result |
| EM-IN-019 | Experience employer | staff_experiences.institution |
| EM-IN-020 | Experience designation | staff_experiences.designation |
| EM-IN-021 | Experience start | staff_experiences.start_date |
| EM-IN-022 | Experience end | staff_experiences.end_date |
| EM-IN-023 | Duty title | employee_duties.duty_title |
| EM-IN-024 | Duty description | employee_duties.description |
| EM-IN-025 | Duty start | employee_duties.start_date |
| EM-IN-026 | Duty end | employee_duties.end_date |
| EM-IN-027 | Documents | staff_documents.file_id |
| EM-IN-028 | Staff status | staff.status via HR |
| EM-X-001 | Existing staff reference | staff.id |
| EM-X-002 | Duplicate review decision | Shared protected staff_identity_reviews (B-02 candidate) |
| EM-X-003 | Change/review reason | audit or relevant record |
| EM-X-004 | Qualification row reference | staff_qualifications.id |
| EM-X-005 | Experience row reference | staff_experiences.id |
| EM-X-006 | Duty reference | employee_duties.id |
| EM-X-007 | Document type | staff_documents.document_type |
| EM-X-008 | Document reference | staff_documents.id |
| EM-X-009 | Report format | transient |
| EM-X-010 | Confirm action | transient |

## Output-to-source traceability
| ID | Output | Source |
| --- | --- | --- |
| EM-OUT-001 | Employee list | staff,employees,M09 |
| EM-OUT-002 | Editor outcome | staff,employees |
| EM-OUT-003 | Employee profile | staff,employees,M09,M05 |
| EM-OUT-004 | Qualification/experience list | staff_qualifications,staff_experiences |
| EM-OUT-005 | Duty list | employee_duties |
| EM-OUT-006 | Documents | staff_documents,media_files |
| EM-OUT-007 | Service history | staff_appointments,staff_service_events |
| EM-OUT-008 | Report preview | Applicable dataset,M04 |
| EM-OUT-009 | Total employees | employees,staff |
| EM-OUT-010 | Active employees | staff,M09 |
| EM-OUT-011 | Non-active employees | staff,M09 |
| EM-OUT-012 | Employees on leave | M09 approved leave |
| EM-OUT-013 | Service duration | M09 |
| EM-OUT-014 | Account result | M05 |
| EM-OUT-015 | Current duty count | employee_duties |

## Relationship and constraint enforcement
For each FK in column register, enforce matching school; nullable references only when explicitly applicable. Unique constraints enforce identity and canonical operation; range/overlap and aggregate checks use DB-enforced constraints where feasible, coordinated service locks otherwise. Do not claim executable SQL or exact index/exclusion compatibility.

### Registration and duty
1. Resolve compatible department/designation/type from M09, authorized school/actor, identity and expected revision. Reuse same shared sequence and identity review as M07.
2. Commit staff, employee extension, applicable initial appointment, repeating rows, private file references, audit/outbox together; failed appointment rolls back new staff.
3. Duty: verify target employee, authorized operation and start/end; lock target and current duty revision; record effective change, preserve history, commit audit/outbox. HR screen calls this same duty service.
4. Account provisioning and eligibility handled by M05; M09 effective employment state, not duty presence, drives employment eligibility.

### Calculation examples
A duty from 10 Jan to 10 Jan is valid under master end>=start. A duty with no end is open; historical view on an earlier date must not use a later duty as current. A list joined to three qualifications and two duties still has one distinct employee, not six. Approved leave is an overlapping subset of active employment, not an additional exclusive employee status.
## Planned database tests
| Test ID | Object | Expected |
| --- | --- | --- |
| EM-DT-001 | employees | U(staff_id); employee type; cross-school references denied; referenced history retained |
| EM-DT-002 | employee_duties | End>=start; cross-school references denied; referenced history retained |
| EM-DT-003 | staff | U(school_id,staff_code); restrict NID; designation type matches; cross-school references denied; referenced history retained |
| EM-DT-004 | staff_qualifications | Valid year; cross-school references denied; referenced history retained |
| EM-DT-005 | staff_experiences | End >= start; cross-school references denied; referenced history retained |
| EM-DT-006 | staff_documents | Private; cross-school references denied; referenced history retained |

## Migration dependencies
Phase 01 core schools, custom user before initial migrations, shared media/audit/outbox. Phase 02 M04/M05. Phase 03 M12 academic masters, staged cross-module FKs. Phase 04 common staff/HR master bootstrap then M07/M08 and M09 shared service with no circular initial appointment requirement. Phase 05 M10/M11 after M06/M12/M05. Exact migration order unresolved at implementation; no code/migration now.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| EM-SC-001 | staff and shared staff tables | REUSE M07 staff core | Exact proposed schema in M07-08; no repeated physical objects | Same identity/qualification/experience/document, sequences/review/receipt; M09 effective appointment | B-01–03 |
| EM-SC-002 | employees | RETAIN M08 | Existing staff_id/department_id; department current projection | U(staff_id), type employee; same school; department compatible with effective appointment | B-06 |
| EM-SC-003 | employee_duties | EXTEND M08 | revision BIGINT R default 1; supersedes_duty_id UUID NULL self-FK; voided_at TIMESTAMPTZ NULL | End>=start inclusive; no cross-employee successor; exact duplicate current duty blocked; distinct overlapping duties allowed | B-06 |

## R2 input and output storage traceability
| Control | Field | Storage/handling |
| --- | --- | --- |
| EM-IN-001 | Bangla name | staff.name_bn |
| EM-IN-002 | English name | staff.name_en |
| EM-IN-003 | Photo | staff.photo_id |
| EM-IN-004 | DOB | staff.dob |
| EM-IN-005 | Gender | staff.gender |
| EM-IN-006 | NID | staff.nid |
| EM-IN-007 | Phone | staff.phone |
| EM-IN-008 | Email | staff.email |
| EM-IN-009 | Address | staff.address |
| EM-IN-010 | Designation | staff.designation_id / M09 appointment |
| EM-IN-011 | Department | employees.department_id |
| EM-IN-012 | Employment type | staff.employment_type_id |
| EM-IN-013 | Joining date | staff.joining_date |
| EM-IN-014 | Qualification degree | staff_qualifications.degree |
| EM-IN-015 | Qualification institution | staff_qualifications.institution |
| EM-IN-016 | Qualification subject | staff_qualifications.subject |
| EM-IN-017 | Passing year | staff_qualifications.passing_year |
| EM-IN-018 | Qualification result | staff_qualifications.result |
| EM-IN-019 | Experience employer | staff_experiences.institution |
| EM-IN-020 | Experience designation | staff_experiences.designation |
| EM-IN-021 | Experience start | staff_experiences.start_date |
| EM-IN-022 | Experience end | staff_experiences.end_date |
| EM-IN-023 | Duty title | employee_duties.duty_title |
| EM-IN-024 | Duty description | employee_duties.description |
| EM-IN-025 | Duty start | employee_duties.start_date |
| EM-IN-026 | Duty end | employee_duties.end_date |
| EM-IN-027 | Documents | staff_documents.file_id |
| EM-IN-028 | Staff status | staff.status via HR |
| EM-X-001 | Existing staff reference | staff.id |
| EM-X-002 | Duplicate review decision | Shared protected staff_identity_reviews (B-02 candidate) |
| EM-X-003 | Change/review reason | audit or relevant record |
| EM-X-004 | Qualification row reference | staff_qualifications.id |
| EM-X-005 | Experience row reference | staff_experiences.id |
| EM-X-006 | Duty reference | employee_duties.id |
| EM-X-007 | Document type | staff_documents.document_type |
| EM-X-008 | Document reference | staff_documents.id |
| EM-X-009 | Report format | transient |
| EM-X-010 | Confirm action | transient |
| EM-NX-001 | Staff operation reference | staff_operation_receipts |
| EM-NX-002 | Identity review evidence | staff_identity_reviews.evidence_file_id |
| EM-NX-003 | Duty correction target | employee_duties.supersedes_duty_id |
| EM-FLT-001 | Search | Transient authorized query |
| EM-FLT-002 | Department | Transient authorized query |
| EM-FLT-003 | Designation | Transient authorized query |
| EM-FLT-004 | Employment type | Transient authorized query |
| EM-FLT-005 | Staff status | Transient authorized query |
| EM-FLT-006 | Reference date | Transient authorized query |
| EM-FLT-007 | Employee reference | Transient authorized query |
| EM-FLT-008 | Duty state | Transient authorized query |
| EM-FLT-009 | Report type | Transient authorized query |
| EM-FLT-010 | Pagination/sort | Transient authorized query |
| EM-A-001 | Institution/actor | Server-derived / protected |
| EM-A-002 | Employee/staff ID and code | Server-derived / protected |
| EM-A-003 | Service duration | Server-derived / protected |
| EM-A-004 | Effective appointment/status | Server-derived / protected |
| EM-A-005 | Duty state | Server-derived / protected |
| EM-A-006 | Account link/status | Server-derived / protected |
| EM-A-007 | Revision/dependency result | Server-derived / protected |
| EM-A-008 | Audit timestamps | Server-derived / protected |

| Output/report | Name | Source |
| --- | --- | --- |
| EM-OUT-001 | Employee list | staff,employees,M09 |
| EM-OUT-002 | Editor outcome | staff,employees |
| EM-OUT-003 | Employee profile | staff,employees,M09,M05 |
| EM-OUT-004 | Qualification/experience list | staff_qualifications,staff_experiences |
| EM-OUT-005 | Duty list | employee_duties |
| EM-OUT-006 | Documents | staff_documents,media_files |
| EM-OUT-007 | Service history | staff_appointments,staff_service_events |
| EM-OUT-008 | Report preview | Applicable dataset,M04 |
| EM-OUT-009 | Total employees | employees,staff |
| EM-OUT-010 | Active employees | staff,M09 |
| EM-OUT-011 | Non-active employees | staff,M09 |
| EM-OUT-012 | Employees on leave | M09 approved leave |
| EM-OUT-013 | Service duration | M09 |
| EM-OUT-014 | Account result | M05 |
| EM-OUT-015 | Current duty count | employee_duties |
| EM-RPT-001 | Employee Directory | Applicable source and M04/M05 |
| EM-RPT-002 | Department/Designation List | Applicable source and M04/M05 |
| EM-RPT-003 | Duty List | Applicable source and M04/M05 |
| EM-RPT-004 | Individual Employee Profile | Applicable source and M04/M05 |
| EM-RPT-005 | Employment History | Applicable source and M04/M05 |

## R2 constraint and index candidates
| Constraint group ID | Object | Constraint/enforcement | Index consideration |
| --- | --- | --- | --- |
| EM-DCX-001 | staff and shared staff tables | Same identity/qualification/experience/document, sequences/review/receipt; M09 effective appointment | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| EM-DCX-002 | employees | U(staff_id), type employee; same school; department compatible with effective appointment | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| EM-DCX-003 | employee_duties | End>=start inclusive; no cross-employee successor; exact duplicate current duty blocked; distinct overlapping duties allowed | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| EM-WFLOW-001 | Registration | new → committed | M05 + initial HR authority, verified same-type identity, valid department/designation | Shared staff+employees+appointment+receipt/audit | No duplicate or partial staff |
| EM-WFLOW-002 | Department transfer | proposed → HR approved/applied | M09 compatible department/designation/date | New appointment, update employee projection on effective date | No silent mismatch or old history rewrite |
| EM-WFLOW-003 | Duty assignment | proposed → effective / future | Employee eligible, nonblank title, inclusive date bounds, no exact duplicate | Canonical employee_duties record + audit | Invalid dates or stale revision blocked |
| EM-WFLOW-004 | End/correct duty | effective → ended / corrected | Reason and current revision; end>=start; referenced records reviewed | Close interval or successor correction, preserve original | No hard delete; same-day permitted |
| EM-WFLOW-005 | Account link/status | unlinked → linked; effective HR change | M05 owns unique link, M09 status effective | Reevaluate affected grants, preserve other grants | No blanket disable based solely on employee type |
| EM-WFLOW-006 | Document replacement | current → archived + successor | File-specific authority, same staff, valid private staged file | Attach successor, archive old reference atomically | No raw public URL, no cross-staff replacement |

New objects are candidate designs only; shared staff objects defined once in M07, HR owns effective appointments/leave, M10/M11 share admission. Existing M06/M05 tables are reused without schema amendment. PostgreSQL composite tenant-safe FKs, exclusion constraints or equivalent service locks verified in Phase 01. Never store files binary in DB; protected media stage and reconcile.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
