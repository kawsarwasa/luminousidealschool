# M10-02 — Page Inventory

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Navigation
Applications P01/P05–P09; Session & Capacity P02/P03; New Application P04; Admission Reports P10. Application context persists across verification, decision and conversion; no applicant record treated as permanent student.

## Logical pages and proposed route/template ownership
Template root `frontend/admin_dashboard/pages/manual/` is a candidate; reconcile against architecture at implementation; no files created in repo. UUID converters and static route precedence required.

| Page | Name | Route | Template | Navigation | Sections |
| --- | --- | --- | --- | --- | --- |
| P01 | Admission Applications | /admin/admissions/ | admission_list.html | Applications | Header/actions; Status summary; Session/source/context filters; Application table; Row actions; Pagination |
| P02 | Admission Sessions | /admin/admissions/sessions/ | admission_sessions.html | Session & Capacity | Year context; Session list; Session editor; Lifecycle/impact; Actions |
| P03 | Session Seat Capacity | /admin/admissions/sessions/<id>/capacity/ | admission_capacity.html | Session & Capacity | Session context; Academic combination; Session quota; Physical occupancy/reservations; Availability/impact; Actions |
| P04 | Manual Application Editor | /admin/admissions/new/; /admin/admissions/<id>/edit/ | admission_editor.html | New Application | Session/reference; Personal information; Guardian/parents; Applied academic context; Documents; Validation/save |
| P05 | Application Profile & Verification | /admin/admissions/<id>/ | admission_profile.html | Applications | Application identity/status; Snapshot; Documents and verification; Completeness; Decision history/actions |
| P06 | Identity & Eligibility Review | /admin/admissions/<id>/review/ | admission_review.html | Applications | Application context; Candidate matches; Evidence/review; Eligibility; Authorized review outcome |
| P07 | Admission Decision | /admin/admissions/<id>/decision/ | admission_decision.html | Applications | Reviewed context; Current status and dependencies; Approval/rejection; Decision history; Feedback |
| P08 | Placement & Conversion | /admin/admissions/<id>/conversion/ | admission_conversion.html | Applications | Approved application; Target context; Capacity/reservation; Roll/subjects; Conversion preview; Confirm/retry and actual result |
| P09 | Confirmed Admission | /admin/admissions/<id>/confirmation/ | admission_confirmation.html | Applications | Confirmed application; Student/enrollment link; Account outcome; Confirmation preview; Authorized print/actions |
| P10 | Admission Reports | /admin/admissions/reports/ | admission_reports.html | Admission Reports | Report type; Filters; Preview; Export/print; Feedback |

## Function to page mapping
| Function | Page / service | Responsibility |
| --- | --- | --- |
| ADF-001 | P01 | Authorized application metrics by session/source; approved distinct from confirmed. |
| ADF-002 | P01 | Authorized ID/name, session/class/medium/status/source filters. |
| ADF-003 | P02 | Year/title/start/end/draft; no automatic opening. |
| ADF-004 | P02 | Authorized open/close/change lifecycle, dependencies and historical retention. |
| ADF-005 | P03 | Session/class-section seat limit, separate M12 physical capacity. |
| ADF-006 | P03 | Session quota and shared physical capacity, reservation-aware, source unavailable distinct. |
| ADF-007 | P03 | Year/context/seat limit and concurrent reservation/occupancy impact. |
| ADF-008 | P04 | Authorized office form; shared M10/M11 application schema with MANUAL source. |
| ADF-009 | P04 | Revision-guarded permitted edits; invalidate outdated review/approval. |
| ADF-010 | P04 | Unique school-wide immutable application number; no COUNT+1. |
| ADF-011 | P04 | Reuse approved M06 fields in application snapshot, not permanent student yet. |
| ADF-012 | P04 | Primary contact, relationship, parent info and emergency context. |
| ADF-013 | P04 | Session/class/medium and applicable shift/group/section/subject preferences. |
| ADF-014 | P04,P05 | Private validated application-specific files. |
| ADF-015 | P05 | Authorized snapshot, document and review status. |
| ADF-016 | P05 | Record document verification and evidence with actor; no automatic admission. |
| ADF-017 | P05 | Required fields and context checked; errors before approval. |
| ADF-018 | P06 | Existing M06 student and other application matches; evidence-bound review. |
| ADF-019 | P06 | Verified reuse/correction/rejection; never auto merge or duplicate permanent identity. |
| ADF-020 | P06 | Current school/session policy and academic context; exact selection rules pending. |
| ADF-021 | P07 | Authorized decision, current review/revision; not confirmed enrollment. |
| ADF-022 | P07 | Authorized decision/reason; preserve snapshot/history. |
| ADF-023 | P05,P07 | Append-only decision, actor/time/remarks and status context. |
| ADF-024 | P08 | Valid year/medium/class/optional dimensions and selected preference vs approved placement. |
| ADF-025 | P08 | Coordinated physical/session quota checks; reservation lifecycle proposal pending. |
| ADF-026 | P08 | Provisional manual/auto roll; M06 historical ownership final commit. |
| ADF-027 | P08 | M12 valid combinations and M06 assignment rules. |
| ADF-028 | P08 | Show proposed student identity reuse/new, placement, roll, subjects and current dependencies. |
| ADF-029 | P08 | Approved application -> canonical M06 identity/enrollment and admission confirmation atomic. |
| ADF-030 | P08 | Same canonical application returns existing authorized result; changed request conflict. |
| ADF-031 | P09 | Actual persisted student/enrollment link, confirmation state and history. |
| ADF-032 | P09 | M05 authorized request after committed conversion; same account on retry. |
| ADF-033 | P09 | Actual link/activation/provisioning result; failure separate from confirmed admission. |
| ADF-034 | P09,P10 | Authorized confirmed admission document; template/snapshot and print authority. |
| ADF-035 | P10 | Register, class-wise admitted, availability, confirmed admission; filters and export. |
| ADF-036 | P01,svc | Shared M10/M11 application and conversion data, canonical outcome event, audit/outbox. |

## Dialog inventory
| ID | Dialog | Parent | Content |
| --- | --- | --- | --- |
| AD-MD-001 | Session Editor | P02 | Year,title,dates,status request, impact |
| AD-MD-002 | Session Capacity Editor | P03 | Class-section, seat limit, physical capacity, reservations |
| AD-MD-003 | Photo/Document Upload | P04,P05 | Private validated file/type/reference |
| AD-MD-004 | Document Verification | P05 | Document, result, reason, actor/time |
| AD-MD-005 | Duplicate Review | P06 | Candidate student/application, evidence, decision, reason |
| AD-MD-006 | Approval/Rejection | P07 | Reviewed revision, decision, remarks, dependency impact |
| AD-MD-007 | Target Placement | P08 | Valid year/class-section and academic dimensions |
| AD-MD-008 | Seat Reservation Review | P08 | B-11: enforce current quota, physical capacity, revision, ownership and expiry under B-16 locks |
| AD-MD-009 | Roll/Subject Assignment | P08 | Manual/auto, proposed roll, optional subjects, M06/M12 checks |
| AD-MD-010 | Confirm Conversion | P08 | Canonical application, reviewed input fingerprint, current checks, confirmation |
| AD-MD-011 | Account Provisioning | P09 | Verified student link, authorized M05 handoff, actual retry status |
| AD-MD-012 | Report Export/Print | P09,P10 | Authorized report/confirmation and filter/snapshot/format |

## Page acceptance
| Test ID | Page | Expected |
| --- | --- | --- |
| AD-PT-001 | P01 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-002 | P02 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-003 | P03 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-004 | P04 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-005 | P05 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-006 | P06 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-007 | P07 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-008 | P08 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-009 | P09 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |
| AD-PT-010 | P10 | Only current authorized actions; all named sections and associated IDs reachable; context preserved; safe empty/unavailable/error states |

Service-only operations have no second screen. Modal confirmation does not grant authority.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 complete page traceability
| Page | Name | Functions | Input/controls (section-specific) | Outputs/reports | Dialogs |
| --- | --- | --- | --- | --- | --- |
| P01 | Admission Applications | ADF-001, ADF-002, ADF-036 | AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-008, AD-FLT-009, AD-FLT-012 | AD-OUT-001, AD-OUT-011, AD-OUT-012, AD-OUT-013, AD-OUT-014, AD-OUT-015 |  |
| P02 | Admission Sessions | ADF-003, ADF-004 | AD-X-001, AD-X-002, AD-X-003, AD-X-004, AD-X-005, AD-FLT-003, AD-FLT-012 | AD-OUT-002 | AD-MD-001 |
| P03 | Session Seat Capacity | ADF-005, ADF-006, ADF-007 | AD-X-006, AD-X-007, AD-FLT-002, AD-FLT-006, AD-FLT-007, AD-FLT-012, AD-A-006, AD-A-007, AD-A-008, AD-A-009 | AD-OUT-003, AD-OUT-016, AD-OUT-017, AD-OUT-018, AD-RPT-003 | AD-MD-002 |
| P04 | Manual Application Editor | ADF-008, ADF-009, ADF-010, ADF-011, ADF-012, ADF-013, ADF-014 | AD-IN-001, AD-IN-002, AD-IN-003, AD-IN-004, AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011, AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016, AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021, AD-IN-022, AD-IN-023, AD-IN-024, AD-IN-025, AD-IN-026, AD-IN-028, AD-IN-029, AD-X-008, AD-X-009, AD-X-010, AD-X-011, AD-NX-001, AD-A-002, AD-A-003, AD-A-006 | AD-OUT-004 | AD-MD-003 |
| P05 | Application Profile & Verification | ADF-014, ADF-015, ADF-016, ADF-017, ADF-023 | AD-IN-029, AD-X-011, AD-X-012, AD-X-015, AD-NX-001, AD-NX-002, AD-FLT-010, AD-A-002, AD-A-004, AD-A-005, AD-A-013 | AD-OUT-005 | AD-MD-003, AD-MD-004 |
| P06 | Identity & Eligibility Review | ADF-018, ADF-019, ADF-020 | AD-X-013, AD-X-014, AD-X-015, AD-NX-001, AD-NX-002, AD-FLT-010, AD-A-005 | AD-OUT-006 | AD-MD-005 |
| P07 | Admission Decision | ADF-021, ADF-022, ADF-023 | AD-IN-030, AD-IN-031, AD-X-015, AD-NX-001, AD-NX-006, AD-FLT-010, AD-A-005, AD-A-013 | AD-OUT-007 | AD-MD-006 |
| P08 | Placement & Conversion | ADF-024, ADF-025, ADF-026, ADF-027, ADF-028, ADF-029, ADF-030 | AD-IN-002, AD-IN-024, AD-IN-025, AD-IN-026, AD-IN-027, AD-X-015, AD-X-016, AD-X-017, AD-X-018, AD-X-019, AD-X-020, AD-NX-001, AD-NX-003, AD-NX-004, AD-FLT-007, AD-FLT-010, AD-A-005, AD-A-006, AD-A-007, AD-A-008, AD-A-009, AD-A-010 | AD-OUT-008, AD-OUT-016, AD-OUT-017, AD-OUT-018 | AD-MD-007, AD-MD-008, AD-MD-009, AD-MD-010 |
| P09 | Confirmed Admission | ADF-031, ADF-032, ADF-033, ADF-034 | AD-X-020, AD-NX-005, AD-NX-006, AD-FLT-010, AD-A-011, AD-A-012 | AD-OUT-009, AD-OUT-015, AD-OUT-019, AD-OUT-020, AD-RPT-004 | AD-MD-011, AD-MD-012, AD-MD-013 |
| P10 | Admission Reports | ADF-034, ADF-035 | AD-X-021, AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-007, AD-FLT-008, AD-FLT-009, AD-FLT-011, AD-FLT-012 | AD-OUT-010, AD-RPT-001, AD-RPT-002, AD-RPT-003, AD-RPT-004 | AD-MD-012 |

All service-only references stay service-only. New dialog AD-MD-013 (M10 only) is a contextual reversal review, not a new page.
| Dialog | Title | Page | Field IDs | Content | Security and lifecycle |
| --- | --- | --- | --- | --- | --- |
| AD-MD-001 | Session Editor | P02 | AD-X-001, AD-X-002, AD-X-003, AD-X-004, AD-X-005 | Year,title,dates,status request, impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-002 | Session Capacity Editor | P03 | AD-X-006, AD-X-007 | Class-section, seat limit, physical capacity, reservations | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-003 | Photo/Document Upload | P04,P05 | AD-IN-010, AD-IN-029, AD-X-011 | Private validated file/type/reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-004 | Document Verification | P05 | AD-X-011, AD-X-012, AD-X-015, AD-NX-002 | Document, result, reason, actor/time | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-005 | Duplicate Review | P06 | AD-X-013, AD-X-014, AD-X-015, AD-NX-002 | Candidate student/application, evidence, decision, reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-006 | Approval/Rejection | P07 | AD-IN-030, AD-IN-031, AD-X-015, AD-NX-001, AD-NX-006 | Reviewed revision, decision, remarks, dependency impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-007 | Target Placement | P08 | AD-IN-002, AD-IN-024, AD-IN-025, AD-IN-026, AD-X-016, AD-X-018, AD-NX-003 | Valid year/class-section and academic dimensions | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-008 | Seat Reservation Review | P08 | AD-X-019, AD-NX-004, AD-NX-003 | B-11: enforce current quota, physical capacity, revision, ownership and expiry under B-16 locks | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-009 | Roll/Subject Assignment | P08 | AD-IN-026, AD-IN-027, AD-X-017, AD-NX-003 | Manual/auto, proposed roll, optional subjects, M06/M12 checks | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-010 | Confirm Conversion | P08 | AD-X-016, AD-X-017, AD-X-018, AD-X-019, AD-X-020, AD-IN-002, AD-IN-026, AD-IN-027, AD-NX-001, AD-NX-003 | Canonical application, reviewed input fingerprint, current checks, confirmation | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-011 | Account Provisioning | P09 | AD-X-020 | Verified student link, authorized M05 handoff, actual retry status | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-012 | Report Export/Print | P09,P10 | AD-X-020, AD-X-021 | Authorized report/confirmation and filter/snapshot/format | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| AD-MD-013 | Confirmed Admission Reversal Review | P09 | AD-NX-005, AD-NX-006, AD-X-020 | Original confirmation ref, M06 dependency review, evidence/reason, approval/apply outcome; never reconvert same app | Separate current review/approve/apply, locked source and revision, no deletion; return to P09 original snapshot |

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.
