# M10-09 — UI/UX Wireframe

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Original design protection
Full CSS cascade from original dashboard.html authoritative: navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, bg #F4F6FA, ink #10192D, muted #566174, border #E0E4EC. Segoe UI/Arial, clamp(12px,.91vw,15px); cards radius16, shell20, desktop sidebar clamp212–250px with original override 210px at1051–1350, original topbar clamp61–72px; mobile ≤720px 235px drawer, ≤360px narrow layout. Original logo/gradients/waves and DP-001–015/DP-TC-001–010 retained. Textual wireframes are not browser screenshots.

## Navigation
Applications P01/P05–P09; Session & Capacity P02/P03; New Application P04; Admission Reports P10. Application context persists across verification, decision and conversion; no applicant record treated as permanent student.

### AD-WF-001 — Admission Applications

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Admission Applications ]
[ Header/actions ]
[ Status summary ]
[ Session/source/context filters ]
[ Application table ]
[ Row actions ]
[ Pagination ]
[ Applicable actions / safe feedback ]
```

Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters.

Fields: No editable business input; protected context only.

Outputs: Admission list, Total applications, Pending applications, Approved not confirmed, Rejected applications, Confirmed admissions.

Actions: View Admission Overview; Search Admission Applications; Provide Admission Data & Events.

### AD-WF-002 — Admission Sessions

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Admission Sessions ]
[ Year context ]
[ Session list ]
[ Session editor ]
[ Lifecycle/impact ]
[ Actions ]
[ Applicable actions / safe feedback ]
```

Session timeline and lifecycle actions with year/date context.

Fields: Session academic year, Session title, Session start, Session end, Session state.

Outputs: Session list/editor.

Actions: Create Admission Session; Manage Admission Session.

### AD-WF-003 — Session Seat Capacity

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Session Seat Capacity ]
[ Session context ]
[ Academic combination ]
[ Session quota ]
[ Physical occupancy/reservations ]
[ Availability/impact ]
[ Actions ]
[ Applicable actions / safe feedback ]
```

Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero.

Fields: Capacity class-section, Session seat limit.

Outputs: Seat capacity view, Reservation-aware physical available, Session remaining, Effective available.

Actions: Configure Session Seat Limits; View Seat Availability; Validate Capacity Configuration.

### AD-WF-004 — Manual Application Editor

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Manual Application Editor ]
[ Session/reference ]
[ Personal information ]
[ Guardian/parents ]
[ Applied academic context ]
[ Documents ]
[ Validation/save ]
[ Applicable actions / safe feedback ]
```

Personal and guardian snapshot, conditional academic preferences, private upload, save application not student.

Fields: Admission session, Admission date, Bangla name, English name, DOB, Birth registration, Gender, Blood group, Religion, Photo, Father name, Father occupation, Mother name, Mother occupation, Guardian phone, Present address, Permanent address, Guardian name, Relationship, Emergency contact, Applied class, Applied medium, Applied shift, Applied section, Applied group, Optional subject, Previous school, Documents, Primary guardian, Emergency designation, Declaration acknowledgement, Document type.

Outputs: Application editor outcome.

Actions: Create Manual Application; Edit Unconverted Application; Generate Application Reference; Capture Student Personal Data; Capture Guardian Data; Select Applied Academic Context; Upload Application Documents.

### AD-WF-005 — Application Profile & Verification

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Application Profile & Verification ]
[ Application identity/status ]
[ Snapshot ]
[ Documents and verification ]
[ Completeness ]
[ Decision history/actions ]
[ Applicable actions / safe feedback ]
```

Application ID/status, review checklist and document verification state, no raw URLs.

Fields: Documents, Document type, Document verification result, Review/change reason.

Outputs: Application profile.

Actions: Upload Application Documents; View Application Profile; Verify Application Documents; Review Application Completeness; View Decision History.

### AD-WF-006 — Identity & Eligibility Review

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Identity & Eligibility Review ]
[ Application context ]
[ Candidate matches ]
[ Evidence/review ]
[ Eligibility ]
[ Authorized review outcome ]
[ Applicable actions / safe feedback ]
```

Protected comparison of proposed identity and authorized matches; reuse/correction/rejection only, no auto merge.

Fields: Existing student candidate, Duplicate review decision, Review/change reason.

Outputs: Identity/eligibility review.

Actions: Review Duplicate Identity; Resolve Existing Student Match; Review Admission Eligibility.

### AD-WF-007 — Admission Decision

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Admission Decision ]
[ Reviewed context ]
[ Current status and dependencies ]
[ Approval/rejection ]
[ Decision history ]
[ Feedback ]
[ Applicable actions / safe feedback ]
```

Approved vs enrolled labels distinct; reviewed revision and decision history.

Fields: Decision, Remarks, Review/change reason.

Outputs: Admission decision.

Actions: Approve Application; Reject Application; View Decision History.

### AD-WF-008 — Placement & Conversion

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Placement & Conversion ]
[ Approved application ]
[ Target context ]
[ Capacity/reservation ]
[ Roll/subjects ]
[ Conversion preview ]
[ Confirm/retry and actual result ]
[ Applicable actions / safe feedback ]
```

Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result.

Fields: Admission date, Applied section, Applied group, Optional subject, Roll, Review/change reason, Target class-section, Roll mode, Effective enrollment date, Reservation reference, Confirmation.

Outputs: Conversion preview/outcome, Reservation-aware physical available, Session remaining, Effective available.

Actions: Assign Target Class-section; Validate Seat and Reserve; Assign Academic Roll; Validate Optional Subjects; Review Conversion Preview; Confirm Admission Conversion; Retry Conversion.

### AD-WF-009 — Confirmed Admission

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Confirmed Admission ]
[ Confirmed application ]
[ Student/enrollment link ]
[ Account outcome ]
[ Confirmation preview ]
[ Authorized print/actions ]
[ Applicable actions / safe feedback ]
```

Actual student/enrollment ID, account outcome separate; print only after confirmed.

Fields: Confirmation.

Outputs: Confirmed admission, Confirmed admissions, New student KPI context, Account state.

Actions: View Confirmed Admission; Coordinate Account Provisioning; View Account Outcome; Print Admission Confirmation.

### AD-WF-010 — Admission Reports

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Admission Reports ]
[ Report type ]
[ Filters ]
[ Preview ]
[ Export/print ]
[ Feedback ]
[ Applicable actions / safe feedback ]
```

Report type and version/filter-bound preview; separate confirmed and new-student counts.

Fields: Report format.

Outputs: Reports.

Actions: Print Admission Confirmation; Generate Admission Reports.

## Dialog wireframes
| ID | Dialog | Parent | Body (header, context, fields, safe feedback, cancel/authorized apply) |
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

Desktop modal/wide form as needed; narrow mobile full-width scrollable. Focus containment/return, keyboard labels, text/icon errors, no color-only signal.

## Reusable components
Shared shell/sidebar/topbar, breadcrumb/header, profile/context header, summary cards, form section, repeating-row editor, dependent selects, filter bar, scoped table/pagination, action menu, status indicator, private upload/metadata, review/impact panel, modal confirmation, report preview, safe feedback states. Reuse M03–M06 components rather than duplicate.

## Common states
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

## UI acceptance tests (planned)
| Test ID | Page | Expected |
| --- | --- | --- |
| AD-UXT-001 | P01 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-002 | P02 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-003 | P03 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-004 | P04 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-005 | P05 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-006 | P06 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-007 | P07 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-008 | P08 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-009 | P09 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| AD-UXT-010 | P10 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 detailed conceptual wireframes — exact section content

### AD-WF-001 — Admission Applications

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P01-S01] Admission title/new manual/session/report actions
[AD-P01-S02] Total/pending/approved-unconfirmed/rejected/confirmed distinct
[AD-P01-S03] Session/year/source/class/medium/status/date filters
[AD-P01-S04] Application no/source/class/submitted date/current status; no sensitive contact
[AD-P01-S05] View/verify/review/decision/conversion by current state and authority
[AD-P01-S06] Filtered total and stable sort
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-001, ADF-002, ADF-036. Outputs: AD-OUT-001, AD-OUT-011, AD-OUT-012, AD-OUT-013, AD-OUT-014, AD-OUT-015. Dialogs: None.

### AD-WF-002 — Admission Sessions

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P02-S01] Academic year selected explicitly
[AD-P02-S02] Session title/year/start/end/state
[AD-P02-S03] Draft/open/close/finalize fields, date policy
[AD-P02-S04] Outstanding applications/holds/confirmed counts, lifecycle impact
[AD-P02-S05] Create/edit/open/close/finalize/cancel guarded
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-003, ADF-004. Outputs: AD-OUT-002. Dialogs: AD-MD-001.

### AD-WF-003 — Session Seat Capacity

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P03-S01] Session and year context
[AD-P03-S02] Valid M12 class-section/medium/optional dimensions
[AD-P03-S03] Session seat limit S and confirmed usage A
[AD-P03-S04] Physical capacity C, occupancy O, live holds R and R_s
[AD-P03-S05] Distinct KPI018, physical net, session free, effective free; N/A missing
[AD-P03-S06] Save quota/impact under shared lock
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-005, ADF-006, ADF-007. Outputs: AD-OUT-003, AD-OUT-016, AD-OUT-017, AD-OUT-018, AD-RPT-003. Dialogs: AD-MD-002.

### AD-WF-004 — Manual Application Editor

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P04-S01] Session, source MANUAL, application no after save
[AD-P04-S02] BN/EN names, DOB/registration/gender/blood/religion/photo/addresses/previous school
[AD-P04-S03] Father/mother/guardian rows, primary/contact/emergency
[AD-P04-S04] Applied class/medium/conditional shift/section/group/optional subject and admission date
[AD-P04-S05] Private document type/file/upload reference
[AD-P04-S06] Save draft/submit, field errors and duplicate warnings
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-008, ADF-009, ADF-010, ADF-011, ADF-012, ADF-013, ADF-014. Outputs: AD-OUT-004. Dialogs: AD-MD-003.

### AD-WF-005 — Application Profile & Verification

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P05-S01] Application no/source/status/revision
[AD-P05-S02] Authorized immutable reviewed snapshot
[AD-P05-S03] Document rows, file version, verification result/actor/date
[AD-P05-S04] Missing mandatory fields/reviews, current revision
[AD-P05-S05] Decision history and authorized review/edit handoff
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-014, ADF-015, ADF-016, ADF-017, ADF-023. Outputs: AD-OUT-005. Dialogs: AD-MD-003, AD-MD-004.

### AD-WF-006 — Identity & Eligibility Review

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P06-S01] Application no and reviewed revision
[AD-P06-S02] Authorized candidates, exact/possible match safe projection
[AD-P06-S03] Evidence/reason/reuse/correct/reject review
[AD-P06-S04] Current identity and admission eligibility; no second master
[AD-P06-S05] Record review against exact fingerprint
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-018, ADF-019, ADF-020. Outputs: AD-OUT-006. Dialogs: AD-MD-005.

### AD-WF-007 — Admission Decision

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P07-S01] Reviewed snapshot/revision/context
[AD-P07-S02] Current state, verification/identity/eligibility gates
[AD-P07-S03] Approve/reject/return/cancel based on state and M05
[AD-P07-S04] Append decision/actor/time/reason history
[AD-P07-S05] Actual decision vs confirmed state distinct
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-021, ADF-022, ADF-023. Outputs: AD-OUT-007. Dialogs: AD-MD-006.

### AD-WF-008 — Placement & Conversion

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P08-S01] Approved app/revision only
[AD-P08-S02] Target year/class-section/medium/optional context and effective dates
[AD-P08-S03] C/O/R/S/A/R_s; hold state/expiry; own hold exception
[AD-P08-S04] Manual/auto roll provisional, valid compulsory/optional subjects
[AD-P08-S05] Reviewed placement and final validation summary
[AD-P08-S06] Confirm/retry actual outcome; no partial result
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-024, ADF-025, ADF-026, ADF-027, ADF-028, ADF-029, ADF-030. Outputs: AD-OUT-008, AD-OUT-016, AD-OUT-017, AD-OUT-018. Dialogs: AD-MD-007, AD-MD-008, AD-MD-009, AD-MD-010.

### AD-WF-009 — Confirmed Admission

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P09-S01] Confirmed application and original snapshot
[AD-P09-S02] Student/enrollment IDs, actual class/roll/date, new vs reused
[AD-P09-S03] M05 actual account state separately
[AD-P09-S04] Original confirmation preview and template version
[AD-P09-S05] Authorized print/retry/reversal review link; historical original retained
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-031, ADF-032, ADF-033, ADF-034. Outputs: AD-OUT-009, AD-OUT-015, AD-OUT-019, AD-OUT-020, AD-RPT-004. Dialogs: AD-MD-011, AD-MD-012, AD-MD-013.

### AD-WF-010 — Admission Reports

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[AD-P10-S01] Register/class-wise admitted/available seats/confirmation report
[AD-P10-S02] Session/year/source/status/date/context filters
[AD-P10-S03] Authorized snapshot and explicit calculation/date
[AD-P10-S04] PDF/XLSX/print separate rights
[AD-P10-S05] Processing/empty/unavailable/conflict/actual result
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: ADF-034, ADF-035. Outputs: AD-OUT-010, AD-RPT-001, AD-RPT-002, AD-RPT-003, AD-RPT-004. Dialogs: AD-MD-012.

## R2 component register
| ID | Component | Reuse/ownership | Page |
| --- | --- | --- | --- |
| AD-UXC-001 | Original shell/sidebar/topbar | M03–M05 reuse | All pages |
| AD-UXC-002 | Context header and breadcrumb | Shared | All pages |
| AD-UXC-003 | Authorized action menu | Shared | Applicable record rows |
| AD-UXC-004 | Search/filter/pagination | Shared | Lists/reports |
| AD-UXC-005 | Field validation & repeat rows | Shared | Editor/forms |
| AD-UXC-006 | Private file preview | Shared | Private file contexts |
| AD-UXC-007 | Modal/impact review | Shared | All dialogs |
| AD-UXC-008 | Report preview/export | Shared | Report pages |
| AD-UXC-009 | Common states and feedback | Shared | All pages |
| AD-UXC-010 | Application status header | M10/M11 shared | P05–P09 |
| AD-UXC-011 | Application snapshot review | M10/M11 shared | P04–P07 |
| AD-UXC-012 | Capacity and hold panel | M10/M11 shared | P03/P08 |
| AD-UXC-013 | Conversion and account outcome | M10/M11 shared | P08/P09 |

## R2 dialog layouts
| Dialog | Title | Parent | Control IDs | Body | Focus and state |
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

These are specification-level text layouts, not pixel-perfect screenshots. No CSS/source edited, no browser or accessibility execution. Original M05-09 effective CSS authoritative.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
