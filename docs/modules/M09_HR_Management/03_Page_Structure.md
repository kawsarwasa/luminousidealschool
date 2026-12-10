# M09-03 — Page Structure & Filter Applicability

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Section register
| Section ID | Page | Section | Layout intent | Guard |
| --- | --- | --- | --- | --- |
| HR-P01-S01 | P01 | Header | Distinct staff counts and approved leave by type; no salary cards. | Current scope and valid context; exact placement in page traceability below |
| HR-P01-S02 | P01 | Summary | Distinct staff counts and approved leave by type; no salary cards. | Current scope and valid context; exact placement in page traceability below |
| HR-P01-S03 | P01 | Staff filters | Distinct staff counts and approved leave by type; no salary cards. | Current scope and valid context; exact placement in page traceability below |
| HR-P01-S04 | P01 | Staff directory | Distinct staff counts and approved leave by type; no salary cards. | Current scope and valid context; exact placement in page traceability below |
| HR-P01-S05 | P01 | Authorized links | Distinct staff counts and approved leave by type; no salary cards. | Current scope and valid context; exact placement in page traceability below |
| HR-P01-S06 | P01 | Pagination | Distinct staff counts and approved leave by type; no salary cards. | Current scope and valid context; exact placement in page traceability below |
| HR-P02-S01 | P02 | Master type tabs | Master tabs with dependency counts; active/archive action subject to authorization. | Current scope and valid context; exact placement in page traceability below |
| HR-P02-S02 | P02 | Departments | Master tabs with dependency counts; active/archive action subject to authorization. | Current scope and valid context; exact placement in page traceability below |
| HR-P02-S03 | P02 | Designations | Master tabs with dependency counts; active/archive action subject to authorization. | Current scope and valid context; exact placement in page traceability below |
| HR-P02-S04 | P02 | Employment types | Master tabs with dependency counts; active/archive action subject to authorization. | Current scope and valid context; exact placement in page traceability below |
| HR-P02-S05 | P02 | Dependency/actions | Master tabs with dependency counts; active/archive action subject to authorization. | Current scope and valid context; exact placement in page traceability below |
| HR-P03-S01 | P03 | Staff context | Selected staff and current appointment beside historical intervals; review panel before apply. | Current scope and valid context; exact placement in page traceability below |
| HR-P03-S02 | P03 | Current appointment | Selected staff and current appointment beside historical intervals; review panel before apply. | Current scope and valid context; exact placement in page traceability below |
| HR-P03-S03 | P03 | History | Selected staff and current appointment beside historical intervals; review panel before apply. | Current scope and valid context; exact placement in page traceability below |
| HR-P03-S04 | P03 | Proposed change | Selected staff and current appointment beside historical intervals; review panel before apply. | Current scope and valid context; exact placement in page traceability below |
| HR-P03-S05 | P03 | Impact/actions | Selected staff and current appointment beside historical intervals; review panel before apply. | Current scope and valid context; exact placement in page traceability below |
| HR-P04-S01 | P04 | Type registry | Explicit working/calendar policy; entitlement grid by year/type. | Current scope and valid context; exact placement in page traceability below |
| HR-P04-S02 | P04 | Entitlement context | Explicit working/calendar policy; entitlement grid by year/type. | Current scope and valid context; exact placement in page traceability below |
| HR-P04-S03 | P04 | Entitlement list | Explicit working/calendar policy; entitlement grid by year/type. | Current scope and valid context; exact placement in page traceability below |
| HR-P04-S04 | P04 | Validation/actions | Explicit working/calendar policy; entitlement grid by year/type. | Current scope and valid context; exact placement in page traceability below |
| HR-P05-S01 | P05 | Header | Pending/approved/rejected list and new application dialog; pending day estimate distinct. | Current scope and valid context; exact placement in page traceability below |
| HR-P05-S02 | P05 | Filters | Pending/approved/rejected list and new application dialog; pending day estimate distinct. | Current scope and valid context; exact placement in page traceability below |
| HR-P05-S03 | P05 | Application list | Pending/approved/rejected list and new application dialog; pending day estimate distinct. | Current scope and valid context; exact placement in page traceability below |
| HR-P05-S04 | P05 | Application detail | Pending/approved/rejected list and new application dialog; pending day estimate distinct. | Current scope and valid context; exact placement in page traceability below |
| HR-P05-S05 | P05 | New application action | Pending/approved/rejected list and new application dialog; pending day estimate distinct. | Current scope and valid context; exact placement in page traceability below |
| HR-P06-S01 | P06 | Application context | Side-by-side calendar count, entitlement balance and overlap; routine warning; approve/reject buttons require authority. | Current scope and valid context; exact placement in page traceability below |
| HR-P06-S02 | P06 | Calendar/day calculation | Side-by-side calendar count, entitlement balance and overlap; routine warning; approve/reject buttons require authority. | Current scope and valid context; exact placement in page traceability below |
| HR-P06-S03 | P06 | Balance/overlap checks | Side-by-side calendar count, entitlement balance and overlap; routine warning; approve/reject buttons require authority. | Current scope and valid context; exact placement in page traceability below |
| HR-P06-S04 | P06 | Routine impact | Side-by-side calendar count, entitlement balance and overlap; routine warning; approve/reject buttons require authority. | Current scope and valid context; exact placement in page traceability below |
| HR-P06-S05 | P06 | Decision/actions | Side-by-side calendar count, entitlement balance and overlap; routine warning; approve/reject buttons require authority. | Current scope and valid context; exact placement in page traceability below |
| HR-P07-S01 | P07 | Staff/year/type | Entitled + adjustment − approved used = remaining; pending separate; adjustment history. | Current scope and valid context; exact placement in page traceability below |
| HR-P07-S02 | P07 | Entitlement/balance | Entitled + adjustment − approved used = remaining; pending separate; adjustment history. | Current scope and valid context; exact placement in page traceability below |
| HR-P07-S03 | P07 | Approved/pending records | Entitled + adjustment − approved used = remaining; pending separate; adjustment history. | Current scope and valid context; exact placement in page traceability below |
| HR-P07-S04 | P07 | Adjustment history | Entitled + adjustment − approved used = remaining; pending separate; adjustment history. | Current scope and valid context; exact placement in page traceability below |
| HR-P07-S05 | P07 | Actions | Entitled + adjustment − approved used = remaining; pending separate; adjustment history. | Current scope and valid context; exact placement in page traceability below |
| HR-P08-S01 | P08 | Staff/current appointment | Current vs proposed designation/effective date; dependency review, apply and actual result. | Current scope and valid context; exact placement in page traceability below |
| HR-P08-S02 | P08 | Target designation/date | Current vs proposed designation/effective date; dependency review, apply and actual result. | Current scope and valid context; exact placement in page traceability below |
| HR-P08-S03 | P08 | Dependency review | Current vs proposed designation/effective date; dependency review, apply and actual result. | Current scope and valid context; exact placement in page traceability below |
| HR-P08-S04 | P08 | Approval/apply | Current vs proposed designation/effective date; dependency review, apply and actual result. | Current scope and valid context; exact placement in page traceability below |
| HR-P08-S05 | P08 | Outcome/history | Current vs proposed designation/effective date; dependency review, apply and actual result. | Current scope and valid context; exact placement in page traceability below |
| HR-P09-S01 | P09 | Staff type context | Staff type context; M08 duties/M07 academic responsibilities; Authorized handoff; History | Current scope and valid context; exact placement in page traceability below |
| HR-P09-S02 | P09 | M08 duties/M07 academic responsibilities | Staff type context; M08 duties/M07 academic responsibilities; Authorized handoff; History | Current scope and valid context; exact placement in page traceability below |
| HR-P09-S03 | P09 | Authorized handoff | Staff type context; M08 duties/M07 academic responsibilities; Authorized handoff; History | Current scope and valid context; exact placement in page traceability below |
| HR-P09-S04 | P09 | History | Staff type context; M08 duties/M07 academic responsibilities; Authorized handoff; History | Current scope and valid context; exact placement in page traceability below |
| HR-P10-S01 | P10 | Restricted staff context | Restricted area, amount/date table, no pay button or payroll totals. | Current scope and valid context; exact placement in page traceability below |
| HR-P10-S02 | P10 | Effective amount | Restricted area, amount/date table, no pay button or payroll totals. | Current scope and valid context; exact placement in page traceability below |
| HR-P10-S03 | P10 | History | Restricted area, amount/date table, no pay button or payroll totals. | Current scope and valid context; exact placement in page traceability below |
| HR-P10-S04 | P10 | Authorized change/feedback | Restricted area, amount/date table, no pay button or payroll totals. | Current scope and valid context; exact placement in page traceability below |
| HR-P11-S01 | P11 | Staff and current state | Separation type/date, service history and current eligibility impact, approval/apply separation. | Current scope and valid context; exact placement in page traceability below |
| HR-P11-S02 | P11 | Retirement/resignation request | Separation type/date, service history and current eligibility impact, approval/apply separation. | Current scope and valid context; exact placement in page traceability below |
| HR-P11-S03 | P11 | Effective date/evidence | Separation type/date, service history and current eligibility impact, approval/apply separation. | Current scope and valid context; exact placement in page traceability below |
| HR-P11-S04 | P11 | Impact review | Separation type/date, service history and current eligibility impact, approval/apply separation. | Current scope and valid context; exact placement in page traceability below |
| HR-P11-S05 | P11 | Approval/apply and result | Separation type/date, service history and current eligibility impact, approval/apply separation. | Current scope and valid context; exact placement in page traceability below |
| HR-P12-S01 | P12 | Staff/as-of context | Chronological appointment/service timeline with explicit date basis. | Current scope and valid context; exact placement in page traceability below |
| HR-P12-S02 | P12 | Appointment history | Chronological appointment/service timeline with explicit date basis. | Current scope and valid context; exact placement in page traceability below |
| HR-P12-S03 | P12 | Service events | Chronological appointment/service timeline with explicit date basis. | Current scope and valid context; exact placement in page traceability below |
| HR-P12-S04 | P12 | Service duration | Chronological appointment/service timeline with explicit date basis. | Current scope and valid context; exact placement in page traceability below |
| HR-P12-S05 | P12 | Authorized export | Chronological appointment/service timeline with explicit date basis. | Current scope and valid context; exact placement in page traceability below |
| HR-P13-S01 | P13 | Report type | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| HR-P13-S02 | P13 | Applicable filters | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| HR-P13-S03 | P13 | Preview | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| HR-P13-S04 | P13 | Export/print | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| HR-P13-S05 | P13 | Feedback | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | HRF-001, HRF-002, HRF-040 | — | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-014 | HR-A-001, HR-A-002, HR-A-011 | HR-OUT-001, HR-OUT-014, HR-OUT-015 | — | — |
| P02 | HRF-003, HRF-004, HRF-005, HRF-006 | HR-IN-001, HR-IN-002, HR-IN-003, HR-IN-004, HR-IN-005, HR-IN-006, HR-IN-007, HR-X-001, HR-X-002 | HR-FLT-002 | HR-A-001, HR-A-011 | HR-OUT-002 | — | HR-MD-001, HR-MD-002, HR-MD-003 |
| P03 | HRF-007, HRF-008, HRF-009, HRF-010, HRF-011, HRF-039 | HR-IN-008, HR-IN-009, HR-IN-010, HR-IN-011, HR-IN-012, HR-X-003, HR-X-011 | HR-FLT-001, HR-FLT-004, HR-FLT-005, HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-002, HR-A-010, HR-A-011 | HR-OUT-003 | — | HR-MD-004 |
| P04 | HRF-012, HRF-013, HRF-014 | HR-IN-013, HR-IN-014, HR-IN-015, HR-IN-016, HR-IN-017, HR-IN-018, HR-X-004 | HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-011 | HR-A-001, HR-A-011 | HR-OUT-004 | — | HR-MD-005, HR-MD-006 |
| P05 | HRF-015, HRF-016, HRF-017 | HR-IN-019, HR-IN-020, HR-IN-021, HR-IN-022, HR-IN-023, HR-IN-024 | HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014 | HR-A-001, HR-A-003, HR-A-005, HR-A-011 | HR-OUT-005, HR-OUT-016 | HR-RPT-003 | HR-MD-007 |
| P06 | HRF-015, HRF-017, HRF-018, HRF-019, HRF-020, HRF-021, HRF-024 | HR-IN-025, HR-IN-026, HR-X-005, HR-X-011, HR-X-012 | HR-FLT-012 | HR-A-001, HR-A-003, HR-A-004, HR-A-005, HR-A-006, HR-A-007, HR-A-011 | HR-OUT-006, HR-OUT-016, HR-OUT-017, HR-OUT-019 | — | HR-MD-008, HR-MD-009 |
| P07 | HRF-022, HRF-023, HRF-024, HRF-025 | HR-X-005, HR-X-006, HR-X-007 | HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014 | HR-A-001, HR-A-004, HR-A-005, HR-A-007, HR-A-011 | HR-OUT-007, HR-OUT-014, HR-OUT-015, HR-OUT-017, HR-OUT-018, HR-OUT-019 | HR-RPT-002, HR-RPT-004 | HR-MD-006, HR-MD-010 |
| P08 | HRF-026, HRF-027 | HR-IN-027, HR-IN-028, HR-IN-029, HR-X-011, HR-X-012 | HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-002, HR-A-006, HR-A-011 | HR-OUT-008 | — | HR-MD-011 |
| P09 | HRF-028, HRF-029 | HR-X-010 | HR-FLT-011 | HR-A-001, HR-A-011 | HR-OUT-009 | — | — |
| P10 | HRF-030, HRF-031, HRF-032 | HR-IN-030, HR-IN-031, HR-X-008, HR-X-009, HR-X-011, HR-X-012 | HR-FLT-001, HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-008, HR-A-011 | HR-OUT-010 | HR-RPT-006 | HR-MD-012 |
| P11 | HRF-033, HRF-034, HRF-035, HRF-039 | HR-IN-032, HR-IN-033, HR-IN-034, HR-IN-035, HR-IN-036, HR-X-011, HR-X-012 | HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-002, HR-A-006, HR-A-007, HR-A-010, HR-A-011 | HR-OUT-011 | — | HR-MD-013 |
| P12 | HRF-036, HRF-037 | — | HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-FLT-014 | HR-A-001, HR-A-002, HR-A-009, HR-A-011 | HR-OUT-012, HR-OUT-020 | HR-RPT-005, HR-RPT-007 | HR-MD-014 |
| P13 | HRF-038 | HR-X-013 | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-013, HR-FLT-014 | HR-A-001, HR-A-011 | HR-OUT-013 | HR-RPT-001, HR-RPT-002, HR-RPT-003, HR-RPT-004, HR-RPT-005, HR-RPT-006, HR-RPT-007 | HR-MD-014 |

## Filter applicability
| ID | Control | Applicable page(s) | Source / behavior |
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

## Context rules
Parent change resets invalid child, not unrelated data. Historical explicit year/as-of remains selected; default active year only when absent. Optional section/shift/group only if configured. Effective status labels separate; no hidden unauthorized count. List counts and pagination use same authorized filters. Search/sort allowlisted. Common states:
- Loading / duplicate submission blocked
- Authorized empty
- No search match
- Validation error with field text
- Restricted without existence disclosure
- Required source unavailable
- Invalid or expired context
- Stale revision conflict
- Unsaved change warning
- Actual committed success
- Processing error / safe retry

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 exact section placement register
| Section ID | Title | Specific content / action | Input/control IDs |
| --- | --- | --- | --- |
| HR-P01-S01 | Header | HR title and authorized actions | HR-A-002 |
| HR-P01-S02 | Summary | Distinct staff/teacher/employee and leave status counts; no salary summary by default | — (display/actions only) |
| HR-P01-S03 | Staff filters | Type/department/designation/status/date filters | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006 |
| HR-P01-S04 | Staff directory | Code/name/type/current designation/department/status | — (display/actions only) |
| HR-P01-S05 | Authorized links | Authorized appointment/leave/history links | — (display/actions only) |
| HR-P01-S06 | Pagination | Filtered totals and stable sort | HR-FLT-014 |
| HR-P02-S01 | Master type tabs | Department/designation/employment type tabs | — (display/actions only) |
| HR-P02-S02 | Departments | Name/description/active status and dependency count | HR-IN-001, HR-IN-002 |
| HR-P02-S03 | Designations | Name/type/department/rank/active state | HR-IN-003, HR-IN-004, HR-IN-005, HR-IN-006 |
| HR-P02-S04 | Employment types | Name/description/active state | HR-IN-007 |
| HR-P02-S05 | Dependency/actions | Create/edit/archive guarded; referenced history intact | HR-X-001, HR-X-002, HR-FLT-002 |
| HR-P03-S01 | Staff context | Staff code/type and reference date | HR-FLT-001, HR-FLT-004, HR-FLT-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-010 |
| HR-P03-S02 | Current appointment | Effective designation/type/department/from/to | — (display/actions only) |
| HR-P03-S03 | History | Historical appointment intervals | — (display/actions only) |
| HR-P03-S04 | Proposed change | Proposed designation/type/department/from/to/order file | HR-IN-008, HR-IN-009, HR-IN-010, HR-IN-011, HR-IN-012, HR-X-003, HR-NX-001 |
| HR-P03-S05 | Impact/actions | Approval/apply, impact and actual committed result | HR-X-011, HR-NX-002, HR-NX-005 |
| HR-P04-S01 | Type registry | Leave name/type applicability/day-count policy | HR-IN-013, HR-IN-014 |
| HR-P04-S02 | Entitlement context | Selected staff/year/type | HR-IN-015, HR-IN-016, HR-IN-017, HR-X-004, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-011 |
| HR-P04-S03 | Entitlement list | Entitled days/approved adjustment/use/remaining | HR-IN-018 |
| HR-P04-S04 | Validation/actions | Validate duplicate entitlement, nonnegative balance, edit via authorized policy | — (display/actions only) |
| HR-P05-S01 | Header | Leave application title/new action | HR-A-005 |
| HR-P05-S02 | Filters | Staff/year/type/status/date context | HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011 |
| HR-P05-S03 | Application list | Request ref/staff/type/dates/days/status | — (display/actions only) |
| HR-P05-S04 | Application detail | Authorized selected reason/evidence and current revision | HR-IN-019, HR-IN-020, HR-IN-021, HR-IN-022, HR-IN-023, HR-IN-024 |
| HR-P05-S05 | New application action | New request modal, submit/cancel | HR-FLT-014, HR-A-003 |
| HR-P06-S01 | Application context | Request/staff/type/date/revision | HR-NX-004, HR-FLT-012, HR-A-005, HR-A-006 |
| HR-P06-S02 | Calendar/day calculation | Inclusive dates, counted dates, calendar version and policy | HR-A-003 |
| HR-P06-S03 | Balance/overlap checks | Entitlement/use/adjustment/balance and overlap | HR-X-005, HR-A-004 |
| HR-P06-S04 | Routine impact | Affected future published slots, no routine mutation | HR-A-007 |
| HR-P06-S05 | Decision/actions | Approve/reject/cancel/reversal; reason, independent review, actual outcome | HR-IN-025, HR-IN-026, HR-X-011, HR-X-012, HR-NX-003 |
| HR-P07-S01 | Staff/year/type | Staff/year/type context | — (display/actions only) |
| HR-P07-S02 | Entitlement/balance | Entitled, signed adjustments, approved use, balance | HR-X-005, HR-X-006, HR-A-004 |
| HR-P07-S03 | Approved/pending records | Approved and pending requests separately | — (display/actions only) |
| HR-P07-S04 | Adjustment history | Adjustment signed days/reason/actor/time | HR-A-005 |
| HR-P07-S05 | Actions | Authorized nonzero adjustment and balance check | HR-X-007, HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-007 |
| HR-P08-S01 | Staff/current appointment | Staff/current designation and appointment | — (display/actions only) |
| HR-P08-S02 | Target designation/date | Target designation/effective date/order evidence | HR-IN-027, HR-IN-028, HR-IN-029 |
| HR-P08-S03 | Dependency review | Scope/assignment/account/routine impact | — (display/actions only) |
| HR-P08-S04 | Approval/apply | Separate approve/apply actions; no early effect | HR-X-011, HR-X-012, HR-NX-002, HR-NX-005 |
| HR-P08-S05 | Outcome/history | Actual event and effective history | HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-006 |
| HR-P09-S01 | Staff type context | Staff type and code context | HR-FLT-011 |
| HR-P09-S02 | M08 duties/M07 academic responsibilities | Employee duty rows via M08; teacher academic responsibility via M07 | HR-X-010 |
| HR-P09-S03 | Authorized handoff | Authorized canonical service link, not duplicate writes | — (display/actions only) |
| HR-P09-S04 | History | Effective/historical duty context | — (display/actions only) |
| HR-P10-S01 | Restricted staff context | Restricted staff identity/as-of | HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-A-008 |
| HR-P10-S02 | Effective amount | Current salary amount/effective date only if authorized | — (display/actions only) |
| HR-P10-S03 | History | Past/future effective intervals and remarks | — (display/actions only) |
| HR-P10-S04 | Authorized change/feedback | Authorized change/approval; no pay action or ledger | HR-IN-030, HR-IN-031, HR-X-008, HR-X-009, HR-X-011, HR-X-012 |
| HR-P11-S01 | Staff and current state | Staff/current effective appointment and state | — (display/actions only) |
| HR-P11-S02 | Retirement/resignation request | Retirement or resignation choice, reason | HR-IN-032, HR-IN-033, HR-IN-035 |
| HR-P11-S03 | Effective date/evidence | Effective date/order evidence | HR-IN-034, HR-IN-036 |
| HR-P11-S04 | Impact review | Affected grants, signatory and routine dependencies | — (display/actions only) |
| HR-P11-S05 | Approval/apply and result | Approve/apply with actual effective outcome | HR-X-011, HR-X-012, HR-NX-002, HR-NX-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-006, HR-A-007, HR-A-010 |
| HR-P12-S01 | Staff/as-of context | Staff/as-of context | HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-A-002 |
| HR-P12-S02 | Appointment history | Appointment designation/type/department/effective intervals | — (display/actions only) |
| HR-P12-S03 | Service events | Event/date/old-new state/authorized reason | — (display/actions only) |
| HR-P12-S04 | Service duration | Calendar elapsed duration labelled; credited duration unavailable | HR-A-009 |
| HR-P12-S05 | Authorized export | Authorized export/print | HR-FLT-014 |
| HR-P13-S01 | Report type | Report type registry | HR-FLT-013 |
| HR-P13-S02 | Applicable filters | Applicable staff/type/year/department/status/date filters | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010 |
| HR-P13-S03 | Preview | Authorized dataset, salary/reason field restrictions | — (display/actions only) |
| HR-P13-S04 | Export/print | Separate PDF/XLSX/print action | HR-X-013 |
| HR-P13-S05 | Feedback | Processing/empty/unavailable/conflict/actual result | HR-FLT-014 |

## R2 context behavior
| ID | Control | Pages | Source/default | Server and UI behavior |
| --- | --- | --- | --- | --- |
| HR-FLT-001 | Staff search | P01,P03,P05,P07,P10,P12,P13 | Code/name; no NID default search | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-002 | Staff type | P01,P02,P04,P05,P07,P13 | Teacher/employee registry | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-003 | Department | P01,P13 | M09 reference | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-004 | Designation | P01,P03,P13 | M09 reference | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-005 | Employment type | P01,P03,P13 | M09 reference | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-006 | Staff status | P01,P13 | Effective state | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-007 | Academic year | P04,P05,P07,P13 | M04 reference | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-008 | Leave type | P04,P05,P07,P13 | Applicable type | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-009 | Leave status | P05,P07,P13 | Approved workflow state | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-010 | Date range/as-of | P03,P05,P07,P08,P10,P11,P12,P13 | Explicit date context; no implicit historic rewrite | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-011 | Staff reference | P03,P04,P05,P07,P08,P09,P10,P11,P12 | Authorized target | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-012 | Application reference | P06 | Same-school authorized application | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-013 | Report type | P13 | Registry; salary restricted | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| HR-FLT-014 | Pagination/sort | P01,P05,P07,P12,P13 | Stable sort; default25 | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
