# M09-05 — Output Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Output register
| ID | Output | Pages | Authoritative source | Projection / calculation |
| --- | --- | --- | --- | --- |
| HR-OUT-001 | HR overview and staff directory | P01 | staff,teachers,employees, M09 | Distinct authorized staff/type, effective status; no salary in ordinary overview |
| HR-OUT-002 | Master registry | P02 | departments,designations,employment_types | Active/reference state and dependency result |
| HR-OUT-003 | Appointment view | P03 | staff_appointments,staff,designations | Effective designation, history, actual approved outcome |
| HR-OUT-004 | Leave settings | P04 | leave_types,leave_entitlements | Policy/type and entitlement per staff/year |
| HR-OUT-005 | Leave application list | P05 | leave_applications | Scoped requests, dates, state, provisional days |
| HR-OUT-006 | Leave decision review | P06 | leave_applications,leave_entitlements,leave_adjustments,M04,M14 | Validation, counted days, overlap, balance, warning, actual decision |
| HR-OUT-007 | Balance and adjustment view | P07 | leave_entitlements,leave_applications,leave_adjustments | Entitled, signed adjustments, approved used, remaining, pending separate |
| HR-OUT-008 | Promotion outcome | P08 | staff_appointments,staff_service_events | Approved applied date/designation, no partial history |
| HR-OUT-009 | Duty context | P09 | M08 employee_duties,M07 assignments | Authorized type-specific references |
| HR-OUT-010 | Salary info | P10 | staff_salary_records | Restricted amount/date/remarks, never payment status |
| HR-OUT-011 | Separation outcome | P11 | staff_service_events,staff_appointments,M05 | Approved event, effective status/eligibility, impact |
| HR-OUT-012 | Service history | P12 | staff_appointments,staff_service_events | Chronological history and service duration |
| HR-OUT-013 | Report preview | P13 | Applicable dataset,M04 | Version/filter bound; restricted salary separate |
| HR-OUT-014 | Teachers on approved leave | P01,P07 | leave_applications,staff,teachers | Distinct active-effective date applicable teacher leave |
| HR-OUT-015 | Employees on approved leave | P01,P07 | leave_applications,staff,employees | Distinct employee on effective approved leave |
| HR-OUT-016 | Leave days | P05,P06 | M04 calendar,leave_types | Inclusive date set, unique working/calendar days |
| HR-OUT-017 | Leave balance | P06,P07 | Entitlement,adjustment,approved requests | E+A−U, no pending subtraction |
| HR-OUT-018 | Pending days | P07 | leave_applications | Separate provisional estimate, can be unavailable |
| HR-OUT-019 | Affected routine slots | P06,P07 | M14/M15 | Distinct impacted slots, warning only |
| HR-OUT-020 | Service duration | P12 | staff.joining_date and HR history | As-of with unresolved gaps disclosed |

## Report register
| ID | Report | Pages | Columns / purpose | A4 PDF layout candidate |
| --- | --- | --- | --- | --- |
| HR-RPT-001 | Staff Directory | P13 | Staff code/type/designation/department/effective status | Landscape |
| HR-RPT-002 | Leave Balance Report | P07,P13 | Staff/year/type entitled,adjustment,approved used,remaining,pending separate | Landscape |
| HR-RPT-003 | Leave Application Register | P05,P13 | Staff/type/date/state/authorized remarks | Landscape |
| HR-RPT-004 | Approved Leave List | P07,P13 | Effective approved leave scoped by date/type | Landscape |
| HR-RPT-005 | Designation History | P12,P13 | Staff/appointment interval/designation | Landscape |
| HR-RPT-006 | Salary Information | P10,P13 | Restricted staff/amount/effective interval; no payroll | Landscape |
| HR-RPT-007 | Service History | P12,P13 | Effective service events and authorized metadata | Landscape |

Report preview, PDF/XLSX/print are separate actions under UP-INT-011; use M04 branding, selected filters and safe dataset. XLSX text fields remain text; no formula injection, raw private media URLs or credentials. Temporary artifact 24h proposed by reuse of M06 convention. Filename safe, no sensitive identifier by default.

## Output acceptance tests
| Test ID | Output | Expected |
| --- | --- | --- |
| HR-OT-001 | HR-OUT-001 | Distinct authorized staff/type, effective status; no salary in ordinary overview; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-002 | HR-OUT-002 | Active/reference state and dependency result; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-003 | HR-OUT-003 | Effective designation, history, actual approved outcome; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-004 | HR-OUT-004 | Policy/type and entitlement per staff/year; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-005 | HR-OUT-005 | Scoped requests, dates, state, provisional days; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-006 | HR-OUT-006 | Validation, counted days, overlap, balance, warning, actual decision; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-007 | HR-OUT-007 | Entitled, signed adjustments, approved used, remaining, pending separate; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-008 | HR-OUT-008 | Approved applied date/designation, no partial history; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-009 | HR-OUT-009 | Authorized type-specific references; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-010 | HR-OUT-010 | Restricted amount/date/remarks, never payment status; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-011 | HR-OUT-011 | Approved event, effective status/eligibility, impact; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-012 | HR-OUT-012 | Chronological history and service duration; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-013 | HR-OUT-013 | Version/filter bound; restricted salary separate; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-014 | HR-OUT-014 | Distinct active-effective date applicable teacher leave; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-015 | HR-OUT-015 | Distinct employee on effective approved leave; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-016 | HR-OUT-016 | Inclusive date set, unique working/calendar days; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-017 | HR-OUT-017 | E+A−U, no pending subtraction; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-018 | HR-OUT-018 | Separate provisional estimate, can be unavailable; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-019 | HR-OUT-019 | Distinct impacted slots, warning only; unauthorized fields omitted, unavailable distinct from zero |
| HR-OT-020 | HR-OUT-020 | As-of with unresolved gaps disclosed; unauthorized fields omitted, unavailable distinct from zero |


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

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 output projection and delivery register
| Output/report ID | Name | Page | Source | Exact projection / column intent | Delivery/context |
| --- | --- | --- | --- | --- | --- |
| HR-OUT-001 | HR overview and staff directory | P01 | staff,teachers,employees, M09 | Distinct authorized staff/type, effective status; no salary in ordinary overview | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-002 | Master registry | P02 | departments,designations,employment_types | Active/reference state and dependency result | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-003 | Appointment view | P03 | staff_appointments,staff,designations | Effective designation, history, actual approved outcome | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-004 | Leave settings | P04 | leave_types,leave_entitlements | Policy/type and entitlement per staff/year | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-005 | Leave application list | P05 | leave_applications | Scoped requests, dates, state, provisional days | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-006 | Leave decision review | P06 | leave_applications,leave_entitlements,leave_adjustments,M04,M14 | Validation, counted days, overlap, balance, warning, actual decision | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-007 | Balance and adjustment view | P07 | leave_entitlements,leave_applications,leave_adjustments | Entitled, signed adjustments, approved used, remaining, pending separate | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-008 | Promotion outcome | P08 | staff_appointments,staff_service_events | Approved applied date/designation, no partial history | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-009 | Duty context | P09 | M08 employee_duties,M07 assignments | Authorized type-specific references | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-010 | Salary info | P10 | staff_salary_records | Restricted amount/date/remarks, never payment status | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-011 | Separation outcome | P11 | staff_service_events,staff_appointments,M05 | Approved event, effective status/eligibility, impact | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-012 | Service history | P12 | staff_appointments,staff_service_events | Chronological history and service duration | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-013 | Report preview | P13 | Applicable dataset,M04 | Version/filter bound; restricted salary separate | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-014 | Teachers on approved leave | P01,P07 | leave_applications,staff,teachers | Distinct active-effective date applicable teacher leave | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-015 | Employees on approved leave | P01,P07 | leave_applications,staff,employees | Distinct employee on effective approved leave | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-016 | Leave days | P05,P06 | M04 calendar,leave_types | Inclusive date set, unique working/calendar days | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-017 | Leave balance | P06,P07 | Entitlement,adjustment,approved requests | E+A−U, no pending subtraction | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-018 | Pending days | P07 | leave_applications | Separate provisional estimate, can be unavailable | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-019 | Affected routine slots | P06,P07 | M14/M15 | Distinct impacted slots, warning only | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-OUT-020 | Service duration | P12 | staff.joining_date and HR history | As-of with unresolved gaps disclosed | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| HR-RPT-001 | Staff Directory | P13 | Applicable source and M04/M05 | Staff code/type/designation/department/effective status | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| HR-RPT-002 | Leave Balance Report | P07,P13 | Applicable source and M04/M05 | Staff/year/type entitled,adjustment,approved used,remaining,pending separate | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| HR-RPT-003 | Leave Application Register | P05,P13 | Applicable source and M04/M05 | Staff/type/date/state/authorized remarks | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| HR-RPT-004 | Approved Leave List | P07,P13 | Applicable source and M04/M05 | Effective approved leave scoped by date/type | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| HR-RPT-005 | Designation History | P12,P13 | Applicable source and M04/M05 | Staff/appointment interval/designation | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| HR-RPT-006 | Salary Information | P10,P13 | Applicable source and M04/M05 | Restricted staff/amount/effective interval; no payroll | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| HR-RPT-007 | Service History | P12,P13 | Applicable source and M04/M05 | Effective service events and authorized metadata | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |

## R2 calculation and historical semantics
| Output/metric | Definition |
| --- | --- |
| Staff counts | distinct staff IDs, separate teacher/employee type and effective status; leave approved effective subset |
| Leave balance | E + sum approved signed adjustments − sum approved unreversed frozen counted days; pending days separate, no debit; integer V1 proposal |
| Working days | inclusive date set∩approved working weekdays minus unique holidays; freeze count and calendar version |
| Service duration | elapsed calendar from joining as-of; not credited payroll/service calculation |
| Salary information | effective [from,to) restricted amount, no aggregate by default, no payroll/ledger |

Report preview bound to filter/actor/authority/data version and approved M04 branding. Export/print current authorization rechecked. No raw private URL, NID, salary or leave reason unless purpose-specific authorized. Preview is not a committed operation.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
