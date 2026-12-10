# M06 — Student Management: Page Inventory
- M06-02 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ১১টি Page Inventory, ৪০টি Function-to-Page Mapping, ৪টি Navigation Group, ১২টি Modal/Drawer/Dialog, ১৪টি Page Acceptance Criteria, Student Profile-based Navigation, Proposed Routes, File Ownership, Cross-module Compatibility, Security ও Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-02 Documentation Push করে যাচাই করো। এরপর M06-03 Page Structure ও Filter Applicability-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04](../M04_School_Configuration/10_Final_Specification_V1.0.md), [M05](../M05_User_Permission_Management/10_Final_Specification_V1.0.md).
- 11 logical pages, 40 function mappings, 4 navigation groups, 12 dialogs, 14 acceptance criteria; 30 baseline inputs, 7 baseline table designs and 12 dependency findings retained. Single Basic package; Phase 04 implementation. No new tables or source changes.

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

## Page-level behavior
- P01 header Add Student, Bulk Import and authorized report; authorized total/active/inactive summary (sample only), filters year/medium/class/section/shift/group/gender/status as applicable; search ID/name/roll; list ID/name/class/section/roll/status, view/edit/status/authorized print actions, filtered count/pagination. Guardian contact not default list field. Exact calculation M06-05.
- P02 shared registration/edit: photo, Bangla/English names, DOB, birth registration, gender, blood group, religion, previous school, parents/occupations, guardian lookup/create/relationship/phone/emergency contact, addresses, initial year/medium/class/conditional section/shift/group, roll/admission date/optional subject, documents/status, save/cancel. One registration workflow without repeated input. Edit mode must not silently overwrite historical enrollment; approved placement workflow for changes. After M10/M11 readiness, new admission through owning workflow, direct register restricted to authorized existing student/migration. Exact field requirements M06-04.
- P03 stable ID, photo, status and current enrollment summary, overview/guardian/enrollment/subjects/documents/history/account navigation, authorized edit/status/print. Guardian information restricted. M05 owns account creation/link/provisioning/password/roles, no duplicate authentication.
- P04 authorized existing guardian lookup/link or create, name/occupation/contact, relationship, primary and emergency contact; distinguish shared master changes and relationship changes, show applicable impact on linked students without unauthorized disclosure.
- P05 current enrollment and prior enrollment summary, authorized new enrollment, placement and roll operations; valid M04/M12 context; check exam/result dependencies, preserve history; M27 owns bulk promotion.
- P06 enrollment-specific compulsory/group subjects derived from M12, applicable optional subject selection, validate before save; no M12 master editing.
- P07 private document metadata, upload/view/download/replace/archive, dependency checks and separate authority. No public document URL.
- P08 approved template and instructions, file selection/upload and file/structure validation; no student writes before validated preview and confirmation.
- P09 same logical page preview and result modes: authorized batch context, total/valid/error counts, row-level errors, duplicate review, error report, confirmation and committed result. Sample 100/92/8 only illustrative. All-or-nothing vs valid-row policy remains M06-06; no unvalidated writes or false success.
- P10 academic/status/result history, authorized M21 historical results; read-only, no recalculation or historical overwrite. M22 owns marksheet.
- P11 sample student register, class-wise list, individual profile, academic history; preview/PDF/Excel/print as authorized. Exact report IDs, filters, columns, layout and privacy M06-05.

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

## Security boundaries
| Page | Required authority category |
|---|---|
| ST-P01 | Authorized student list view |
| ST-P02 | Registration/edit authority |
| ST-P03 | Authorized object-level view |
| ST-P04 | Applicable sensitive data view/edit |
| ST-P05 | Enrollment view/create/change |
| ST-P06 | Subject view/assignment |
| ST-P07 | Private document-specific authority |
| ST-P08 | Import preparation |
| ST-P09 | Import review/confirmation |
| ST-P10 | Authorized historical record view |
| ST-P11 | Report-specific authority |
Exact registered action codes STEP 00.07. M05 institution/object/grant-specific scope and current authorization on every read/write/download/report. Never trust direct URL or client IDs; no unauthorized identity/contact/document disclosure. Shared guardian edits must not grant access to other students. Import batches institution- and authority-scoped; validate again before commit, no false success. Reports separate applicable generate/export/download/print authority. M03 DASH-P02/DASH-INT-005/DASH-EVT-004/005; M05 UP-INT-003/008/012, UP-EVT-013; M10/M11 canonical conversion, M27 promotion, M12 academic structure, M21 result ownership retained. No duplicate masters/events.

## Page acceptance criteria
| ID | Scenario | Expected |
|---|---|---|
| ST-PT-001 | Page inventory coverage | 11 logical pages |
| ST-PT-002 | Function mapping | 40 functions covered |
| ST-PT-003 | Dashboard navigation | 4 groups |
| ST-PT-004 | Create/edit | Shared editor, no duplicate profile |
| ST-PT-005 | Profile navigation | Selected student context retained |
| ST-PT-006 | Guardian management | Existing guardian link |
| ST-PT-007 | Academic enrollment | Valid year/context |
| ST-PT-008 | Subject management | Valid M12 subject |
| ST-PT-009 | Private documents | Unauthorized access blocked |
| ST-PT-010 | Bulk import | No commit without validation |
| ST-PT-011 | Status change | History and dependency impact retained |
| ST-PT-012 | Historical view | Prior enrollment/result preserved |
| ST-PT-013 | Account/admission integration | M05/M10/M11/M27 ownership retained |
| ST-PT-014 | Original design | Logo/color/typography/layout/responsive preserved |
Planned only, zero runtime tests.

## Original design and scope
Original index.html/dashboard.html/logo and full effective CSS cascade authoritative (M05-09). Navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, background #F4F6FA, ink #10192D, muted #566174, white cards, Segoe UI/Arial, responsive 12–15px, 16px cards, original sidebar/topbar/red-gold waves, mobile drawer/overlay; exact source selectors/overrides retained. DP-001–015 and DP-TC-001–010. No new theme. Conceptual previews and sample data not live. No attendance/fees/RFID/guardian portal/SMS/duplicate admission or promotion. M06-03 proposal authorized only; exact input rules, status/import policy, report register and DB mapping later. No code, migration or runtime test.
