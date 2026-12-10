# M07-09 — UI/UX Wireframe

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Original design protection
Full CSS cascade from original dashboard.html authoritative: navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, bg #F4F6FA, ink #10192D, muted #566174, border #E0E4EC. Segoe UI/Arial, clamp(12px,.91vw,15px); cards radius16, shell20, desktop sidebar clamp212–250px with original override 210px at1051–1350, original topbar clamp61–72px; mobile ≤720px 235px drawer, ≤360px narrow layout. Original logo/gradients/waves and DP-001–015/DP-TC-001–010 retained. Textual wireframes are not browser screenshots.

## Navigation
Teacher List → P01/P03/P04/P05/P08/P09/P10; Add Teacher → P02; Assignments → P06/P07; Teacher Reports → P11. Profile views: Overview, Qualification/Experience, Expertise, Assignments, Availability, Academic Activity, Documents, History, Account (M05).

### TC-WF-001 — Teacher List

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Teacher List ]
[ Header/actions ]
[ Summary metrics ]
[ Search/filters ]
[ Teacher table ]
[ Row actions ]
[ Pagination ]
[ Applicable actions / safe feedback ]
```

Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter.

Fields: No editable business input; protected context only.

Outputs: Teacher list, Total teachers, Active teachers, Non-active teachers, Teachers on leave.

Actions: View & Search Teachers; View Teacher Expertise.

### TC-WF-002 — Teacher Editor

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Teacher Editor ]
[ Identity header ]
[ Personal data ]
[ Employment and identifiers ]
[ Initial qualifications/experience ]
[ Expertise ]
[ Document/photo references ]
[ Validation/actions ]
[ Applicable actions / safe feedback ]
```

Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass.

Fields: Bangla name, English name, DOB, Gender, Photo, Phone, Email, Address, Designation, Employment type, Joining date, NID, MPO index, NTRCA registration, Qualification degree, Qualification institution, Subject expertise, Documents, Staff status, Existing staff reference, Duplicate review decision, Review/change reason, Confirm action.

Outputs: Teacher editor outcome.

Actions: Register Teacher; Edit Teacher Profile; Generate Unique Teacher ID; Review Duplicate Staff Identity; Manage Teacher Photo; Manage MPO & NTRCA Information.

### TC-WF-003 — Teacher Profile

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Teacher Profile ]
[ Identity header ]
[ Profile navigation ]
[ Personal overview ]
[ Employment/academic summary ]
[ Account and actions ]
[ Applicable actions / safe feedback ]
```

Identity header, separate actual assignment/expertise chips, HR and M05 link state.

Fields: Photo.

Outputs: Teacher profile, Assigned classes/subjects, Service duration, Account status.

Actions: View Teacher Profile; Manage Teacher Photo; Calculate Service Duration; View Employment Information; Manage MPO & NTRCA Information; View Assigned Classes & Subjects; Print & Export Teacher Information; Integrate Teacher User Account; Provide Teacher Data & Change Events.

### TC-WF-004 — Qualifications & Experience

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Qualifications & Experience ]
[ Teacher context ]
[ Qualification rows ]
[ Experience rows ]
[ Validation/actions ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Qualification degree, Qualification institution, Qualification subject, Passing year, Qualification result, Experience employer, Experience designation, Experience start, Experience end, Qualification reference, Experience reference.

Outputs: Qualifications/experience.

Actions: Add Educational Qualification; Manage Educational Qualifications; Add Previous Experience; Manage Experience Records.

### TC-WF-005 — Subject Expertise

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Subject Expertise ]
[ Teacher/year context ]
[ Expertise list ]
[ Assignment distinction ]
[ Actions ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Subject expertise.

Outputs: Expertise list.

Actions: Assign Subject Expertise; Update Subject Expertise; View Teacher Expertise.

### TC-WF-006 — Academic Assignments

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Academic Assignments ]
[ Teacher/year context ]
[ Subject assignments ]
[ Class teacher assignments ]
[ Effective history ]
[ Dependency review/actions ]
[ Applicable actions / safe feedback ]
```

Two tables: subject assignments and class teacher; effective from/to; before/after impact.

Fields: Assigned class-section, Assigned subject, Assignment academic year, Class teacher assignment, Review/change reason, Effective from, Effective to, Confirm action.

Outputs: Assignment roster, Assigned classes/subjects.

Actions: Assign Teacher to Class & Subject; Validate Teaching Assignment; View Assigned Classes & Subjects; Change or End Teaching Assignment; Assign Class Teacher; Manage Class Teacher Assignment.

### TC-WF-007 — Availability & Workload

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Availability & Workload ]
[ Teacher/year context ]
[ Weekly availability ]
[ Daily/weekly limits ]
[ Effective workload ]
[ Substitute screening ]
[ Dependency/actions ]
[ Applicable actions / safe feedback ]
```

Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons.

Fields: Availability day, Availability start, Availability end, Availability type, Maximum daily periods, Maximum weekly periods, Review/change reason, Availability year, Target routine slot, Confirm action.

Outputs: Availability/workload, Daily/weekly scheduled periods, Substitute candidates.

Actions: Configure Teacher Availability; Manage Availability Schedule; Validate Availability Conflicts; Configure Teacher Workload Limits; View Teacher Workload; Suggest Substitute Teachers.

### TC-WF-008 — Routine & Contributions

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Routine & Contributions ]
[ Teacher/year context ]
[ Published personal routine ]
[ Examination duties ]
[ Question contribution ]
[ Substitute link and source state ]
[ Applicable actions / safe feedback ]
```

Published routine table, exam duty table and M17 count; source unavailable independent.

Fields: Target routine slot.

Outputs: Academic activity, Daily/weekly scheduled periods, Substitute candidates, Question contribution count.

Actions: View Teacher Workload; Suggest Substitute Teachers; View Personal Class Routine; View Examination Duties; View Question Contributions.

### TC-WF-009 — Documents

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Documents ]
[ Teacher context ]
[ Private document list ]
[ Selected metadata ]
[ Authorized actions ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Documents, Review/change reason, Document type, Document reference, Confirm action.

Outputs: Document list.

Actions: Upload Teacher Documents; Manage Teacher Documents.

### TC-WF-010 — Employment & Service History

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employment & Service History ]
[ Teacher/as-of context ]
[ Effective HR information ]
[ Employment timeline ]
[ Academic history ]
[ HR workflow links/actions ]
[ Applicable actions / safe feedback ]
```

Separate HR timeline and academic history; no inline employment rewrite.

Fields: Designation, Employment type, Staff status, Review/change reason.

Outputs: Service history, Service duration.

Actions: Calculate Service Duration; View Employment Information; Coordinate Employment Changes; View Teacher Service History; Manage Teacher Status Context.

### TC-WF-011 — Teacher Reports

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Teacher Reports ]
[ Report type ]
[ Applicable filters ]
[ Authorized preview ]
[ Export/print ]
[ Feedback ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Report format, Confirm action.

Outputs: Report preview.

Actions: Print & Export Teacher Information.

## Dialog wireframes
| ID | Dialog | Parent | Body (header, context, fields, safe feedback, cancel/authorized apply) |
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
| TC-UXT-001 | P01 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-002 | P02 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-003 | P03 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-004 | P04 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-005 | P05 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-006 | P06 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-007 | P07 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-008 | P08 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-009 | P09 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-010 | P10 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| TC-UXT-011 | P11 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 detailed conceptual wireframes — exact section content

### TC-WF-001 — Teacher List

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P01-S01] Breadcrumb/title and authorized Add/Reports
[TC-P01-S02] Total/active/non-active/on approved leave distinct metrics
[TC-P01-S03] Code/name + designation/type/status, year/medium/class-section and distinct expertise/assigned subject
[TC-P01-S04] Code/name/designation/employment/effective status, permitted expertise summary; no NID
[TC-P01-S05] View/edit/HR link only if current authority
[TC-P01-S06] Filtered total, stable sort, page size 10/25/50
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-001, TCF-018. Outputs: TC-OUT-001, TC-OUT-012, TC-OUT-013, TC-OUT-014, TC-OUT-015. Dialogs: None.

### TC-WF-002 — Teacher Editor

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P02-S01] Create/edit mode, code assigned after commit; duplicate review
[TC-P02-S02] BN/EN names, DOB/gender, phone/email/address
[TC-P02-S03] Designation/type/joining/NID/MPO/NTRCA/status; HR context read-only edit mode
[TC-P02-S04] Repeating degree/institution/subject/year/result and previous employer/designation/dates
[TC-P02-S05] Required configured expertise subjects; distinct from assignments
[TC-P02-S06] Private photo/document type/upload and staged metadata
[TC-P02-S07] Validate, error summary, cancel, save; registration+appointment atomic
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-003, TCF-004, TCF-005, TCF-006, TCF-007, TCF-015. Outputs: TC-OUT-002. Dialogs: TC-MD-001, TC-MD-002, TC-MD-003, TC-MD-004, TC-MD-011.

### TC-WF-003 — Teacher Profile

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P03-S01] Teacher code, photo, name and effective status
[TC-P03-S02] Overview/qualification/expertise/assignment/availability/activity/documents/history/account
[TC-P03-S03] Authorized identity fields; restricted NID/contact separately
[TC-P03-S04] Effective appointment, service duration, actual classes/subjects, expertise
[TC-P03-S05] M05 actual account link and authorized edit/report/HR actions
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-002, TCF-007, TCF-008, TCF-013, TCF-015, TCF-021, TCF-038, TCF-039, TCF-040. Outputs: TC-OUT-003, TC-OUT-016, TC-OUT-017, TC-OUT-021. Dialogs: TC-MD-002, TC-MD-012.

### TC-WF-004 — Qualifications & Experience

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P04-S01] Teacher code and selected staff reference
[TC-P04-S02] Degree, institution, subject, passing year, result, row actions
[TC-P04-S03] Employer, designation, start/end, row actions
[TC-P04-S04] Inline row validation, add/edit/archive via scoped dialogs
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-009, TCF-010, TCF-011, TCF-012. Outputs: TC-OUT-004. Dialogs: TC-MD-003, TC-MD-004.

### TC-WF-005 — Subject Expertise

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P05-S01] Teacher code, selected academic context if relevant
[TC-P05-S02] Configured subject names/codes, current expertise
[TC-P05-S03] Actual assignments separate list/read-only; no grant by expertise
[TC-P05-S04] Add/remove expertise with dependency check
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-016, TCF-017, TCF-018. Outputs: TC-OUT-005. Dialogs: TC-MD-005.

### TC-WF-006 — Academic Assignments

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P06-S01] Teacher code, year and valid reference date
[TC-P06-S02] Class-section + class-subject + effective from/to + status
[TC-P06-S03] Class teacher section and effective interval, distinct from subject assignment
[TC-P06-S04] Ended and replaced assignment rows, historical scope
[TC-P06-S05] Validate M12 pair, impact on routine/authorization; confirm authorized change
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-019, TCF-020, TCF-021, TCF-022, TCF-023, TCF-024. Outputs: TC-OUT-006, TC-OUT-016. Dialogs: TC-MD-006, TC-MD-007.

### TC-WF-007 — Availability & Workload

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P07-S01] Teacher/year and as-of context
[TC-P07-S02] Weekday, start/end, type, effective interval; unknown if missing
[TC-P07-S03] Daily/weekly positive limits or unknown; effective version
[TC-P07-S04] Published distinct daily/weekly periods and remaining
[TC-P07-S05] Target slot, subject, conflict/leave/workload criteria and candidate reasons
[TC-P07-S06] Review future routine impact; M14 handoff only
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-025, TCF-026, TCF-027, TCF-028, TCF-029, TCF-030. Outputs: TC-OUT-007, TC-OUT-018, TC-OUT-019. Dialogs: TC-MD-008, TC-MD-009, TC-MD-010.

### TC-WF-008 — Routine & Contributions

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P08-S01] Teacher/year/version and reference date
[TC-P08-S02] Day/time/period/class-section/subject/room, published source
[TC-P08-S03] Exam/duty/date/context from M20
[TC-P08-S04] Question count/status from M17; no question content by default
[TC-P08-S05] Candidate link, source status and safe retry
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-029, TCF-030, TCF-031, TCF-032, TCF-033. Outputs: TC-OUT-008, TC-OUT-018, TC-OUT-019, TC-OUT-020. Dialogs: TC-MD-010.

### TC-WF-009 — Documents

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P09-S01] Teacher code and authorized upload
[TC-P09-S02] Type/file name/version/upload date/current/archive
[TC-P09-S03] Selected metadata and protected source state
[TC-P09-S04] View/download/replace/archive and dependency feedback
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-034, TCF-035. Outputs: TC-OUT-009. Dialogs: TC-MD-011.

### TC-WF-010 — Employment & Service History

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P10-S01] Teacher code and as-of date
[TC-P10-S02] Designation/type/joining/current status, elapsed service label
[TC-P10-S03] Appointments/events/effective dates
[TC-P10-S04] Historical assignments separate
[TC-P10-S05] Authorized M09 workflow handoff, report access
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-008, TCF-013, TCF-014, TCF-036, TCF-037. Outputs: TC-OUT-010, TC-OUT-017, TC-RPT-003. Dialogs: None.

### TC-WF-011 — Teacher Reports

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[TC-P11-S01] Select directory/qualification/history/subject-wise report
[TC-P11-S02] Applicable filters incl expertise vs assigned mode
[TC-P11-S03] Authorized columns, filter snapshot, template version
[TC-P11-S04] Separate PDF/XLSX/print permissions
[TC-P11-S05] Processing/empty/conflict/unavailable/actual result
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: TCF-038. Outputs: TC-OUT-011, TC-RPT-001, TC-RPT-002, TC-RPT-003, TC-RPT-004. Dialogs: TC-MD-012.

## R2 component register
| ID | Component | Reuse/ownership | Page |
| --- | --- | --- | --- |
| TC-UXC-001 | Original shell/sidebar/topbar | M03–M05 reuse | All pages |
| TC-UXC-002 | Context header and breadcrumb | Shared | All pages |
| TC-UXC-003 | Authorized action menu | Shared | Applicable record rows |
| TC-UXC-004 | Search/filter/pagination | Shared | Lists/reports |
| TC-UXC-005 | Field validation & repeat rows | Shared | Editor/forms |
| TC-UXC-006 | Private file preview | Shared | Private file contexts |
| TC-UXC-007 | Modal/impact review | Shared | All dialogs |
| TC-UXC-008 | Report preview/export | Shared | Report pages |
| TC-UXC-009 | Common states and feedback | Shared | All pages |
| TC-UXC-010 | Teacher identity header | M07 specialization | P03–P10 |
| TC-UXC-011 | Assignment pair editor | M07 | P06 |
| TC-UXC-012 | Availability grid | M07 | P07 |
| TC-UXC-013 | Workload/candidate screen | M07 | P07/P08 |

## R2 dialog layouts
| Dialog | Title | Parent | Control IDs | Body | Focus and state |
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

These are specification-level text layouts, not pixel-perfect screenshots. No CSS/source edited, no browser or accessibility execution. Original M05-09 effective CSS authoritative.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
