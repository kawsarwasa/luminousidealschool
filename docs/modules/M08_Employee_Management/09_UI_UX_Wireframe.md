# M08-09 — UI/UX Wireframe

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Original design protection
Full CSS cascade from original dashboard.html authoritative: navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, bg #F4F6FA, ink #10192D, muted #566174, border #E0E4EC. Segoe UI/Arial, clamp(12px,.91vw,15px); cards radius16, shell20, desktop sidebar clamp212–250px with original override 210px at1051–1350, original topbar clamp61–72px; mobile ≤720px 235px drawer, ≤360px narrow layout. Original logo/gradients/waves and DP-001–015/DP-TC-001–010 retained. Textual wireframes are not browser screenshots.

## Navigation
Employee List → P01/P03–P07; Add Employee → P02; Employee Reports → P08. Profile views: Overview, Qualification/Experience, Duties, Documents, History, Account (M05).

### EM-WF-001 — Employee List

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employee List ]
[ Header/actions ]
[ Summary cards ]
[ Search/filters ]
[ Employee table ]
[ Row actions ]
[ Pagination ]
[ Applicable actions / safe feedback ]
```

Four cards (total/active/non-active/approved leave); scoped list, department/designation filters.

Fields: No editable business input; protected context only.

Outputs: Employee list, Total employees, Active employees, Non-active employees, Employees on leave.

Actions: View & Search Employees.

### EM-WF-002 — Employee Editor

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employee Editor ]
[ Identity header ]
[ Personal data ]
[ Employment/department ]
[ Qualification/experience ]
[ Documents ]
[ Validation/actions ]
[ Applicable actions / safe feedback ]
```

Shared common staff form; employee-only department, repeated qualification/experience.

Fields: Bangla name, English name, Photo, DOB, Gender, NID, Phone, Email, Address, Designation, Department, Employment type, Joining date, Documents, Staff status, Existing staff reference, Duplicate review decision, Change/review reason, Confirm action.

Outputs: Editor outcome.

Actions: Register Employee; Edit Employee Profile; Resolve Unique Employee ID; Review Duplicate Staff Identity; Manage Employee Photo.

### EM-WF-003 — Employee Profile

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employee Profile ]
[ Identity header ]
[ Profile navigation ]
[ Personal overview ]
[ Employment/duty summary ]
[ Account/actions ]
[ Applicable actions / safe feedback ]
```

Profile with current duties, effective appointment and account link separate.

Fields: Photo.

Outputs: Employee profile, Service duration, Account result, Current duty count.

Actions: View Employee Profile; Manage Employee Photo; Calculate Service Duration; View Designation & Department; View Employment Information; Print & Export Employee Records; Integrate Staff Account; Provide Employee Data & Events.

### EM-WF-004 — Qualification & Experience

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Qualification & Experience ]
[ Employee context ]
[ Qualification rows ]
[ Experience rows ]
[ Actions ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Qualification degree, Qualification institution, Qualification subject, Passing year, Qualification result, Experience employer, Experience designation, Experience start, Experience end, Qualification row reference, Experience row reference.

Outputs: Qualification/experience list.

Actions: Add Qualification; Manage Qualifications; Add Prior Experience; Manage Prior Experience.

### EM-WF-005 — Employee Duties

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employee Duties ]
[ Employee/as-of context ]
[ Current duties ]
[ Historical duties ]
[ Validation/actions ]
[ Applicable actions / safe feedback ]
```

Current/historical duty tables with inclusive date range, edit/end impact.

Fields: Duty title, Duty description, Duty start, Duty end, Change/review reason, Duty reference, Confirm action.

Outputs: Duty list, Current duty count.

Actions: Assign Employee Duty; Validate Duty Assignment; View Current and Historical Duties; Change/End Duty.

### EM-WF-006 — Employee Documents

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employee Documents ]
[ Employee context ]
[ Document list ]
[ Selected metadata ]
[ Authorized actions ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Documents, Change/review reason, Document type, Document reference, Confirm action.

Outputs: Documents.

Actions: Upload Employee Documents; Manage Employee Documents.

### EM-WF-007 — Employment & Service History

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employment & Service History ]
[ Employee/as-of context ]
[ Effective HR info ]
[ Service timeline ]
[ HR links/actions ]
[ Applicable actions / safe feedback ]
```

Read-only effective HR history; authorized handoff to M09.

Fields: Designation, Department, Employment type, Staff status, Change/review reason.

Outputs: Service history, Service duration.

Actions: Calculate Service Duration; View Designation & Department; Coordinate Designation/Department Change; View Employment Information; View Service History; Manage Status Context.

### EM-WF-008 — Employee Reports

```text
[Original sidebar] [Original topbar / actor context]
[ Breadcrumb > Employee Reports ]
[ Report type ]
[ Applicable filters ]
[ Preview ]
[ Export/print ]
[ Feedback ]
[ Applicable actions / safe feedback ]
```

Reuse original header, section cards, scoped tables and authorized row actions.

Fields: Report format, Confirm action.

Outputs: Report preview.

Actions: Print & Export Employee Records.

## Dialog wireframes
| ID | Dialog | Parent | Body (header, context, fields, safe feedback, cancel/authorized apply) |
| --- | --- | --- | --- |
| EM-MD-001 | Duplicate Staff Review | P02 | Shared protected match review; evidence/decision/reason |
| EM-MD-002 | Photo Upload | P02,P03 | Private file/preview/replacement |
| EM-MD-003 | Qualification Editor | P02,P04 | Repeating row fields and revision |
| EM-MD-004 | Experience Editor | P02,P04 | Employer/designation/dates and revision |
| EM-MD-005 | Duty Editor | P05 | Title, description, dates, approved context |
| EM-MD-006 | End/Correct Duty | P05 | Target, effective date, reason and impact |
| EM-MD-007 | Document Editor | P02,P06 | Type/file/replacement/archive reason |
| EM-MD-008 | Export Options | P03,P08 | Report filters, format and authorization |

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
| EM-UXT-001 | P01 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-002 | P02 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-003 | P03 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-004 | P04 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-005 | P05 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-006 | P06 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-007 | P07 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |
| EM-UXT-008 | P08 | All section IDs and mapped inputs/outputs/actions reachable; desktop/tablet/mobile usable; labels, keyboard, current authorization and original design preserved |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 detailed conceptual wireframes — exact section content

### EM-WF-001 — Employee List

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P01-S01] Breadcrumb/title, authorized Add/Reports
[EM-P01-S02] Total/active/non-active/on approved leave distinct
[EM-P01-S03] Search, department/designation/type/status filters
[EM-P01-S04] Code/name/designation/department/type/effective status; no private NID
[EM-P01-S05] View/edit/duties/HR link authorized
[EM-P01-S06] Filtered total, stable sort and page size
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-001. Outputs: EM-OUT-001, EM-OUT-009, EM-OUT-010, EM-OUT-011, EM-OUT-012. Dialogs: None.

### EM-WF-002 — Employee Editor

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P02-S01] Create/edit context, code read-only after commit
[EM-P02-S02] BN/EN names, DOB/gender, phone/email/address/NID
[EM-P02-S03] Designation/department/type/joining/status; HR owns change
[EM-P02-S04] Repeating qualification and experience fields
[EM-P02-S05] Private photo/document metadata and staged references
[EM-P02-S06] Duplicate review/validation/save or cancel
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-003, EMF-004, EMF-005, EMF-006, EMF-007. Outputs: EM-OUT-002. Dialogs: EM-MD-001, EM-MD-002, EM-MD-003, EM-MD-004, EM-MD-007.

### EM-WF-003 — Employee Profile

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P03-S01] Identity header, photo, code, effective status
[EM-P03-S02] Overview/qualification/duties/documents/history/account
[EM-P03-S03] Authorized personal information
[EM-P03-S04] Effective appointment/department and current duties
[EM-P03-S05] M05 linked account and authorized actions
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-002, EMF-007, EMF-008, EMF-009, EMF-011, EMF-024, EMF-025, EMF-026. Outputs: EM-OUT-003, EM-OUT-013, EM-OUT-014, EM-OUT-015, EM-RPT-004. Dialogs: EM-MD-002, EM-MD-008.

### EM-WF-004 — Qualification & Experience

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P04-S01] Employee code/context
[EM-P04-S02] Degree/institution/subject/year/result and actions
[EM-P04-S03] Employer/designation/start/end and actions
[EM-P04-S04] Add/edit/archive validation and history
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-012, EMF-013, EMF-014, EMF-015. Outputs: EM-OUT-004. Dialogs: EM-MD-003, EM-MD-004.

### EM-WF-005 — Employee Duties

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P05-S01] Employee, effective date and context
[EM-P05-S02] Duty title/description/start/end/current state
[EM-P05-S03] Ended/voided/replaced duty rows
[EM-P05-S04] Add/change/end/correct with reason/impact
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-016, EMF-017, EMF-018, EMF-019. Outputs: EM-OUT-005, EM-OUT-015, EM-RPT-003. Dialogs: EM-MD-005, EM-MD-006.

### EM-WF-006 — Employee Documents

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P06-S01] Employee code/context and authorized upload
[EM-P06-S02] File type/name/version/date/archive state
[EM-P06-S03] Selected permitted metadata
[EM-P06-S04] View/download/replace/archive with protected file access
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-020, EMF-021. Outputs: EM-OUT-006. Dialogs: EM-MD-007.

### EM-WF-007 — Employment & Service History

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P07-S01] Employee code/as-of
[EM-P07-S02] Effective designation, department/type/status, elapsed duration
[EM-P07-S03] Appointment and service events/effective dates
[EM-P07-S04] M09 authorized link/report
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-008, EMF-009, EMF-010, EMF-011, EMF-022, EMF-023. Outputs: EM-OUT-007, EM-OUT-013, EM-RPT-005. Dialogs: None.

### EM-WF-008 — Employee Reports

```text
[Original dashboard sidebar] [Original topbar | actor and school context]
[EM-P08-S01] Directory/department-designation/duty/profile/history report
[EM-P08-S02] Applicable department/type/status/date/staff context
[EM-P08-S03] Authorized preview/columns/filter snapshot
[EM-P08-S04] PDF/XLSX/print separately authorized
[EM-P08-S05] Safe processing/empty/error/result
[Authorized primary/secondary actions | safe validation/status feedback]
```
Desktop: preserve original shell and logical reading order, use multi-column only for compatible field groups. Mobile ≤720px: original drawer, stack sections in listed order, table horizontal scroll or authorized detail; ≤360px compact single column. Required/conditional/read-only labels, keyboard focus, safe unsaved-change warning.
Functions: EMF-024. Outputs: EM-OUT-008, EM-RPT-001, EM-RPT-002, EM-RPT-003, EM-RPT-004, EM-RPT-005. Dialogs: EM-MD-008.

## R2 component register
| ID | Component | Reuse/ownership | Page |
| --- | --- | --- | --- |
| EM-UXC-001 | Original shell/sidebar/topbar | M03–M05 reuse | All pages |
| EM-UXC-002 | Context header and breadcrumb | Shared | All pages |
| EM-UXC-003 | Authorized action menu | Shared | Applicable record rows |
| EM-UXC-004 | Search/filter/pagination | Shared | Lists/reports |
| EM-UXC-005 | Field validation & repeat rows | Shared | Editor/forms |
| EM-UXC-006 | Private file preview | Shared | Private file contexts |
| EM-UXC-007 | Modal/impact review | Shared | All dialogs |
| EM-UXC-008 | Report preview/export | Shared | Report pages |
| EM-UXC-009 | Common states and feedback | Shared | All pages |
| EM-UXC-010 | Employee identity header | M08 specialization | P03–P07 |
| EM-UXC-011 | Duty interval editor | M08 | P05 |

## R2 dialog layouts
| Dialog | Title | Parent | Control IDs | Body | Focus and state |
| --- | --- | --- | --- | --- | --- |
| EM-MD-001 | Duplicate Staff Review | P02 | EM-IN-001, EM-IN-002, EM-IN-006, EM-X-001, EM-X-002, EM-X-003, EM-NX-002 | Shared protected match review; evidence/decision/reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-002 | Photo Upload | P02,P03 | EM-IN-003 | Private file/preview/replacement | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-003 | Qualification Editor | P02,P04 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-X-004 | Repeating row fields and revision | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-004 | Experience Editor | P02,P04 | EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-005 | Employer/designation/dates and revision | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-005 | Duty Editor | P05 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006 | Title, description, dates, approved context | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-006 | End/Correct Duty | P05 | EM-IN-026, EM-X-003, EM-X-006, EM-NX-003 | Target, effective date, reason and impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-007 | Document Editor | P02,P06 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008 | Type/file/replacement/archive reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-008 | Export Options | P03,P08 | EM-X-009, EM-X-010 | Report filters, format and authorization | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |

These are specification-level text layouts, not pixel-perfect screenshots. No CSS/source edited, no browser or accessibility execution. Original M05-09 effective CSS authoritative.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
