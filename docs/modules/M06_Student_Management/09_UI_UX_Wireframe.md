# M06 — Student Management: UI/UX Wireframe
- M06-09 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ১১টি UI/UX Wireframe, ৫৭টি Page Section, ৪টি Navigation Group, ৭টি Profile Navigation View, ১২টি Dialog, ৮৮টি Input/Control Placement, ৫৬টি Output Coverage, ২৬টি Reusable Component, ২৮টি UI/UX Rule, ৩৬টি Acceptance Test, ৮টি Consistency Finding, ১১টি Common State, Responsive Layout, Accessibility, Cross-module Compatibility এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-09 Documentation Push করে যাচাই করো। এরপর M06-10 Final Documentation তৈরি করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Pages](02_Page_Inventory.md), [Sections](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Business](06_Business_Rules.md), [Integration](07_Module_Integration.md), [Database](08_Database_Mapping.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M05 UI](../M05_User_Permission_Management/09_UI_UX_Wireframe.md).
- 11 page wireframes, 57 sections, 4 nav groups, 7 profile views, 12 dialogs, 88 input/control IDs, 56 outputs, 26 component mappings, 28 UX rules, 36 planned tests, 8 findings, 11 common states. Conceptual layout only; sample data and placeholder school icon not actual records or replacement logo. No new page/table/source code.

## Design baseline
Full effective CSS cascade authoritative; M05-09 approved reconciliation unchanged. dashboard.html blob 19da80880d74047c9958117703acfd209f2c9422, index.html 946ced8499c42c3c1997f8425d6eda00c6935c79, assets/school-logo.svg c7887d0a71ad204cb695ed2b0d72828adaa94dd2. Effective dashboard palette navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, bg #F4F6FA, white #FFFFFF, ink #10192D, muted #566174, border #E0E4EC; Segoe UI/Arial/sans-serif clamp(12px,.91vw,15px); shell radius20px, card16px; desktop sidebar clamp(212px,15.2vw,250px), intermediate 210px at1051–1350px, topbar clamp(61px,4.3vw,72px), active #E10B23, original gradients/waves/logo, <=720px 235px drawer/overlay, <=360px narrow override. Actual selector specificity/media overrides authoritative. No theme change or new font. DP-001–015/DP-TC-001–010.

## Navigation
Existing Students sidebar: Student List (P01/P03–P07/P10), Add Student (P02), Bulk Import (P08/P09), Student Reports (P11). No duplicate M03 analytics. Shared P03 header and seven views: Overview P03, Guardians P04, Enrollment P05, Subjects P06, Documents P07, History P10, Account M05. Validated student context reused; no new logical pages or separate password/role controls. Routes/templates per M06-02.

## Page wireframes
| ID | Page | Layout and interactions |
|---|---|---|
| ST-WF-001 | Student List & Search | Breadcrumb/header actions → four summary cards → search/conditional filters → full authorized table → row actions → matching count/sort/pagination. Desktop four cards; smaller screens wrap; compact preview not a reduced field contract. Distinct profile/enrollment statuses; no sensitive default columns. |
| ST-WF-002 | Student Registration & Editor | Shared create/edit header → personal information/photo and calculated age → parents/guardian lookup/create/link and designations → addresses/copy → initial academic context/roll/subjects → private documents → status → validate/save/cancel/review. Desktop 2–3 columns as space permits; mobile one. Section cards, not mandatory wizard. Edit code read-only; enrollment changes P05; admission-ready restrictions retained. |
| ST-WF-003 | Student Profile | Identity/photo/code/name/profile status and academic summary → seven navigation views → authorized personal overview → contextual guardian/enrollment/subject/document/history summaries → account link and edit/status/print. Account workflow M05 only; no repeated student selection. |
| ST-WF-004 | Guardian Management | Shared student header/navigation → linked guardian list → selected authorized master details → student-specific relationship/primary/emergency contact → separate master/relationship actions and impact feedback. Mask/restrict contacts; no unrelated linked student disclosure. |
| ST-WF-005 | Academic Enrollment Management | Shared student/year/enrollment context → current placement/status and dates → new enrollment/change placement/change roll/status actions → previous placements (including same-year versions) → dependency/validation feedback. Historical read-only; effective future state derived; M27 promotion owner. |
| ST-WF-006 | Student Subject Management | Shared student/enrollment context → compulsory/group subjects derived read-only → applicable optional selection → validate/save/cancel/impact. Missing source distinct from empty; no M12 master edit. |
| ST-WF-007 | Student Document Management | Shared student header/upload → private document table → selected metadata → authorized view/download/replace/archive and feedback. No raw URL; archive/replacement chain preserved. |
| ST-WF-008 | Bulk Student Import | Header/authorized context → approved versioned XLSX template download/instructions → file upload (10 MB, 2000 rows) → validate and handoff to P09; upload is not student creation. |
| ST-WF-009 | Import Preview & Result | Batch/file/actor context → total/valid/error/review-required counts → row preview → error/duplicate review → confirm/return → committed result or rollback/error report. All-or-nothing; confirm blocked if unresolved; sample 100=92+5+3, zero committed until commit. Same logical page for preview/result. |
| ST-WF-010 | Student History | Shared student and year/enrollment/date context → academic/status/result history (tabs/sections) → authorized export/print/feedback. M21 result read-only, missing source distinct; no rewriting old placement. |
| ST-WF-011 | Student Reports | Header/report selection → applicable filters → authorized preview (M04 branding, A4 portrait profile, landscape others) → PDF/Excel/print → processing/empty/error/completion. P11 RPT-001–004, P09 RPT-005. Filter change invalidates preview; current delivery permission checked. |

## Page section visual mapping
| Section ID | Section | Visual content |
|---|---|---|
| ST-P01-S01 | Header & Actions | Title, add student, import, report |
| ST-P01-S02 | Summary Cards | Total profiles, active profiles, non-active profiles, active selected-year enrollments (M06-05) |
| ST-P01-S03 | Search & Filter Bar | Authorized search and academic filters |
| ST-P01-S04 | Student Data Table | Authorized student records |
| ST-P01-S05 | Record Actions | View, edit, status, print |
| ST-P01-S06 | Pagination & Feedback | Matching count, sort, page navigation |
| ST-P02-S01 | Header & Editor Context | Create/edit and student context |
| ST-P02-S02 | Personal Information & Photo | ST-001–008, ST-020 |
| ST-P02-S03 | Parents & Guardian | ST-009–013, ST-021–023 |
| ST-P02-S04 | Address Information | ST-014/015 |
| ST-P02-S05 | Initial Academic Enrollment | ST-016–019, ST-024–028 |
| ST-P02-S06 | Documents | ST-029 |
| ST-P02-S07 | Student Status | ST-030 |
| ST-P02-S08 | Form Actions & Feedback | Validate, save, cancel, duplicate review |
| ST-P03-S01 | Student Identity Header | Photo, ID, name, status |
| ST-P03-S02 | Profile Navigation | Overview, guardians, enrollment, subjects, documents, history, account |
| ST-P03-S03 | Personal Overview | Authorized personal/address information |
| ST-P03-S04 | Contextual Summaries | Guardian/enrollment/subject/document/history summaries |
| ST-P03-S05 | Account & Profile Actions | M05 account context, edit, status, print, feedback |
| ST-P04-S01 | Student Context & Header | Selected student |
| ST-P04-S02 | Linked Guardian List | Current relationships |
| ST-P04-S03 | Guardian Details | Authorized master details |
| ST-P04-S04 | Relationship & Contact | Primary, relationship, emergency contact |
| ST-P04-S05 | Guardian Actions & Feedback | Create/link/edit and impact review |
| ST-P05-S01 | Student & Year Context | Student, academic year |
| ST-P05-S02 | Current Enrollment | Valid current context |
| ST-P05-S03 | Enrollment & Placement Actions | New enrollment, placement, roll |
| ST-P05-S04 | Previous Enrollments | Year-wise and applicable same-year history |
| ST-P05-S05 | Validation & Feedback | Dependency impact, conflict, success |
| ST-P06-S01 | Enrollment Context | Year, class, medium, group |
| ST-P06-S02 | Compulsory & Group Subjects | M12-derived list |
| ST-P06-S03 | Optional Subject Assignment | Applicable selection |
| ST-P06-S04 | Validation & Form Actions | Validate/save/dependency feedback |
| ST-P07-S01 | Student Context & Header | Identity and upload action |
| ST-P07-S02 | Document List | Type, name, date, status |
| ST-P07-S03 | Selected Document Details | Authorized private metadata |
| ST-P07-S04 | Document Actions & Feedback | View/download/replace/archive |
| ST-P08-S01 | Import Header & Context | Purpose and authorization |
| ST-P08-S02 | Template & Instructions | Excel template and columns |
| ST-P08-S03 | File Upload | File selection and validation |
| ST-P08-S04 | Validation Handoff | Validate/preview, errors and next step |
| ST-P09-S01 | Import Batch Context | File, batch reference, actor context |
| ST-P09-S02 | Validation Summary | Total, valid, error rows; review required distinct |
| ST-P09-S03 | Row Preview | Proposed data and validation state |
| ST-P09-S04 | Error & Duplicate Review | Row, field, reason, correction guidance |
| ST-P09-S05 | Confirmation Actions | Review/confirm/return to upload |
| ST-P09-S06 | Import Result & Feedback | Committed results, failure, error report |
| ST-P10-S01 | Student & History Context | Student, year/date |
| ST-P10-S02 | Academic History | Enrollment, class, section, roll, subjects |
| ST-P10-S03 | Status History | Previous/new status, effective date, actor |
| ST-P10-S04 | Result History | Authorized M21 results |
| ST-P10-S05 | History Actions & Feedback | Authorized print/export, missing source |
| ST-P11-S01 | Header & Report Selection | Applicable report type |
| ST-P11-S02 | Report Filters | Authorized academic/student context |
| ST-P11-S03 | Report Preview | Selected authorized dataset |
| ST-P11-S04 | Export & Print Actions | PDF, Excel, print |
| ST-P11-S05 | Report Feedback | Empty, processing, error, completion |

## Dialog wireframes
| ID | Name | Parent | Desktop / mobile | Content |
|---|---|---|---|---|
| ST-MD-001 | Duplicate Student Review | P02/P09 | Wide comparison / full-width | Proposed identity, authorized match, decision/reason; no automatic merge |
| ST-MD-002 | Photo Upload/Replace | P02/P03 | Upload / stacked | Current photo, choose file, validated preview; JPEG/PNG/WebP 5 MB |
| ST-MD-003 | Create or Link Guardian | P02/P04 | Wide form / full-width | Mode, lookup, applicable name/occupation/contact/relationship, designations |
| ST-MD-004 | Edit Guardian & Relationship | P04 | Wide comparison / full-width | Current/proposed data, change context, relationship, shared impact, reason/confirmation |
| ST-MD-005 | Primary & Emergency Contact | P04 | Standard / stacked | Selected relationship, primary/emergency designation, student-specific phone |
| ST-MD-006 | Change Academic Placement | P05 | Wide form / full-width | Current/target context, effective date, roll, reason/dependency impact |
| ST-MD-007 | Assign/Change Roll | P05 | Standard / stacked | Enrollment, manual/auto, proposed roll, validation/reason |
| ST-MD-008 | Upload/Edit Document | P02/P07 | Upload / stacked | Type, private file, replacement reference; PDF/JPEG/PNG 10 MB/file |
| ST-MD-009 | Archive Document | P07 | Confirmation / confirmation | Selected document, dependency, reason, confirmation |
| ST-MD-010 | Change Student Status | P01/P03/P05 | Impact review / full-width | Profile/enrollment target, current/proposed status, effective date, reason/impact |
| ST-MD-011 | Confirm Student Import | P09 | Confirmation / full-width summary | Batch, summary, unresolved findings, confirmation/revision; actual outcome |
| ST-MD-012 | Report Export Options | P01/P03/P10/P11 | Standard / stacked | Report type, filter snapshot, format, confirmation |
All dialogs revalidate actor, target, revision and dependencies. Confirmation not authority. Desktop modal/wide form per mapping; mobile stacked/full-width scrolling, keyboard focus containment/return, safe cancel. Conceptual previews not functional.

## Input placement
| Input ID | Primary UI placement (ST prefix implied) |
|---|---|
| ST-001 | P02-S02 |
| ST-002 | P02-S02 |
| ST-003 | P02-S02 |
| ST-004 | P02-S02 |
| ST-005 | P02-S02 |
| ST-006 | P02-S02 |
| ST-007 | P02-S02 |
| ST-008 | P02-S02 / MD-002 |
| ST-009 | P02-S03 |
| ST-010 | P02-S03 |
| ST-011 | P02-S03 |
| ST-012 | P02-S03 |
| ST-013 | P02-S03/P04 |
| ST-014 | P02-S04 |
| ST-015 | P02-S04 |
| ST-016 | P02-S05/P05 |
| ST-017 | P02-S05/P05 |
| ST-018 | P02-S05/P05 |
| ST-019 | P02-S05 |
| ST-020 | P02-S02 |
| ST-021 | P02-S03/P04 |
| ST-022 | P02-S03/P04 |
| ST-023 | P02-S03/P04 |
| ST-024 | P02-S05/P05 |
| ST-025 | P02-S05/P05 |
| ST-026 | P02-S05/P05 |
| ST-027 | P02-S05/P06 |
| ST-028 | P02-S05/P05 |
| ST-029 | P02-S06/P07 |
| ST-030 | P02-S07/MD-010 |
| ST-X-001 | P02-S03/MD-003 |
| ST-X-002 | P02-S03/MD-003/004 |
| ST-X-003 | P04-S04/MD-004/005 |
| ST-X-004 | P02-S03/MD-003/004 |
| ST-X-005 | P02-S03/MD-003–005 |
| ST-X-006 | P02-S03/MD-003–005 |
| ST-X-007 | P02-S04 |
| ST-X-008 | P02-S01 protected source |
| ST-X-009 | MD-001 |
| ST-X-010 | MD-001 |
| ST-X-011 | Applicable change/review dialogs |
| ST-X-012 | P05/MD-006/010 |
| ST-X-013 | P02-S05/MD-006/007 |
| ST-X-014 | MD-010 |
| ST-X-015 | MD-010/applicable enrollment |
| ST-X-016 | P02-S06/MD-008 |
| ST-X-017 | P07-S03/MD-008/009 |
| ST-X-018 | P08-S03 |
| ST-X-019 | P09-S03/S04/MD-001 |
| ST-X-020 | Applicable confirmation dialogs |
| ST-X-021 | MD-012/P11-S04 |
| ST-X-022 | P04-S05/MD-004 |
| ST-X-023 | P02-S02/P03-S03 |
| ST-FLT-001 | P01-S03/applicable P11-S02 |
| ST-FLT-002 | P01-S03/applicable P11-S02 |
| ST-FLT-003 | P01-S03/applicable P11-S02 |
| ST-FLT-004 | P01-S03/applicable P11-S02 |
| ST-FLT-005 | P01-S03/applicable P11-S02 |
| ST-FLT-006 | P01-S03/applicable P11-S02 |
| ST-FLT-007 | P01-S03/applicable P11-S02 |
| ST-FLT-008 | P01-S03/applicable P11-S02 |
| ST-FLT-009 | P01-S03/applicable P11-S02 |
| ST-FLT-010 | P01-S03/applicable P11-S02 |
| ST-FLT-011 | Shared student context |
| ST-FLT-012 | P05/P06/P10/P11 applicable enrollment |
| ST-FLT-013 | P02/P04 guardian lookup |
| ST-FLT-014 | P09-S01 |
| ST-FLT-015 | P09-S03/S04 |
| ST-FLT-016 | P11-S01 |
| ST-FLT-017 | P10-S01/P11-S02 |
| ST-FLT-018 | Applicable list pagination |
| ST-FLT-019 | Applicable sorting |
| ST-A-001 | Protected institution |
| ST-A-002 | Protected actor |
| ST-A-003 | Validated student reference |
| ST-A-004 | P02 save result/P03 header |
| ST-A-005 | P02/P03 calculated age |
| ST-A-006 | P02/P05/P06/P09 academic context |
| ST-A-007 | P02/P05/P06/P09 subject assignment |
| ST-A-008 | P03-S05 |
| ST-A-009 | P01/P03/P05/P10 status context |
| ST-A-010 | P08/P09 batch reference |
| ST-A-011 | P09-S02 |
| ST-A-012 | Protected revision guard |
| ST-A-013 | Authorized metadata |
| ST-A-014 | Authorized metadata |
| ST-A-015 | Protected admission/promotion ref |
| ST-A-016 | Applicable impact review |
Preserve page/dialog-specific input applicability:
## Page input mapping
ST prefix implied; FLT column IDs abbreviated; applicable dialogs inherit protected context.
| Page | Baseline/additional | Filter/context |
|---|---|---|
| ST-P01 | 030; status/export dialog inputs | 001–010/018/019 |
| ST-P02 | 001–030; X-001–013/016/020/023 applicable | 011/013 |
| ST-P03 | 008/030; X-011/012/014/015/020/021/023 | 011 |
| ST-P04 | 009–013/021–023; X-001–006/011/020/022 | 011/013 |
| ST-P05 | 016–018/024–026/028/030; X-011–015/020 | 002/011/012 |
| ST-P06 | 027; X-011/020 applicable | 011/012 |
| ST-P07 | 029; X-011/016/017/020 | 011 |
| ST-P08 | X-018 | Trusted context |
| ST-P09 | Baseline row values; X-009–011/019/020 | 014/015/018/019 |
| ST-P10 | X-021 and export dialog context | 002/011/012/017–019 |
| ST-P11 | X-020/021 | Report-specific subset |
A-001/002 all protected operations; A-003/004 P02/P03/contextual; A-005 P02/P03; A-006/007 P02/P05/P06/P09; A-008 P03-S05; A-009 P01/P03/P05/P10; A-010/011 P08/P09; A-012 writes/confirmation; A-013/014 authorized record details; A-015 shared conversion/promotion; A-016 applicable change/status/import review. P01/P03/P10 export fixed or authorized MD-012 report context, not additional page filter. Original 30 placements in M06-03 retained; editor edit mode does not change history. All page inputs operation-specific, not unconditional.

## Dialog input mapping
| ID | Dialog | Applicable inputs |
|---|---|---|
| ST-MD-001 | Duplicate Student Review | X-009/010/011/019/020 |
| ST-MD-002 | Student Photo Upload/Replace | 008 |
| ST-MD-003 | Create or Link Guardian | 013/021/022; X-001/002/004/005/006; FLT-013 |
| ST-MD-004 | Edit Guardian & Relationship | 013/021/022; X-002/003/004/011/020/022 |
| ST-MD-005 | Primary Guardian & Emergency Contact | 023; X-003/005/006 |
| ST-MD-006 | Change Academic Placement | 016–018/024–026/028; X-011/012/013/020 |
| ST-MD-007 | Assign/Change Roll | 028; X-013/011/020; FLT-012 |
| ST-MD-008 | Upload/Edit Student Document | 029; X-016/017 |
| ST-MD-009 | Remove/Archive Document Reference | X-017/011/020 |
| ST-MD-010 | Change Student Status | 030 or X-015; X-011/012/014/020 |
| ST-MD-011 | Confirm Student Import | FLT-014; X-020; A-011/012 |
| ST-MD-012 | Report Export Options | Applicable report context; X-020/021 |
Father/mother-specific inputs use same authoritative guardian name/occupation/relationship validation. Revalidate current actor/target/revision/dependencies; confirmation not authority.


## Page output traceability
| Page | Main | Associated outputs (ST prefix implied) |
|---|---|---|
| ST-P01 | ST-OUT-001 | SUM-001–005; TBL-001; AO-006/011; RPT-001/002; AO-016 on export |
| ST-P02 | ST-OUT-002 | AO-001–004/006–010/012/015 |
| ST-P03 | ST-OUT-003 | SUM-006–008; AO-001–003/005/006/011/012/015; RPT-003; AO-016 on export |
| ST-P04 | ST-OUT-004 | SUM-006; TBL-002; AO-009 |
| ST-P05 | ST-OUT-005 | TBL-003; AO-003/004/006/007/010/011 |
| ST-P06 | ST-OUT-006 | SUM-007; TBL-004; AO-004 |
| ST-P07 | ST-OUT-007 | SUM-008; TBL-005; AO-012/015 |
| ST-P08 | ST-OUT-008 | AO-013 |
| ST-P09 | ST-OUT-009 | SUM-009–012; TBL-006–008; AO-001/003/004/007/008/013/014/016; RPT-005 |
| ST-P10 | ST-OUT-010 | TBL-009–011; AO-006/015; RPT-004; AO-016 on export |
| ST-P11 | ST-OUT-011 | SUM-005; TBL-012; AO-016; RPT-001–004 |

## Dialog output mapping
| ID | Outputs (ST prefix implied) |
|---|---|
| ST-MD-001 | AO-008 |
| ST-MD-002 | AO-012 |
| ST-MD-003 | TBL-002; SUM-006; AO-009 |
| ST-MD-004 | TBL-002; AO-009 |
| ST-MD-005 | TBL-002; AO-009 |
| ST-MD-006 | AO-003/004/007/010 |
| ST-MD-007 | AO-007 |
| ST-MD-008 | TBL-005; AO-012 |
| ST-MD-009 | SUM-008; TBL-005; AO-012 |
| ST-MD-010 | AO-006/011; TBL-010 |
| ST-MD-011 | TBL-008; AO-013/014 |
| ST-MD-012 | Applicable RPT; AO-016 |
Preview, confirmation and committed result distinct; same output IDs reused.


All 56 distinct output IDs retained. Automatic protected context not editable/displayed unnecessarily; full authorized table columns remain accessible; sample preview columns abbreviated. No sensitive defaults.

## Reusable components
| ID | Component | Usage |
|---|---|---|
| ST-UI-001 | Dashboard Shell | All |
| ST-UI-002 | Sidebar Navigation | All |
| ST-UI-003 | Topbar | All |
| ST-UI-004 | Breadcrumb & Page Header | All |
| ST-UI-005 | Summary Metric Card | P01/P09 |
| ST-UI-006 | Student Identity Header | P03–P07/P10 |
| ST-UI-007 | Student Profile Navigation | P03–P07/P10 |
| ST-UI-008 | Form Section Card | P02 |
| ST-UI-009 | Validated Form Field | Applicable forms |
| ST-UI-010 | Search Input | Student/guardian lookup |
| ST-UI-011 | Dependent Academic Select | P02/P05/P11 |
| ST-UI-012 | Filter Bar | P01/P09/P10/P11 |
| ST-UI-013 | Responsive Data Table | Applicable tables |
| ST-UI-014 | Pagination & Sorting | List/history/report |
| ST-UI-015 | Authorized Action Menu | Record rows |
| ST-UI-016 | Status Indicator | Profile/enrollment/import |
| ST-UI-017 | Photo Upload & Preview | P02/P03 |
| ST-UI-018 | Guardian Lookup & Relationship | P02/P04 |
| ST-UI-019 | Roll Allocation Control | P02/P05 |
| ST-UI-020 | Subject Assignment List | P02/P05/P06 |
| ST-UI-021 | Private File Upload & Metadata | P02/P07/P08 |
| ST-UI-022 | Import Validation Summary | P09 |
| ST-UI-023 | Error & Duplicate Review Panel | P02/P09 |
| ST-UI-024 | Modal & Impact Confirmation | 12 dialogs |
| ST-UI-025 | Common State & Feedback Panel | All |
| ST-UI-026 | Report Preview & Export | P01/P03/P09/P10/P11 |
Reuse compatible M03–M05/shared components rather than duplicate; component mappings not mandatory new implementations.

## Responsive and accessibility
Desktop original sidebar, multi-column section cards, four metrics as space permits; intermediate compact sidebar; tablet reduced columns and wrapping filters; <=720px original mobile drawer/overlay, single-column forms, <=360px compact single-column cards. Table priority columns, horizontal scroll or authorized detail access; no approved data lost. Visible labels and required/conditional hints; text/icon error messages not color alone; keyboard navigation, focus visibility, dialog focus containment and return, scrollable mobile dialogs. No functional/browser screenshot or runtime accessibility verification.

## Common states
Loading; Empty; No Match; Validation Error; Restricted; Source Unavailable; Invalid/Expired Context; Conflict; Unsaved Changes; Success after commit; Processing Error. Distinguish preview and committed outcome, no unauthorized existence disclosure, no raw SQL/stack trace/private URL. Stale guard requires reload/review, not silent overwrite. Report filters change invalidates preview; delivery authorization rechecked. All-or-nothing import confirm disabled on blocking issues, backend revalidates. 

## UI/UX rules
| ID | Requirement |
|---|---|
| ST-UXR-001 | Original dashboard CSS cascade authoritative |
| ST-UXR-002 | Preserve logo/palette/typography/sidebar/topbar |
| ST-UXR-003 | Retain 11 logical pages and four nav groups |
| ST-UXR-004 | Retain seven profile views |
| ST-UXR-005 | Selected student identity clear on contextual pages |
| ST-UXR-006 | Shared registration/edit template |
| ST-UXR-007 | Logical form section cards |
| ST-UXR-008 | Required/optional/conditional fields clear |
| ST-UXR-009 | Automatic/read-only not editable |
| ST-UXR-010 | Only applicable academic dimensions required |
| ST-UXR-011 | Reset invalid child on parent change |
| ST-UXR-012 | Separate shared guardian and relationship actions |
| ST-UXR-013 | Separate profile and enrollment status labels |
| ST-UXR-014 | History read-only, authorized correction separate |
| ST-UXR-015 | No unnecessary sensitive default list columns |
| ST-UXR-016 | Separate profile summary and filtered count |
| ST-UXR-017 | Row actions/dialogs current authorization |
| ST-UXR-018 | Destructive/status target/reason/impact clear |
| ST-UXR-019 | No automatic merge UI |
| ST-UXR-020 | Invalid import confirmation disabled |
| ST-UXR-021 | Separate preview/processing/committed result |
| ST-UXR-022 | Report preview bound to filters |
| ST-UXR-023 | No raw private storage URL |
| ST-UXR-024 | Applicable unsaved changes warning |
| ST-UXR-025 | Keyboard navigation/focus/accessible labels |
| ST-UXR-026 | Dialog focus management/mobile scrolling |
| ST-UXR-027 | Responsive actions and data usable |
| ST-UXR-028 | Retain 88 inputs/56 outputs/prior rules |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-UXT-001 | Wireframes | 11 pages |
| ST-UXT-002 | Sections | 57 |
| ST-UXT-003 | Functions | 40 retained |
| ST-UXT-004 | Input placement | 88 mapped |
| ST-UXT-005 | Output placement | 56 mapped |
| ST-UXT-006 | Dialogs | 12 |
| ST-UXT-007 | Navigation | 4 groups |
| ST-UXT-008 | Profile views | 7 authorized |
| ST-UXT-009 | Palette | Preserved |
| ST-UXT-010 | Logo/sidebar | Preserved |
| ST-UXT-011 | Typography | Preserved |
| ST-UXT-012 | Desktop | No unintended overlap |
| ST-UXT-013 | Tablet | Usable forms/filters |
| ST-UXT-014 | Mobile drawer | Original behavior |
| ST-UXT-015 | Narrow mobile | Usable stacked layout |
| ST-UXT-016 | Required fields | Identified |
| ST-UXT-017 | Student ID | Read-only |
| ST-UXT-018 | Conditional dimensions | Correct visibility |
| ST-UXT-019 | Parent filter change | Invalid child reset |
| ST-UXT-020 | Guardian reuse | Repeated input avoided |
| ST-UXT-021 | Shared guardian edit | Impact indicated |
| ST-UXT-022 | Profile/enrollment status | Distinct |
| ST-UXT-023 | Historical placement | Read-only preserved |
| ST-UXT-024 | Unauthorized row action | Hidden; backend denied |
| ST-UXT-025 | Sensitive fields | Restricted |
| ST-UXT-026 | Private documents | Safe authorized action |
| ST-UXT-027 | Import error rows | Confirm disabled |
| ST-UXT-028 | Committed import | Actual outcome only |
| ST-UXT-029 | Stale revision | Conflict/reload guidance |
| ST-UXT-030 | Report filters changed | Stale preview invalidated |
| ST-UXT-031 | Empty vs unavailable | Distinct |
| ST-UXT-032 | Keyboard | Logical focus |
| ST-UXT-033 | Dialog keyboard | Contained/restored focus |
| ST-UXT-034 | Error feedback | Text/icon beyond color |
| ST-UXT-035 | Unsaved changes | Warning |
| ST-UXT-036 | Design regression | No unauthorized visual change |
256 cumulative planned tests (220+36), 302 rule IDs (274+28), 0 executed; 10 project-wide design tests separate.

## Consistency findings
| ID | Issue | Resolution |
|---|---|---|
| ST-UF-001 | Three vs four summary cards | M06-05 four approved cards |
| ST-UF-002 | Earlier import policy unresolved | M06-06 all-or-nothing |
| ST-UF-003 | Future effective enrollment | Derived display state, not new enum |
| ST-UF-004 | Guardian history/emergency | M06-08 relationship versions and emergency_phone |
| ST-UF-005 | Document metadata | M06-08 upload/replacement/archive mapping |
| ST-UF-006 | RFID naming | M16 printable ID only |
| ST-UF-007 | Compact vs full table | All authorized columns accessible |
| ST-UF-008 | Admission-ready registration | M10/M11 ownership and applicable action visibility |
84 cumulative finding/decision entries (76+8); not distinct bugs. All earlier approved rules and cross-module ownership retained. No new functionality, source/asset edits, migration, runtime or visual regression tests. M06-10 final proposal authorized only.
