# M09-04 — Input Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

R required, O optional, C conditional; repeating row requiredness applies only within entered rows. All types/limits beyond explicit master baseline are proposed; M06 reused values retain accepted requirements. Server validates, client feedback not sole enforcement.

## Baseline logical fields
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| HR-IN-001 | Department name | text | R | departments.name | P02 | Nonblank max100, unique school |
| HR-IN-002 | Department description | textarea | O | departments.description | P02 | Nullable proposed max2000 |
| HR-IN-003 | Designation name | text | R | designations.name | P02 | Nonblank max100, unique school/type |
| HR-IN-004 | Designation staff type | select | R | designations.staff_type | P02 | Approved staff type enum pending |
| HR-IN-005 | Designation department | FK | O | designations.department_id | P02 | Valid same-school department |
| HR-IN-006 | Designation rank | integer | O | designations.rank | P02 | SMALLINT; direction/meaning pending |
| HR-IN-007 | Employment type name | text | R | employment_types.name | P02 | Nonblank max80 unique school |
| HR-IN-008 | Appointment staff | FK | R | staff_appointments.staff_id | P03 | Valid same-school staff |
| HR-IN-009 | Appointment designation | FK | R | staff_appointments.designation_id | P03 | Staff type match |
| HR-IN-010 | Appointment start | date | R | staff_appointments.effective_from | P03 | Valid date; no overlap |
| HR-IN-011 | Appointment end | date | O | staff_appointments.effective_to | P03 | Exclusive end proposed; > start if set |
| HR-IN-012 | Appointment order file | file | O | staff_appointments.order_file_id | P03 | Private validated reference |
| HR-IN-013 | Leave type name | text | R | leave_types.name | P04 | Nonblank max80 |
| HR-IN-014 | Applicable staff type | select | R | leave_types.applicable_staff_type | P04 | Approved registry; applicable to selected staff |
| HR-IN-015 | Entitlement staff | FK | R | leave_entitlements.staff_id | P04 | Valid staff |
| HR-IN-016 | Entitlement year | FK | R | leave_entitlements.academic_year_id | P04 | M04 year; explicit policy |
| HR-IN-017 | Entitlement leave type | FK | R | leave_entitlements.leave_type_id | P04 | Applicable type |
| HR-IN-018 | Entitled days | decimal | R | leave_entitlements.entitled_days | P04 | NUMERIC(7,2), >=0 |
| HR-IN-019 | Leave request staff | FK | R | leave_applications.staff_id | P05 | Current actor authorized for target |
| HR-IN-020 | Leave request type | FK | R | leave_applications.leave_type_id | P05 | Applicable leave type |
| HR-IN-021 | Leave request from | date | R | leave_applications.start_date | P05 | Valid date inclusive |
| HR-IN-022 | Leave request to | date | R | leave_applications.end_date | P05 | >= from, inclusive |
| HR-IN-023 | Leave reason | textarea | O | leave_applications.reason | P05 | Private; proposed max2000 |
| HR-IN-024 | Leave evidence | file | O | leave_applications.file_id | P05 | Private media |
| HR-IN-025 | Decision | select | R | leave_applications.status / audit | P06 | Approve/reject; authorized transition |
| HR-IN-026 | Decision remarks | textarea | O | leave_applications.decision_remarks | P06 | Private; reason required for applicable adverse/correction actions proposed |
| HR-IN-027 | Promotion staff | FK | R | staff_service_events.staff_id | P08 | Authorized staff |
| HR-IN-028 | New designation | FK | R | staff_service_events.new_designation_id | P08 | Compatible target |
| HR-IN-029 | Promotion effective date | date | R | staff_service_events.effective_date | P08 | No conflicting appointment interval |
| HR-IN-030 | Salary amount | decimal | C | staff_salary_records.amount | P10 | NUMERIC(12,2), >=0; restricted |
| HR-IN-031 | Salary effective date | date | C | staff_salary_records.effective_from | P10 | Valid, nonoverlap |
| HR-IN-032 | Separation staff | FK | R | staff_service_events.staff_id | P11 | Authorized target |
| HR-IN-033 | Separation type | select | R | staff_service_events.event_type | P11 | Retirement/resignation, exact enum pending |
| HR-IN-034 | Separation date | date | R | staff_service_events.effective_date | P11 | Valid; current dependencies review |
| HR-IN-035 | Separation reason | textarea | O | staff_service_events.remarks | P11 | Private; max2000 proposed |
| HR-IN-036 | Separation order file | file | O | staff_service_events.order_file_id | P11 | Private validated evidence |

## Additional controls
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| HR-X-001 | Department active | bool | C | departments.is_active | P02 | Default true; disable with dependency review |
| HR-X-002 | Employment type description | textarea | O | employment_types.description | P02 | Nullable max2000 proposed |
| HR-X-003 | Appointment employment type | FK | C | Proposed staff_appointments.employment_type_id | P03 | Historical type gap; approval needed |
| HR-X-004 | Leave day count policy | select | R | leave_types.day_count_policy | P04 | Explicit working/calendar; not guessed |
| HR-X-005 | Entitlement reference | FK | C | leave_applications.entitlement_id / leave_adjustments.entitlement_id | P06,P07 | Same staff/year/type; entitlement required before approval or adjustment (B-07/B-08) |
| HR-X-006 | Adjustment days | decimal | R | leave_adjustments.adjusted_days | P07 | Nonzero signed numeric; valid resulting balance |
| HR-X-007 | Adjustment reason | textarea | R | leave_adjustments.reason | P07 | Nonblank; restricted audit |
| HR-X-008 | Salary remarks | textarea | O | staff_salary_records.remarks | P10 | Restricted max2000 proposed |
| HR-X-009 | Salary effective end | date | C | staff_salary_records.effective_to | P10 | Exclusive end proposed; nonoverlap |
| HR-X-010 | Duty reference | UUID | C | M08 employee_duties.id / M07 assignment reference | P09 | Authorized type-specific handoff |
| HR-X-011 | Change reason | textarea | C | Applicable event/audit | P03,P06,P08,P10,P11 | Required for protected correction |
| HR-X-012 | Approval/apply confirmation | bool | C | transient protected workflow | P06,P08,P10,P11 | Never substitutes permission |
| HR-X-013 | Report format | select | C | transient | P13 | PDF/XLSX/print where authorized |

## Filter controls
| ID | Control | Pages | Validation/source |
| --- | --- | --- | --- |
| HR-FLT-001 | Staff search | P01,P03,P05,P07,P10,P12,P13 | Code/name; no NID default search |
| HR-FLT-002 | Staff type | P01,P02,P04,P05,P07,P13 | Teacher/employee registry |
| HR-FLT-003 | Department | P01,P13 | M09 reference |
| HR-FLT-004 | Designation | P01,P03,P13 | M09 reference |
| HR-FLT-005 | Employment type | P01,P03,P13 | M09 reference |
| HR-FLT-006 | Staff status | P01,P13 | Effective state |
| HR-FLT-007 | Academic year | P04,P05,P07,P13 | M04 reference |
| HR-FLT-008 | Leave type | P04,P05,P07,P13 | Applicable type |
| HR-FLT-009 | Leave status | P05,P07,P13 | Approved workflow state |
| HR-FLT-010 | Date range/as-of | P03,P05,P07,P08,P10,P11,P12,P13 | Explicit date context; no implicit historic rewrite |
| HR-FLT-011 | Staff reference | P03,P04,P05,P07,P08,P09,P10,P11,P12 | Authorized target |
| HR-FLT-012 | Application reference | P06 | Same-school authorized application |
| HR-FLT-013 | Report type | P13 | Registry; salary restricted |
| HR-FLT-014 | Pagination/sort | P01,P05,P07,P12,P13 | Stable sort; default25 |

## Automatic protected fields
| ID | Control | Pages | Source |
| --- | --- | --- | --- |
| HR-A-001 | Institution/actor | All | Trusted M05 context |
| HR-A-002 | Effective appointment | P01,P03,P08,P11,P12 | M09 resolver |
| HR-A-003 | Calendar version and counted days | P05,P06 | M04 version and explicit policy; approval snapshot needed |
| HR-A-004 | Entitlement balance | P06,P07 | Entitled+approved adjustments−approved leave |
| HR-A-005 | Pending request days | P05,P06,P07 | Provisional, not final debit |
| HR-A-006 | Approval actor/time | P06,P08,P11 | Trusted M05 actor/server clock |
| HR-A-007 | Routine impact | P06,P07,P11 | M14/M15 effective published schedule |
| HR-A-008 | Effective salary | P10 | Authorized as-of interval only |
| HR-A-009 | Service duration | P12 | Joining date and effective employment history |
| HR-A-010 | Eligibility and revision | P03,P11 | M05 coordinated guard and current effective state |
| HR-A-011 | Audit timestamps | All | Server metadata |

## Validation test register
| Test ID | Field | Expected |
| --- | --- | --- |
| HR-IT-001 | HR-IN-001 | Nonblank max100, unique school; invalid/unauthorized submission fails without partial mutation |
| HR-IT-002 | HR-IN-002 | Nullable proposed max2000; invalid/unauthorized submission fails without partial mutation |
| HR-IT-003 | HR-IN-003 | Nonblank max100, unique school/type; invalid/unauthorized submission fails without partial mutation |
| HR-IT-004 | HR-IN-004 | Approved staff type enum pending; invalid/unauthorized submission fails without partial mutation |
| HR-IT-005 | HR-IN-005 | Valid same-school department; invalid/unauthorized submission fails without partial mutation |
| HR-IT-006 | HR-IN-006 | SMALLINT; direction/meaning pending; invalid/unauthorized submission fails without partial mutation |
| HR-IT-007 | HR-IN-007 | Nonblank max80 unique school; invalid/unauthorized submission fails without partial mutation |
| HR-IT-008 | HR-IN-008 | Valid same-school staff; invalid/unauthorized submission fails without partial mutation |
| HR-IT-009 | HR-IN-009 | Staff type match; invalid/unauthorized submission fails without partial mutation |
| HR-IT-010 | HR-IN-010 | Valid date; no overlap; invalid/unauthorized submission fails without partial mutation |
| HR-IT-011 | HR-IN-011 | Exclusive end proposed; > start if set; invalid/unauthorized submission fails without partial mutation |
| HR-IT-012 | HR-IN-012 | Private validated reference; invalid/unauthorized submission fails without partial mutation |
| HR-IT-013 | HR-IN-013 | Nonblank max80; invalid/unauthorized submission fails without partial mutation |
| HR-IT-014 | HR-IN-014 | Approved registry; applicable to selected staff; invalid/unauthorized submission fails without partial mutation |
| HR-IT-015 | HR-IN-015 | Valid staff; invalid/unauthorized submission fails without partial mutation |
| HR-IT-016 | HR-IN-016 | M04 year; explicit policy; invalid/unauthorized submission fails without partial mutation |
| HR-IT-017 | HR-IN-017 | Applicable type; invalid/unauthorized submission fails without partial mutation |
| HR-IT-018 | HR-IN-018 | NUMERIC(7,2), >=0; invalid/unauthorized submission fails without partial mutation |
| HR-IT-019 | HR-IN-019 | Current actor authorized for target; invalid/unauthorized submission fails without partial mutation |
| HR-IT-020 | HR-IN-020 | Applicable leave type; invalid/unauthorized submission fails without partial mutation |
| HR-IT-021 | HR-IN-021 | Valid date inclusive; invalid/unauthorized submission fails without partial mutation |
| HR-IT-022 | HR-IN-022 | >= from, inclusive; invalid/unauthorized submission fails without partial mutation |
| HR-IT-023 | HR-IN-023 | Private; proposed max2000; invalid/unauthorized submission fails without partial mutation |
| HR-IT-024 | HR-IN-024 | Private media; invalid/unauthorized submission fails without partial mutation |
| HR-IT-025 | HR-IN-025 | Approve/reject; authorized transition; invalid/unauthorized submission fails without partial mutation |
| HR-IT-026 | HR-IN-026 | Private; reason required for applicable adverse/correction actions proposed; invalid/unauthorized submission fails without partial mutation |
| HR-IT-027 | HR-IN-027 | Authorized staff; invalid/unauthorized submission fails without partial mutation |
| HR-IT-028 | HR-IN-028 | Compatible target; invalid/unauthorized submission fails without partial mutation |
| HR-IT-029 | HR-IN-029 | No conflicting appointment interval; invalid/unauthorized submission fails without partial mutation |
| HR-IT-030 | HR-IN-030 | NUMERIC(12,2), >=0; restricted; invalid/unauthorized submission fails without partial mutation |
| HR-IT-031 | HR-IN-031 | Valid, nonoverlap; invalid/unauthorized submission fails without partial mutation |
| HR-IT-032 | HR-IN-032 | Authorized target; invalid/unauthorized submission fails without partial mutation |
| HR-IT-033 | HR-IN-033 | Retirement/resignation, exact enum pending; invalid/unauthorized submission fails without partial mutation |
| HR-IT-034 | HR-IN-034 | Valid; current dependencies review; invalid/unauthorized submission fails without partial mutation |
| HR-IT-035 | HR-IN-035 | Private; max2000 proposed; invalid/unauthorized submission fails without partial mutation |
| HR-IT-036 | HR-IN-036 | Private validated evidence; invalid/unauthorized submission fails without partial mutation |
| HR-IT-037 | HR-X-001 | Default true; disable with dependency review; invalid/unauthorized submission fails without partial mutation |
| HR-IT-038 | HR-X-002 | Nullable max2000 proposed; invalid/unauthorized submission fails without partial mutation |
| HR-IT-039 | HR-X-003 | Historical type gap; approval needed; invalid/unauthorized submission fails without partial mutation |
| HR-IT-040 | HR-X-004 | Explicit working/calendar; not guessed; invalid/unauthorized submission fails without partial mutation |
| HR-IT-041 | HR-X-005 | Same staff/year/type; entitlement required before approval or adjustment (B-07/B-08); invalid/unauthorized submission fails without partial mutation |
| HR-IT-042 | HR-X-006 | Nonzero signed numeric; valid resulting balance; invalid/unauthorized submission fails without partial mutation |
| HR-IT-043 | HR-X-007 | Nonblank; restricted audit; invalid/unauthorized submission fails without partial mutation |
| HR-IT-044 | HR-X-008 | Restricted max2000 proposed; invalid/unauthorized submission fails without partial mutation |
| HR-IT-045 | HR-X-009 | Exclusive end proposed; nonoverlap; invalid/unauthorized submission fails without partial mutation |
| HR-IT-046 | HR-X-010 | Authorized type-specific handoff; invalid/unauthorized submission fails without partial mutation |
| HR-IT-047 | HR-X-011 | Required for protected correction; invalid/unauthorized submission fails without partial mutation |
| HR-IT-048 | HR-X-012 | Never substitutes permission; invalid/unauthorized submission fails without partial mutation |
| HR-IT-049 | HR-X-013 | PDF/XLSX/print where authorized; invalid/unauthorized submission fails without partial mutation |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 supplemental control register
| ID | Field | Type | Applicability | Storage | Pages | Validation | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HR-NX-001 | Appointment department | FK | C employee | staff_appointments.department_id | P03 | Compatible designation; NULL permitted only applicable | B-06 |
| HR-NX-002 | Workflow operation reference | UUID | A | hr_workflow_requests.operation_reference | P03,P08,P11 | Server bound; replay same fingerprint | B-09 |
| HR-NX-003 | Reversal decision reference | UUID | C | leave_decisions.prior_decision_id | P06 | Same application, original approved decision | B-08 |
| HR-NX-004 | Calendar snapshot reference | reference | A | leave_applications.calendar_version_reference/counted_dates | P06 | Freeze approved dates/version; not editable | B-07 |
| HR-NX-005 | Workflow decision/reason | select/text | C | hr_workflow_requests.status/request_payload | P03,P08,P11 | M05 approve/apply rights; reason conditional | B-09 |

## R2 full field-to-section-to-storage register
| Input/control ID | Field | Section placement | Storage/handling | Validation/source |
| --- | --- | --- | --- | --- |
| HR-IN-001 | Department name | HR-P02-S02 | departments.name | Nonblank max100, unique school |
| HR-IN-002 | Department description | HR-P02-S02 | departments.description | Nullable proposed max2000 |
| HR-IN-003 | Designation name | HR-P02-S03 | designations.name | Nonblank max100, unique school/type |
| HR-IN-004 | Designation staff type | HR-P02-S03 | designations.staff_type | Approved staff type enum pending |
| HR-IN-005 | Designation department | HR-P02-S03 | designations.department_id | Valid same-school department |
| HR-IN-006 | Designation rank | HR-P02-S03 | designations.rank | SMALLINT; direction/meaning pending |
| HR-IN-007 | Employment type name | HR-P02-S04 | employment_types.name | Nonblank max80 unique school |
| HR-IN-008 | Appointment staff | HR-P03-S04 | staff_appointments.staff_id | Valid same-school staff |
| HR-IN-009 | Appointment designation | HR-P03-S04 | staff_appointments.designation_id | Staff type match |
| HR-IN-010 | Appointment start | HR-P03-S04 | staff_appointments.effective_from | Valid date; no overlap |
| HR-IN-011 | Appointment end | HR-P03-S04 | staff_appointments.effective_to | Exclusive end proposed; > start if set |
| HR-IN-012 | Appointment order file | HR-P03-S04 | staff_appointments.order_file_id | Private validated reference |
| HR-IN-013 | Leave type name | HR-P04-S01 | leave_types.name | Nonblank max80 |
| HR-IN-014 | Applicable staff type | HR-P04-S01 | leave_types.applicable_staff_type | Approved registry; applicable to selected staff |
| HR-IN-015 | Entitlement staff | HR-P04-S02 | leave_entitlements.staff_id | Valid staff |
| HR-IN-016 | Entitlement year | HR-P04-S02 | leave_entitlements.academic_year_id | M04 year; explicit policy |
| HR-IN-017 | Entitlement leave type | HR-P04-S02 | leave_entitlements.leave_type_id | Applicable type |
| HR-IN-018 | Entitled days | HR-P04-S03 | leave_entitlements.entitled_days | NUMERIC(7,2), >=0 |
| HR-IN-019 | Leave request staff | HR-P05-S04 | leave_applications.staff_id | Current actor authorized for target |
| HR-IN-020 | Leave request type | HR-P05-S04 | leave_applications.leave_type_id | Applicable leave type |
| HR-IN-021 | Leave request from | HR-P05-S04 | leave_applications.start_date | Valid date inclusive |
| HR-IN-022 | Leave request to | HR-P05-S04 | leave_applications.end_date | >= from, inclusive |
| HR-IN-023 | Leave reason | HR-P05-S04 | leave_applications.reason | Private; proposed max2000 |
| HR-IN-024 | Leave evidence | HR-P05-S04 | leave_applications.file_id | Private media |
| HR-IN-025 | Decision | HR-P06-S05 | leave_applications.status / audit | Approve/reject; authorized transition |
| HR-IN-026 | Decision remarks | HR-P06-S05 | leave_applications.decision_remarks | Private; reason required for applicable adverse/correction actions proposed |
| HR-IN-027 | Promotion staff | HR-P08-S02 | staff_service_events.staff_id | Authorized staff |
| HR-IN-028 | New designation | HR-P08-S02 | staff_service_events.new_designation_id | Compatible target |
| HR-IN-029 | Promotion effective date | HR-P08-S02 | staff_service_events.effective_date | No conflicting appointment interval |
| HR-IN-030 | Salary amount | HR-P10-S04 | staff_salary_records.amount | NUMERIC(12,2), >=0; restricted |
| HR-IN-031 | Salary effective date | HR-P10-S04 | staff_salary_records.effective_from | Valid, nonoverlap |
| HR-IN-032 | Separation staff | HR-P11-S02 | staff_service_events.staff_id | Authorized target |
| HR-IN-033 | Separation type | HR-P11-S02 | staff_service_events.event_type | Retirement/resignation, exact enum pending |
| HR-IN-034 | Separation date | HR-P11-S03 | staff_service_events.effective_date | Valid; current dependencies review |
| HR-IN-035 | Separation reason | HR-P11-S02 | staff_service_events.remarks | Private; max2000 proposed |
| HR-IN-036 | Separation order file | HR-P11-S03 | staff_service_events.order_file_id | Private validated evidence |
| HR-X-001 | Department active | HR-P02-S05 | departments.is_active | Default true; disable with dependency review |
| HR-X-002 | Employment type description | HR-P02-S05 | employment_types.description | Nullable max2000 proposed |
| HR-X-003 | Appointment employment type | HR-P03-S04 | Proposed staff_appointments.employment_type_id | Historical type gap; approval needed |
| HR-X-004 | Leave day count policy | HR-P04-S02 | leave_types.day_count_policy | Explicit working/calendar; not guessed |
| HR-X-005 | Entitlement reference | HR-P06-S03, HR-P07-S02 | leave_applications.entitlement_id / leave_adjustments.entitlement_id | Same staff/year/type; entitlement required before approval or adjustment (B-07/B-08) |
| HR-X-006 | Adjustment days | HR-P07-S02 | leave_adjustments.adjusted_days | Nonzero signed numeric; valid resulting balance |
| HR-X-007 | Adjustment reason | HR-P07-S05 | leave_adjustments.reason | Nonblank; restricted audit |
| HR-X-008 | Salary remarks | HR-P10-S04 | staff_salary_records.remarks | Restricted max2000 proposed |
| HR-X-009 | Salary effective end | HR-P10-S04 | staff_salary_records.effective_to | Exclusive end proposed; nonoverlap |
| HR-X-010 | Duty reference | HR-P09-S02 | M08 employee_duties.id / M07 assignment reference | Authorized type-specific handoff |
| HR-X-011 | Change reason | HR-P03-S05, HR-P06-S05, HR-P08-S04, HR-P10-S04, HR-P11-S05 | Applicable event/audit | Required for protected correction |
| HR-X-012 | Approval/apply confirmation | HR-P06-S05, HR-P08-S04, HR-P10-S04, HR-P11-S05 | transient protected workflow | Never substitutes permission |
| HR-X-013 | Report format | HR-P13-S04 | transient | PDF/XLSX/print where authorized |
| HR-NX-001 | Appointment department | HR-P03-S04 | staff_appointments.department_id | Compatible designation; NULL permitted only applicable |
| HR-NX-002 | Workflow operation reference | HR-P03-S05, HR-P08-S04, HR-P11-S05 | hr_workflow_requests.operation_reference | Server bound; replay same fingerprint |
| HR-NX-003 | Reversal decision reference | HR-P06-S05 | leave_decisions.prior_decision_id | Same application, original approved decision |
| HR-NX-004 | Calendar snapshot reference | HR-P06-S01 | leave_applications.calendar_version_reference/counted_dates | Freeze approved dates/version; not editable |
| HR-NX-005 | Workflow decision/reason | HR-P03-S05, HR-P08-S04, HR-P11-S05 | hr_workflow_requests.status/request_payload | M05 approve/apply rights; reason conditional |
| HR-FLT-001 | Staff search | HR-P01-S03, HR-P03-S01, HR-P05-S02, HR-P07-S05, HR-P10-S01, HR-P12-S01, HR-P13-S02 | Transient authorized query | Code/name; no NID default search |
| HR-FLT-002 | Staff type | HR-P01-S03, HR-P02-S05, HR-P04-S02, HR-P05-S02, HR-P07-S05, HR-P13-S02 | Transient authorized query | Teacher/employee registry |
| HR-FLT-003 | Department | HR-P01-S03, HR-P13-S02 | Transient authorized query | M09 reference |
| HR-FLT-004 | Designation | HR-P01-S03, HR-P03-S01, HR-P13-S02 | Transient authorized query | M09 reference |
| HR-FLT-005 | Employment type | HR-P01-S03, HR-P03-S01, HR-P13-S02 | Transient authorized query | M09 reference |
| HR-FLT-006 | Staff status | HR-P01-S03, HR-P13-S02 | Transient authorized query | Effective state |
| HR-FLT-007 | Academic year | HR-P04-S02, HR-P05-S02, HR-P07-S05, HR-P13-S02 | Transient authorized query | M04 reference |
| HR-FLT-008 | Leave type | HR-P04-S02, HR-P05-S02, HR-P07-S05, HR-P13-S02 | Transient authorized query | Applicable type |
| HR-FLT-009 | Leave status | HR-P05-S02, HR-P07-S05, HR-P13-S02 | Transient authorized query | Approved workflow state |
| HR-FLT-010 | Date range/as-of | HR-P03-S01, HR-P05-S02, HR-P07-S05, HR-P08-S05, HR-P10-S01, HR-P11-S05, HR-P12-S01, HR-P13-S02 | Transient authorized query | Explicit date context; no implicit historic rewrite |
| HR-FLT-011 | Staff reference | HR-P03-S01, HR-P04-S02, HR-P05-S02, HR-P07-S05, HR-P08-S05, HR-P09-S01, HR-P10-S01, HR-P11-S05, HR-P12-S01 | Transient authorized query | Authorized target |
| HR-FLT-012 | Application reference | HR-P06-S01 | Transient authorized query | Same-school authorized application |
| HR-FLT-013 | Report type | HR-P13-S01 | Transient authorized query | Registry; salary restricted |
| HR-FLT-014 | Pagination/sort | HR-P01-S06, HR-P05-S05, HR-P07-S05, HR-P12-S05, HR-P13-S05 | Transient authorized query | Stable sort; default25 |
| HR-A-001 | Institution/actor | Shared protected page context (not a visible editable input) | Server-derived / protected | Trusted M05 context |
| HR-A-002 | Effective appointment | HR-P01-S01, HR-P03-S01, HR-P08-S05, HR-P11-S05, HR-P12-S01 | Server-derived / protected | M09 resolver |
| HR-A-003 | Calendar version and counted days | HR-P05-S05, HR-P06-S02 | Server-derived / protected | M04 version and explicit policy; approval snapshot needed |
| HR-A-004 | Entitlement balance | HR-P06-S03, HR-P07-S02 | Server-derived / protected | Entitled+approved adjustments−approved leave |
| HR-A-005 | Pending request days | HR-P05-S01, HR-P06-S01, HR-P07-S04 | Server-derived / protected | Provisional, not final debit |
| HR-A-006 | Approval actor/time | HR-P06-S01, HR-P08-S05, HR-P11-S05 | Server-derived / protected | Trusted M05 actor/server clock |
| HR-A-007 | Routine impact | HR-P06-S04, HR-P07-S05, HR-P11-S05 | Server-derived / protected | M14/M15 effective published schedule |
| HR-A-008 | Effective salary | HR-P10-S01 | Server-derived / protected | Authorized as-of interval only |
| HR-A-009 | Service duration | HR-P12-S04 | Server-derived / protected | Joining date and effective employment history |
| HR-A-010 | Eligibility and revision | HR-P03-S01, HR-P11-S05 | Server-derived / protected | M05 coordinated guard and current effective state |
| HR-A-011 | Audit timestamps | Shared protected page context (not a visible editable input) | Server-derived / protected | Server metadata |

## R2 dialog placement
| Dialog | Name | Page | Input IDs | Content | Guard |
| --- | --- | --- | --- | --- | --- |
| HR-MD-001 | Department Editor | P02 | HR-IN-001, HR-IN-002, HR-X-001 | Name, description, active state, dependency review | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-002 | Designation Editor | P02 | HR-IN-003, HR-IN-004, HR-IN-005, HR-IN-006 | Name, staff type, department, rank | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-003 | Employment Type Editor | P02 | HR-IN-007, HR-X-002 | Name, description, dependency review | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-004 | Appointment Editor | P03 | HR-IN-008, HR-IN-009, HR-IN-010, HR-IN-011, HR-IN-012, HR-X-003, HR-X-011, HR-X-012, HR-NX-001, HR-NX-002, HR-NX-005 | Staff, designation, type context, effective dates, order file | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-005 | Leave Type Editor | P04 | HR-IN-013, HR-IN-014, HR-X-004 | Name, applicable type, explicit day-count policy | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-006 | Entitlement Editor | P04,P07 | HR-IN-015, HR-IN-016, HR-IN-017, HR-IN-018, HR-X-005 | Staff/year/type/days; current balance and dependency check | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-007 | Leave Application | P05 | HR-IN-019, HR-IN-020, HR-IN-021, HR-IN-022, HR-IN-023, HR-IN-024 | Staff/type/dates/reason/evidence; calculated preview | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-008 | Leave Decision | P06 | HR-IN-025, HR-IN-026, HR-X-012, HR-NX-004 | Approve/reject, remarks, current entitlement, overlap/impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-009 | Leave Correction Review | P06 | HR-IN-025, HR-IN-026, HR-X-011, HR-X-012, HR-NX-003 | Original decision, reason, date, impact; policy gate | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-010 | Leave Adjustment | P07 | HR-X-005, HR-X-006, HR-X-007, HR-X-012 | Entitlement, signed days, reason, proposed balance | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-011 | Promotion Review | P08 | HR-IN-027, HR-IN-028, HR-IN-029, HR-X-011, HR-X-012, HR-NX-002, HR-NX-005 | Current/target designation, date, authority, impact, confirmation | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-012 | Salary Information Editor | P10 | HR-IN-030, HR-IN-031, HR-X-008, HR-X-009, HR-X-012 | Restricted amount, date, remarks, version; no payroll action | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-013 | Separation Review | P11 | HR-IN-032, HR-IN-033, HR-IN-034, HR-IN-035, HR-IN-036, HR-X-011, HR-X-012, HR-NX-002, HR-NX-005 | Type/date/evidence, account/routine impact, approval/apply | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| HR-MD-014 | Report Export | P12,P13 | HR-X-013 | Authorized report/filter snapshot/format | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |

Protected controls A/NX-A remain server-owned, never client-editable. Validate presence, type, size, FK ownership, current revision and cross-field rules under lock. A missing optional input is NULL/not applicable, not invented. M05 role/permission is never granted by form field.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
