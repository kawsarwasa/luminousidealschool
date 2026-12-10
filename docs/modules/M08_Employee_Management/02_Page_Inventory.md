# M08-02 — Page Inventory

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Navigation
Employee List → P01/P03–P07; Add Employee → P02; Employee Reports → P08. Profile views: Overview, Qualification/Experience, Duties, Documents, History, Account (M05).

## Logical pages and proposed route/template ownership
Template root `frontend/admin_dashboard/pages/employee/` is a candidate; reconcile against architecture at implementation; no files created in repo. UUID converters and static route precedence required.

| Page | Name | Route | Template | Navigation | Sections |
| --- | --- | --- | --- | --- | --- |
| P01 | Employee List | /admin/employees/ | employee_list.html | Employee List | Header/actions; Summary cards; Search/filters; Employee table; Row actions; Pagination |
| P02 | Employee Editor | /admin/employees/new/; /admin/employees/<id>/edit/ | employee_editor.html | Add Employee | Identity header; Personal data; Employment/department; Qualification/experience; Documents; Validation/actions |
| P03 | Employee Profile | /admin/employees/<id>/ | employee_profile.html | Employee List | Identity header; Profile navigation; Personal overview; Employment/duty summary; Account/actions |
| P04 | Qualification & Experience | /admin/employees/<id>/qualifications/ | employee_qualifications.html | Employee List | Employee context; Qualification rows; Experience rows; Actions |
| P05 | Employee Duties | /admin/employees/<id>/duties/ | employee_duties.html | Employee List | Employee/as-of context; Current duties; Historical duties; Validation/actions |
| P06 | Employee Documents | /admin/employees/<id>/documents/ | employee_documents.html | Employee List | Employee context; Document list; Selected metadata; Authorized actions |
| P07 | Employment & Service History | /admin/employees/<id>/history/ | employee_history.html | Employee List | Employee/as-of context; Effective HR info; Service timeline; HR links/actions |
| P08 | Employee Reports | /admin/employees/reports/ | employee_reports.html | Employee Reports | Report type; Applicable filters; Preview; Export/print; Feedback |

## Function to page mapping
| Function | Page / service | Responsibility |
| --- | --- | --- |
| EMF-001 | P01 | Authorized distinct employee list, filters and pagination. |
| EMF-002 | P03 | Resolve employee extension and shared staff master. |
| EMF-003 | P02 | Create common staff + employee extension with M09 initial appointment; verified reuse only. |
| EMF-004 | P02 | Edit personal data under current authorization, not independent employment changes. |
| EMF-005 | P02 | Immutable shared staff code, no duplicate sequence. |
| EMF-006 | P02 | Same protected cross-type review as M07; no auto merge. |
| EMF-007 | P02,P03 | Private photo attach/replace, public publication separate. |
| EMF-008 | P03,P07 | M09 effective service context, as-of date. |
| EMF-009 | P03,P07 | M09 designation and employee department reference. |
| EMF-010 | P07 | Approved M09 workflow; do not directly alter HR history. |
| EMF-011 | P03,P07 | Effective employment type, joining date, appointment history. |
| EMF-012 | P04 | Common repeating staff qualification rows. |
| EMF-013 | P04 | Authorized review/edit/archive with history protection. |
| EMF-014 | P04 | Common experience row, dates and institution. |
| EMF-015 | P04 | Validate and correct with audit. |
| EMF-016 | P05 | Record duty title, description, effective start/end under M09-approved context. |
| EMF-017 | P05 | Check dates, staff eligibility, dependency scope. |
| EMF-018 | P05 | As-of duties, date filter and history. |
| EMF-019 | P05 | Authorized change/end, no destructive history or duplicate HR duty master. |
| EMF-020 | P06 | Attach validated private staff media. |
| EMF-021 | P06 | View/download/replace/archive authorized file. |
| EMF-022 | P07 | Read M09 effective appointments, changes and separation. |
| EMF-023 | P07 | M09 approved state; M05 eligibility review. |
| EMF-024 | P08,P03 | Authorized directory, department/designation, duty/profile/service reports. |
| EMF-025 | P03 | M05 one verified staff link and actual account state. |
| EMF-026 | P03,svc | M03/M04/M09/M01/M02 safe authoritative projection. |

## Dialog inventory
| ID | Dialog | Parent | Content |
| --- | --- | --- | --- |
| EM-MD-001 | Duplicate Staff Review | P02 | Shared protected match review; evidence/decision/reason |
| EM-MD-002 | Photo Upload | P02,P03 | Private file/preview/replacement |
| EM-MD-003 | Qualification Editor | P02,P04 | Repeating row fields and revision |
| EM-MD-004 | Experience Editor | P02,P04 | Employer/designation/dates and revision |
| EM-MD-005 | Duty Editor | P05 | Title, description, dates, approved context |
| EM-MD-006 | End/Correct Duty | P05 | Target, effective date, reason and impact |
| EM-MD-007 | Document Editor | P02,P06 | Type/file/replacement/archive reason |
| EM-MD-008 | Export Options | P03,P08 | Report filters, format and authorization |

## Page acceptance
| Test ID | Page | Expected |
| --- | --- | --- |
| EM-PT-001 | P01 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-002 | P02 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-003 | P03 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-004 | P04 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-005 | P05 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-006 | P06 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-007 | P07 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| EM-PT-008 | P08 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |

Service-only operations have no second screen. Modal confirmation does not grant authority.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 complete page traceability
| Page | Name | Functions | Input/controls (section-specific) | Outputs/reports | Dialogs |
| --- | --- | --- | --- | --- | --- |
| P01 | Employee List | EMF-001 | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-010 | EM-OUT-001, EM-OUT-009, EM-OUT-010, EM-OUT-011, EM-OUT-012 |  |
| P02 | Employee Editor | EMF-003, EMF-004, EMF-005, EMF-006, EMF-007 | EM-IN-001, EM-IN-002, EM-IN-003, EM-IN-004, EM-IN-005, EM-IN-006, EM-IN-007, EM-IN-008, EM-IN-009, EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-013, EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-IN-027, EM-IN-028, EM-X-001, EM-X-002, EM-X-003, EM-X-010, EM-NX-001, EM-NX-002, EM-A-002, EM-A-007 | EM-OUT-002 | EM-MD-001, EM-MD-002, EM-MD-003, EM-MD-004, EM-MD-007 |
| P03 | Employee Profile | EMF-002, EMF-007, EMF-008, EMF-009, EMF-011, EMF-024, EMF-025, EMF-026 | EM-IN-003, EM-FLT-006, EM-FLT-007, EM-A-002, EM-A-003, EM-A-004, EM-A-006 | EM-OUT-003, EM-OUT-013, EM-OUT-014, EM-OUT-015, EM-RPT-004 | EM-MD-002, EM-MD-008 |
| P04 | Qualification & Experience | EMF-012, EMF-013, EMF-014, EMF-015 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-004, EM-X-005, EM-FLT-007, EM-FLT-010, EM-A-007 | EM-OUT-004 | EM-MD-003, EM-MD-004 |
| P05 | Employee Duties | EMF-016, EMF-017, EMF-018, EMF-019 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006, EM-X-010, EM-NX-003, EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-010, EM-A-005, EM-A-007 | EM-OUT-005, EM-OUT-015, EM-RPT-003 | EM-MD-005, EM-MD-006 |
| P06 | Employee Documents | EMF-020, EMF-021 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008, EM-X-010, EM-FLT-007, EM-FLT-010, EM-A-007 | EM-OUT-006 | EM-MD-007 |
| P07 | Employment & Service History | EMF-008, EMF-009, EMF-010, EMF-011, EMF-022, EMF-023 | EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-028, EM-X-003, EM-FLT-006, EM-FLT-007, EM-FLT-010, EM-A-003, EM-A-004, EM-A-007 | EM-OUT-007, EM-OUT-013, EM-RPT-005 |  |
| P08 | Employee Reports | EMF-024 | EM-X-009, EM-X-010, EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-009, EM-FLT-010 | EM-OUT-008, EM-RPT-001, EM-RPT-002, EM-RPT-003, EM-RPT-004, EM-RPT-005 | EM-MD-008 |

All service-only references stay service-only. New dialog AD-MD-013 (M10 only) is a contextual reversal review, not a new page.
| Dialog | Title | Page | Field IDs | Content | Security and lifecycle |
| --- | --- | --- | --- | --- | --- |
| EM-MD-001 | Duplicate Staff Review | P02 | EM-IN-001, EM-IN-002, EM-IN-006, EM-X-001, EM-X-002, EM-X-003, EM-NX-002 | Shared protected match review; evidence/decision/reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-002 | Photo Upload | P02,P03 | EM-IN-003 | Private file/preview/replacement | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-003 | Qualification Editor | P02,P04 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-X-004 | Repeating row fields and revision | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-004 | Experience Editor | P02,P04 | EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-005 | Employer/designation/dates and revision | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-005 | Duty Editor | P05 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006 | Title, description, dates, approved context | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-006 | End/Correct Duty | P05 | EM-IN-026, EM-X-003, EM-X-006, EM-NX-003 | Target, effective date, reason and impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-007 | Document Editor | P02,P06 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008 | Type/file/replacement/archive reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-008 | Export Options | P03,P08 | EM-X-009, EM-X-010 | Report filters, format and authorization | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
