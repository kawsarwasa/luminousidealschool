# M09-08 — Database Mapping

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Database object register
Existing baseline objects below are design references, not actual tables. Shared M07–M09 staff objects defined once; M07/M12 shared assignment objects once; M10/M11 shared admission objects once.

| ID | Table | Classification | Baseline constraints | Index candidates (deduplicate) |
| --- | --- | --- | --- | --- |
| HR-DB-001 | departments | Module-specific baseline | U(school_id,name) | school_id,name (unique) |
| HR-DB-002 | designations | Module-specific baseline | U(school_id,staff_type,name) | school_id,staff_type,name (unique); school_id,department_id |
| HR-DB-003 | employment_types | Module-specific baseline | U(school_id,name) | school_id,name (unique) |
| HR-DB-004 | staff_appointments | Module-specific baseline | Nonoverlapping primary appointment; date check | school_id,staff_id,effective_from |
| HR-DB-005 | leave_types | Module-specific baseline | U(school_id,name,applicable_staff_type); explicit working/calendar policy | school_id,name,applicable_staff_type (unique) |
| HR-DB-006 | leave_entitlements | Module-specific baseline | U(staff_id,year,type); >=0 | staff_id,academic_year_id,leave_type_id (unique) |
| HR-DB-007 | leave_applications | Module-specific baseline | End>=start; no overlapping approved leave; balance transactional | school_id,staff_id,start_date,end_date,status; school_id,entitlement_id,status |
| HR-DB-008 | leave_adjustments | Module-specific baseline | Append-only; nonzero; valid balance | school_id,entitlement_id,created_at |
| HR-DB-009 | staff_salary_records | Module-specific baseline | >=0; nonoverlap; restricted; no payroll | school_id,staff_id,effective_from |
| HR-DB-010 | staff_service_events | Module-specific baseline | Append-only; authorized separation | school_id,staff_id,effective_date |
| HR-DB-011 | staff | Shared baseline; reuse | U(school_id,staff_code); restrict NID; designation type matches | school_id,staff_code (unique); school_id,staff_type,status; school_id,designation_id; scoped normalized names |
| HR-DB-012 | employee_duties | Shared baseline; reuse | End>=start | school_id,employee_id,start_date,end_date |
| HR-DB-013 | teacher_assignments | Shared baseline; reuse | No duplicate overlapping assignment; class-subject matches class-section | school_id,teacher_id,effective_from; school_id,class_section_id,class_subject_id,effective_from |
| HR-DB-014 | class_teacher_assignments | Shared baseline; reuse | One effective class teacher per class-section unless approved policy | school_id,class_section_id,effective_from; school_id,teacher_id |

## Baseline column specification
Common tenant-scoped UUID id, school_id, created_at/updated_at, nullable applicable created_by/updated_by per approved common convention. Composite tenant-safe FK/equivalent and referenced history protection; exact DDL pending.

### HR-DB-001 — `departments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| name | VARCHAR(100) | R | — |
| description | TEXT | NULL | — |
| is_active | BOOLEAN | R default true | — |

### HR-DB-002 — `designations`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| name | VARCHAR(100) | R | — |
| staff_type | VARCHAR(20) | R | — |
| department_id | UUID | NULL | departments.id |
| rank | SMALLINT | NULL | — |

### HR-DB-003 — `employment_types`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| name | VARCHAR(80) | R | — |
| description | TEXT | NULL | — |

### HR-DB-004 — `staff_appointments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| designation_id | UUID | R | designations.id |
| effective_from | DATE | R | — |
| effective_to | DATE | NULL | — |
| order_file_id | UUID | NULL | media_files.id |

### HR-DB-005 — `leave_types`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| name | VARCHAR(80) | R | — |
| applicable_staff_type | VARCHAR(20) | R | — |
| day_count_policy | VARCHAR(20) | R | — |

### HR-DB-006 — `leave_entitlements`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| academic_year_id | UUID | R | academic_years.id |
| leave_type_id | UUID | R | leave_types.id |
| entitled_days | NUMERIC(7,2) | R | — |

### HR-DB-007 — `leave_applications`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| leave_type_id | UUID | R | leave_types.id |
| entitlement_id | UUID | NULL | leave_entitlements.id |
| start_date | DATE | R | — |
| end_date | DATE | R | — |
| counted_days | NUMERIC(7,2) | NULL | — |
| reason | TEXT | NULL | — |
| file_id | UUID | NULL | media_files.id |
| status | VARCHAR(20) | R default pending | — |
| approved_by | UUID | NULL | users.id |
| decided_at | TIMESTAMPTZ | NULL | — |
| decision_remarks | TEXT | NULL | — |

### HR-DB-008 — `leave_adjustments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| entitlement_id | UUID | R | leave_entitlements.id |
| adjusted_days | NUMERIC(7,2) | R | — |
| reason | TEXT | R | — |
| approved_by | UUID | R | users.id |

### HR-DB-009 — `staff_salary_records`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| amount | NUMERIC(12,2) | R | — |
| effective_from | DATE | R | — |
| effective_to | DATE | NULL | — |
| remarks | TEXT | NULL | — |

### HR-DB-010 — `staff_service_events`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| staff_id | UUID | R | staff.id |
| event_type | VARCHAR(30) | R | — |
| effective_date | DATE | R | — |
| old_designation_id | UUID | NULL | designations.id |
| new_designation_id | UUID | NULL | designations.id |
| remarks | TEXT | NULL | — |
| order_file_id | UUID | NULL | media_files.id |

### HR-DB-011 — `staff`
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

### HR-DB-012 — `employee_duties`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| employee_id | UUID | R | employees.id |
| duty_title | VARCHAR(160) | R | — |
| description | TEXT | NULL | — |
| start_date | DATE | R | — |
| end_date | DATE | NULL | — |

### HR-DB-013 — `teacher_assignments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| teacher_id | UUID | R | teachers.id |
| class_section_id | UUID | R | class_sections.id |
| class_subject_id | UUID | R | class_subjects.id |
| effective_from | DATE | R | — |
| effective_to | DATE | NULL | — |

### HR-DB-014 — `class_teacher_assignments`
| Column | Data type | Required/default | FK |
| --- | --- | --- | --- |
| teacher_id | UUID | R | teachers.id |
| class_section_id | UUID | R | class_sections.id |
| effective_from | DATE | R | — |
| effective_to | DATE | NULL | — |

## Proposed extensions / schema gaps (not approved)
| ID | Object | Candidate change | Reason |
| --- | --- | --- | --- |
| HR-DDF-001 | staff_appointments | employment_type_id UUID FK employment_types proposed | Historical type needed; avoid inferring old appointment from current staff field |
| HR-DDF-002 | staff_service_events | Proposed operation_reference UUID and effective status old/new fields (exact enum pending) | Idempotent approved employment transition, future as-of state; no separate staff master |
| HR-DDF-003 | leave_applications | Proposed calendar_version_reference and revision BIGINT; counted_days frozen at approval | Calendar changes must not mutate historical approved count; exact version linkage pending |
| HR-DDF-004 | leave_decisions | NEW candidate: application_id UUID, decision VARCHAR(30), actor_id UUID, decided_at TIMESTAMPTZ, remarks TEXT NULL, correlation/reference UUID | Append-only decision and authorized reversal trail; exact transition policy pending |
| HR-DDF-005 | leave_types/designations/employment_types | Lifecycle/archive metadata proposed; exact shared registry to agree | Referenced history readable, invalid new selection blocked |
| HR-DDF-006 | staff_salary_records | Revision/supersedes reference candidate; exact correction policy pending | No overwrite historical amount; no payroll table |

## Input-to-storage traceability
| ID | Field | Storage / service |
| --- | --- | --- |
| HR-IN-001 | Department name | departments.name |
| HR-IN-002 | Department description | departments.description |
| HR-IN-003 | Designation name | designations.name |
| HR-IN-004 | Designation staff type | designations.staff_type |
| HR-IN-005 | Designation department | designations.department_id |
| HR-IN-006 | Designation rank | designations.rank |
| HR-IN-007 | Employment type name | employment_types.name |
| HR-IN-008 | Appointment staff | staff_appointments.staff_id |
| HR-IN-009 | Appointment designation | staff_appointments.designation_id |
| HR-IN-010 | Appointment start | staff_appointments.effective_from |
| HR-IN-011 | Appointment end | staff_appointments.effective_to |
| HR-IN-012 | Appointment order file | staff_appointments.order_file_id |
| HR-IN-013 | Leave type name | leave_types.name |
| HR-IN-014 | Applicable staff type | leave_types.applicable_staff_type |
| HR-IN-015 | Entitlement staff | leave_entitlements.staff_id |
| HR-IN-016 | Entitlement year | leave_entitlements.academic_year_id |
| HR-IN-017 | Entitlement leave type | leave_entitlements.leave_type_id |
| HR-IN-018 | Entitled days | leave_entitlements.entitled_days |
| HR-IN-019 | Leave request staff | leave_applications.staff_id |
| HR-IN-020 | Leave request type | leave_applications.leave_type_id |
| HR-IN-021 | Leave request from | leave_applications.start_date |
| HR-IN-022 | Leave request to | leave_applications.end_date |
| HR-IN-023 | Leave reason | leave_applications.reason |
| HR-IN-024 | Leave evidence | leave_applications.file_id |
| HR-IN-025 | Decision | leave_applications.status / audit |
| HR-IN-026 | Decision remarks | leave_applications.decision_remarks |
| HR-IN-027 | Promotion staff | staff_service_events.staff_id |
| HR-IN-028 | New designation | staff_service_events.new_designation_id |
| HR-IN-029 | Promotion effective date | staff_service_events.effective_date |
| HR-IN-030 | Salary amount | staff_salary_records.amount |
| HR-IN-031 | Salary effective date | staff_salary_records.effective_from |
| HR-IN-032 | Separation staff | staff_service_events.staff_id |
| HR-IN-033 | Separation type | staff_service_events.event_type |
| HR-IN-034 | Separation date | staff_service_events.effective_date |
| HR-IN-035 | Separation reason | staff_service_events.remarks |
| HR-IN-036 | Separation order file | staff_service_events.order_file_id |
| HR-X-001 | Department active | departments.is_active |
| HR-X-002 | Employment type description | employment_types.description |
| HR-X-003 | Appointment employment type | Proposed staff_appointments.employment_type_id |
| HR-X-004 | Leave day count policy | leave_types.day_count_policy |
| HR-X-005 | Entitlement reference | leave_applications.entitlement_id / leave_adjustments.entitlement_id |
| HR-X-006 | Adjustment days | leave_adjustments.adjusted_days |
| HR-X-007 | Adjustment reason | leave_adjustments.reason |
| HR-X-008 | Salary remarks | staff_salary_records.remarks |
| HR-X-009 | Salary effective end | staff_salary_records.effective_to |
| HR-X-010 | Duty reference | M08 employee_duties.id / M07 assignment reference |
| HR-X-011 | Change reason | Applicable event/audit |
| HR-X-012 | Approval/apply confirmation | transient protected workflow |
| HR-X-013 | Report format | transient |

## Output-to-source traceability
| ID | Output | Source |
| --- | --- | --- |
| HR-OUT-001 | HR overview and staff directory | staff,teachers,employees, M09 |
| HR-OUT-002 | Master registry | departments,designations,employment_types |
| HR-OUT-003 | Appointment view | staff_appointments,staff,designations |
| HR-OUT-004 | Leave settings | leave_types,leave_entitlements |
| HR-OUT-005 | Leave application list | leave_applications |
| HR-OUT-006 | Leave decision review | leave_applications,leave_entitlements,leave_adjustments,M04,M14 |
| HR-OUT-007 | Balance and adjustment view | leave_entitlements,leave_applications,leave_adjustments |
| HR-OUT-008 | Promotion outcome | staff_appointments,staff_service_events |
| HR-OUT-009 | Duty context | M08 employee_duties,M07 assignments |
| HR-OUT-010 | Salary info | staff_salary_records |
| HR-OUT-011 | Separation outcome | staff_service_events,staff_appointments,M05 |
| HR-OUT-012 | Service history | staff_appointments,staff_service_events |
| HR-OUT-013 | Report preview | Applicable dataset,M04 |
| HR-OUT-014 | Teachers on approved leave | leave_applications,staff,teachers |
| HR-OUT-015 | Employees on approved leave | leave_applications,staff,employees |
| HR-OUT-016 | Leave days | M04 calendar,leave_types |
| HR-OUT-017 | Leave balance | Entitlement,adjustment,approved requests |
| HR-OUT-018 | Pending days | leave_applications |
| HR-OUT-019 | Affected routine slots | M14/M15 |
| HR-OUT-020 | Service duration | staff.joining_date and HR history |

## Relationship and constraint enforcement
For each FK in column register, enforce matching school; nullable references only when explicitly applicable. Unique constraints enforce identity and canonical operation; range/overlap and aggregate checks use DB-enforced constraints where feasible, coordinated service locks otherwise. Do not claim executable SQL or exact index/exclusion compatibility.

### Leave approval and adjustment
1. Validate current M05 actor/approval and self-approval policy, staff/type eligibility, approved M04 calendar and entitlement year. Request pending is not debit.
2. Working days = unique dates in inclusive [start,end] meeting approved working-day calendar minus effective holidays; calendar days = inclusive date count. Proposed full-day requests only until partial-day policy approved. Cross-year approval blocked pending split policy.
3. Under shared security, staff and entitlement locks (global order pending), re-read staff, current request/revision, overlapping approved leave and balance. Validate nonnegative resulting balance. Freeze counted days and calendar version/reference on approval. Append decision/audit/outbox; rejection never debits. Repeated decided operation is idempotent or conflicts if changed.
4. Adjustment = signed nonzero approved days, append-only reason/actor, balance validation under same lock. No direct editing of approved leave counted_days; cancellation/reversal pending owner decision.
5. After commit, affected future published routine slots flagged for authorized M14/M15 review, not replaced automatically.

### Promotion/separation
M09 is authoritative. Validate applicable approval/apply/revision, staff type and new designation/effective date, dependencies and permitted reason/evidence. Close prior appointment if applicable, create successor/service event and coordinate current effective cache + M05 revision atomically. Future-dated changes must be resolved from authoritative effective date at access time, not solely an eventually delivered event. Exact scheduler/cache lifecycle pending. Preserve previous routine, exam, issued documents and staff ID. Salary information effective intervals only, no payment.

### Calculation examples
Entitlement 10 + adjustment 2 − approved use 4 = 8 remaining; pending 3 days shown separately. If two concurrent approvals each request 6 days with 8 remaining, at most one can commit; balance then 2. A holiday after past approval must not recalculate frozen counted_days.
## Planned database tests
| Test ID | Object | Expected |
| --- | --- | --- |
| HR-DT-001 | departments | U(school_id,name); cross-school references denied; referenced history retained |
| HR-DT-002 | designations | U(school_id,staff_type,name); cross-school references denied; referenced history retained |
| HR-DT-003 | employment_types | U(school_id,name); cross-school references denied; referenced history retained |
| HR-DT-004 | staff_appointments | Nonoverlapping primary appointment; date check; cross-school references denied; referenced history retained |
| HR-DT-005 | leave_types | U(school_id,name,applicable_staff_type); explicit working/calendar policy; cross-school references denied; referenced history retained |
| HR-DT-006 | leave_entitlements | U(staff_id,year,type); >=0; cross-school references denied; referenced history retained |
| HR-DT-007 | leave_applications | End>=start; no overlapping approved leave; balance transactional; cross-school references denied; referenced history retained |
| HR-DT-008 | leave_adjustments | Append-only; nonzero; valid balance; cross-school references denied; referenced history retained |
| HR-DT-009 | staff_salary_records | >=0; nonoverlap; restricted; no payroll; cross-school references denied; referenced history retained |
| HR-DT-010 | staff_service_events | Append-only; authorized separation; cross-school references denied; referenced history retained |
| HR-DT-011 | staff | U(school_id,staff_code); restrict NID; designation type matches; cross-school references denied; referenced history retained |
| HR-DT-012 | employee_duties | End>=start; cross-school references denied; referenced history retained |
| HR-DT-013 | teacher_assignments | No duplicate overlapping assignment; class-subject matches class-section; cross-school references denied; referenced history retained |
| HR-DT-014 | class_teacher_assignments | One effective class teacher per class-section unless approved policy; cross-school references denied; referenced history retained |

## Migration dependencies
Phase 01 core schools, custom user before initial migrations, shared media/audit/outbox. Phase 02 M04/M05. Phase 03 M12 academic masters, staged cross-module FKs. Phase 04 common staff/HR master bootstrap then M07/M08 and M09 shared service with no circular initial appointment requirement. Phase 05 M10/M11 after M06/M12/M05. Exact migration order unresolved at implementation; no code/migration now.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| HR-SC-001 | departments / designations / employment_types | RETAIN/EXTEND HR | departments existing is_active; designations and employment_types add is_active BOOLEAN R default true | Existing U keys; referenced archive not delete; disabled not selectable for new work | B-03/B-06 |
| HR-SC-002 | staff_appointments | EXTEND HR | employment_type_id UUID R FK employment_types; department_id UUID NULL FK departments; revision BIGINT R default 1 | Nonoverlap primary staff appointment [from,to); same school; teacher department not invented; compatible designation/type/department | B-03/B-06 |
| HR-SC-003 | staff_service_events | EXTEND HR | old_status VARCHAR(20) NULL; new_status VARCHAR(20) NULL; old_employment_type_id/new_employment_type_id UUID NULL; old_department_id/new_department_id UUID NULL; operation_reference UUID R; change_revision BIGINT R; supersedes_event_id UUID NULL | Append-only; unique school/operation/event type as applicable; same staff predecessor; approved effective event only; correct via successor | B-03/B-09 |
| HR-SC-004 | hr_workflow_requests | NEW HR | staff_id UUID R; operation_reference UUID R; operation_type VARCHAR(40) R; request_payload JSONB R protected; request_fingerprint VARCHAR(128) R; status VARCHAR(20) R default draft; revision BIGINT R default 1; reviewed_by UUID NULL; approved_by UUID NULL; approved_at TIMESTAMPTZ NULL; applied_at TIMESTAMPTZ NULL; effective_date DATE C; result_event_id UUID NULL | U(school_id,operation_reference); approval/apply guards; typed allowlisted payload, no raw secret; apply idempotent; only actual committed service event | B-03/B-09 |
| HR-SC-005 | leave_applications | EXTEND HR | revision BIGINT R default 1; calendar_version_reference UUID NULL (M04 compatible reference exact type pending); counted_dates JSONB NULL protected | Required entitlement/count/snapshot on approved; frozen count; no overlap approved intervals; current status projection | B-07/B-08 |
| HR-SC-006 | leave_decisions | NEW HR | application_id UUID R; operation_reference UUID R; old_status VARCHAR(20) R; new_status VARCHAR(20) R; decided_by UUID R; decided_at TIMESTAMPTZ R; reason TEXT C; counted_days NUMERIC(7,2) NULL; prior_decision_id UUID NULL; reviewed_revision BIGINT R | Append-only, U(school_id,operation_reference); same app predecessor; cancellation/reversal restore at most once; entitlement locked | B-08 |
| HR-SC-007 | leave_entitlements / leave_adjustments | RETAIN HR | Existing numeric types, signed adjustment; candidate integer V1 policy | Entitlement U(staff,year,type), >=0; approved signed nonzero adjustment append-only, no negative balance; prevent duplicate operation via HR workflow reference (add adjustment operation_reference UUID R) | B-07/B-08 |
| HR-SC-008 | staff_salary_records | RETAIN/EXTEND HR | revision BIGINT R default 1; supersedes_record_id UUID NULL | Nonnegative; [from,to) nonoverlap; restricted, no ledger or payment; authorized correction only | B-09/B-16 |
| HR-SC-009 | leave_types | EXTEND HR | is_active BOOLEAN R default true | Existing unique key, explicit day count; disabled types cannot receive new applications, historical entitlements remain readable | B-07 |

## R2 input and output storage traceability
| Control | Field | Storage/handling |
| --- | --- | --- |
| HR-IN-001 | Department name | departments.name |
| HR-IN-002 | Department description | departments.description |
| HR-IN-003 | Designation name | designations.name |
| HR-IN-004 | Designation staff type | designations.staff_type |
| HR-IN-005 | Designation department | designations.department_id |
| HR-IN-006 | Designation rank | designations.rank |
| HR-IN-007 | Employment type name | employment_types.name |
| HR-IN-008 | Appointment staff | staff_appointments.staff_id |
| HR-IN-009 | Appointment designation | staff_appointments.designation_id |
| HR-IN-010 | Appointment start | staff_appointments.effective_from |
| HR-IN-011 | Appointment end | staff_appointments.effective_to |
| HR-IN-012 | Appointment order file | staff_appointments.order_file_id |
| HR-IN-013 | Leave type name | leave_types.name |
| HR-IN-014 | Applicable staff type | leave_types.applicable_staff_type |
| HR-IN-015 | Entitlement staff | leave_entitlements.staff_id |
| HR-IN-016 | Entitlement year | leave_entitlements.academic_year_id |
| HR-IN-017 | Entitlement leave type | leave_entitlements.leave_type_id |
| HR-IN-018 | Entitled days | leave_entitlements.entitled_days |
| HR-IN-019 | Leave request staff | leave_applications.staff_id |
| HR-IN-020 | Leave request type | leave_applications.leave_type_id |
| HR-IN-021 | Leave request from | leave_applications.start_date |
| HR-IN-022 | Leave request to | leave_applications.end_date |
| HR-IN-023 | Leave reason | leave_applications.reason |
| HR-IN-024 | Leave evidence | leave_applications.file_id |
| HR-IN-025 | Decision | leave_applications.status / audit |
| HR-IN-026 | Decision remarks | leave_applications.decision_remarks |
| HR-IN-027 | Promotion staff | staff_service_events.staff_id |
| HR-IN-028 | New designation | staff_service_events.new_designation_id |
| HR-IN-029 | Promotion effective date | staff_service_events.effective_date |
| HR-IN-030 | Salary amount | staff_salary_records.amount |
| HR-IN-031 | Salary effective date | staff_salary_records.effective_from |
| HR-IN-032 | Separation staff | staff_service_events.staff_id |
| HR-IN-033 | Separation type | staff_service_events.event_type |
| HR-IN-034 | Separation date | staff_service_events.effective_date |
| HR-IN-035 | Separation reason | staff_service_events.remarks |
| HR-IN-036 | Separation order file | staff_service_events.order_file_id |
| HR-X-001 | Department active | departments.is_active |
| HR-X-002 | Employment type description | employment_types.description |
| HR-X-003 | Appointment employment type | Proposed staff_appointments.employment_type_id |
| HR-X-004 | Leave day count policy | leave_types.day_count_policy |
| HR-X-005 | Entitlement reference | leave_applications.entitlement_id / leave_adjustments.entitlement_id |
| HR-X-006 | Adjustment days | leave_adjustments.adjusted_days |
| HR-X-007 | Adjustment reason | leave_adjustments.reason |
| HR-X-008 | Salary remarks | staff_salary_records.remarks |
| HR-X-009 | Salary effective end | staff_salary_records.effective_to |
| HR-X-010 | Duty reference | M08 employee_duties.id / M07 assignment reference |
| HR-X-011 | Change reason | Applicable event/audit |
| HR-X-012 | Approval/apply confirmation | transient protected workflow |
| HR-X-013 | Report format | transient |
| HR-NX-001 | Appointment department | staff_appointments.department_id |
| HR-NX-002 | Workflow operation reference | hr_workflow_requests.operation_reference |
| HR-NX-003 | Reversal decision reference | leave_decisions.prior_decision_id |
| HR-NX-004 | Calendar snapshot reference | leave_applications.calendar_version_reference/counted_dates |
| HR-NX-005 | Workflow decision/reason | hr_workflow_requests.status/request_payload |
| HR-FLT-001 | Staff search | Transient authorized query |
| HR-FLT-002 | Staff type | Transient authorized query |
| HR-FLT-003 | Department | Transient authorized query |
| HR-FLT-004 | Designation | Transient authorized query |
| HR-FLT-005 | Employment type | Transient authorized query |
| HR-FLT-006 | Staff status | Transient authorized query |
| HR-FLT-007 | Academic year | Transient authorized query |
| HR-FLT-008 | Leave type | Transient authorized query |
| HR-FLT-009 | Leave status | Transient authorized query |
| HR-FLT-010 | Date range/as-of | Transient authorized query |
| HR-FLT-011 | Staff reference | Transient authorized query |
| HR-FLT-012 | Application reference | Transient authorized query |
| HR-FLT-013 | Report type | Transient authorized query |
| HR-FLT-014 | Pagination/sort | Transient authorized query |
| HR-A-001 | Institution/actor | Server-derived / protected |
| HR-A-002 | Effective appointment | Server-derived / protected |
| HR-A-003 | Calendar version and counted days | Server-derived / protected |
| HR-A-004 | Entitlement balance | Server-derived / protected |
| HR-A-005 | Pending request days | Server-derived / protected |
| HR-A-006 | Approval actor/time | Server-derived / protected |
| HR-A-007 | Routine impact | Server-derived / protected |
| HR-A-008 | Effective salary | Server-derived / protected |
| HR-A-009 | Service duration | Server-derived / protected |
| HR-A-010 | Eligibility and revision | Server-derived / protected |
| HR-A-011 | Audit timestamps | Server-derived / protected |

| Output/report | Name | Source |
| --- | --- | --- |
| HR-OUT-001 | HR overview and staff directory | staff,teachers,employees, M09 |
| HR-OUT-002 | Master registry | departments,designations,employment_types |
| HR-OUT-003 | Appointment view | staff_appointments,staff,designations |
| HR-OUT-004 | Leave settings | leave_types,leave_entitlements |
| HR-OUT-005 | Leave application list | leave_applications |
| HR-OUT-006 | Leave decision review | leave_applications,leave_entitlements,leave_adjustments,M04,M14 |
| HR-OUT-007 | Balance and adjustment view | leave_entitlements,leave_applications,leave_adjustments |
| HR-OUT-008 | Promotion outcome | staff_appointments,staff_service_events |
| HR-OUT-009 | Duty context | M08 employee_duties,M07 assignments |
| HR-OUT-010 | Salary info | staff_salary_records |
| HR-OUT-011 | Separation outcome | staff_service_events,staff_appointments,M05 |
| HR-OUT-012 | Service history | staff_appointments,staff_service_events |
| HR-OUT-013 | Report preview | Applicable dataset,M04 |
| HR-OUT-014 | Teachers on approved leave | leave_applications,staff,teachers |
| HR-OUT-015 | Employees on approved leave | leave_applications,staff,employees |
| HR-OUT-016 | Leave days | M04 calendar,leave_types |
| HR-OUT-017 | Leave balance | Entitlement,adjustment,approved requests |
| HR-OUT-018 | Pending days | leave_applications |
| HR-OUT-019 | Affected routine slots | M14/M15 |
| HR-OUT-020 | Service duration | staff.joining_date and HR history |
| HR-RPT-001 | Staff Directory | Applicable source and M04/M05 |
| HR-RPT-002 | Leave Balance Report | Applicable source and M04/M05 |
| HR-RPT-003 | Leave Application Register | Applicable source and M04/M05 |
| HR-RPT-004 | Approved Leave List | Applicable source and M04/M05 |
| HR-RPT-005 | Designation History | Applicable source and M04/M05 |
| HR-RPT-006 | Salary Information | Applicable source and M04/M05 |
| HR-RPT-007 | Service History | Applicable source and M04/M05 |

## R2 constraint and index candidates
| Constraint group ID | Object | Constraint/enforcement | Index consideration |
| --- | --- | --- | --- |
| HR-DCX-001 | departments / designations / employment_types | Existing U keys; referenced archive not delete; disabled not selectable for new work | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-002 | staff_appointments | Nonoverlap primary staff appointment [from,to); same school; teacher department not invented; compatible designation/type/department | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-003 | staff_service_events | Append-only; unique school/operation/event type as applicable; same staff predecessor; approved effective event only; correct via successor | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-004 | hr_workflow_requests | U(school_id,operation_reference); approval/apply guards; typed allowlisted payload, no raw secret; apply idempotent; only actual committed service event | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-005 | leave_applications | Required entitlement/count/snapshot on approved; frozen count; no overlap approved intervals; current status projection | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-006 | leave_decisions | Append-only, U(school_id,operation_reference); same app predecessor; cancellation/reversal restore at most once; entitlement locked | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-007 | leave_entitlements / leave_adjustments | Entitlement U(staff,year,type), >=0; approved signed nonzero adjustment append-only, no negative balance; prevent duplicate operation via HR workflow reference (add adjustment operation_reference UUID R) | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-008 | staff_salary_records | Nonnegative; [from,to) nonoverlap; restricted, no ledger or payment; authorized correction only | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |
| HR-DCX-009 | leave_types | Existing unique key, explicit day count; disabled types cannot receive new applications, historical entitlements remain readable | Reuse matching unique/FK index; candidate tenant + owner FK + effective date/status/operation ref according to access pattern; prove with query plan; no redundant indexes |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| HR-WFLOW-001 | HR master | active → archived | Current action authority and dependent refs review | Disable for new selections, historical ref retained | No hard delete of referenced master |
| HR-WFLOW-002 | Appointment | draft → submitted → approved → applied | Current review/approve/apply rights, explicit self-approval policy, expected revision; valid date interval | New effective appointment, service event and current projection/guard when effective | Reject/stale => no business change; retry same operation returns result |
| HR-WFLOW-003 | Leave submission | draft UI → pending | Eligible staff/type, one entitlement year, inclusive dates; file authority | Pending app, provisional calculation; no debit | Cross-year and zero counted days blocked |
| HR-WFLOW-004 | Leave approval | pending → approved/rejected | M05 approval, independent review if required; staff/entitlement locked; current calendar and overlap/balance | Freeze count and calendar, append decision, update status/audit/outbox | Insufficient balance or overlapping approved leave denies; no debit on reject |
| HR-WFLOW-005 | Leave cancellation | pending → cancelled; approved → reversed | Before start full reversal; after start separate correction only; reason/evidence, current approval | Append reversal; restore exactly once, notify routine impact | No duplicate credit; elapsed leave not silently restored |
| HR-WFLOW-006 | Adjustment | proposed → approved/applied | Signed nonzero full integer days; locked entitlement; resulting balance>=0 | Append adjustment, canonical operation, audit/outbox | Concurrent approval cannot overspend |
| HR-WFLOW-007 | Promotion | draft → submitted → approved → applied | Compatible new designation/type/department, effective date, impact, distinct review when required | Close old appointment, create successor; append service event; M05 effective auth update | Future date no early promotion; rollback all on failure |
| HR-WFLOW-008 | Separation | draft → submitted → approved → applied | Retirement/resignation, evidence, current authority/date; review dependencies | Close appointment when effective, append status event; affected grants reevaluated | No account-wide deletion; prior records intact |
| HR-WFLOW-009 | Salary information | proposed → authorized applied | Restricted write, nonnegative amount and no overlap, approval policy | Close interval/create successor and audit; no ledger | Future amount not current; no payment operation |
| HR-WFLOW-010 | Duty coordination | staff selected → canonical handoff | Current type and appropriate M07/M08 action | Owner service applies once, no second HR duty record | Unavailable owner fails closed |

New objects are candidate designs only; shared staff objects defined once in M07, HR owns effective appointments/leave, M10/M11 share admission. Existing M06/M05 tables are reused without schema amendment. PostgreSQL composite tenant-safe FKs, exclusion constraints or equivalent service locks verified in Phase 01. Never store files binary in DB; protected media stage and reconcile.

## R2 leave correction boundary
After leave begins, normal cancellation is disabled. A verified administrative error may be submitted as a separate HR correction workflow with original decision, documented reason, original frozen dates and proposed corrected dates/count, independent review if required. No partial-day or mid-leave discretionary restoration is supported. At apply, recompute from the original frozen calendar dates for that request (not current calendar), validate overlap/balance under the entitlement lock, append correction decision with prior reference and corrected counted days, and keep both original and correction evidence. If a valid corrected full-day count cannot be established, block and require policy review. Corrected approved request remains approved with latest valid decision determining effective debit; full pre-start reversal state is reversed. Original counted_days column is not overwritten; effective debit resolver follows authorized decision chain.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
