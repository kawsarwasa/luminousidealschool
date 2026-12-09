# M04 — School Configuration: Page Structure & Filter Applicability
- Step: M04-03 / Phase 00 — STEP 00.02
- Revision: 01
- Status: APPROVED — owner, 2026-12-09
- Approval: “M04-এর ১৫টি Page Structure, ১৩টি Filter ও Context Control, ১৮টি Filter Rules, ৪৭টি Baseline Field Placement, ১০টি Dialog Structure, ২০টি Acceptance Test, Common UI States ও Responsive Layout অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-03 Documentation Push করে যাচাই করো। এরপর M04-04 Input Specification-এর কাজ শুরু করো।”
- References: [Function List](01_Function_List.md), [Page Inventory](02_Page_Inventory.md), [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md).
- Count reconciliation: the previous summary stated 67 sections, but the actual approved section inventory has 70 distinct IDs. All original section IDs retained; arithmetic correction only. No added sections.
- All visual examples are conceptual, not browser tests or real school data. No source implementation.

## Common structure
Shared dashboard.html design, original SVG logo, sidebar/topbar, decorative waves, breadcrumb, title, applicable status/context, main form or list, validation/preview, actions. Palette #103E80 #059669 #FFD21A #F5F7FB #FFFFFF #172B4D. No redundant M03 charts/KPIs. Reuse components.

## Approved sections
### SC-P01 — Configuration Overview

| Section ID | Content |
|---|---|
| SC-P01-S01 | School Identity: name, logo, profile summary |
| SC-P01-S02 | Configuration Summary: active year, mediums, working days, version |
| SC-P01-S03 | Settings Navigation: applicable settings pages |
| SC-P01-S04 | Last Updated: effective configuration change information |

### SC-P02 — School Profile & Branding

| Section ID | Content |
|---|---|
| SC-P02-S01 | Profile Header: current school name, logo, status |
| SC-P02-S02 | Institution Information: Bangla/English name, EIIN, board, established year |
| SC-P02-S03 | Contact Information: address, phone, email |
| SC-P02-S04 | Branding: logo upload and preview |
| SC-P02-S05 | Form Actions: edit, save/draft, cancel |

### SC-P03 — Academic Year Management

| Section ID | Content |
|---|---|
| SC-P03-S01 | Current Active Year: name, start, end |
| SC-P03-S02 | Search & Filter: keyword, year status |
| SC-P03-S03 | Academic Year Table: authorized years |
| SC-P03-S04 | Management Actions: add, edit, activate, archive |

### SC-P04 — Academic Medium Settings

| Section ID | Content |
|---|---|
| SC-P04-S01 | Medium Inventory: Bangla Version, English Version, English Medium |
| SC-P04-S02 | Default Medium: enabled options |
| SC-P04-S03 | Dependency Information: usage |
| SC-P04-S04 | Form Actions: enable, disable, save, cancel |

### SC-P05 — Weekly Working Days

| Section ID | Content |
|---|---|
| SC-P05-S01 | Academic Year Context: selected year |
| SC-P05-S02 | Weekly Configuration: seven working/closed choices |
| SC-P05-S03 | Summary: weekly working and closed counts |
| SC-P05-S04 | Form Actions: save/draft, cancel |

### SC-P06 — Holidays & Academic Calendar

| Section ID | Content |
|---|---|
| SC-P06-S01 | Calendar Context: academic year, month |
| SC-P06-S02 | Calendar Summary: working, closed, holiday dates |
| SC-P06-S03 | Calendar View: effective calendar |
| SC-P06-S04 | Holiday List View: search, type, date range, status |
| SC-P06-S05 | Holiday Actions: add, edit, cancel |

### SC-P07 — Period & Break Settings

| Section ID | Content |
|---|---|
| SC-P07-S01 | Academic Context: year, optional shift |
| SC-P07-S02 | Period Configuration: start, count, duration |
| SC-P07-S03 | Break Configuration: after period, duration |
| SC-P07-S04 | Generated Preview: period time structure |
| SC-P07-S05 | Validation & Actions: validate, save/draft, cancel |

### SC-P08 — Grading Scale Management

| Section ID | Content |
|---|---|
| SC-P08-S01 | Page Header: create scale |
| SC-P08-S02 | Filter Bar: search, class, status |
| SC-P08-S03 | Grading Scale Inventory: name, current version, scope |
| SC-P08-S04 | Management Actions: view, revise, assign, version history |

### SC-P09 — Grading Scale Editor

| Section ID | Content |
|---|---|
| SC-P09-S01 | Scale Information: name, version context |
| SC-P09-S02 | Class Applicability: class selection |
| SC-P09-S03 | Grade Rules: repeating rows |
| SC-P09-S04 | Validation Preview: percentage, grade, point |
| SC-P09-S05 | Form Actions: validate, save draft, cancel |

### SC-P10 — Default Examination Rules

| Section ID | Content |
|---|---|
| SC-P10-S01 | Current Defaults: effective exam configuration |
| SC-P10-S02 | Default Rules: pass percentage, GPA precision |
| SC-P10-S03 | Exam Rule Profile: approved M20 reference |
| SC-P10-S04 | Validation & Actions: validate, save/draft, cancel |

### SC-P11 — Document Template Management

| Section ID | Content |
|---|---|
| SC-P11-S01 | Page Header: new template |
| SC-P11-S02 | Filter Bar: document type, status, search, default |
| SC-P11-S03 | Template Inventory: name, type, version, default status |
| SC-P11-S04 | Actions: preview, edit, view versions |

### SC-P12 — Document Template Editor

| Section ID | Content |
|---|---|
| SC-P12-S01 | Template Information: type, name, version |
| SC-P12-S02 | Page Configuration: paper size |
| SC-P12-S03 | Branding: header, footer, logo visibility |
| SC-P12-S04 | Signatory Configuration: authorized reference and assets |
| SC-P12-S05 | Document Preview: sample rendering |
| SC-P12-S06 | Form Actions: set default, validate, save draft, cancel |

### SC-P13 — Authorized Signatures & Seal

| Section ID | Content |
|---|---|
| SC-P13-S01 | Authorized Signatory List: staff, designation, status |
| SC-P13-S02 | Signatory Form: authorized staff reference |
| SC-P13-S03 | Signature Asset: protected upload/preview/replace |
| SC-P13-S04 | Institution Seal: protected upload/preview/replace |
| SC-P13-S05 | Save & Security Notice: permission and validation |

### SC-P14 — Language & Regional Settings

| Section ID | Content |
|---|---|
| SC-P14-S01 | Language Configuration: UI/document language |
| SC-P14-S02 | Regional Format: date/time format |
| SC-P14-S03 | System Context: read-only timezone |
| SC-P14-S04 | Display Preview: sample date/time/title |
| SC-P14-S05 | Form Actions: save, cancel |

### SC-P15 — Configuration History & Approval

| Section ID | Content |
|---|---|
| SC-P15-S01 | Workflow Tabs: draft, pending review, history |
| SC-P15-S02 | Filter Bar: category, status, date range, actor, search |
| SC-P15-S03 | Configuration List: version, category, actor, status |
| SC-P15-S04 | Change Comparison: previous/proposed |
| SC-P15-S05 | Approval Actions: approve, apply, return for revision |
| SC-P15-S06 | History Export: authorized summary |

## Page-specific details
- P01: read-only effective configuration summary, links only, no filter. Configured status conditions later.
- P02: Bangla name/address required; English name conditional on applicable language/publication; EIIN/board where applicable; established year, phone, email, logo optional per baseline. No year/class/medium/date filter. SC-MD-001.
- P03: table Year, Start Date, End Date, Status, Action. Create/edit fields year name/start/end. Status changed via authorized activation/archive, not arbitrary dropdown. SC-MD-002–004. Activation does not promote or overwrite old enrollments.
- P04: no list filter. Default medium only enabled options; dependency check before disable, proposed last-enabled safeguard finalized in BR. SC-MD-005.
- P05: year context required, default active, no save without selected year. Archive viewing per permission; historical edit policy pending.
- P06: year context and calendar month navigation, list filters search/status/type/date. Table Holiday Name, Type, Start, End, Duration, Status, Action. Add/edit name/start/end/type (optional type). SC-MD-006–007. Same effective calendar/list source; distinct closure days, list filters do not alter calendar totals. Sample counts/dates are illustrative; compute from actual source.
- P07: year and optional shift context; no shift -> hide; existing shift -> applicable selection; unavailable M12 -> no fabricated reference. Break off hides/disables after/duration; on requires both. Include Break is UI control not a new persisted field. Published routine impact warning; no direct rewrite. Preview bounds not final.
- P08: list scale name/current version/applicable class/status/action; view/revise/assign/history, SC-MD-008. Class filter from M12, unavailable if missing.
- P09: create/revise same editor; class scope is configuration input, not filter. Repeating grade/minimum percentage/point rows, preview sample percentage; derived upper boundary, version and validation read-only. Used versions not overwritten. GPA/precision/threshold details deferred.
- P10: no filter; profile selector disabled if M20 reference unavailable. Default pass percentage not exam-specific rule override.
- P11: template card/list name/type/version/paper size/default/status/action; create/edit P12, preview/history. Filters as listed below.
- P12: no filter; type is input. Common settings only; ID card dimensions from M16, question paper from M18/19, marksheet M22, admit M23, seat plan M24, report source module. Not every document A4. Signature/seal visibility preview controls only pending persistence decision.
- P13: list Staff Reference, Designation, Signature configured indicator, Status; source M07/M08 and HR designation; no duplicate staff. SC-MD-009; private originals, authorized preview only.
- P14: no filter; Asia/Dhaka read-only; UI and document language independent of academic medium.
- P15: tabs draft/pending/history, change comparison, review/return/approve/apply, permitted export. Columns Version/Reference, Category, Change Summary, Submitted/Changed By, Changed Date & Time, Status, Approved By, Applied At, Action. SC-MD-010; remarks conditional policy later; no assumption that every change needs second reviewer.

## Filter / context / navigation controls
| ID | Control | Kind | Default | Pages |
|---|---|---|---|---|
| SC-FLT-001 | Search Keyword | List Filter | Empty | P03,P06 list,P08,P11,P13,P15 |
| SC-FLT-002 | Academic Year | Context Selector | Active year | P05,P06,P07 |
| SC-FLT-003 | Record Status | List Filter | All authorized states | P03,P06 list,P08,P11,P13,P15 |
| SC-FLT-004 | Calendar Month | View Navigation | Applicable month | P06 calendar |
| SC-FLT-005 | Holiday Type | List Filter | All | P06 list |
| SC-FLT-006 | Date Range | List Filter | All applicable dates | P06 list,P15 |
| SC-FLT-007 | Shift | Conditional Context | Configured default if applicable | P07 conditional |
| SC-FLT-008 | Applicable Class | List Filter | All | P08 conditional |
| SC-FLT-009 | Document Type | List Filter | All | P11 |
| SC-FLT-010 | Default Template | List Filter | All | P11 |
| SC-FLT-011 | Designation | List Filter | All | P13 conditional |
| SC-FLT-012 | Configuration Category | List Filter | All | P15 |
| SC-FLT-013 | Changed / Submitted By | List Filter | All authorized users | P15 |
Unlisted pages do not use a list filter. P06 month is calendar-only; list filters do not change full calendar totals. Context controls select configuration scope; they are not record search filters. Configuration inputs change settings only through validated save/apply.

## Filter rules
| ID | Rule |
|---|---|
| SC-FR-001 | Display only approved applicable filters. |
| SC-FR-002 | Filter changes do not mutate configuration. |
| SC-FR-003 | Year context defaults to active year. |
| SC-FR-004 | No active year: N/A and guidance. |
| SC-FR-005 | Archived year visible subject to permission. |
| SC-FR-006 | Shift context not applicable if no shift. |
| SC-FR-007 | Reset invalid dependent selections on context change. |
| SC-FR-008 | From date must not exceed To date. |
| SC-FR-009 | Holiday list date filter uses interval overlap. |
| SC-FR-010 | Search only approved columns. |
| SC-FR-011 | Reset does not change source records. |
| SC-FR-012 | Filter options institution- and permission-scoped. |
| SC-FR-013 | Status options follow source workflow. |
| SC-FR-014 | Reset pagination to first page after filter change. |
| SC-FR-015 | Empty results show empty state. |
| SC-FR-016 | Holiday list filters must not distort effective calendar calculation. |
| SC-FR-017 | Warn before changing context with unsaved changes. |
| SC-FR-018 | No fabricated dropdown options when source module unavailable. |

## 47 baseline field placement
| Page | IDs | Group |
|---|---|---|
| P02 | SC-001–009 | identity/contact/logo |
| P03 | SC-010–012 | year |
| P04 | SC-013–014 | medium |
| P05 | SC-015 | working days |
| P06 | SC-016–019 | holidays |
| P07 | SC-020–025 | shift/period/break |
| P09 | SC-026–030 | scale/class/grade |
| P10 | SC-031–033 | exam defaults |
| P12 | SC-034–040, SC-043 | template, signatory reference, default |
| P13 | SC-040–042 | signatory reference, signature, seal |
| P14 | SC-044–047 | localization |
| P01/P08/P11/P15 | context/workflow | non-baseline controls |
SC-040 shared reference, not duplicate data. Exact field types/defaults/requirements and extra inputs finalized in M04-04.

## Actions
| Page | Primary | Secondary |
|---|---|---|
| SC-P01 | Settings navigation | View summary |
| SC-P02 | Save changes | Edit/upload logo/cancel |
| SC-P03 | Add year | Edit/activate/archive |
| SC-P04 | Save mediums | Enable/disable/set default |
| SC-P05 | Save working days | Cancel |
| SC-P06 | Add holiday | Edit/cancel/calendar |
| SC-P07 | Save periods | Preview/validate |
| SC-P08 | Create scale | View/revise/assign |
| SC-P09 | Save draft | Add/remove row/validate |
| SC-P10 | Save exam defaults | Validate/cancel |
| SC-P11 | New template | Preview/edit/version view |
| SC-P12 | Save draft | Preview/set default/validate |
| SC-P13 | Assign/save signatory | Upload/preview/replace |
| SC-P14 | Save settings | Preview/cancel |
| SC-P15 | Approve & apply | Review/return/export |
Primary emerald, secondary blue, neutral white, review gold, destructive red, unavailable gray. Hide unauthorized actions; disable permitted actions when required source unavailable with reason. Backend authorization mandatory. Actual direct save/draft/approval policy M04-06.

## Dialog structures
| ID | Title | Content | Confirmation |
|---|---|---|---|
| SC-MD-001 | Logo Upload | File, preview, current logo | Upload/Replace |
| SC-MD-002 | Academic Year Form | Name, start, end | Save/Draft |
| SC-MD-003 | Activate Academic Year | Current/new year, impact | Confirm activation |
| SC-MD-004 | Archive Academic Year | Year, dependencies | Confirm archive |
| SC-MD-005 | Disable Medium | Medium, usage, impact | Confirm disable |
| SC-MD-006 | Holiday Form | Name, type, from, to | Save/Draft |
| SC-MD-007 | Cancel Holiday | Details, calendar impact | Confirm cancellation |
| SC-MD-008 | Grading Version History | Version, status, effective context | View details |
| SC-MD-009 | Signature/Seal Upload | Authorized reference, file, preview | Upload/Replace |
| SC-MD-010 | Approval Confirmation | Change summary, validation, remarks | Approve/Apply |
Reuse shared unsaved-change confirmation, not an eleventh M04 dialog. Save flow: edit → validate → dependencies → permission/workflow → transactional save or approved apply → refresh effective configuration → history. Draft save must not imply effective apply.

## Common states and responsive behavior
Loading, Empty, Not Configured, Validation Error, Restricted, Source Unavailable, Unsaved Changes, Saved/Applied (distinct messages for draft save and effective apply). Desktop 2-column forms, tablet adaptive 1–2, mobile 1 column; full-width long text; shared sidebar/drawer; wrapped/collapsible filters; scrollable grade/table rows; compact calendar; form/preview and comparison panels stack on mobile; responsive dialogs; preserve columns. No actual rendering tests.
Existing 15 HTML filenames and frontend/backend ownership in M04-02 remain unchanged; no new application files.

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-PST-001 | Overview load | Effective configuration |
| SC-PST-002 | School profile form | Applicable identity/contact fields |
| SC-PST-003 | Logo preview | Preview before save |
| SC-PST-004 | Year search | Matching year |
| SC-PST-005 | Year status filter | Applicable statuses only |
| SC-PST-006 | Activation dialog | Current/new year clear |
| SC-PST-007 | Medium disable | Dependency check and confirmation |
| SC-PST-008 | Default medium | Enabled options only |
| SC-PST-009 | Working days context | Selected year configuration |
| SC-PST-010 | Calendar/list | Same source |
| SC-PST-011 | Overlapping holiday | No double count |
| SC-PST-012 | Holiday list filter | Calendar total unaffected |
| SC-PST-013 | Optional shift | Inapplicable field hidden |
| SC-PST-014 | Break applicability | No break means related fields inapplicable |
| SC-PST-015 | Grade editor | Dynamic rows and validation |
| SC-PST-016 | Grading version | Used version not overwritten |
| SC-PST-017 | Template preview | Applicable branding/options |
| SC-PST-018 | Protected signature | No unauthorized access |
| SC-PST-019 | Unsaved configuration | Context-change warning |
| SC-PST-020 | Approval comparison | Previous/proposed distinct |
Prior 12 SC-PT criteria remain valid. No runtime tests executed.
Next M04-04 proposal only; do not mark approved until owner approval.
