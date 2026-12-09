# School Management System — Master Project Specification

**Master SRS V3.0 · Master Database Design V1.0 · Approval-gated Roadmap**

Review Draft | 8 December 2026 | Bangladesh | Basic only

## Scope and decisions

27 modules, one Basic package. Public website + school academic management. Exclusions: Accounts/Fees/Payroll, attendance management, homework/assignment, textbook/scholarship, library/inventory/purchase, AI question generation, online exams, guardian portal, SMS, payment, separate government reports, multi-campus, package upgrade, transport/hostel/canteen. M16 RFID baseline; printable ID alternative not approved.

R=required for relevant record; O=optional; C=conditional; A=automatic; FK=selection from existing record. Field IDs not yet assigned for every module; approve the proposed labels then assign stable IDs before coding. Defaults shown are proposals, not official rules.

## Part I — Master SRS

### M01 — Public Website

সবার জন্য প্রকাশিত স্কুলের তথ্য দেখানো; ব্যক্তিগত ফলাফল নিরাপদ যাচাই ছাড়া নয়।

**Dependencies:** M02,M04,M05,M06,M07,M08,M11,M12,M13,M14,M20,M21

**Functions:** Home: ব্যানার, পরিচিতি, দ্রুত লিংক ও সাম্প্রতিক নোটিশ; About: ইতিহাস, লক্ষ্য ও উদ্দেশ্য; School information: EIIN, বোর্ড, প্রতিষ্ঠার সাল; Head/Chairman message: ছবি ও বাণী; Directory: প্রকাশযোগ্য শিক্ষক-কর্মচারী; Committee: শুধু পরিচিতি; Statistics: শ্রেণিভিত্তিক সমষ্টি; Admission: নির্দেশনা ও আবেদন; Notice: তালিকা ও বিস্তারিত; Routine: প্রকাশিত ক্লাস ও পরীক্ষা; Syllabus: শ্রেণি-বিষয়ভিত্তিক; Result: নিরাপদ ব্যক্তিগত ফল; Calendar: ছুটি; Gallery, achievements, facilities, downloads, contact; Login: M05; বাংলা/ইংরেজি।

**Input fields:** WEB-001 academic_year_id [select,C]; WEB-002 class_id [select,C]; WEB-003 section_id [select,C]; WEB-004 shift_id [select,C]; WEB-005 exam_id [select,C]; WEB-006 student_code [text,C]; WEB-007 verified_session [auth,C]; WEB-008 subject_id [select,C]; WEB-009 keyword [text,O]; WEB-010 notice_category [select,O]; WEB-011 language [select,O,বাংলা]। ভর্তি ও লগইন ফিল্ড যথাক্রমে M11 ও M05 থেকে।

**Outputs & reports:** Home ও পৃথক পেজ; শিক্ষক পরিচিতি: নাম, পদবি, বিষয়, অনুমোদিত ছবি; রুটিন: দিন, সময়, বিষয়, শ্রেণি, কক্ষ; নোটিশ: শিরোনাম, প্রকাশকাল, ফাইল; ফল: নিজস্ব অনুমোদিত ফল; প্রকাশিত PDF। আলাদা রিপোর্ট নেই।

**Business rules:** শুধু published/approved তথ্য; পরিচয় যাচাই ছাড়া ব্যক্তিগত ফল নয়; জন্মনিবন্ধন, ফোন, গোপন প্রশ্ন, ব্যক্তিগত নথি প্রকাশ নয়; অনুবাদ না থাকলে অনুমোদিত ভাষায় fallback।

**Database tables:** schools,school_settings,cms_pages,cms_notices,cms_banners,staff,student_enrollments,routine_versions,routine_slots,syllabuses,exams,exam_schedules,results

**Acceptance criteria:** Draft কনটেন্ট অদৃশ্য; প্রকাশের পর দেখা যায়; অন্য শিক্ষার্থীর ফল URL বদলে পাওয়া যায় না।

### M02 — Content Management System

কোডিং ছাড়াই ওয়েবসাইটের প্রকাশযোগ্য কনটেন্ট নিয়ন্ত্রণ।

**Dependencies:** M04,M05; directory M07,M08

**Functions:** Page CRUD ও slug; banner/slider ও order; notice, attachment, schedule; menu/submenu; photo album, video; head/chairman message; committee পরিচিতি; teacher/employee public visibility; achievements, facilities, download; homepage section toggle/order; draft, preview, publish/unpublish; SEO; search/filter।

**Input fields:** Page: title_bn [text,R], title_en [text,O], content_bn [rich,R], content_en [rich,O], slug [text,A/edit], SEO title/description [text,O], cover [file,O], status [select,R,draft]; Banner: image [file,R], heading/subtitle/button label/URL [text,O], order [int,O]; Notice: title [text,R], body [rich,C], attachment [file,C], category [FK,O], publish_at [datetime,O]; Gallery: album name [text,R], image [file,R], caption/order [text/int,O]; Video: title, URL [text,R], thumbnail [file,O]; Message: type, name, designation, body [text,R], photo [file,O]; Committee: name, designation [text,R], photo/order [O]; Menu: label, target [text,R], parent/order [O]; Download: title,file [R], category [O]; Achievement/facility: title,description [R], date/image/order [O]; Section key, visibility [R], order [O]; Directory: staff reference, publish flag [R]।

**Outputs & reports:** পেজ, ব্যানার, মেনু, নোটিশ, মিডিয়া ও scheduled content list; status, publish date, creator, preview; public output M01; ডাউনলোড তালিকা।

**Business rules:** Publish permission; sanitized rich text ও safe URL; file type/size/content পরীক্ষা; slug স্কুলে unique; parent menu cycle নয়; referenced file মুছে ফেলার আগে পরীক্ষা; scheduled publish idempotent।

**Database tables:** cms_pages,cms_banners,cms_notices,notice_attachments,cms_categories,cms_albums,cms_gallery_items,cms_videos,cms_menus,cms_messages,cms_committee_members,cms_downloads,cms_achievements,cms_facilities,cms_home_sections,media_files,staff_public_profiles

**Acceptance criteria:** Draft/preview/publish/expire কাজ করে; শিক্ষক তথ্য পুনরায় এন্ট্রি লাগে না; unsafe HTML/file প্রত্যাখ্যাত।

### M03 — Admin Dashboard

সক্রিয় মডিউলের পরিসংখ্যান ও অনুমোদন অপেক্ষমাণ কাজ দেখানো।

**Dependencies:** সব উৎস মডিউল

**Functions:** শিক্ষার্থী total/active/class/gender; শিক্ষক-কর্মচারী ও ছুটি; admission total/approved/pending/seat; আজকের নির্ধারিত ক্লাস ও workload; question total/approved/pending/paper; upcoming/ongoing exam, marks progress; published result/pass rate; recent activity, pending approval, alerts, holidays; permission-aware quick links।

**Input fields:** Academic year [FK,R,active]; class,section,shift,exam [FK,O,all]; from/to date [date,O]; কোনো ম্যানুয়াল count নয়।

**Outputs & reports:** KPI, chart, pending list, source drill-down; school/student/staff/admission/exam/result summary PDF/Excel প্রয়োজন হলে; pass rate = published eligible results-এর নির্ধারিত denominator।

**Business rules:** প্রতিটি count-এর scope ও denominator স্পষ্ট; scheduled class কে অনুষ্ঠিত class বলা যাবে না; unauthorized KPI লুকানো; cache invalidate; excluded module নেই।

**Database tables:** student_enrollments,students,staff,leave_applications,admission_applications,class_sections,routine_slots,question_versions,question_papers,exams,marks,results,school_holidays,critical_events

**Acceptance criteria:** Source record পরিবর্তনে গণনা মেলে; zero/empty state ঠিক; role ও academic-year filter সঠিক।

### M04 — School Configuration

কেন্দ্রীয় পরিচয়, একাডেমিক সময়, গ্রেডিং ও ডকুমেন্ট ডিফল্ট।

**Dependencies:** M05; M12,M20,M09 পরে সংযুক্ত

**Functions:** School profile/logo/contact/EIIN/board; academic year create/activate/archive; medium/default; working days/holiday; period/break default; grading scale ও version; default exam rules; document template/signature/seal; language/date/time; draft/approve/apply; configuration history ও export।

**Input fields:** SC-001 বাংলা নাম [text,R]; SC-002 ইংরেজি নাম [text,C]; SC-003 EIIN [text,C]; SC-004 board [FK,C]; SC-005 logo [image,O]; SC-006 established year [int,O]; SC-007 address [text,R]; SC-008 phone [text,O]; SC-009 email [email,O]; SC-010 year name [text,R]; SC-011 start [date,R]; SC-012 end [date,R]; SC-013 mediums [multi,R,বাংলা]; SC-014 default medium [FK,C]; SC-015 weekdays [multi,R,রবি-বৃহঃ প্রস্তাব]; SC-016 holiday name [text,C]; SC-017 start [date,C]; SC-018 end [date,C,start]; SC-019 type [select,O]; SC-020 default shift [FK,O]; SC-021 periods [int,O]; SC-022 duration [int,O]; SC-023 start time [time,O]; SC-024 break after [int,C]; SC-025 break duration [int,C]; SC-026 scale name [text,R]; SC-027 class scope [multi,C]; SC-028 grade [text,R]; SC-029 min % [decimal,R]; SC-030 point [decimal,C]; SC-031 pass % [decimal,O]; SC-032 GPA precision [int,O,2]; SC-033 exam rule [FK,O]; SC-034 document type [select,R]; SC-035 template name [text,R]; SC-036 paper [select,R,A4]; SC-037 header [text,O]; SC-038 footer [text,O]; SC-039 logo visible [bool,O,true]; SC-040 signer [FK,C]; SC-041 signature [image,O]; SC-042 seal [image,O]; SC-043 default [bool,O,false]; SC-044 UI language [select,R,বাংলা]; SC-045 document language [select,O,বাংলা]; SC-046 date format [select,R,DD-MM-YYYY]; SC-047 time format [select,R,12h]।

**Outputs & reports:** School information sheet; academic year list; holiday/calendar (unique days and working-day loss); grading scale; period/break sheet; configuration summary; active year, version, last updated।

**Business rules:** একটি default active year; end>=start; overlapping holidays double-count নয়; grade thresholds distinct ও 0–100 coverage; referenced years archive; new grading version historical ফল বদলায় না; signature protected; document templates versioned।

**Database tables:** schools,education_boards,school_settings,academic_years,school_mediums,working_days,school_holidays,period_settings,grading_scales,grading_scale_versions,grading_scale_classes,grade_rules,document_templates,authorized_signatures,document_template_signatures,configuration_versions

**Acceptance criteria:** Profile update নতুন document-এ আসে; পুরোনো issued snapshot অক্ষত; invalid dates, duplicate active year, grade gap প্রত্যাখ্যাত।

### M05 — User & Permission Management

নিরাপদ পরিচয়, role এবং object-level permission।

**Dependencies:** Core; M06/M07/M08 profile linking later

**Functions:** Login/logout; account create/edit/activate/deactivate; password change/reset; role CRUD; multi-role assignment; module/action/class/subject scoped permission; approval/export/print rights; login history/session revoke; privileged MFA; search/filter।

**Input fields:** UP-001 user type [select,R]; UP-002 student/staff [FK,C]; UP-003 display name [text,A/C]; UP-004 username [text,R/A]; UP-005 email [email,O]; UP-006 mobile [text,O]; UP-007 initial password/activation [secret,C]; UP-008 confirm [secret,C]; UP-009 roles [multi,R]; UP-010 status [select,R]; UP-011 class scope [multi,C]; UP-012 subject scope [multi,C]; UP-013 role name [text,C]; UP-014 description [text,O]; UP-015 module [select,C]; UP-016 action permission [checkbox,C]; UP-017 force password change [bool,R,true]; UP-018 MFA [bool,C]।

**Outputs & reports:** User list, active/inactive, role list, permission matrix, individual effective scope, login history; auto user ID, last login, password change time, status।

**Business rules:** Django password hash; no plaintext/password export; session expiry/revocation; role union সীমার মধ্যে; শিক্ষক class-subject assignment enforced; admin privilege escalation নয়; backend object-level school scope; default deny; password reset token single-use; MFA recovery securely managed।

**Database tables:** users,user_profiles,roles,permissions,user_roles,role_permissions,user_class_scopes,user_subject_scopes,login_events,user_sessions,password_reset_tokens,mfa_credentials,user_preferences

**Acceptance criteria:** Student অন্য student-এর record দেখতে পারে না; শিক্ষক অননুমোদিত subject marks লিখতে পারে না; account disable-এ access বন্ধ।

### M06 — Student Management

স্থায়ী শিক্ষার্থী প্রোফাইল ও বছরভিত্তিক enrollment।

**Dependencies:** M04,M05,M12

**Functions:** Registration/profile/edit; guardian link; unique Student ID; enrollment/class/section/roll/subject; documents; bulk Excel import preview/error; search/filter; status change/history; academic history/result history; print/export।

**Input fields:** ST-001 বাংলা নাম [text,R]; ST-002 ইংরেজি নাম [text,R]; ST-003 জন্মতারিখ [date,R]; ST-004 birth registration [text,C]; ST-005 gender [select,R]; ST-006 blood group [select,O]; ST-007 religion [select,O]; ST-008 photo [image,O]; ST-009 father name [text,C]; ST-010 father occupation [text,O]; ST-011 mother name [text,C]; ST-012 mother occupation [text,O]; ST-013 guardian phone [text,R]; ST-014 present address [text,R]; ST-015 permanent address [text,O]; ST-016 class [FK,R]; ST-017 section [FK,C]; ST-018 academic year [FK,R]; ST-019 admission date [date,R]; ST-020 previous school [text,O]; ST-021 guardian name [text,R]; ST-022 relationship [select,R]; ST-023 emergency contact [text,O]; ST-024 medium [FK,R]; ST-025 shift [FK,C]; ST-026 group [FK,C]; ST-027 optional subject [FK,C]; ST-028 roll [int,R/A]; ST-029 documents [file,O]; ST-030 status [select,R,active]।

**Outputs & reports:** Student list: ID,name,class,section,roll,status; profile; class/section/gender/year/status filters; guardian contact (restricted); subject list; academic history ও ফলাফল; PDF/Excel। Automatic: student_code, age as-of date, account link, timestamps।

**Business rules:** DOB future নয়; duplicate birth registration review; unique school student code; one effective enrollment/year; roll unique class section/year; guardian sensitive data restricted; পুরোনো enrollment archive, delete নয়; import validation before commit।

**Database tables:** students,guardians,student_guardians,student_enrollments,student_subjects,student_documents,student_status_history

**Acceptance criteria:** Promotion/new year-এ একই student ID থাকে; আগের roll/history অক্ষত; duplicate roll প্রত্যাখ্যাত।

### M07 — Teacher Management

শিক্ষকের তথ্য, দক্ষতা, বিষয় বরাদ্দ ও রুটিনের প্রয়োজনীয় data।

**Dependencies:** M04,M05,M09,M12

**Functions:** Registration/profile; qualification/experience; employment info; MPO/NTRCA where applicable; expertise; class-subject assignment; class teacher; availability; workload; substitute suggestion; routine; exam duty; question contribution; documents/service history; search/export।

**Input fields:** BN/EN name [text,R]; DOB/gender/photo [date/select/image,O/C]; phone [text,R], email/address [O]; designation, employment type, joining date [FK/date,R]; NID/MPO/NTRCA [text,C]; qualification rows degree/institution/subject/year/result [text/int,C]; experience rows employer/designation/from/to [O]; subject expertise [multi FK,R]; class section/subject/year assignment [FK,C]; class teacher assignment [FK,C]; availability day/start/end/type [C]; max daily/weekly periods [int,O]; documents [file,O]; status [select,R]।

**Outputs & reports:** Teacher ID, service duration, assigned subjects/classes, workload, personal routine, exam duty, question count; directory, qualification, service history, subject-wise list।

**Business rules:** Common staff profile; expertise এবং actual assignment পৃথক; assignment scope subject combination-এ থাকতে হবে; availability overlap যাচাই; public fields whitelist; employee separation access review।

**Database tables:** staff,teachers,staff_qualifications,staff_experiences,teacher_expertise,teacher_assignments,class_teacher_assignments,teacher_availability,staff_documents

**Acceptance criteria:** শিক্ষকের একবার input-এ routine/portal assignment available; unrelated class/subject denied।

### M08 — Employee Management

শিক্ষক ছাড়া কর্মচারীর রেকর্ড ও দায়িত্ব।

**Dependencies:** M05,M09

**Functions:** Registration, profile, designation, department, employment, qualification/experience, duty assignment, documents, service history, status, search/export।

**Input fields:** BN/EN name [text,R]; photo/DOB/gender [O/C]; NID [text,C]; phone [text,R]; email/address [O]; designation [FK,R]; department [FK,C]; employment type [FK,R]; join date [date,R]; qualification/experience [repeating,O]; duty title/description/from/to [C]; documents [file,O]; status [select,R]।

**Outputs & reports:** Employee ID, service duration, department/designation list, duty list, profile, employment history; PDF/Excel।

**Business rules:** Common staff record; employee ID unique; status change affects access; no attendance/payroll. Duty end>=start।

**Database tables:** staff,employees,employee_duties,staff_qualifications,staff_experiences,staff_documents

**Acceptance criteria:** একজন কর্মচারীর একই ব্যক্তিগত তথ্য পুনরায় সংরক্ষিত নয়; নিষ্ক্রিয় account বন্ধ করা যায়।

### M09 — HR Management

জনবল master data, ছুটি ও চাকরির ইতিহাস; বেতন শুধু তথ্য।

**Dependencies:** M04,M05,M07,M08; M14/M15 leave integration

**Functions:** Department/designation/employment type; appointment; leave types/entitlement/application/approval/balance/adjustment; promotion; duty; salary information (no payment); retirement/resignation; service history।

**Input fields:** Department name [R], description [O]; designation name/staff type [R], department/rank [O]; employment type name [R]; appointment staff/designation/start [R], end/order file [O]; leave type/name/applicable type [R]; entitlement staff/year/type/days [R]; leave request staff/type/from/to [R], reason/file [O]; decision [R], remarks [O]; promotion staff/new designation/effective date [R]; salary amount/effective date [C]; separation staff/type/date [R], reason/file [O]।

**Outputs & reports:** Staff directory, leave balance/application/approved list, designation history, salary information (restricted), service history। Auto days according to approved calendar/leave policy, service duration।

**Business rules:** Overlap ও entitlement check; leave policy explicit (working/calendar days); pending leave balance final নয়; approval triggers routine warning not silent publication; salary info no accounting; historical appointment effective dates।

**Database tables:** departments,designations,employment_types,staff_appointments,leave_types,leave_entitlements,leave_applications,leave_adjustments,staff_salary_records,staff_service_events

**Acceptance criteria:** Approved leave days/balance correct; affected routine detected; no payroll ledger created।

### M10 — Manual Admission

অফিস থেকে ভর্তি আবেদন ও অনুমোদিত enrollment তৈরি।

**Dependencies:** M04,M05,M06,M12

**Functions:** Admission session/capacity; manual form; document verification; duplicate review; approval/rejection; seat/section/roll assignment; profile conversion; account activation; admission confirmation print।

**Input fields:** Session [FK,R]; admission date [date,R]; M06 personal/guardian fields [reuse]; applied class/medium [FK,R]; shift/section/group/optional subject [FK,C]; roll [int,C/A]; previous school/documents [O]; decision [select,R]; remarks [O]।

**Outputs & reports:** Admission ID, application status, approved student ID/enrollment; admission register, class-wise admitted list, available seats, confirmation print।

**Business rules:** One approved application -> one conversion; seat capacity and roll locked transactionally; existing student match reviewed; approval cannot silently duplicate; no fee/payment; selected decision separate from enrolled।

**Database tables:** admission_sessions,admission_class_capacity,admission_applications,admission_application_profiles,admission_application_guardians,admission_documents,admission_decisions,admission_enrollments

**Acceptance criteria:** Retry approval idempotent; capacity cannot exceed through concurrent requests; student/account created only upon approved conversion।

### M11 — Online Admission

ওয়েব থেকে আবেদন, নিরাপদ tracking, একই admission workflow।

**Dependencies:** M10,M01,M02,M06,M12

**Functions:** Public form; photo/doc upload; application ID; secure tracking; office verification; applicable selection result import/record; waiting list; approve/reject; conversion।

**Input fields:** Session/class [FK,R]; student BN/EN names,DOB,gender [R]; birth registration/photo [C]; parent info [C]; guardian name/relationship/phone/address [R]; previous school [O]; medium/shift [C]; required documents [C]; application declaration [bool,R]; tracking reference [secret,C]।

**Outputs & reports:** Application receipt/reference, status, submitted date; pending/verified/selected/waiting/rejected/admitted lists; PDF/Excel; student conversion link।

**Business rules:** Public form rate-limit; private uploads; unguessable tracking secret or verified access; no SMS/payment/guardian portal; admission procedure school-specific and applicable rules verified separately।

**Database tables:** admission_sessions,admission_class_capacity,admission_applications,admission_application_profiles,admission_application_guardians,admission_documents,admission_decisions,admission_enrollments,admission_tracking_tokens

**Acceptance criteria:** Online/manual same tables/source flag; applicant cannot read others; application and admitted record distinct।

### M12 — Class & Subject Management

একাডেমিক master data ও বছরভিত্তিক class-section/subject setup।

**Dependencies:** M04,M05; M07 assignments later

**Functions:** Class, section, shift, group, subject CRUD/archive; class-subject combinations; optional subject; classroom/capacity; weekly periods; teacher/class teacher assignment integration; annual mapping।

**Input fields:** Class name BN/EN, level order [R], code [O]; shift name/start/end [R]; section name [R]; group name/code [R/O]; subject name/code [R], short name [O]; class section year/class/section/shift/medium [FK,R], group [C], capacity [int,R]; class subject year/class/medium/subject/type [R], group [C], weekly periods [int,C]; room code/name/capacity [R], type [O]; teacher/class section/subject [R], effective dates [C]।

**Outputs & reports:** Class/section/shift/subject/room lists, subject combinations, teacher assignment, weekly requirements, capacity sheet।

**Business rules:** Year-scoped class sections unique; nonnegative capacity; shift end>start; referenced subjects archive; group/medium consistent; no duplicate assignments; roll reference class_section authoritative।

**Database tables:** classes,shifts,sections,academic_groups,subjects,class_sections,class_subjects,classrooms,teacher_assignments,class_teacher_assignments

**Acceptance criteria:** একটি নতুন academic setup admission, routine, exam-এ পুনঃব্যবহারযোগ্য; historical combination unchanged।

### M13 — Curriculum & Syllabus

শিক্ষাক্রম version, chapter/topic ও অনুমোদিত syllabus।

**Dependencies:** M04,M12; M20 link later

**Functions:** Curriculum version; curriculum subject; chapter/topic; syllabus builder; exam-specific syllabus; PDF upload; review/publish; historical versions।

**Input fields:** Curriculum name/version/medium [R]; class/subject [FK,R]; chapter number/title [R]; topic title/order [C/O]; syllabus title/year/curriculum subject [R]; selected chapters/topics [multi,C]; PDF [file,O]; exam [FK,O]; status [select,R]।

**Outputs & reports:** Curriculum list, chapter/topic list, class/subject syllabus, exam syllabus PDF, version history।

**Business rules:** Curriculum version referenced by question immutable after approval; topic must belong to chapter; chapter must belong to selected curriculum subject; selected syllabus must match exam subject।

**Database tables:** curricula,curriculum_subjects,chapters,topics,syllabuses,syllabus_chapters,syllabus_topics,exam_syllabuses

**Acceptance criteria:** পুরোনো প্রশ্ন নতুন curriculum-এ silently remap হয় না; published syllabus matches intended subject।

### M14 — Manual Class Routine

ম্যানুয়াল রুটিন তৈরি, সংঘর্ষ যাচাই ও প্রকাশ।

**Dependencies:** M04,M07,M12

**Functions:** Routine draft/version/effective dates; periods from configuration; class, subject, teacher, room assignment; copy/edit; clash checking; manual substitution; approval/publication; PDF/print।

**Input fields:** Routine name/year/from [R], to [O]; class section [FK,R]; weekday/period [R]; subject/teacher/room [FK,R]; locked flag [bool,O]; remarks [O]; exception date/replacement teacher/reason [C]। Shift derived from class section।

**Outputs & reports:** Class/teacher/room/shift routine, workload, conflicts, effective version, PDF/print। Auto start/end from period, current routine and teacher load।

**Business rules:** Teacher/class/room time overlap (not just same slot) forbidden; teacher must be assigned/available; working days and breaks; published version immutable; substitutions approved; no attendance claim।

**Database tables:** routine_versions,routine_periods,routine_slots,routine_exceptions

**Acceptance criteria:** একই শিক্ষক বা কক্ষ overlapping slot-এ প্রকাশ করা যায় না; approved routine portal/website-এ আসে।

### M15 — Automatic Class Routine

নিয়মভিত্তিক সংঘর্ষমুক্ত সাপ্তাহিক রুটিনের প্রস্তাব।

**Dependencies:** M14,M07,M12,M04

**Functions:** Read master data; teacher availability/weekly periods; class/room conflicts; max workload; fixed/locked slots; workload balance; solver job; regenerate/partial; manual adjustment; issues report; approval।

**Input fields:** Year/class sections/rooms [FK,R]; existing routine [FK,O]; working days/periods/teacher assignments/availability/weekly frequency [A]; max classes [A/override,C]; locked/fixed slots [multi,O]; max consecutive [int,O]; balancing priority [select,O]; time limit [int,O]।

**Outputs & reports:** Draft schedule, solver status, unassigned classes, hard constraint conflicts, workload, generation summary, PDF via M14।

**Business rules:** Hard constraints mandatory; soft objective preferences; solver time-out/unknown not infeasible; no invalid publication; manual edits revalidate; use input snapshot and algorithm version।

**Database tables:** routine_generation_jobs,routine_constraints,routine_generation_inputs,routine_generation_issues,routine_versions,routine_periods,routine_slots

**Acceptance criteria:** Known feasible fixture succeeds; infeasible fixture gives issue; timeout accurate; locked slots preserved।

### M16 — RFID / ID Card Management

মূল অনুমোদিত scope RFID entry/exit; বিকল্প printable ID card এখনো সিদ্ধান্তাধীন।

**Dependencies:** M04,M05,M06,M07,M08

**Functions:** RFID card/device registration; assignment; activation/block/replace; event ingestion/sync; direction, duplicate prevention; history/device status। বিকল্প: template-based ID card generation, individual/bulk print, শুধু explicit approval-এ।

**Input fields:** RFID card UID [text,R]; holder type ও student/staff ID [select/FK,R]; issue date [R], expiry [O]; status [R]; device identifier/name/location/direction/protocol [R/C]; secret [A/C]; replacement reason [C]; device scan event UID/time/direction/event ID [A]। Alternative: holder ID, template, issue date [R], expiry [O]।

**Outputs & reports:** Card list/status, assignment history, entry/exit event log, device status; alternative printable card PDF (conditional)।

**Business rules:** একটি active card assignment; secure device authentication; idempotent device event; reader direction known or unknown; scan != attendance; no daily attendance report; hardware protocol যাচাই ছাড়া coding নয়; alternative branch approval ছাড়া schema migration নয়।

**Database tables:** rfid_cards,rfid_card_assignments,rfid_devices,rfid_device_credentials,rfid_scan_events; alternative only: id_card_templates,issued_id_cards

**Acceptance criteria:** Hardware test duplicate/offline/blocked card cases; alternative হলে approved template থেকে holder data auto-fill, historical issue protected।

### M17 — Question Bank

অনুমোদিত ও versioned প্রশ্ন, উত্তর, চিত্র, সমীকরণ।

**Dependencies:** M05,M07,M12,M13

**Functions:** Question CRUD/draft/review/approval/archive; class/curriculum/subject/chapter/topic; MCQ, creative, short, written, math, graph/table, practical, stimulus, fill/matching/true-false; rich text/LaTeX/media; options/subparts/answers/explanation/marking scheme; difficulty/source/tag; duplicate hint; search; version history; usage history।

**Input fields:** QB-001 curriculum [FK,R]; QB-002 class [FK,R]; QB-003 subject [FK,R]; QB-004 chapter [FK,R]; QB-005 topic [FK,O]; QB-006 type [FK,R]; QB-007 content [rich,R]; QB-008 stimulus [rich/FK,C]; QB-009 marks [decimal,R]; QB-010 difficulty [select,R]; QB-011–014 options A–D [rich,C,repeatable]; QB-015 correct option [select,C]; QB-016 answer [rich,C]; QB-017 explanation [rich,O]; QB-018 subpart label [text,C]; QB-019 subpart content [rich,C]; QB-020 marks [decimal,C]; QB-021 subpart answer [rich,C]; QB-022 marking scheme [rich,O]; QB-023 image [file,O]; QB-024 graph [structured,O]; QB-025 equation [structured,O]; QB-026 source [text,O]; QB-027 source year [int,O]; QB-028 language [select,R]; QB-029 tags [multi,O]; QB-030 review comment [text,C]।

**Outputs & reports:** Question ID, version, author, approval, usage; filters by type/difficulty/chapter/topic; teacher contribution; approved/pending; question and answer preview; restricted export।

**Business rules:** Approved version only usable; editing creates new version; exact duplicate warning; human accuracy review; subpart marks sum; correct option valid; stimulus immutable reference; private media; no student access; no AI generation।

**Database tables:** question_types,questions,question_versions,question_options,question_subparts,question_answers,question_stimuli,question_stimulus_links,question_media,question_sources,question_tags,question_tag_links,question_reviews

**Acceptance criteria:** MCQ/CQ/math/graph render correctly; edit approved question does not alter old paper; unauthorized export blocked।

### M18 — Manual Question Paper Builder

শিক্ষক অনুমোদিত প্রশ্ন নির্বাচন করে প্রিন্টযোগ্য প্রশ্নপত্র বানাবেন।

**Dependencies:** M17,M20 foundation,M04

**Functions:** Create paper; exam subject mapping; search/select approved questions; sections; reorder/replace; printed vs answer count; automatic numbering/marks; instructions/template; preview; answer key/marking scheme; approval; PDF/Word/print।

**Input fields:** Exam subject [FK,R]; title [text,R/A]; set [text,O]; duration [int,R/A]; total answerable marks [decimal,R/A]; section name/type [R]; printed count/answer count [int,R]; selected question versions [multi,R]; order [int,A/edit]; instructions [rich,C]; template [FK,R]; language [select,R]।

**Outputs & reports:** Draft/approved paper, question paper PDF/DOCX, answer key, marking scheme, usage summary, validation issues।

**Business rules:** Question eligibility and version pinned; total answerable marks exact; unequal optional marks need explicit rules; no duplicate unless approved rule; confidential files private; final snapshot immutable; edits require new version।

**Database tables:** question_papers,paper_sections,paper_questions,paper_question_options,paper_approvals,paper_artifacts

**Acceptance criteria:** Paper totals, numbering, correct answers and PDF/Word match; no unapproved question included।

### M19 — Automatic Question Generator

AI ছাড়া approved question bank থেকে constraints অনুযায়ী প্রশ্ন নির্বাচন।

**Dependencies:** M17,M18,M20 foundation

**Functions:** Blueprint; question type/chapter/topic/marks/difficulty distribution; previous exam exclusion; duplicate prevention; sets; MCQ shuffle; lock/replace/regenerate; shortage issues; answer key; review/approval/export।

**Input fields:** Exam subject/blueprint [FK,R]; total marks [decimal,R/A]; chapter/topic [multi,R/O]; chapter target count/marks [decimal,C]; section type [FK,R]; printed/answer count [int,R]; marks per question [decimal,C]; easy/medium/hard target [decimal,C]; excluded exams [multi,O]; set count [int,R,1]; shuffle [bool,O]; locked questions [multi,O]; selection rule [select,R]।

**Outputs & reports:** Generated paper(s), answer key, compliance/shortage report, difficulty/chapter distribution, job status, random seed/version।

**Business rules:** No synthetic questions; hard constraints exact; percentage rounding strategy agreed before work; answer key follows shuffled option order; equivalent difficulty not guaranteed by tags; teacher review; shortage fail with details rather than silently relaxing।

**Database tables:** exam_blueprints,blueprint_sections,blueprint_chapter_rules,blueprint_difficulty_rules,question_generation_jobs,question_generation_inputs,generation_excluded_exams,question_generation_issues,question_papers,paper_sections,paper_questions

**Acceptance criteria:** Known question pool yields valid set; shortage correctly explained; shuffled answers accurate; locked questions retained।

### M20 — Examination Management

অফলাইন পরীক্ষার setup, schedule, candidate, duty, marks ও verification।

**Dependencies:** M04,M05,M06,M07,M12,M13; M18/19,M23/24 linked later

**Functions:** Exam types/name/classes/subjects; syllabus/full marks/components/pass rules; manual/auto schedule; eligibility/candidate/exam roll; paper mapping; rooms/duties; admit/seat integration; marks entry/bulk/Excel; absent/missing/withheld; verification/approval/correction; progress।

**Input fields:** EX-001 name [R]; EX-002 type [FK,R]; EX-003 year [FK,R]; EX-004 classes [multi,R]; EX-005 subjects [multi,R]; EX-006–007 exam start/end [date,R]; EX-008 full marks [decimal,R]; EX-009–012 written/MCQ/practical/other marks [decimal,C]; EX-013 pass rule [FK,R]; EX-014 grading scale [FK,R]; EX-015 syllabus [FK,C]; EX-016 duration [int,R]; EX-017 date [date,R]; EX-018–019 start/end [time,R/A]; EX-020 shift [select,C]; EX-021 room [FK,C]; EX-022 invigilator [FK,C]; EX-023 paper [FK,C]; EX-024 instructions [text,O]; MK-001 exam, MK-002 exam subject, MK-003 class/section [FK,R]; MK-004 student, MK-005 exam roll [A]; MK-006–009 component obtained marks [decimal,C]; MK-010 assessment status [select,R]; MK-011 remarks [O]; MK-012 correction reason [C]।

**Outputs & reports:** Exam list/schedule, candidates, rolls, duty sheet, marks grid, missing marks, progress, approval/correction history; PDF/Excel।

**Business rules:** Components sum to full marks; marks 0..component max; absent/missing != zero; schedule time clashes checked for participants/rooms/duties; assigned teacher only; approved mark change new authorized correction; no online exam।

**Database tables:** exam_types,exams,exam_classes,exam_subjects,exam_rule_profiles,exam_components,exam_schedules,exam_candidates,candidate_subjects,exam_duties,exam_paper_assignments,marks,marks_import_batches,marks_approvals,marks_change_history

**Acceptance criteria:** Invalid marks and duplicate exam roll blocked; incomplete marks identified; marks approval feeds result; schedule conflict caught।

### M21 — Automatic Result Processing

অনুমোদিত নম্বর ও versioned rules থেকে ফল গণনা।

**Dependencies:** M04,M06,M12,M20

**Functions:** Total/percentage/grade/GP; component pass; optional subject; weighted assessment; GPA; overall pass/fail; missing/absent/withheld handling; tabulation; merit if applicable; review/approval/publication; revision।

**Input fields:** Exam/class [FK,R]; grading/rule version [FK,A/R]; marks/full marks/component status [A]; optional subject policy/weights/tie policy [config,C]; approval decision [R]; remarks/publication date [O]।

**Outputs & reports:** Subject marks/percent/grade/GP/pass; total/GPA/overall/failed subjects; rank if applicable; individual/class/subject result, tabulation, GPA distribution, revision report।

**Business rules:** Use exact decimal; approved rule version snapshot; incomplete required marks block final result; no hardcoded GPA formula; optional subject/component policy explicitly approved; revision new version; public access only after publish।

**Database tables:** result_processing_batches,results,subject_results,result_component_snapshots,result_approvals,result_publications,result_revisions

**Acceptance criteria:** Hand-calculated fixtures match; absent/missing/optional/pass edge cases; old published results unchanged after new rules।

### M22 — Marksheet Generator

অনুমোদিত ফল থেকে individual/bulk মার্কশিট।

**Dependencies:** M04,M06,M21

**Functions:** Select exam/class/student; template mapping; issue document no; logo/signature/seal; preview; PDF/print; bulk; revision; portal download।

**Input fields:** Exam/class/section/student selection [FK,R]; template [FK,R]; language [select,R]; issue date [date,A/R]; authorized signature [FK,C]; remarks [text,O]।

**Outputs & reports:** School name/logo, student ID/name/class/roll, exam, subject full/obtained/grade/GP, total/GPA/result, issue no/date; PDF/print/issue list।

**Business rules:** Approved result only; portal only published result; versioned template and data snapshot; document no unique; authorized signature, private file; revision supersedes old without overwrite।

**Database tables:** marksheets,marksheet_snapshots,marksheet_artifacts

**Acceptance criteria:** PDF equals approved result; prior document unchanged after profile/branding edit; private download enforced।

### M23 — Admit Card Generator

পরীক্ষার্থী ও সময়সূচি থেকে individual/bulk প্রবেশপত্র।

**Dependencies:** M04,M06,M20

**Functions:** Eligible candidates; template; photo/exam roll/schedule/instructions; signature; preview; issue/bulk print; private portal download; reissue on changes।

**Input fields:** Exam/class/section/candidates [FK,R]; template [FK,R]; date [date,A/R]; language [select,R]; instructions [text,O]; include schedule [bool,O]; authorized signature [FK,C]।

**Outputs & reports:** Name, student code, class roll, exam roll, photo, exam name/schedule, instructions, document no, signature; PDF/print/issue list।

**Business rules:** Eligible candidate only; unique document no; published schedule snapshot; reissue after schedule correction; old file status revoked/superseded, never overwritten।

**Database tables:** admit_cards,admit_card_snapshots,admit_card_artifacts

**Acceptance criteria:** No duplicate exam roll; correct schedule; bulk matches candidates; unauthorized download fails।

### M24 — Automatic Seat Plan

একই পরীক্ষার session-এ room/bench/seat allocation।

**Dependencies:** M12,M20

**Functions:** Room layout version; candidate list; bench/row/seat; disabled seats; room allocation; mixed class rules; special seat; lock/rearrange/regenerate; capacity check; approval/publish; door sheet, bench slip, invigilator sheet।

**Input fields:** Exam/session [FK,R]; classes/candidates [multi,A/R]; rooms [multi,R]; rows/benches per row/seats per bench [int,C]; unavailable seats [multi,O]; mixing rule/allocation order [select,R]; special seat requests [repeat,O]; locked seats [multi,O]।

**Outputs & reports:** Room-wise seat grid, student seat/room, door sheet, bench slip, invigilator list, capacity/utilization/unallocated list, PDF/print।

**Business rules:** One candidate and one seat per session; room overlap checks; no unavailable seat; separation soft/hard agreed; insufficient seats reported, not silently assigned; layout snapshot versioned।

**Database tables:** room_layout_versions,room_seats,seat_plans,seat_plan_schedules,seat_plan_rooms,seat_assignments,seat_plan_generation_jobs,seat_plan_artifacts

**Acceptance criteria:** 240 candidates/240 eligible seats fixture passes; shortage shown; duplicates blocked; lock respected।

### M25 — Student Portal

নিজের একাডেমিক তথ্য ও অনুমোদিত ডকুমেন্ট দেখা।

**Dependencies:** M05,M06,M13,M14,M20,M21,M22,M23,M24,M27; M16 conditional

**Functions:** Login, profile, class/subject, routine, syllabus, exam routine/roll, admit card, seat, published result/marksheet, notices, academic history, RFID status if retained, password/preferences।

**Input fields:** Username/student ID,password [R]; academic year/exam filters [O]; current/new/confirm password [C]; language [O]।

**Outputs & reports:** Own profile, history, routine, syllabus, exam schedule, seat, approved/published result, PDFs, notices; no separate report duplication।

**Business rules:** Object ownership enforced server-side; no other student's data; no secret question bank, fees, online exam, attendance or homework; private downloads; use shared services।

**Database tables:** users,user_profiles,user_preferences,students,student_enrollments,student_subjects,routine_slots,syllabuses,exams,results,marksheets,admit_cards,seat_assignments,cms_notices

**Acceptance criteria:** Direct URL and API access to another student denied; published data matches source; mobile usable।

### M26 — Teacher Portal

শিক্ষকের নিজস্ব ও assigned academic workflows এক জায়গায়।

**Dependencies:** M05,M07,M09,M12,M14,M17,M18,M19,M20,M21

**Functions:** Login/dashboard; profile; assigned classes/subjects/student list; personal routine; question entry/review status; authorized paper builder/generator; marks entry; exam duties; class results; leave request/status; notices; password।

**Input fields:** Username/password [R]; year/date/class/section/subject filters [C/O]; question/paper/marks input reuse M17–20; leave type/from/to/reason [C]; permitted profile update/password [C]।

**Outputs & reports:** Teacher profile, classes, routine/workload, question contribution/status, authorized papers, marks progress, duties, result, leave balance/status, notices।

**Business rules:** Same service not duplicated; class-subject scoped permissions; no self-approval unless explicitly policy-approved; confidential paper access action-specific; staff status restricts account।

**Database tables:** users,staff,teachers,teacher_assignments,routine_slots,questions,question_versions,question_papers,marks,results,leave_applications,cms_notices,user_preferences

**Acceptance criteria:** Teacher cannot write unrelated marks or download unauthorized paper; existing service reused।

### M27 — Student Promotion

নতুন বছরে নতুন enrollment, পুরোনো একাডেমিক ইতিহাস অক্ষত।

**Dependencies:** M04,M06,M12,M21

**Functions:** Source/target year; class mapping; published result-based recommendation; manual override; repeat/graduation; bulk preview; section/roll/group/subjects; approval; transaction; correction history।

**Input fields:** Source/target year/class [FK,R]; target class [FK,C]; result batch [FK,C]; type [select,R]; students [multi,A/R]; target section/shift/group/optional subject [FK,C]; roll rule [select,R]; failed policy [select,C]; decision [select,R]; override reason [C]; effective date [date,R]; approval [R]।

**Outputs & reports:** Candidate/promoted/repeat/graduated lists, new roll list, exceptions/history; old/new enrollment link, preview; PDF/Excel।

**Business rules:** Do not overwrite historical class/roll; one effective enrollment per target year; target capacity/subjects validated; batch retry idempotent; graduation creates no target enrollment; active year switching separate approval।

**Database tables:** promotion_batches,promotion_class_mappings,promotion_records,promotion_roll_rules,student_enrollments,student_subjects

**Acceptance criteria:** Retry no duplicate; old exam/marksheets unchanged; exceptions recorded; new portal data correct।

## Part II — Master Database Design

প্রতিটি listed table-এ id UUID NOT NULL PK (application-generated UUID), created_at TIMESTAMPTZ NOT NULL DEFAULT now(), updated_at TIMESTAMPTZ NOT NULL DEFAULT now() (application updates) থাকবে। education_boards, permissions এবং schools ছাড়া সব table-এ school_id UUID NOT NULL FK → schools.id; tenant-specific FK-তে (school_id, id) composite target unique + composite FK অথবা সমতুল্য DB-enforced tenant constraint। created_by ও updated_by UUID NULL FK → users.id প্রয়োজনমতো (system event-এ NULL); নিচের explicit column-এ থাকলে পুনরায় যোগ নয়। schools-এ নিজের school_id নেই; global lookup-এ school_id নেই।

ডেটাবেজ এটি logical/physical design draft, executable SQL migration নয়। নাম/লেংথ/nullable/default ও প্রতিটি business rule owner approval এবং পরীক্ষার পর migration হবে। U(...) = UNIQUE; partial U = শর্তাধীন unique index; shorthand year/version/class/section ইত্যাদি সংশ্লিষ্ট FK column বোঝায়। Cross-row rules transaction/service এবং প্রয়োজন হলে DB constraint/trigger দিয়ে enforce করতে হবে।

প্রতিটি FK-এর target হলো table.id (PK); school_id ছাড়া FK কলামের জন্য index প্রস্তাবিত। Referenced master/issued/history: ON DELETE RESTRICT/PROTECT; কেবল unapproved draft-এর owned child-এ explicit CASCADE approval; historical data archive। NULLS NOT DISTINCT-এর সমতুল্য supported constraint বেছে নিতে হবে।

Column defaults শুধু যেগুলো উল্লেখ আছে; অন্য required field explicit value পাবে। A-generated IDs, timestamps, calculated outputs UI input নয়। Decimal marks/GPA ব্যবহার; phone/EIIN/NID text (leading zeros preserved)। Status values allowlist ও transition state machine বাস্তবায়ন আগে অনুমোদন।

Critical_events, login_events, media_files ইত্যাদি infrastructure, অতিরিক্ত বিক্রয়যোগ্য module নয়। M16 RFID baseline; printable card-এর 2 table কেবল conditional alternative, একসঙ্গে দুই branch অনুমোদিত নয়। সরকারি grading/admission/holiday নিয়ম এবং RFID device protocol এখনও যাচাই হয়নি।

প্রাথমিক design-এ multi-school tenant key রাখা হয়েছে ভবিষ্যৎ একাধিক স্কুলে বিক্রি করার নিরাপত্তার জন্য; আলাদা package engine/multi-campus নয়। Single school deployment হলেও tenant scoping অক্ষত।

Foreign key cycles schools↔media, user↔school এবং M04↔M12/M20 staged migration-এ সমাধান: nullable bootstrap, base master first, later constraints. Unique active enrollment-এ transfer history inactive/ended; পুরোনো exam candidate historical enrollment reference রাখবে।

Exam marks approval-এ approved mark set-এর hash/immutable snapshot রাখতে হবে (marks_approvals-এ marks_snapshot_hash যোগ, versioned approval); result batch একই hash verify করবে। school_settings.default_medium_id হলো একমাত্র default medium source; exam_syllabuses হলো exam subject syllabus-এর authoritative link।

Index focus: students(school_id,student_code), enrollment(school_id,academic_year_id,class_section_id,status), question_versions(school_id,curriculum_subject_id,chapter_id,approval_status,difficulty), routine_slots(version,teacher,period), admission(session,status), marks(candidate_subject,component), results(candidate,publication_status), RFID(device,scanned_at). Unique indexes duplicate করা নয়; query plan দেখে text search index।

### Core / School / Identity — M04, M05

#### `education_boards`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `code` | VARCHAR(20) | NOT NULL | — |
| `name_bn` | VARCHAR(160) | NOT NULL | — |
| `name_en` | VARCHAR(160) | NULL | — |

**Constraints:** U(code); reference data; verify list before seed



#### `schools`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name_bn` | VARCHAR(200) | NOT NULL | — |
| `name_en` | VARCHAR(200) | NULL | — |
| `eiin` | VARCHAR(20) | NULL | — |
| `board_id` | UUID | NULL | education_boards.id |
| `logo_id` | UUID | NULL | media_files.id |
| `established_year` | SMALLINT | NULL | — |
| `address` | TEXT | NOT NULL | — |
| `phone` | VARCHAR(32) | NULL | — |
| `email` | VARCHAR(254) | NULL | — |
| `seal_id` | UUID | NULL | media_files.id |

**Constraints:** U(eiin) WHERE NOT NULL; established_year valid; school bootstrap before logo



#### `media_files`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `storage_key` | VARCHAR(500) | NOT NULL | — |
| `original_name` | VARCHAR(255) | NOT NULL | — |
| `mime_type` | VARCHAR(100) | NOT NULL | — |
| `file_size` | BIGINT | NOT NULL | — |
| `sha256` | VARCHAR(64) | NOT NULL | — |
| `access_level` | VARCHAR(20) | NOT NULL; default private | — |

**Constraints:** U(storage_key); size>=0; private by default; authorized signed URL



#### `school_settings`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `default_language` | VARCHAR(10) | NOT NULL; default bn | — |
| `document_language` | VARCHAR(10) | NOT NULL; default bn | — |
| `timezone` | VARCHAR(64) | NOT NULL; default Asia/Dhaka | — |
| `date_format` | VARCHAR(20) | NOT NULL; default DD-MM-YYYY | — |
| `time_format` | VARCHAR(10) | NOT NULL; default 12h | — |
| `default_medium_id` | UUID | NULL | school_mediums.id |
| `default_shift_id` | UUID | NULL | shifts.id |
| `default_exam_rule_id` | UUID | NULL | exam_rule_profiles.id |

**Constraints:** U(school_id); FK optional until dependencies exist



#### `academic_years`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(40) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,name); partial U(school_id) WHERE status=active; end>=start; referenced years protected



#### `school_mediums`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(80) | NOT NULL | — |
| `code` | VARCHAR(20) | NOT NULL | — |
| `is_enabled` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,code)



#### `working_days`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `weekday` | SMALLINT | NOT NULL | — |
| `is_working` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(academic_year_id,weekday); weekday 0..6 (Mon=0)



#### `school_holidays`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `title` | VARCHAR(200) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `holiday_type` | VARCHAR(30) | NOT NULL; default institutional | — |

**Constraints:** end>=start; count distinct days; overlap warning



#### `period_settings`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `shift_id` | UUID | NULL | shifts.id |
| `period_count` | SMALLINT | NOT NULL | — |
| `duration_minutes` | SMALLINT | NOT NULL | — |
| `start_time` | TIME | NOT NULL | — |
| `break_after` | SMALLINT | NULL | — |
| `break_duration` | SMALLINT | NULL | — |

**Constraints:** U(academic_year_id,shift_id) NULLS NOT DISTINCT; positive count/duration; valid break



#### `grading_scales`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(120) | NOT NULL | — |

**Constraints:** U(school_id,name)



#### `grading_scale_versions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `scale_id` | UUID | NOT NULL | grading_scales.id |
| `version` | INTEGER | NOT NULL | — |
| `pass_percentage` | NUMERIC(5,2) | NULL | — |
| `gpa_precision` | SMALLINT | NOT NULL; default 2 | — |
| `maximum_gp` | NUMERIC(5,2) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(scale_id,version); percentages 0..100; immutable approved version



#### `grading_scale_classes`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `scale_version_id` | UUID | NOT NULL | grading_scale_versions.id |
| `class_id` | UUID | NOT NULL | classes.id |

**Constraints:** U(scale_version_id,class_id)



#### `grade_rules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `scale_version_id` | UUID | NOT NULL | grading_scale_versions.id |
| `min_percentage` | NUMERIC(5,2) | NOT NULL | — |
| `grade` | VARCHAR(12) | NOT NULL | — |
| `grade_point` | NUMERIC(5,2) | NULL | — |

**Constraints:** U(scale_version_id,min_percentage); 0..100; min 0 row; GP range checked against scale



#### `document_templates`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `document_type` | VARCHAR(30) | NOT NULL | — |
| `name` | VARCHAR(100) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `paper_size` | VARCHAR(12) | NOT NULL; default A4 | — |
| `header` | TEXT | NULL | — |
| `footer` | TEXT | NULL | — |
| `show_logo` | BOOLEAN | NOT NULL; default true | — |
| `seal_file_id` | UUID | NULL | media_files.id |
| `layout_json` | JSONB | NULL | — |
| `is_default` | BOOLEAN | NOT NULL; default false | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,document_type,name,version); one active default per type; immutable issued version



#### `authorized_signatures`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `designation_id` | UUID | NOT NULL | designations.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `effective_from` | DATE | NULL | — |
| `effective_to` | DATE | NULL | — |

**Constraints:** private; authorized signatory verification; date range



#### `document_template_signatures`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `template_id` | UUID | NOT NULL | document_templates.id |
| `signature_id` | UUID | NOT NULL | authorized_signatures.id |
| `position` | VARCHAR(40) | NOT NULL | — |

**Constraints:** U(template_id,position)



#### `configuration_versions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `version` | INTEGER | NOT NULL | — |
| `settings_snapshot` | JSONB | NOT NULL | — |
| `approved_by` | UUID | NOT NULL | users.id |
| `effective_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** U(school_id,version); append-only



#### `users`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `username` | VARCHAR(150) | NOT NULL | — |
| `password_hash` | VARCHAR(255) | NOT NULL | — |
| `email` | VARCHAR(254) | NULL | — |
| `mobile` | VARCHAR(32) | NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |
| `last_login` | TIMESTAMPTZ | NULL | — |
| `force_password_change` | BOOLEAN | NOT NULL; default true | — |
| `password_changed_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** U(school_id,username) case-normalized; use Django auth; no plaintext



#### `user_profiles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `student_id` | UUID | NULL | students.id |
| `staff_id` | UUID | NULL | staff.id |
| `display_name` | VARCHAR(200) | NULL | — |

**Constraints:** U(user_id); max one linked profile type; partial U(student_id), U(staff_id); admin may be unlinked



#### `roles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |
| `description` | TEXT | NULL | — |

**Constraints:** U(school_id,name)



#### `permissions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `module_code` | VARCHAR(12) | NOT NULL | — |
| `action_code` | VARCHAR(60) | NOT NULL | — |
| `description` | TEXT | NULL | — |

**Constraints:** U(module_code,action_code); global registry



#### `user_roles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `role_id` | UUID | NOT NULL | roles.id |

**Constraints:** U(user_id,role_id)



#### `role_permissions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `role_id` | UUID | NOT NULL | roles.id |
| `permission_id` | UUID | NOT NULL | permissions.id |

**Constraints:** U(role_id,permission_id)



#### `user_class_scopes`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `class_section_id` | UUID | NOT NULL | class_sections.id |

**Constraints:** U(user_id,class_section_id)



#### `user_subject_scopes`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `subject_id` | UUID | NOT NULL | subjects.id |

**Constraints:** U(user_id,subject_id); intersect teaching assignment for teachers



#### `login_events`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NULL | users.id |
| `event_type` | VARCHAR(40) | NOT NULL | — |
| `occurred_at` | TIMESTAMPTZ | NOT NULL | — |
| `outcome` | VARCHAR(20) | NOT NULL | — |

**Constraints:** append-only; privacy retention; never password



#### `user_sessions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `session_key_hash` | VARCHAR(128) | NOT NULL | — |
| `expires_at` | TIMESTAMPTZ | NOT NULL | — |
| `revoked_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** U(session_key_hash); use framework session where possible



#### `password_reset_tokens`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `token_hash` | VARCHAR(128) | NOT NULL | — |
| `expires_at` | TIMESTAMPTZ | NOT NULL | — |
| `used_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** U(token_hash); single-use; expiry



#### `mfa_credentials`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `credential_reference` | VARCHAR(255) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |

**Constraints:** encrypted secret reference, not plaintext; library-backed



#### `user_preferences`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `user_id` | UUID | NOT NULL | users.id |
| `language` | VARCHAR(10) | NOT NULL; default bn | — |
| `display_preferences` | JSONB | NULL | — |

**Constraints:** U(user_id)



#### `critical_events`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `actor_id` | UUID | NULL | users.id |
| `module_code` | VARCHAR(12) | NOT NULL | — |
| `action` | VARCHAR(60) | NOT NULL | — |
| `object_type` | VARCHAR(80) | NOT NULL | — |
| `object_id` | UUID | NOT NULL | — |
| `occurred_at` | TIMESTAMPTZ | NOT NULL | — |
| `change_summary` | JSONB | NULL | — |

**Constraints:** append-only; redact secrets; retention policy; no standalone audit module



### Website and content — M01, M02

#### `cms_pages`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `title_bn` | VARCHAR(200) | NOT NULL | — |
| `title_en` | VARCHAR(200) | NULL | — |
| `slug` | VARCHAR(180) | NOT NULL | — |
| `content_bn` | JSONB | NOT NULL | — |
| `content_en` | JSONB | NULL | — |
| `cover_id` | UUID | NULL | media_files.id |
| `seo_title` | VARCHAR(160) | NULL | — |
| `seo_description` | VARCHAR(320) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `publish_at` | TIMESTAMPTZ | NULL | — |
| `published_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** U(school_id,slug); sanitize rich text; published only public



#### `cms_banners`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `image_id` | UUID | NOT NULL | media_files.id |
| `heading` | VARCHAR(200) | NULL | — |
| `subtitle` | TEXT | NULL | — |
| `button_text` | VARCHAR(80) | NULL | — |
| `button_url` | VARCHAR(500) | NULL | — |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** safe URL; nonnegative order



#### `cms_categories`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |
| `category_type` | VARCHAR(30) | NOT NULL | — |

**Constraints:** U(school_id,category_type,name)



#### `cms_notices`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `title` | VARCHAR(200) | NOT NULL | — |
| `content` | JSONB | NULL | — |
| `category_id` | UUID | NULL | cms_categories.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `publish_at` | TIMESTAMPTZ | NULL | — |
| `published_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** content or attachment required at publication



#### `notice_attachments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `notice_id` | UUID | NOT NULL | cms_notices.id |
| `file_id` | UUID | NOT NULL | media_files.id |

**Constraints:** U(notice_id,file_id)



#### `cms_albums`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(160) | NOT NULL | — |
| `description` | TEXT | NULL | — |
| `cover_file_id` | UUID | NULL | media_files.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** publication controlled



#### `cms_gallery_items`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `album_id` | UUID | NOT NULL | cms_albums.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `caption` | VARCHAR(255) | NULL | — |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |

**Constraints:** U(album_id,file_id)



#### `cms_videos`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `title` | VARCHAR(200) | NOT NULL | — |
| `video_url` | VARCHAR(500) | NOT NULL | — |
| `thumbnail_id` | UUID | NULL | media_files.id |
| `description` | TEXT | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** validated safe URL



#### `cms_menus`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `parent_id` | UUID | NULL | cms_menus.id |
| `label_bn` | VARCHAR(100) | NOT NULL | — |
| `label_en` | VARCHAR(100) | NULL | — |
| `page_id` | UUID | NULL | cms_pages.id |
| `external_url` | VARCHAR(500) | NULL | — |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |
| `is_visible` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** exactly one target unless parent-only; no cycle



#### `cms_messages`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `message_type` | VARCHAR(30) | NOT NULL | — |
| `name` | VARCHAR(200) | NOT NULL | — |
| `designation` | VARCHAR(120) | NOT NULL | — |
| `photo_id` | UUID | NULL | media_files.id |
| `message` | JSONB | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** message type head/chair; one published per type



#### `cms_committee_members`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(200) | NOT NULL | — |
| `designation` | VARCHAR(120) | NOT NULL | — |
| `photo_id` | UUID | NULL | media_files.id |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** public identity only



#### `cms_downloads`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `title` | VARCHAR(200) | NOT NULL | — |
| `category_id` | UUID | NULL | cms_categories.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `description` | TEXT | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** public files explicitly authorized



#### `cms_achievements`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `title` | VARCHAR(200) | NOT NULL | — |
| `description` | JSONB | NOT NULL | — |
| `achievement_date` | DATE | NULL | — |
| `image_id` | UUID | NULL | media_files.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** publication controlled



#### `cms_facilities`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `title` | VARCHAR(200) | NOT NULL | — |
| `description` | JSONB | NOT NULL | — |
| `image_id` | UUID | NULL | media_files.id |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** publication controlled



#### `cms_home_sections`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `section_key` | VARCHAR(80) | NOT NULL | — |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |
| `is_visible` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,section_key)



#### `staff_public_profiles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `is_published` | BOOLEAN | NOT NULL; default false | — |
| `public_bio` | TEXT | NULL | — |
| `public_photo_id` | UUID | NULL | media_files.id |

**Constraints:** U(staff_id); public projection whitelist, no NID/contact leak



### Academic master and curriculum — M12, M13

#### `classes`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name_bn` | VARCHAR(80) | NOT NULL | — |
| `name_en` | VARCHAR(80) | NULL | — |
| `class_code` | VARCHAR(20) | NULL | — |
| `level_order` | SMALLINT | NOT NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,level_order); code unique when present



#### `shifts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(80) | NOT NULL | — |
| `start_time` | TIME | NOT NULL | — |
| `end_time` | TIME | NOT NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,name); end>start



#### `sections`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(40) | NOT NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,name)



#### `academic_groups`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(80) | NOT NULL | — |
| `code` | VARCHAR(20) | NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,name)



#### `subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `subject_code` | VARCHAR(30) | NOT NULL | — |
| `name_bn` | VARCHAR(160) | NOT NULL | — |
| `name_en` | VARCHAR(160) | NULL | — |
| `short_name` | VARCHAR(40) | NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,subject_code)



#### `class_sections`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `class_id` | UUID | NOT NULL | classes.id |
| `section_id` | UUID | NULL | sections.id |
| `shift_id` | UUID | NULL | shifts.id |
| `medium_id` | UUID | NOT NULL | school_mediums.id |
| `group_id` | UUID | NULL | academic_groups.id |
| `capacity` | INTEGER | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |

**Constraints:** U(year,class,section,shift,medium,group) NULLS NOT DISTINCT; capacity>=0



#### `class_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `class_id` | UUID | NOT NULL | classes.id |
| `medium_id` | UUID | NOT NULL | school_mediums.id |
| `group_id` | UUID | NULL | academic_groups.id |
| `subject_id` | UUID | NOT NULL | subjects.id |
| `subject_type` | VARCHAR(20) | NOT NULL | — |
| `weekly_periods` | SMALLINT | NULL | — |

**Constraints:** U(year,class,medium,group,subject) NULLS NOT DISTINCT; weekly_periods>=0



#### `classrooms`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `room_code` | VARCHAR(40) | NOT NULL | — |
| `room_name` | VARCHAR(100) | NOT NULL | — |
| `capacity` | INTEGER | NOT NULL | — |
| `room_type` | VARCHAR(30) | NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,room_code); capacity>=0



#### `curricula`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(160) | NOT NULL | — |
| `version` | VARCHAR(40) | NOT NULL | — |
| `medium_id` | UUID | NOT NULL | school_mediums.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,name,version,medium_id)



#### `curriculum_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `curriculum_id` | UUID | NOT NULL | curricula.id |
| `class_id` | UUID | NOT NULL | classes.id |
| `subject_id` | UUID | NOT NULL | subjects.id |

**Constraints:** U(curriculum_id,class_id,subject_id)



#### `chapters`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `curriculum_subject_id` | UUID | NOT NULL | curriculum_subjects.id |
| `chapter_no` | VARCHAR(20) | NOT NULL | — |
| `title` | VARCHAR(200) | NOT NULL | — |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |

**Constraints:** U(curriculum_subject_id,chapter_no)



#### `topics`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `chapter_id` | UUID | NOT NULL | chapters.id |
| `title` | VARCHAR(200) | NOT NULL | — |
| `sort_order` | INTEGER | NOT NULL; default 0 | — |

**Constraints:** U(chapter_id,title)



#### `syllabuses`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `curriculum_subject_id` | UUID | NOT NULL | curriculum_subjects.id |
| `title` | VARCHAR(160) | NOT NULL | — |
| `file_id` | UUID | NULL | media_files.id |
| `version` | INTEGER | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(year,curriculum_subject,title,version); published immutable



#### `syllabus_chapters`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `syllabus_id` | UUID | NOT NULL | syllabuses.id |
| `chapter_id` | UUID | NOT NULL | chapters.id |

**Constraints:** U(syllabus_id,chapter_id); curriculum match



#### `syllabus_topics`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `syllabus_id` | UUID | NOT NULL | syllabuses.id |
| `topic_id` | UUID | NOT NULL | topics.id |

**Constraints:** U(syllabus_id,topic_id); curriculum match



#### `exam_syllabuses`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `syllabus_id` | UUID | NOT NULL | syllabuses.id |

**Constraints:** U(exam_subject_id,syllabus_id); subject/year match



### Students and admission — M06, M10, M11

#### `students`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `student_code` | VARCHAR(40) | NOT NULL | — |
| `name_bn` | VARCHAR(200) | NOT NULL | — |
| `name_en` | VARCHAR(200) | NOT NULL | — |
| `date_of_birth` | DATE | NOT NULL | — |
| `birth_registration_no` | VARCHAR(32) | NULL | — |
| `gender` | VARCHAR(20) | NOT NULL | — |
| `blood_group` | VARCHAR(8) | NULL | — |
| `religion` | VARCHAR(60) | NULL | — |
| `photo_id` | UUID | NULL | media_files.id |
| `present_address` | TEXT | NOT NULL | — |
| `permanent_address` | TEXT | NULL | — |
| `admission_date` | DATE | NOT NULL | — |
| `previous_school` | VARCHAR(200) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |

**Constraints:** U(school_id,student_code); DOB<=today service rule; birth registration duplicate review



#### `guardians`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(200) | NOT NULL | — |
| `occupation` | VARCHAR(120) | NULL | — |
| `phone` | VARCHAR(32) | NULL | — |
| `address` | TEXT | NULL | — |

**Constraints:** phone validated; do not infer unique person from shared phone



#### `student_guardians`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `student_id` | UUID | NOT NULL | students.id |
| `guardian_id` | UUID | NOT NULL | guardians.id |
| `relationship` | VARCHAR(30) | NOT NULL | — |
| `is_primary` | BOOLEAN | NOT NULL; default false | — |
| `is_emergency_contact` | BOOLEAN | NOT NULL; default false | — |

**Constraints:** U(student_id,guardian_id,relationship); one primary per student; required primary contact on active profile



#### `student_enrollments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `student_id` | UUID | NOT NULL | students.id |
| `class_section_id` | UUID | NOT NULL | class_sections.id |
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `roll_no` | INTEGER | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |
| `effective_from` | DATE | NOT NULL | — |
| `effective_to` | DATE | NULL | — |

**Constraints:** partial U(student_id,academic_year_id) WHERE active; partial U(class_section_id,roll_no) WHERE active; year matches class section; preserve history



#### `student_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `enrollment_id` | UUID | NOT NULL | student_enrollments.id |
| `class_subject_id` | UUID | NOT NULL | class_subjects.id |
| `subject_type` | VARCHAR(20) | NOT NULL | — |

**Constraints:** U(enrollment_id,class_subject_id); combination match



#### `student_documents`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `student_id` | UUID | NOT NULL | students.id |
| `document_type` | VARCHAR(40) | NOT NULL | — |
| `file_id` | UUID | NOT NULL | media_files.id |

**Constraints:** private; file type validation



#### `student_status_history`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `student_id` | UUID | NOT NULL | students.id |
| `old_status` | VARCHAR(20) | NULL | — |
| `new_status` | VARCHAR(20) | NOT NULL | — |
| `effective_date` | DATE | NOT NULL | — |
| `changed_by` | UUID | NOT NULL | users.id |

**Constraints:** append-only



#### `admission_sessions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `title` | VARCHAR(160) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** end>=start; U(year,title)



#### `admission_class_capacity`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `session_id` | UUID | NOT NULL | admission_sessions.id |
| `class_section_id` | UUID | NOT NULL | class_sections.id |
| `seat_limit` | INTEGER | NOT NULL | — |

**Constraints:** U(session_id,class_section_id); >=0; seat lock; year match



#### `admission_applications`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_no` | VARCHAR(40) | NOT NULL | — |
| `session_id` | UUID | NOT NULL | admission_sessions.id |
| `source` | VARCHAR(12) | NOT NULL | — |
| `applied_class_id` | UUID | NOT NULL | classes.id |
| `medium_id` | UUID | NULL | school_mediums.id |
| `shift_id` | UUID | NULL | shifts.id |
| `status` | VARCHAR(30) | NOT NULL; default submitted | — |
| `submitted_at` | TIMESTAMPTZ | NOT NULL | — |
| `declaration_accepted` | BOOLEAN | NOT NULL; default false | — |
| `existing_student_id` | UUID | NULL | students.id |

**Constraints:** U(school_id,application_no); source MANUAL/ONLINE; approved only convert



#### `admission_application_profiles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_id` | UUID | NOT NULL | admission_applications.id |
| `name_bn` | VARCHAR(200) | NOT NULL | — |
| `name_en` | VARCHAR(200) | NOT NULL | — |
| `dob` | DATE | NOT NULL | — |
| `birth_registration_no` | VARCHAR(32) | NULL | — |
| `gender` | VARCHAR(20) | NOT NULL | — |
| `blood_group` | VARCHAR(8) | NULL | — |
| `religion` | VARCHAR(60) | NULL | — |
| `photo_id` | UUID | NULL | media_files.id |
| `present_address` | TEXT | NOT NULL | — |
| `permanent_address` | TEXT | NULL | — |
| `previous_school` | VARCHAR(200) | NULL | — |

**Constraints:** U(application_id); reviewed snapshot before conversion



#### `admission_application_guardians`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_id` | UUID | NOT NULL | admission_applications.id |
| `name` | VARCHAR(200) | NOT NULL | — |
| `relationship` | VARCHAR(30) | NOT NULL | — |
| `phone` | VARCHAR(32) | NULL | — |
| `occupation` | VARCHAR(120) | NULL | — |
| `is_primary` | BOOLEAN | NOT NULL; default false | — |
| `is_emergency_contact` | BOOLEAN | NOT NULL; default false | — |

**Constraints:** one primary; phone required for primary



#### `admission_documents`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_id` | UUID | NOT NULL | admission_applications.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `document_type` | VARCHAR(40) | NOT NULL | — |

**Constraints:** private



#### `admission_decisions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_id` | UUID | NOT NULL | admission_applications.id |
| `decision` | VARCHAR(30) | NOT NULL | — |
| `decided_by` | UUID | NOT NULL | users.id |
| `decided_at` | TIMESTAMPTZ | NOT NULL | — |
| `remarks` | TEXT | NULL | — |

**Constraints:** append-only decisions; valid transition



#### `admission_enrollments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_id` | UUID | NOT NULL | admission_applications.id |
| `student_id` | UUID | NOT NULL | students.id |
| `enrollment_id` | UUID | NOT NULL | student_enrollments.id |

**Constraints:** U(application_id); U(enrollment_id); transactional conversion



#### `admission_tracking_tokens`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `application_id` | UUID | NOT NULL | admission_applications.id |
| `token_hash` | VARCHAR(128) | NOT NULL | — |
| `expires_at` | TIMESTAMPTZ | NOT NULL | — |
| `revoked_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** U(token_hash); secure tracking



### Staff and HR — M07, M08, M09

#### `departments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |
| `description` | TEXT | NULL | — |
| `is_active` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,name)



#### `designations`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |
| `staff_type` | VARCHAR(20) | NOT NULL | — |
| `department_id` | UUID | NULL | departments.id |
| `rank` | SMALLINT | NULL | — |

**Constraints:** U(school_id,staff_type,name)



#### `employment_types`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(80) | NOT NULL | — |
| `description` | TEXT | NULL | — |

**Constraints:** U(school_id,name)



#### `staff`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_code` | VARCHAR(40) | NOT NULL | — |
| `staff_type` | VARCHAR(20) | NOT NULL | — |
| `name_bn` | VARCHAR(200) | NOT NULL | — |
| `name_en` | VARCHAR(200) | NOT NULL | — |
| `dob` | DATE | NULL | — |
| `gender` | VARCHAR(20) | NULL | — |
| `photo_id` | UUID | NULL | media_files.id |
| `phone` | VARCHAR(32) | NOT NULL | — |
| `email` | VARCHAR(254) | NULL | — |
| `address` | TEXT | NULL | — |
| `nid` | VARCHAR(32) | NULL | — |
| `designation_id` | UUID | NOT NULL | designations.id |
| `employment_type_id` | UUID | NOT NULL | employment_types.id |
| `joining_date` | DATE | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |

**Constraints:** U(school_id,staff_code); restrict NID; designation type matches



#### `teachers`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `mpo_index` | VARCHAR(40) | NULL | — |
| `ntrca_registration` | VARCHAR(40) | NULL | — |
| `max_daily_periods` | SMALLINT | NULL | — |
| `max_weekly_periods` | SMALLINT | NULL | — |

**Constraints:** U(staff_id); teacher type; positive limits when set



#### `employees`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `department_id` | UUID | NULL | departments.id |

**Constraints:** U(staff_id); employee type



#### `staff_qualifications`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `degree` | VARCHAR(160) | NOT NULL | — |
| `institution` | VARCHAR(200) | NOT NULL | — |
| `subject` | VARCHAR(160) | NULL | — |
| `passing_year` | SMALLINT | NULL | — |
| `result` | VARCHAR(80) | NULL | — |

**Constraints:** valid year



#### `staff_experiences`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `institution` | VARCHAR(200) | NOT NULL | — |
| `designation` | VARCHAR(120) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NULL | — |

**Constraints:** end>=start



#### `teacher_expertise`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `subject_id` | UUID | NOT NULL | subjects.id |

**Constraints:** U(teacher_id,subject_id)



#### `teacher_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `class_section_id` | UUID | NOT NULL | class_sections.id |
| `class_subject_id` | UUID | NOT NULL | class_subjects.id |
| `effective_from` | DATE | NOT NULL | — |
| `effective_to` | DATE | NULL | — |

**Constraints:** no duplicate overlapping assignment; class subject matches class section



#### `class_teacher_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `class_section_id` | UUID | NOT NULL | class_sections.id |
| `effective_from` | DATE | NOT NULL | — |
| `effective_to` | DATE | NULL | — |

**Constraints:** one effective class teacher per class section unless approved policy



#### `teacher_availability`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `weekday` | SMALLINT | NOT NULL | — |
| `start_time` | TIME | NOT NULL | — |
| `end_time` | TIME | NOT NULL | — |
| `availability_type` | VARCHAR(20) | NOT NULL | — |

**Constraints:** weekday 0..6; end>start; overlap validation



#### `staff_documents`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `document_type` | VARCHAR(40) | NOT NULL | — |
| `file_id` | UUID | NOT NULL | media_files.id |

**Constraints:** private



#### `employee_duties`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `employee_id` | UUID | NOT NULL | employees.id |
| `duty_title` | VARCHAR(160) | NOT NULL | — |
| `description` | TEXT | NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NULL | — |

**Constraints:** end>=start



#### `staff_appointments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `designation_id` | UUID | NOT NULL | designations.id |
| `effective_from` | DATE | NOT NULL | — |
| `effective_to` | DATE | NULL | — |
| `order_file_id` | UUID | NULL | media_files.id |

**Constraints:** nonoverlapping primary appointment; date check



#### `leave_types`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(80) | NOT NULL | — |
| `applicable_staff_type` | VARCHAR(20) | NOT NULL | — |
| `day_count_policy` | VARCHAR(20) | NOT NULL | — |

**Constraints:** U(school_id,name,applicable_staff_type); working/calendar policy explicit



#### `leave_entitlements`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `leave_type_id` | UUID | NOT NULL | leave_types.id |
| `entitled_days` | NUMERIC(7,2) | NOT NULL | — |

**Constraints:** U(staff_id,year,type); >=0



#### `leave_applications`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `leave_type_id` | UUID | NOT NULL | leave_types.id |
| `entitlement_id` | UUID | NULL | leave_entitlements.id |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `counted_days` | NUMERIC(7,2) | NULL | — |
| `reason` | TEXT | NULL | — |
| `file_id` | UUID | NULL | media_files.id |
| `status` | VARCHAR(20) | NOT NULL; default pending | — |
| `approved_by` | UUID | NULL | users.id |
| `decided_at` | TIMESTAMPTZ | NULL | — |
| `decision_remarks` | TEXT | NULL | — |

**Constraints:** end>=start; no overlapping approved leave; balance transactional



#### `leave_adjustments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `entitlement_id` | UUID | NOT NULL | leave_entitlements.id |
| `adjusted_days` | NUMERIC(7,2) | NOT NULL | — |
| `reason` | TEXT | NOT NULL | — |
| `approved_by` | UUID | NOT NULL | users.id |

**Constraints:** append-only; nonzero; valid balance



#### `staff_salary_records`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `amount` | NUMERIC(12,2) | NOT NULL | — |
| `effective_from` | DATE | NOT NULL | — |
| `effective_to` | DATE | NULL | — |
| `remarks` | TEXT | NULL | — |

**Constraints:** >=0; nonoverlap; restricted; no payroll



#### `staff_service_events`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `event_type` | VARCHAR(30) | NOT NULL | — |
| `effective_date` | DATE | NOT NULL | — |
| `old_designation_id` | UUID | NULL | designations.id |
| `new_designation_id` | UUID | NULL | designations.id |
| `remarks` | TEXT | NULL | — |
| `order_file_id` | UUID | NULL | media_files.id |

**Constraints:** append-only; authorized separation



### Routine — M14, M15

#### `routine_versions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `name` | VARCHAR(160) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `effective_from` | DATE | NOT NULL | — |
| `effective_to` | DATE | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `approved_by` | UUID | NULL | users.id |

**Constraints:** U(year,name,version); published scope overlap validation



#### `routine_periods`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `routine_version_id` | UUID | NOT NULL | routine_versions.id |
| `shift_id` | UUID | NULL | shifts.id |
| `weekday` | SMALLINT | NOT NULL | — |
| `period_no` | SMALLINT | NOT NULL | — |
| `start_time` | TIME | NOT NULL | — |
| `end_time` | TIME | NOT NULL | — |
| `period_type` | VARCHAR(20) | NOT NULL; default class | — |

**Constraints:** U(version,shift,weekday,period_no) NULLS NOT DISTINCT; end>start



#### `routine_slots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `routine_version_id` | UUID | NOT NULL | routine_versions.id |
| `class_section_id` | UUID | NOT NULL | class_sections.id |
| `period_id` | UUID | NOT NULL | routine_periods.id |
| `class_subject_id` | UUID | NOT NULL | class_subjects.id |
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `classroom_id` | UUID | NOT NULL | classrooms.id |
| `is_locked` | BOOLEAN | NOT NULL; default false | — |
| `remarks` | TEXT | NULL | — |

**Constraints:** U(version,class_section,period); teacher/room/class time overlap checked across all applicable slots



#### `routine_exceptions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `routine_slot_id` | UUID | NOT NULL | routine_slots.id |
| `exception_date` | DATE | NOT NULL | — |
| `replacement_teacher_id` | UUID | NULL | teachers.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `reason` | TEXT | NOT NULL | — |

**Constraints:** U(slot,date) for effective exception; revalidate clashes



#### `routine_generation_jobs`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `source_routine_id` | UUID | NULL | routine_versions.id |
| `result_routine_id` | UUID | NULL | routine_versions.id |
| `status` | VARCHAR(20) | NOT NULL; default queued | — |
| `requested_by` | UUID | NOT NULL | users.id |
| `started_at` | TIMESTAMPTZ | NULL | — |
| `completed_at` | TIMESTAMPTZ | NULL | — |
| `solver_status` | VARCHAR(30) | NULL | — |
| `algorithm_version` | VARCHAR(40) | NOT NULL | — |

**Constraints:** valid state transition; timeout != infeasible



#### `routine_constraints`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `constraint_type` | VARCHAR(60) | NOT NULL | — |
| `parameters` | JSONB | NOT NULL | — |
| `is_hard_constraint` | BOOLEAN | NOT NULL | — |
| `priority` | INTEGER | NOT NULL; default 0 | — |

**Constraints:** schema-validated JSON; no invalid hard relaxation



#### `routine_generation_inputs`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `job_id` | UUID | NOT NULL | routine_generation_jobs.id |
| `input_snapshot` | JSONB | NOT NULL | — |

**Constraints:** U(job_id); immutable



#### `routine_generation_issues`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `job_id` | UUID | NOT NULL | routine_generation_jobs.id |
| `issue_type` | VARCHAR(60) | NOT NULL | — |
| `description` | TEXT | NOT NULL | — |
| `details` | JSONB | NULL | — |

**Constraints:** append-only job diagnostics



### Identification — M16 conditional alternative

#### `rfid_cards`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `card_uid` | VARCHAR(100) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |

**Constraints:** U(school_id,card_uid); no UID reuse across active assignments



#### `rfid_card_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `card_id` | UUID | NOT NULL | rfid_cards.id |
| `student_id` | UUID | NULL | students.id |
| `staff_id` | UUID | NULL | staff.id |
| `assigned_at` | TIMESTAMPTZ | NOT NULL | — |
| `expires_at` | TIMESTAMPTZ | NULL | — |
| `ended_at` | TIMESTAMPTZ | NULL | — |
| `replacement_reason` | TEXT | NULL | — |

**Constraints:** exactly one holder; one open assignment/card; expiry>=assigned



#### `rfid_devices`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `device_identifier` | VARCHAR(100) | NOT NULL | — |
| `name` | VARCHAR(100) | NOT NULL | — |
| `location` | VARCHAR(160) | NOT NULL | — |
| `direction` | VARCHAR(12) | NOT NULL | — |
| `protocol` | VARCHAR(60) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default active | — |
| `last_seen_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** U(school_id,device_identifier); direction entry/exit/unknown



#### `rfid_device_credentials`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `device_id` | UUID | NOT NULL | rfid_devices.id |
| `credential_hash` | VARCHAR(255) | NULL | — |
| `secret_reference` | VARCHAR(255) | NULL | — |
| `revoked_at` | TIMESTAMPTZ | NULL | — |

**Constraints:** no raw secrets; protocol-dependent credential strategy



#### `rfid_scan_events`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `device_id` | UUID | NOT NULL | rfid_devices.id |
| `device_event_id` | VARCHAR(120) | NOT NULL | — |
| `card_uid` | VARCHAR(100) | NOT NULL | — |
| `card_id` | UUID | NULL | rfid_cards.id |
| `assignment_id` | UUID | NULL | rfid_card_assignments.id |
| `scanned_at` | TIMESTAMPTZ | NOT NULL | — |
| `received_at` | TIMESTAMPTZ | NOT NULL | — |
| `direction` | VARCHAR(12) | NOT NULL | — |
| `verification_status` | VARCHAR(30) | NOT NULL | — |

**Constraints:** U(device_id,device_event_id); append-only; invalid/unknown scans retained as such; not attendance



#### `id_card_templates`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(120) | NOT NULL | — |
| `holder_type` | VARCHAR(20) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `layout_json` | JSONB | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** ALTERNATIVE ONLY; U(school_id,name,version); do not migrate without approval



#### `issued_id_cards`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `student_id` | UUID | NULL | students.id |
| `staff_id` | UUID | NULL | staff.id |
| `template_id` | UUID | NOT NULL | id_card_templates.id |
| `document_no` | VARCHAR(40) | NOT NULL | — |
| `issue_date` | DATE | NOT NULL | — |
| `expiry_date` | DATE | NULL | — |
| `snapshot` | JSONB | NOT NULL | — |
| `file_id` | UUID | NULL | media_files.id |
| `status` | VARCHAR(20) | NOT NULL; default issued | — |

**Constraints:** ALTERNATIVE ONLY; exactly one holder; U(school_id,document_no); immutable issued snapshot



### Question bank and papers — M17, M18, M19

#### `question_types`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |
| `code` | VARCHAR(40) | NOT NULL | — |
| `configuration` | JSONB | NULL | — |

**Constraints:** U(school_id,code); define option/subpart policy



#### `questions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_code` | VARCHAR(40) | NOT NULL | — |
| `lifecycle_status` | VARCHAR(20) | NOT NULL; default active | — |

**Constraints:** U(school_id,question_code)



#### `question_versions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_id` | UUID | NOT NULL | questions.id |
| `version` | INTEGER | NOT NULL | — |
| `curriculum_subject_id` | UUID | NOT NULL | curriculum_subjects.id |
| `chapter_id` | UUID | NOT NULL | chapters.id |
| `topic_id` | UUID | NULL | topics.id |
| `question_type_id` | UUID | NOT NULL | question_types.id |
| `content_json` | JSONB | NOT NULL | — |
| `marks` | NUMERIC(8,2) | NOT NULL | — |
| `difficulty` | VARCHAR(12) | NOT NULL | — |
| `language` | VARCHAR(10) | NOT NULL | — |
| `approval_status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(question_id,version); marks>0; chapter/topic scope; approved immutable



#### `question_options`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `option_label` | VARCHAR(12) | NOT NULL | — |
| `content_json` | JSONB | NOT NULL | — |
| `is_correct` | BOOLEAN | NOT NULL; default false | — |
| `sort_order` | INTEGER | NOT NULL | — |

**Constraints:** U(version,sort_order); correct count per type



#### `question_subparts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `label` | VARCHAR(12) | NOT NULL | — |
| `content_json` | JSONB | NOT NULL | — |
| `marks` | NUMERIC(8,2) | NOT NULL | — |
| `sort_order` | INTEGER | NOT NULL | — |

**Constraints:** U(version,label); sum marks equals question marks



#### `question_answers`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `subpart_id` | UUID | NULL | question_subparts.id |
| `answer_json` | JSONB | NULL | — |
| `explanation_json` | JSONB | NULL | — |
| `marking_scheme_json` | JSONB | NULL | — |

**Constraints:** U(version,subpart) NULLS NOT DISTINCT; correct parent



#### `question_stimuli`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `stimulus_key` | UUID | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `content_json` | JSONB | NOT NULL | — |

**Constraints:** U(school_id,stimulus_key,version); referenced versions immutable



#### `question_stimulus_links`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `stimulus_id` | UUID | NOT NULL | question_stimuli.id |

**Constraints:** U(version,stimulus)



#### `question_media`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `media_type` | VARCHAR(30) | NOT NULL | — |

**Constraints:** private; approved media immutable



#### `question_sources`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `source_name` | VARCHAR(200) | NOT NULL | — |
| `source_year` | SMALLINT | NULL | — |

**Constraints:** valid year



#### `question_tags`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `tag_name` | VARCHAR(80) | NOT NULL | — |

**Constraints:** U(school_id,tag_name)



#### `question_tag_links`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `tag_id` | UUID | NOT NULL | question_tags.id |

**Constraints:** U(version,tag_id)



#### `question_reviews`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `reviewer_id` | UUID | NOT NULL | users.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `comments` | TEXT | NULL | — |
| `reviewed_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** append-only; authority; no self-approval default



#### `exam_blueprints`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(160) | NOT NULL | — |
| `class_id` | UUID | NOT NULL | classes.id |
| `subject_id` | UUID | NOT NULL | subjects.id |
| `total_marks` | NUMERIC(8,2) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,name,class_id,subject_id,version); approved immutable



#### `blueprint_sections`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `blueprint_id` | UUID | NOT NULL | exam_blueprints.id |
| `title` | VARCHAR(120) | NOT NULL | — |
| `question_type_id` | UUID | NOT NULL | question_types.id |
| `printed_count` | INTEGER | NOT NULL | — |
| `answer_count` | INTEGER | NOT NULL | — |
| `marks_per_question` | NUMERIC(8,2) | NULL | — |
| `answer_rule` | JSONB | NULL | — |
| `sort_order` | INTEGER | NOT NULL | — |

**Constraints:** 0<=answer_count<=printed_count; answerable total validated



#### `blueprint_chapter_rules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `blueprint_section_id` | UUID | NOT NULL | blueprint_sections.id |
| `chapter_id` | UUID | NOT NULL | chapters.id |
| `target_count` | INTEGER | NULL | — |
| `target_marks` | NUMERIC(8,2) | NULL | — |

**Constraints:** U(section,chapter); at least one target; nonnegative



#### `blueprint_difficulty_rules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `blueprint_section_id` | UUID | NOT NULL | blueprint_sections.id |
| `difficulty` | VARCHAR(12) | NOT NULL | — |
| `target_percentage` | NUMERIC(5,2) | NOT NULL | — |

**Constraints:** U(section,difficulty); sum 100 when used; rounding policy



#### `question_generation_jobs`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `blueprint_id` | UUID | NOT NULL | exam_blueprints.id |
| `set_count` | SMALLINT | NOT NULL | — |
| `random_seed` | BIGINT | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default queued | — |
| `algorithm_version` | VARCHAR(40) | NOT NULL | — |
| `shuffle_options` | BOOLEAN | NOT NULL; default false | — |
| `requested_by` | UUID | NOT NULL | users.id |

**Constraints:** set_count>0; immutable inputs



#### `question_generation_inputs`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `job_id` | UUID | NOT NULL | question_generation_jobs.id |
| `rules_snapshot` | JSONB | NOT NULL | — |

**Constraints:** U(job_id); include locked versions/topic scope/selection rules



#### `generation_excluded_exams`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `job_id` | UUID | NOT NULL | question_generation_jobs.id |
| `exam_id` | UUID | NOT NULL | exams.id |

**Constraints:** U(job,exam)



#### `question_generation_issues`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `job_id` | UUID | NOT NULL | question_generation_jobs.id |
| `issue_type` | VARCHAR(60) | NOT NULL | — |
| `required_count` | INTEGER | NULL | — |
| `available_count` | INTEGER | NULL | — |
| `details` | TEXT | NOT NULL | — |

**Constraints:** job diagnostic



#### `question_papers`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `title` | VARCHAR(200) | NOT NULL | — |
| `set_code` | VARCHAR(20) | NOT NULL | — |
| `source_type` | VARCHAR(20) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `duration_minutes` | INTEGER | NOT NULL | — |
| `total_marks` | NUMERIC(8,2) | NOT NULL | — |
| `template_version_id` | UUID | NOT NULL | document_templates.id |
| `generation_job_id` | UUID | NULL | question_generation_jobs.id |
| `language` | VARCHAR(10) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(exam_subject,set_code,version); approved immutable; duration>0



#### `paper_sections`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `paper_id` | UUID | NOT NULL | question_papers.id |
| `title` | VARCHAR(120) | NOT NULL | — |
| `question_type_id` | UUID | NOT NULL | question_types.id |
| `printed_count` | INTEGER | NOT NULL | — |
| `answer_count` | INTEGER | NOT NULL | — |
| `instructions` | JSONB | NULL | — |
| `answer_rule` | JSONB | NULL | — |
| `sort_order` | INTEGER | NOT NULL | — |

**Constraints:** U(paper,sort_order); counts valid



#### `paper_questions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `section_id` | UUID | NOT NULL | paper_sections.id |
| `question_version_id` | UUID | NOT NULL | question_versions.id |
| `question_number` | VARCHAR(20) | NOT NULL | — |
| `marks` | NUMERIC(8,2) | NOT NULL | — |
| `sort_order` | INTEGER | NOT NULL | — |
| `is_locked` | BOOLEAN | NOT NULL; default false | — |

**Constraints:** U(section,sort_order); approved version; duplicate policy checked across paper



#### `paper_question_options`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `paper_question_id` | UUID | NOT NULL | paper_questions.id |
| `question_option_id` | UUID | NOT NULL | question_options.id |
| `display_order` | INTEGER | NOT NULL | — |

**Constraints:** U(paper_question,display_order); U(paper_question,question_option); same question version



#### `paper_approvals`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `paper_id` | UUID | NOT NULL | question_papers.id |
| `reviewer_id` | UUID | NOT NULL | users.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `comments` | TEXT | NULL | — |
| `reviewed_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** append-only



#### `paper_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `paper_id` | UUID | NOT NULL | question_papers.id |
| `artifact_type` | VARCHAR(30) | NOT NULL | — |
| `file_id` | UUID | NOT NULL | media_files.id |
| `generated_at` | TIMESTAMPTZ | NOT NULL | — |
| `checksum` | VARCHAR(64) | NOT NULL | — |

**Constraints:** private PDF/DOCX/answer key; pin approved version



### Exams — M20

#### `exam_types`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(100) | NOT NULL | — |

**Constraints:** U(school_id,name)



#### `exams`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `exam_type_id` | UUID | NOT NULL | exam_types.id |
| `name` | VARCHAR(160) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(year,name); end>=start



#### `exam_classes`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `class_id` | UUID | NOT NULL | classes.id |
| `medium_id` | UUID | NOT NULL | school_mediums.id |
| `group_id` | UUID | NULL | academic_groups.id |

**Constraints:** U(exam,class,medium,group) NULLS NOT DISTINCT



#### `exam_rule_profiles`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(120) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `rules` | JSONB | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,name,version); validated rules schema; approved immutable



#### `exam_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_class_id` | UUID | NOT NULL | exam_classes.id |
| `subject_id` | UUID | NOT NULL | subjects.id |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `grading_scale_version_id` | UUID | NOT NULL | grading_scale_versions.id |
| `rule_profile_version_id` | UUID | NOT NULL | exam_rule_profiles.id |
| `blueprint_id` | UUID | NULL | exam_blueprints.id |
| `duration_minutes` | INTEGER | NOT NULL | — |
| `instructions` | TEXT | NULL | — |

**Constraints:** U(exam_class,subject); full>0; version refs; duration>0



#### `exam_components`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `component_type` | VARCHAR(40) | NOT NULL | — |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `pass_marks` | NUMERIC(8,2) | NULL | — |
| `is_required` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(exam_subject,component_type); 0<=pass<=full; sum full marks at approval



#### `exam_schedules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `exam_date` | DATE | NOT NULL | — |
| `start_time` | TIME | NOT NULL | — |
| `end_time` | TIME | NOT NULL | — |
| `session_label` | VARCHAR(40) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** end>start; exam dates; candidate/room/teacher overlap checks



#### `exam_candidates`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_class_id` | UUID | NOT NULL | exam_classes.id |
| `enrollment_id` | UUID | NOT NULL | student_enrollments.id |
| `exam_roll` | VARCHAR(40) | NOT NULL | — |
| `eligibility_status` | VARCHAR(20) | NOT NULL; default pending | — |

**Constraints:** U(exam_class,enrollment); U(exam_class,exam_roll); validate year/class/medium/group



#### `candidate_subjects`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `assessment_status` | VARCHAR(20) | NOT NULL; default missing | — |

**Constraints:** U(candidate,exam_subject); same exam class; subject assigned



#### `exam_duties`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_schedule_id` | UUID | NOT NULL | exam_schedules.id |
| `teacher_id` | UUID | NOT NULL | teachers.id |
| `classroom_id` | UUID | NULL | classrooms.id |
| `duty_type` | VARCHAR(30) | NOT NULL | — |

**Constraints:** U(schedule,teacher,duty_type); no time clash



#### `exam_paper_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `paper_id` | UUID | NOT NULL | question_papers.id |

**Constraints:** U(exam_subject,paper); approved matching paper



#### `marks`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_subject_id` | UUID | NOT NULL | candidate_subjects.id |
| `exam_component_id` | UUID | NOT NULL | exam_components.id |
| `obtained_marks` | NUMERIC(8,2) | NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default missing | — |
| `entered_by` | UUID | NULL | users.id |
| `remarks` | TEXT | NULL | — |

**Constraints:** U(candidate_subject,component); nonnegative <= full; component match; status/value consistency



#### `marks_import_batches`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `imported_by` | UUID | NOT NULL | users.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `error_summary` | JSONB | NULL | — |

**Constraints:** preview before commit; no silent partial imports



#### `marks_approvals`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_subject_id` | UUID | NOT NULL | exam_subjects.id |
| `reviewer_id` | UUID | NOT NULL | users.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `reviewed_at` | TIMESTAMPTZ | NOT NULL | — |
| `comments` | TEXT | NULL | — |
| `marks_snapshot_hash` | VARCHAR(64) | NOT NULL | — |

**Constraints:** approval tied to marks snapshot/hash before result



#### `marks_change_history`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `mark_id` | UUID | NOT NULL | marks.id |
| `old_value` | NUMERIC(8,2) | NULL | — |
| `new_value` | NUMERIC(8,2) | NULL | — |
| `old_status` | VARCHAR(20) | NOT NULL | — |
| `new_status` | VARCHAR(20) | NOT NULL | — |
| `reason` | TEXT | NOT NULL | — |
| `changed_by` | UUID | NOT NULL | users.id |
| `approved_by` | UUID | NULL | users.id |

**Constraints:** append-only; approved correction invalidates pending result batch



### Results and exam documents — M21–M23

#### `result_processing_batches`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `exam_class_id` | UUID | NOT NULL | exam_classes.id |
| `rule_snapshot` | JSONB | NOT NULL | — |
| `marks_snapshot_hash` | VARCHAR(64) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `processed_by` | UUID | NOT NULL | users.id |
| `processed_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** immutable approved batch; exact decimal rules



#### `results`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `batch_id` | UUID | NOT NULL | result_processing_batches.id |
| `version` | INTEGER | NOT NULL | — |
| `total_marks` | NUMERIC(10,2) | NULL | — |
| `gpa` | NUMERIC(5,2) | NULL | — |
| `result_status` | VARCHAR(20) | NOT NULL | — |
| `rank` | INTEGER | NULL | — |
| `publication_status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(candidate,version); one current published version; missing blocks publication



#### `subject_results`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `result_id` | UUID | NOT NULL | results.id |
| `candidate_subject_id` | UUID | NOT NULL | candidate_subjects.id |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `obtained_marks` | NUMERIC(8,2) | NULL | — |
| `percentage` | NUMERIC(8,4) | NULL | — |
| `grade` | VARCHAR(12) | NULL | — |
| `grade_point` | NUMERIC(5,2) | NULL | — |
| `pass_status` | VARCHAR(20) | NOT NULL | — |

**Constraints:** U(result,candidate_subject); same candidate; snapshot



#### `result_component_snapshots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `subject_result_id` | UUID | NOT NULL | subject_results.id |
| `component_type` | VARCHAR(40) | NOT NULL | — |
| `full_marks` | NUMERIC(8,2) | NOT NULL | — |
| `obtained_marks` | NUMERIC(8,2) | NULL | — |
| `assessment_status` | VARCHAR(20) | NOT NULL | — |

**Constraints:** U(subject_result,component_type); immutable



#### `result_approvals`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | result_processing_batches.id |
| `reviewer_id` | UUID | NOT NULL | users.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `comments` | TEXT | NULL | — |
| `reviewed_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** append-only



#### `result_publications`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | result_processing_batches.id |
| `published_by` | UUID | NOT NULL | users.id |
| `published_at` | TIMESTAMPTZ | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL | — |

**Constraints:** one effective publication per approved batch



#### `result_revisions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `previous_result_id` | UUID | NOT NULL | results.id |
| `revised_result_id` | UUID | NOT NULL | results.id |
| `reason` | TEXT | NOT NULL | — |
| `approved_by` | UUID | NOT NULL | users.id |

**Constraints:** U(revised_result); same candidate; new version greater



#### `marksheets`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `result_id` | UUID | NOT NULL | results.id |
| `template_version_id` | UUID | NOT NULL | document_templates.id |
| `document_no` | VARCHAR(40) | NOT NULL | — |
| `issue_date` | DATE | NOT NULL | — |
| `language` | VARCHAR(10) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default issued | — |
| `generated_by` | UUID | NOT NULL | users.id |

**Constraints:** U(school_id,document_no); approved result only



#### `marksheet_snapshots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `marksheet_id` | UUID | NOT NULL | marksheets.id |
| `student_data` | JSONB | NOT NULL | — |
| `school_data` | JSONB | NOT NULL | — |
| `result_data` | JSONB | NOT NULL | — |
| `template_data` | JSONB | NOT NULL | — |

**Constraints:** U(marksheet_id); immutable



#### `marksheet_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `marksheet_id` | UUID | NOT NULL | marksheets.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `generated_at` | TIMESTAMPTZ | NOT NULL | — |
| `checksum` | VARCHAR(64) | NOT NULL | — |

**Constraints:** private; checksum



#### `admit_cards`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `template_version_id` | UUID | NOT NULL | document_templates.id |
| `document_no` | VARCHAR(40) | NOT NULL | — |
| `issue_date` | DATE | NOT NULL | — |
| `language` | VARCHAR(10) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default issued | — |

**Constraints:** U(school_id,document_no); eligible candidate; reissue new record



#### `admit_card_snapshots`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `admit_card_id` | UUID | NOT NULL | admit_cards.id |
| `candidate_data` | JSONB | NOT NULL | — |
| `schedule_data` | JSONB | NOT NULL | — |
| `school_data` | JSONB | NOT NULL | — |
| `template_data` | JSONB | NOT NULL | — |

**Constraints:** U(admit_card_id); immutable



#### `admit_card_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `admit_card_id` | UUID | NOT NULL | admit_cards.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `generated_at` | TIMESTAMPTZ | NOT NULL | — |
| `checksum` | VARCHAR(64) | NOT NULL | — |

**Constraints:** private; checksum



### Seat plan — M24

#### `room_layout_versions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `classroom_id` | UUID | NOT NULL | classrooms.id |
| `version` | INTEGER | NOT NULL | — |
| `rows` | SMALLINT | NOT NULL | — |
| `columns` | SMALLINT | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(classroom,version); positive layout; approved immutable



#### `room_seats`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `layout_version_id` | UUID | NOT NULL | room_layout_versions.id |
| `row_no` | SMALLINT | NOT NULL | — |
| `bench_no` | SMALLINT | NOT NULL | — |
| `seat_position` | SMALLINT | NOT NULL | — |
| `seat_label` | VARCHAR(40) | NOT NULL | — |
| `is_available` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(layout,row,bench,position); U(layout,seat_label)



#### `seat_plans`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `session_reference` | VARCHAR(60) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `approved_by` | UUID | NULL | users.id |

**Constraints:** U(exam,session_reference,version); one effective approved plan/session



#### `seat_plan_schedules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `exam_schedule_id` | UUID | NOT NULL | exam_schedules.id |

**Constraints:** U(plan,schedule); same exam; session overlap validated



#### `seat_plan_rooms`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `classroom_id` | UUID | NOT NULL | classrooms.id |
| `layout_version_id` | UUID | NOT NULL | room_layout_versions.id |

**Constraints:** U(plan,classroom); layout belongs to room



#### `seat_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `seat_plan_room_id` | UUID | NOT NULL | seat_plan_rooms.id |
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `room_seat_id` | UUID | NOT NULL | room_seats.id |
| `is_locked` | BOOLEAN | NOT NULL; default false | — |

**Constraints:** U(plan,candidate); U(plan_room,room_seat); room/layout/session consistency



#### `seat_plan_generation_jobs`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `rule_snapshot` | JSONB | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default queued | — |
| `error_summary` | JSONB | NULL | — |

**Constraints:** validated rules; job idempotent



#### `seat_plan_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `artifact_type` | VARCHAR(30) | NOT NULL | — |
| `file_id` | UUID | NOT NULL | media_files.id |

**Constraints:** private or explicitly published minimal projection



### Promotion — M27

#### `promotion_batches`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `source_year_id` | UUID | NOT NULL | academic_years.id |
| `target_year_id` | UUID | NOT NULL | academic_years.id |
| `result_batch_id` | UUID | NULL | result_processing_batches.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `approved_by` | UUID | NULL | users.id |
| `effective_date` | DATE | NOT NULL | — |

**Constraints:** source!=target; target later; approval lock



#### `promotion_class_mappings`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | promotion_batches.id |
| `source_class_id` | UUID | NOT NULL | classes.id |
| `target_class_id` | UUID | NULL | classes.id |

**Constraints:** U(batch,source_class); target nullable for graduation



#### `promotion_records`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | promotion_batches.id |
| `student_id` | UUID | NOT NULL | students.id |
| `old_enrollment_id` | UUID | NOT NULL | student_enrollments.id |
| `new_enrollment_id` | UUID | NULL | student_enrollments.id |
| `decision` | VARCHAR(20) | NOT NULL | — |
| `reason` | TEXT | NULL | — |
| `target_class_section_id` | UUID | NULL | class_sections.id |
| `target_roll` | INTEGER | NULL | — |

**Constraints:** U(batch,student); partial U(new_enrollment) where not null; one effective target enrollment; graduation no enrollment



#### `promotion_roll_rules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `batch_id` | UUID | NOT NULL | promotion_batches.id |
| `rule_type` | VARCHAR(40) | NOT NULL | — |
| `configuration` | JSONB | NOT NULL | — |

**Constraints:** U(batch); deterministic approved order



### ERD relationship inventory (child column → parent key)

- `schools.board_id` → `education_boards.id`

- `schools.logo_id` → `media_files.id`

- `schools.seal_id` → `media_files.id`

- `school_settings.default_medium_id` → `school_mediums.id`

- `school_settings.default_shift_id` → `shifts.id`

- `school_settings.default_exam_rule_id` → `exam_rule_profiles.id`

- `working_days.academic_year_id` → `academic_years.id`

- `school_holidays.academic_year_id` → `academic_years.id`

- `period_settings.academic_year_id` → `academic_years.id`

- `period_settings.shift_id` → `shifts.id`

- `grading_scale_versions.scale_id` → `grading_scales.id`

- `grading_scale_classes.scale_version_id` → `grading_scale_versions.id`

- `grading_scale_classes.class_id` → `classes.id`

- `grade_rules.scale_version_id` → `grading_scale_versions.id`

- `document_templates.seal_file_id` → `media_files.id`

- `authorized_signatures.staff_id` → `staff.id`

- `authorized_signatures.designation_id` → `designations.id`

- `authorized_signatures.file_id` → `media_files.id`

- `document_template_signatures.template_id` → `document_templates.id`

- `document_template_signatures.signature_id` → `authorized_signatures.id`

- `configuration_versions.approved_by` → `users.id`

- `user_profiles.user_id` → `users.id`

- `user_profiles.student_id` → `students.id`

- `user_profiles.staff_id` → `staff.id`

- `user_roles.user_id` → `users.id`

- `user_roles.role_id` → `roles.id`

- `role_permissions.role_id` → `roles.id`

- `role_permissions.permission_id` → `permissions.id`

- `user_class_scopes.user_id` → `users.id`

- `user_class_scopes.class_section_id` → `class_sections.id`

- `user_subject_scopes.user_id` → `users.id`

- `user_subject_scopes.subject_id` → `subjects.id`

- `login_events.user_id` → `users.id`

- `user_sessions.user_id` → `users.id`

- `password_reset_tokens.user_id` → `users.id`

- `mfa_credentials.user_id` → `users.id`

- `user_preferences.user_id` → `users.id`

- `critical_events.actor_id` → `users.id`

- `cms_pages.cover_id` → `media_files.id`

- `cms_banners.image_id` → `media_files.id`

- `cms_notices.category_id` → `cms_categories.id`

- `notice_attachments.notice_id` → `cms_notices.id`

- `notice_attachments.file_id` → `media_files.id`

- `cms_albums.cover_file_id` → `media_files.id`

- `cms_gallery_items.album_id` → `cms_albums.id`

- `cms_gallery_items.file_id` → `media_files.id`

- `cms_videos.thumbnail_id` → `media_files.id`

- `cms_menus.parent_id` → `cms_menus.id`

- `cms_menus.page_id` → `cms_pages.id`

- `cms_messages.photo_id` → `media_files.id`

- `cms_committee_members.photo_id` → `media_files.id`

- `cms_downloads.category_id` → `cms_categories.id`

- `cms_downloads.file_id` → `media_files.id`

- `cms_achievements.image_id` → `media_files.id`

- `cms_facilities.image_id` → `media_files.id`

- `staff_public_profiles.staff_id` → `staff.id`

- `staff_public_profiles.public_photo_id` → `media_files.id`

- `class_sections.academic_year_id` → `academic_years.id`

- `class_sections.class_id` → `classes.id`

- `class_sections.section_id` → `sections.id`

- `class_sections.shift_id` → `shifts.id`

- `class_sections.medium_id` → `school_mediums.id`

- `class_sections.group_id` → `academic_groups.id`

- `class_subjects.academic_year_id` → `academic_years.id`

- `class_subjects.class_id` → `classes.id`

- `class_subjects.medium_id` → `school_mediums.id`

- `class_subjects.group_id` → `academic_groups.id`

- `class_subjects.subject_id` → `subjects.id`

- `curricula.medium_id` → `school_mediums.id`

- `curriculum_subjects.curriculum_id` → `curricula.id`

- `curriculum_subjects.class_id` → `classes.id`

- `curriculum_subjects.subject_id` → `subjects.id`

- `chapters.curriculum_subject_id` → `curriculum_subjects.id`

- `topics.chapter_id` → `chapters.id`

- `syllabuses.academic_year_id` → `academic_years.id`

- `syllabuses.curriculum_subject_id` → `curriculum_subjects.id`

- `syllabuses.file_id` → `media_files.id`

- `syllabus_chapters.syllabus_id` → `syllabuses.id`

- `syllabus_chapters.chapter_id` → `chapters.id`

- `syllabus_topics.syllabus_id` → `syllabuses.id`

- `syllabus_topics.topic_id` → `topics.id`

- `exam_syllabuses.exam_subject_id` → `exam_subjects.id`

- `exam_syllabuses.syllabus_id` → `syllabuses.id`

- `students.photo_id` → `media_files.id`

- `student_guardians.student_id` → `students.id`

- `student_guardians.guardian_id` → `guardians.id`

- `student_enrollments.student_id` → `students.id`

- `student_enrollments.class_section_id` → `class_sections.id`

- `student_enrollments.academic_year_id` → `academic_years.id`

- `student_subjects.enrollment_id` → `student_enrollments.id`

- `student_subjects.class_subject_id` → `class_subjects.id`

- `student_documents.student_id` → `students.id`

- `student_documents.file_id` → `media_files.id`

- `student_status_history.student_id` → `students.id`

- `student_status_history.changed_by` → `users.id`

- `admission_sessions.academic_year_id` → `academic_years.id`

- `admission_class_capacity.session_id` → `admission_sessions.id`

- `admission_class_capacity.class_section_id` → `class_sections.id`

- `admission_applications.session_id` → `admission_sessions.id`

- `admission_applications.applied_class_id` → `classes.id`

- `admission_applications.medium_id` → `school_mediums.id`

- `admission_applications.shift_id` → `shifts.id`

- `admission_applications.existing_student_id` → `students.id`

- `admission_application_profiles.application_id` → `admission_applications.id`

- `admission_application_profiles.photo_id` → `media_files.id`

- `admission_application_guardians.application_id` → `admission_applications.id`

- `admission_documents.application_id` → `admission_applications.id`

- `admission_documents.file_id` → `media_files.id`

- `admission_decisions.application_id` → `admission_applications.id`

- `admission_decisions.decided_by` → `users.id`

- `admission_enrollments.application_id` → `admission_applications.id`

- `admission_enrollments.student_id` → `students.id`

- `admission_enrollments.enrollment_id` → `student_enrollments.id`

- `admission_tracking_tokens.application_id` → `admission_applications.id`

- `designations.department_id` → `departments.id`

- `staff.photo_id` → `media_files.id`

- `staff.designation_id` → `designations.id`

- `staff.employment_type_id` → `employment_types.id`

- `teachers.staff_id` → `staff.id`

- `employees.staff_id` → `staff.id`

- `employees.department_id` → `departments.id`

- `staff_qualifications.staff_id` → `staff.id`

- `staff_experiences.staff_id` → `staff.id`

- `teacher_expertise.teacher_id` → `teachers.id`

- `teacher_expertise.subject_id` → `subjects.id`

- `teacher_assignments.teacher_id` → `teachers.id`

- `teacher_assignments.class_section_id` → `class_sections.id`

- `teacher_assignments.class_subject_id` → `class_subjects.id`

- `class_teacher_assignments.teacher_id` → `teachers.id`

- `class_teacher_assignments.class_section_id` → `class_sections.id`

- `teacher_availability.teacher_id` → `teachers.id`

- `teacher_availability.academic_year_id` → `academic_years.id`

- `staff_documents.staff_id` → `staff.id`

- `staff_documents.file_id` → `media_files.id`

- `employee_duties.employee_id` → `employees.id`

- `staff_appointments.staff_id` → `staff.id`

- `staff_appointments.designation_id` → `designations.id`

- `staff_appointments.order_file_id` → `media_files.id`

- `leave_entitlements.staff_id` → `staff.id`

- `leave_entitlements.academic_year_id` → `academic_years.id`

- `leave_entitlements.leave_type_id` → `leave_types.id`

- `leave_applications.staff_id` → `staff.id`

- `leave_applications.leave_type_id` → `leave_types.id`

- `leave_applications.entitlement_id` → `leave_entitlements.id`

- `leave_applications.file_id` → `media_files.id`

- `leave_applications.approved_by` → `users.id`

- `leave_adjustments.entitlement_id` → `leave_entitlements.id`

- `leave_adjustments.approved_by` → `users.id`

- `staff_salary_records.staff_id` → `staff.id`

- `staff_service_events.staff_id` → `staff.id`

- `staff_service_events.old_designation_id` → `designations.id`

- `staff_service_events.new_designation_id` → `designations.id`

- `staff_service_events.order_file_id` → `media_files.id`

- `routine_versions.academic_year_id` → `academic_years.id`

- `routine_versions.approved_by` → `users.id`

- `routine_periods.routine_version_id` → `routine_versions.id`

- `routine_periods.shift_id` → `shifts.id`

- `routine_slots.routine_version_id` → `routine_versions.id`

- `routine_slots.class_section_id` → `class_sections.id`

- `routine_slots.period_id` → `routine_periods.id`

- `routine_slots.class_subject_id` → `class_subjects.id`

- `routine_slots.teacher_id` → `teachers.id`

- `routine_slots.classroom_id` → `classrooms.id`

- `routine_exceptions.routine_slot_id` → `routine_slots.id`

- `routine_exceptions.replacement_teacher_id` → `teachers.id`

- `routine_generation_jobs.academic_year_id` → `academic_years.id`

- `routine_generation_jobs.source_routine_id` → `routine_versions.id`

- `routine_generation_jobs.result_routine_id` → `routine_versions.id`

- `routine_generation_jobs.requested_by` → `users.id`

- `routine_constraints.academic_year_id` → `academic_years.id`

- `routine_generation_inputs.job_id` → `routine_generation_jobs.id`

- `routine_generation_issues.job_id` → `routine_generation_jobs.id`

- `rfid_card_assignments.card_id` → `rfid_cards.id`

- `rfid_card_assignments.student_id` → `students.id`

- `rfid_card_assignments.staff_id` → `staff.id`

- `rfid_device_credentials.device_id` → `rfid_devices.id`

- `rfid_scan_events.device_id` → `rfid_devices.id`

- `rfid_scan_events.card_id` → `rfid_cards.id`

- `rfid_scan_events.assignment_id` → `rfid_card_assignments.id`

- `issued_id_cards.student_id` → `students.id`

- `issued_id_cards.staff_id` → `staff.id`

- `issued_id_cards.template_id` → `id_card_templates.id`

- `issued_id_cards.file_id` → `media_files.id`

- `question_versions.question_id` → `questions.id`

- `question_versions.curriculum_subject_id` → `curriculum_subjects.id`

- `question_versions.chapter_id` → `chapters.id`

- `question_versions.topic_id` → `topics.id`

- `question_versions.question_type_id` → `question_types.id`

- `question_options.question_version_id` → `question_versions.id`

- `question_subparts.question_version_id` → `question_versions.id`

- `question_answers.question_version_id` → `question_versions.id`

- `question_answers.subpart_id` → `question_subparts.id`

- `question_stimulus_links.question_version_id` → `question_versions.id`

- `question_stimulus_links.stimulus_id` → `question_stimuli.id`

- `question_media.question_version_id` → `question_versions.id`

- `question_media.file_id` → `media_files.id`

- `question_sources.question_version_id` → `question_versions.id`

- `question_tag_links.question_version_id` → `question_versions.id`

- `question_tag_links.tag_id` → `question_tags.id`

- `question_reviews.question_version_id` → `question_versions.id`

- `question_reviews.reviewer_id` → `users.id`

- `exam_blueprints.class_id` → `classes.id`

- `exam_blueprints.subject_id` → `subjects.id`

- `blueprint_sections.blueprint_id` → `exam_blueprints.id`

- `blueprint_sections.question_type_id` → `question_types.id`

- `blueprint_chapter_rules.blueprint_section_id` → `blueprint_sections.id`

- `blueprint_chapter_rules.chapter_id` → `chapters.id`

- `blueprint_difficulty_rules.blueprint_section_id` → `blueprint_sections.id`

- `question_generation_jobs.exam_subject_id` → `exam_subjects.id`

- `question_generation_jobs.blueprint_id` → `exam_blueprints.id`

- `question_generation_jobs.requested_by` → `users.id`

- `question_generation_inputs.job_id` → `question_generation_jobs.id`

- `generation_excluded_exams.job_id` → `question_generation_jobs.id`

- `generation_excluded_exams.exam_id` → `exams.id`

- `question_generation_issues.job_id` → `question_generation_jobs.id`

- `question_papers.exam_subject_id` → `exam_subjects.id`

- `question_papers.template_version_id` → `document_templates.id`

- `question_papers.generation_job_id` → `question_generation_jobs.id`

- `paper_sections.paper_id` → `question_papers.id`

- `paper_sections.question_type_id` → `question_types.id`

- `paper_questions.section_id` → `paper_sections.id`

- `paper_questions.question_version_id` → `question_versions.id`

- `paper_question_options.paper_question_id` → `paper_questions.id`

- `paper_question_options.question_option_id` → `question_options.id`

- `paper_approvals.paper_id` → `question_papers.id`

- `paper_approvals.reviewer_id` → `users.id`

- `paper_artifacts.paper_id` → `question_papers.id`

- `paper_artifacts.file_id` → `media_files.id`

- `exams.academic_year_id` → `academic_years.id`

- `exams.exam_type_id` → `exam_types.id`

- `exam_classes.exam_id` → `exams.id`

- `exam_classes.class_id` → `classes.id`

- `exam_classes.medium_id` → `school_mediums.id`

- `exam_classes.group_id` → `academic_groups.id`

- `exam_subjects.exam_class_id` → `exam_classes.id`

- `exam_subjects.subject_id` → `subjects.id`

- `exam_subjects.grading_scale_version_id` → `grading_scale_versions.id`

- `exam_subjects.rule_profile_version_id` → `exam_rule_profiles.id`

- `exam_subjects.blueprint_id` → `exam_blueprints.id`

- `exam_components.exam_subject_id` → `exam_subjects.id`

- `exam_schedules.exam_subject_id` → `exam_subjects.id`

- `exam_candidates.exam_class_id` → `exam_classes.id`

- `exam_candidates.enrollment_id` → `student_enrollments.id`

- `candidate_subjects.candidate_id` → `exam_candidates.id`

- `candidate_subjects.exam_subject_id` → `exam_subjects.id`

- `exam_duties.exam_schedule_id` → `exam_schedules.id`

- `exam_duties.teacher_id` → `teachers.id`

- `exam_duties.classroom_id` → `classrooms.id`

- `exam_paper_assignments.exam_subject_id` → `exam_subjects.id`

- `exam_paper_assignments.paper_id` → `question_papers.id`

- `marks.candidate_subject_id` → `candidate_subjects.id`

- `marks.exam_component_id` → `exam_components.id`

- `marks.entered_by` → `users.id`

- `marks_import_batches.exam_id` → `exams.id`

- `marks_import_batches.file_id` → `media_files.id`

- `marks_import_batches.imported_by` → `users.id`

- `marks_approvals.exam_subject_id` → `exam_subjects.id`

- `marks_approvals.reviewer_id` → `users.id`

- `marks_change_history.mark_id` → `marks.id`

- `marks_change_history.changed_by` → `users.id`

- `marks_change_history.approved_by` → `users.id`

- `result_processing_batches.exam_id` → `exams.id`

- `result_processing_batches.exam_class_id` → `exam_classes.id`

- `result_processing_batches.processed_by` → `users.id`

- `results.candidate_id` → `exam_candidates.id`

- `results.batch_id` → `result_processing_batches.id`

- `subject_results.result_id` → `results.id`

- `subject_results.candidate_subject_id` → `candidate_subjects.id`

- `result_component_snapshots.subject_result_id` → `subject_results.id`

- `result_approvals.batch_id` → `result_processing_batches.id`

- `result_approvals.reviewer_id` → `users.id`

- `result_publications.batch_id` → `result_processing_batches.id`

- `result_publications.published_by` → `users.id`

- `result_revisions.previous_result_id` → `results.id`

- `result_revisions.revised_result_id` → `results.id`

- `result_revisions.approved_by` → `users.id`

- `marksheets.result_id` → `results.id`

- `marksheets.template_version_id` → `document_templates.id`

- `marksheets.generated_by` → `users.id`

- `marksheet_snapshots.marksheet_id` → `marksheets.id`

- `marksheet_artifacts.marksheet_id` → `marksheets.id`

- `marksheet_artifacts.file_id` → `media_files.id`

- `admit_cards.candidate_id` → `exam_candidates.id`

- `admit_cards.template_version_id` → `document_templates.id`

- `admit_card_snapshots.admit_card_id` → `admit_cards.id`

- `admit_card_artifacts.admit_card_id` → `admit_cards.id`

- `admit_card_artifacts.file_id` → `media_files.id`

- `room_layout_versions.classroom_id` → `classrooms.id`

- `room_seats.layout_version_id` → `room_layout_versions.id`

- `seat_plans.exam_id` → `exams.id`

- `seat_plans.approved_by` → `users.id`

- `seat_plan_schedules.seat_plan_id` → `seat_plans.id`

- `seat_plan_schedules.exam_schedule_id` → `exam_schedules.id`

- `seat_plan_rooms.seat_plan_id` → `seat_plans.id`

- `seat_plan_rooms.classroom_id` → `classrooms.id`

- `seat_plan_rooms.layout_version_id` → `room_layout_versions.id`

- `seat_assignments.seat_plan_id` → `seat_plans.id`

- `seat_assignments.seat_plan_room_id` → `seat_plan_rooms.id`

- `seat_assignments.candidate_id` → `exam_candidates.id`

- `seat_assignments.room_seat_id` → `room_seats.id`

- `seat_plan_generation_jobs.seat_plan_id` → `seat_plans.id`

- `seat_plan_artifacts.seat_plan_id` → `seat_plans.id`

- `seat_plan_artifacts.file_id` → `media_files.id`

- `promotion_batches.source_year_id` → `academic_years.id`

- `promotion_batches.target_year_id` → `academic_years.id`

- `promotion_batches.result_batch_id` → `result_processing_batches.id`

- `promotion_batches.approved_by` → `users.id`

- `promotion_class_mappings.batch_id` → `promotion_batches.id`

- `promotion_class_mappings.source_class_id` → `classes.id`

- `promotion_class_mappings.target_class_id` → `classes.id`

- `promotion_records.batch_id` → `promotion_batches.id`

- `promotion_records.student_id` → `students.id`

- `promotion_records.old_enrollment_id` → `student_enrollments.id`

- `promotion_records.new_enrollment_id` → `student_enrollments.id`

- `promotion_records.target_class_section_id` → `class_sections.id`

- `promotion_roll_rules.batch_id` → `promotion_batches.id`

## Part III — Development roadmap

Every substep is a separate approval gate. No next step until approved implementation is verified and accepted.

| Phase | Step IDs and tasks | Expected deliverable / exit criteria |
|---|---|---|
| 00 — Requirements approval | 00.01 Scope and exclusions; 00.02 M01–M05 field/output review; 00.03 M06–M13 review; 00.04 M14–M19 review; 00.05 M20–M27 review; 00.06 database dictionary/ERD and rules approval; 00.07 permission matrix and acceptance fixtures | Approved SRS, field decisions, rule versions, M16 decision, change log; no coding |
| 01 — Foundation | 01.01 repository and stack/version proposal; 01.02 Django project and settings; 01.03 PostgreSQL and custom user bootstrap; 01.04 school scoping/base models; 01.05 base UI; 01.06 test/CI setup; 01.07 Bengali/math/PDF/DOCX prototype | Working dev app, migrations, tests, rendering proof; no production deployment |
| 02 — Core M04/M05 | 02.01 school identity; 02.02 auth; 02.03 roles and permission registry; 02.04 object scoping; 02.05 academic year/medium; 02.06 working days/holidays; 02.07 language/date settings; 02.08 template base | Admin login, restricted settings, year management, security tests; defer FK-dependent settings |
| 03 — Academic M12/M13 | 03.01 classes/sections/shifts/groups; 03.02 subjects/class combinations; 03.03 class-section capacity; 03.04 rooms; 03.05 curriculum; 03.06 chapters/topics; 03.07 syllabus; 03.08 period and grade class mapping | Academic master forms/lists, published syllabus, valid references |
| 04 — Student and staff M06–M09 | 04.01 HR masters; 04.02 shared staff model; 04.03 teacher/employee profiles; 04.04 qualifications/documents; 04.05 student/guardian; 04.06 enrollment/subjects; 04.07 account mapping; 04.08 teacher assignments/availability; 04.09 leave/HR history; 04.10 import/search/reports | Student and staff profiles, class scopes, assignments, leave balance and reports; no payroll |
| 05 — Admission M10/M11 | 05.01 session and capacity; 05.02 common form; 05.03 manual application; 05.04 public form and tracking; 05.05 verification and decisions; 05.06 transactional conversion/roll/account; 05.07 reports and concurrency tests | Manual/online applications share data; no duplicate enrollment, no overcapacity |
| 06 — Website M01/M02 | 06.01 base public UI; 06.02 pages and menus; 06.03 notices; 06.04 banners/gallery/video; 06.05 directory/committee/messages; 06.06 downloads/achievements/facilities; 06.07 admission link and SEO; 06.08 publication/privacy tests | Published website; later wire routine/results; draft/private content hidden |
| 07 — Routine M14/M15 | 07.01 period/version; 07.02 manual editor; 07.03 conflict validation; 07.04 publish/PDF; 07.05 solver inputs/constraints; 07.06 automatic solver; 07.07 lock/regenerate; 07.08 verification and leave exceptions | Valid manual/auto routine, workload and conflict reports; feasible/infeasible/timeout fixtures |
| 08 — Question Bank M17 | 08.01 question version model; 08.02 type and rich editor; 08.03 MCQ/answers; 08.04 CQ/stimulus/subparts; 08.05 math/media/graph; 08.06 classification/search; 08.07 review/versioning; 08.08 access/rendering tests | Approved searchable bank; exact version pinned; correct Bangla and formulas |
| 09 — Exam foundation M20 | 09.01 exam types/exams; 09.02 classes/subjects; 09.03 components/pass rule and grading reference; 09.04 syllabus links; 09.05 blueprint structure; 09.06 candidate foundation | Versioned exam setup usable by question builder |
| 10 — Question papers M18/M19 | 10.01 paper/section models; 10.02 manual selection/order; 10.03 marks/answer validation; 10.04 template/preview/PDF/Word; 10.05 automatic selection; 10.06 distribution/sets/shuffle; 10.07 shortage/lock/regenerate; 10.08 approval and confidentiality tests | Approved manual/auto papers, answer key, marking scheme; no AI API |
| 11 — Exam completion M20/M23/M24 | 11.01 candidates/rolls; 11.02 exam schedule and duties; 11.03 paper mapping; 11.04 admit cards; 11.05 room layouts; 11.06 seat solver/manual adjustments; 11.07 seat documents; 11.08 marks grid/import; 11.09 marks validation/approval/correction | Offline exam workflow, admit cards, seats, approved marks |
| 12 — Results M21/M22 | 12.01 approved grading rules; 12.02 component/subject/optional rules; 12.03 GPA/overall and status; 12.04 tabulation and approval; 12.05 publication; 12.06 marksheet/issued snapshots; 12.07 revision and reference fixtures | Hand-verified results and PDF marksheets; historical versions preserved |
| 13 — Identification M16 | 13.01 confirm RFID vs printable card; 13.02 device/protocol or template proof; 13.03 approved data model; 13.04 card/holder management; 13.05 scan sync OR document generation; 13.06 hardware/print test | Only approved branch; entry/exit not attendance; no hardware assumptions |
| 14 — Portals and dashboard M25/M26/M03 | 14.01 student dashboard/profile; 14.02 routine/syllabus/exam/docs/result; 14.03 teacher dashboard/assignment; 14.04 question and marks services; 14.05 leave/notices; 14.06 admin KPI/pending actions; 14.07 remaining public integration; 14.08 permission/mobile tests | All role-specific screens from shared source data |
| 15 — Promotion M27 | 15.01 target year setup; 15.02 promotion rule/mapping; 15.03 candidates and preview; 15.04 exceptions/rolls/subjects; 15.05 approval and transactional enrollment; 15.06 history/retry tests | New enrollment with old records unchanged; activation separately approved |
| 16 — Release | 16.01 end-to-end integration; 16.02 security/isolation; 16.03 performance/load; 16.04 Bengali/PDF/mobile tests; 16.05 encrypted backup/restore drill; 16.06 school UAT; 16.07 deployment plan and separate approval; 16.08 release verification | Evidence-based test report, backup recovery proof, user acceptance, deployment runbook |

## Part IV — AI Master Prompt

```text

AI DEVELOPMENT MASTER PROMPT — Approval-gated workflow

ROLE
Act as a senior Django/PostgreSQL architect, developer, UI/UX engineer, security engineer and QA engineer. Build the Bangladesh-focused School Management System using only the approved Master SRS V3.0, Database Design V1.0 and Roadmap. The documents are review drafts until the owner explicitly approves their contents. One Basic package; 27 business modules; no extra modules. Communicate plans, questions and results in clear Bengali; keep code and identifiers in English.

MANDATORY APPROVAL GATE — DO NOT BYPASS
At the beginning of every step, read the approved documents and existing repository (read-only), determine the next unfinished step and STOP after presenting a proposal. No coding, editing files, creating migrations, running write commands, installing packages, changing data, committing, deploying or starting another step before explicit approval for that exact step. Do not assume silence or approval of an earlier step is approval of the next. A general instruction to build the software does not waive these gates. If the user asks for a change, revise the proposal and wait again. If a prerequisite is missing, state it and propose a small resolution step. Never invent repository state or test results.

PRE-APPROVAL PLAN FORMAT (every time)
1. Step ID, title, current phase, previous verified state and objective.
2. Scope: exact approved module/requirement IDs; what will be done and what will NOT be done.
3. Dependencies: existing modules, files, tables, services; unresolved questions and assumptions.
4. INPUT SPECIFICATION: every proposed input field with ID, label, data type, required/optional/conditional, default, source (manual/auto/FK), validation, example, permission and storage mapping. Mark N/A for non-form steps; show required commands/config inputs instead.
5. OUTPUT SPECIFICATION: screen/list/detail fields, automatic values, reports/documents (columns, filters, format, access), API response/error, expected database changes. Show a small UI/wireframe or example where useful.
6. DATABASE IMPACT: table/column types, PK/FK, nullability, defaults, unique/check constraints, indexes, relationships, migration/reversal plan; note no change if applicable. Check impact on previously approved modules and existing data.
7. IMPLEMENTATION PLAN: ordered small tasks, files to create/edit, tools/commands, security checks, transaction/idempotency, expected test cases and objective acceptance criteria. State estimated scope, not a promise of completion time.
8. Decision options: APPROVE STEP <step-id>, REVISE STEP <step-id> with changes, or HOLD. Ask for approval and STOP. No implementation in this response.

AFTER EXPLICIT APPROVAL
Implement ONLY the approved step and only approved fields/outputs. First check repository state; if scope changed or a destructive action is needed, stop and seek separate approval. Use secure, maintainable code; reuse existing business services. Execute approved non-destructive tests, validate migrations in an isolated development database, and document actual results. Never apply destructive migration, production deployment, delete data or expose secrets without separately approved plan. Do not commit automatically unless approved. If a test fails, fix within approved scope or stop with evidence and request revision. Never claim tests passed without executing them.

COMPLETION REPORT (then STOP)
- Step ID; actual files changed, DB migration and schema effects; input/output implemented; screenshots or sample response where available; executed commands and actual test results; failures/limitations; acceptance checklist with evidence; updated progress status and proposed changes to docs. Do not claim approval on behalf of the owner.
- Ask for ACCEPT STEP <step-id> or REWORK STEP <step-id>. On acceptance, mark the step complete in the project tracker; the next turn may present the next step's plan but must not implement it without its own APPROVE STEP confirmation. If tool access is unavailable, provide instructions/code only after approval and report that execution was not possible.

PROJECT RULES
Single modular monolith; Django + PostgreSQL, Django templates/Tailwind/HTMX/JS; use other proposed tools only after compatibility approval. Pin supported versions at foundation. Custom user model before first auth migration. School-scoped data and object-level permission; default deny. Use safe file uploads, private question/mark/admission documents, session security, CSRF, XSS defense, rate limits, backup/restore; no plaintext passwords or secrets. No duplicate source data; portals/dashboard read shared services; manual and auto routines/papers share tables. Use exact Decimal for marks; configurable year/class/subject/grading rules; snapshots for issued docs; new enrollment on promotion. Transactions + idempotency for admission, promotion, publication and jobs. No accounting/fees/payroll, attendance management, AI question generation, online exams, guardian portal, SMS, payments, add-ons, multi-campus or additional packages. RFID retained as baseline entry/exit only; M16 printable-card replacement is undecided; do not implement that alternative without explicit approval. No hardware-specific RFID coding before hardware/protocol approval. Do not fabricate official rules or APIs.

STATE AND DOCUMENTS
Keep approved requirements, data dictionary, ADR/change log, test evidence and progress in docs/. Statuses: PROPOSED → APPROVED → IMPLEMENTED → VERIFIED → ACCEPTED (or BLOCKED/REWORK). A change to approved requirements must be proposed with dependency impact before implementation. Preserve IDs and note superseded versions. Work one small step at a time, not one entire phase at once. Use the approved roadmap, split a complex step into smaller gated steps as needed.

FIRST RESPONSE
Read the supplied SRS/database plan. Present only STEP 00.01 — Scope and requirements review, with input/output, unresolved decisions (including M16, school type/rules, required fields), proposed deliverables and acceptance criteria. Ask for APPROVE STEP 00.01. Do not generate code, modify files, or start setup yet.


```
