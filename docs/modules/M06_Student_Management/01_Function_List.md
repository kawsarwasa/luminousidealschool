# M06 — Student Management: Function List
- M06-01 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M06-এর প্রস্তাবিত ৪০টি Function, ১২টি Dependency Finding, Permanent Student Identity, Guardian Relationship, Year-wise Academic Enrollment, Roll ও Subject Management, Bulk Excel Import, Historical Record Preservation, Student Account, Admission ও Promotion Integration, Data Security এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-01 Documentation Push করে যাচাই করো। এরপর M06-02 Page Inventory-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04](../M04_School_Configuration/10_Final_Specification_V1.0.md), [M05](../M05_User_Permission_Management/10_Final_Specification_V1.0.md).
- One Basic package; Phase 04 implementation; direct dependencies M04/M05/M12. 40 functions, 12 dependency findings, 30 retained baseline inputs, seven baseline table designs. No new table or column approved, no implementation.

## Function register
### Student Identity & Profile
| ID | Function | Responsibility |
|---|---|---|
| STF-001 | View & Search Students | Authorized list, search and filters |
| STF-002 | View Student Profile | Personal and academic information |
| STF-003 | Register Student | Authorized permanent profile creation; not admission approval |
| STF-004 | Edit Student Profile | Authorized personal data correction |
| STF-005 | Generate Unique Student ID | School-wise unique student code |
| STF-006 | Review Duplicate Student | Potential duplicate identity and birth registration review |
| STF-007 | Manage Student Photo | Upload, replace and authorized display |
| STF-008 | Calculate Student Age | DOB and explicit reference date |

### Guardian Management
| ID | Function | Responsibility |
|---|---|---|
| STF-009 | Create or Link Guardian | Create or reuse guardian master |
| STF-010 | Update Guardian Information | Name, occupation, contact |
| STF-011 | Manage Guardian Relationship | Father, mother or applicable relationship |
| STF-012 | Set Primary Guardian & Emergency Contact | Designate primary guardian and emergency contact |
| STF-013 | View Authorized Guardian Details | Permission-controlled details |

### Academic Enrollment
| ID | Function | Responsibility |
|---|---|---|
| STF-014 | View Current Enrollment | Current academic enrollment |
| STF-015 | Create Academic Enrollment | Valid academic year enrollment |
| STF-016 | Assign Academic Context | Year, medium, class, section, shift, group |
| STF-017 | Assign & Validate Roll | Manual/automatic allocation and uniqueness |
| STF-018 | Change Academic Placement | Authorized class/section/medium/shift/group change |
| STF-019 | Assign Compulsory Subjects | M12 valid subject combination |
| STF-020 | Assign Optional Subject | Applicable optional subject |
| STF-021 | Validate Academic Combination | Year/class/medium/group/subject compatibility |
| STF-022 | View Enrolled Subjects | Enrollment-specific subject list |

### Documents
| ID | Function | Responsibility |
|---|---|---|
| STF-023 | Upload Student Documents | Authorized private document upload |
| STF-024 | Manage Document Information | Type, replacement and reference |
| STF-025 | View & Download Documents | Authorized private access |
| STF-026 | Remove/Archive Document Reference | Dependency check and historical preservation |

### Bulk Excel Import
| ID | Function | Responsibility |
|---|---|---|
| STF-027 | Download Import Template | Approved Excel template |
| STF-028 | Upload Student Import File | Accept file and validate structure |
| STF-029 | Validate & Preview Import | Row-level validation, duplicates, academic combination |
| STF-030 | Review Import Errors | Row/column/error and correction guidance |
| STF-031 | Confirm Student Import | Authorized validated import |

### Status & History
| ID | Function | Responsibility |
|---|---|---|
| STF-032 | View Student Status | Profile and enrollment status |
| STF-033 | Change Student Status | Authorized transition and effective date |
| STF-034 | View Status Change History | Previous status, date, actor |
| STF-035 | View Academic History | Year-wise class, roll, section, subjects |
| STF-036 | View Result History | Authorized M21 historical results |

### Reports & Integration
| ID | Function | Responsibility |
|---|---|---|
| STF-037 | Print & Export Student Information | Authorized list/profile/academic PDF, Excel and print |
| STF-038 | Integrate Student Account | M05 account link and authorized provisioning |
| STF-039 | Integrate Admission & Promotion | M10/M11/M27 approved workflow coordination |
| STF-040 | Provide Student Data & Change Events | Authoritative data and events for consumers |

## Identity, guardians and history
One permanent student UUID/code, not a new profile per academic year. Year-specific enrollment holds class, roll, section and subjects; promotion creates next enrollment, preserves prior history and M05 account identity. Example S-001: 2027 VI-A roll 12, 2028 VII-B roll 8, 2029 VIII-A roll 3, one profile/three enrollments; illustrative only. STF-003 authorized registration of existing student/migration; after admission modules available, approved M10/M11 conversion is the admission creation path; no duplicate approval. Review duplicate birth registration and potential identity match; no blind merge. DOB not future, age derived as of explicit date. School-wise unique code. Shared guardian master linked to multiple students; do not equate identity by phone alone. Guardian relationship, primary and emergency contact; no guardian portal. Restrict personal/contact/document access via M05 object permissions.

## Academic context
One effective enrollment per year; preserve prior enrollment and same-year placement history; exact lifecycle and storage pending. M04 valid year/medium, M12 valid class/section/shift/group/subject; no duplicate masters. Kindergarten/primary/secondary/higher secondary, Bangla Version/English Version/English Medium, conditional section/shift/group/optional subject as configured, never hardcoded class-number rules. Manual/automatic positive integer roll, uniqueness within effective class-section/year context; concurrent allocation and reuse policy later. Compulsory/group/optional subjects validated from M12. Do not silently rewrite existing examination or published result dependencies. Distinguish profile status from enrollment status and M05 account eligibility. Exact status enum, transfer/withdrawal/graduation transitions and effective dates pending M06-06.

## Documents and import
Private shared media references; authorized upload/replace/view/download/archive subject to dependency/history, not public media. Retention pending. Bulk Excel template → upload/structure validation → row preview → row/column error review → authorized confirmation → transaction/audit/result. Validate required fields, DOB, duplicates, rolls, academic combinations before commit. Example 100 rows, 92 valid/8 errors illustrative. Full-batch versus valid-row policy, duplicate handling and idempotency pending M06-06/08. No arbitrary direct insert, no silent merge. PDF/Excel/print authorized datasets; no secret or unauthorized personal data.

## Integration boundaries
| Module | Integration |
|---|---|
| M03 | Student statistics, class distribution, recent admissions |
| M04 | Institution/year/medium validation |
| M05 | Account link, eligibility, object-level authorization |
| M07 | Authorized teaching assignment student access |
| M10/M11 | Canonical approved admission conversion, one student master |
| M12 | Academic structure and subjects |
| M14/M15 | Enrollment context for routines |
| M16 | Printable ID card student identity/photo/context |
| M20 | Eligible exam candidates/enrollment/subjects |
| M21/M22 | Result and marksheet historical identity/context |
| M23 | Admit card identity |
| M24 | Indirect candidate source via M20 |
| M25 | Own authorized profile and academic record |
| M26 | Authorized class/subject student lists |
| M27 | Approved promotion and new enrollment |
New enrollment updates relevant counts/eligibility context; placement change refreshes distribution and access, reviews exam dependencies; withdrawal reevaluates future eligibility without erasing history; promotion retains same identity/account. M03 DASH-INT-005, DASH-EVT-004/005; M05 UP-INT-003/008/012, UP-EVT-013 compatibility; exact canonical event names, contracts and 26-module matrix M06-07. Shared audit/outbox, atomic source changes and current authorization; no duplicate infrastructure, no automatic privileged account.

## Baseline inputs
| ID | Field and Master SRS type/applicability |
|---|---|
| ST-001 | Bangla name [text,R] |
| ST-002 | English name [text,R] |
| ST-003 | DOB [date,R] |
| ST-004 | Birth registration [text,C] |
| ST-005 | Gender [select,R] |
| ST-006 | Blood group [select,O] |
| ST-007 | Religion [select,O] |
| ST-008 | Photo [image,O] |
| ST-009 | Father name [text,C] |
| ST-010 | Father occupation [text,O] |
| ST-011 | Mother name [text,C] |
| ST-012 | Mother occupation [text,O] |
| ST-013 | Guardian phone [text,R] |
| ST-014 | Present address [text,R] |
| ST-015 | Permanent address [text,O] |
| ST-016 | Class [FK,R] |
| ST-017 | Section [FK,C] |
| ST-018 | Academic year [FK,R] |
| ST-019 | Admission date [date,R] |
| ST-020 | Previous school [text,O] |
| ST-021 | Guardian name [text,R] |
| ST-022 | Guardian relationship [select,R] |
| ST-023 | Emergency contact [text,O] |
| ST-024 | Medium [FK,R] |
| ST-025 | Shift [FK,C] |
| ST-026 | Group [FK,C] |
| ST-027 | Optional subject [FK,C] |
| ST-028 | Roll [int,R/A] |
| ST-029 | Documents [file,O] |
| ST-030 | Student status [select,R,active] |
R required, O optional, C conditional, A automatic. Exact validation and additional controls M06-04.

## Existing database design baseline
| Table | Responsibility |
|---|---|
| students | Permanent identity/profile |
| guardians | Guardian master |
| student_guardians | Student–guardian relationship |
| student_enrollments | Year-wise academic enrollment |
| student_subjects | Enrollment-specific subjects |
| student_documents | Private document reference |
| student_status_history | Historical status changes |
Review FK, cardinality, historical versioning, constraints and possible changes M06-08. No new DB object approved now.

## Dependency findings
| ID | Topic | Pending review |
|---|---|---|
| ST-DF-001 | Permanent Student ID | Generation format and concurrent uniqueness |
| ST-DF-002 | Duplicate Identity | Birth registration and profile review |
| ST-DF-003 | Guardian Relationship | Primary, shared guardian, emergency contact |
| ST-DF-004 | Academic Context | Year/medium/class/section/shift/group applicability |
| ST-DF-005 | Enrollment Lifecycle | One effective enrollment per year, same-year transfer history |
| ST-DF-006 | Roll Allocation | Manual/automatic allocation and reuse |
| ST-DF-007 | Subject Assignment | Compulsory, group-specific, optional |
| ST-DF-008 | Profile vs Enrollment Status | Transition, effective date, M05 eligibility |
| ST-DF-009 | Bulk Import | Duplicate handling, batch transaction, error policy |
| ST-DF-010 | Admission Account Provisioning | M05/M10/M11 canonical conversion/idempotency |
| ST-DF-011 | Document & Personal Data | Private access, retention, replacement, export |
| ST-DF-012 | Historical Academic Records | Exam, published result, promotion, shared events |
Design findings, not runtime defects.

## Scope and design protection
No attendance, fees/accounts, RFID, guardian portal, hostel/transport/canteen, SMS gateway. Exam/result calculation M20/M21; admission approval M10/M11; bulk promotion M27. Original Students sidebar and conceptual list/add/import/report navigation direction; actual page inventory pending M06-02. Existing index.html/dashboard.html and original logo, full effective CSS cascade (M05-09 reconciliation), navy/blue/red/gold, Segoe UI dashboard, original responsive shell/waves, DP-001–015 and DP-TC-001–010 binding. No theme changes. Examples conceptual, not real student records. No source edits, migration or runtime tests. M06-02 proposal authorized only.
