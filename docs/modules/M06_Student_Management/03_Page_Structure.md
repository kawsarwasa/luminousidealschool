# M06 — Student Management: Page Structure & Filter Applicability
- M06-03 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ১১টি Page Structure, ৫৭টি Page Section, ১৯টি Filter/Context Control, ৩০টি Baseline Input Placement, ১২টি Dialog Structure, ২৪টি Filter ও Context Rule, ২৪টি Page Structure Acceptance Test, ৮টি Dependency Finding, Conditional Academic Filters, Common Page States, Data Security ও Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-03 Documentation Push করে যাচাই করো। এরপর M06-04 Input Specification-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Pages](02_Page_Inventory.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M05](../M05_User_Permission_Management/10_Final_Specification_V1.0.md).
- 11 pages, 57 sections, 19 filter/context controls, 30 baseline placements, 12 dialog structures, 24 rules, 24 planned tests, 8 findings, 11 common states. Preserve 40 functions, 4 navigation groups, 7 baseline DB designs. No new page, table or source code.

## Page sections
| ID | Section | Content |
|---|---|---|
| ST-P01-S01 | Header & Actions | Title, add student, import, report |
| ST-P01-S02 | Summary Cards | Total, active, inactive; exact calculations M06-05 |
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

## Page-specific behavior
P01: table columns student code, Bangla/English name, authorized thumbnail, selected year, medium, class, applicable section, roll, gender, profile status, enrollment status, authorized actions. No default birth registration/guardian phone/religion/address. Summary and matching counts distinguished; exact definitions M06-05. Filters only over authorized dataset.
P02: create/edit shared template. Authorized registration combines profile, guardian, initial enrollment, documents and status in one workflow. Edit retains permanent ID; existing enrollment read-only context, placement via P05; shared guardian edits and status use approved actions, not silent overwrite. Admission boundary M10/M11 as approved.
P03: shared header and student context across P04–07/P10, seven profile navigation views including M05 account link, not seven additional pages. No duplicate password or roles.
P04: guardian master name/occupation/contact distinct from student-specific relationship/primary/emergency. Shared update impact and authorization checked; no disclosure of other students.
P05: current and prior enrollment; new authorized enrollment, placement/roll changes with current context, effective date and dependency review; no rewrite of historical exam/result/marksheet. M27 owns promotion.
P06: M12 compulsory/group subjects derived, optional subject only when applicable; unavailable source distinct from empty/success. No master edits.
P07: type, file name, upload date, uploaded by, status and authorized actions if reliable; private metadata and download; preserve required replacement/archive history. Exact storage M06-08.
P08: received file vs validated structure vs preview vs committed import distinct; no student write from upload.
P09: preview/result modes same page. Valid/error/review-required row states distinguished; review not valid until resolved. Row filters do not alter batch validation; exact status and full-batch/valid-row policy M06-06. Commit only after current revalidation and authority.
P10: read-only academic/status/result views; M21 authorized results, source unavailable if not ready; no fake result. M22 owns marksheets.
P11: report-specific filters; preview tied to authorized dataset/filter snapshot; change invalidates stale preview; recheck authorization and current filters before export/print.

## Retained function mappings
| ID | Function | Page/responsibility |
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

## Filter/context controls
| ID | Control | Applicable pages |
|---|---|---|
| ST-FLT-001 | Student Search Keyword | P01/P11 |
| ST-FLT-002 | Academic Year | P01/P05/P10/P11 |
| ST-FLT-003 | Medium | P01/P11 |
| ST-FLT-004 | Class | P01/P11 |
| ST-FLT-005 | Section | P01/P11 |
| ST-FLT-006 | Shift | P01/P11 |
| ST-FLT-007 | Group | P01/P11 |
| ST-FLT-008 | Gender | P01/P11 |
| ST-FLT-009 | Student Profile Status | P01/P11 |
| ST-FLT-010 | Enrollment Status | P01/P11 |
| ST-FLT-011 | Selected Student Context | P02–P07/P10/P11 where applicable |
| ST-FLT-012 | Selected Enrollment Context | P05/P06/P10/P11 where applicable |
| ST-FLT-013 | Existing Guardian Lookup | P02/P04 |
| ST-FLT-014 | Import Batch Context | P09 |
| ST-FLT-015 | Import Row Validation State | P09 |
| ST-FLT-016 | Report Type | P11 |
| ST-FLT-017 | Effective Date Range | P10/P11 |
| ST-FLT-018 | Pagination | P01/P09/P10/P11 |
| ST-FLT-019 | Authorized Sorting | P01/P09/P10/P11 |
Context references are not all visible filters or DB columns. P01 list controls 001–010/018/019; P02 edit context 011 and guardian lookup 013; P03/P04/P07 student context 011, P04 lookup 013; P05 year/student/enrollment; P06 student/enrollment; P08 no list filter; P09 batch/row state/pagination/sort; P10 year/student/enrollment/date/pagination/sort as applicable; P11 report-specific subset. M04 year/medium and M12 valid class/section/shift/group drive dependencies; reset invalid children when parent changes. No hardcoded class-number rules. Optional dimensions not required if unconfigured. Profile active without selected-year enrollment does not mean active enrollment or automatic profile deactivation. Exact status, defaults, max page size/search/date limits M06-04/05/06.

## Baseline placements
| ID | Field and baseline applicability | Placement |
|---|---|---|
| ST-001 | Bangla name [text,R] | P02-S02 |
| ST-002 | English name [text,R] | P02-S02 |
| ST-003 | DOB [date,R] | P02-S02 |
| ST-004 | Birth registration [text,C] | P02-S02 |
| ST-005 | Gender [select,R] | P02-S02 |
| ST-006 | Blood group [select,O] | P02-S02 |
| ST-007 | Religion [select,O] | P02-S02 |
| ST-008 | Photo [image,O] | P02-S02 / MD-002 |
| ST-009 | Father name [text,C] | P02-S03 |
| ST-010 | Father occupation [text,O] | P02-S03 |
| ST-011 | Mother name [text,C] | P02-S03 |
| ST-012 | Mother occupation [text,O] | P02-S03 |
| ST-013 | Guardian phone [text,R] | P02-S03 / P04 |
| ST-014 | Present address [text,R] | P02-S04 |
| ST-015 | Permanent address [text,O] | P02-S04 |
| ST-016 | Class [FK,R] | P02-S05 / P05 |
| ST-017 | Section [FK,C] | P02-S05 / P05 |
| ST-018 | Academic year [FK,R] | P02-S05 / P05 |
| ST-019 | Admission date [date,R] | P02-S05 |
| ST-020 | Previous school [text,O] | P02-S02 |
| ST-021 | Guardian name [text,R] | P02-S03 / P04 |
| ST-022 | Guardian relationship [select,R] | P02-S03 / P04 |
| ST-023 | Emergency contact [text,O] | P02-S03 / P04 |
| ST-024 | Medium [FK,R] | P02-S05 / P05 |
| ST-025 | Shift [FK,C] | P02-S05 / P05 |
| ST-026 | Group [FK,C] | P02-S05 / P05 |
| ST-027 | Optional subject [FK,C] | P02-S05 / P06 |
| ST-028 | Roll [int,R/A] | P02-S05 / P05 |
| ST-029 | Documents [file,O] | P02-S06 / P07 |
| ST-030 | Student status [select,R,active] | P02-S07 / MD-010 |
Reuse same ID and authoritative validation across pages. Automatic information placement: permanent student ID P02 save result/P03 header; age P02/P03; account link P03-S05; compulsory subjects P02/P05/P06; import validation count P09-S02; created/updated timestamps authorized details. No new automatic ID approved here.

## Dialog structures
| ID | Dialog | Parent | Content/behavior |
|---|---|---|---|
| ST-MD-001 | Duplicate Student Review | P02/P09 | Proposed identity, authorized match, reason, review decision; no automatic merge |
| ST-MD-002 | Student Photo Upload/Replace | P02/P03 | Select, preview, validate, upload/replace photo |
| ST-MD-003 | Create or Link Guardian | P02/P04 | Existing lookup/selection, applicable details and relationship |
| ST-MD-004 | Edit Guardian & Relationship | P04 | Current/proposed master information, relationship and shared impact |
| ST-MD-005 | Primary Guardian & Emergency Contact | P04 | Selected relationship, emergency contact, designation |
| ST-MD-006 | Change Academic Placement | P05 | Current/proposed academic context, effective date, dependency impact |
| ST-MD-007 | Assign/Change Roll | P05 | Selected enrollment, allocation mode, proposed roll and validation |
| ST-MD-008 | Upload/Edit Student Document | P02/P07 | Type, file, metadata and replacement reference |
| ST-MD-009 | Remove/Archive Document Reference | P07 | Current document, dependency result, reason/confirmation |
| ST-MD-010 | Change Student Status | P01/P03/P05 | Profile/enrollment target, current/proposed status, effective date, reason/impact |
| ST-MD-011 | Confirm Student Import | P09 | Batch, validation summary, unresolved findings, confirmation/result |
| ST-MD-012 | Report Export Options | P01/P03/P10/P11 | Report type, authorized filter snapshot, format and confirmation |
All target/actor/current state and applicable revision/dependency checks revalidated on submission. Confirmation is not authorization. Duplicate review no automatic merge. Placement preview valid roll is not guarantee of commit.

## Common page states and security
Loading, Empty, No Match, Validation Error, Restricted, Source Unavailable, Invalid/Expired Context, Conflict, Unsaved Changes, Success (after commit), Processing Error. Institution → M05 authorized object/academic scope → page/action authority → search/filter → safe columns/report. No unauthorized existence disclosure via counts, search or reports. Exact registry STEP 00.07. No changes to M03 analytics, M05 accounts, M10/M11 admission, M12 master, M21/M22 results/marksheets or M27 promotion ownership.

## Filter and context rules
| ID | Requirement |
|---|---|
| ST-FR-001 | All queries start from trusted institution context |
| ST-FR-002 | M05 authorization before search/filter |
| ST-FR-003 | Search student ID, authorized name and roll |
| ST-FR-004 | Roll search considers academic context |
| ST-FR-005 | Default year from applicable M04 context |
| ST-FR-006 | Invalid academic year rejected |
| ST-FR-007 | Medium options follow authorized structure |
| ST-FR-008 | Class options valid for year/medium |
| ST-FR-009 | Section only applicable context |
| ST-FR-010 | Shift only configured context |
| ST-FR-011 | Group not hardcoded by class number |
| ST-FR-012 | Parent changes reset invalid child selection |
| ST-FR-013 | Profile and enrollment status separate |
| ST-FR-014 | Historical year selection never changes current enrollment |
| ST-FR-015 | Revalidate selected student each request |
| ST-FR-016 | Enrollment belongs to same authorized student |
| ST-FR-017 | Guardian lookup limited to authorized matching data |
| ST-FR-018 | Matching phone alone not identity |
| ST-FR-019 | Import batch scoped to institution/user authority |
| ST-FR-020 | Import row filter does not change validation state |
| ST-FR-021 | Only report-applicable filters |
| ST-FR-022 | Stable allowlisted pagination/sorting |
| ST-FR-023 | Filtered count, summary and export context explicit |
| ST-FR-024 | Missing source, zero records and unauthorized access distinct |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-PST-001 | Page coverage | 11 retained |
| ST-PST-002 | Section coverage | 57 mapped |
| ST-PST-003 | Function coverage | 40 retained |
| ST-PST-004 | Baseline input placement | 30 IDs placed |
| ST-PST-005 | Student search | Authorized matches |
| ST-PST-006 | Cross-school query | Denied |
| ST-PST-007 | Unauthorized academic scope | No unauthorized records |
| ST-PST-008 | Parent filter change | Invalid child reset |
| ST-PST-009 | No section configuration | Section filter not required |
| ST-PST-010 | No shift configuration | Shift filter not required |
| ST-PST-011 | No group configuration | Group filter not required |
| ST-PST-012 | Profile vs enrollment status | Distinct outcomes |
| ST-PST-013 | Historical year | Current enrollment unchanged |
| ST-PST-014 | Profile edit | Historical enrollment preserved |
| ST-PST-015 | Guardian context | Valid authorized link only |
| ST-PST-016 | Shared guardian edit | Impact reviewed |
| ST-PST-017 | Placement change | Invalid context/roll rejected |
| ST-PST-018 | Subject source missing | Unavailable not false success |
| ST-PST-019 | Private document | Unauthorized download denied |
| ST-PST-020 | Import row filter | Batch validation unchanged |
| ST-PST-021 | Invalid import context | Confirmation blocked |
| ST-PST-022 | Result history | Authorized read-only M21 |
| ST-PST-023 | Report filters | Authorized matching dataset |
| ST-PST-024 | Original design | Responsive branding retained |
38 cumulative planned tests (14+24); 0 executed; 10 project-wide design tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| ST-PSF-001 | Separate profile/enrollment status | M06-06/08 |
| ST-PSF-002 | Shared guardian master vs relationship | M06-04/06/08 |
| ST-PSF-003 | Same-year placement history | M06-06/08 |
| ST-PSF-004 | Optional academic dimensions/valid combinations | M12/M06-04 |
| ST-PSF-005 | Import batch/row lifecycle | M06-04/06/08 |
| ST-PSF-006 | Historical result publication access | M21/M25 |
| ST-PSF-007 | Private document metadata/retention | M06-04/06/08 |
| ST-PSF-008 | Summary/filtered/report context | M06-05 |
20 recorded findings including 12 previous, not distinct defects.

## Design and status
Full original CSS cascade authoritative, M05-09 reconciliation, #052E75/#084BA0/#E20B24/#FFCF00/#F4F6FA, white cards, #10192D/#566174, Segoe UI/Arial, original logo/sidebar/topbar/red-gold waves, responsive desktop/tablet/mobile drawer, stacked forms and usable tables. DP-001–015/DP-TC-001–010. Conceptual previews only, no live data or visual regression yet. M06-04 proposal authorized only. No implementation, source/asset edits, migration or runtime tests.
