# M07-02 — Page Inventory

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Navigation
Teacher List → P01/P03/P04/P05/P08/P09/P10; Add Teacher → P02; Assignments → P06/P07; Teacher Reports → P11. Profile views: Overview, Qualification/Experience, Expertise, Assignments, Availability, Academic Activity, Documents, History, Account (M05).

## Logical pages and proposed route/template ownership
Template root `frontend/admin_dashboard/pages/teacher/` is a candidate; reconcile against architecture at implementation; no files created in repo. UUID converters and static route precedence required.

| Page | Name | Route | Template | Navigation | Sections |
| --- | --- | --- | --- | --- | --- |
| P01 | Teacher List | /admin/teachers/ | teacher_list.html | Teacher List | Header/actions; Summary metrics; Search/filters; Teacher table; Row actions; Pagination |
| P02 | Teacher Editor | /admin/teachers/new/; /admin/teachers/<id>/edit/ | teacher_editor.html | Add Teacher | Identity header; Personal data; Employment and identifiers; Initial qualifications/experience; Expertise; Document/photo references; Validation/actions |
| P03 | Teacher Profile | /admin/teachers/<id>/ | teacher_profile.html | Teacher List | Identity header; Profile navigation; Personal overview; Employment/academic summary; Account and actions |
| P04 | Qualifications & Experience | /admin/teachers/<id>/qualifications/ | teacher_qualifications.html | Teacher List | Teacher context; Qualification rows; Experience rows; Validation/actions |
| P05 | Subject Expertise | /admin/teachers/<id>/expertise/ | teacher_expertise.html | Teacher List | Teacher/year context; Expertise list; Assignment distinction; Actions |
| P06 | Academic Assignments | /admin/teachers/<id>/assignments/ | teacher_assignments.html | Assignments | Teacher/year context; Subject assignments; Class teacher assignments; Effective history; Dependency review/actions |
| P07 | Availability & Workload | /admin/teachers/<id>/availability/ | teacher_availability.html | Assignments | Teacher/year context; Weekly availability; Daily/weekly limits; Effective workload; Substitute screening; Dependency/actions |
| P08 | Routine & Contributions | /admin/teachers/<id>/academic-activity/ | teacher_activity.html | Teacher List | Teacher/year context; Published personal routine; Examination duties; Question contribution; Substitute link and source state |
| P09 | Documents | /admin/teachers/<id>/documents/ | teacher_documents.html | Teacher List | Teacher context; Private document list; Selected metadata; Authorized actions |
| P10 | Employment & Service History | /admin/teachers/<id>/history/ | teacher_history.html | Teacher List | Teacher/as-of context; Effective HR information; Employment timeline; Academic history; HR workflow links/actions |
| P11 | Teacher Reports | /admin/teachers/reports/ | teacher_reports.html | Teacher Reports | Report type; Applicable filters; Authorized preview; Export/print; Feedback |

## Function to page mapping
| Function | Page / service | Responsibility |
| --- | --- | --- |
| TCF-001 | P01 | Search authorized teacher IDs/names; designation, employment, expertise and actual assignment filters distinct. |
| TCF-002 | P03 | Resolve common staff and teacher extension with permitted metadata. |
| TCF-003 | P02 | Create common staff and teacher extension or link verified eligible staff; coordinate initial appointment with M09. |
| TCF-004 | P02 | Edit permitted personal/teacher fields; employment changes via M09. |
| TCF-005 | P02 | Resolve immutable common staff code, atomic school-wide allocation. |
| TCF-006 | P02 | Review possible staff/NID match across M07/M08, no auto merge. |
| TCF-007 | P02,P03 | Private photo attach/replace; public publication controlled by M02. |
| TCF-008 | P03,P10 | Resolve joining date and HR history as of reference date; no guessed breaks. |
| TCF-009 | P04 | Add validated repeating qualification row. |
| TCF-010 | P04 | View/edit/archive with audit; no destructive referenced history. |
| TCF-011 | P04 | Record previous employer, designation and dates. |
| TCF-012 | P04 | Validate date ordering and update with audit. |
| TCF-013 | P03,P10 | Read M09 effective designation/type/appointment. |
| TCF-014 | P10 | Navigate authorized M09 workflow; never duplicate HR decision. |
| TCF-015 | P02,P03 | Conditional protected teacher identifiers. |
| TCF-016 | P05 | Link applicable subject master to teacher. |
| TCF-017 | P05 | Review removal impact; do not revoke unrelated grant automatically. |
| TCF-018 | P05,P01 | Show expertise separately from actual assignments. |
| TCF-019 | P06 | Link teacher and valid class-section/class-subject with effective dates. |
| TCF-020 | P06 | Check eligibility, year, medium/group, interval and duplicates. |
| TCF-021 | P03,P06 | Resolve effective teaching assignments at explicit date/year. |
| TCF-022 | P06 | Close prior interval; preserve routine/exam history. |
| TCF-023 | P06 | Create authorized class-section responsibility, separate subject grant. |
| TCF-024 | P06 | Review replacement and effective history. |
| TCF-025 | P07 | Record year, weekday, start/end and availability type. |
| TCF-026 | P07 | Change future constraints with impact review. |
| TCF-027 | P07 | Reject invalid overlapping or contradictory intervals. |
| TCF-028 | P07 | Optional positive daily/weekly period limits; explicit missing policy. |
| TCF-029 | P07,P08 | Derive scheduled periods from effective published routine, not attendance. |
| TCF-030 | P07,P08 | Screen expertise, assignment eligibility, leave, availability, conflicts and limits; no automatic assignment. |
| TCF-031 | P08 | Read M14/M15 authorized published effective routine. |
| TCF-032 | P08 | Read M20 authorized examination duties. |
| TCF-033 | P08 | Read M17 contribution counts/review context without exposing question content. |
| TCF-034 | P09 | Attach validated private staff document. |
| TCF-035 | P09 | Authorized metadata, download, replacement/archive. |
| TCF-036 | P10 | Resolve M09 service events and M07 assignment history separately. |
| TCF-037 | P10 | M09 status workflow and M05 eligibility review; no blanket disable. |
| TCF-038 | P11,P03 | Authorized directory, qualification, history, subject-wise reports. |
| TCF-039 | P03 | M05 verified staff link/provisioning; actual account outcome separate. |
| TCF-040 | P03,svc | Authoritative staff/teacher projections and shared audit/outbox. |

## Dialog inventory
| ID | Dialog | Parent | Content |
| --- | --- | --- | --- |
| TC-MD-001 | Duplicate Staff Review | P02 | Candidate match, protected evidence, decision and reason; no auto merge |
| TC-MD-002 | Photo Upload/Replace | P02,P03 | File, validated preview, replace reference |
| TC-MD-003 | Qualification Editor | P02,P04 | Degree, institution, subject, year, result, row reference |
| TC-MD-004 | Experience Editor | P02,P04 | Employer, designation, dates, row reference |
| TC-MD-005 | Expertise Edit | P05 | Subject selection, dependency impact |
| TC-MD-006 | Teaching Assignment | P06 | Year, class-section, class-subject, start/end, reason |
| TC-MD-007 | Class Teacher Assignment | P06 | Class-section, effective period, replacement impact |
| TC-MD-008 | Availability Editor | P07 | Day/time/type, year, conflict results |
| TC-MD-009 | Workload Limits | P07 | Optional daily/weekly limits, effective context, impact |
| TC-MD-010 | Substitute Screening | P07,P08 | Target slot, subject, eligible candidate criteria, M14 handoff only |
| TC-MD-011 | Document Editor | P02,P09 | Type, validated file, replacement/archive reason |
| TC-MD-012 | Report Export | P03,P11 | Report context, format, current authorization |

## Page acceptance
| Test ID | Page | Expected |
| --- | --- | --- |
| TC-PT-001 | P01 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-002 | P02 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-003 | P03 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-004 | P04 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-005 | P05 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-006 | P06 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-007 | P07 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-008 | P08 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-009 | P09 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-010 | P10 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| TC-PT-011 | P11 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |

Service-only operations have no second screen. Modal confirmation does not grant authority.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 complete page traceability
| Page | Name | Functions | Input/controls (section-specific) | Outputs/reports | Dialogs |
| --- | --- | --- | --- | --- | --- |
| P01 | Teacher List | TCF-001, TCF-018 | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-013 | TC-OUT-001, TC-OUT-012, TC-OUT-013, TC-OUT-014, TC-OUT-015 |  |
| P02 | Teacher Editor | TCF-003, TCF-004, TCF-005, TCF-006, TCF-007, TCF-015 | TC-IN-001, TC-IN-002, TC-IN-003, TC-IN-004, TC-IN-005, TC-IN-006, TC-IN-007, TC-IN-008, TC-IN-009, TC-IN-010, TC-IN-011, TC-IN-012, TC-IN-013, TC-IN-014, TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-IN-024, TC-IN-035, TC-IN-036, TC-X-001, TC-X-002, TC-X-003, TC-X-013, TC-NX-003, TC-NX-004, TC-A-002, TC-A-008 | TC-OUT-002 | TC-MD-001, TC-MD-002, TC-MD-003, TC-MD-004, TC-MD-011 |
| P03 | Teacher Profile | TCF-002, TCF-007, TCF-008, TCF-013, TCF-015, TCF-021, TCF-038, TCF-039, TCF-040 | TC-IN-005, TC-FLT-010, TC-FLT-011, TC-A-002, TC-A-003, TC-A-005 | TC-OUT-003, TC-OUT-016, TC-OUT-017, TC-OUT-021 | TC-MD-002, TC-MD-012 |
| P04 | Qualifications & Experience | TCF-009, TCF-010, TCF-011, TCF-012 | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-006, TC-X-007, TC-FLT-011, TC-FLT-013, TC-A-008 | TC-OUT-004 | TC-MD-003, TC-MD-004 |
| P05 | Subject Expertise | TCF-016, TCF-017, TCF-018 | TC-IN-024, TC-FLT-008, TC-FLT-011, TC-A-008 | TC-OUT-005 | TC-MD-005 |
| P06 | Academic Assignments | TCF-019, TCF-020, TCF-021, TCF-022, TCF-023, TCF-024 | TC-IN-025, TC-IN-026, TC-IN-027, TC-IN-028, TC-X-003, TC-X-004, TC-X-005, TC-X-013, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-013, TC-A-004, TC-A-008 | TC-OUT-006, TC-OUT-016 | TC-MD-006, TC-MD-007 |
| P07 | Availability & Workload | TCF-025, TCF-026, TCF-027, TCF-028, TCF-029, TCF-030 | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-IN-033, TC-IN-034, TC-X-003, TC-X-008, TC-X-011, TC-X-013, TC-NX-001, TC-NX-002, TC-FLT-005, TC-FLT-010, TC-FLT-011, TC-A-006, TC-A-007, TC-A-008 | TC-OUT-007, TC-OUT-018, TC-OUT-019 | TC-MD-008, TC-MD-009, TC-MD-010 |
| P08 | Routine & Contributions | TCF-029, TCF-030, TCF-031, TCF-032, TCF-033 | TC-X-011, TC-FLT-005, TC-FLT-011, TC-A-004, TC-A-006, TC-A-007 | TC-OUT-008, TC-OUT-018, TC-OUT-019, TC-OUT-020 | TC-MD-010 |
| P09 | Documents | TCF-034, TCF-035 | TC-IN-035, TC-X-003, TC-X-009, TC-X-010, TC-X-013, TC-FLT-011, TC-FLT-013, TC-A-008 | TC-OUT-009 | TC-MD-011 |
| P10 | Employment & Service History | TCF-008, TCF-013, TCF-014, TCF-036, TCF-037 | TC-IN-009, TC-IN-010, TC-IN-036, TC-X-003, TC-FLT-010, TC-FLT-011, TC-FLT-013, TC-A-003, TC-A-008 | TC-OUT-010, TC-OUT-017, TC-RPT-003 |  |
| P11 | Teacher Reports | TCF-038 | TC-X-012, TC-X-013, TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-012, TC-FLT-013 | TC-OUT-011, TC-RPT-001, TC-RPT-002, TC-RPT-003, TC-RPT-004 | TC-MD-012 |

All service-only references stay service-only. New dialog AD-MD-013 (M10 only) is a contextual reversal review, not a new page.
| Dialog | Title | Page | Field IDs | Content | Security and lifecycle |
| --- | --- | --- | --- | --- | --- |
| TC-MD-001 | Duplicate Staff Review | P02 | TC-IN-001, TC-IN-002, TC-IN-012, TC-X-001, TC-X-002, TC-X-003, TC-NX-004 | Candidate match, protected evidence, decision and reason; no auto merge | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-002 | Photo Upload/Replace | P02,P03 | TC-IN-005 | File, validated preview, replace reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-003 | Qualification Editor | P02,P04 | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-X-006 | Degree, institution, subject, year, result, row reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-004 | Experience Editor | P02,P04 | TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-007 | Employer, designation, dates, row reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-005 | Expertise Edit | P05 | TC-IN-024, TC-X-003 | Subject selection, dependency impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-006 | Teaching Assignment | P06 | TC-IN-025, TC-IN-026, TC-IN-027, TC-X-003, TC-X-004, TC-X-005 | Year, class-section, class-subject, start/end, reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-007 | Class Teacher Assignment | P06 | TC-IN-028, TC-X-003, TC-X-004, TC-X-005 | Class-section, effective period, replacement impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-008 | Availability Editor | P07 | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-X-003, TC-X-008, TC-NX-001 | Day/time/type, year, conflict results | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-009 | Workload Limits | P07 | TC-IN-033, TC-IN-034, TC-X-003, TC-X-008, TC-NX-002 | Optional daily/weekly limits, effective context, impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-010 | Substitute Screening | P07,P08 | TC-X-011 | Target slot, subject, eligible candidate criteria, M14 handoff only | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-011 | Document Editor | P02,P09 | TC-IN-035, TC-X-003, TC-X-009, TC-X-010 | Type, validated file, replacement/archive reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-012 | Report Export | P03,P11 | TC-X-012, TC-X-013, TC-FLT-012 | Report context, format, current authorization | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
