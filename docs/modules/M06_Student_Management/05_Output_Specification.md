# M06 — Student Management: Output Specification
- M06-05 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ৫৬টি Output ID (১১টি Page Output, ১২টি Summary Indicator, ১২টি Data Table, ১৬টি Automatic Output ও ৫টি Report), Calculation Rules, Profile ও Enrollment Count Separation, Import Validation ও Committed Result, PDF/Excel/Print Specification, ১১টি Page ও ১২টি Dialog Output Mapping, Data Source Mapping, ৩২টি Output Rule, ৩০টি Acceptance Test, ১০টি Dependency Finding, Output Security, Cross-module Consistency এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-05 Documentation Push করে যাচাই করো। এরপর M06-06 Business Rules-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Pages](02_Page_Inventory.md), [Structure](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Master SRS](../../master/School_Management_Master_Plan.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04](../M04_School_Configuration/10_Final_Specification_V1.0.md), [M05](../M05_User_Permission_Management/10_Final_Specification_V1.0.md).
- 56 unique outputs (11+12+12+16+5); 11 page and 12 dialog mappings, 32 rules, 30 tests, 10 findings. Prior 40 functions, 57 sections, 88 input IDs retained. No new DB schema.

## Page outputs
| ID | Name | Page | Content |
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
P01 four proposed summary cards: total profiles, active profiles, non-active profiles, active selected-year enrollments. Distinct matching count. No default birth registration, guardian phone, religion, personal address. P02 success only after commit, show actual operation outcomes and final assigned code/roll; account link not assumed. P03 retain all seven approved navigation views, including subjects; safe M05 account status, no password. P04 restricted contacts, P05 historical effective context, P06 valid subjects, P07 private metadata, P08 upload not import success, P09 actual commit separate from preview, P10 historical M21 read-only, P11 authorized report.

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

## Authoritative sources and gaps
students: permanent identity/personal/profile status; guardians: authorized master/contact; student_guardians: relationship/designation; student_enrollments: year/effective placement; student_subjects: enrollment assignments; student_documents: private references; student_status_history: history; media_files: private file metadata; M04 year/branding/template; M05 account/authorization; M12 academic configuration; M21 result; import service: validation/outcome; critical_events: sanitized change history. No new schema approved.
| Output range (ST prefix implied) | Sources |
|---|---|
| OUT-001–003 | Student, guardian, enrollment, media, M05 |
| OUT-004–007 | Guardian/enrollment/subject/document sources |
| OUT-008–009 | Import service and committed records |
| OUT-010 | Enrollment/status history and M21 |
| OUT-011 | Report service/M04/M05 |
| SUM-001–003 | students |
| SUM-004 | student_enrollments and valid scope |
| SUM-005 | Authorized filtered dataset |
| SUM-006–008 | Relationships, subject assignments, documents |
| SUM-009–012 | Validated batch rows |
| TBL-001–005 | Existing seven M06 designs and shared sources |
| TBL-006–008 | Import preview and committed result |
| TBL-009–011 | Enrollment/status history and M21 |
| TBL-012 | Authorized report dataset |
| AO-001–007 | Generation, DOB, M12, M05, enrollment |
| AO-008–012 | Review/impact/media services |
| AO-013–014 | Import processing |
| AO-015–016 | Server metadata/report service |
| RPT-001–004 | Authorized student/academic sources |
| RPT-005 | Authorized import errors/review |
Import batch persistence, emergency contact, archive metadata, enrollment status and same-year history gaps M06-08.

## Cross-module compatibility
DASH-KPI-001 distinct selected-year student; 002 active enrollment; 003 approved inactive enrollment; 004/005 gender counts within authorized enrollment; 006 confirmed new admissions not promotion. DASH-INT-005, DASH-EVT-004/005 preserved. Never replace M03 year total with M06 permanent profile total. M05 identity/link/eligibility (UP-INT-003/008/012, UP-EVT-013); M10/11 canonical conversion; M12 valid context; M16 printable ID; M20 eligible candidates/subjects; M21 identity and enrollment; M22 history; M23 candidate identity; M24 indirect M20 candidate; M25 own authorized profile/published result; M26 grant-specific roster; M27 current enrollment and historical identity. No duplicate student master or events.

## Output states and security
All 11 common states retained. Never expose unauthorized existence through counts/cache/errors. Default list excludes DOB, birth registration, guardian phone, religion, blood group, address, documents; profile/report sensitive fields separately authorized and minimized, photo thumbnail authorized; documents separate access, never default embedded. No credentials, secrets, raw internal tokens. Current authorization and filter snapshot checked again on delivery; revocation blocks future access. No false success before commit. Original CSS cascade, DP-001–015/DP-TC-001–010, original logo/sidebar/topbar/typography/waves and responsive shared components retained.

## Output rules
| ID | Requirement |
|---|---|
| ST-OR-001 | Trusted institution context |
| ST-OR-002 | M05 authorization before output |
| ST-OR-003 | No duplicate join counts |
| ST-OR-004 | Separate profile/enrollment counts |
| ST-OR-005 | Enrollment count selected year and academic scope |
| ST-OR-006 | Separate profile summary and matching count |
| ST-OR-007 | Pagination does not change summary |
| ST-OR-008 | No inferred non-active status outside approved classification |
| ST-OR-009 | No fabricated class/roll for missing enrollment |
| ST-OR-010 | Permanent code stable |
| ST-OR-011 | Display age reference date |
| ST-OR-012 | No fabricated optional defaults |
| ST-OR-013 | Guardian master/relationship separate |
| ST-OR-014 | No unauthorized student disclosure in guardian impact |
| ST-OR-015 | Historical output uses historical context not current class/roll |
| ST-OR-016 | Valid enrollment-specific subjects |
| ST-OR-017 | No M06 result recalculation |
| ST-OR-018 | No public private-document URL |
| ST-OR-019 | Import count distinct data rows |
| ST-OR-020 | Mutually exclusive valid/error/review categories |
| ST-OR-021 | Import filter does not alter validation summary |
| ST-OR-022 | Preview not committed result |
| ST-OR-023 | No success before commit |
| ST-OR-024 | Incomplete dependency impact explicitly unavailable/partial |
| ST-OR-025 | Empty/no match/restricted/unavailable distinct |
| ST-OR-026 | Report authorized filtered dataset |
| ST-OR-027 | Separate applicable preview/generate/export/download/print authority |
| ST-OR-028 | Block stale report delivery after filter/authority change |
| ST-OR-029 | M04 approved branding and metadata |
| ST-OR-030 | Typed Excel and formula injection protection |
| ST-OR-031 | No sensitive data/internal token/secret leakage |
| ST-OR-032 | Original design and existing contracts retained |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-OT-001 | Page output coverage | 11 mapped |
| ST-OT-002 | Output register coverage | 56 retained |
| ST-OT-003 | Cross-school output | Denied |
| ST-OT-004 | Class-restricted user | Authorized students/counts only |
| ST-OT-005 | Multiple subjects | Count once |
| ST-OT-006 | Multiple guardians | Count once |
| ST-OT-007 | Active profile without enrollment | Separate profile/enrollment results |
| ST-OT-008 | Historical year | Correct historical roster |
| ST-OT-009 | Filtered search | Correct matching count |
| ST-OT-010 | Pagination change | Summary unaffected |
| ST-OT-011 | Missing academic context | Unavailable/not-enrolled distinct |
| ST-OT-012 | Automatic Student ID | Stable committed code |
| ST-OT-013 | Calculated age | Correct as-of date |
| ST-OT-014 | Blank optional data | No fabricated value |
| ST-OT-015 | Guardian contact restriction | Unauthorized field hidden |
| ST-OT-016 | Shared guardian impact | No unauthorized disclosure |
| ST-OT-017 | Historical placement | Previous context preserved |
| ST-OT-018 | Subject list | Correct enrollment-specific assignment |
| ST-OT-019 | Missing M21 | Source unavailable |
| ST-OT-020 | Unauthorized document download | Denied |
| ST-OT-021 | Multiple errors same row | One error row |
| ST-OT-022 | Unresolved duplicate | Not valid |
| ST-OT-023 | Import filter change | Batch summary unchanged |
| ST-OT-024 | Commit failure | No false created result |
| ST-OT-025 | Incomplete impact | Unavailable/partial indicated |
| ST-OT-026 | Report filters | Correct authorized dataset |
| ST-OT-027 | Revoked report authority | Download/print denied as applicable |
| ST-OT-028 | Excel phone/identity | Text preserved; formula injection prevented |
| ST-OT-029 | Bangla PDF and branding | Proper rendering/metadata |
| ST-OT-030 | M03 compatibility | Correct selected-year counts; promotion not new admission |
104 cumulative planned tests (14+24+36+30), 96 rule IDs (24+40+32), zero runtime tests; 10 project-wide design tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| ST-OF-001 | Profile/enrollment status exact classification | M06-06 |
| ST-OF-002 | Historical year/effective date/placement snapshot | M06-06/08 |
| ST-OF-003 | Authorized shared guardian impact | M06-06/07 |
| ST-OF-004 | Emergency contact authoritative output | M06-08 |
| ST-OF-005 | Document metadata/archive/replacement history | M06-08 |
| ST-OF-006 | Import outcome/count/batch persistence | M06-06/08 |
| ST-OF-007 | M21 published result/historical context | M21/M25 |
| ST-OF-008 | Report authority/retention/processing limit | M06-06/07, STEP 00.07 |
| ST-OF-009 | M04 template version/historical rendering | M06-07/implementation |
| ST-OF-010 | M03/M05/admission/promotion compatibility | M06-07/M10/M11/M27 |
40 recorded findings including previous 30; overlapping, not distinct runtime defects. Exact status, import transaction, report retention and snapshots/storage remain pending. M06-06 proposal authorized only. No source changes, migration or runtime test.
