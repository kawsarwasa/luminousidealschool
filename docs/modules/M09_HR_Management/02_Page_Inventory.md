# M09-02 — Page Inventory

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Navigation
HR Overview P01; Configuration P02; Employment P03/P08/P09/P11/P12; Leave P04–P07; Restricted Salary P10; HR Reports P13. Staff context reused, salary link only with current permission.

## Logical pages and proposed route/template ownership
Template root `frontend/admin_dashboard/pages/hr/` is a candidate; reconcile against architecture at implementation; no files created in repo. UUID converters and static route precedence required.

| Page | Name | Route | Template | Navigation | Sections |
| --- | --- | --- | --- | --- | --- |
| P01 | HR Overview & Directory | /admin/hr/ | hr_overview.html | HR Overview | Header; Summary; Staff filters; Staff directory; Authorized links; Pagination |
| P02 | HR Master Data | /admin/hr/masters/ | hr_masters.html | Configuration | Master type tabs; Departments; Designations; Employment types; Dependency/actions |
| P03 | Appointments | /admin/hr/appointments/ | hr_appointments.html | Employment | Staff context; Current appointment; History; Proposed change; Impact/actions |
| P04 | Leave Types & Entitlements | /admin/hr/leave-settings/ | hr_leave_settings.html | Leave | Type registry; Entitlement context; Entitlement list; Validation/actions |
| P05 | Leave Applications | /admin/hr/leave/ | hr_leave_list.html | Leave | Header; Filters; Application list; Application detail; New application action |
| P06 | Leave Review | /admin/hr/leave/<id>/review/ | hr_leave_review.html | Leave | Application context; Calendar/day calculation; Balance/overlap checks; Routine impact; Decision/actions |
| P07 | Leave Balance & Adjustments | /admin/hr/leave-balance/ | hr_leave_balance.html | Leave | Staff/year/type; Entitlement/balance; Approved/pending records; Adjustment history; Actions |
| P08 | Promotion | /admin/hr/promotions/ | hr_promotions.html | Employment | Staff/current appointment; Target designation/date; Dependency review; Approval/apply; Outcome/history |
| P09 | Duty Coordination | /admin/hr/duties/ | hr_duties.html | Employment | Staff type context; M08 duties/M07 academic responsibilities; Authorized handoff; History |
| P10 | Salary Information | /admin/hr/salary-info/ | hr_salary_info.html | Restricted Salary | Restricted staff context; Effective amount; History; Authorized change/feedback |
| P11 | Separation | /admin/hr/separation/ | hr_separation.html | Employment | Staff and current state; Retirement/resignation request; Effective date/evidence; Impact review; Approval/apply and result |
| P12 | Service History | /admin/hr/service-history/ | hr_service_history.html | Employment | Staff/as-of context; Appointment history; Service events; Service duration; Authorized export |
| P13 | HR Reports | /admin/hr/reports/ | hr_reports.html | HR Reports | Report type; Applicable filters; Preview; Export/print; Feedback |

## Function to page mapping
| Function | Page / service | Responsibility |
| --- | --- | --- |
| HRF-001 | P01 | Authorized staff/leave summaries; salary excluded from ordinary overview. |
| HRF-002 | P01 | Distinct linked teacher/employee staff; no duplicate master. |
| HRF-003 | P02 | Create/edit/disable departments with dependency checks. |
| HRF-004 | P02 | Create/edit compatible designation, staff type, optional department/rank. |
| HRF-005 | P02 | Maintain allowed types; preserve historical references. |
| HRF-006 | P02 | Block destructive deletion of referenced HR master records. |
| HRF-007 | P03 | Resolve effective and historical appointments. |
| HRF-008 | P03 | Authorized initial staff appointment coordinated with M07/M08 registration. |
| HRF-009 | P03 | Effective dated authorized new appointment and history. |
| HRF-010 | P03 | Reject overlapping primary appointment; verify staff type and dates. |
| HRF-011 | P03 | Resolve designation/type/status as of date; missing history distinct. |
| HRF-012 | P04 | Explicit applicable staff type and day-count policy. |
| HRF-013 | P04 | Staff/year/type annual entitlement; nonnegative days. |
| HRF-014 | P04 | Authorized entitlement records and effective policies. |
| HRF-015 | P05,P06 | Inclusive requested dates; explicit working/calendar-day count using M04 version. |
| HRF-016 | P05 | Authorized staff/type/dates/reason/private evidence, pending only. |
| HRF-017 | P05,P06 | Scoped pending/decided applications, safe details. |
| HRF-018 | P06 | Check staff/type, entitlement, dates, overlap, calendar and permissions. |
| HRF-019 | P06 | Transactional revalidation and authorized decision; no direct routine edit. |
| HRF-020 | P06 | Authorized reason and recorded decision; no balance debit. |
| HRF-021 | P06 | Proposed authorized cancellation/correction preserving audit; B-13: count unreversed confirmed conversions; release only on successful reversal. |
| HRF-022 | P07 | Entitlement plus approved adjustments minus approved leave; pending separate. |
| HRF-023 | P07 | Authorized append-only positive/negative nonzero adjustment with reason. |
| HRF-024 | P06,P07 | Identify affected published teacher slots; warn M14/M15, not publish changes. |
| HRF-025 | P07 | Distinct effective leave records and date-scoped staff list. |
| HRF-026 | P08 | Authorized new designation and effective date, review impact. |
| HRF-027 | P08 | Separate applicable review/apply, new appointment and service event atomic. |
| HRF-028 | P09 | Use M08 employee_duties; teacher class responsibilities remain M07. |
| HRF-029 | P09 | Authorized current/historical duty references, no independent duplicate table. |
| HRF-030 | P10 | Restricted amount/effective date/remarks, informational only. |
| HRF-031 | P10 | Restricted effective amounts and historical intervals. |
| HRF-032 | P10 | Authorized versioned correction, no payroll/payment/ledger. |
| HRF-033 | P11 | Staff/type/date/reason/private order file, authorized review. |
| HRF-034 | P11 | Same effective separation workflow with distinct type. |
| HRF-035 | P11 | Authorized employment transition, service event, dependency and M05 eligibility coordination. |
| HRF-036 | P12 | Appointments, promotion, separation and other authorized service events. |
| HRF-037 | P12 | Reference-date service calculation; gaps policy unresolved. |
| HRF-038 | P13 | Directory, leave balance, applications/approved list, designation/service history and restricted salary. |
| HRF-039 | P03,P11,svc | Current effective employment state for M04/M05/M07/M08. |
| HRF-040 | P01,svc | Committed leave/appointment/eligibility events and safe outbox. |

## Dialog inventory
| ID | Dialog | Parent | Content |
| --- | --- | --- | --- |
| HR-MD-001 | Department Editor | P02 | Name, description, active state, dependency review |
| HR-MD-002 | Designation Editor | P02 | Name, staff type, department, rank |
| HR-MD-003 | Employment Type Editor | P02 | Name, description, dependency review |
| HR-MD-004 | Appointment Editor | P03 | Staff, designation, type context, effective dates, order file |
| HR-MD-005 | Leave Type Editor | P04 | Name, applicable type, explicit day-count policy |
| HR-MD-006 | Entitlement Editor | P04,P07 | Staff/year/type/days; current balance and dependency check |
| HR-MD-007 | Leave Application | P05 | Staff/type/dates/reason/evidence; calculated preview |
| HR-MD-008 | Leave Decision | P06 | Approve/reject, remarks, current entitlement, overlap/impact |
| HR-MD-009 | Leave Correction Review | P06 | Original decision, reason, date, impact; policy gate |
| HR-MD-010 | Leave Adjustment | P07 | Entitlement, signed days, reason, proposed balance |
| HR-MD-011 | Promotion Review | P08 | Current/target designation, date, authority, impact, confirmation |
| HR-MD-012 | Salary Information Editor | P10 | Restricted amount, date, remarks, version; no payroll action |
| HR-MD-013 | Separation Review | P11 | Type/date/evidence, account/routine impact, approval/apply |
| HR-MD-014 | Report Export | P12,P13 | Authorized report/filter snapshot/format |

## Page acceptance
| Test ID | Page | Expected |
| --- | --- | --- |
| HR-PT-001 | P01 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-002 | P02 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-003 | P03 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-004 | P04 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-005 | P05 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-006 | P06 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-007 | P07 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-008 | P08 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-009 | P09 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-010 | P10 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-011 | P11 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-012 | P12 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| HR-PT-013 | P13 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |

Service-only operations have no second screen. Modal confirmation does not grant authority.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 complete page traceability
| Page | Name | Functions | Input/controls (section-specific) | Outputs/reports | Dialogs |
| --- | --- | --- | --- | --- | --- |
| P01 | HR Overview & Directory | HRF-001, HRF-002, HRF-040 | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-014, HR-A-002 | HR-OUT-001, HR-OUT-014, HR-OUT-015 |  |
| P02 | HR Master Data | HRF-003, HRF-004, HRF-005, HRF-006 | HR-IN-001, HR-IN-002, HR-IN-003, HR-IN-004, HR-IN-005, HR-IN-006, HR-IN-007, HR-X-001, HR-X-002, HR-FLT-002 | HR-OUT-002 | HR-MD-001, HR-MD-002, HR-MD-003 |
| P03 | Appointments | HRF-007, HRF-008, HRF-009, HRF-010, HRF-011, HRF-039 | HR-IN-008, HR-IN-009, HR-IN-010, HR-IN-011, HR-IN-012, HR-X-003, HR-X-011, HR-NX-001, HR-NX-002, HR-NX-005, HR-FLT-001, HR-FLT-004, HR-FLT-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-010 | HR-OUT-003 | HR-MD-004 |
| P04 | Leave Types & Entitlements | HRF-012, HRF-013, HRF-014 | HR-IN-013, HR-IN-014, HR-IN-015, HR-IN-016, HR-IN-017, HR-IN-018, HR-X-004, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-011 | HR-OUT-004 | HR-MD-005, HR-MD-006 |
| P05 | Leave Applications | HRF-015, HRF-016, HRF-017 | HR-IN-019, HR-IN-020, HR-IN-021, HR-IN-022, HR-IN-023, HR-IN-024, HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-003, HR-A-005 | HR-OUT-005, HR-OUT-016, HR-RPT-003 | HR-MD-007 |
| P06 | Leave Review | HRF-015, HRF-017, HRF-018, HRF-019, HRF-020, HRF-021, HRF-024 | HR-IN-025, HR-IN-026, HR-X-005, HR-X-011, HR-X-012, HR-NX-003, HR-NX-004, HR-FLT-012, HR-A-003, HR-A-004, HR-A-005, HR-A-006, HR-A-007 | HR-OUT-006, HR-OUT-016, HR-OUT-017, HR-OUT-019 | HR-MD-008, HR-MD-009 |
| P07 | Leave Balance & Adjustments | HRF-022, HRF-023, HRF-024, HRF-025 | HR-X-005, HR-X-006, HR-X-007, HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-004, HR-A-005, HR-A-007 | HR-OUT-007, HR-OUT-014, HR-OUT-015, HR-OUT-017, HR-OUT-018, HR-OUT-019, HR-RPT-002, HR-RPT-004 | HR-MD-006, HR-MD-010 |
| P08 | Promotion | HRF-026, HRF-027 | HR-IN-027, HR-IN-028, HR-IN-029, HR-X-011, HR-X-012, HR-NX-002, HR-NX-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-006 | HR-OUT-008 | HR-MD-011 |
| P09 | Duty Coordination | HRF-028, HRF-029 | HR-X-010, HR-FLT-011 | HR-OUT-009 |  |
| P10 | Salary Information | HRF-030, HRF-031, HRF-032 | HR-IN-030, HR-IN-031, HR-X-008, HR-X-009, HR-X-011, HR-X-012, HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-A-008 | HR-OUT-010, HR-RPT-006 | HR-MD-012 |
| P11 | Separation | HRF-033, HRF-034, HRF-035, HRF-039 | HR-IN-032, HR-IN-033, HR-IN-034, HR-IN-035, HR-IN-036, HR-X-011, HR-X-012, HR-NX-002, HR-NX-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-006, HR-A-007, HR-A-010 | HR-OUT-011 | HR-MD-013 |
| P12 | Service History | HRF-036, HRF-037 | HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-002, HR-A-009 | HR-OUT-012, HR-OUT-020, HR-RPT-005, HR-RPT-007 | HR-MD-014 |
| P13 | HR Reports | HRF-038 | HR-X-013, HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-013, HR-FLT-014 | HR-OUT-013, HR-RPT-001, HR-RPT-002, HR-RPT-003, HR-RPT-004, HR-RPT-005, HR-RPT-006, HR-RPT-007 | HR-MD-014 |

All service-only references stay service-only. New dialog AD-MD-013 (M10 only) is a contextual reversal review, not a new page.
| Dialog | Title | Page | Field IDs | Content | Security and lifecycle |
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
