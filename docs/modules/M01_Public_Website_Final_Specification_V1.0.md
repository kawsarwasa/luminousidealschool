# M01 — Public Website | Final Module Specification

**Project:** Luminous Ideal School — School & College Management System  
**Roadmap:** Phase 00 / STEP 00.02 (M01–M05 requirements review)  
**Version:** 1.0 | **Date:** 08 December 2026 | **Package:** Basic only  
**Status:** Compiled from owner-approved M01 decisions; final document acceptance pending. No production implementation or migration.

## 1. Purpose, scope and sources

M01 is the public-facing bilingual website. Visitors can see approved institution and academic information without login. Private results and admission tracking require secure verification. M01 presents information owned by other modules; it does not duplicate master records or calculate results.

Approved scope: Kindergarten, primary, secondary, HSC college, school & college; Bangla Version, English Version, English Medium. A single institution may operate any combination of those versions. The project retains 27 modules and one Basic package; M16 is Printable ID Card, not RFID. Deployment model remains pending. No attendance, accounts/fees/payroll, homework/assignment, textbook/scholarship, library/inventory/purchase management, AI question generation, online exams, guardian portal, SMS, payments, separate government reports, multi-campus, package upgrades or transport/hostel/canteen management. Public descriptions of physical facilities do not activate excluded management modules.

Source baseline: `School_Management_Master_Plan(1).md`, Master SRS V3.0 / DB Design V1.0, M01 lines 15–31; M02 33–50; M04 69–85; M05 87–103; M06–M08 105–157; M11–M15 195–283; M20–M21 357–391; M27 483–499; Roadmap lines 3713–3736. `STEP_00_01_Revision_03_Documentation.zip` provides the revised scope decision overlay. Where the older baseline conflicts, approved subsequent decisions take precedence. This document is an M01 overlay, not a rewrite of the complete Master SRS.

## 2. Approved function list

| Domain | Functions |
|---|---|
| Institution | Homepage, About, institution information (EIIN, board, established year), Principal/Chairman messages |
| Staff and governance | Teacher Directory, Employee Directory, Managing Committee introduction |
| Academics | Academic Programs, aggregate Statistics, Class Routine, Exam Routine, Syllabus, private verified Result, Academic Calendar |
| Admission | Admission information, online application, secure application tracking |
| Publications | Notices/list/details, photo and video gallery, achievements, facilities, downloads |
| Contact | Approved address, official phone/email, location |
| Access and language | Login (M05), Bangla/English language switch |

## 3. Page inventory, structure, inputs, outputs and data mapping

23 templates, not 23 independent services. Common header/navigation/footer on all public pages; breadcrumb except home. Admission Form/Status are implemented by M11; Login by M05. Table references are the principal source tables, not exhaustive SQL joins. Shared branding/menu/media and authorization apply throughout. Section, shift and group are conditional on institution configuration.

| ID | Page / URL | Ordered content and actions | User inputs | Outputs | Principal source tables / module |
|---|---|---|---|---|---|
| P01 | Homepage `/` | Hero banner → About/statistics + academic programs → principal message + admissions steps → facilities → notices/events → testimonials/FAQ → footer; Explore Academics, Apply Now, View All | None beyond common language | Dynamic approved text/photos/counts/links | schools, school_settings, cms_banners, cms_home_sections, cms_pages, cms_notices, cms_messages, cms_facilities, cms_albums, cms_gallery_items, student_enrollments; M02/M04/M06 |
| P02 | About `/about/` | History, mission, vision, EIIN/board/established year; View Academics | None | Text/image/profile | schools, school_settings, education_boards, cms_pages; M02/M04 |
| P03 | Messages `/messages/` | Principal and Chairman profile/photo/designation/message | None | Two message sections | cms_messages, media_files; M02 |
| P04 | Teachers `/teachers/` | Search/filter, approved profile cards, pagination | Keyword, Subject; Medium/Version filter (wireframe) | Name, designation, subject, permitted photo | staff, teachers, staff_public_profiles, teacher_assignments, class_sections, class_subjects, subjects; M02/M07/M12 |
| P05 | Employees `/employees/` | Search, profile cards, pagination | Keyword | Name, designation, permitted photo | staff, employees, staff_public_profiles; M02/M08 |
| P06 | Committee `/committee/` | Member cards, introduction | None | Name, designation, permitted photo | cms_committee_members, media_files; M02 |
| P07 | Academics `/academics/` | Enabled Medium/Version cards, configured classes/curriculum, group and aggregate statistics; View Syllabus | Optional presentation selection, where applicable | Program cards and aggregate statistics by class/medium | school_mediums, classes, class_sections, class_subjects, student_enrollments; M04/M06/M12/M13 |
| P08 | Admission `/admission/` | Session, eligibility, schedule, documents, instructions; Apply Online | None | Approved text and published PDF | admission_sessions, admission_class_capacity, cms_pages; M02/M11 |
| P09 | Online Admission `/admission/apply/` | Academic selection → student → guardian → documents → declaration → preview → submit | M11-owned form fields | Application ID, confirmation, secure tracking reference/receipt, print/PDF | admission_sessions, admission_class_capacity, admission_applications, admission_application_profiles, admission_application_guardians, admission_documents, admission_tracking_tokens; M11 |
| P10 | Admission Status `/admission/status/` | Verification form → authorized status → receipt | Application ID and secure tracking reference | Own application status, submitted date, approved next instructions and receipt | admission_applications, admission_decisions, admission_tracking_tokens; M11 |
| P11 | Notices `/notices/` | Search/category → notice list → pagination; View Details | Keyword, Notice Category | Title, category, publish date | cms_notices, cms_categories; M02 |
| P12 | Notice Details `/notices/:slug/` | Title, published date, details, attachments; Download/Back | Route slug | Published notice and permitted attachments | cms_notices, notice_attachments, media_files; M02 |
| P13 | Class Routine `/class-routine/` | Academic filters → view → schedule table(s); Print/PDF | Year, Medium, Class; optional Section/Shift; applicable Group | Day, actual time, subject, class, room; separated by combination | routine_versions, routine_slots, class_sections, class_subjects, subjects, classrooms, period_settings; M12/M14 (M15 via M14) |
| P14 | Exam Routine `/exam-routine/` | Academic/exam filters → schedule; Print/PDF | Year, Medium, Class, Exam; applicable Group, optional Section/Shift where relevant | Date, time, subject, class and applicable scope | exams, exam_classes, exam_subjects, exam_schedules, class_sections; M20 |
| P15 | Syllabus `/syllabus/` | Academic/subject filters → syllabus; View/Download | Year, Medium, Class, Subject; applicable Group | Published class/subject syllabus, text/PDF | syllabuses, curricula and related curriculum-subject/chapter/topic tables; M13 |
| P16 | Result `/results/` | Academic/exam filters → Student Code → verified identity → authorized result; Print | Year, Medium, Class, Exam, Student Code, verified session; applicable Group | Own published subject marks, grades, totals/GPA/status as provided by M21 | students, student_enrollments, results, subject_results, result_publications; M05/M06/M21 |
| P17 | Calendar `/calendar/` | Academic year, month navigation, calendar and holiday list | Year; UI month navigation | Published holidays and important approved dates | academic_years, working_days, school_holidays; M04 |
| P18 | Gallery `/gallery/` | Photo/Video tabs, album/media grid, details | Tab selection | Permitted photo albums/videos | cms_albums, cms_gallery_items, cms_videos, media_files; M02 |
| P19 | Achievements `/achievements/` | Achievement cards/details | None | Approved title, photo, date, description | cms_achievements, media_files; M02 |
| P20 | Facilities `/facilities/` | Facility cards/details | None | Approved photos/descriptions | cms_facilities, media_files; M02 |
| P21 | Downloads `/downloads/` | Search/category, file list, pagination | Keyword, Category | File title/category/date; published file download | cms_downloads, cms_categories, media_files; M02 |
| P22 | Contact `/contact/` | Official address, phone/email, location map; call/email/directions | None | Approved institutional contact/location | schools, school_settings, cms_pages; M02/M04 |
| P23 | Login `/login/` | Credentials, show password, MFA where applicable, submit | Username/password and applicable MFA (M05) | Generic login status/error or authorized redirect | users, user_roles, roles, permissions, user_sessions; M05 |

### Navigation

Home; About (Institution Information, Principal & Chairman, Teachers, Employees, Committee, Facilities); Academics (Academic Programs, Class Routine, Exam Routine, Syllabus, Result, Calendar, Downloads); Admission (Information, Apply Online, Application Status); Notices; Gallery (Photo/Video, Achievements); Contact; Login. Common Apply Now CTA and language switch. Menu and ordering managed by M02; route targets validated. Gallery tabs and messages share pages; aggregate statistics are part of Homepage/Academics rather than a new route. No contact submission form was approved.

## 4. Input specification — Revision 02

R = required for the relevant operation; O = optional; C = conditional. Preserve WEB-001–011 from master; WEB-012/013 are documentation identifiers assigned to the approved additions (new IDs, not existing master IDs).

| Field ID | Key | Type | Requirement / validation |
|---|---|---|---|
| WEB-001 | academic_year_id | FK select | R for academic filters; enabled/relevant school year; published historical data may be selected when authorized |
| WEB-002 | class_id | FK select | R when querying class-specific data; compatible with year and medium |
| WEB-003 | section_id | FK select | O; valid for selected combination; hide if not configured |
| WEB-004 | shift_id | FK select | O; valid for selected combination; hide if not configured |
| WEB-005 | exam_id | FK select | C; R for exam/result view; applicable published exam |
| WEB-006 | student_code | Text | C; R for student result lookup where required; not an authentication secret |
| WEB-007 | verified_session | Server authentication state | C; required for private result; cannot be supplied/trusted as a plain client flag |
| WEB-008 | subject_id | FK select | C; required when syllabus selection needs subject; optional directory filter |
| WEB-009 | keyword | Text | O; bounded/validated search; safe ORM query |
| WEB-010 | notice_category | FK select | O; published notice category (download category uses M02 category data) |
| WEB-011 | language | Select | O; Bangla default, English alternative; independent of academic medium |
| WEB-012 | medium_id | FK select | R for academic selection; enabled compatible medium; auto-select only option |
| WEB-013 | group_id | FK select | C; only configured applicable groups |

Dropdowns are dynamically sourced, not hardcoded. Parent changes clear incompatible child values; backend revalidates all IDs and school scope. Optional Section/Shift means all matching published combinations for read-only filters; no implicit choice or multiple enrollment for admissions. For an actual application or enrollment the relevant valid combination must be determined, including section/shift where needed by M11/M06. This distinction is an implementation clarification of approved rules, not a new admission policy. Group selection similarly follows actual academic setup. M11 owns required name/DOB/gender/guardian/address, conditional birth registration/photo/parent/documents, optional previous school and declaration. M05 owns credentials and applicable MFA. No duplicate input definitions for these modules. Numeric limits and precise admission rules to be finalized by owning module.

## 5. Output specification

Page-wise outputs in §3 are normative. Key output contracts:

- OUT-01 Class Routine: institution logo/name, year, medium, class, applicable section/shift/group; weekdays, period actual times, subjects and rooms; print and PDF. Multiple combinations are separately labelled, never merged into one misleading schedule.
- OUT-02 Student Result: verified student's name/code, historical academic context, exam and published subject results, full/obtained marks, grades/GP, total/GPA/overall status only where applicable. Print permitted for own result. Official marksheet is owned by M22, not generated independently by M01. M21 is the sole calculation/publication source. Missing/absent/withheld must not be treated as zero or exposed contrary to publication rules.
- OUT-03 Admission Confirmation: successful submission only after commit; application ID, submitted date, applicant name/class/medium/session, initial status, receipt and secure tracking instructions. Reference must not be exposed in public URL/logs/cache. Submission is not admission approval.
- All public documents use approved institution logo and details; print layouts omit navigation/actions. Only approved/public files downloadable. Language fallback uses approved content; no fabricated translation. Empty/error states do not reveal private data. No standalone administrative reports in M01.

## 6. Business Rules — Revision 02 (66 approved rules)

| ID | Rule |
|---|---|
| WEB-BR-001 | Only approved and published content is visible publicly. |
| WEB-BR-002 | Draft content is hidden from public visitors. |
| WEB-BR-003 | Scheduled content is not public before its publish time. |
| WEB-BR-004 | Unpublished or expired content is removed from public visibility. |
| WEB-BR-005 | Homepage section enable/disable/order is managed in CMS. |
| WEB-BR-006 | Navigation menu/submenu is managed in CMS. |
| WEB-BR-007 | Support Bangla Version, English Version, English Medium. |
| WEB-BR-008 | Display enabled institution Medium/Version options only. |
| WEB-BR-009 | Auto-select when exactly one applicable medium is enabled. |
| WEB-BR-010 | Class options depend on Medium/Version. |
| WEB-BR-011 | Section is optional; no forced dummy section. |
| WEB-BR-012 | Shift is optional; no forced dummy shift. |
| WEB-BR-013 | Group shown only where applicable. |
| WEB-BR-014 | Academic Configuration must not be hardcoded. |
| WEB-BR-015 | Parent selection updates and validates dependent dropdowns. |
| WEB-BR-016 | Unselected Section/Shift returns separately labelled matching published information (read-only filters). |
| WEB-BR-017 | Teacher and employee details come from owning modules. |
| WEB-BR-018 | Do not recreate a duplicate profile for the website. |
| WEB-BR-019 | Public directory shows only authorized published profiles. |
| WEB-BR-020 | Personal phone, salary, NID and private documents are not public. |
| WEB-BR-021 | Student/teacher counts derive from database records. |
| WEB-BR-022 | Statistics expose aggregates, not individual private details. |
| WEB-BR-023 | Accept applications only under active valid Admission Session. |
| WEB-BR-024 | Disable application action when admission is closed; enforce on backend too. |
| WEB-BR-025 | Reject submissions missing required information. |
| WEB-BR-026 | Generate unique Application ID upon successful submission. |
| WEB-BR-027 | Application submission is not confirmed admission. |
| WEB-BR-028 | Require secure tracking credential/verified access to application status. |
| WEB-BR-029 | Applicant information and documents are private. |
| WEB-BR-030 | Admission processing and approval owned by M10/M11. |
| WEB-BR-031 | Only published class routines displayed. |
| WEB-BR-032 | Only published exam routines displayed. |
| WEB-BR-033 | Only published syllabuses displayed. |
| WEB-BR-034 | Only approved and published results displayed after authorization. |
| WEB-BR-035 | Student Code alone cannot authorize private result access. |
| WEB-BR-036 | Student cannot access another student's private result. |
| WEB-BR-037 | M01 does not calculate results. |
| WEB-BR-038 | Show latest applicable published version of revised routine/result; preserve history. |
| WEB-BR-039 | Public visitor cannot change administrative master data. |
| WEB-BR-040 | Changing URL/ID must not expose private data. |
| WEB-BR-041 | Validate upload type, size and content in owning module. |
| WEB-BR-042 | Protect against SQL injection, XSS and CSRF. |
| WEB-BR-043 | Rate-limit login, admission submission and result verification. |
| WEB-BR-044 | Securely hash passwords; never store plaintext. |
| WEB-BR-045 | Redirect to portal allowed by effective permissions. |
| WEB-BR-046 | No public caching of private result or admission documents. |
| WEB-BR-047 | Support Bangla and English UI/content. |
| WEB-BR-048 | Bangla is default website language. |
| WEB-BR-049 | Missing translation falls back to approved language content. |
| WEB-BR-050 | Consistent approved branding/design system across pages. |
| WEB-BR-051 | Responsive desktop, tablet and mobile experience. |
| WEB-BR-052 | Optimize images and lazy-load when appropriate (not critical hero/LCP asset). |
| WEB-BR-053 | Paginate long lists. |
| WEB-BR-054 | Show clear empty states. |
| WEB-BR-055 | Print/PDF use approved institution details and logo. |
| WEB-BR-056 | Invalidate/update relevant public cache on committed content change. |
| WEB-BR-057 | Institution may operate multiple Medium/Version options together. |
| WEB-BR-058 | Student has one effective enrollment per academic year; preserve past enrollment. |
| WEB-BR-059 | Teacher may be eligible for multiple Medium/Version options. |
| WEB-BR-060 | Teacher has one master profile across all Medium/Version assignments. |
| WEB-BR-061 | Check teacher time overlap across all Medium/Version combinations, not merely matching period numbers. |
| WEB-BR-062 | Calculate total teacher workload across all Medium/Version assignments. |
| WEB-BR-063 | Teacher permissions derive from actual assigned class/subject and authorized role. |
| WEB-BR-064 | Student roll, routine, syllabus, question paper and result follow applicable academic configuration. |
| WEB-BR-065 | Student statistics can be broken down by Medium/Version and combined. |
| WEB-BR-066 | Combined teacher statistics count each teacher once. |

Cross-module applicability: BR-007–016, BR-057–066 are system-wide academic decisions, not M01-only behavior. BR-041–046 use M05/M11 and owning module controls; no duplicate authentication subsystem. Rate limits, identity verification method, exact cache implementation and permission matrix remain pending their owning steps.

## 7. Module Integration — Revision 01

| ID | Source | Public impact |
|---|---|---|
| INT-001 | M02 CMS | Content, menus, banners, notices, galleries |
| INT-002 | M04 Configuration | Branding, institution information, year, mediums, calendar |
| INT-003 | M05 User & Permission | Login, identity verification, permission-scoped access |
| INT-004 | M06 Student | Aggregate student statistics |
| INT-005 | M07 Teacher | Published teacher directory, aggregate counts |
| INT-006 | M08 Employee | Published employee directory |
| INT-007 | M11 Online Admission | Submission and secure tracking; M10 shares workflow |
| INT-008 | M12 Class & Subject | Valid academic options/programs |
| INT-009 | M13 Curriculum | Published syllabus |
| INT-010 | M14 Manual Routine | Published routine |
| INT-011 | M15 Automatic Routine | Draft passes through M14 approval/publication; no direct publication |
| INT-012 | M20 Examination | Published exam schedule |
| INT-013 | M21 Result | Authorized published result |

Integration architecture: Django templates + HTMX + JS → Django views and permission checks → module service layer → Django ORM → PostgreSQL. Modular monolith, shared database, module ownership; no separate servers per module required. Framework/library versions and compatibility are deferred to Phase 01. Design is planned, not implemented.

| Event | Expected effect (after successful authorized commit) |
|---|---|
| Institution Logo Updated | Update public branding/new documents; issued snapshots unchanged |
| Notice Published | Homepage and notice board reflect approved publication |
| Teacher Profile Published | Update public directory; registration alone does not publish |
| Student Admission Completed | Update enrollment-based aggregate statistics |
| Teacher Assignment Changed | Flag affected routines/permissions for revalidation; no silent published version overwrite |
| Routine Published | Public routine and permitted portal views update |
| Syllabus Published | Public syllabus view updates |
| Result Published | Authorized result access becomes available |
| Student Promotion Completed (M27) | Target enrollment and current stats update; history preserved |
| Content Unpublished | Remove public visibility including cached/direct file access as applicable |

IR-001 one input reused; IR-002 single source owner; IR-003 no M01 master-data mutation; IR-004 authorized service reads; IR-005 validate year/medium compatibility; IR-006 transaction for important writes; IR-007 idempotent repeated event handling; IR-008 log integration errors without leaking private data; IR-009 no draft/unauthorized exposure; IR-010 preserve historical versions. Event delivery/retry and cache mechanics finalized later. Read-only views may query the authoritative committed records directly through approved service interfaces.

## 8. Database Mapping — Revision 01

Page-to-table mapping is in §3. M01 requires no duplicate student, teacher, result or CMS tables. The following are selected shared schema definitions, not migrations or final DDL. Inherited `id` UUID and `school_id` scope follow the master common columns where applicable.

| Table | Key fields and constraints |
|---|---|
| school_mediums | id, school_id, name, code, is_enabled; unique school/code |
| academic_years | school/year configuration; active year and history controlled by M04 |
| class_sections | id, school_id, academic_year_id, medium_id, class_id, nullable section_id, nullable shift_id, nullable group_id, capacity >= 0, status; unique (year,class,section,shift,medium,group) with NULLs treated as equal |
| class_subjects | id, school_id, academic_year_id, class_id, medium_id, nullable group_id, subject_id, subject_type, nullable weekly_periods; unique (year,class,medium,group,subject) with NULLs treated as equal |
| student_enrollments | id, student_id, academic_year_id, class_section_id, roll_no, status, effective_from, nullable effective_to; one active enrollment per student/year; unique active roll within class_section; year matches combination |
| teacher_assignments | id, teacher_id, class_section_id, class_subject_id, effective_from, nullable effective_to; subject matches combination; no duplicate overlapping assignment |
| teacher_expertise | teacher_id, subject_id; unique pair; expertise distinct from assignments |
| staff_public_profiles | staff_id, is_published (default false), public_bio, public_photo_id; unique staff; public-field whitelist |
| teacher_medium_eligibilities | **New approved table proposal**: id UUID, school_id UUID, teacher_id FK teachers.id, medium_id FK school_mediums.id. Proposed unique (school_id,teacher_id,medium_id), same-school validation. Exact constraints and lifecycle in STEP 00.06. |

Foreign keys: school → school_mediums / academic_years / academic master; year + medium + class (+ optional section/shift/group) → class_sections; class_subjects independently reference year/class/medium/group/subject; student_enrollments → students + class_sections; teacher_assignments → teachers + class_sections + class_subjects; eligibility → teachers + school_mediums. Eligibility does not itself grant actual assignment/permissions. Validate teacher eligibility and assignment scope in M07/M12, final rules there. No physical schema changes.

Example (illustrative identifiers, not actual UUIDs): CS01 = Bangla Version VI/A/Morning, CS02 = English Version VI/A/Day, CS03 = English Medium Year 6 with no section or shift. ST001/002/003 may each have roll 01 in their distinct combinations. Teacher TCH001 may have mathematics assignments in all three, but only one underlying teacher record and no simultaneous overlapping classes. Class subject must reference the actual class_subject_id, not the subject name.

DBR-001 reuse source tables; DBR-002 FK relationships; DBR-003 one effective enrollment/student/year; DBR-004 multiple teacher assignments/mediums; DBR-005 unique active roll within academic combination; DBR-006 nullable section/shift; DBR-007 historical records preserved; DBR-008 school scope checks; DBR-009 published and authorized projections only; DBR-010 indexes for relevant filters/search. Exact indexes and ERD await 00.06; do not execute SQL/migrations now.

## 9. UI/UX Wireframe — Revision 02 (approved theme)

Global palette applies to website, dashboard, portals and reusable components. It supersedes the earlier red branding in static prototypes. Existing logo unchanged.

| Token | Hex | Usage |
|---|---|---|
| Primary Blue | #103E80 | Header, sidebar, headings, informational controls |
| Emerald Green | #059669 | Primary actions, active menu, decorative accents |
| Gold | #FFD21A | Highlights and decoration |
| Background | #F5F7FB | Page surface |
| White | #FFFFFF | Cards/forms |
| Text | #172B4D | Body copy |
| Semantic error | Red (exact token pending) | Errors, destructive actions, danger only; not branding |

Proposed typography: Inter (English), Hind Siliguri (Bangla). Exact font availability, sizes, contrast, focus and spacing to validate in Phase 01 UI foundation. Emerald palette remains approved; darker accessible green may be required for small white text (contrast validation pending). No modification to logo. Header/footer wave and hero structure follow original homepage reference. Static files currently use prior theme; this approval is a design decision, not an instruction to implement production UI now.

### Common shell and responsive behavior

```
[Contact / language] [Logo + institution] [Apply Now]
[Home | About | Academics | Admission | Notices | Gallery | Contact | Login]
[Breadcrumb except homepage]
[Page title and page-specific content]
[School information | Quick links | Contact / social]
[Gold accent + Emerald copyright strip]
```

| Page IDs | Layout wireframe |
|---|---|
| P01 | Full-width hero; split About/statistics + academic program cards; split message + admissions steps; facilities strip; notice list + event cards; testimonials + FAQ; common footer |
| P02 | Page heading; content sections with images and institution info panel |
| P03 | Two profile/message blocks; photo left on desktop, stacked mobile |
| P04 | Search + Medium/Subject filters; profile card grid; pagination |
| P05 | Search; employee profile card grid; pagination |
| P06 | Committee member profile grid |
| P07 | Enabled Medium cards; configured academic programs; aggregate statistics |
| P08 | Eligibility/session, schedule, document list, instructions; Apply CTA |
| P09 | Academic selection → student details → guardian → documents → declaration → Preview/Submit; validation and success state |
| P10 | Centered secure tracking form → verified status card + receipt |
| P11 | Search/category toolbar → dated notice rows → pagination |
| P12 | Heading/date → notice body → authorized attachment links |
| P13 | Academic filter form → View Routine → separate scope-labelled schedule tables → print/PDF |
| P14 | Academic/exam filter → published schedule table → print/PDF |
| P15 | Academic/subject filter → approved syllabus content/list → download |
| P16 | Academic/exam filter + student code → secure verification → authorized result table and summary → Print |
| P17 | Year selector and month navigation → calendar grid → holiday/event list |
| P18 | Photo/Video tabs → album/media card grid → detail viewer |
| P19 | Achievement grid → approved details |
| P20 | Facility grid → approved details |
| P21 | Search/category → published file rows/download actions → pagination |
| P22 | Contact information cards → institution location map and directions |
| P23 | Centered login form → password visibility → MFA if required → authorized redirect |

Desktop full nav, 3–4 profile cards per row, 2–3 form columns; tablet compact nav, two columns; mobile hamburger, 1–2 cards and single-column forms. Wide tables scroll horizontally, footer stacks. Keyboard/focus/accessibility checks at implementation; no real user data in wireframes. No Medium/Version selection tied to UI language.

| Component | Reuse |
|---|---|
| UI-001 Header & Navigation | All |
| UI-002 Footer | All |
| UI-003 Breadcrumb | Inner pages |
| UI-004 Academic Filter | Routine, exam, result, syllabus |
| UI-005 Profile Card | Teachers/employees/committee |
| UI-006 Content Card | Gallery/achievements/facilities |
| UI-007 Document List | Notices/downloads |
| UI-008 Data Table | Routine/result |
| UI-009 Form Components | Admission/login |
| UI-010 Search & Filter | Directory/notice/downloads |
| UI-011 Pagination | Long lists |
| UI-012 Print Layout | Routine/result/receipt |
| UI-013 Empty State | No matching information |
| UI-014 Validation Message | Form errors |
| UI-015 Confirmation Message | Submission success |
| UI-016 Loading Indicator | Fetch/submit states |

## 10. Acceptance fixtures (planned; not executed)

| Test ID | Scenario | Expected result |
|---|---|---|
| M01-T01 | Create draft notice | Not publicly visible even by direct URL |
| M01-T02 | Schedule then publish notice | Hidden before time; visible after authorized publication |
| M01-T03 | Unpublish/expire | Public view/cache access removed |
| M01-T04 | Disable English Medium | Not available for new applicable selections; historical authorized records preserved |
| M01-T05 | Single enabled medium | Auto-selected |
| M01-T06 | Change medium/year/class | Incompatible child selections reset and rejected server-side |
| M01-T07 | Section/shift not configured | Fields absent, NULL accepted in valid combination |
| M01-T08 | Omit section/shift filter | All valid published combinations displayed separately |
| M01-T09 | Admission closed/direct submission | Submission refused server-side |
| M01-T10 | Required application data missing | Validation errors; no successful receipt |
| M01-T11 | Application tracking reference mismatch | No applicant data disclosed |
| M01-T12 | Result lookup without verification | Access denied |
| M01-T13 | Change result ID or cross-school scope | No private data disclosed |
| M01-T14 | Unpublished result/routine/syllabus | No public output |
| M01-T15 | Teacher profile unpublished | Hidden from directory |
| M01-T16 | Teacher assigned across three media | One profile, distinct assignments, combined count one |
| M01-T17 | Same teacher, overlapping real time across versions | Conflict detected; invalid routine not published |
| M01-T18 | Roll 01 in distinct combinations | Valid; duplicate in same active combination rejected |
| M01-T19 | Promote/change enrollment | Stable Student ID, one effective enrollment/year, history preserved |
| M01-T20 | Unsafe HTML/file/input | Rejected or safely sanitized by owner module; no leak |
| M01-T21 | Duplicate event/submission retry | No duplicate records; appropriate transaction/retry behavior |
| M01-T22 | Bangla/English toggle, missing translation | UI language changes independent of medium; approved fallback |
| M01-T23 | Empty data, mobile and keyboard navigation | Clear states, usable responsive layout and focus |
| M01-T24 | Print/PDF | Correct institution branding, no menu; private data stays protected |
| M01-T25 | Source logo updated | New public output changes, issued document snapshot unchanged |

These are acceptance scenarios for later development; no assertion of passing software tests. Performance targets, exact security thresholds and formal test data will be set in STEP 00.07 and implementation.

## 11. Approval register and carry-forward decisions

| Sequence | Decision | State |
|---|---|---|
| 00.01 | Scope Revision 03 (Kindergarten/HSC, M16 Printable ID, exclusions) | Owner accepted in conversation |
| M01-01 | All seven function domains | Approved |
| M01-02 | 23 page templates and navigation | Approved |
| M01-03 | Page structure | Approved |
| M01-04 | Input Revision 02: medium/version, optional section/shift, conditional group | Approved; system-wide |
| M01-05 | Output specification | Approved |
| M01-06 | 66 Business Rules, multi-medium student/teacher handling | Approved; cross-module rules carry forward |
| M01-07 | 13 integrations and 10 integration rules | Approved |
| M01-08 | DB mapping and Teacher Medium Eligibility table proposal | Approved for design; DDL deferred |
| M01-09 | 23 wireframes, Blue/Emerald/Gold theme | Approved; system-wide |
| M01-10 | This consolidated final documentation | Created; owner acceptance pending |

Open items: deployment model; detailed admission form and secure tracking lifecycle (M11), private result authentication method (M05/M21), exact M02 CMS representation of homepage testimonials/FAQ/event highlights (reuse approved cms_pages/home sections or review schema; no new module/table assumed), optional section/shift admission targeting and capacity rules (M06/M11/M12), precise eligibility constraints and cross-medium teacher scope (M07/M12/00.06), full schema/ERD/indexes (00.06), permission/acceptance fixtures (00.07), stack versions and accessibility verification (Phase 01). M01-09 fonts and precise layout measurements remain implementation proposals. WEB-012/013 IDs and the expanded test IDs are documentation conventions assigned during consolidation. The common UI color change must be applied when implementation is approved; static HTML in GitHub was not changed by this documentation task.

Roadmap continuation: accept this M01 specification, then review M02 CMS under STEP 00.02; M03/M04/M05 follow. STEP 00.02 is not complete until all five modules are reviewed and accepted. Actual website implementation remains Phase 06; routine/results integration follows source module readiness. Do not create migrations, backend code, commits/pushes or deploy as part of this requirements document without explicit authorization.
