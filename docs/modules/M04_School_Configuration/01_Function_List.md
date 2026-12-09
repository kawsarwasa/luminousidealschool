# M04 — School Configuration: Function List Specification

- Step: M04-01 / Phase 00 — STEP 00.02
- Revision: 01
- Status: APPROVED — project owner, 2026-12-09
- Project: Luminous Ideal School; Basic package; 27 modules
- Scope: 30 functions and 10 dependency findings, explicitly approved by owner.
- Approval evidence: “M04-এর প্রস্তাবিত ৩০টি Function এবং ১০টি Dependency Findings অনুমোদন করছি। বিদ্যমান Master SRS, Architecture ও Dashboard Design অনুসরণ করে Page Inventory-এর কাজ শুরু করো।”
- Documentation checkpoint authorized by the subsequent owner-approved per-step GitHub push policy.
- Implementation status: not started; no runtime tests, code or database changes.

## Approved sources

- [Master SRS, Database Design and Roadmap](../../master/School_Management_Master_Plan.md)
- [Architecture V1.0](../../master/ARCHITECTURE_V1.0.md)
- [AI Master Prompt](../../master/School_AI_Master_Prompt.txt)
- [M01](../M01_Public_Website_Final_Specification_V1.0.md), [M02](../M02_Content_Management_System_Final_Specification_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md)

## Purpose and function groups

M04 is the central configuration service for school identity, academic year, academic medium, calendar, periods, grading, documents and regional settings. Reuse authoritative configuration across modules rather than duplicate inputs.

| ID range | Group | Count |
|---|---|---:|
| SCF-001–003 | School Identity | 3 |
| SCF-004–008 | Academic Year Management | 5 |
| SCF-009–010 | Medium & Version | 2 |
| SCF-011–015 | Working Days & Holidays | 5 |
| SCF-016–017 | Period & Break | 2 |
| SCF-018–022 | Grading & Exam Defaults | 5 |
| SCF-023–026 | Document Configuration | 4 |
| SCF-027 | Localization | 1 |
| SCF-028–030 | Configuration Control | 3 |
| Total | | 30 |

## Approved function inventory

| Function ID | Function | Approved description |
|---|---|---|
| SCF-001 | View School Profile | স্কুলের বর্তমানে কার্যকর পরিচিতি, যোগাযোগ, Logo এবং অন্যান্য অনুমোদিত তথ্য দেখা। |
| SCF-002 | Edit School Information | বাংলা ও ইংরেজি নাম, EIIN, Education Board, প্রতিষ্ঠার সাল, ঠিকানা, ফোন ও ইমেইল পরিবর্তন। |
| SCF-003 | Manage School Logo | অনুমোদিত Logo Upload, Preview ও Replace করা; আগের ইস্যু করা ডকুমেন্টের Logo Snapshot অক্ষত রাখা। |
| SCF-004 | View Academic Years | বর্তমান, ভবিষ্যৎ ও সংরক্ষিত শিক্ষাবর্ষের তালিকা দেখা। |
| SCF-005 | Create Academic Year | শিক্ষাবর্ষের নাম, শুরুর তারিখ ও শেষের তারিখ নির্ধারণ। |
| SCF-006 | Edit Academic Year | অনুমোদিত সীমার মধ্যে শিক্ষাবর্ষের তথ্য সংশোধন। |
| SCF-007 | Activate Academic Year | নির্দিষ্ট শিক্ষাবর্ষকে প্রতিষ্ঠানের Default Active Year হিসেবে নির্ধারণ। |
| SCF-008 | Archive Academic Year | পুরোনো শিক্ষাবর্ষ সংরক্ষণ করা; তার ইতিহাস, ফলাফল ও সংশ্লিষ্ট তথ্য অক্ষত রাখা। |
| SCF-009 | Manage Academic Mediums | প্রতিষ্ঠানের প্রযোজ্য Medium/Version চালু বা নিষ্ক্রিয় করা এবং তালিকা দেখা। |
| SCF-010 | Set Default Medium | চালু থাকা Medium-এর মধ্য থেকে Default Medium নির্ধারণ। |
| SCF-011 | Configure Weekly Working Days | সপ্তাহের কোন দিন প্রতিষ্ঠান চালু থাকবে তা শিক্ষাবর্ষ অনুযায়ী নির্ধারণ। |
| SCF-012 | Add Holiday | ছুটির নাম, তারিখ বা তারিখের পরিসর এবং প্রযোজ্য ধরন নির্ধারণ। |
| SCF-013 | Edit Holiday | অনুমোদিত ছুটির সময়সীমা বা বিবরণ সংশোধন। |
| SCF-014 | Remove / Cancel Holiday | ভুল বা বাতিল ছুটির কার্যকারিতা প্রত্যাহার; প্রয়োজনীয় ইতিহাস বজায় রাখা। |
| SCF-015 | View Academic Calendar | কার্যদিবস, সাপ্তাহিক বন্ধ এবং নির্ধারিত ছুটির সম্মিলিত Calendar দেখা। |
| SCF-016 | Configure Period Defaults | প্রযোজ্য Shift, প্রথম ক্লাসের সময়, দৈনিক Period সংখ্যা এবং প্রতিটি Period-এর Default Duration নির্ধারণ। |
| SCF-017 | Configure Break Defaults | কোন Period-এর পরে বিরতি হবে এবং বিরতির সময়সীমা নির্ধারণ; তৈরি হওয়া সময়সূচির Preview। |
| SCF-018 | Create Grading Scale | নতুন Grading Scale তৈরি এবং Grade, Percentage Threshold, Grade Point নির্ধারণ। |
| SCF-019 | Revise Grading Scale | বিদ্যমান Scale-এর নতুন Version তৈরি; পুরোনো ফলাফলের নিয়ম অপরিবর্তিত রাখা। |
| SCF-020 | Assign Grading Scale | প্রযোজ্য Class বা অনুমোদিত Academic Scope-এর জন্য নির্দিষ্ট Scale নির্ধারণ। |
| SCF-021 | Preview & Validate Grades | নমুনা প্রাপ্ত নম্বর থেকে Grade ও Grade Point যাচাই; Threshold Gap ও Overlap শনাক্ত করা। |
| SCF-022 | Configure Default Exam Rules | Default Pass Percentage, GPA Precision এবং M20-এর অনুমোদিত Exam Rule Profile-এর Reference নির্ধারণ। |
| SCF-023 | Manage Document Templates | প্রযোজ্য Document Type, Template Name, Paper Size, Header, Footer, Logo Visibility এবং Default Template নির্ধারণ ও Version Management। |
| SCF-024 | Configure Authorized Signatories | সংশ্লিষ্ট ডকুমেন্টে স্বাক্ষরের জন্য অনুমোদিত Staff বা Signatory Reference নির্ধারণ। |
| SCF-025 | Manage Signature & Seal Assets | অনুমোদিত স্বাক্ষর ও প্রতিষ্ঠানের Seal Upload, Preview, Replace এবং সুরক্ষিত ব্যবহারের ব্যবস্থা। |
| SCF-026 | Preview Document Template | নমুনা তথ্য ব্যবহার করে Template-এর Layout, Logo, Header, Footer, Signature ও Seal-এর অবস্থান দেখা। |
| SCF-027 | Manage Localization Settings | প্রতিষ্ঠানের Default UI Language, Document Language, Date Format এবং Time Format নির্ধারণ। |
| SCF-028 | Save Configuration Draft | গুরুত্বপূর্ণ Configuration সরাসরি কার্যকর না করে Draft হিসেবে সংরক্ষণ ও পর্যালোচনা। |
| SCF-029 | Approve & Apply Configuration | প্রয়োজনীয় অনুমতি ও Validation যাচাই করে অনুমোদিত Configuration কার্যকর করা এবং সংশ্লিষ্ট মডিউলে পরিবর্তনের সংকেত দেওয়া। |
| SCF-030 | Configuration History & Export | Configuration Version, পরিবর্তনের সময়, দায়িত্বপ্রাপ্ত ব্যবহারকারী, আগের ও নতুন সেটিংস দেখা এবং অনুমোদিত Configuration Summary Export করা। |

## Approved dependency findings

| Finding ID | Topic | Decision |
|---|---|---|
| SC-DF-001 | School Identity | M01–M03 একই M04 Source ব্যবহার করবে। |
| SC-DF-002 | Medium | Medium/Version-এর অনুমোদিত Master List পুনর্ব্যবহার করতে হবে। |
| SC-DF-003 | Academic Year | Active Year ও Historical Year-এর পার্থক্য বজায় রাখতে হবে। |
| SC-DF-004 | Optional Academic Structure | Section, Shift বা Group না থাকলেও Configuration কাজ করবে। |
| SC-DF-005 | Calendar | M03 Dashboard ও Routine Module একই কার্যকর Calendar ব্যবহার করবে। |
| SC-DF-006 | Grading | M20/M21-এর সঙ্গে Version ও Pass Rule-এর সম্পর্ক নিশ্চিত করতে হবে। |
| SC-DF-007 | Authorized Signatory | প্রকৃত Staff Reference-এর জন্য M07/M08-এর ওপর নির্ভরতা থাকবে। |
| SC-DF-008 | Approval Permission | চূড়ান্ত Configuration Permission M05-এ নির্ধারিত হবে। |
| SC-DF-009 | School Timezone | Bangladesh-focused System-এর জন্য Asia/Dhaka বহাল থাকবে। |
| SC-DF-010 | Historical Documents | নতুন Logo, Signature বা Template পুরোনো ইস্যু করা ডকুমেন্ট বদলাবে না। |

## Boundaries and carry-forward notes from the approved function proposal

- M04 owns authoritative identity and branding; editorial About Us, Vision, Mission and Principal Message remain M02. Apply/publish changes through authorized workflows.
- One default active academic year; future-year preparation allowed. Activation is not promotion; M27 owns promotion. Preserve historical records.
- Bangla Version, English Version and English Medium may coexist. Default must be enabled; academic medium is distinct from UI/document language. Class/section/shift/group/subject ownership stays M12; teacher assignments M07.
- Working days and holidays share one effective calendar. Overlapping holiday and weekly closure dates are not double-counted. Do not silently rewrite published exam schedules.
- Period/break defaults are not routine generation; M14/M15 own teacher/subject slots. Detailed shift-specific/multiple-break requirements remain for later review.
- Preserve grading versions used by existing exams/results. M20 owns exam-specific rules, M21 final result calculation, M22 marksheets. Sample grade thresholds, dates, holidays and timings from previews are illustrative, not approved institution policy.
- M04 provides shared document configuration for M16, M18/M19, M22–M24 and approved reports. Source modules own actual document contents and specialized printable layouts. Signature/seal files must be private and permission-controlled.
- Important configuration uses draft/validation/approval/apply/history where applicable; exact direct-save versus approval policy to be finalized in Business Rules. Permissions finalized in M05. No fictitious references if future source modules are unavailable.
- Excluded from M04: user/role creation (M05), student/teacher/employee/HR operations (M06–M09), academic structures (M12), routine generation (M14/M15), question generation (M18/M19), examination/marks (M20), result calculation (M21), promotion (M27).
- Existing dashboard.html, original logo, sidebar/topbar, components and palette (#103E80, #059669, #FFD21A, #F5F7FB, #FFFFFF, #172B4D) remain design reference. Separate frontend/admin_dashboard and backend/apps/schools ownership per approved architecture; no source file movement now.
- Existing master plan proposes 47 input fields and 16 main M04 tables (schools, education_boards, school_settings, academic_years, school_mediums, working_days, school_holidays, period_settings, grading_scales, grading_scale_versions, grading_scale_classes, grade_rules, document_templates, authorized_signatures, document_template_signatures, configuration_versions). These are baseline references only, not final field/schema approval; reconcile in M04-04 and M04-08. Reuse shared media, permission and activity services.

## Integration intent (detailed contracts pending M04-07)

School profile/logo → M01/M02/M03 and new documents; academic-year activation → relevant year-scoped modules; medium changes → applicable academic and admission filters; holidays and periods → calendar/routine; grading → new applicable exam/result versions; templates → new issued documents; localization → applicable display defaults. Preserve prior issued records and historical versions.

## Approval checkpoint

30/30 function IDs and 10/10 dependency finding IDs recorded. No actual software tests performed. All subsequent steps require their own approval. M04-02 Page Inventory (15 proposed pages) is awaiting owner approval and is not included as an approved step. See [progress tracker](../../progress/DEVELOPMENT_PROGRESS.md).
