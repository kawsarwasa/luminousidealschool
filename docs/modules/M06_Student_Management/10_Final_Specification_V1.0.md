# M06 — Student Management Final Specification V1.0
- ACCEPTED by owner 2026-12-10; Phase 00 M06-10; Master roadmap STEP 00.03 (M06–M13). Earlier checkpoints labelled STEP 00.02; this is a tracker label reconciliation, not a new roadmap or scope change. Single Basic package; implementation Phase 04. Requirements acceptance only.
- Owner acceptance: “M06 — Student Management Final Documentation V1.0 গ্রহণ করছি। সকল অনুমোদিত Specification, ১৬টি Consistency Reconciliation, ৩০২টি Rule ID, ২৫৬টি Planned Acceptance Test, Original Design Protection এবং Carry-forward Dependency Decisions বহাল রেখে M06-10 Final Documentation, Progress Tracker ও Change Log GitHub-এ Push করে যাচাই করো। M06-এর Documentation সম্পন্ন হিসেবে চিহ্নিত করো। এরপর M07 — Teacher Management-এর Function List দিয়ে কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- 40 functions, 11 pages, 57 sections, 4 navigation groups, 7 profile views, 12 dialogs, 88 inputs, 56 outputs, 302 rules, 12 business decisions, 26 other module mappings, 18 integration contracts/event families each, 14 shared event fields, 12 request/12 response fields, 10 statuses, 20 table designs (7 existing + 6 new + 7 shared), 15 added columns, 4 constraint changes, 32 constraints, 20 index candidates, 11 wireframes, 26 component mappings, 11 common states, 256 planned tests, 84 findings/decisions, 16 reconciliation entries. No new functionality.

## Normative source register
All nine checkpoint documents reread at c623bf9fe7fc1893229afab5991354b5d7ad79df. Detailed requirements, mappings, validations, constraints and tests remain normative. Latest expressly approved overlay takes precedence on affected provisions only. No silent deletion or replacement.
| Step | Source | Lines (split by newline) |
|---|---|---:|
| M06-01 | [01_Function_List.md](01_Function_List.md) | 171 |
| M06-02 | [02_Page_Inventory.md](02_Page_Inventory.md) | 146 |
| M06-03 | [03_Page_Structure.md](03_Page_Structure.md) | 276 |
| M06-04 | [04_Input_Specification.md](04_Input_Specification.md) | 275 |
| M06-05 | [05_Output_Specification.md](05_Output_Specification.md) | 241 |
| M06-06 | [06_Business_Rules.md](06_Business_Rules.md) | 286 |
| M06-07 | [07_Module_Integration.md](07_Module_Integration.md) | 348 |
| M06-08 | [08_Database_Mapping.md](08_Database_Mapping.md) | 428 |
| M06-09 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) | 390 |
Total 2561 source lines including final empty lines. [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [Master Prompt](../../master/School_AI_Master_Prompt.txt), [Roadmap](../../roadmap/README.md), [M05 Final](../M05_User_Permission_Management/10_Final_Specification_V1.0.md).

## Objective, scope and ownership
One permanent student identity, guardian master/relationship, academic enrollment/roll/subjects, private documents, validated Excel import, history/reports and integrations. Excluded attendance, RFID, fees/accounts, guardian portal, hostel/transport/canteen, online exam, SMS and duplicate admission/result/promotion. M04 institution/year/medium, M05 authorization/account, M12 academic context, M10/M11 admission, M20 examination, M21 result, M27 promotion own respective decisions. M06 provides canonical student records, not duplicate master or approval. Single Basic/27 modules. 

## Function-to-page mapping
| ID | Function | Assigned page/responsibility |
|---|---|---|
| STF-001 | View & Search Students | P01 |
| STF-002 | View Student Profile | P03 |
| STF-003 | Register Student | P02 |
| STF-004 | Edit Student Profile | P02 |
| STF-005 | Generate Unique Student ID | P02/P09 automatic |
| STF-006 | Review Duplicate Student | P02/P09 |
| STF-007 | Manage Student Photo | P02/P03 |
| STF-008 | Calculate Student Age | P02/P03 automatic |
| STF-009 | Create or Link Guardian | P02/P04 |
| STF-010 | Update Guardian Information | P04 |
| STF-011 | Manage Guardian Relationship | P02/P04 |
| STF-012 | Set Primary Guardian & Emergency Contact | P02/P04 |
| STF-013 | View Authorized Guardian Details | P03/P04 |
| STF-014 | View Current Enrollment | P03/P05 |
| STF-015 | Create Academic Enrollment | P02/P05 |
| STF-016 | Assign Academic Context | P02/P05 |
| STF-017 | Assign & Validate Roll | P02/P05/P09 |
| STF-018 | Change Academic Placement | P05 |
| STF-019 | Assign Compulsory Subjects | P02/P05/P06 automatic |
| STF-020 | Assign Optional Subject | P02/P06 |
| STF-021 | Validate Academic Combination | P02/P05/P06/P09 |
| STF-022 | View Enrolled Subjects | P03/P06 |
| STF-023 | Upload Student Documents | P02/P07 |
| STF-024 | Manage Document Information | P07 |
| STF-025 | View & Download Documents | P07 |
| STF-026 | Remove/Archive Document Reference | P07 |
| STF-027 | Download Import Template | P08 |
| STF-028 | Upload Student Import File | P08 |
| STF-029 | Validate & Preview Import | P09 |
| STF-030 | Review Import Errors | P09 |
| STF-031 | Confirm Student Import | P09 |
| STF-032 | View Student Status | P01/P03/P05 |
| STF-033 | Change Student Status | P01/P03/P05 |
| STF-034 | View Status Change History | P10 |
| STF-035 | View Academic History | P05/P10 |
| STF-036 | View Result History | P10 |
| STF-037 | Print & Export Student Information | P01/P03/P10/P11 |
| STF-038 | Integrate Student Account | P03 — M05 integration |
| STF-039 | Integrate Admission & Promotion | Shared backend — M10/M11/M27 |
| STF-040 | Provide Student Data & Change Events | Shared backend |
## Logical page inventory and proposed routes
Template paths relative to frontend/admin_dashboard/pages/students/. Routes are proposed, not live. <id> is validated student reference or import batch reference as applicable.
| ID | Page | Type | Route | Template | Purpose |
|---|---|---|---|---|---|
| ST-P01 | Student List & Search | Management | /admin/students/ | student_list.html | Authorized student summary, search/filter/table/row actions/pagination |
| ST-P02 | Student Registration & Editor | Create/Edit | /admin/students/new/ or /admin/students/<id>/edit/ | student_editor.html | Shared registration/edit template; identity, guardian, address, initial enrollment, documents/status |
| ST-P03 | Student Profile | Detail | /admin/students/<id>/ | student_profile.html | Shared profile header, overview, contextual navigation, safe account link |
| ST-P04 | Guardian Management | Contextual | /admin/students/<id>/guardians/ | guardian_management.html | Create/link/edit guardian and relationship, primary/emergency, authorized details |
| ST-P05 | Academic Enrollment Management | Contextual | /admin/students/<id>/enrollments/ | enrollment_management.html | Current and historical enrollment, valid creation/placement/roll |
| ST-P06 | Student Subject Management | Contextual | /admin/students/<id>/subjects/ | student_subjects.html | Enrollment-specific compulsory/group and optional assignment from M12 |
| ST-P07 | Student Document Management | Contextual | /admin/students/<id>/documents/ | student_documents.html | Private upload/edit/replace/view/download/archive |
| ST-P08 | Bulk Student Import | Workflow | /admin/students/import/ | bulk_import.html | Template download, file upload and validation handoff |
| ST-P09 | Import Preview & Result | Workflow | /admin/students/import/<id>/ | import_preview.html | Row preview/errors/duplicate review/confirmation/result in same page |
| ST-P10 | Student History | Contextual | /admin/students/<id>/history/ | student_history.html | Academic, status and authorized result history, read-only |
| ST-P11 | Student Reports | Reporting | /admin/students/reports/ | student_reports.html | Authorized preview/PDF/Excel/print; exact register M06-05 |

## Navigation
| Group | Associated pages |
|---|---|
| Student List | P01/P03–P07/P10 |
| Add Student | P02 |
| Bulk Import | P08/P09 |
| Student Reports | P11 |
Existing Students sidebar menu only; no extra landing page or duplicate analytics dashboard. DASH-P02 Student Overview remains M03 analytics; M06 owns student records, enrollment and history. P02 create/edit same logical page/template. P03 contextual profile navigation to P04/P05/P06/P07/P10 and authorized M05 account workflow; shared header and validated student context. Contextual pages not independent sidebar items.
## Modal, drawer and dialog inventory
| ID | Dialog | Parent | Purpose |
|---|---|---|---|
| ST-MD-001 | Duplicate Student Review | P02/P09 | Authorized matching records, identity review, no silent merge |
| ST-MD-002 | Student Photo Upload/Replace | P02/P03 | Authorized private photo, replace |
| ST-MD-003 | Create or Link Guardian | P02/P04 | Authorized lookup or create, relationship |
| ST-MD-004 | Edit Guardian & Relationship | P04 | Master vs relationship update, shared impact |
| ST-MD-005 | Primary Guardian & Emergency Contact | P04 | Applicable designation and contact |
| ST-MD-006 | Change Academic Placement | P05 | Current/proposed context, impact, historical preservation |
| ST-MD-007 | Assign/Change Roll | P05 | Context, manual/automatic roll, uniqueness |
| ST-MD-008 | Upload/Edit Student Document | P02/P07 | Type, file, replacement, private access |
| ST-MD-009 | Remove/Archive Document Reference | P07 | Dependency check, confirmation/history |
| ST-MD-010 | Change Student Status | P01/P03/P05 | Target/current/proposed status, effective date, reason/impact as applicable |
| ST-MD-011 | Confirm Student Import | P09 | Validated batch, current review/confirmation, result |
| ST-MD-012 | Report Export Options | P01/P03/P10/P11 | Authorized dataset, format and scope |
Duplicate review compares only authorized identity information, no automatic merge based on name/phone. Status dialog shows current/proposed state, effective date, policy-required reason, applicable eligibility/dependency impact and confirmation; exact transitions M06-06. Confirmation not authorization.

## Proposed file ownership
frontend/admin_dashboard/layouts/base.html shared; frontend/admin_dashboard/pages/students/ templates listed above. Candidate components under frontend/admin_dashboard/components/students/: profile_header.html, student_navigation.html, guardian_form.html, academic_context_fields.html, student_table.html, import_validation.html. Reuse existing shared form/filter/table/modal/pagination/report components, exact reusable register M06-09. backend/apps/students/ owns models.py, forms.py, views.py, urls.py, selectors.py, validators.py, permissions.py, services/, migrations/, tests/. No actual files or folders created.
## Section register (57)
| ID | Section | Content |
|---|---|---|
| ST-P01-S01 | Header & Actions | Title, add student, import, report |
| ST-P01-S02 | Summary Cards | Four approved M06-05 indicators: total/active/non-active profiles, active selected-year enrollments |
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
 
## Input register and validation
| ID | Field | Type | Applicability | Validation/default |
|---|---|---|---|---|
| ST-001 | Bangla name | Text | R | 200 chars; Unicode and valid name punctuation; nonblank |
| ST-002 | English name | Text | R | 200 chars; Unicode and valid name punctuation; nonblank |
| ST-003 | DOB | Date | R | Valid date <= local today |
| ST-004 | Birth registration | Text | C | 32 chars; preserve text; duplicate review; no invented value |
| ST-005 | Gender | Select | R | Approved value list |
| ST-006 | Blood group | Select | O | Valid ABO/Rh; no invented default |
| ST-007 | Religion | Text/select | O | 60 chars; no invented default |
| ST-008 | Photo | Image | O | Private validated JPEG/PNG/WebP, max 5 MB |
| ST-009 | Father name | Text | C | 200 chars; actual known/applicable relationship |
| ST-010 | Father occupation | Text | O | 120 chars |
| ST-011 | Mother name | Text | C | 200 chars; actual known/applicable relationship |
| ST-012 | Mother occupation | Text | O | 120 chars |
| ST-013 | Guardian phone | Text | R | 32 chars; valid contact, retain leading zero; reuse valid existing contact |
| ST-014 | Present address | Textarea | R | 2000 chars |
| ST-015 | Permanent address | Textarea | O | 2000 chars; optional copy |
| ST-016 | Class | FK select | R | M12 valid combination |
| ST-017 | Section | FK select | C | M12 applicable only |
| ST-018 | Academic year | FK select | R | M04 valid active default |
| ST-019 | Admission date | Date | R | Current local date only for authorized current registration; not before DOB; future policy-controlled; migration actual date |
| ST-020 | Previous school | Text | O | 200 chars |
| ST-021 | Guardian name | Text | R | 200 chars; required for new guardian; existing link reuses |
| ST-022 | Guardian relationship | Select | R | Approved list max 30 |
| ST-023 | Emergency contact | Text | O | Valid contact max 32; no shared phone overwrite |
| ST-024 | Medium | FK select | R | M04/M12; auto-select only one valid option |
| ST-025 | Shift | FK select | C | M12 applicable only |
| ST-026 | Group | FK select | C | M12 applicable only |
| ST-027 | Optional subject | FK select | C | M12 applicable valid choice |
| ST-028 | Roll | Integer | R/A | Positive integer; manual required or automatic at commit; approved range |
| ST-029 | Documents | File/collection | O | Private PDF/JPEG/PNG max 10 MB per file |
| ST-030 | Student profile status | Select | R | Active default subject to validation; exact enum M06-06 |
| ID | Field | Type | Applicability | Validation/default |
|---|---|---|---|---|
| ST-X-001 | Guardian Input Mode | Select/T | C | Create/link; no implicit creation |
| ST-X-002 | Existing Guardian Reference | FK | C | Authorized existing guardian |
| ST-X-003 | Student–Guardian Relationship Reference | FK | C | Selected authorized relationship |
| ST-X-004 | Guardian Occupation | Text | O | 120 chars |
| ST-X-005 | Primary Guardian Designation | Boolean | C | Explicit student-specific designation |
| ST-X-006 | Emergency Contact Designation | Boolean | C | Explicit student-specific designation |
| ST-X-007 | Same Address Control | Boolean/T | O | Unchecked; copy at save, no permanent synchronization |
| ST-X-008 | Registration Source Mode | Context/T | C | Trusted authorized registration/migration/conversion; not self-granted |
| ST-X-009 | Duplicate Candidate Reference | FK | C | Authorized review candidate |
| ST-X-010 | Duplicate Review Decision | Select | C | Unresolved until authorized review; exact dispositions M06-06 |
| ST-X-011 | Change/Review Reason | Textarea | C | 1000 chars; empty until required |
| ST-X-012 | Effective Date | Date | C | Current date only where policy permits |
| ST-X-013 | Roll Allocation Mode | Select/T | R/C | Configured mode or explicit manual/automatic |
| ST-X-014 | Status Change Target | Select/T | C | Explicit profile/enrollment target |
| ST-X-015 | Enrollment Status | Select | C | Active default for valid new enrollment subject to policy |
| ST-X-016 | Document Type | Select | C | Approved type max 40 |
| ST-X-017 | Selected Document Reference | FK | C | Authorized view/replace/archive |
| ST-X-018 | Excel Import File | File/T | R | XLSX max 10 MB; max 2000 data rows; only import |
| ST-X-019 | Import Row Reference | Reference/T | C | Specific batch row |
| ST-X-020 | Action Confirmation | Boolean/T | C | Unchecked; never grants authority |
| ST-X-021 | Report Output Format | Select/T | C | PDF/Excel/Print |
| ST-X-022 | Guardian Change Context | Select/T | C | Master/relationship |
| ST-X-023 | Age Reference Date | Date/T | C | Current local date or explicit report/admission date |
| ID | Filter/context | Type | Default/validation |
|---|---|---|---|
| ST-FLT-001 | Student Search | Text | Empty; max 200; code, authorized Bangla/English name, contextual roll |
| ST-FLT-002 | Academic Year | FK | Applicable active year; no guess if missing |
| ST-FLT-003 | Medium | FK | All authorized |
| ST-FLT-004 | Class | FK | All authorized |
| ST-FLT-005 | Section | FK | All applicable |
| ST-FLT-006 | Shift | FK | All applicable |
| ST-FLT-007 | Group | FK | All applicable |
| ST-FLT-008 | Gender | Select | All authorized |
| ST-FLT-009 | Profile Status | Select | All applicable |
| ST-FLT-010 | Enrollment Status | Select | All applicable |
| ST-FLT-011 | Student Context | FK/route | Validated target |
| ST-FLT-012 | Enrollment Context | FK/route | Validated same-student enrollment |
| ST-FLT-013 | Guardian Lookup | Search | Empty; max 200 |
| ST-FLT-014 | Import Batch Context | Reference | Validated batch |
| ST-FLT-015 | Import Row Validation State | Select | All rows |
| ST-FLT-016 | Report Type | Select | Applicable report |
| ST-FLT-017 | Effective Date Range | Date pair | No unnecessary restriction; from <= to |
| ST-FLT-018 | Pagination | Integer | Page 1, size 25; 10/25/50 max 50 |
| ST-FLT-019 | Sorting | Select | Allowlisted per page; stable tie-break |
| ID | Automatic control | Type | Source |
|---|---|---|---|
| ST-A-001 | Institution Context | UUID/RO | Trusted M04/M05 |
| ST-A-002 | Acting User Reference | UUID/RO | M05 actor |
| ST-A-003 | Student Internal ID | UUID/RO | Student master |
| ST-A-004 | Permanent Student Code | Text/RO | Generation service |
| ST-A-005 | Calculated Student Age | Derived/RO | DOB + reference date |
| ST-A-006 | Resolved Class-section Reference | UUID/RO | M12 valid combination |
| ST-A-007 | Compulsory/Group Subject Assignment | Derived/RO | M12 |
| ST-A-008 | Linked User Account Context | Derived/RO | M05 relationship |
| ST-A-009 | Current Profile/Enrollment Status Context | Derived/RO | Current authorized source |
| ST-A-010 | Import Batch Reference | UUID/RO | Import service |
| ST-A-011 | Import Validation Summary | Derived/RO | Validated batch rows |
| ST-A-012 | Revision/Conflict Guard | Protected/RO | Current record validation |
| ST-A-013 | Created At | Timestamp/RO | Server |
| ST-A-014 | Updated At | Timestamp/RO | Server |
| ST-A-015 | Canonical Conversion Reference | Reference/RO | Approved M10/M11/M27 workflow |
| ST-A-016 | Dependency Impact | Derived/RO | Owning module services |
All 88 input IDs and exact page/dialog placements, storage and validation rules remain in M06-03/04/08/09. No invented optional defaults. Default page size25, options10/25/50; stable sort and authorized search. No edit of protected automatic values.

## Output register
| ID | Page output | Page | Content |
|---|---|---|---|
| ST-OUT-001 | Student List & Summary | P01 | Authorized list, profile and year enrollment summaries, filtered matching count |
| ST-OUT-002 | Registration & Editor Result | P02 | Committed identity, guardian, enrollment, roll, subjects and applicable operation result |
| ST-OUT-003 | Complete Student Profile | P03 | Authorized personal/address and contextual summaries, account link |
| ST-OUT-004 | Guardian & Relationship Information | P04 | Master details and student-specific relationships, restricted contact |
| ST-OUT-005 | Academic Enrollment Information | P05 | Current and previous effective academic context and placement |
| ST-OUT-006 | Enrolled Subject Information | P06 | Enrollment-specific compulsory/group/optional subjects |
| ST-OUT-007 | Private Document Information | P07 | Safe metadata and authorized file actions |
| ST-OUT-008 | Import Template & File Validation | P08 | Versioned template, structure validation and safe batch reference |
| ST-OUT-009 | Import Preview & Committed Result | P09 | Row states, duplicate review, errors and actual outcome |
| ST-OUT-010 | Academic, Status & Result History | P10 | Historical placement, statuses and authorized M21 result |
| ST-OUT-011 | Student Report Preview & Export | P11 | Authorized report dataset, preview, generation/export/print result |
## Summary indicators
| ID | Name | Calculation |
|---|---|---|
| ST-SUM-001 | Total Authorized Profiles | Distinct authorized student IDs |
| ST-SUM-002 | Active Profiles | Distinct active authorized profiles |
| ST-SUM-003 | Non-active Profiles | Distinct approved non-active profiles |
| ST-SUM-004 | Active Year Enrollments | Distinct effective active student in selected year and authorized academic scope |
| ST-SUM-005 | Matching Record Count | Authorized dataset after applicable filters, before pagination; unit labeled |
| ST-SUM-006 | Linked Guardian Count | Distinct authorized linked guardian |
| ST-SUM-007 | Enrolled Subject Count | Distinct valid enrollment-specific subject |
| ST-SUM-008 | Current Document Count | Authorized effective document references |
| ST-SUM-009 | Total Import Rows | Actual nonblank data rows in validated batch |
| ST-SUM-010 | Valid Import Rows | Validated rows without unresolved issue |
| ST-SUM-011 | Error Import Rows | Rows with validation error |
| ST-SUM-012 | Review-required Rows | Unresolved review without higher-priority error |
Profile summary over authorized profile scope; temporary list filters/search/pagination do not redefine that base. Selected-year enrollment summary over authorized academic scope. Filtered matching count before pagination, unit explicit. No wider scope for teacher. M03 own approved filter behavior unchanged. Non-active uses approved status classification (M06-06); unknown not inferred. Direct enrollment count, not subtraction from profile count. Sample 850 profiles, 820 active, 30 non-active, 790 active enrollments, 120 filtered matches illustrative only. Joins across guardians/subjects/documents never multiply student count. Same student in two years counted once per year and once in permanent profile dataset.

## Data tables
| ID | Name | Page | Columns |
|---|---|---|---|
| ST-TBL-001 | Student List | P01 | Student code, Bangla/English name, authorized thumbnail, year, medium, class, applicable section, roll, gender, profile status, enrollment status, authorized actions |
| ST-TBL-002 | Linked Guardians | P04 | Name, relationship, occupation, authorized phone, primary/emergency designation, actions |
| ST-TBL-003 | Academic Enrollment Register | P05 | Year, medium, class, section, shift, group, roll, effective from/to, status, actions |
| ST-TBL-004 | Enrolled Subjects | P06 | Subject code/name, compulsory/group/optional type, enrollment context, actions |
| ST-TBL-005 | Student Document Register | P07 | Type, safe file name, uploaded date, uploaded by, effective status, authorized actions |
| ST-TBL-006 | Import Row Preview | P09 | Source row number, name, masked identity, academic context, proposed roll, validation state |
| ST-TBL-007 | Import Errors & Duplicate Review | P09 | Row, field, safe error code, reason, correction guidance, authorized candidate, review disposition |
| ST-TBL-008 | Committed Import Result | P09 | Source row, committed outcome, created/reused student code as applicable, safe failure reason |
| ST-TBL-009 | Academic History | P10 | Year, medium, class, section, shift, group, roll, subject context, effective period, status |
| ST-TBL-010 | Status History | P10 | Status target, old/new, effective date, authorized actor, safe reason |
| ST-TBL-011 | Result History | P10 | Year, examination, authorized result summary, publication state/date, result reference |
| ST-TBL-012 | Report Preview Dataset | P11 | Selected report authorized columns |
No enrollment vs not applicable vs source unavailable distinct. Reliable metadata only; uploaded-by, archive/replacement and historical placement storage pending. No raw private file URLs or sensitive preview/error values by default. No result calculation in M06.

## Import calculation
After full validation total = valid + error + review-required; mutually exclusive row categories, error precedence over unresolved review while preserving all findings in details. Multiple errors in one row count one error row. Filter does not alter batch summary. Before validation complete no false completed partition. Actual committed outcomes and final code/roll separate from proposed values; concurrency revalidation, never claim all rows created based on preview. Full-batch versus valid-row policy remains M06-06.

## Automatic outputs
| ID | Name | Source |
|---|---|---|
| ST-AO-001 | Permanent Student Code | A-004 |
| ST-AO-002 | Student Age as-of Date | A-005/X-023 |
| ST-AO-003 | Resolved Academic Context | A-006 |
| ST-AO-004 | Automatic Subject Assignment | A-007 |
| ST-AO-005 | Linked User Account Status | A-008/M05 |
| ST-AO-006 | Profile & Enrollment Status | A-009 |
| ST-AO-007 | Final Assigned Roll | Committed enrollment |
| ST-AO-008 | Duplicate Review Outcome | Authorized review service |
| ST-AO-009 | Guardian Change Impact | Guardian/link dependencies |
| ST-AO-010 | Academic Placement Impact | Enrollment/consumer dependencies |
| ST-AO-011 | Status Change Impact | Profile/enrollment/eligibility service |
| ST-AO-012 | Photo & Document Operation Result | Private media service |
| ST-AO-013 | Import Batch Reference & State | A-010/011 |
| ST-AO-014 | Committed Import Result | Persisted batch outcome |
| ST-AO-015 | Created/Updated Timestamps | A-013/014 |
| ST-AO-016 | Report Generation Result | Authorized report service |
ST prefix implied for A/X. Internal institution/actor, revision guard and canonical reference not public outputs. Impact preview shows applicable dependency review and source unavailable/impact not fully available if incomplete; no actual consumer success inferred from event dispatch. M06 changes may affect M03 distribution, M05 eligibility, M20 future candidates, M21 historical preservation, M25 permitted profile. Account provisioning result separate.

## Reports
All five PDF/Excel; authorized print where applicable. No extra page. RPT-005 P09 error report. Exact authority codes STEP 00.07.
| ID | Title | Page | PDF orientation | Filters | Content |
|---|---|---|---|---|---|
| ST-RPT-001 | Student Register | P01/P11 | A4 landscape | Search/year/medium/class/section/shift/group/gender/profile/enrollment status | Authorized list columns; no action or unnecessary sensitive fields |
| ST-RPT-002 | Class-wise Student List | P01/P11 | A4 landscape | Required year/class; applicable medium/section/shift/group/enrollment status | Class roster, student code/name, academic context, roll/status |
| ST-RPT-003 | Individual Student Profile | P03/P11 | A4 portrait | Selected student and authorized enrollment context | Authorized personal, academic, guardian fields; photo only if authorized |
| ST-RPT-004 | Student Academic History | P10/P11 | A4 landscape | Student, year, enrollment, applicable effective date range | Historical enrollments and applicable status history |
| ST-RPT-005 | Import Error Report | P09 | A4 landscape | Authorized batch and applicable error/review state | Row, field, safe error/reason and correction guidance |
M04 approved branding/template/version, original logo, school name/title, scope/filter summary, data-as-of and generated date/authorized actor, PDF page number and repeated headers, confidential authorized use, Bangla rendering. Excel typed numbers/dates/text (phone/identity as text), formula injection protection, metadata, no action column. No automatic signature/seal, no default private files embedded. Reauthorize generate/export/download/print; preview bound to filters and authorized dataset, invalidate on change/revocation. Size/retention processing policy pending. Sample report layouts are conceptual, not issued.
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


M06-05 report and column register binding; no unauthorized field exposure or duplicate counts. M04 logo/template/version, current authority, filter snapshot, PDF/Excel/print as applicable; A4 portrait profile, landscape other four. Temporary report artifact 24h expiry.

## Final business logic
Permanent UUID/code immutable; ST- prefix minimum six digits, max40, school-wise atomic sequence, no reuse; legacy valid unique code preserved, gaps allowed. Duplicate normalized nonblank registration blocks creation until authorized evidence-supported correction/review; no auto merge by phone/name. Derived age as-of date, Feb29 anniversary last day Feb in nonleap year per M06-06. 
Shared guardian master and student-specific relationship, exactly one effective primary and valid contact for active profile; shared master edits separately authorized, atomic replacement, emergency phone separate. 
Profile states active/inactive/withdrawn/transferred_out/graduated. Enrollment states active/inactive/completed/replaced/withdrawn/transferred_out/cancelled. Future-effective derived state; current M05 eligibility separate. Re-admission verified reuse, no old sessions restored; no profile hard-delete destroying history. 
One effective placement per student/year; inclusive start/exclusive end, preserve historical placement and subject assignments. No normal zero-duration placement. Authorized backdated correction/migration only; historical exam/result/issued snapshots protected. M04 year activation never auto-promotes. M27 approval creates new target enrollment with same identity/account; applicable completion/graduate no target. 
Manual roll 1..2147483647; automatic highest committed roll+1 within year-specific class_section; prior owner protected, same-owner reuse only after review; preview provisional; M20 exam roll separate. M12 subject combinations authoritative, no hardcoded classes or fabricated section. Capacity available=max(0,C-O-R), configured M12 capacity minus effective M06 occupancy and valid unconsumed M10/M11 reservation; consume reservation atomically on conversion, no double count. Missing source unavailable, zero capacity no seat; coordinated lock.
All-or-nothing XLSX 10 MB/2000 data rows, versioned template, validate/preview/review/confirm; total=valid+error+review after full validation, error precedence. Any blocking row blocks whole batch; revalidate revision/authority/identity/capacity/roll/subjects, commit all or rollback, idempotent retry. Private photo JPEG/PNG/WebP max5MB; documents PDF/JPEG/PNG max10MB/file; validated private storage, version/archive, no public URLs. 24h temporary staging/import/report expiry, permanent retention pending institutional policy.
Applicable profile/guardian/enrollment/roll/subjects/history and admission confirmation, audit/receipt/outbox atomic. Dispatch after commit, at-least-once delivery/idempotent effect; M05 account provisioning separate actual outcome. Current M05 grant-specific authorization, applicable eligibility revision coordinated, fail closed if security-critical dependency unavailable. No authorization from event/cache; no duplicate shared infrastructure.
## Business decisions (12)
| ID | Topic | Decision |
|---|---|---|
| ST-DEC-001 | Permanent Student Code | ST- prefix, school sequence, immutable |
| ST-DEC-002 | Duplicate Identity | Authorized review; no automatic merge |
| ST-DEC-003 | Guardian Management | Shared master and student-specific relationships |
| ST-DEC-004 | Profile Lifecycle | Five statuses |
| ST-DEC-005 | Enrollment Lifecycle | Seven statuses and effective dates |
| ST-DEC-006 | Same-year Transfer | Preserve old placement, new effective version |
| ST-DEC-007 | Roll & Capacity | Concurrent-safe allocation; historical roll protected |
| ST-DEC-008 | Subject Assignment | M12-derived compulsory/group/optional |
| ST-DEC-009 | Bulk Import | All-or-nothing, revalidation, idempotency |
| ST-DEC-010 | Private Files & Reports | Restricted access; temporary artifacts expire after 24 hours |
| ST-DEC-011 | Admission, Promotion & Accounts | Canonical workflows with separate ownership |
| ST-DEC-012 | Transactions, Authorization & History | Atomic changes, shared audit/outbox, current access and history |

## Integration register
## Module mappings
| Module | Name | Type | Responsibility |
|---|---|---|---|
| M01 | Public Website | Restricted/indirect | Approved public aggregates and admission/result links; no private students |
| M02 | CMS | Indirect | Approved aggregate content; no student master |
| M03 | Admin Dashboard | Direct | Student counts, distribution, enrollment, capacity |
| M04 | School Configuration | Direct | Year, medium, timezone, branding, dependency checks |
| M05 | User & Permission | Direct | Account link, authorization, eligibility, security revision |
| M07 | Teacher Management | Contextual | Authorized teaching-assignment roster |
| M08 | Employee Management | None | No direct student dependency |
| M09 | HR Management | None | No direct student dependency |
| M10 | Manual Admission | Direct | Approved conversion, profile/enrollment creation |
| M11 | Online Admission | Direct/shared | Same canonical conversion |
| M12 | Class & Subject | Direct | Structure, capacity, subject combinations |
| M13 | Curriculum & Syllabus | Indirect | Applicable curriculum from enrollment |
| M14 | Manual Class Routine | Indirect | Valid class context to published routine |
| M15 | Automatic Class Routine | Indirect | Published routine; no M06 solver input |
| M16 | Printable ID Card | Direct | Student code/name/photo/academic context; no RFID |
| M17 | Question Bank | None | No individual student data |
| M18 | Manual Question Paper | Indirect | M20 exam context only |
| M19 | Automatic Question Generator | Indirect | Approved M17/M18/M20 context |
| M20 | Examination | Direct | Eligible enrollment/subjects/candidate validation |
| M21 | Automatic Result | Direct | Historical identity/enrollment; M21 owns results |
| M22 | Marksheet | Direct | Authorized historical context |
| M23 | Admit Card | Direct | Student identity/M20 candidate |
| M24 | Automatic Seat Plan | Indirect via M20 | Approved candidate reference |
| M25 | Student Portal | Direct | Own authorized profile/subjects/history |
| M26 | Teacher Portal | Contextual | Grant-specific class/subject roster |
| M27 | Student Promotion | Direct | Source/target enrollment/history |

## Integration contracts
| ID | Contract | Direction | Principal data |
|---|---|---|---|
| ST-INT-001 | Institution & Academic Year Context | M04 → M06 | Institution/year ID, year lifecycle, medium, timezone |
| ST-INT-002 | Authentication & Authorization | M05 → M06 | Actor, authentication state, action, grant scope, authorization revision |
| ST-INT-003 | Student Identity & Profile | M06 → authorized consumers | Student UUID, permanent code, authorized identity fields, profile status |
| ST-INT-004 | Guardian & Relationship Context | M06 → authorized consumers | Guardian ref, relationship, authorized contact, primary/emergency designation |
| ST-INT-005 | Academic Structure & Capacity | M12 → M06 | Valid class-section, year, medium, optional dimensions, capacity, configuration state |
| ST-INT-006 | Enrollment & Historical Placement | M06 → consumers | Enrollment/student/year, roll, effective dates, status, previous placement |
| ST-INT-007 | Student Subject Assignment | M06 ↔ M12 | Enrollment, class-subject refs, classification, assignment result |
| ST-INT-008 | Student Statistics & Distribution | M06 → M03 | Distinct authorized student/enrollment counts, distribution, reference date, admission context |
| ST-INT-009 | Account Link & Student Eligibility | M06 ↔ M05 | Student, applicable eligibility, linked user, actual provisioning outcome |
| ST-INT-010 | Canonical Admission Conversion | M10/M11 ↔ M06 | Canonical conversion ref, approved application, student/enrollment result |
| ST-INT-011 | Promotion & Completion | M27 ↔ M06 | Approved promotion ref, source enrollment, target context, actual outcome |
| ST-INT-012 | Examination Eligibility & Dependency | M06 ↔ M20 | Student/enrollment/subject refs, exam eligibility, dependency result |
| ST-INT-013 | Result & Historical Academic Context | M06 ↔ M21 | Historical enrollment, authorized result/publication ref |
| ST-INT-014 | Printable Academic Documents | M06 → M16/M22/M23 | Authorized identity/photo, historical context, document ref |
| ST-INT-015 | Student & Teacher Portal Context | M06 → M25/M26 | Own student context or grant-specific roster |
| ST-INT-016 | Private Media & Document Service | M06 ↔ shared service | Validated private reference, metadata, lifecycle |
| ST-INT-017 | Report & Branding Context | M06 ↔ M04/M05 | Approved template/version, filters, safe dataset, delivery authority |
| ST-INT-018 | Audit, Event & Dependency Coordination | M06 ↔ shared services/consumers | Safe audit ref, envelope, correlation, dependency status |
## Event families
| ID | Canonical family | Producer | Consumer | Effect |
|---|---|---|---|---|
| ST-EVT-001 | StudentProfileCreated | M06 | M03/M05/M25 | Identity context available |
| ST-EVT-002 | StudentProfileUpdated | M06 | M16/M20/M25/M26 | Current authorized profile refresh |
| ST-EVT-003 | StudentGuardianRelationshipChanged | M06 | M06/M25 | Relationship context |
| ST-EVT-004 | GuardianMasterChanged | M06 | M06/M25 | Authorized shared guardian refresh |
| ST-EVT-005 | StudentEnrollmentChanged | M06 | M03/M05/M20/M25/M26 | Enrollment/capacity/roster/eligibility |
| ST-EVT-006 | StudentStatusChanged | M06 | M03/M05/M20/M25 | Status-dependent reevaluation |
| ST-EVT-007 | StudentRollChanged | M06 | M16/M20/M25/M26 | Academic roll context |
| ST-EVT-008 | StudentSubjectAssignmentChanged | M06 | M20/M25/M26 | Applicable subject context |
| ST-EVT-009 | StudentDocumentChanged | M06 | M06/M16/M25 | Document/photo metadata |
| ST-EVT-010 | StudentImportCommitted | M06 | M06/M03 | Committed batch outcome and aggregate refresh |
| ST-EVT-011 | StudentEligibilityChanged | M06 | M05 | Current eligibility; existing UP-EVT-013 |
| ST-EVT-012 | AcademicYearLifecycleChanged | M04 | M06 | Year context |
| ST-EVT-013 | AcademicMediumAvailabilityChanged | M04 | M06 | Enabled options |
| ST-EVT-014 | UserProfileLinkChanged | M05 | M06 | Account link context |
| ST-EVT-015 | UserAuthorizationChanged | M05 | M06 | Authorization/visibility |
| ST-EVT-016 | AcademicStructureChanged | M12 proposed | M06 | Combination/capacity recheck |
| ST-EVT-017 | AdmissionConfirmedOrReversed | M10/M11 proposed | M06/M03 | Canonical outcome reference |
| ST-EVT-018 | StudentPromotionAppliedOrCorrected | M27 proposed | M06/M03/M25 | Committed promotion outcome |
001–011 M06-originated, 012–018 inbound. M12/M10/M11/M27 names proposed, align later with existing DASH contracts; no duplicate canonical event, no cyclic reapplication. Batch and row events trigger reconciliation not additive double counts.

## Shared event envelope
| Field | Type | Responsibility |
|---|---|---|
| event_id | UUID | Unique event |
| event_type | Text | Registered canonical name |
| schema_version | Integer | Contract version |
| source_module | Text | Producer |
| institution_id | UUID | Trusted school |
| entity_type | Text | Entity category |
| entity_id | UUID | Authoritative entity ref |
| configuration_version | Nullable integer | M04 version only |
| academic_scope | Nullable object | Academic ref |
| changed_fields | Structured data | Safe changed-field identifiers |
| actor_id | Nullable UUID | Trusted actor |
| occurred_at | Timestamp | Actual occurrence |
| correlation_id | UUID | Related operation |
| change_reference | Nullable UUID | Authorized change ref |
Reuse SC-DB-021/022, UP-DB-020/021 event_outbox/event_deliveries, shared critical_events, UP-DB-015 authorization_revision, UP-DB-018 provisioning requests. event_id maps outbox.id and institution_id maps school_id. configuration_version M04 only, not student revision or authorization revision. No raw student name/registration/guardian phone/private URL/secret in envelope; authorized safe change reference and current/historical context refresh affected scopes. Example StudentEnrollmentChanged entity student_enrollment, academic_scope year/class_section, changed_fields class_section_id/roll_no/effective_from, correlation and change refs.
Authorize/revalidate sources/revision → coordinated locks → business records + audit + outbox → commit → dispatch → idempotent consumer processing. Rollback no committed effective event; delivery failure retry/reconcile, duplicate no repeated effect, out-of-order re-read current authorized source; at-least-once not exactly-once guarantee. Consumer failure does not undo valid committed source; show pending/retry separately. Security-critical source unavailable fail closed; delayed event never permits stale access. Applicable authorization-affecting changes coordinate M05 revision atomically.

## Request fields
| ID | Field | Type |
|---|---|---|
| ST-REQ-001 | Institution Context | Trusted UUID |
| ST-REQ-002 | Acting User/Service Identity | Trusted reference |
| ST-REQ-003 | Consumer/Source Module | Registered code |
| ST-REQ-004 | Integration Contract ID | Registered code |
| ST-REQ-005 | Requested Action | Registered action |
| ST-REQ-006 | Target Entity Type | Allowlisted type |
| ST-REQ-007 | Target Entity Reference | Applicable UUID/reference |
| ST-REQ-008 | Academic & Reference Date Context | Structured object |
| ST-REQ-009 | Trusted Authentication Context | Protected context |
| ST-REQ-010 | Approved Workflow & Operation Data | Applicable structured request |
| ST-REQ-011 | Expected Record Revision | Nullable revision |
| ST-REQ-012 | Correlation & Idempotency Reference | Structured reference |
Applicable protected internal request; client status does not prove authority/approval. Reuse M05 authentication.

## Response fields
| ID | Field | Type |
|---|---|---|
| ST-RES-001 | Integration Contract ID | Text |
| ST-RES-002 | Response Status | Registered status |
| ST-RES-003 | Authorization Decision | Allowed/Denied/Unavailable |
| ST-RES-004 | Authorized Data/Operation Result | Structured object |
| ST-RES-005 | Validated Institution Context | Authorized reference |
| ST-RES-006 | Applied Academic/Object Scope | Structured object |
| ST-RES-007 | Current Record & Authorization Revision | Applicable references |
| ST-RES-008 | Effective Business State | Safe structured state |
| ST-RES-009 | Data As Of | Timestamp/reference date |
| ST-RES-010 | Authorized Dependency Findings | Collection |
| ST-RES-011 | Safe Reason/Error Code | Nullable code |
| ST-RES-012 | Display Message | Safe text |
Authorization decision separate from service success; safe messages, no unauthorized existence disclosure.

## Integration statuses
| Status | Meaning |
|---|---|
| SUCCESS | Applicable operation successful; authorized empty collection permitted |
| DENIED | Insufficient current authority |
| INVALID_CONTEXT | Invalid institution/student/enrollment |
| AUTH_REQUIRED | Authentication required |
| SECURITY_STEP_REQUIRED | Applicable M05 security step |
| VALIDATION_FAILED | Business/dependency validation failed |
| CONFLICT | Record/revision changed |
| SOURCE_UNAVAILABLE | Required source unavailable |
| NOT_APPLICABLE | Contract not applicable |
| PROCESSING_ERROR | Operation failed |
Empty authorized collection SUCCESS; import pending/provisioning failed are separate business state, not new integration status.
## Dashboard and historical reference
DASH-KPI-001 distinct selected-year student; 002 effective active; 003 approved inactive; 004/005 scoped gender; 006 confirmed new admissions not promotion. Profile count separate, no duplicate join/batch counts. Reference dates: current institution-local date; explicit authorized historical as-of; completed-year roster applicable year-end; future planning explicit date and planned/effective distinction; M20 approved exam reference; issued result/document original snapshot. Year membership count not replaced by single-day roster. Historical status/effective period representation M06-08. Original M03 KPI definitions retained.

## Output traceability
| Output ID | ST-INT contract numbers |
|---|---|
| ST-OUT-001 | 002/003/006/008 |
| ST-OUT-002 | 001/002/003/004/005/006/007/010/018 |
| ST-OUT-003 | 002/003/004/006/007/009/013/016 |
| ST-OUT-004 | 002/004/018 |
| ST-OUT-005 | 001/002/005/006/012/018 |
| ST-OUT-006 | 002/006/007/012 |
| ST-OUT-007 | 002/003/016 |
| ST-OUT-008 | 002/003/005/016 |
| ST-OUT-009 | 002/003/004/005/006/007/018 |
| ST-OUT-010 | 002/006/013/018 |
| ST-OUT-011 | 002/003/006/017 |
| ST-SUM-001 | 002/003/008 |
| ST-SUM-002 | 002/003/008 |
| ST-SUM-003 | 002/003/008 |
| ST-SUM-004 | 002/006/008 |
| ST-SUM-005 | 002 + applicable dataset |
| ST-SUM-006 | 002/004 |
| ST-SUM-007 | 002/007 |
| ST-SUM-008 | 002/016 |
| ST-SUM-009 | 002/018 — import service |
| ST-SUM-010 | 002/018 — import service |
| ST-SUM-011 | 002/018 — import service |
| ST-SUM-012 | 002/018 — import service |
| ST-TBL-001 | 002/003/006 |
| ST-TBL-002 | 002/004 |
| ST-TBL-003 | 001/002/005/006 |
| ST-TBL-004 | 002/006/007 |
| ST-TBL-005 | 002/016 |
| ST-TBL-006 | 002/003/005/018 |
| ST-TBL-007 | 002/003/018 |
| ST-TBL-008 | 002/003/006/018 |
| ST-TBL-009 | 002/006/007 |
| ST-TBL-010 | 002/003/006/018 |
| ST-TBL-011 | 002/006/013 |
| ST-TBL-012 | 002/017 + selected dataset |
| ST-AO-001 | 003/010 |
| ST-AO-002 | 003 |
| ST-AO-003 | 001/005/006 |
| ST-AO-004 | 007 |
| ST-AO-005 | 009 |
| ST-AO-006 | 003/006/009 |
| ST-AO-007 | 005/006 |
| ST-AO-008 | 003/018 |
| ST-AO-009 | 004/018 |
| ST-AO-010 | 005/006/007/012/018 |
| ST-AO-011 | 003/006/009/012/018 |
| ST-AO-012 | 016 |
| ST-AO-013 | 002/018 |
| ST-AO-014 | 003/006/018 |
| ST-AO-015 | Applicable authoritative source |
| ST-AO-016 | 017 |
| ST-RPT-001 | 002/003/006/017 |
| ST-RPT-002 | 002/005/006/017 |
| ST-RPT-003 | 002/003/004/006/007/017 |
| ST-RPT-004 | 002/006/007/018/017 |
| ST-RPT-005 | 002/018/017 |
All protected outputs require INT-002 even if not repeated; sensitive media INT-016 and field authority as applicable.

## Existing contract compatibility
| Existing | M06 mapping |
|---|---|
| DASH-INT-005 | ST-INT-003/006/008 |
| DASH-EVT-004 | ST-EVT-005 |
| DASH-EVT-005 | ST-EVT-006 |
| DASH-EVT-012 | ST-EVT-017 applicable outcome |
| DASH-EVT-020 | ST-EVT-018 applicable outcome |
| SC-INT-002 | ST-INT-001 |
| SC-INT-003 | ST-INT-001/005 |
| SC-INT-008 | ST-INT-017 |
| SC-INT-010 | ST-INT-001/017 |
| SC-INT-015 | ST-INT-005/006/018 |
| SC-EVT-002 | ST-EVT-012 |
| SC-EVT-003 | ST-EVT-013 |
| UP-INT-003 | ST-INT-003/009 |
| UP-INT-004/005 | ST-INT-002 |
| UP-INT-008 | ST-INT-009 |
| UP-INT-010/011 | ST-INT-002/017 |
| UP-INT-012 | ST-INT-009/010 |
| UP-INT-013 | ST-INT-013/015 |
| UP-INT-015 | ST-INT-002/009/018 |
| UP-EVT-002 | ST-EVT-014 |
| UP-EVT-008 | ST-EVT-015 |
| UP-EVT-013 | ST-EVT-011 |
Prior IDs/meaning/ownership unchanged.

## Database architecture
## Common columns and tenant integrity
UUID application-generated PK id; school_id UUID required FK schools; created_at/updated_at TIMESTAMPTZ required default now(), updated by service; created_by/updated_by nullable users FK where applicable. Tenant-safe composite (school_id,id) unique target + composite FK or equivalent DB-enforced integrity. Not repeated in registry. All non-null unless marked nullable/conditional; default values per registry. Append-only historical rows protected. No duplicate shared tables.

## Database object registry
| ID | Table | Classification | Columns and purpose |
|---|---|---|---|
| ST-DB-001 | students | Existing + extend | student_code VARCHAR(40) required immutable; name_bn/name_en VARCHAR(200) required; date_of_birth DATE required; birth_registration_no VARCHAR(32) NULL; gender VARCHAR(20) required; blood_group VARCHAR(8) NULL; religion VARCHAR(60) NULL; photo_id UUID NULL FK media_files; present_address TEXT required; permanent_address TEXT NULL; admission_date DATE required; previous_school VARCHAR(200) NULL; status VARCHAR(20) default active; NEW revision BIGINT default 1 |
| ST-DB-002 | guardians | Existing + extend | name VARCHAR(200) required; occupation VARCHAR(120) NULL; phone VARCHAR(32) NULL; address TEXT NULL; NEW revision BIGINT default 1 |
| ST-DB-003 | student_guardians | Existing + extend | student_id UUID FK students; guardian_id UUID FK guardians; relationship VARCHAR(30); is_primary BOOLEAN default false; is_emergency_contact BOOLEAN default false; NEW emergency_phone VARCHAR(32) NULL; linked_at TIMESTAMPTZ required; unlinked_at TIMESTAMPTZ NULL |
| ST-DB-004 | student_enrollments | Existing + extend | student_id UUID FK students; class_section_id UUID FK class_sections; academic_year_id UUID FK academic_years; roll_no INTEGER required; status VARCHAR(20) default active; effective_from DATE required; effective_to DATE NULL; NEW previous_enrollment_id UUID NULL self-FK |
| ST-DB-005 | student_subjects | Existing + extend | enrollment_id UUID FK student_enrollments; class_subject_id UUID FK class_subjects; subject_type VARCHAR(20) required; NEW effective_from DATE required; effective_to DATE NULL; voided_at TIMESTAMPTZ NULL |
| ST-DB-006 | student_documents | Existing + extend | student_id UUID FK students; document_type VARCHAR(40); file_id UUID FK media_files; NEW supersedes_document_id UUID NULL self-FK; archived_at TIMESTAMPTZ NULL |
| ST-DB-007 | student_status_history | Existing + extend | student_id UUID FK students; old_status VARCHAR(20) NULL; new_status VARCHAR(20); effective_date DATE; changed_by UUID FK users required; NEW enrollment_id UUID NULL FK student_enrollments; reason VARCHAR(1000) conditional; change_revision BIGINT required; supersedes_history_id UUID NULL self-FK |
| ST-DB-008 | student_code_sequences | New | last_allocated NUMERIC(37,0) required default 0; unique school |
| ST-DB-009 | student_roll_reservations | New | class_section_id UUID FK class_sections; student_id UUID FK students; roll_no INTEGER; reserved_at TIMESTAMPTZ; unique school/class-section/roll |
| ST-DB-010 | student_identity_reviews | New | operation_reference UUID; source_module VARCHAR(12); candidate_student_id UUID conditional FK students; resolved_student_id UUID NULL FK students; match_type VARCHAR(30); decision VARCHAR(30) default pending; review_reason VARCHAR(1000) conditional; evidence_file_id UUID NULL FK media_files; input_fingerprint VARCHAR(128) protected; reviewed_by UUID NULL FK users; reviewed_at TIMESTAMPTZ NULL |
| ST-DB-011 | student_import_batches | New | source_file_id UUID NULL FK media_files; template_version VARCHAR(40); status VARCHAR(20) default uploaded; revision BIGINT default 1; total_rows INTEGER NULL until validated; validation_fingerprint VARCHAR(128) NULL protected; expires_at TIMESTAMPTZ; committed_at TIMESTAMPTZ NULL; confirmed_by UUID NULL FK users; safe_result_summary JSONB NULL |
| ST-DB-012 | student_import_rows | New | batch_id UUID FK student_import_batches; source_row_no INTEGER; staged_data JSONB NULL protected temporary; validation_state VARCHAR(20); validation_findings JSONB NULL sanitized; identity_review_id UUID NULL FK student_identity_reviews; committed_student_id UUID NULL FK students; committed_enrollment_id UUID NULL FK student_enrollments; committed_outcome VARCHAR(30) NULL; unique batch/row |
| ST-DB-013 | student_operation_receipts | New | source_module VARCHAR(12); operation_type VARCHAR(40); operation_reference UUID; request_fingerprint VARCHAR(128) protected; student_id UUID NULL FK students; enrollment_id UUID NULL FK student_enrollments; committed_at TIMESTAMPTZ; safe_result_summary JSONB; unique school/source/operation_type/reference |
| ST-DB-014 | media_files | Shared | Reuse private files/photos schema |
| ST-DB-015 | user_profiles | Shared | Reuse M05 account link UP-DB-002 |
| ST-DB-016 | school_security_policies | Shared | Reuse UP-DB-015 authorization_revision |
| ST-DB-017 | account_provisioning_requests | Shared | Reuse UP-DB-018 actual provisioning outcome |
| ST-DB-018 | critical_events | Shared | Reuse UP-DB-019 append-only sanitized audit |
| ST-DB-019 | event_outbox | Shared | Reuse SC-DB-021 / UP-DB-020 |
| ST-DB-020 | event_deliveries | Shared | Reuse SC-DB-022 / UP-DB-021 |
External references outside count: schools, users, academic_years, school_mediums, classes, class_sections, class_subjects, admission_applications, admission_enrollments, exam_candidates, promotion_records. Ownership per M06-07.

## ERD and relationship register
- schools 1:N M06-owned tables; students 1:N student_guardians, student_enrollments, student_documents, student_status_history, student_roll_reservations; guardians 1:N student_guardians; academic_years/class_sections 1:N student_enrollments; class_sections 1:N student_roll_reservations; student_enrollments 1:N student_subjects and conditional status_history; class_subjects 1:N student_subjects; media_files 1:N student_documents; student_import_batches 1:N student_import_rows; students 1:0..1 user_profiles.
- Self-FK predecessor enrollment, superseded document/history; candidate/resolved student and evidence refs in reviews; import row references review/student/enrollment; receipts optional student/enrollment refs. Code sequence school-wise service relation, not direct student FK. All exact FKs in registry.
```mermaid
erDiagram
    students ||--o{ student_guardians : links
    guardians ||--o{ student_guardians : shares
    students ||--o{ student_enrollments : has
    student_enrollments ||--o{ student_subjects : assigns
    students ||--o{ student_documents : owns
    students ||--o{ student_status_history : records
    student_enrollments o|--o{ student_status_history : targets
    students ||--o{ student_roll_reservations : owns
    class_sections ||--o{ student_roll_reservations : scopes
    academic_years ||--o{ student_enrollments : scopes
    class_sections ||--o{ student_enrollments : places
    class_subjects ||--o{ student_subjects : configures
    media_files ||--o{ student_documents : references
    student_import_batches ||--o{ student_import_rows : contains
    students ||--o| user_profiles : links
```
## Additional column register
| ID | Table | Column |
|---|---|---|
| ST-COL-001 | students | revision |
| ST-COL-002 | guardians | revision |
| ST-COL-003 | student_guardians | emergency_phone |
| ST-COL-004 | student_guardians | linked_at |
| ST-COL-005 | student_guardians | unlinked_at |
| ST-COL-006 | student_enrollments | previous_enrollment_id |
| ST-COL-007 | student_subjects | effective_from |
| ST-COL-008 | student_subjects | effective_to |
| ST-COL-009 | student_subjects | voided_at |
| ST-COL-010 | student_documents | supersedes_document_id |
| ST-COL-011 | student_documents | archived_at |
| ST-COL-012 | student_status_history | enrollment_id |
| ST-COL-013 | student_status_history | reason |
| ST-COL-014 | student_status_history | change_revision |
| ST-COL-015 | student_status_history | supersedes_history_id |

## Existing constraint definition changes
| ID | Original | Replacement |
|---|---|---|
| ST-CHG-001 | Unique student/guardian/relationship | Current uniqueness and historical interval protection |
| ST-CHG-002 | One active enrollment per student/year | Non-overlapping effective placement intervals |
| ST-CHG-003 | Unique active roll in class_section | Durable roll ownership and non-overlapping roll usage |
| ST-CHG-004 | Unique enrollment/class_subject | Non-overlapping subject assignment history |
PostgreSQL range/exclusion or equivalent DB enforced protection; exact extension and migration verification Phase 01. Not weaker integrity.
## Constraints
| ID | Requirement | Enforcement |
|---|---|---|
| ST-DC-001 | UUID PK | DB |
| ST-DC-002 | Valid school_id | DB |
| ST-DC-003 | Cross-school FK prohibited | Composite FK |
| ST-DC-004 | Unique school/student code | Unique |
| ST-DC-005 | Immutable code | Protected write/DB guard |
| ST-DC-006 | Normalized nonblank birth registration unique | Conditional unique; normalization pending |
| ST-DC-007 | Valid DOB/admission date | DB + service |
| ST-DC-008 | Approved profile status | Check |
| ST-DC-009 | Positive student/guardian revision | Check |
| ST-DC-010 | One code sequence per school | Unique |
| ST-DC-011 | Nonnegative sequence | Check |
| ST-DC-012 | Valid guardian reference | FK |
| ST-DC-013 | Unique current relationship | Partial unique |
| ST-DC-014 | Valid non-overlapping relationship period | Check/exclusion |
| ST-DC-015 | At most one current primary | Partial unique |
| ST-DC-016 | Active profile exactly one valid primary contact | Transaction-level |
| ST-DC-017 | Approved enrollment status | Check |
| ST-DC-018 | Valid effective period | Check |
| ST-DC-019 | No overlapping valid placement per student/year | Exclusion |
| ST-DC-020 | Year matches class-section | Composite FK/equivalent |
| ST-DC-021 | Predecessor same student/no cycle | DB + service |
| ST-DC-022 | Positive integer roll | Check |
| ST-DC-023 | Unique historical roll owner per class-section | Unique |
| ST-DC-024 | Enrollment roll matches reservation owner | Composite FK |
| ST-DC-025 | Non-overlapping effective roll use | Exclusion |
| ST-DC-026 | Valid subject assignment context | FK + service |
| ST-DC-027 | Valid non-overlapping subject period | Check/exclusion |
| ST-DC-028 | Replacement document same student/no cycle | DB + service |
| ST-DC-029 | Valid ordered append-only status history target | DB + service |
| ST-DC-030 | Unique import source row per batch | Unique |
| ST-DC-031 | Valid batch/row state and committed refs | Check + service |
| ST-DC-032 | Unique canonical committed receipt | Unique |
Capacity aggregate requires coordinated lock/service, not simple row check. All references current and tenant-safe; protect referenced history. 

## Index candidates
| ID | Table | Fields |
|---|---|---|
| ST-IDX-001 | students | school_id, student_code |
| ST-IDX-002 | students | school_id, status |
| ST-IDX-003 | students | school_id, normalized name search |
| ST-IDX-004 | students | school_id, normalized registration |
| ST-IDX-005 | students | school_id, admission_date |
| ST-IDX-006 | guardians | school_id, phone |
| ST-IDX-007 | student_guardians | school_id, student_id, unlinked_at |
| ST-IDX-008 | student_guardians | school_id, guardian_id, unlinked_at |
| ST-IDX-009 | student_enrollments | school_id, academic_year_id, status |
| ST-IDX-010 | student_enrollments | school_id, class_section_id, roll_no |
| ST-IDX-011 | student_enrollments | school_id, student_id, effective_from |
| ST-IDX-012 | student_enrollments | school_id, class_section_id, effective_from/to |
| ST-IDX-013 | student_subjects | enrollment_id, effective_from/to |
| ST-IDX-014 | student_subjects | class_subject_id, enrollment_id |
| ST-IDX-015 | student_documents | school_id, student_id, archived_at |
| ST-IDX-016 | student_status_history | student_id, enrollment_id, effective_date, change_revision |
| ST-IDX-017 | student_roll_reservations | school_id, class_section_id, roll_no |
| ST-IDX-018 | student_identity_reviews | school_id, operation_reference, decision |
| ST-IDX-019 | student_import_batches | school_id, status, expires_at |
| ST-IDX-020 | student_import_rows | batch_id, validation_state, source_row_no |
Reuse supporting unique/FK indexes where adequate; no unnecessary duplicate physical index; query plan, Unicode/Bangla name search and trigram compatibility to test.

## Transactions and revision
Authorize/current revisions, validate canonical operation and identity, lock affected sequence/student/guardian/academic context; validate capacity and reserve final roll; save profile/relationships/enrollment/subjects/history and applicable admission confirmation; audit/receipt/outbox same transaction; commit then dispatch, rollback no partial result. All-or-nothing import, safe failed state separately; no committed rows on failure. Deterministic cross-module lock order to finalize (M05 security guard, identity, guardian, sequence, class-section/capacity, roll uniqueness, batch, application, promotion reference); avoid deadlock, current checks under coordination. Student aggregate revision increases for applicable profile/enrollment/relationship/subject/status changes; guardian separate, batch separate, M05 authorization revision separate, M04 configuration version separate. Shared guardian stale guard must include guardian revision. Security-affecting change coordinates current M05 revision atomically, not reliant on eventual event. 
Private file binary outside DB; secure staged attach and cleanup/reconcile. Temporary upload/import/report expiry 24h; permanent identity/history/roll owner/issued document retention according to approved policy, not arbitrary deletion. Safe audit/event IDs and sanitized metadata; no passwords/raw secret/public URL. Shared media staging/scanning/delivery/cleanup Phase 01, no shared schema change.
13 M06-owned designs, 7 reused shared objects. Exact columns/FKs/ranges, input/output mappings, status/subject history, protected import/receipt persistence and migration sequence remain M06-08; no executable migration. Tenant-safe composite references, durable roll ownership, non-overlap, status history append-only, revision guard, atomic transactions, privacy and retention. Reuse shared media, user_profiles, school_security_policies, account_provisioning_requests, critical_events, event_outbox/event_deliveries. External module tables not included in count.

## UI/UX architecture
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
11 wireframes, 57 sections, 4 navigation groups, 7 profile views, 12 dialogs, 26 component mappings, 11 states. Full original CSS cascade authoritative; original assets and DP-001–015/DP-TC-001–010 preserved. Wireframes conceptual; not live pages, browser screenshots or functional verification.

## Consistency reconciliation (16 accepted)
| ID | Topic | Resolution |
|---|---|---|
| ST-CR-001 | Three vs four summary cards | M06-05 four approved indicators |
| ST-CR-002 | Profile vs enrollment count | Distinct separate calculations; M03 semantics retained |
| ST-CR-003 | Registration vs admission | M10/M11 canonical approval/conversion; authorized migration/existing registration only after readiness |
| ST-CR-004 | Permanent student ID | Stable UUID/code across years and classes |
| ST-CR-005 | Shared guardian vs relationship | Separate master and student-specific versions |
| ST-CR-006 | Profile/enrollment/account status | Three separate states |
| ST-CR-007 | Same-year enrollment | Non-overlapping effective periods and history |
| ST-CR-008 | Active vs historical roll | Durable historical ownership |
| ST-CR-009 | Current vs historical subjects | Enrollment-specific effective assignments |
| ST-CR-010 | Document metadata | M06-08 replacement/archive refs |
| ST-CR-011 | Excel import | All-or-nothing approved transaction |
| ST-CR-012 | Preview vs actual result | No success before commit |
| ST-CR-013 | Existing events | Canonical events and shared infrastructure |
| ST-CR-014 | Historical/future-effective display | Resolve by effective date; no new enum |
| ST-CR-015 | Compact UI vs full register | All authorized data accessible |
| ST-CR-016 | RFID and original design | Printable ID only; full original CSS cascade authoritative |
Verification: identical 40 function ID sets M06-01/02/03; 57 section IDs M06-03/09; 12 dialog IDs M06-02/03/04/05/09; 88 input IDs M06-04/08/09; 56 output IDs M06-05/07/08; M06-09 exact page/dialog output mapping from M06-05. Seven master tables retained/extended. M04/M05 canonical event names and M03 KPI/event mapping checked. Documentation coverage only, not runtime proof.

## Rules, tests and findings
| Register | Rule IDs | Planned tests | Finding/decision entries |
|---|---:|---:|---:|
| Function list | 0 | 0 | 12 |
| Page inventory | 0 | 14 | 0 |
| Page structure | 24 | 24 | 8 |
| Inputs | 40 | 36 | 10 |
| Outputs | 32 | 30 | 10 |
| Business | 110 | 40 | 12 |
| Integration | 32 | 36 | 12 |
| Database | 36 | 40 | 12 |
| UI/UX | 28 | 36 | 8 |
| Total | 302 | 256 | 84 |
All exact rule/test/finding IDs and descriptions in normative source files remain binding. 12 business decisions, 32 constraints, 20 index candidates, 16 final reconciliations and 10 project-wide design tests separate; not double-counted. 84 entries overlapping, not distinct defects. Runtime tests executed 0; no pass rate. Functional, DB, concurrency, integration, authorization, privacy, responsive, accessibility and visual regression tests mandatory before software acceptance.

## Carry-forward dependency register
| Topic | Responsible stage |
|---|---|
| Gender/relationship value lists and birth registration normalization/format | STEP 00.06 |
| Exact permission action registry | STEP 00.07 |
| PostgreSQL exclusion/constraint implementation and deterministic lock order | Phase 01/implementation |
| Private media staging/scanning/cleanup | Phase 01 |
| Admission reservation lifecycle and conversion | M10/M11 |
| Academic capacity/class-subject coordination | M12 |
| ID card historical snapshot | M16 |
| Exam eligibility/historical candidate and result snapshot | M20/M21 |
| Issued marksheet/admit snapshots | M22/M23 |
| Portal visibility | M25/M26 |
| Promotion batch transaction | M27 |
| Permanent retention/disposal | Approved institutional policy |
Future module event names, exact consumer registry, historical KPI/reference-date edge cases and historical correction/revision implementation retained per earlier findings. No guessed constraints or future schema.

## Implementation sequence
Original Master roadmap only. Core Django/PostgreSQL custom user before first migration; M04/M05 foundation; M12 academic foundation; Phase 04 M06 database/business services/UI; dependent admission/exam/portal/promotion integration at respective stages; testing and implementation acceptance. M05 student FK staged migration as applicable. No source, migration, runtime or visual regression changes in this checkpoint. M06 10/10 accepted; M07-01 proposal authorized only.
