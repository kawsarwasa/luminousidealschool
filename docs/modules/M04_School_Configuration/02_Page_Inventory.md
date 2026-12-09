# M04 — School Configuration: Page Inventory Specification

- Step: M04-02 / Phase 00 — STEP 00.02
- Revision: 01
- Status: APPROVED — project owner, 2026-12-09
- Project: Luminous Ideal School; Basic package
- Approval evidence: “M04-এর প্রস্তাবিত ১৫টি Page Inventory, ৩০টি Function-to-Page Mapping, ৯টি Navigation Group, ১০টি Modal/Drawer/Dialog, ১২টি Page Acceptance Criteria এবং Architecture Specification অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-02 Documentation Push করে যাচাই করো। এরপর বিদ্যমান Dashboard Design অনুসরণ করে Page Structure ও Filter Applicability-এর কাজ শুরু করো।”
- Sources: [M04-01](01_Function_List.md), [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md).
- 15 pages, 30 function mappings, 9 navigation groups, 10 dialogs, 12 acceptance criteria. No new module or implementation.

## Approved page inventory

| Page ID | Name | Type | Function references (SCF-) | Sections | Actions | Logical permissions | Dependencies |
|---|---|---|---|---|---|---|---|
| SC-P01 | Configuration Overview | Overview | 001, 004, 009, 011, 030 | School identity, active configuration summary, settings navigation | View effective settings; navigate | Configuration View | M04 |
| SC-P02 | School Profile & Branding | View / Edit | 001–003 | Institution information, contact details, logo | View, Edit, Logo Preview, Save/Draft | Profile View / Edit | M04, shared media; M01–M03 and document consumers |
| SC-P03 | Academic Year Management | List / Management | 004–008 | Active year summary, year list, add/edit form | Create, Edit, Activate, Archive, View | Year View / Create / Edit / Activate / Archive | M04, M06, M27 |
| SC-P04 | Academic Medium Settings | Configuration | 009–010 | Medium list, default medium | Enable, Disable, Set Default | Medium View / Manage | M01, M03, M06, M07, M10–M13 |
| SC-P05 | Weekly Working Days | Configuration | 011 | Academic year selector, seven-day configuration | Set Working Day, Set Closed Day, Save | Calendar View / Working Days Manage | M01, M03, M09, M14/M15 |
| SC-P06 | Holidays & Academic Calendar | Calendar / List | 012–015 | Year selector, calendar, holiday list, add/edit form | Add, Edit, Cancel, View | Calendar View / Holiday Manage | M01, M03, M14/M15 |
| SC-P07 | Period & Break Settings | Configuration | 016–017 | Period configuration, break configuration, time preview | Configure, Preview, Save | Period View / Configure | M12, M14/M15 |
| SC-P08 | Grading Scale Management | List / Management | 018–020 | Scale list, applicable classes, version, status | Create, View, Revise, Assign | Grading View / Manage | M12, M20, M21 |
| SC-P09 | Grading Scale Editor | Form / Preview | 018–021 | Scale details, grade rules, class assignment, preview | Add Grade Row, Edit, Validate, Save Draft | Grading View / Create / Revise | M12, M20, M21 |
| SC-P10 | Default Examination Rules | Configuration | 022 | Default pass percentage, GPA precision, exam rule profile | View, Edit, Validate, Save | Exam Configuration View / Edit | M20, M21 |
| SC-P11 | Document Template Management | List / Management | 023, 026 | Template list, document type, version, default status | Create, Edit, Preview, View Versions | Template View / Manage | M16, M18/M19, M22–M24 |
| SC-P12 | Document Template Editor | Form / Preview | 023–026 | Template details, branding, header/footer, signatory, preview | Create, Edit, Preview, Set Default, Save Draft | Template View / Create / Edit | P13 and document source modules |
| SC-P13 | Authorized Signatures & Seal | Management | 024–025 | Signatory list, signature assets, seal | Assign, Upload, Preview, Replace | Restricted View / Signature & Seal Manage | M05, M07, M08 |
| SC-P14 | Language & Regional Settings | Configuration | 027 | Interface language, document language, date/time formats | Configure, Preview, Save | Settings View / Edit | All applicable modules |
| SC-P15 | Configuration History & Approval | History / Workflow | 028–030 | Pending changes, comparison, version history, export | Review, Approve, Apply, Return for Revision, Export | History View / Approve / Apply / Export | M05, M03 |

## Page-specific decisions

- P01: effective configuration summary, active year, enabled mediums, working-day count, version and settings links. No new M03 KPI. View permission only.
- P02: official profile, logo preview/upload/replace. Original logo remains the initial reference. Shared authoritative identity for website/dashboard/documents.
- P03: list, shared add/edit form, activation/archive confirmation. Archive is not deletion; activation does not promote students.
- P04: enabled medium list and default; dependency check before disable; preserve historical records.
- P05: year-specific seven-day working configuration.
- P06: calendar/list toggle on the same page, same underlying source; holiday add/edit/cancel. Distinct closed days, no double counting. Sample dates and counts are illustrative.
- P07: optional shift, period/break defaults and generated time preview, no teacher/subject assignment.
- P08: grading scale inventory, class scope, versions and status. Existing used versions immutable; revise with new version.
- P09: shared create/revise editor, rule rows, class assignment, validation preview and draft. Grade thresholds in example are not institution policy.
- P10: default pass percentage, GPA precision and approved M20 exam rule profile reference; do not fabricate unavailable profile.
- P11: template list, document type, version/default status, preview, edit and version view.
- P12: common template details, branding, header/footer, signatories, preview, default template and draft. Specialized document layout remains source module responsibility. Document categories shown (ID card, question paper, marksheet, admit card, seat plan, management report) are illustrative of approved scope, not fixed template count.
- P13: authorized staff references, protected signature/seal upload/replace/preview; private storage, no public gallery.
- P14: default interface/document language, date/time display formats; Asia/Dhaka system context; independent of academic medium.
- P15: pending changes, review comparison, history/export; applicable approvals only; direct save where later rules allow. Approval permissions independent of view/edit. No unnecessary approval workflow for basic settings.
- All page previews are conceptual, not actual browser rendering. All examples are fictional; no real configuration was created.

## Approved function-to-page mapping

| Function ID | Function | Page (SC-) |
|---|---|---|
| SCF-001 | View School Profile | P01, P02 |
| SCF-002 | Edit School Information | P02 |
| SCF-003 | Manage School Logo | P02 |
| SCF-004 | View Academic Years | P01, P03 |
| SCF-005 | Create Academic Year | P03 |
| SCF-006 | Edit Academic Year | P03 |
| SCF-007 | Activate Academic Year | P03 |
| SCF-008 | Archive Academic Year | P03 |
| SCF-009 | Manage Academic Mediums | P04 |
| SCF-010 | Set Default Medium | P04 |
| SCF-011 | Configure Weekly Working Days | P05 |
| SCF-012 | Add Holiday | P06 |
| SCF-013 | Edit Holiday | P06 |
| SCF-014 | Remove / Cancel Holiday | P06 |
| SCF-015 | View Academic Calendar | P06 |
| SCF-016 | Configure Period Defaults | P07 |
| SCF-017 | Configure Break Defaults | P07 |
| SCF-018 | Create Grading Scale | P08, P09 |
| SCF-019 | Revise Grading Scale | P08, P09 |
| SCF-020 | Assign Grading Scale | P08, P09 |
| SCF-021 | Preview & Validate Grades | P09 |
| SCF-022 | Configure Default Exam Rules | P10 |
| SCF-023 | Manage Document Templates | P11, P12 |
| SCF-024 | Configure Authorized Signatories | P12, P13 |
| SCF-025 | Manage Signature & Seal Assets | P13 |
| SCF-026 | Preview Document Template | P11, P12 |
| SCF-027 | Manage Localization Settings | P14 |
| SCF-028 | Save Configuration Draft | Applicable editors, P15 |
| SCF-029 | Approve & Apply Configuration | P15 |
| SCF-030 | Configuration History & Export | P01, P15 |

## Nine navigation groups

Settings > School Configuration within the shared dashboard sidebar.

| Group | Pages (SC-) |
|---|---|
| General Configuration | P01, P02 |
| Academic Year | P03 |
| Academic Medium | P04 |
| Academic Calendar | P05, P06 |
| Class Timing | P07 |
| Grading & Examination | P08, P10 (P09 via P08) |
| Document Settings | P11, P13 (P12 via P11) |
| Localization | P14 |
| Configuration Control | P15 |
P09 and P12 are contextual editors, not sidebar entries. Overview links and authorized navigation use the same pages. Flow: overview → relevant settings → edit/validate → permitted direct apply or P15 review/approval → effective configuration; preserve history.

## Ten modal / drawer / dialog components

| ID | Name | Parent (SC-) |
|---|---|---|
| SC-MD-001 | Logo Upload & Preview | P02 |
| SC-MD-002 | Add / Edit Academic Year | P03 |
| SC-MD-003 | Activate Academic Year Confirmation | P03 |
| SC-MD-004 | Archive Academic Year Confirmation | P03 |
| SC-MD-005 | Medium Disable Confirmation | P04 |
| SC-MD-006 | Add / Edit Holiday | P06 |
| SC-MD-007 | Cancel Holiday Confirmation | P06 |
| SC-MD-008 | Grading Version History | P08 |
| SC-MD-009 | Signature / Seal Upload | P13 |
| SC-MD-010 | Configuration Approval Confirmation | P15 |
These are page components, not additional pages.

## Approved proposed routes and frontend files

Logical route prefix /admin/configuration/; final namespace and collision avoidance with Django admin in Phase 01. All templates are under frontend/admin_dashboard/pages/configuration/.

| Page ID | Route suffix | Template |
|---|---|---|
| SC-P01 | (root) | overview.html |
| SC-P02 | profile/ | school_profile.html |
| SC-P03 | academic-years/ | academic_years.html |
| SC-P04 | mediums/ | medium_settings.html |
| SC-P05 | working-days/ | working_days.html |
| SC-P06 | calendar/ | academic_calendar.html |
| SC-P07 | periods/ | period_settings.html |
| SC-P08 | grading-scales/ | grading_scales.html |
| SC-P09 | grading-scales/new/ or ID-based edit | grading_scale_editor.html |
| SC-P10 | exam-defaults/ | exam_defaults.html |
| SC-P11 | document-templates/ | document_templates.html |
| SC-P12 | document-templates/new/ or ID-based edit | document_template_editor.html |
| SC-P13 | signatures/ | signatures_seal.html |
| SC-P14 | localization/ | localization.html |
| SC-P15 | history/ | configuration_history.html |

Shared layout: frontend/admin_dashboard/layouts/base.html.
Reusable components under frontend/admin_dashboard/components/configuration/: configuration_navigation.html, configuration_summary.html, academic_year_form.html, holiday_form.html, grade_rule_rows.html, template_preview.html, version_history.html.
Styles: frontend/admin_dashboard/css/configuration.css.
Scripts under frontend/admin_dashboard/js/configuration/: academic_years.js, calendar.js, period_settings.js, grading_editor.js, template_editor.js.
Backend ownership: backend/apps/schools/ models.py, forms.py, views.py, urls.py, selectors.py, validators.py, permissions.py, migrations/, tests/ and services/ (profile.py, academic_year.py, medium.py, calendar.py, period.py, grading.py, documents.py, configuration.py).
This is proposed implementation ownership, not actual files to create now. Reuse shared components; avoid empty files and duplicate business logic.

## Design and permission protection

Use existing dashboard.html, original logo, shared sidebar/topbar, reusable forms, buttons, tables, dialogs, same spacing/radius and responsive desktop/tablet/mobile design. Palette #103E80, #059669, #FFD21A, #F5F7FB, #FFFFFF, #172B4D. Red only for appropriate semantic errors. Logical permissions in inventory; final codes/role assignments M05. View does not imply edit/approve/apply/export. Backend independently checks institution and permission.

## Twelve approved page acceptance criteria

| Test ID | Scenario | Expected |
|---|---|---|
| SC-PT-001 | Function Coverage | All 30 functions mapped |
| SC-PT-002 | Page Identity | 15 unique page IDs |
| SC-PT-003 | Navigation | Authorized access to all pages |
| SC-PT-004 | Common Layout | Shared sidebar and topbar |
| SC-PT-005 | Academic Year Form | Reuse create/edit form |
| SC-PT-006 | Medium Configuration | Support multiple mediums |
| SC-PT-007 | Holiday Page | Calendar and list use same source |
| SC-PT-008 | Period Preview | Preview schedule from configuration |
| SC-PT-009 | Grading Editor | Reuse create/revise editor |
| SC-PT-010 | Document Editor | Template settings and preview |
| SC-PT-011 | Permission | No unauthorized sensitive page or action |
| SC-PT-012 | Architecture | Separate frontend and backend file ownership |

## Remaining dependencies

Class and shift assignment depends on M12; exam rule profiles on M20; staff signatories on M07/M08; M05 final permissions; M03 activity/approval integration uses actual workflow. Exact fields, conditional rules, output columns, filters, schema and browser wireframes will be reviewed in later steps. No new table, code, migration or runtime test. P01's summary is read-only; no new functional module. Next authorized proposal: M04-03 Page Structure & Filter Applicability; no approval of its content yet.
