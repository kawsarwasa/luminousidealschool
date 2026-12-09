# M03 — Admin Dashboard
## Final Specification V1.0

**Project:** Luminous Ideal School — School & College Management System  
**Roadmap:** Phase 00 / STEP 00.02 / M03-10  
**Date:** 2026-12-09  
**Status:** Consolidated final documentation for owner acceptance; implementation not started.  
**Baseline:** Master SRS V3.0, Master Database Design V1.0, AI Development Master Prompt; accepted M01 and M02 final specifications; owner-approved M03 revisions through M03-09.

## 1. Scope, precedence and implementation gate

One Basic package; 27 modules overall. M03 is the permission-aware administrative summary, not a second system for editing source records. Reuse PostgreSQL source tables and shared services; modular monolith, with optional Redis caching where justified. No new permanent M03 table is approved. No attendance, RFID analytics, fees, accounts, payroll, library, inventory, scholarship, transport, hostel, canteen, SMS or online payment statistics. M16 is Printable ID Card Generator; navigation only, no new card statistics. No separate reporting module.

This is an approved-decision overlay to the baseline, not an executed schema or production UI. The latest explicitly approved M03 Output Revision 02 and subsequent mappings govern the current page layout. **Traceability caveat:** the original exact DASH-F01–F30 name-to-ID mapping was not recovered. Thirty functions were approved, but the functional inventory below is reconstructed and must not be treated as an authenticated original ID mapping. The latest approved 42-field database mapping is reproduced; the initial input list and full initial page/filter matrix were not independently recovered verbatim. Earlier inventory had P09 Pending Approvals, P10 Recent Activity, P11 System Alerts. The later explicitly approved revision uses P09 Website & CMS, P10 Activity & Approval, P11 Dashboard Reports; all 3 earlier purposes are preserved under P10. Reconcile original function IDs and any remaining filter/field discrepancies before implementation (STEP 00.06 or earlier); do not silently renumber or add features. Source statuses and schema gaps remain implementation dependencies.

Design reference: [dashboard.html](https://github.com/kawsarwasa/luminousidealschool/blob/main/dashboard.html), inspected blob SHA `19da80880d74047c9958117703acfd209f2c9422`; logo `assets/school-logo.svg`. The inspected source retains old red styling, but approved M01/M02 palette supersedes it. No repository edits or browser verification performed. Wireframes below are textual layout specifications consolidating the approved conceptual interactive previews, not screenshots or executable HTML.

## 2. Functional inventory (30 approved in principle; exact original IDs unresolved)

The following 30 capability descriptions are a reconstruction from approved pages, outputs and rules, not an assignment of DASH-F01–F30. Preserve the original IDs after retrieval.

| Ref (document only) | Function | Scope |
|---|---|---|
| 01 | Dashboard Overview | Institution summary |
| 02 | Academic Year Selection | Default active year; historical scope |
| 03 | Academic Filtering | Medium/class/section/shift/group as applicable |
| 04 | Date Filtering | Validated date or range |
| 05 | Student Statistics | Distinct enrollment counts |
| 06 | Student Distribution | Class/gender/medium breakdown |
| 07 | Enrollment Trend | Historical year trend |
| 08 | Staff Statistics | Distinct teachers and employees |
| 09 | Teacher Subject Distribution | Assignment-based summary |
| 10 | Staff Leave Summary | Approved effective leave |
| 11 | Admission Statistics | Manual/online application states |
| 12 | Admission Trend | Submission time series |
| 13 | Seat Availability | Capacity and occupied seats |
| 14 | Academic Summary | Class and subject counts |
| 15 | Today’s Schedule | Effective published routine |
| 16 | Teacher Workload | Assigned periods and limits |
| 17 | Question Bank Summary | Question identity and review state |
| 18 | Question Distribution | Subject/difficulty |
| 19 | Question Paper Summary | Saved unique sets |
| 20 | Examination Summary | Upcoming/ongoing/completed |
| 21 | Marks Entry Progress | Expected and completed components |
| 22 | Result Summary | Effective published results |
| 23 | Pass Rate and Grade Distribution | Weighted aggregate and grade |
| 24 | CMS Publication Summary | Effective content and schedule states |
| 25 | Pending Approvals | Authorized source tasks |
| 26 | Recent Activity | Critical events |
| 27 | Active Alerts | Unresolved source conditions |
| 28 | Quick Actions and Drill-down | Authorized source navigation |
| 29 | Dashboard Reports | Seven PDF/Excel reports |
| 30 | Search, Sort, Pagination and Refresh | Applicable UI controls; permission-aware updates |

## 3. Page inventory, layout wireframes and output mapping

All pages use one Master Sidebar and Topbar, breadcrumb/title, applicable filter bar, content cards and feedback states. On desktop KPI grid has four columns; tablet two; mobile two or one. Each arrow below indicates vertical reading order, with charts arranged in responsive panels. Tables retain all columns via horizontal scroll. P11 selects one of seven reports. All IDs in abbreviated mappings use prefix DASH-.

| Page ID | Page | KPI IDs | Chart IDs | Table IDs | Filter layout | Ordered wireframe | Sources |
|---|---|---|---|---|---|---|---|
| DASH-P01 | Dashboard Overview | 002,007,008,014,021,024,028,035,036 | 001,008 | 001,002 | Year, medium, class; more applicable filters | Filters → 9 KPI → student distribution & admission status → calendar/upcoming events → quick actions → pending approvals/alerts → recent activities | All relevant sources |
| DASH-P02 | Student Overview | 001–006 | 001–004 | 003,004 | Year, medium, class; section, shift, gender, student status | Filters → 6 KPI → class/gender charts → medium/trend charts → class summary → recent admissions | M04,M06,M10,M11,M12,M27 |
| DASH-P03 | Teacher & Employee Overview | 007–012 | 005,006 | 005,006 | Year, staff type/status; designation, date, applicable academic scope | Filters → 6 KPI → staff & subject charts → teacher summary → leave summary | M07–M09,M12 |
| DASH-P04 | Admission Overview | 013–018 | 007–009 | 007,008 | Year, medium, class; admission status, dates, applicable section/shift | Filters → 6 KPI → trend → status/capacity → applications → seats | M06,M10,M11,M12 |
| DASH-P05 | Academic & Routine Overview | 019–022 | 010 | 009,010 | Year, medium, class; section, shift, selected date/range | Filters → 4 KPI → workload → today schedule → workload table | M04,M07,M09,M12,M14,M15 |
| DASH-P06 | Question Bank Overview | 023–026 | 011,012 | 011,012 | Year, class, subject; medium, approval/paper status, applicable group/exam | Filters → 4 KPI → subject/difficulty charts → subject summary → pending reviews | M12,M17–M19 |
| DASH-P07 | Examination Overview | 027–030 | 013 | 013,014 | Year, exam, class; subject, medium, section, shift, exam status/date | Filters → 4 KPI → marks progress → exam schedule → marks table | M12,M20 |
| DASH-P08 | Result Overview | 031–034 | 014,015 | 015 | Year, exam, class; medium, section, shift, publication/result status | Filters → 4 KPI → pass rate/grade charts → result summary | M04,M06,M12,M20,M21 |
| DASH-P09 | Website & CMS Overview | Publication summary only | — | 016 | Search, applicable date/M02 filters | Filters → publication summary → CMS links → publication table | M01,M02 |
| DASH-P10 | Activity & Approval Center | 035,036 | — | 001,002 | Date range/module; actor, activity/approval type, priority, severity/status | Filters → 2 KPI → alerts → pending approvals → recent activities | M05 + authorized sources |
| DASH-P11 | Dashboard Reports | Report dependent | Applicable | Applicable | Report, year; applicable report filters and language | Report selection → applicable filters → preview → PDF/Excel | Selected report sources |

M05 authorization applies to every page. Main quick actions: new admission M10, review application M10/M11, routine M14/M15, question bank M17, paper M18/M19, marks M20, seat plan M24, results M21, notice M02, student details M06. Show only previously approved actions and authorized destinations. Report menu may link to P11; no duplicate module. Sidebar retains original main modules and an expandable Dashboard submenu for overview pages; P09/P10/P11 mapping follows latest revision.

### 3.1 Page filter applicability

Y = applicable, C = conditional to output, — = not applicable. This is the approved later Business Rules matrix, not a reconstructed claim about the original matrix. Do not let irrelevant filters alter totals.

| Page | Year | Medium | Class | Section | Shift | Group | Exam | Date |
|---|---|---|---|---|---|---|---|---|
| P01 | Y | Y | Y | Y | Y | Y | Y | Y |
| P02 | Y | Y | Y | Y | Y | — | — | — |
| P03 | Y | C | C | C | C | — | — | Y |
| P04 | Y | Y | Y | C | C | — | — | Y |
| P05 | Y | Y | Y | Y | Y | — | — | Y |
| P06 | Y | Y | Y | — | — | C | C | Y |
| P07 | Y | Y | Y | Y | Y | C | Y | Y |
| P08 | Y | Y | Y | Y | Y | — | Y | — |
| P09 | — | — | — | — | — | — | — | C |
| P10 | C | C | C | C | C | C | C | Y |
| P11 | C | C | C | C | C | C | C | C |

Default active year, All where allowed; validate dependent options and reset incompatible child filters. Staff totals must not be narrowed by irrelevant class/medium filters. Date filters apply to the specific source event, not all data. Historical comparisons use appropriate year snapshots. Exact prior filter-ID applicability reconciliation remains open.

## 4. Input specification — latest approved database mapping (42 IDs)

Most fields are optional request controls; academic year defaults to active when applicable. System fields are server-derived and read-only. Fields do not imply new stored columns. Exact earlier required/optional and default list must be reconciled before coding; defaults below are implementation guidance where not explicitly fixed.

| Field ID | Name | Logical type | Mapping | Default / applicability |
|---|---|---|---|---|
| DASH-IN-001 | Academic Year | UUID | academic_years.id | Active; applicable |
| DASH-IN-002 | Medium/Version | UUID | school_mediums.id | All |
| DASH-IN-003 | Class | UUID | classes.id | All |
| DASH-IN-004 | Section | UUID | sections.id | All / applicable |
| DASH-IN-005 | Shift | UUID | shifts.id | All / applicable |
| DASH-IN-006 | Group | UUID | academic_groups.id | All / applicable |
| DASH-IN-007 | Examination | UUID | exams.id | Applicable |
| DASH-IN-008 | Subject | UUID | subjects.id | All |
| DASH-IN-009 | Date Range | Choice | Request only | Applicable |
| DASH-IN-010 | From Date | DATE | Relevant source date | Conditional |
| DASH-IN-011 | To Date | DATE | Relevant source date | Conditional |
| DASH-IN-012 | Selected Date | DATE | Routine/leave/exam date | Local today where applicable |
| DASH-IN-013 | Student Status | Choice | student_enrollments.status | All |
| DASH-IN-014 | Gender | Choice | students.gender | All |
| DASH-IN-015 | Staff Type | Choice | staff.staff_type | All |
| DASH-IN-016 | Staff Status | Choice | staff.status + history | All |
| DASH-IN-017 | Designation | UUID | designations.id | All |
| DASH-IN-018 | Admission Status | Choice | admission_applications.status | All |
| DASH-IN-019 | Leave Status | Choice | leave_applications.status | Applicable |
| DASH-IN-020 | Question Approval Status | Choice | question_versions.approval_status | All |
| DASH-IN-021 | Question Paper Status | Choice | question_papers.status | All |
| DASH-IN-022 | Examination Status | Choice | exams.status | All |
| DASH-IN-023 | Result Publication Status | Choice | results.publication_status | Published for result aggregates |
| DASH-IN-024 | Result Status | Choice | results.result_status | All eligible |
| DASH-IN-025 | Source Module | Choice | critical_events.module_code / registry | All authorized |
| DASH-IN-026 | User/Actor | UUID | users.id / critical_events.actor_id | All authorized |
| DASH-IN-027 | Activity Type | Choice | critical_events.action | All |
| DASH-IN-028 | Approval Type | Choice | Source approval service | All |
| DASH-IN-029 | Priority | Choice | Source policy; mapping pending | All |
| DASH-IN-030 | Alert Severity | Choice | Source severity; mapping pending | All |
| DASH-IN-031 | Alert Status | Choice | Source condition; mapping pending | Applicable |
| DASH-IN-032 | Search Keyword | Text | Allowlisted searchable columns | Blank |
| DASH-IN-033 | Export Format | Choice | Request only PDF/Excel | Required for export |
| DASH-IN-034 | Report Language | Choice | Request / user preference | Configured language |
| DASH-IN-035 | Sort By | Choice | Allowlisted column | Source default |
| DASH-IN-036 | Sort Direction | Choice | ASC/DESC | Source default |
| DASH-IN-037 | Records Per Page | Integer | Request only | Configured bound |
| DASH-IN-038 | Page Number | Integer | Request only | 1 |
| DASH-IN-039 | Institution ID | UUID | Authenticated context | Automatic |
| DASH-IN-040 | Current User | UUID | users.id | Automatic |
| DASH-IN-041 | Effective Permissions | Object | Role/permission/scope service | Automatic |
| DASH-IN-042 | Current Date & Time | DateTime | System clock + timezone | Automatic |

Validation: UUIDs must exist in institution and effective scope; choice allowlists from source; dates ordered; search length and safe parameterization; sort allowlist; bounded positive pagination; export authorization and format/language validation. No manual count inputs. Report selection is an existing P11 UI control, not a newly assigned DASH-IN ID. Do not expose password hashes, secrets or restricted source data.

## 5. Output specification (85 unique outputs)

11 pages (section 3), 36 KPIs, 15 charts, 16 tables, 7 reports. Same outputs reused on multiple pages, never duplicated in storage. All examples from review were illustrative, not real institutional data. Zero, unavailable, error and restricted distinct.

### 5.1 KPI mapping and calculations

| KPI ID | Output | Principal source | Calculation |
|---|---|---|---|
| DASH-KPI-001 | Total Students | student_enrollments.student_id | Distinct student in selected year/scope |
| DASH-KPI-002 | Active Students | student_enrollments.status | Distinct effective active enrollment |
| DASH-KPI-003 | Inactive Students | Enrollment + status history | Distinct approved inactive status |
| DASH-KPI-004 | Male Students | students.gender + enrollment | Scoped male count |
| DASH-KPI-005 | Female Students | students.gender + enrollment | Scoped female count |
| DASH-KPI-006 | New Admissions | admission_enrollments; students.admission_date | Confirmed new students in period, not promotion |
| DASH-KPI-007 | Total Teachers | teachers.id + staff | Distinct eligible teacher |
| DASH-KPI-008 | Total Employees | employees.id + staff | Distinct eligible employee |
| DASH-KPI-009 | Active Teachers | staff.status + effective history | Active teachers |
| DASH-KPI-010 | Active Employees | staff.status + effective history | Active employees |
| DASH-KPI-011 | Teachers on Leave | leave_applications.staff_id | Distinct teacher on approved effective leave |
| DASH-KPI-012 | Employees on Leave | leave_applications.staff_id | Distinct employee on approved effective leave |
| DASH-KPI-013 | Total Applications | admission_applications.id | Distinct applications, manual + online |
| DASH-KPI-014 | Pending Applications | admission_applications.status | Awaiting decision/verification |
| DASH-KPI-015 | Approved Applications | admission_applications.status | Approved, not confirmed |
| DASH-KPI-016 | Rejected Applications | admission_applications.status | Effective rejected |
| DASH-KPI-017 | Confirmed Admissions | admission_applications + admission_enrollments | Confirmed enrollment |
| DASH-KPI-018 | Available Seats | class_sections.capacity + enrollments; admission capacity | Max(0, capacity minus occupied); N/A if unknown; session limit distinct |
| DASH-KPI-019 | Total Classes | class_sections.class_id | Distinct applicable active class |
| DASH-KPI-020 | Total Subjects | class_subjects.subject_id | Distinct applicable subject |
| DASH-KPI-021 | Today's Scheduled Classes | routine_slots/periods/exceptions + calendar | Effective published slots on local date; not attendance |
| DASH-KPI-022 | Assigned Teaching Periods | routine_slots + effective exceptions | Effective allocated periods |
| DASH-KPI-023 | Total Questions | questions.id/lifecycle_status | Distinct effective question identity |
| DASH-KPI-024 | Approved Questions | question_versions.approval_status | Distinct usable approved question |
| DASH-KPI-025 | Pending Questions | question_versions.approval_status | Distinct question awaiting review; may overlap approved |
| DASH-KPI-026 | Generated Question Papers | question_papers.exam_subject_id/set_code | Distinct saved set; not revisions |
| DASH-KPI-027 | Upcoming Exams | exams.status + schedule | Approved scheduled future exam |
| DASH-KPI-028 | Ongoing Exams | exams.status + schedule | Effective ongoing exam |
| DASH-KPI-029 | Completed Exams | exams.status | Formally completed |
| DASH-KPI-030 | Marks Entry Completion | candidate_subjects + exam_components + marks | Completed applicable pairs / expected pairs × 100 |
| DASH-KPI-031 | Published Results | results.publication_status/version | Effective published candidate results |
| DASH-KPI-032 | Passed Students | results.result_status | Published pass results |
| DASH-KPI-033 | Failed Students | results.result_status | Published fail results |
| DASH-KPI-034 | Pass Rate | results.result_status | Pass / (Pass + Fail) × 100 |
| DASH-KPI-035 | Pending Approvals | Source approval workflows | Distinct authorized pending tasks |
| DASH-KPI-036 | Active Alerts | Source conditions/diagnostics | Distinct authorized unresolved conditions |

Denominator zero => N/A, not fabricated percentage. Across classes use weighted totals (sum passed / sum final), not mean of percentages. Across exams label result records rather than unique students. Question approved and pending may overlap. Student distribution includes any authorized other gender category; do not assume male + female always equals total. Capacity unknown differs from configured zero. Count source status only; no invented statuses.

### 5.2 Charts

| Chart ID | Name | Type | Fields | Principal source |
|---|---|---|---|---|
| DASH-CH-001 | Class-wise Student Distribution | Bar | Class, count | student_enrollments, class_sections |
| DASH-CH-002 | Gender Distribution | Donut | Gender, count | students, student_enrollments |
| DASH-CH-003 | Medium-wise Student Distribution | Bar | Medium, count | student_enrollments, class_sections |
| DASH-CH-004 | Student Enrollment Trend | Line | Academic year, count | student_enrollments, academic_years |
| DASH-CH-005 | Teacher & Employee Distribution | Bar | Staff type, count | staff, teachers, employees |
| DASH-CH-006 | Teacher Subject Distribution | Bar | Subject, distinct teacher count | teacher_assignments, class_subjects |
| DASH-CH-007 | Admission Application Trend | Line | Date/month, application count | admission_applications |
| DASH-CH-008 | Admission Status Distribution | Donut | Status, count | admission_applications |
| DASH-CH-009 | Class Capacity Utilization | Stacked bar | Class, occupied, available | class_sections, student_enrollments, admission_class_capacity |
| DASH-CH-010 | Teacher Workload | Horizontal bar | Teacher, assigned periods | routine_slots, routine_exceptions, teachers |
| DASH-CH-011 | Subject-wise Question Distribution | Bar | Subject, question count | question_versions, curriculum_subjects |
| DASH-CH-012 | Question Difficulty Distribution | Donut | Difficulty, count | questions, question_versions |
| DASH-CH-013 | Marks Entry Progress | Bar | Subject, completion % | candidate_subjects, exam_components, marks |
| DASH-CH-014 | Class-wise Pass Rate | Bar | Class, pass % | results, exam_candidates, exam_classes |
| DASH-CH-015 | Grade Distribution | Bar | Overall grade, count | results, M21 grade service |

### 5.3 Data tables — exact approved output columns and principal sources
| Table ID | Name | Columns | Principal sources |
|---|---|---|---|
| DASH-TBL-001 | Recent Activities | Date & Time, User, Module, Activity, Status | critical_events; user profile; source status |
| DASH-TBL-002 | Pending Approvals | Reference ID, Module, Approval Type, Submitted By, Submitted Date, Status, Action | Source workflow + M05 |
| DASH-TBL-003 | Class-wise Student Summary | Medium, Class, Section, Male, Female, Total Students | class_sections, student_enrollments, students.gender |
| DASH-TBL-004 | Recent Student Admissions | Student ID, Student Name, Medium, Class, Admission Date, Status | students, admission_enrollments, student_enrollments |
| DASH-TBL-005 | Teacher Summary | Teacher ID, Teacher Name, Designation, Assigned Subjects, Medium, Status | staff, teachers, designations, teacher_assignments |
| DASH-TBL-006 | Staff Leave Summary | Staff ID, Staff Name, Staff Type, Leave Type, Start Date, End Date, Status | staff, leave_applications, leave_types |
| DASH-TBL-007 | Admission Applications | Application ID, Applicant Name, Applied Class, Medium, Source, Application Date, Status | admission_applications, admission_application_profiles |
| DASH-TBL-008 | Class-wise Seat Availability | Medium, Class, Section, Capacity, Occupied Seats, Available Seats | class_sections, student_enrollments, admission_class_capacity |
| DASH-TBL-009 | Today's Class Schedule | Period, Start Time, End Time, Class, Section, Subject, Teacher, Room | routine_periods, routine_slots, exceptions and references |
| DASH-TBL-010 | Teacher Workload Summary | Teacher ID, Teacher Name, Assigned Periods, Maximum Periods, Remaining Capacity | teachers, staff, effective routine |
| DASH-TBL-011 | Subject-wise Question Summary | Subject, Total Questions, Approved, Pending, Easy, Medium, Hard | question_versions, questions, curriculum_subjects |
| DASH-TBL-012 | Pending Question Reviews | Question ID, Class, Subject, Question Type, Submitted By, Submission Date, Status | questions, question_versions, question_reviews |
| DASH-TBL-013 | Examination Schedule Summary | Exam Name, Class, Subject, Date, Start Time, End Time, Status | exams, exam_classes, exam_subjects, exam_schedules |
| DASH-TBL-014 | Marks Entry Progress | Exam, Class, Subject, Assigned Teacher, Expected Entries, Completed Entries, Pending Entries, Completion | exam_subjects, exam_candidates, candidate_subjects, exam_components, marks, assignment service |
| DASH-TBL-015 | Class-wise Result Summary | Exam, Medium, Class, Final Results, Passed, Failed, Pass Rate | results, exam_candidates, exam_classes |
| DASH-TBL-016 | CMS Publication Summary | Content Type, Title, Publication Status, Published/Scheduled Date, Last Updated By | cms_content_items, cms_content_versions, cms_publication_schedules |

### 5.4 Reports (PDF and Excel)
| Report ID | Report | Fields | Query service |
|---|---|---|---|
| DASH-RPT-001 | Institution Overview Report | Institution, year, students, teachers, employees, admissions, exams, approvals | Institution summary service |
| DASH-RPT-002 | Student Statistics Report | Medium, class, section, gender, active/inactive count | Student statistics |
| DASH-RPT-003 | Teacher & Employee Summary | Staff type, designation, active staff, leave summary | Staff & leave |
| DASH-RPT-004 | Admission Progress Report | Applied class, medium, applications, approved, rejected, confirmed, available seats | Admission & capacity |
| DASH-RPT-005 | Academic & Routine Summary | Class, subject, scheduled periods, assigned teacher, teacher workload | Routine & workload |
| DASH-RPT-006 | Examination Progress Report | Exam, class, subject, expected entries, completed, pending, progress | Exam & marks |
| DASH-RPT-007 | Result Summary Report | Exam, medium, class, final results, passed, failed, pass rate, grade distribution | Published result |

Each report uses M04 branding, M05 export permission, shared calculations and same data snapshot. Header: school logo/name, title, applicable filters, year; footer: generated time, user as applicable, page number. A4 portrait/landscape as needed; Excel typed numeric cells. WeasyPrint/OpenPyXL proposed. No required archive/history table. Export permission checked when generating and downloading; downloaded historical files do not mutate. For multiple reports, report-specific filters apply (Y/C/—):

| Filter | R01 | R02 | R03 | R04 | R05 | R06 | R07 |
|---|---|---|---|---|---|---|---|
| Academic Year | Y | Y | Y | Y | Y | Y | Y |
| Medium | Y | Y | C | Y | Y | Y | Y |
| Class | C | Y | — | Y | Y | Y | Y |
| Section | C | Y | — | C | Y | Y | Y |
| Shift | C | Y | C | C | Y | C | C |
| Date Range | C | C | Y | Y | Y | Y | C |
| Exam | — | — | — | — | — | Y | Y |

## 6. Business rules (100)

The following is the consolidated approved BR inventory. Rules operate on authorized institution scope. Status values are logical labels until source mappings are finalized.

### 6.1 General and data management (001–010)
| ID | Requirement |
|---|---|
| DASH-BR-001 | Single source of truth: retrieve data from the responsible source module. |
| DASH-BR-002 | No manual statistics input. |
| DASH-BR-003 | No duplicate student, teacher or result master records for Dashboard. |
| DASH-BR-004 | Institution scope applies to every calculation. |
| DASH-BR-005 | Use approved data where the output requires approval; do not count drafts as approved. |
| DASH-BR-006 | Prevent duplicates introduced by joins or multiple assignments. |
| DASH-BR-007 | Preserve historical years when active year changes. |
| DASH-BR-008 | Reuse one calculation service for every repeated KPI. |
| DASH-BR-009 | Same filters and same snapshot must reconcile KPI, chart, table and report. |
| DASH-BR-010 | Exclude all out-of-scope modules and statistics. |

### 6.2 Filters (011–022)
| ID | Requirement |
|---|---|
| DASH-BR-011 | Default to active academic year where applicable. |
| DASH-BR-012 | Historical year selection retrieves its own effective records. |
| DASH-BR-013 | Filter Bangla Version, English Version, English Medium separately when enabled. |
| DASH-BR-014 | All mediums uses distinct applicable identities, not sum of overlapping counts. |
| DASH-BR-015 | Class options depend on academic year and medium. |
| DASH-BR-016 | Section options must belong to applicable class; support schools without sections. |
| DASH-BR-017 | Shift options must be applicable; support schools without shifts. |
| DASH-BR-018 | Group applies only where configured for class. |
| DASH-BR-019 | Examination options must match selected year and academic scope. |
| DASH-BR-020 | From Date cannot be after To Date. |
| DASH-BR-021 | Ignore irrelevant filters for an output; do not alter unrelated totals. |
| DASH-BR-022 | On parent filter change reset invalid child selection; preserve valid ones. |

### 6.3 Student statistics (023–030)
| ID | Requirement |
|---|---|
| DASH-BR-023 | Count distinct student identity from scoped enrollment records. |
| DASH-BR-024 | Active Students uses effective active enrollment. |
| DASH-BR-025 | Inactive Students uses approved inactive status for that year. |
| DASH-BR-026 | Count gender categories separately; include any other authorized category correctly. |
| DASH-BR-027 | Class/section distribution follows enrollment in selected year. |
| DASH-BR-028 | New Admissions counts confirmed new students in period; promotion is not new admission. |
| DASH-BR-029 | Promotion affects target year without deleting source-year history. |
| DASH-BR-030 | Reconcile class, gender and medium distributions with the same scoped total. |

### 6.4 Staff and HR (031–038)
| ID | Requirement |
|---|---|
| DASH-BR-031 | Count each teacher once despite multiple assignments. |
| DASH-BR-032 | Count each employee once despite multiple duties. |
| DASH-BR-033 | Active Teacher count follows effective employment state. |
| DASH-BR-034 | Active Employee count follows effective employment state. |
| DASH-BR-035 | Count distinct staff on approved leave for selected date/range. |
| DASH-BR-036 | Pending, rejected and cancelled leave are not approved leave. |
| DASH-BR-037 | Subject-wise teacher count requires effective teaching assignment, not just expertise. |
| DASH-BR-038 | Use effective employment/assignment history for historical scope; N/A when unavailable. |

### 6.5 Admission (039–046)
| ID | Requirement |
|---|---|
| DASH-BR-039 | Combine manual and online admission through common service. |
| DASH-BR-040 | Count each application identity once. |
| DASH-BR-041 | Pending means awaiting decision or verification under approved workflow. |
| DASH-BR-042 | Approved Applications counts approved but not confirmed applications (current status). |
| DASH-BR-043 | Rejected Applications counts effective rejected applications. |
| DASH-BR-044 | Confirmed Admission requires successful enrollment and confirmation. |
| DASH-BR-045 | Available Seats derives from applicable capacity minus occupied seats. |
| DASH-BR-046 | Reconcile applications, enrollments and capacity; flag over-capacity; N/A if capacity unknown. |

### 6.6 Academic and routine (047–054)
| ID | Requirement |
|---|---|
| DASH-BR-047 | Count distinct active applicable classes in selected year. |
| DASH-BR-048 | Count distinct applicable assigned subjects. |
| DASH-BR-049 | Use only effective approved published routine for schedule counts. |
| DASH-BR-050 | Today’s classes follow local date, calendar, holiday and effective exceptions. |
| DASH-BR-051 | Workload counts effective allocated teaching periods in selected window. |
| DASH-BR-052 | Approved substitute assignment affects effective teacher and schedule. |
| DASH-BR-053 | Show source-defined alert if approved workload limit exceeded; unknown limit is N/A. |
| DASH-BR-054 | Exclude draft, cancelled, superseded routine slots from effective count. |

### 6.7 Question bank and paper (055–062)
| ID | Requirement |
|---|---|
| DASH-BR-055 | Count stable question identities, not versions. |
| DASH-BR-056 | Approved Questions counts identities having usable approved version. |
| DASH-BR-057 | Pending Questions counts identities with applicable pending revision. |
| DASH-BR-058 | Exclude archived questions from effective usable question count. |
| DASH-BR-059 | Filter by applicable curriculum, medium, class, subject, chapter. |
| DASH-BR-060 | Difficulty distribution uses effective approved version. |
| DASH-BR-061 | Count unique saved paper sets from manual/automatic generation, not revisions. |
| DASH-BR-062 | Do not retrieve or display secret question text, answers or confidential papers. |

### 6.8 Examination and marks (063–070)
| ID | Requirement |
|---|---|
| DASH-BR-063 | Count distinct examination identities, not classes or subjects. |
| DASH-BR-064 | Upcoming exams must be approved and scheduled in future. |
| DASH-BR-065 | Ongoing exams follow effective schedule and workflow state. |
| DASH-BR-066 | Completed exams require formal completed state; end date alone is insufficient. |
| DASH-BR-067 | Expected marks pairs derive from eligible candidates, assigned subjects and applicable components. |
| DASH-BR-068 | Completed means valid marks or an approved resolved assessment state. |
| DASH-BR-069 | Separate missing, absent, valid zero marks and withheld. |
| DASH-BR-070 | Marks progress = completed required entries / expected required entries × 100; zero denominator N/A. |

### 6.9 Results (071–078)
| ID | Requirement |
|---|---|
| DASH-BR-071 | Use effective published results for published result aggregates. |
| DASH-BR-072 | Count latest effective published version for each candidate/exam once. |
| DASH-BR-073 | Pass count follows M21 approved pass rule. |
| DASH-BR-074 | Fail count follows M21 approved fail rule. |
| DASH-BR-075 | Pass rate = passed / count of eligible final pass/fail results × 100. |
| DASH-BR-076 | Grade distribution follows authorized overall grade and grading scale. |
| DASH-BR-077 | Do not force missing, pending or withheld results into pass/fail. |
| DASH-BR-078 | Published corrections update summaries while preserving earlier versions. |

### 6.10 CMS, activity and approvals (079–086)
| ID | Requirement |
|---|---|
| DASH-BR-079 | Count CMS stable content identity, not revision count. |
| DASH-BR-080 | Use authoritative effective published version and publication state. |
| DASH-BR-081 | Scheduled content is not published until actually published. |
| DASH-BR-082 | Expired and unpublished content excluded from currently published count. |
| DASH-BR-083 | Recent activities derive from recorded relevant source activity events. |
| DASH-BR-084 | Count unique authorized pending approval tasks. |
| DASH-BR-085 | Count unique authorized unresolved source alert conditions. |
| DASH-BR-086 | Review and details route to authorized source module; no duplicate workflow logic. |

### 6.11 Reports (087–092)
| ID | Requirement |
|---|---|
| DASH-BR-087 | Only seven approved Dashboard reports. |
| DASH-BR-088 | Apply relevant selected filters to PDF/Excel. |
| DASH-BR-089 | Report and Dashboard use same calculation/filter/snapshot for reconciliation. |
| DASH-BR-090 | Authorize viewing, generating and downloading report. |
| DASH-BR-091 | Include school identity, report title, filter summary, generation time and applicable user identity. |
| DASH-BR-092 | Preserve approved branding, readable Bangla/English fonts, tables and numeric formats. |

### 6.12 Security, refresh and error handling (093–100)
| ID | Requirement |
|---|---|
| DASH-BR-093 | Role-based permission applies to page, KPI, chart, table and report. |
| DASH-BR-094 | Backend checks institution and permission for every request; hiding UI is insufficient. |
| DASH-BR-095 | Drill-down checks permission and applicable filters independently. |
| DASH-BR-096 | After successful source commit refresh or invalidate relevant cached outputs. |
| DASH-BR-097 | Cache must never leak across institutions or permission scopes. |
| DASH-BR-098 | Distinguish actual zero, missing/unavailable, forbidden and error. |
| DASH-BR-099 | Calculation failure shows error and retry, not misleading zero or fabricated data. |
| DASH-BR-100 | Optimize queries, paginate large lists and cache where justified without sacrificing correctness. |

### 6.13 Key approved design decisions and examples

- DASH-DEC-001: approved and confirmed admissions are distinct current states. Pending + approved + rejected + confirmed may not cover other states (waitlisted/cancelled); source mapping must define them.
- DASH-DEC-002: one question can have an approved usable version and a pending revision. Example: versions 1 superseded, 2 approved, 3 pending → total 1, approved 1, pending 1; do not sum the latter two.
- DASH-DEC-003: 100 candidates × 3 applicable components = 300 expected entries; 240 valid/resolved entries = 80%. Use per-candidate applicability, not a universal multiplier when subjects/components differ. Valid zero marks counts as completed; absent/withheld depend on approved resolution policy. Marks progress is not publication status.
- DASH-DEC-004: multiple exams count result records; explicitly label the unit. Weighted pass rate: 90+40+190=320 passed out of 350 final results → 91.43%, not average class percentages. Pending results excluded from denominator. No final results => N/A.
- DASH-DEC-005: unknown capacity/workload limit => N/A. Example 120 capacity, 95 occupied → 25 available; 125 occupied → 0 available + overcapacity 5. Session seat limit and overall capacity are separate. Workload 32 allocated vs 30 limit → remaining −2 and alert.
- DASH-DEC-006: only source-recognized alert conditions; do not invent severity, thresholds or priority.
- Four distinct teachers with six medium assignments still count as four. Student enrolled in 2026 and 2027 counts once in each selected year. Confirmed admission transaction increments student/confirmed counts, decrements approved waiting and available seats if it consumes a seat; failed transaction changes none.

## 7. Module integration

19 direct logical contracts; 7 indirect/navigation/shared-source modules; M03 itself is the remaining module. Use service calls within modular monolith; these contracts are logical, not a commitment to separate HTTP APIs or microservices. M04/M05 context applies across all contracts.

| Contract ID | Source | Logical data | Affected output |
|---|---|---|---|
| DASH-INT-001 | M01 Public Website | Page reference/title/public URL | P09 / authorized website links |
| DASH-INT-002 | M02 CMS | Content ID, type, title, publication status, published/scheduled date, updated by | P09, activity/approval/alerts |
| DASH-INT-003 | M04 School Configuration | School ID/name/logo, year, medium, working days, holidays, timezone | All branding/filters; routine |
| DASH-INT-004 | M05 User & Permission | User ID, effective role, permission, academic scope, authorized actions | All outputs and navigation |
| DASH-INT-005 | M06 Student Management | Student ID, enrollment ID, year, medium, class, section, shift, group, gender, admission date, status | KPI 001–006, CH 001–004, TBL 003–004, capacity |
| DASH-INT-006 | M07 Teacher Management | Teacher/staff ID, designation, assignments/classes/mediums, employment state, workload limit | KPI 007/009, CH 005–006, TBL 005, workload |
| DASH-INT-007 | M08 Employee Management | Employee/staff ID, department/designation, employment state | KPI 008/010, CH 005, staff summary |
| DASH-INT-008 | M09 HR | Staff ID/type, leave type, dates/status, employment effective dates | KPI 011–012, TBL 006 |
| DASH-INT-009 | M10 Manual Admission | Application/session ID, source, applied class/medium, application date, status, confirmation date, student ref | KPI 013–018, CH 007–009, TBL 007–008; student |
| DASH-INT-010 | M11 Online Admission | Same shared admission contract as M10 | Same shared outputs; no duplicate |
| DASH-INT-011 | M12 Class & Subject | Class/subject ID, section/medium/shift/group, capacity/year | Academic master/filters, KPI 018–020 |
| DASH-INT-012 | M14 Manual Routine | Routine version, publication status, effective dates, period/subject/teacher/classroom/exception | KPI 021–022, CH 010, TBL 009–010 |
| DASH-INT-013 | M15 Automatic Routine | Generated routine ref, generation state/conflicts, published routine ref | Same routine data; diagnostics |
| DASH-INT-014 | M17 Question Bank | Question ID, version, class/subject/curriculum/medium/type/difficulty, review/archive state | KPI 023–025, CH 011–012, TBL 011–012 |
| DASH-INT-015 | M18 Manual Question Paper | Paper identity, exam ref, set code, source type/status, created date | KPI 026 |
| DASH-INT-016 | M19 Automatic Question Generator | Paper identity, exam ref, set code, generation status, saved paper ref, shortage condition | KPI 026, alerts |
| DASH-INT-017 | M20 Examination | Exam ID/year/class/subject/status/schedule, eligible candidate, required component, marks entry state | KPI 027–030, CH 013, TBL 013–014 |
| DASH-INT-018 | M21 Result Processing | Result ID/candidate/exam, effective published version, pass/fail/grade/publication state | KPI 031–034, CH 014–015, TBL 015 |
| DASH-INT-019 | M27 Student Promotion | Promotion batch/student/source & target enrollment/year/status | Student statistics and approvals |

Indirect modules: M13 curriculum via question/exam; M16 ID cards navigation only; M22 marksheet via result; M23 admit card and M24 seat plan navigation only; M25 student portal and M26 teacher portal shared source. No new statistics for these modules. See sections 3/5 for output-level source mapping.

### 7.1 Common request and response contracts

These are internal logical contract fields, not additional user inputs or permanent columns. Authenticated context supplies tenant and user; never trust client-supplied effective permissions.

| Contract field ID | Field | Type | Source |
|---|---|---|---|
| DASH-REQ-001 | Institution ID | UUID | Authenticated context |
| DASH-REQ-002 | User ID | UUID | Logged-in user |
| DASH-REQ-003 | Academic Year ID | UUID nullable | M04 / filter |
| DASH-REQ-004 | Medium ID | UUID nullable | Filter |
| DASH-REQ-005 | Class ID | UUID nullable | Filter |
| DASH-REQ-006 | Section ID | UUID nullable | Filter |
| DASH-REQ-007 | Shift ID | UUID nullable | Filter |
| DASH-REQ-008 | Group ID | UUID nullable | Filter |
| DASH-REQ-009 | Examination ID | UUID nullable | Filter |
| DASH-REQ-010 | Subject ID | UUID nullable | Filter |
| DASH-REQ-011 | From Date | DATE nullable | Filter |
| DASH-REQ-012 | To Date | DATE nullable | Filter |
| DASH-REQ-013 | Output ID | String | Requested output |
| DASH-REQ-014 | Effective Permission Scope | Object | M05 |
| DASH-REQ-015 | Additional Applicable Filters | Object | Approved input specification |

| Contract field ID | Field | Type |
|---|---|---|
| DASH-RES-001 | Output ID | String |
| DASH-RES-002 | Data Status | Enum |
| DASH-RES-003 | Data | Object |
| DASH-RES-004 | Applied Filters | Object |
| DASH-RES-005 | Data As Of | DateTime nullable |
| DASH-RES-006 | Calculated At | DateTime |
| DASH-RES-007 | Source Reference | String |
| DASH-RES-008 | Total Records | Integer nullable |
| DASH-RES-009 | Pagination | Object nullable |
| DASH-RES-010 | Error Code | String nullable |
| DASH-RES-011 | Display Message | String nullable |
| DASH-RES-012 | Authorized Actions | List |

Response statuses: `success`, `empty` (valid empty scope), `unavailable` (missing source/config), `forbidden`, `error`, `stale` (authorized cached value with as-of timestamp). Never leak internal error details. If permission verification fails, fail closed. Partial module failure does not stop unrelated successful outputs. Safe retry/reconciliation after failure.

### 7.2 Integration events (20)

| Event ID | Source | Trigger | Impact |
|---|---|---|---|
| DASH-EVT-001 | M04 | Institution Configuration Changed | Branding and relevant filters |
| DASH-EVT-002 | M04 | Academic Year Activated / Calendar Changed | Default year, holidays, schedule |
| DASH-EVT-003 | M05 | User Permission Changed | Visibility and authorization scope |
| DASH-EVT-004 | M06 | Student Enrollment Changed | Student distribution, capacity |
| DASH-EVT-005 | M06 | Student Status Changed | Active/inactive |
| DASH-EVT-006 | M07 | Teacher Profile/Employment Changed | Teacher counts, staff summary |
| DASH-EVT-007 | M08 | Employee Profile/Employment Changed | Employee counts, staff summary |
| DASH-EVT-008 | M07/M12 | Teacher Assignment Changed | Subject distribution, workload |
| DASH-EVT-009 | M09 | Leave Approved / Revised / Cancelled | Leave summary |
| DASH-EVT-010 | M10/M11 | Application Submitted | Applications, activity |
| DASH-EVT-011 | M10/M11 | Admission Decision Changed | Admission status, approvals |
| DASH-EVT-012 | M10/M11 | Admission Confirmed / Reversed | Student, admission, available seats |
| DASH-EVT-013 | M12 | Academic Structure / Capacity Changed | Filters/classes/subjects/seats |
| DASH-EVT-014 | M14/M15 | Routine Published / Revised | Schedule, workload |
| DASH-EVT-015 | M17 | Question Lifecycle / Review Changed | Question counts/distribution |
| DASH-EVT-016 | M18/M19 | Question Paper Saved / Status Changed | Generated paper sets |
| DASH-EVT-017 | M20 | Examination Status / Schedule / Marks Changed | Exam and marks progress |
| DASH-EVT-018 | M21 | Result Published / Revised / Withdrawn | Result counts/pass rate/grade |
| DASH-EVT-019 | M02 | CMS Publication / Expiry Changed | CMS summary/activity |
| DASH-EVT-020 | M27 | Student Promotion Applied / Corrected | Source/target year statistics |

Common event payload: event_id UUID, event_type string, institution_id UUID, source_module string, entity_type string, entity_id UUID, academic_scope object nullable, actor_id UUID nullable, occurred_at datetime, event_version integer, changed_field_keys list. No private documents, question answers or credentials. Commit first; invalidate/requery rather than increment counters blindly. Clock-dependent changes (midnight, schedule/expiry/leave windows) need time-aware refresh even without events. Approval/alert state change refreshes applicable counts; exact delivery and event durability in technical design. Do not require new M03 event table without approval.

### 7.3 Integration rules (24)
| ID | Requirement |
|---|---|
| DASH-IR-001 | Source module owns its records. |
| DASH-IR-002 | Dashboard does not directly modify source master data. |
| DASH-IR-003 | Use defined logical data contracts. |
| DASH-IR-004 | Reuse calculations across outputs. |
| DASH-IR-005 | Use stable IDs, not names, to identify records. |
| DASH-IR-006 | Never combine data across unauthorized institutions. |
| DASH-IR-007 | Process updates only after successful source commit. |
| DASH-IR-008 | Rollback leaves Dashboard unchanged. |
| DASH-IR-009 | Repeated events must not duplicate count or activity. |
| DASH-IR-010 | Late older events cannot override effective newer state. |
| DASH-IR-011 | Identify affected output and scope for targeted invalidation. |
| DASH-IR-012 | Recover from delivery failures via safe refresh/reconciliation. |
| DASH-IR-013 | Backend validates institution, user and permissions on request. |
| DASH-IR-014 | Return only authorized data. |
| DASH-IR-015 | Destination module independently authorizes quick action/drill-down. |
| DASH-IR-016 | Revocation must prevent stale-cache exposure. |
| DASH-IR-017 | Payload excludes secrets and unnecessary private data. |
| DASH-IR-018 | Check permissions at report generation and download. |
| DASH-IR-019 | Unavailable source yields N/A, not zero. |
| DASH-IR-020 | Isolate failures to affected outputs. |
| DASH-IR-021 | Protect historical records and issued reports. |
| DASH-IR-022 | Cache is rebuildable, never authoritative. |
| DASH-IR-023 | Revalidate Dashboard mappings when source contract/status changes. |
| DASH-IR-024 | Separate approval required for any new feature beyond 85 outputs. |

### 7.4 Development dependencies

Phase 01: shell/shared components; Phase 02: M04/M05 identity and permissions; Phase 03: M12/M13 academic data; Phase 04: M06–M09 people/HR; Phase 05: M10/M11 admission; Phase 06: M01/M02 CMS; Phase 07: M14/M15 routine; Phase 08: M17 questions; Phase 09–11: examination/papers/admit/seat; Phase 12: M21/M22 results; Phase 13: M16 printable ID card (navigation); Phase 14: full M03 and portal integration; Phase 15: M27 promotion; Phase 16: E2E verification. Do not implement now; Phase 00 requirements only.

### 7.5 Integration dependency findings (DASH-DF-001–010)
| ID | Requirement |
|---|---|
| DASH-DF-001 | No duplicated master data. |
| DASH-DF-002 | M10/M11 shared admission service. |
| DASH-DF-003 | M14/M15 shared effective routine service. |
| DASH-DF-004 | M18/M19 shared paper structure. |
| DASH-DF-005 | M21 authoritative effective published result. |
| DASH-DF-006 | M02 authoritative publication state. |
| DASH-DF-007 | M05 final permission matrix required. |
| DASH-DF-008 | Source status mapping must be verified on source finalization. |
| DASH-DF-009 | Reconcile full original 42 input IDs and page filter applicability before implementation. |
| DASH-DF-010 | Review reuse for events/cache storage; no new table approved. |

## 8. Database mapping

PostgreSQL baseline table reuse, zero new permanent M03 tables. Table/column names below come from the approved M03 database mapping, which is a proposal against Master Database Design, not live inspection. Physical schema and exact types/constraints of every source column are governed by the baseline + source module finalization and STEP 00.06. Selected key tables documented below. Gaps explicitly pending; no DDL or migrations authorized.

### 8.1 Principal table/column inventory

#### M04 Configuration
| Table | Principal columns/fields |
|---|---|
| schools | id, logo_id, name_bn, name_en |
| school_settings | default_medium_id, timezone |
| academic_years | id, name, status, start_date, end_date |
| school_mediums | id, name, code, is_enabled |
| working_days | academic_year_id, weekday, is_working |
| school_holidays | academic_year_id, title, start_date, end_date |
| media_files | id, storage_key, access_level |

#### M05 Permission/activity
| Table | Principal columns/fields |
|---|---|
| users | id, school_id, username, is_active |
| user_profiles | user_id, display_name, staff_id |
| roles | id, name |
| permissions | id, module_code, action_code |
| user_roles | user_id, role_id |
| role_permissions | role_id, permission_id |
| user_class_scopes | user_id, class_section_id |
| user_subject_scopes | user_id, subject_id |
| user_preferences | user_id, language, display_preferences |
| critical_events | id, school_id, actor_id, module_code, action, object_type, object_id, occurred_at, change_summary, created_at |

#### M12 Academic
| Table | Principal columns/fields |
|---|---|
| classes | id, name_bn, name_en, level_order, is_active |
| sections | id, name, is_active |
| shifts | id, name, start_time, end_time |
| academic_groups | id, name, is_active |
| subjects | id, subject_code, name_bn, name_en |
| class_sections | id, academic_year_id, class_id, medium_id, section_id, shift_id, group_id, capacity, status |
| class_subjects | id, academic_year_id, class_id, medium_id, group_id, subject_id, weekly_periods |
| classrooms | id, room_name, room_code, capacity |

#### M06/M27 Student
| Table | Principal columns/fields |
|---|---|
| students | id, student_code, name_bn, name_en, gender, admission_date, status |
| student_enrollments | id, student_id, academic_year_id, class_section_id, roll_no, status, effective_from, effective_to |
| student_status_history | student_id, old_status, new_status, effective_date |
| promotion_batches | id, source_year_id, target_year_id, status, effective_date |
| promotion_records | batch_id, student_id, old_enrollment_id, new_enrollment_id, decision |

#### M07/M08/M09 Staff
| Table | Principal columns/fields |
|---|---|
| staff | id, staff_code, staff_type, name_bn, name_en, designation_id, joining_date, status |
| teachers | id, staff_id, max_daily_periods, max_weekly_periods |
| employees | id, staff_id, department_id |
| designations | id, name, staff_type |
| departments | id, name |
| teacher_assignments | teacher_id, class_section_id, class_subject_id, effective_from, effective_to |
| staff_appointments | staff_id, designation_id, effective_from, effective_to |
| staff_service_events | employment/status history |
| leave_types | id, name, applicable_staff_type |
| leave_applications | id, staff_id, leave_type_id, start_date, end_date, status, approved_by, decided_at |

#### M10/M11 Admission
| Table | Principal columns/fields |
|---|---|
| admission_sessions | id, academic_year_id, title, start_date, end_date, status |
| admission_class_capacity | session_id, class_section_id, seat_limit |
| admission_applications | id, application_no, session_id, source, applied_class_id, medium_id, shift_id, status, submitted_at, existing_student_id |
| admission_application_profiles | application_id, name_bn, name_en |
| admission_decisions | application_id, decision, decided_by, decided_at |
| admission_enrollments | application_id, student_id, enrollment_id |

#### M14/M15 Routine
| Table | Principal columns/fields |
|---|---|
| routine_versions | id, academic_year_id, version, effective_from, effective_to, status |
| routine_periods | id, routine_version_id, weekday, period_no, shift_id, start_time, end_time, period_type |
| routine_slots | id, routine_version_id, class_section_id, period_id, class_subject_id, teacher_id, classroom_id, is_locked |
| routine_exceptions | routine_slot_id, exception_date, replacement_teacher_id, status |
| routine_generation_jobs | id, academic_year_id, result_routine_id, status, solver_status |
| routine_generation_issues | job_id, issue_type, description |

#### M13/M17–M19 Question
| Table | Principal columns/fields |
|---|---|
| questions | id, question_code, lifecycle_status, created_by |
| question_versions | id, question_id, version, curriculum_subject_id, chapter_id, topic_id, question_type_id, marks, difficulty, language, approval_status |
| question_reviews | question_version_id, reviewer_id, decision, reviewed_at |
| question_types | id, name, code |
| curriculum_subjects | id, curriculum_id, class_id, subject_id |
| curricula | id, medium_id, version, status |
| question_papers | id, exam_subject_id, set_code, source_type, version, status, created_at |
| paper_approvals | paper_id, reviewer_id, decision, reviewed_at |
| question_generation_jobs | id, exam_subject_id, blueprint_id, status |
| question_generation_issues | job_id, issue_type, required_count, available_count |

#### M20 Exam
| Table | Principal columns/fields |
|---|---|
| exams | id, academic_year_id, name, start_date, end_date, status |
| exam_classes | id, exam_id, class_id, medium_id, group_id |
| exam_subjects | id, exam_class_id, subject_id, full_marks, grading_scale_version_id |
| exam_components | id, exam_subject_id, component_type, full_marks, is_required |
| exam_schedules | exam_subject_id, exam_date, start_time, end_time, status |
| exam_candidates | id, exam_class_id, enrollment_id, eligibility_status |
| candidate_subjects | id, candidate_id, exam_subject_id, assessment_status |
| marks | id, candidate_subject_id, exam_component_id, obtained_marks, status, entered_by, remarks, created_at, updated_at |
| marks_approvals | exam_subject_id, reviewer_id, decision, reviewed_at, marks_snapshot_hash |

#### M21 Results
| Table | Principal columns/fields |
|---|---|
| results | id, candidate_id, batch_id, version, total_marks, gpa, result_status, rank, publication_status |
| result_processing_batches | id, exam_id, exam_class_id, status, processed_at |
| result_publications | batch_id, published_at, status |
| result_approvals | batch_id, decision, reviewer_id |
| result_revisions | previous_result_id, revised_result_id |
| subject_results | subject marks, grade, pass status |
| grading_scale_versions | id, scale_id, version, maximum_gp |
| grade_rules | scale_version_id, min_percentage, grade, grade_point |

#### M02 CMS
| Table | Principal columns/fields |
|---|---|
| cms_content_items | id, school_id, content_type, draft_version_id, published_version_id, publication_status, created_by, created_at, updated_at |
| cms_content_versions | content_item_id, content_snapshot; approved version fields |
| cms_publication_schedules | scheduled_at, execution_status; approved schedule/expiry fields |

All tenant-owned rows must be institution-scoped. Primary key UUID and audit timestamps follow applicable baseline, not duplicated in each row above. Never fetch question `content_json`, password hashes, reset tokens, MFA credentials or irrelevant personal data for M03.

### 8.2 Key column types and constraints (approved mapping subset)

#### `class_sections`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, academic_year_id, class_id, medium_id | UUID | Required FK |
| section_id, shift_id, group_id | UUID | Nullable FK |
| capacity | INTEGER | Baseline required >=0; unknown-capacity gap unresolved |
| status | VARCHAR(20) | Default active |
| created_at, updated_at | TIMESTAMPTZ | Auto |

#### `student_enrollments`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, student_id, academic_year_id, class_section_id | UUID | Required FK |
| roll_no | INTEGER | Required |
| status | VARCHAR(20) | Default active |
| effective_from | DATE | Required |
| effective_to | DATE | Nullable |
| created_at, updated_at | TIMESTAMPTZ | Auto |

#### `admission_applications`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, session_id, applied_class_id | UUID | FK |
| application_no | VARCHAR(40) | School-wise unique |
| source | VARCHAR(12) | MANUAL / ONLINE logical values |
| medium_id, shift_id, existing_student_id | UUID | Nullable FK |
| status | VARCHAR(30) | Default submitted |
| submitted_at | TIMESTAMPTZ | Required |

#### `routine_slots`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, routine_version_id, class_section_id, period_id, class_subject_id, teacher_id, classroom_id | UUID | FK per baseline |
| is_locked | BOOLEAN | Default false |

#### `question_versions`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, question_id, curriculum_subject_id, chapter_id, question_type_id | UUID | FK |
| topic_id | UUID | Nullable FK |
| version | INTEGER | Question-wise unique |
| marks | NUMERIC(8,2) | Positive |
| difficulty | VARCHAR(12) | Source choices |
| language | VARCHAR(10) | Required |
| approval_status | VARCHAR(20) | Default draft |

#### `marks`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, candidate_subject_id, exam_component_id | UUID | FK |
| obtained_marks | NUMERIC(8,2) | Nullable; validated range |
| status | VARCHAR(20) | Default missing |
| entered_by | UUID | Nullable FK |
| remarks | TEXT | Nullable |
| created_at, updated_at | TIMESTAMPTZ | Auto |

#### `results`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, candidate_id, batch_id | UUID | FK |
| version | INTEGER | Candidate-wise unique |
| total_marks | NUMERIC(10,2) | Nullable |
| gpa | NUMERIC(5,2) | Nullable |
| result_status | VARCHAR(20) | Required |
| rank | INTEGER | Nullable |
| publication_status | VARCHAR(20) | Default draft |

#### `cms_content_items`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id, created_by | UUID | FK |
| content_type | VARCHAR(40) | Required |
| draft_version_id, published_version_id | UUID | Nullable FK; same item |
| publication_status | VARCHAR(20) | Authoritative M02 state |
| created_at, updated_at | TIMESTAMPTZ | Auto |

#### `critical_events`
| Column(s) | Type | Constraint |
|---|---|---|
| id | UUID | PK |
| school_id | UUID | FK |
| actor_id | UUID | Nullable FK |
| module_code | VARCHAR(12) | Required |
| action | VARCHAR(60) | Required |
| object_type | VARCHAR(80) | Required |
| object_id | UUID | Generic reference, not universal FK |
| occurred_at | TIMESTAMPTZ | Required |
| change_summary | JSONB | Nullable |
| created_at | TIMESTAMPTZ | Auto |

Configuration types in approved mapping: schools.id/logo_id UUID, names VARCHAR(200); timezone VARCHAR(64), default_medium_id UUID; academic_years.id UUID, dates DATE and name/status VARCHAR; school_mediums.id UUID, name/code VARCHAR, is_enabled BOOLEAN; working_days.academic_year_id UUID, weekday SMALLINT, is_working BOOLEAN; holidays academic_year_id UUID/title VARCHAR and dates DATE; media_files.id UUID, storage_key/access_level VARCHAR. Exact remaining source column types stay in Master Database Design and later source revisions.

### 8.3 Logical ERD (Mermaid)

The diagrams are conceptual FK views; M03 is a query service, not an entity. Verify actual schema before implementation.

```mermaid
erDiagram
    schools ||--o{ academic_years : owns
    schools ||--o{ students : owns
    academic_years ||--o{ class_sections : configures
    students ||--o{ student_enrollments : enrolls
    academic_years ||--o{ student_enrollments : scopes
    class_sections ||--o{ student_enrollments : assigned
    student_enrollments ||--o{ promotion_records : old_or_new
    staff ||--o| teachers : teacher_profile
    staff ||--o| employees : employee_profile
    staff ||--o{ leave_applications : leave
    teachers ||--o{ teacher_assignments : teaches
    class_subjects ||--o{ teacher_assignments : assignment
    admission_sessions ||--o{ admission_applications : receives
    admission_applications ||--o| admission_enrollments : confirms
    admission_applications ||--o{ admission_decisions : history
    student_enrollments ||--o| admission_enrollments : links
    routine_versions ||--o{ routine_slots : contains
    routine_periods ||--o{ routine_slots : scheduled
    routine_slots ||--o{ routine_exceptions : exceptions
```

```mermaid
erDiagram
    questions ||--o{ question_versions : versions
    question_versions ||--o{ question_reviews : reviews
    exams ||--o{ exam_classes : scope
    exam_classes ||--o{ exam_subjects : subjects
    exam_classes ||--o{ exam_candidates : candidates
    exam_candidates ||--o{ candidate_subjects : assignments
    exam_subjects ||--o{ candidate_subjects : subjects
    exam_subjects ||--o{ exam_components : components
    candidate_subjects ||--o{ marks : entries
    exam_components ||--o{ marks : entries
    exam_candidates ||--o{ results : versions
    results ||--o{ subject_results : details
    cms_content_items ||--o{ cms_content_versions : versions
    users o|--o{ critical_events : actor
```

### 8.4 FK relationships (26 principal links)

| Parent | Child FK | Relationship |
|---|---|---|
| schools | all tenant-owned tables.school_id | 1:N |
| academic_years | class_sections.academic_year_id | 1:N |
| students | student_enrollments.student_id | 1:N |
| class_sections | student_enrollments.class_section_id | 1:N |
| staff | teachers.staff_id | 1:0..1 |
| staff | employees.staff_id | 1:0..1 |
| staff | leave_applications.staff_id | 1:N |
| teachers | teacher_assignments.teacher_id | 1:N |
| class_subjects | teacher_assignments.class_subject_id | 1:N |
| admission_sessions | admission_applications.session_id | 1:N |
| admission_applications | admission_enrollments.application_id | 1:0..1 |
| routine_versions | routine_slots.routine_version_id | 1:N |
| routine_periods | routine_slots.period_id | 1:N |
| questions | question_versions.question_id | 1:N |
| question_versions | question_reviews.question_version_id | 1:N |
| exams | exam_classes.exam_id | 1:N |
| exam_classes | exam_subjects.exam_class_id | 1:N |
| exam_classes | exam_candidates.exam_class_id | 1:N |
| exam_candidates | candidate_subjects.candidate_id | 1:N |
| exam_subjects | exam_components.exam_subject_id | 1:N |
| candidate_subjects | marks.candidate_subject_id | 1:N |
| exam_components | marks.exam_component_id | 1:N |
| exam_candidates | results.candidate_id | 1:N versions |
| results | subject_results.result_id | 1:N |
| cms_content_items | cms_content_versions.content_item_id | 1:N |
| users | critical_events.actor_id | 1:N, actor optional |

Enforce same-school references at database level where feasible using appropriately scoped keys/constraints; application validation also required. Exact physical strategy at STEP 00.06. Generic critical_events.object_id must be resolved through approved source type, school and permissions. No universal FK assumed.

### 8.5 Index candidates (20, not executed)

| Index ID | Table | Columns |
|---|---|---|
| DASH-IDX-001 | student_enrollments | school_id, academic_year_id, class_section_id, status |
| DASH-IDX-002 | class_sections | school_id, academic_year_id, medium_id, class_id |
| DASH-IDX-003 | students | school_id, admission_date |
| DASH-IDX-004 | staff | school_id, staff_type, status |
| DASH-IDX-005 | teacher_assignments | school_id, class_section_id, class_subject_id |
| DASH-IDX-006 | leave_applications | school_id, status, start_date, end_date |
| DASH-IDX-007 | admission_applications | school_id, session_id, status |
| DASH-IDX-008 | admission_applications | school_id, submitted_at |
| DASH-IDX-009 | routine_versions | school_id, academic_year_id, status |
| DASH-IDX-010 | routine_slots | routine_version_id, teacher_id, period_id |
| DASH-IDX-011 | routine_exceptions | school_id, exception_date, status |
| DASH-IDX-012 | question_versions | school_id, curriculum_subject_id, approval_status, difficulty |
| DASH-IDX-013 | questions | school_id, lifecycle_status |
| DASH-IDX-014 | question_papers | school_id, exam_subject_id, status |
| DASH-IDX-015 | exams | school_id, academic_year_id, status |
| DASH-IDX-016 | exam_schedules | school_id, exam_date, status |
| DASH-IDX-017 | results | school_id, candidate_id, publication_status |
| DASH-IDX-018 | critical_events | school_id, occurred_at DESC |
| DASH-IDX-019 | cms_content_items | school_id, content_type, publication_status |
| DASH-IDX-020 | cms_publication_schedules | school_id, execution_status, scheduled_at |

Check existing unique/FK indexes and actual EXPLAIN plans before adding any index; exact column availability and naming to verify in physical schema. Avoid redundant indexes.
### 8.6 Unique constraints (12, logical requirements)
| Constraint ID | Table | Rule |
|---|---|---|
| DASH-UQ-001 | student_enrollments | At most one effective active enrollment per student/year |
| DASH-UQ-002 | student_enrollments | Unique active roll within class section |
| DASH-UQ-003 | teachers | staff_id unique |
| DASH-UQ-004 | employees | staff_id unique |
| DASH-UQ-005 | admission_applications | school_id + application_no |
| DASH-UQ-006 | admission_enrollments | application_id and enrollment_id independently unique |
| DASH-UQ-007 | question_versions | question_id + version |
| DASH-UQ-008 | question_papers | exam_subject_id + set_code + version |
| DASH-UQ-009 | candidate_subjects | candidate_id + exam_subject_id |
| DASH-UQ-010 | marks | candidate_subject_id + exam_component_id |
| DASH-UQ-011 | results | candidate_id + version |
| DASH-UQ-012 | results | One effective published version per candidate |

Conditional/effective-time uniqueness requires source-specific partial unique constraints or transactional enforcement; not unconditional uniqueness across historical records. Existing constraints reused.
### 8.7 Database rules (24)
| ID | Requirement |
|---|---|
| DASH-DBR-001 | Reuse source tables. |
| DASH-DBR-002 | Do not duplicate student/staff/admission/marks/results master data. |
| DASH-DBR-003 | All tenant-owned queries scoped to institution. |
| DASH-DBR-004 | Derive institution and permissions on backend. |
| DASH-DBR-005 | Related rows must belong to same tenant. |
| DASH-DBR-006 | Use stable UUID or approved key. |
| DASH-DBR-007 | Deduplicate counts across joins. |
| DASH-DBR-008 | Use historical enrollment for historical years. |
| DASH-DBR-009 | Map source status before active/inactive calculations. |
| DASH-DBR-010 | Handle nullable section, shift and group correctly. |
| DASH-DBR-011 | Share manual/online admission calculation service. |
| DASH-DBR-012 | Distinguish capacity zero from unknown. |
| DASH-DBR-013 | Count only effective published routine slots. |
| DASH-DBR-014 | Separate question identity and versions. |
| DASH-DBR-015 | Paper revision is not new set. |
| DASH-DBR-016 | Include missing marks rows in expected-entry denominator. |
| DASH-DBR-017 | Use effective published result version. |
| DASH-DBR-018 | CMS state follows approved M02 version service. |
| DASH-DBR-019 | Reuse critical_events for activity history. |
| DASH-DBR-020 | Invalidate relevant cache only after successful commit. |
| DASH-DBR-021 | Cache key includes institution, permission scope, applicable filters. |
| DASH-DBR-022 | Same snapshot/filter reconciles report and KPI. |
| DASH-DBR-023 | No unnecessary index/summary table without performance evidence. |
| DASH-DBR-024 | No new table, column, migration or destructive schema change without approval. |

### 8.8 Activity, approvals, alerts, reports and cache storage

- `critical_events` supplies recent activities. Activity status must come from authoritative event/source outcome; not inferred from absent fields. Keep change summaries safe and minimal.
- Pending approvals use actual submitted source workflow (admission_applications/decisions; leave_applications; routine_versions; question_versions/reviews; question_papers/paper_approvals; marks workflow/marks_approvals; result_processing_batches/result_approvals; CMS publication service; promotion_batches). A draft is not automatically a pending task. Common projection: source_module, reference_id, approval_type, submitted_by, submitted_at, priority nullable, status, authorized_action. Unique by source/task identity; no dedicated M03 approval table.
- Alerts derive from current source-defined conditions: over-capacity, workload exceeded, routine conflict, insufficient approved questions, incomplete marks where source policy flags it, failed CMS publication. Stable condition identity and current lifecycle; resolved removes active alert. Ignore obsolete generation diagnostics. Severity/priority and resolved history depend on source policy. Existing event history may not preserve resolved alerts completely; if history is required, propose storage separately, not preapproved.
- Report generation uses authorized query service and consistent snapshot. No required report history/archive table. Generate/download authorization; use original branding and typed values.
- Filter state request/session, existing user_preferences when applicable. No new persistent settings fields preapproved.
- Redis optional only when justified. Key includes institution, permission scope/version, output ID, normalized applicable filters, relevant data version and date/time window when needed. Invalidate on commit, reauthorize on read, isolate stale data and respect revocation. TTL, polling, job mechanism and actual performance target verification deferred. Cache rebuildable from PostgreSQL. No full private profiles, marks sheets or secret question content in Dashboard cache.
- Rejected/unnecessary table proposals: dashboard_statistics, dashboard_student_summary, dashboard_staff_summary, dashboard_activities, dashboard_pending_approvals, dashboard_filter_settings, dashboard_report_history, dashboard_cache (PostgreSQL). dashboard_alerts not justified for active-only output; future history dependency may require shared solution subject to approval. **New permanent M03 tables: 0.**

### 8.9 Source schema gaps (10; not authorization for schema changes)

| Gap ID | Source | Problem | Resolution candidate |
|---|---|---|---|
| DASH-GAP-001 | M21 | Overall grade absent in results | Use authoritative Grade Service; if necessary propose nullable overall_grade VARCHAR(12) in source |
| DASH-GAP-002 | M10/M11 | Confirmation timestamp source | Use authoritative decision/event time; if needed propose confirmed_at |
| DASH-GAP-003 | M12 | Unknown vs zero capacity | Configuration rule or propose nullable capacity |
| DASH-GAP-004 | M17 | Review submission timestamp | Source review event or propose submitted_at |
| DASH-GAP-005 | M20 | Assigned marks entry teacher | Approved assignment/permission service |
| DASH-GAP-006 | M02 | Publication date/expiry/updated by | Authoritative publication service mapping |
| DASH-GAP-007 | All approval sources | Priority may be absent | Source-defined priority; no fabricated value |
| DASH-GAP-008 | Alert sources | Severity/resolved history incomplete | Verify condition/event history; separately propose storage only if needed |
| DASH-GAP-009 | M06/M07/M08 | Effective historical status | History/as-of date policy |
| DASH-GAP-010 | M17/M13 | Curriculum-to-year relation | Finalize M13 mapping |

## 9. UI/UX design specification

All 11 approved wireframes are specified as ordered page layouts in section 3. Reuse `dashboard.html` shell and original logo asset. Existing source has 236px desktop sidebar, 69px topbar, 14px card radius, soft shadow, blue gradients, decorative shapes, search, notification and admin profile. Preserve design, replace old red branding accents with approved Emerald; keep semantic error red only. No changes to actual logo. In conceptual preview logo was placeholder, not a new asset. UI text may be Bangla/English; exact font selection and actual browser rendering still to validate. Original source uses Arial/Helvetica, previous M01/M02 font proposals Inter/Hind Siliguri; avoid inconsistent fonts.

### 9.1 Master palette

| Token | Hex | Usage |
|---|---|---|
| Primary Blue | #103E80 | Main navigation, header, headings |
| Emerald Green | #059669 | Primary action, active menu, success, decorative accent |
| Gold | #FFD21A | Highlights and pending/decorative accent |
| Background | #F5F7FB | Workspace surface |
| White | #FFFFFF | Cards and forms |
| Text | #172B4D | Primary text |

Darker emerald #047857 can be used for readable small white text. Semantic error red #B4232D or approved equivalent; no red branding. Pending gold background uses dark text. Supplemental status tints are variants of approved palette; actual contrast verification pending.

### 9.2 Design requirements (15)

| ID | Requirement |
|---|---|
| DASH-DS-001 | Follow existing Master Layout. |
| DASH-DS-002 | Preserve blue gradient Sidebar and menu style. |
| DASH-DS-003 | Preserve Topbar search, notification and profile. |
| DASH-DS-004 | Use original school logo unchanged. |
| DASH-DS-005 | Use approved background color. |
| DASH-DS-006 | Use consistent rounded KPI card, shadow and icon style. |
| DASH-DS-007 | Charts follow approved palette. |
| DASH-DS-008 | Tables use common header, row, borders, pagination. |
| DASH-DS-009 | Filters reuse dropdown/search/date picker design. |
| DASH-DS-010 | Buttons reuse primary and secondary designs. |
| DASH-DS-011 | Consistent typography hierarchy. |
| DASH-DS-012 | Status indicators use semantic colors and text. |
| DASH-DS-013 | Reports retain school branding and typography. |
| DASH-DS-014 | Support desktop, tablet and mobile. |
| DASH-DS-015 | Reuse design components; no separate design system. |

### 9.3 Reusable components (20; reuse M02 where possible)
| Component ID | Name | Use |
|---|---|---|
| DASH-UI-001 | Master Sidebar | All pages |
| DASH-UI-002 | Master Topbar | All pages |
| DASH-UI-003 | School Identity | Logo and school name |
| DASH-UI-004 | Page Heading & Breadcrumb | All pages |
| DASH-UI-005 | Academic Filter Bar | Academic pages |
| DASH-UI-006 | Advanced Filter Panel | Applicable pages |
| DASH-UI-007 | KPI Card | 36 KPIs |
| DASH-UI-008 | Progress Indicator | Marks, capacity, workload |
| DASH-UI-009 | Bar Chart | Numeric distribution |
| DASH-UI-010 | Donut Chart | Distribution |
| DASH-UI-011 | Line Chart | Trends |
| DASH-UI-012 | Data Table | 16 tables |
| DASH-UI-013 | Status Indicator | Workflow status |
| DASH-UI-014 | Quick Action | Authorized source links |
| DASH-UI-015 | Search & Pagination | Large lists |
| DASH-UI-016 | Activity List | Recent activities |
| DASH-UI-017 | Alert & Approval Component | P01/P10 |
| DASH-UI-018 | Calendar & Upcoming Events | P01 |
| DASH-UI-019 | Report Preview & Export | 7 reports |
| DASH-UI-020 | Feedback & Data State | Loading/empty/error/restricted/N/A/stale |

### 9.4 Shared layout wireframe

```text
DESKTOP (full width)
+----------------------+--------------------------------------------------------+
| Original logo/name   | Menu toggle     Search     Notification     Admin     |
| Blue gradient sidebar+--------------------------------------------------------+
| Dashboard submenu    | Breadcrumb / page heading                            |
| Source module menus  | Relevant filters (year/medium/class/etc; advanced)    |
| ...                  +--------------------------------------------------------+
|                      | KPI 1         KPI 2         KPI 3         KPI 4       |
|                      | Remaining KPI cards when required                     |
|                      +---------------------------+----------------------------+
|                      | Chart / primary panel     | Chart / secondary panel   |
|                      +---------------------------+----------------------------+
|                      | Ordered page-specific tables / actions / states       |
|                      | Pagination / applicable drill-down                    |
| Gold + Emerald wave  | Consistent footer                                      |
+----------------------+--------------------------------------------------------+

MOBILE
+----------------------------------+
| Drawer button | Search | Profile |
| Page heading / breadcrumb        |
| Collapsible applicable filters   |
| KPI 1          | KPI 2            |
| KPI 3          | KPI 4            |
| Remaining KPIs (1/2 columns)     |
| Chart / panel (single column)    |
| Scrollable table + pagination    |
| Applicable actions / feedback    |
+----------------------------------+
```

Desktop >1250px full shell, 4 KPI columns; 1001–1250 compact panels; 721–1000 tablet, 2 KPI columns; <=720 mobile drawer; very narrow ~360px allow single KPI column. Charts stack; table columns are not silently dropped. Preserve focus, keyboard navigation, safe touch targets, no horizontal overflow outside intended table/preview scroll. Search, filters, pagination, action and report preview design follow approved controls, not new functions. Source links independently authorize. Report preview uses original branding, clear title and filter summary, summary metrics and approved columns/chart, generation metadata, page number. Excel values retain native numeric type. No fake KPI trends, no fake activity or data when unavailable.

### 9.5 UI status states

| State | Appearance / behaviour |
|---|---|
| Active, Approved, Published | Emerald / explicit label |
| Pending, Awaiting Review | Gold tint and dark text |
| Draft, Inactive | Neutral |
| Upcoming, Scheduled | Blue |
| Failed, Error, Rejected | Semantic red / label |
| Loading | Skeleton/progress, no misleading zero |
| Empty | Valid query with no records; actual 0 where applicable |
| Unavailable | N/A and reason |
| Error | Safe error message and Retry |
| Restricted | Hide unauthorized widget/action; direct access restricted |
| Stale | Authorized cached result with as-of time; no stale disclosure on revoked permissions |

### 9.6 UI/UX rules (20)

| ID | Requirement |
|---|---|
| DASH-UX-001 | Use original Dashboard HTML as design reference. |
| DASH-UX-002 | Preserve six approved primary color tokens. |
| DASH-UX-003 | Do not alter original school logo. |
| DASH-UX-004 | Reuse one Sidebar and Topbar across pages. |
| DASH-UX-005 | Reuse component design; avoid duplicate variants. |
| DASH-UX-006 | Show clear page title and current location. |
| DASH-UX-007 | Display only applicable filters. |
| DASH-UX-008 | Reset invalid dependent filters when parent changes. |
| DASH-UX-009 | KPI card shows accurate label, value and applicable unit. |
| DASH-UX-010 | Chart labels, legends and tooltips must be clear. |
| DASH-UX-011 | Retain all approved data table columns. |
| DASH-UX-012 | Large tables use pagination and applicable search. |
| DASH-UX-013 | Do not display unauthorized actions. |
| DASH-UX-014 | Distinguish loading, empty, error, restricted and N/A states. |
| DASH-UX-015 | Do not rely on color alone for status/error meaning. |
| DASH-UX-016 | Mobile sidebar drawer and responsive card grid. |
| DASH-UX-017 | Render Bangla and English correctly. |
| DASH-UX-018 | Keyboard navigation, focus indicators and readable contrast. |
| DASH-UX-019 | PDF/Excel use same school branding. |
| DASH-UX-020 | No unapproved page, KPI, filter or feature. |

## 10. Acceptance test inventory (81 cases)

30 business + 16 integration + 20 database + 15 UI tests. All are specifications, not executed tests. Implementation owner must supply actual fixture, result, evidence and acceptance before closing each step.

### 10.1 Business rule acceptance tests (30)

| Test ID | Scenario | Expected result |
|---|---|---|
| DASH-TC-001 | Student assigned multiple subjects | Count once |
| DASH-TC-002 | Student promoted to next year | New year new class; old year preserved |
| DASH-TC-003 | Academic year changed | Corresponding year data |
| DASH-TC-004 | Medium changed | Applicable outputs change |
| DASH-TC-005 | Class changed and section becomes invalid | Reset section |
| DASH-TC-006 | School without section | Student statistics works |
| DASH-TC-007 | School without shift | Applicable data works |
| DASH-TC-008 | From date after to date | Validation error |
| DASH-TC-009 | Teacher assigned multiple mediums | Count once in total teachers |
| DASH-TC-010 | Pending leave | Not approved leave count |
| DASH-TC-011 | Employee with multiple duties | Count once |
| DASH-TC-012 | Manual and online admission | Shared rules |
| DASH-TC-013 | Repeated admission approval request | No duplicate admission/count |
| DASH-TC-014 | Capacity exceeded | Applicable alert |
| DASH-TC-015 | Capacity undefined | Available seats N/A |
| DASH-TC-016 | Draft routine saved | No effective schedule change |
| DASH-TC-017 | Holiday | Scheduled class count follows effective rules |
| DASH-TC-018 | Teacher workload exceeded | Workload alert |
| DASH-TC-019 | Three question versions | One question identity |
| DASH-TC-020 | Approved question with pending revision | Correct approved and pending count |
| DASH-TC-021 | Cancelled exam | Not upcoming/ongoing |
| DASH-TC-022 | Valid zero marks | Completed entry |
| DASH-TC-023 | Missing marks | Pending entry |
| DASH-TC-024 | Incomplete result | Not falsely included in final pass rate |
| DASH-TC-025 | No final results | Pass rate N/A |
| DASH-TC-026 | Revised result published | Latest effective result once |
| DASH-TC-027 | Published CMS content has new draft | Stable identity and correct publication state |
| DASH-TC-028 | Unauthorized report URL access | Denied |
| DASH-TC-029 | Same filter/snapshot KPI and report | Equal calculations |
| DASH-TC-030 | Source query fails | Error state, no false count |

### 10.2 Integration tests (16)
| Test ID | Scenario | Expected result |
|---|---|---|
| DASH-IT-001 | Admission confirmed | Student/admission/seat statistics update correctly |
| DASH-IT-002 | Admission transaction fails | No false dashboard change |
| DASH-IT-003 | Same admission event delivered twice | No duplicate count |
| DASH-IT-004 | Multiple teaching assignments | Distinct total teachers |
| DASH-IT-005 | Leave approved then cancelled | Leave KPI updates correctly |
| DASH-IT-006 | Draft routine published | Schedule changes only after publication |
| DASH-IT-007 | New question version approved | Correct unique identity/version count |
| DASH-IT-008 | Paper revision saved | Not counted as new set |
| DASH-IT-009 | Marks entry completed | Progress increases, published results unchanged |
| DASH-IT-010 | Corrected result published | Latest effective result counted |
| DASH-IT-011 | Published CMS content with new draft | Correct identity/publication status |
| DASH-IT-012 | Permission revoked | No unauthorized cached data |
| DASH-IT-013 | Cross-institution request | Denied |
| DASH-IT-014 | One source module fails | Other successful outputs remain available |
| DASH-IT-015 | Student promotion applied | Target year updated and history preserved |
| DASH-IT-016 | Export with same filter/snapshot | Report equals dashboard |

### 10.3 Database tests (20)
| Test ID | Scenario | Expected result |
|---|---|---|
| DASH-DBT-001 | Multiple student academic records | Correct year count |
| DASH-DBT-002 | Duplicate active enrollment | Constraint rejects |
| DASH-DBT-003 | Nullable section and shift | Query works |
| DASH-DBT-004 | Cross-school reference | Prevented |
| DASH-DBT-005 | Teacher multiple assignments | Distinct count |
| DASH-DBT-006 | Overlapping approved leave for same staff | Count once |
| DASH-DBT-007 | Duplicate confirmation | Single enrollment |
| DASH-DBT-008 | Undefined capacity | N/A |
| DASH-DBT-009 | Draft and published routine | Effective published count only |
| DASH-DBT-010 | Multiple question versions | Distinct question count |
| DASH-DBT-011 | Approved question pending revision | Both stats correctly calculated |
| DASH-DBT-012 | Paper revision | Set count unchanged |
| DASH-DBT-013 | Expected mark with no record | Pending entry |
| DASH-DBT-014 | Marks value zero | Valid completed entry |
| DASH-DBT-015 | Duplicate component marks | Constraint rejects |
| DASH-DBT-016 | Revised published result | Latest effective version |
| DASH-DBT-017 | New draft of published CMS | One content identity |
| DASH-DBT-018 | Permission change and cache | No unauthorized disclosure |
| DASH-DBT-019 | Database rollback | KPI unchanged |
| DASH-DBT-020 | Same data snapshot KPI/report | Equal calculation |

### 10.4 UI acceptance tests (15)
| Test ID | Scenario | Expected result |
|---|---|---|
| DASH-UT-001 | Master theme | Approved palette/layout retained |
| DASH-UT-002 | School logo | Original SVG unchanged |
| DASH-UT-003 | Navigation | All 11 pages accessible as authorized |
| DASH-UT-004 | KPI coverage | 36 KPIs mapped correctly |
| DASH-UT-005 | Chart coverage | 15 charts mapped correctly |
| DASH-UT-006 | Table coverage | 16 tables and approved columns |
| DASH-UT-007 | Filter applicability | Only applicable outputs change |
| DASH-UT-008 | Desktop | Card/panel alignment correct |
| DASH-UT-009 | Tablet | No unnecessary overflow |
| DASH-UT-010 | Mobile | Drawer and scrollable table |
| DASH-UT-011 | Permission UI | Unauthorized action absent |
| DASH-UT-012 | Output states | Zero/loading/error/N/A distinct |
| DASH-UT-013 | Report design | Seven PDF/Excel reports correctly branded |
| DASH-UT-014 | Bangla/English | Correct rendering without broken text |
| DASH-UT-015 | Accessibility | Keyboard/focus/contrast validated |

## 11. Approval and change history

| Step | Decision | Status |
|---|---|---|
| M03-01 | 30 functions | Owner approved; original name-to-ID recovery unresolved |
| M03-02 | 11 page inventory | Approved initially; latest Output Rev 02 governs P09–P11 layout |
| M03-03 | Page structure/filter applicability | Approved; original full matrix comparison pending |
| M03-04 | 42 input IDs | Approved; latest approved DB mapping retained |
| M03-05 | Output Revision 02: 85 outputs, 15 design requirements, 19 dependency mappings | Approved by owner |
| M03-06 | 100 business rules, 30 tests, calculations/filters/dependencies | Approved by owner |
| M03-07 | 19 contracts, common data contracts, 85 mapping, 20 events, 24 rules, 16 tests, findings | Approved by owner |
| M03-08 | Zero new tables, 42 input/85 output mappings, 20 index candidates, 12 unique constraints, 24 database rules, 20 tests, 10 gaps | Approved by owner; not DDL authorization |
| M03-09 | 11 wireframes, 20 reusable components, 20 UX rules, 15 tests, responsive layout, design protection | Approved by owner |
| M03-10 | Final documentation consolidation | Delivered for owner acceptance |

### Outstanding verification and implementation boundaries

1. Recover exact original DASH-F01–F30 names and mapping; 30 capability descriptions in section 2 are document-only reconstruction. Reconcile original page and 42-field mapping against latest owner-approved decisions. P09–P11 revised as explicitly approved later; do not lose original approval/activity/alert capabilities. No silent reassignment.
2. Resolve 10 schema gaps in section 8.9 in responsible source modules; validate real schema/data dictionary/indexes, FK cardinality and same-tenant constraints in STEP 00.06. A candidate column, index or future alert-history table is not an approved physical change.
3. Complete M04 timezone/calendar and M05 permission scopes; define source approval/task states, effective status timing, marks component rules, capacity, question version/paper set identity and M21 grade rules. No fabricated status or historical data. Actual role matrix belongs to M05.
4. The original `dashboard.html` has old red branding; design approval requires Emerald replacing red branding, not logo alteration. Actual browser/contrast/accessibility/mobile verification and PDF/Excel generation remain unexecuted. Wireframes are conceptual/textual, not production-ready rendered pages. Sample data from previews are not fixtures or institution facts. Some original conceptual charts/preview figures were illustrative and not globally reconciled; use consistent test fixtures during implementation.
5. No code files, GitHub commits, actual PostgreSQL schema, migrations, Redis config, production output or runtime tests have been changed/executed by this documentation task. Full integration depends on source modules being implemented. Any material change requires owner approval.

## 12. AI handover and next approval gate

Use this document with Master SRS, Master Database Design, M01/M02 accepted final specifications and the AI Master Prompt. Before any development step, present objective, exact approved inputs/outputs, rules, dependencies, schema changes (if any), files affected, UI and acceptance tests. Wait for explicit APPROVE STEP. Implement only approved scope, report actual tests and blockers, then wait for ACCEPT STEP. Never advance or invent an approved requirement. Retain changelog and traceability IDs.

Current state: 9 of 10 M03 requirement steps approved; final document submitted for acceptance. On explicit acceptance, M03 requirements can be marked accepted with recorded unresolved verification tasks. M01 and M02 previously accepted; 3/27 modules would then be accepted for requirements, 24 remaining. Next module under the current serial STEP 00.02 workflow is M04 — School Configuration, Function List; do not start until owner directs/accepts M03. No coding until requirements/technical gates are authorized.

## Source references

- School_Management_Master_Plan(1).md / Master SRS V3.0 and Master Database Design V1.0 (baseline).
- M01_Public_Website_Final_Specification_V1.0.md, M02_Content_Management_System_Final_Specification_V1.0.md (accepted design and source ownership overlay).
- Owner-approved M03 conversation revisions: Output Revision 02, Business Rules Revision 01, Module Integration Revision 01, Database Mapping Revision 01, UI/UX Wireframe Revision 01, and explicit approvals.
- Existing GitHub dashboard.html, source blob SHA as stated in section 1.

**End of M03 — Final Specification V1.0.**

