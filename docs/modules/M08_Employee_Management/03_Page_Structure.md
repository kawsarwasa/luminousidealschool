# M08-03 — Page Structure & Filter Applicability

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Section register
| Section ID | Page | Section | Layout intent | Guard |
| --- | --- | --- | --- | --- |
| EM-P01-S01 | P01 | Header/actions | Four cards (total/active/non-active/approved leave); scoped list, department/designation filters. | Current scope and valid context; exact placement in page traceability below |
| EM-P01-S02 | P01 | Summary cards | Four cards (total/active/non-active/approved leave); scoped list, department/designation filters. | Current scope and valid context; exact placement in page traceability below |
| EM-P01-S03 | P01 | Search/filters | Four cards (total/active/non-active/approved leave); scoped list, department/designation filters. | Current scope and valid context; exact placement in page traceability below |
| EM-P01-S04 | P01 | Employee table | Four cards (total/active/non-active/approved leave); scoped list, department/designation filters. | Current scope and valid context; exact placement in page traceability below |
| EM-P01-S05 | P01 | Row actions | Four cards (total/active/non-active/approved leave); scoped list, department/designation filters. | Current scope and valid context; exact placement in page traceability below |
| EM-P01-S06 | P01 | Pagination | Four cards (total/active/non-active/approved leave); scoped list, department/designation filters. | Current scope and valid context; exact placement in page traceability below |
| EM-P02-S01 | P02 | Identity header | Shared common staff form; employee-only department, repeated qualification/experience. | Current scope and valid context; exact placement in page traceability below |
| EM-P02-S02 | P02 | Personal data | Shared common staff form; employee-only department, repeated qualification/experience. | Current scope and valid context; exact placement in page traceability below |
| EM-P02-S03 | P02 | Employment/department | Shared common staff form; employee-only department, repeated qualification/experience. | Current scope and valid context; exact placement in page traceability below |
| EM-P02-S04 | P02 | Qualification/experience | Shared common staff form; employee-only department, repeated qualification/experience. | Current scope and valid context; exact placement in page traceability below |
| EM-P02-S05 | P02 | Documents | Shared common staff form; employee-only department, repeated qualification/experience. | Current scope and valid context; exact placement in page traceability below |
| EM-P02-S06 | P02 | Validation/actions | Shared common staff form; employee-only department, repeated qualification/experience. | Current scope and valid context; exact placement in page traceability below |
| EM-P03-S01 | P03 | Identity header | Profile with current duties, effective appointment and account link separate. | Current scope and valid context; exact placement in page traceability below |
| EM-P03-S02 | P03 | Profile navigation | Profile with current duties, effective appointment and account link separate. | Current scope and valid context; exact placement in page traceability below |
| EM-P03-S03 | P03 | Personal overview | Profile with current duties, effective appointment and account link separate. | Current scope and valid context; exact placement in page traceability below |
| EM-P03-S04 | P03 | Employment/duty summary | Profile with current duties, effective appointment and account link separate. | Current scope and valid context; exact placement in page traceability below |
| EM-P03-S05 | P03 | Account/actions | Profile with current duties, effective appointment and account link separate. | Current scope and valid context; exact placement in page traceability below |
| EM-P04-S01 | P04 | Employee context | Employee context; Qualification rows; Experience rows; Actions | Current scope and valid context; exact placement in page traceability below |
| EM-P04-S02 | P04 | Qualification rows | Employee context; Qualification rows; Experience rows; Actions | Current scope and valid context; exact placement in page traceability below |
| EM-P04-S03 | P04 | Experience rows | Employee context; Qualification rows; Experience rows; Actions | Current scope and valid context; exact placement in page traceability below |
| EM-P04-S04 | P04 | Actions | Employee context; Qualification rows; Experience rows; Actions | Current scope and valid context; exact placement in page traceability below |
| EM-P05-S01 | P05 | Employee/as-of context | Current/historical duty tables with inclusive date range, edit/end impact. | Current scope and valid context; exact placement in page traceability below |
| EM-P05-S02 | P05 | Current duties | Current/historical duty tables with inclusive date range, edit/end impact. | Current scope and valid context; exact placement in page traceability below |
| EM-P05-S03 | P05 | Historical duties | Current/historical duty tables with inclusive date range, edit/end impact. | Current scope and valid context; exact placement in page traceability below |
| EM-P05-S04 | P05 | Validation/actions | Current/historical duty tables with inclusive date range, edit/end impact. | Current scope and valid context; exact placement in page traceability below |
| EM-P06-S01 | P06 | Employee context | Employee context; Document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| EM-P06-S02 | P06 | Document list | Employee context; Document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| EM-P06-S03 | P06 | Selected metadata | Employee context; Document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| EM-P06-S04 | P06 | Authorized actions | Employee context; Document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| EM-P07-S01 | P07 | Employee/as-of context | Read-only effective HR history; authorized handoff to M09. | Current scope and valid context; exact placement in page traceability below |
| EM-P07-S02 | P07 | Effective HR info | Read-only effective HR history; authorized handoff to M09. | Current scope and valid context; exact placement in page traceability below |
| EM-P07-S03 | P07 | Service timeline | Read-only effective HR history; authorized handoff to M09. | Current scope and valid context; exact placement in page traceability below |
| EM-P07-S04 | P07 | HR links/actions | Read-only effective HR history; authorized handoff to M09. | Current scope and valid context; exact placement in page traceability below |
| EM-P08-S01 | P08 | Report type | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| EM-P08-S02 | P08 | Applicable filters | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| EM-P08-S03 | P08 | Preview | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| EM-P08-S04 | P08 | Export/print | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| EM-P08-S05 | P08 | Feedback | Report type; Applicable filters; Preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | EMF-001 | — | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-010 | EM-A-001, EM-A-008 | EM-OUT-001, EM-OUT-009, EM-OUT-010, EM-OUT-011, EM-OUT-012 | — | — |
| P02 | EMF-003, EMF-004, EMF-005, EMF-006, EMF-007 | EM-IN-001, EM-IN-002, EM-IN-003, EM-IN-004, EM-IN-005, EM-IN-006, EM-IN-007, EM-IN-008, EM-IN-009, EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-013, EM-IN-027, EM-IN-028, EM-X-001, EM-X-002, EM-X-003, EM-X-010 | — | EM-A-001, EM-A-002, EM-A-007, EM-A-008 | EM-OUT-002 | — | EM-MD-001, EM-MD-002, EM-MD-003, EM-MD-004, EM-MD-007 |
| P03 | EMF-002, EMF-007, EMF-008, EMF-009, EMF-011, EMF-024, EMF-025, EMF-026 | EM-IN-003 | EM-FLT-006, EM-FLT-007 | EM-A-001, EM-A-002, EM-A-003, EM-A-004, EM-A-006, EM-A-008 | EM-OUT-003, EM-OUT-013, EM-OUT-014, EM-OUT-015 | EM-RPT-004 | EM-MD-002, EM-MD-008 |
| P04 | EMF-012, EMF-013, EMF-014, EMF-015 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-004, EM-X-005 | EM-FLT-007, EM-FLT-010 | EM-A-001, EM-A-007, EM-A-008 | EM-OUT-004 | — | EM-MD-003, EM-MD-004 |
| P05 | EMF-016, EMF-017, EMF-018, EMF-019 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006, EM-X-010 | EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-010 | EM-A-001, EM-A-005, EM-A-007, EM-A-008 | EM-OUT-005, EM-OUT-015 | EM-RPT-003 | EM-MD-005, EM-MD-006 |
| P06 | EMF-020, EMF-021 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008, EM-X-010 | EM-FLT-007, EM-FLT-010 | EM-A-001, EM-A-007, EM-A-008 | EM-OUT-006 | — | EM-MD-007 |
| P07 | EMF-008, EMF-009, EMF-010, EMF-011, EMF-022, EMF-023 | EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-028, EM-X-003 | EM-FLT-006, EM-FLT-007, EM-FLT-010 | EM-A-001, EM-A-003, EM-A-004, EM-A-007, EM-A-008 | EM-OUT-007, EM-OUT-013 | EM-RPT-005 | — |
| P08 | EMF-024 | EM-X-009, EM-X-010 | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-009, EM-FLT-010 | EM-A-001, EM-A-008 | EM-OUT-008 | EM-RPT-001, EM-RPT-002, EM-RPT-003, EM-RPT-004, EM-RPT-005 | EM-MD-008 |

## Filter applicability
| ID | Control | Applicable page(s) | Source / behavior |
| --- | --- | --- | --- |
| EM-FLT-001 | Search | P01,P08 | Authorized code/name max200 |
| EM-FLT-002 | Department | P01,P08 | M09 departments, nullable explicit |
| EM-FLT-003 | Designation | P01,P08 | M09 designation |
| EM-FLT-004 | Employment type | P01,P08 | M09 employment type |
| EM-FLT-005 | Staff status | P01,P08 | Effective HR state |
| EM-FLT-006 | Reference date | P03,P05,P07,P08 | Institution-local date or explicit authorized as-of |
| EM-FLT-007 | Employee reference | P03,P04,P05,P06,P07,P08 | Authorized employee ID |
| EM-FLT-008 | Duty state | P05,P08 | Effective/historical date-derived |
| EM-FLT-009 | Report type | P08 | Report registry |
| EM-FLT-010 | Pagination/sort | P01,P04,P05,P06,P07,P08 | Default25, stable sort |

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
| EM-P01-S01 | Header/actions | Breadcrumb/title, authorized Add/Reports | — (display/actions only) |
| EM-P01-S02 | Summary cards | Total/active/non-active/on approved leave distinct | — (display/actions only) |
| EM-P01-S03 | Search/filters | Search, department/designation/type/status filters | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005 |
| EM-P01-S04 | Employee table | Code/name/designation/department/type/effective status; no private NID | — (display/actions only) |
| EM-P01-S05 | Row actions | View/edit/duties/HR link authorized | — (display/actions only) |
| EM-P01-S06 | Pagination | Filtered total, stable sort and page size | EM-FLT-010 |
| EM-P02-S01 | Identity header | Create/edit context, code read-only after commit | EM-X-001, EM-A-002, EM-A-007 |
| EM-P02-S02 | Personal data | BN/EN names, DOB/gender, phone/email/address/NID | EM-IN-001, EM-IN-002, EM-IN-004, EM-IN-005, EM-IN-006, EM-IN-007, EM-IN-008, EM-IN-009 |
| EM-P02-S03 | Employment/department | Designation/department/type/joining/status; HR owns change | EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-013, EM-IN-028 |
| EM-P02-S04 | Qualification/experience | Repeating qualification and experience fields | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022 |
| EM-P02-S05 | Documents | Private photo/document metadata and staged references | EM-IN-003, EM-IN-027, EM-NX-002 |
| EM-P02-S06 | Validation/actions | Duplicate review/validation/save or cancel | EM-X-002, EM-X-003, EM-X-010, EM-NX-001 |
| EM-P03-S01 | Identity header | Identity header, photo, code, effective status | EM-IN-003, EM-FLT-006, EM-FLT-007, EM-A-002 |
| EM-P03-S02 | Profile navigation | Overview/qualification/duties/documents/history/account | — (display/actions only) |
| EM-P03-S03 | Personal overview | Authorized personal information | — (display/actions only) |
| EM-P03-S04 | Employment/duty summary | Effective appointment/department and current duties | EM-A-003 |
| EM-P03-S05 | Account/actions | M05 linked account and authorized actions | EM-A-004, EM-A-006 |
| EM-P04-S01 | Employee context | Employee code/context | EM-FLT-007, EM-A-007 |
| EM-P04-S02 | Qualification rows | Degree/institution/subject/year/result and actions | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-X-004 |
| EM-P04-S03 | Experience rows | Employer/designation/start/end and actions | EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-005 |
| EM-P04-S04 | Actions | Add/edit/archive validation and history | EM-FLT-010 |
| EM-P05-S01 | Employee/as-of context | Employee, effective date and context | EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-A-005, EM-A-007 |
| EM-P05-S02 | Current duties | Duty title/description/start/end/current state | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-006, EM-NX-003 |
| EM-P05-S03 | Historical duties | Ended/voided/replaced duty rows | — (display/actions only) |
| EM-P05-S04 | Validation/actions | Add/change/end/correct with reason/impact | EM-X-003, EM-X-010, EM-FLT-010 |
| EM-P06-S01 | Employee context | Employee code/context and authorized upload | EM-FLT-007, EM-A-007 |
| EM-P06-S02 | Document list | File type/name/version/date/archive state | EM-IN-027, EM-X-007, EM-X-008 |
| EM-P06-S03 | Selected metadata | Selected permitted metadata | — (display/actions only) |
| EM-P06-S04 | Authorized actions | View/download/replace/archive with protected file access | EM-X-003, EM-X-010, EM-FLT-010 |
| EM-P07-S01 | Employee/as-of context | Employee code/as-of | EM-FLT-006, EM-FLT-007, EM-A-007 |
| EM-P07-S02 | Effective HR info | Effective designation, department/type/status, elapsed duration | EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-028 |
| EM-P07-S03 | Service timeline | Appointment and service events/effective dates | — (display/actions only) |
| EM-P07-S04 | HR links/actions | M09 authorized link/report | EM-X-003, EM-FLT-010, EM-A-003, EM-A-004 |
| EM-P08-S01 | Report type | Directory/department-designation/duty/profile/history report | EM-FLT-009 |
| EM-P08-S02 | Applicable filters | Applicable department/type/status/date/staff context | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-006, EM-FLT-007, EM-FLT-008 |
| EM-P08-S03 | Preview | Authorized preview/columns/filter snapshot | EM-X-010 |
| EM-P08-S04 | Export/print | PDF/XLSX/print separately authorized | EM-X-009 |
| EM-P08-S05 | Feedback | Safe processing/empty/error/result | EM-FLT-010 |

## R2 context behavior
| ID | Control | Pages | Source/default | Server and UI behavior |
| --- | --- | --- | --- | --- |
| EM-FLT-001 | Search | P01,P08 | Authorized code/name max200 | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-002 | Department | P01,P08 | M09 departments, nullable explicit | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-003 | Designation | P01,P08 | M09 designation | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-004 | Employment type | P01,P08 | M09 employment type | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-005 | Staff status | P01,P08 | Effective HR state | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-006 | Reference date | P03,P05,P07,P08 | Institution-local date or explicit authorized as-of | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-007 | Employee reference | P03,P04,P05,P06,P07,P08 | Authorized employee ID | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-008 | Duty state | P05,P08 | Effective/historical date-derived | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-009 | Report type | P08 | Report registry | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| EM-FLT-010 | Pagination/sort | P01,P04,P05,P06,P07,P08 | Default25, stable sort | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
