# M09-09 — UI/UX Wireframe

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Original design protection
Full CSS cascade from original dashboard.html authoritative: navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, bg #F4F6FA, ink #10192D, muted #566174, border #E0E4EC. Segoe UI/Arial, clamp(12px,.91vw,15px); cards radius16, shell20, desktop sidebar clamp212–250px with original override 210px at1051–1350, original topbar clamp61–72px; mobile ≤720px 235px drawer, ≤360px narrow layout. Original logo/gradients/waves and DP-001–015/DP-TC-001–010 retained. Textual wireframes are not browser screenshots.

## Navigation
HR Overview P01; Configuration P02; Employment P03/P08/P09/P11/P12; Leave P04–P07; Restricted Salary P10; HR Reports P13. Staff context reused, salary link only with current permission.

### HR-WF-001 — HR Overview & Directory

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > HR Overview & Directory ]
[ Header ]
[ Summary ]
[ Staff filters ]
[ Staff directory ]
[ Authorized links ]
[ Pagination ]
[ Applicable actions / safe feedback ]
```

Distinct staff counts and approved leave by type; no salary cards.

Fields: No editable business input; protected context only.

Outputs: HR overview and staff directory, Teachers on approved leave, Employees on approved leave.

Actions: View HR Overview; View Staff Directory; Provide HR Events & Audit.

### HR-WF-002 — HR Master Data

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > HR Master Data ]
[ Master type tabs ]
[ Departments ]
[ Designations ]
[ Employment types ]
[ Dependency/actions ]
[ Applicable actions / safe feedback ]
```

Master tabs with dependency counts; active/archive action subject to authorization.

Fields: Department name, Department description, Designation name, Designation staff type, Designation department, Designation rank, Employment type name, Department active, Employment type description.

Outputs: Master registry.

Actions: Manage Departments; Manage Designations; Manage Employment Types; Review Master Dependencies.

### HR-WF-003 — Appointments

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Appointments ]
[ Staff context ]
[ Current appointment ]
[ History ]
[ Proposed change ]
[ Impact/actions ]
[ Applicable actions / safe feedback ]
```

Selected staff and current appointment beside historical intervals; review panel before apply.

Fields: Appointment staff, Appointment designation, Appointment start, Appointment end, Appointment order file, Appointment employment type, Change reason.

Outputs: Appointment view.

Actions: View Staff Appointments; Create Initial Appointment; Change Appointment; Review Appointment Conflict; View Effective Employment; Provide Staff Eligibility.

### HR-WF-004 — Leave Types & Entitlements

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Leave Types & Entitlements ]
[ Type registry ]
[ Entitlement context ]
[ Entitlement list ]
[ Validation/actions ]
[ Applicable actions / safe feedback ]
```

Explicit working/calendar policy; entitlement grid by year/type.

Fields: Leave type name, Applicable staff type, Entitlement staff, Entitlement year, Entitlement leave type, Entitled days, Leave day count policy.

Outputs: Leave settings.

Actions: Manage Leave Types; Set Leave Entitlement; View Leave Entitlements.

### HR-WF-005 — Leave Applications

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Leave Applications ]
[ Header ]
[ Filters ]
[ Application list ]
[ Application detail ]
[ New application action ]
[ Applicable actions / safe feedback ]
```

Pending/approved/rejected list and new application dialog; pending day estimate distinct.

Fields: Leave request staff, Leave request type, Leave request from, Leave request to, Leave reason, Leave evidence.

Outputs: Leave application list, Leave days.

Actions: Calculate Leave Days; Create Leave Application; View Leave Applications.

### HR-WF-006 — Leave Review

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Leave Review ]
[ Application context ]
[ Calendar/day calculation ]
[ Balance/overlap checks ]
[ Routine impact ]
[ Decision/actions ]
[ Applicable actions / safe feedback ]
```

Side-by-side calendar count, entitlement balance and overlap; routine warning; approve/reject buttons require authority.

Fields: Decision, Decision remarks, Entitlement reference, Change reason, Approval/apply confirmation.

Outputs: Leave decision review, Leave days, Leave balance, Affected routine slots.

Actions: Calculate Leave Days; View Leave Applications; Review Leave Eligibility; Approve Leave; Reject Leave; Review Leave Correction; Review Routine Impact.

### HR-WF-007 — Leave Balance & Adjustments

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Leave Balance & Adjustments ]
[ Staff/year/type ]
[ Entitlement/balance ]
[ Approved/pending records ]
[ Adjustment history ]
[ Actions ]
[ Applicable actions / safe feedback ]
```

Entitled + adjustment − approved used = remaining; pending separate; adjustment history.

Fields: Entitlement reference, Adjustment days, Adjustment reason.

Outputs: Balance and adjustment view, Teachers on approved leave, Employees on approved leave, Leave balance, Pending days, Affected routine slots.

Actions: View Leave Balance; Adjust Leave Balance; Review Routine Impact; View Approved Leave.

### HR-WF-008 — Promotion

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Promotion ]
[ Staff/current appointment ]
[ Target designation/date ]
[ Dependency review ]
[ Approval/apply ]
[ Outcome/history ]
[ Applicable actions / safe feedback ]
```

Current vs proposed designation/effective date; dependency review, apply and actual result.

Fields: Promotion staff, New designation, Promotion effective date, Change reason, Approval/apply confirmation.

Outputs: Promotion outcome.

Actions: Initiate Staff Promotion; Review & Apply Promotion.

### HR-WF-009 — Duty Coordination

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Duty Coordination ]
[ Staff type context ]
[ M08 duties/M07 academic responsibilities ]
[ Authorized handoff ]
[ History ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Duty reference.

Outputs: Duty context.

Actions: Coordinate Staff Duty; View Duty Context.

### HR-WF-010 — Salary Information

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Salary Information ]
[ Restricted staff context ]
[ Effective amount ]
[ History ]
[ Authorized change/feedback ]
[ Applicable actions / safe feedback ]
```

Restricted area, amount/date table, no pay button or payroll totals.

Fields: Salary amount, Salary effective date, Salary remarks, Salary effective end, Change reason, Approval/apply confirmation.

Outputs: Salary info.

Actions: Record Salary Information; View Salary History; Correct Salary Information.

### HR-WF-011 — Separation

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Separation ]
[ Staff and current state ]
[ Retirement/resignation request ]
[ Effective date/evidence ]
[ Impact review ]
[ Approval/apply and result ]
[ Applicable actions / safe feedback ]
```

Separation type/date, service history and current eligibility impact, approval/apply separation.

Fields: Separation staff, Separation type, Separation date, Separation reason, Separation order file, Change reason, Approval/apply confirmation.

Outputs: Separation outcome.

Actions: Initiate Retirement; Initiate Resignation; Review & Apply Separation; Provide Staff Eligibility.

### HR-WF-012 — Service History

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Service History ]
[ Staff/as-of context ]
[ Appointment history ]
[ Service events ]
[ Service duration ]
[ Authorized export ]
[ Applicable actions / safe feedback ]
```

Chronological appointment/service timeline with explicit date basis.

Fields: No editable business input; protected context only.

Outputs: Service history, Service duration.

Actions: View Service History; Calculate Service Duration.

### HR-WF-013 — HR Reports

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > HR Reports ]
[ Report type ]
[ Applicable filters ]
[ Preview ]
[ Export/print ]
[ Feedback ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Report format.

Outputs: Report preview.

Actions: Generate HR Reports.

## Dialog wireframes
| ID | Dialog | Parent | Body (header, context, fields, safe feedback, cancel/authorized apply) |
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
| HR-UXT-001 | P01 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-002 | P02 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-003 | P03 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-004 | P04 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-005 | P05 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-006 | P06 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-007 | P07 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-008 | P08 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-009 | P09 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-010 | P10 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-011 | P11 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-012 | P12 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| HR-UXT-013 | P13 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 detailed conceptual wireframes — exact section content

### HR-WF-001 — HR Overview & Directory

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P01-S01] HR title and authorized actions
[HR-P01-S02] Distinct staff/teacher/employee and leave status counts; no salary summary by default
[HR-P01-S03] Type/department/designation/status/date filters
[HR-P01-S04] Code/name/type/current designation/department/status
[HR-P01-S05] Authorized appointment/leave/history links
[HR-P01-S06] Filtered totals and stable sort
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-001, HRF-002, HRF-040. Outputs: HR-OUT-001, HR-OUT-014, HR-OUT-015. Dialogs: None.

### HR-WF-002 — HR Master Data

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P02-S01] Department/designation/employment type tabs
[HR-P02-S02] Name/description/active status and dependency count
[HR-P02-S03] Name/type/department/rank/active state
[HR-P02-S04] Name/description/active state
[HR-P02-S05] Create/edit/archive guarded; referenced history intact
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-003, HRF-004, HRF-005, HRF-006. Outputs: HR-OUT-002. Dialogs: HR-MD-001, HR-MD-002, HR-MD-003.

### HR-WF-003 — Appointments

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P03-S01] Staff code/type and reference date
[HR-P03-S02] Effective designation/type/department/from/to
[HR-P03-S03] Historical appointment intervals
[HR-P03-S04] Proposed designation/type/department/from/to/order file
[HR-P03-S05] Approval/apply, impact and actual committed result
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-007, HRF-008, HRF-009, HRF-010, HRF-011, HRF-039. Outputs: HR-OUT-003. Dialogs: HR-MD-004.

### HR-WF-004 — Leave Types & Entitlements

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P04-S01] Leave name/type applicability/day-count policy
[HR-P04-S02] Selected staff/year/type
[HR-P04-S03] Entitled days/approved adjustment/use/remaining
[HR-P04-S04] Validate duplicate entitlement, nonnegative balance, edit via authorized policy
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-012, HRF-013, HRF-014. Outputs: HR-OUT-004. Dialogs: HR-MD-005, HR-MD-006.

### HR-WF-005 — Leave Applications

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P05-S01] Leave application title/new action
[HR-P05-S02] Staff/year/type/status/date context
[HR-P05-S03] Request ref/staff/type/dates/days/status
[HR-P05-S04] Authorized selected reason/evidence and current revision
[HR-P05-S05] New request modal, submit/cancel
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-015, HRF-016, HRF-017. Outputs: HR-OUT-005, HR-OUT-016, HR-RPT-003. Dialogs: HR-MD-007.

### HR-WF-006 — Leave Review

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P06-S01] Request/staff/type/date/revision
[HR-P06-S02] Inclusive dates, counted dates, calendar version and policy
[HR-P06-S03] Entitlement/use/adjustment/balance and overlap
[HR-P06-S04] Affected future published slots, no routine mutation
[HR-P06-S05] Approve/reject/cancel/reversal; reason, independent review, actual outcome
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-015, HRF-017, HRF-018, HRF-019, HRF-020, HRF-021, HRF-024. Outputs: HR-OUT-006, HR-OUT-016, HR-OUT-017, HR-OUT-019. Dialogs: HR-MD-008, HR-MD-009.

### HR-WF-007 — Leave Balance & Adjustments

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P07-S01] Staff/year/type context
[HR-P07-S02] Entitled, signed adjustments, approved use, balance
[HR-P07-S03] Approved and pending requests separately
[HR-P07-S04] Adjustment signed days/reason/actor/time
[HR-P07-S05] Authorized nonzero adjustment and balance check
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-022, HRF-023, HRF-024, HRF-025. Outputs: HR-OUT-007, HR-OUT-014, HR-OUT-015, HR-OUT-017, HR-OUT-018, HR-OUT-019, HR-RPT-002, HR-RPT-004. Dialogs: HR-MD-006, HR-MD-010.

### HR-WF-008 — Promotion

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P08-S01] Staff/current designation and appointment
[HR-P08-S02] Target designation/effective date/order evidence
[HR-P08-S03] Scope/assignment/account/routine impact
[HR-P08-S04] Separate approve/apply actions; no early effect
[HR-P08-S05] Actual event and effective history
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-026, HRF-027. Outputs: HR-OUT-008. Dialogs: HR-MD-011.

### HR-WF-009 — Duty Coordination

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P09-S01] Staff type and code context
[HR-P09-S02] Employee duty rows via M08; teacher academic responsibility via M07
[HR-P09-S03] Authorized canonical service link, not duplicate writes
[HR-P09-S04] Effective/historical duty context
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-028, HRF-029. Outputs: HR-OUT-009. Dialogs: None.

### HR-WF-010 — Salary Information

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P10-S01] Restricted staff identity/as-of
[HR-P10-S02] Current salary amount/effective date only if authorized
[HR-P10-S03] Past/future effective intervals and remarks
[HR-P10-S04] Authorized change/approval; no pay action or ledger
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-030, HRF-031, HRF-032. Outputs: HR-OUT-010, HR-RPT-006. Dialogs: HR-MD-012.

### HR-WF-011 — Separation

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P11-S01] Staff/current effective appointment and state
[HR-P11-S02] Retirement or resignation choice, reason
[HR-P11-S03] Effective date/order evidence
[HR-P11-S04] Affected grants, signatory and routine dependencies
[HR-P11-S05] Approve/apply with actual effective outcome
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-033, HRF-034, HRF-035, HRF-039. Outputs: HR-OUT-011. Dialogs: HR-MD-013.

### HR-WF-012 — Service History

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P12-S01] Staff/as-of context
[HR-P12-S02] Appointment designation/type/department/effective intervals
[HR-P12-S03] Event/date/old-new state/authorized reason
[HR-P12-S04] Calendar elapsed duration labelled; credited duration unavailable
[HR-P12-S05] Authorized export/print
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-036, HRF-037. Outputs: HR-OUT-012, HR-OUT-020, HR-RPT-005, HR-RPT-007. Dialogs: HR-MD-014.

### HR-WF-013 — HR Reports

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[HR-P13-S01] Report type registry
[HR-P13-S02] Applicable staff/type/year/department/status/date filters
[HR-P13-S03] Authorized dataset, salary/reason field restrictions
[HR-P13-S04] Separate PDF/XLSX/print action
[HR-P13-S05] Processing/empty/unavailable/conflict/actual result
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: HRF-038. Outputs: HR-OUT-013, HR-RPT-001, HR-RPT-002, HR-RPT-003, HR-RPT-004, HR-RPT-005, HR-RPT-006, HR-RPT-007. Dialogs: HR-MD-014.

## R2 component register
| ID | Component | Reuse/ownership | Page |
| --- | --- | --- | --- |
| HR-UXC-001 | Original shell/sidebar/topbar | M03–M05 reuse | All pages |
| HR-UXC-002 | Context header and breadcrumb | Shared | All pages |
| HR-UXC-003 | Authorized action menu | Shared | Applicable record rows |
| HR-UXC-004 | Search/filter/pagination | Shared | Lists/reports |
| HR-UXC-005 | Field validation & repeat rows | Shared | Editor/forms |
| HR-UXC-006 | Private file preview | Shared | Private file contexts |
| HR-UXC-007 | Modal/impact review | Shared | All dialogs |
| HR-UXC-008 | Report preview/export | Shared | Report pages |
| HR-UXC-009 | Common states and feedback | Shared | All pages |
| HR-UXC-010 | Staff effective context | HR shared | P03–P12 |
| HR-UXC-011 | Leave calendar preview | M09 | P05/P06 |
| HR-UXC-012 | Balance and adjustment card | M09 | P04/P07 |
| HR-UXC-013 | Approval/apply panel | M09 | P03/P06/P08/P11 |
| HR-UXC-014 | Restricted salary history | M09 | P10 |

## R2 dialog layouts
| Dialog | Title | Parent | Control IDs | Body | Focus and state |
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

These are specification-level text layouts, not pixel-perfect screenshots. No CSS/source edited, no browser or accessibility execution. Original M05-09 effective CSS authoritative.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
