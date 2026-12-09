# M04 — School Configuration: UI/UX Wireframe Specification
- Step M04-09 / Phase 00 — STEP 00.02; Revision 01; APPROVED by owner 2026-12-09.
- Approval: “M04-এর প্রস্তাবিত ১৫টি UI/UX Wireframe, ৭০টি Page Section, ৯টি Navigation Group, ১০টি Dialog, ৮৪টি Input/Control Placement, ৫১টি Output Coverage, ২২টি Reusable Component, ২৫টি UI/UX Rule, ৩০টি UI/UX Acceptance Test, Responsive Layout এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-09 Documentation Push করে যাচাই করো। এরপর M04-10 Final Documentation তৈরি করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Page inventory](02_Page_Inventory.md), [Page structure](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Business rules](06_Business_Rules.md), [Integration](07_Module_Integration.md), [Database R02](08_Database_Mapping.md), [Architecture](../../master/ARCHITECTURE_V1.0.md).
- 15 page wireframes, 70 sections, 9 navigation groups, 10 dialogs, 84 input/control placements, 51 output IDs, 22 component specifications, 25 UX rules, 30 planned tests. Textual wireframe checkpoint of approved conceptual illustrations, not browser screenshots, no functional code.

## Master design protection
Original [dashboard.html](https://github.com/kawsarwasa/luminousidealschool/blob/df5828234cbc841e9b65400ff826eaf65e5cefa3/dashboard.html) blob 19da80880d74047c9958117703acfd209f2c9422; original index.html blob 946ced8499c42c3c1997f8425d6eda00c6935c79; existing school-logo.svg unchanged. Owner's two reference images visual intent, source CSS implementation baseline. DP-001–015 and DP-TC-001–010 binding; prior emerald replacement superseded. Dashboard navy #073479, blue #0753A8, red #D70B26, gold #FFCF00, background #EDF2F9, white cards, ink #132344, muted #61718A, border #E1E6EF. Original body Arial/Helvetica/sans-serif 14px/1.45; scoped Segoe UI where present; heading responsive 22–31px, panel title 16px, table head 11px/body 12px, sidebar 236px, topbar 69px, card radius 14px, nav radius 8px, nav font 14px weight 600. Blue gradients, red active menu and red/gold waves, original logo, gold focus outline, CSS shadow. Green semantic success, not brand replacement. Public website retains distinct original serif headings and Arial body. Bangla font addition separately approved. No theme DB fields. Examples not real records or scope additions. New form style extends original design, no new global theme.

## Master wireframe (shared shell)
```text
┌──────────────────┬─────────────────────────────────────────┐
│ Original logo    │ Menu | Red/gold wave | Search | Bell | User │
│ School identity  ├─────────────────────────────────────────┤
│ Existing menu    │ Breadcrumb / page heading / context      │
│ Settings active  │ Applicable summary / filter             │
│  School Config   │ White card: page-specific form/list       │
│  9 groups        │ Conditional preview / validation          │
│ Red/gold waves   │ Permission-aware actions / feedback       │
└──────────────────┴─────────────────────────────────────────┘
```
Overview uses four sample summary cards (year, enabled mediums, working days, version), navigation cards, effective readiness and last update. No duplicate M03 KPI. The same shell is reused across all fifteen pages.

## Navigation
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

## Page wireframes
| Page | Name | Layout order | Manual/extra inputs (SC-) | Filters (SC-FLT-) | Behavior |
|---|---|---|---|---|---|
| SC-P01 | Configuration Overview | Effective school identity and summary cards → nine settings navigation cards/readiness → last updated | — | — | Read-only; no filter, navigate; authorized summary export |
| SC-P02 | School Profile & Branding | Current profile/logo → institution info 2 columns → contact full address and phone/email → branding preview → actions | 001–009 | — | MD-001; direct apply only for eligible changes, otherwise draft/review |
| SC-P03 | Academic Year Management | Active-year card → search/status → year table → row actions and export | 010–012 | 001/003 | MD-002–004; no arbitrary status dropdown; activation not promotion |
| SC-P04 | Academic Medium Settings | Three medium switches/list → default enabled medium selector → dependency info → actions | 013–014 | — | MD-005; last enabled cannot disable; save means applicable workflow |
| SC-P05 | Weekly Working Days | Year selector → seven-day working/closed grid → weekly counts → actions | 015 | 002 | Mobile vertical list; active year default, no false zero |
| SC-P06 | Holidays & Academic Calendar | Year + month navigation → calendar totals → calendar/list toggle → filtered holiday table → add/edit/cancel | 016–019 | 001–006 | MD-006/007; list filters do not change calendar totals; inclusive dates |
| SC-P07 | Period & Break Settings | Year and applicable shift context → period inputs → break toggle/conditional inputs → generated preview → validation/actions | 020–025; X-007 | 002/007 | SC-020 default shift separate from context; hide shift if N/A; break off both NULL |
| SC-P08 | Grading Scale Management | Create action → search/class/status → version inventory → view/revise/assign/history | — | 001/003/008 | MD-008; immutable approved versions, contextual P09 |
| SC-P09 | Grading Scale Editor | Name/version/mode → class applicability → maximum GP when applicable → repeating grade rows → sample validation → actions | 026–030; X-003/005/012 | — | Grade-only GP and max GP hidden/N/A; preview sample only; class defaults controlled |
| SC-P10 | Default Examination Rules | Effective defaults → pass percentage and GPA precision → approved M20 profile selector → warning/validation/actions | 031–033 | — | Unavailable profile disabled with reason; no historic override |
| SC-P11 | Document Template Management | New template → search/type/status/default → card/list inventory → preview/edit/version actions | — | 001/003/009/010 | Contextual P12; full approved list columns retained |
| SC-P12 | Document Template Editor | Template info/type/name/version → paper size → header/footer/logo → authorized signatory/position/seal → sample preview → default proposal/actions | 034–040/043; X-004/008 | — | Desktop form left/preview right; stack mobile; SAMPLE — NOT ISSUED |
| SC-P13 | Authorized Signatures & Seal | Search/designation/status → signatory list → authorized reference/staff/designation/dates/types → protected asset cards → actions | 040–042; X-001/002/009/010/011 | 001/003/011 | MD-009; effective-from/to, authorized types; private preview |
| SC-P14 | Language & Regional Settings | UI/document language → date/time format → read-only timezone → display preview → save/cancel | 044–047 | — | Locale independent of academic medium; no branding/font replacement |
| SC-P15 | Configuration History & Approval | Draft/pending/history tabs → filters → full history table → before/after comparison → remarks → permission-aware actions/export | X-006 | 001/003/006/012/013 | MD-010; separate approve/apply/return; version conflict warning |

## 70 approved page sections (retained IDs)
### SC-P01 — Configuration Overview

| Section ID | Content |
|---|---|
| SC-P01-S01 | School Identity: name, logo, profile summary |
| SC-P01-S02 | Configuration Summary: active year, mediums, working days, version |
| SC-P01-S03 | Settings Navigation: applicable settings pages |
| SC-P01-S04 | Last Updated: effective configuration change information |

### SC-P02 — School Profile & Branding

| Section ID | Content |
|---|---|
| SC-P02-S01 | Profile Header: current school name, logo, status |
| SC-P02-S02 | Institution Information: Bangla/English name, EIIN, board, established year |
| SC-P02-S03 | Contact Information: address, phone, email |
| SC-P02-S04 | Branding: logo upload and preview |
| SC-P02-S05 | Form Actions: edit, save/draft, cancel |

### SC-P03 — Academic Year Management

| Section ID | Content |
|---|---|
| SC-P03-S01 | Current Active Year: name, start, end |
| SC-P03-S02 | Search & Filter: keyword, year status |
| SC-P03-S03 | Academic Year Table: authorized years |
| SC-P03-S04 | Management Actions: add, edit, activate, archive |

### SC-P04 — Academic Medium Settings

| Section ID | Content |
|---|---|
| SC-P04-S01 | Medium Inventory: Bangla Version, English Version, English Medium |
| SC-P04-S02 | Default Medium: enabled options |
| SC-P04-S03 | Dependency Information: usage |
| SC-P04-S04 | Form Actions: enable, disable, save, cancel |

### SC-P05 — Weekly Working Days

| Section ID | Content |
|---|---|
| SC-P05-S01 | Academic Year Context: selected year |
| SC-P05-S02 | Weekly Configuration: seven working/closed choices |
| SC-P05-S03 | Summary: weekly working and closed counts |
| SC-P05-S04 | Form Actions: save/draft, cancel |

### SC-P06 — Holidays & Academic Calendar

| Section ID | Content |
|---|---|
| SC-P06-S01 | Calendar Context: academic year, month |
| SC-P06-S02 | Calendar Summary: working, closed, holiday dates |
| SC-P06-S03 | Calendar View: effective calendar |
| SC-P06-S04 | Holiday List View: search, type, date range, status |
| SC-P06-S05 | Holiday Actions: add, edit, cancel |

### SC-P07 — Period & Break Settings

| Section ID | Content |
|---|---|
| SC-P07-S01 | Academic Context: year, optional shift |
| SC-P07-S02 | Period Configuration: start, count, duration |
| SC-P07-S03 | Break Configuration: after period, duration |
| SC-P07-S04 | Generated Preview: period time structure |
| SC-P07-S05 | Validation & Actions: validate, save/draft, cancel |

### SC-P08 — Grading Scale Management

| Section ID | Content |
|---|---|
| SC-P08-S01 | Page Header: create scale |
| SC-P08-S02 | Filter Bar: search, class, status |
| SC-P08-S03 | Grading Scale Inventory: name, current version, scope |
| SC-P08-S04 | Management Actions: view, revise, assign, version history |

### SC-P09 — Grading Scale Editor

| Section ID | Content |
|---|---|
| SC-P09-S01 | Scale Information: name, version context |
| SC-P09-S02 | Class Applicability: class selection |
| SC-P09-S03 | Grade Rules: repeating rows |
| SC-P09-S04 | Validation Preview: percentage, grade, point |
| SC-P09-S05 | Form Actions: validate, save draft, cancel |

### SC-P10 — Default Examination Rules

| Section ID | Content |
|---|---|
| SC-P10-S01 | Current Defaults: effective exam configuration |
| SC-P10-S02 | Default Rules: pass percentage, GPA precision |
| SC-P10-S03 | Exam Rule Profile: approved M20 reference |
| SC-P10-S04 | Validation & Actions: validate, save/draft, cancel |

### SC-P11 — Document Template Management

| Section ID | Content |
|---|---|
| SC-P11-S01 | Page Header: new template |
| SC-P11-S02 | Filter Bar: document type, status, search, default |
| SC-P11-S03 | Template Inventory: name, type, version, default status |
| SC-P11-S04 | Actions: preview, edit, view versions |

### SC-P12 — Document Template Editor

| Section ID | Content |
|---|---|
| SC-P12-S01 | Template Information: type, name, version |
| SC-P12-S02 | Page Configuration: paper size |
| SC-P12-S03 | Branding: header, footer, logo visibility |
| SC-P12-S04 | Signatory Configuration: authorized reference and assets |
| SC-P12-S05 | Document Preview: sample rendering |
| SC-P12-S06 | Form Actions: set default, validate, save draft, cancel |

### SC-P13 — Authorized Signatures & Seal

| Section ID | Content |
|---|---|
| SC-P13-S01 | Authorized Signatory List: staff, designation, status |
| SC-P13-S02 | Signatory Form: authorized staff reference |
| SC-P13-S03 | Signature Asset: protected upload/preview/replace |
| SC-P13-S04 | Institution Seal: protected upload/preview/replace |
| SC-P13-S05 | Save & Security Notice: permission and validation |

### SC-P14 — Language & Regional Settings

| Section ID | Content |
|---|---|
| SC-P14-S01 | Language Configuration: UI/document language |
| SC-P14-S02 | Regional Format: date/time format |
| SC-P14-S03 | System Context: read-only timezone |
| SC-P14-S04 | Display Preview: sample date/time/title |
| SC-P14-S05 | Form Actions: save, cancel |

### SC-P15 — Configuration History & Approval

| Section ID | Content |
|---|---|
| SC-P15-S01 | Workflow Tabs: draft, pending review, history |
| SC-P15-S02 | Filter Bar: category, status, date range, actor, search |
| SC-P15-S03 | Configuration List: version, category, actor, status |
| SC-P15-S04 | Change Comparison: previous/proposed |
| SC-P15-S05 | Approval Actions: approve, apply, return for revision |
| SC-P15-S06 | History Export: authorized summary |
Layout sketches omit some columns/actions for compactness: full approved M04-03/05 field and output inventories control, not the illustrative omissions. P02 authorized logo preview, P03 add/edit dialog, P06 calendar and list use common source, P07 sample 7×45 minutes and 30-minute break after period 3 = 315 teaching/345 total, end 14:45 from 09:00. P09 sample grades 80 A+ 5,70 A 4,60 A- 3.5,50 B 3,40 C 2,33 D 1,0 F 0; upper threshold exclusive except 100; example only, no rounding policy. P10 example 33%, precision 2 not institutional policy. P12 sample marksheet is not issued; source modules own layouts. P13 protected assets and authorization; sample staff not real. P14 Asia/Dhaka read-only. P15 pending/draft/history tab examples are separate states, never mix effective and pending counts. No sample dates or metrics hardcoded in implementation.

## 10 dialog wireframes
| ID | Title | Parent | Body placement | Primary action (where permitted) |
|---|---|---|---|---|
| SC-MD-001 | Logo Upload & Preview | P02 | Current logo; select file; new preview | Upload/replace |
| SC-MD-002 | Add/Edit Academic Year | P03 | Name; start; end | Save draft |
| SC-MD-003 | Activate Academic Year | P03 | Current and proposed year; impact | Confirm/submit |
| SC-MD-004 | Archive Academic Year | P03 | Selected year; unfinished work; dependencies | Confirm archive request |
| SC-MD-005 | Disable Academic Medium | P04 | Medium; dependencies; historical reference protection | Confirm disable request |
| SC-MD-006 | Add/Edit Holiday | P06 | Name; type; start; end | Save holiday (applicable workflow) |
| SC-MD-007 | Cancel Holiday | P06 | Details; calendar impact; published conflicts | Confirm cancellation |
| SC-MD-008 | Grading Version History | P08 | Version list; classes; status | View selected version |
| SC-MD-009 | Signature/Seal Upload | P13 | Authorized reference; protected upload; restricted preview | Save draft |
| SC-MD-010 | Configuration Approval | P15 | Previous/proposed; validation; remarks | Approve/apply per permission |
Shared modal title/close, body, footer cancel/confirm; keyboard focus trap, restore focus, responsive scroll; unsaved confirmation shared, not eleventh dialog. Actions subject to M04-06 risk matrix.

## 84 input/control placement
Manual placement in page matrix above, SC-040 shared P12/P13 counts once. SC-X-009–011 P13, SC-X-012 P09. All 47 baseline, 12 extra, 13 filter/context and 12 automatic IDs retained. Storage reference from R02:
| ID | Source |
|---|---|
| SC-001 | schools.name_bn |
| SC-002 | schools.name_en |
| SC-003 | schools.eiin |
| SC-004 | schools.board_id |
| SC-005 | schools.logo_id |
| SC-006 | schools.established_year |
| SC-007 | schools.address |
| SC-008 | schools.phone |
| SC-009 | schools.email |
| SC-010 | academic_years.name |
| SC-011 | academic_years.start_date |
| SC-012 | academic_years.end_date |
| SC-013 | school_mediums.is_enabled (multiple rows) |
| SC-014 | school_settings.default_medium_id |
| SC-015 | working_days.weekday,is_working |
| SC-016 | school_holidays.title |
| SC-017 | school_holidays.start_date |
| SC-018 | school_holidays.end_date |
| SC-019 | school_holidays.holiday_type |
| SC-020 | school_settings.default_shift_id |
| SC-021 | period_settings.period_count |
| SC-022 | period_settings.duration_minutes |
| SC-023 | period_settings.start_time |
| SC-024 | period_settings.break_after |
| SC-025 | period_settings.break_duration |
| SC-026 | grading_scales.name |
| SC-027 | grading_scale_classes.class_id; effective default assignment where applicable |
| SC-028 | grade_rules.grade |
| SC-029 | grade_rules.min_percentage |
| SC-030 | grade_rules.grade_point |
| SC-031 | school_settings.default_pass_percentage |
| SC-032 | school_settings.default_gpa_precision |
| SC-033 | school_settings.default_exam_rule_id |
| SC-034 | document_templates.document_type |
| SC-035 | document_templates.name |
| SC-036 | document_templates.paper_size |
| SC-037 | document_templates.header |
| SC-038 | document_templates.footer |
| SC-039 | document_templates.show_logo |
| SC-040 | document_template_signatures.signature_id; existing signatory reference |
| SC-041 | authorized_signatures.file_id |
| SC-042 | schools.seal_id |
| SC-043 | document_templates.is_default |
| SC-044 | school_settings.default_language |
| SC-045 | school_settings.document_language |
| SC-046 | school_settings.date_format |
| SC-047 | school_settings.time_format |
| SC-X-001 | authorized_signatures.staff_id |
| SC-X-002 | authorized_signatures.designation_id |
| SC-X-003 | grading_scale_versions.maximum_gp |
| SC-X-004 | document_template_signatures.position |
| SC-X-005 | Temporary grade preview; no storage |
| SC-X-006 | configuration_change_actions.remarks |
| SC-X-007 | Derived from break_after/break_duration |
| SC-X-008 | document_templates.seal_file_id |
| SC-X-009 | authorized_signatures.effective_from (P13 date, default apply date; future allowed if approved) |
| SC-X-010 | authorized_signatures.effective_to (P13 nullable date >= from) |
| SC-X-011 | authorized_signatures.allowed_document_types (P13 multi-select approved codes) |
| SC-X-012 | grading_scale_versions.grading_mode (P09 select grade_point/grade_only) |
| SC-FLT-001 | Authorized search columns |
| SC-FLT-002 | academic_years.id |
| SC-FLT-003 | Applicable record status |
| SC-FLT-004 | Derived calendar month scope |
| SC-FLT-005 | school_holidays.holiday_type |
| SC-FLT-006 | From/to query scope |
| SC-FLT-007 | shifts.id nullable context |
| SC-FLT-008 | classes.id |
| SC-FLT-009 | document_templates.document_type |
| SC-FLT-010 | document_templates.is_default |
| SC-FLT-011 | designations.id |
| SC-FLT-012 | configuration_change_requests.category |
| SC-FLT-013 | Authorized actor/user reference |
| SC-A-001 | Authenticated schools.id |
| SC-A-002 | Validated academic year context |
| SC-A-003 | academic_years.status |
| SC-A-004 | Query effective active year |
| SC-A-005 | school_settings.timezone |
| SC-A-006 | Applicable created_at |
| SC-A-007 | Applicable updated_at |
| SC-A-008 | Authenticated actor/user FK |
| SC-A-009 | Applicable record/configuration version |
| SC-A-010 | Derived working days |
| SC-A-011 | Derived unique holiday dates |
| SC-A-012 | Derived grade upper boundary |
SC-X-009–012 are approved Revision 02 additions, 12 total additional IDs; no new pages. SC-031/032 corrected to school default storage; SC-040 shared reference. Filter/context/automatic/preview IDs not additional persisted columns.

### Applicable filter placement
| ID | Control | Kind | Default | Pages |
|---|---|---|---|---|
| SC-FLT-001 | Search Keyword | List Filter | Empty | P03,P06 list,P08,P11,P13,P15 |
| SC-FLT-002 | Academic Year | Context Selector | Active year | P05,P06,P07 |
| SC-FLT-003 | Record Status | List Filter | All authorized states | P03,P06 list,P08,P11,P13,P15 |
| SC-FLT-004 | Calendar Month | View Navigation | Applicable month | P06 calendar |
| SC-FLT-005 | Holiday Type | List Filter | All | P06 list |
| SC-FLT-006 | Date Range | List Filter | All applicable dates | P06 list,P15 |
| SC-FLT-007 | Shift | Conditional Context | Configured default if applicable | P07 conditional |
| SC-FLT-008 | Applicable Class | List Filter | All | P08 conditional |
| SC-FLT-009 | Document Type | List Filter | All | P11 |
| SC-FLT-010 | Default Template | List Filter | All | P11 |
| SC-FLT-011 | Designation | List Filter | All | P13 conditional |
| SC-FLT-012 | Configuration Category | List Filter | All | P15 |
| SC-FLT-013 | Changed / Submitted By | List Filter | All authorized users | P15 |
Unlisted pages do not use a list filter. P06 month is calendar-only; list filters do not change full calendar totals. Context controls select configuration scope; they are not record search filters. Configuration inputs change settings only through validated save/apply.
### Automatic placement
SC-A-001 hidden trusted school context; 002 validated year context; 003 year status P03; 004 active year P01/P03; 005 timezone P14; 006/007 created/updated time applicable details; 008 actor history; 009 record/config version; 010/011 calendar counts P06; 012 grade upper bound P09. No manual edit of automatic fields.

## Output coverage (51 IDs retained)
| ID | Page | Output content | Scope and behavior |
|---|---|---|---|
| SC-OUT-001 | Configuration Overview | School identity/logo; active year; enabled medium count; weekly working days; effective version; readiness; last effective update; authorized navigation | No filter; effective only; no new M03 KPI |
| SC-OUT-002 | School Profile & Branding | Effective SC-001–009 profile; shared identity; unknown fields not fabricated | No filter; M02 editorial content separate |
| SC-OUT-003 | Academic Year Management | Active year summary; list; inclusive duration; lifecycle; authorized actions | Search/status; preserve archived years |
| SC-OUT-004 | Academic Medium Settings | Enabled/disabled list; enabled count; default medium; authorized actions | No filter; historical disabled reference preserved |
| SC-OUT-005 | Weekly Working Days | Seven weekday statuses; working and closed counts | Year context; missing configuration not seven closed days |
| SC-OUT-006 | Holidays & Academic Calendar | Calendar/list; date scope; unique holiday dates, weekly closure, total closure, working days and additional loss; holiday duration | Year/month calendar; list search/status/type/date filters only; same source |
| SC-OUT-007 | Period & Break Settings | Generated ordered periods and break; teaching time; break time; total duration; ending time | Year/optional shift context; no teacher, subject or room assignment |
| SC-OUT-008 | Grading Scale Management | Scale inventory; current version; class scope; status; version history; actions | Search/status/class; immutable used versions |
| SC-OUT-009 | Grading Scale Editor | Grade rule rows; derived boundaries; sample grade and GP; validation status | No list filter; selected scale/version; no actual result/GPA |
| SC-OUT-010 | Default Examination Rules | Effective school default pass percentage, GPA precision and approved M20 profile | No filter; no inference from existing grading version; missing storage/source unresolved |
| SC-OUT-011 | Document Template Management | Template inventory/card; type, name, version, size, default and status; preview | Search/status/type/default; draft default proposal not effective |
| SC-OUT-012 | Document Template Editor | Sample preview using header/footer/logo, paper size, authorized signatory/position/seal references and default proposal | No list filter; sample/not issued; source owns special layout and content |
| SC-OUT-013 | Authorized Signatures & Seal | Staff reference, designation, signature configured indicator, authorization status, seal status; restricted preview | Search/designation/status; no raw asset in ordinary reports |
| SC-OUT-014 | Language & Regional Settings | UI language, document language, date/time display, Asia/Dhaka read-only; sample preview | No filter; academic medium independent; stored dates unchanged; Bangla numeral policy later |
| SC-OUT-015 | Configuration History & Approval | Draft/pending/history; previous/proposed diff; review decision/remarks; effective version; actor/time/status; authorized export | Category/status/date/actor/search; exact workflow states/storage pending |

## Summary indicators
| ID | Name | Pages | Source/calculation |
|---|---|---|---|
| SC-SUM-001 | Active Academic Year | P01,P03 | Effective active year |
| SC-SUM-002 | Enabled Medium Count | P01,P04 | Count enabled records |
| SC-SUM-003 | Weekly Working Days | P01,P05 | Working weekday count |
| SC-SUM-004 | Configuration Version | P01,P15 | Effective snapshot |
| SC-SUM-005 | Last Updated | P01,P15 | Latest successful apply |
| SC-SUM-006 | Default Academic Medium | P04 | Effective default reference |
| SC-SUM-007 | Weekly Closed Days | P05 | 7 minus configured working weekdays |
| SC-SUM-008 | Total Working Days | P06 | Effective calendar count within scope |
| SC-SUM-009 | Total Closed Days | P06 | Distinct closed dates within scope |
| SC-SUM-010 | Total Holiday Dates | P06 | Distinct effective holiday dates within scope |
| SC-SUM-011 | Total Teaching Time | P07 | Count times duration, excluding break |
| SC-SUM-012 | Schedule Ending Time | P07 | Start plus teaching and break time |
Reuse calculations across pages/reports; label scope. Missing weekly setup is unavailable/not configured, not zero.

## Data tables
| ID | Name | Page | Columns |
|---|---|---|---|
| SC-TBL-001 | Academic Year List | P03 | Year; Start Date; End Date; Status; Action |
| SC-TBL-002 | Academic Medium List | P04 | Medium Name; Enabled Status; Default Indicator; Action |
| SC-TBL-003 | Weekly Working Days | P05 | Weekday; Working Status |
| SC-TBL-004 | Holiday List | P06 | Holiday Name; Holiday Type; Start Date; End Date; Duration; Status; Action |
| SC-TBL-005 | Period Structure | P07 | Sequence; Period / Break; Start Time; End Time; Duration |
| SC-TBL-006 | Grading Scale Inventory | P08 | Scale Name; Current Version; Applicable Classes; Status; Action |
| SC-TBL-007 | Grade Rules | P09 | Grade Name; Minimum Percentage; Effective Range; Grade Point |
| SC-TBL-008 | Document Template List | P11 | Template Name; Document Type; Version; Paper Size; Default Indicator; Status; Action |
| SC-TBL-009 | Authorized Signatories | P13 | Staff Reference; Designation; Signature Status; Status; Action |
| SC-TBL-010 | Configuration History | P15 | Version / Reference; Configuration Category; Change Summary; Submitted / Changed By; Changed Date & Time; Status; Approved By; Applied At; Action |
Action column is UI only, never exported as buttons. Permission-scoped record actions.

## Automatic outputs
| ID | Name | Page | Input/source | Calculation |
|---|---|---|---|---|
| SC-AO-001 | Academic Year Duration | P03 | SC-011,012 | End minus start +1 calendar days |
| SC-AO-002 | Individual Holiday Duration | P06 | SC-017,018 | End minus start +1 calendar days |
| SC-AO-003 | Additional Working Day Loss | P06 | SC-015–019 | Unique effective holiday dates that would otherwise be working days |
| SC-AO-004 | Generated Period Structure | P07 | SC-021–025,SC-X-007 | Sequential periods plus one configured break if enabled |
| SC-AO-005 | Effective Grade Boundaries | P09 | SC-029 | Minimum inclusive to next higher threshold exclusive; top includes 100 |
| SC-AO-006 | Sample Grade & Grade Point | P09 | SC-028–030,SC-X-003,005 | Highest threshold <= sample percentage; no GP if not applicable |
| SC-AO-007 | Document Template Preview | P12 | Template and branding inputs | Synthetic content; SAMPLE / NOT ISSUED |
| SC-AO-008 | Configuration Change Comparison | P15 | Effective and proposed values | Authorized field-level differences |
### Approved reports (retained output IDs)

| ID | Title | Page | PDF orientation | Filters/context | Content |
|---|---|---|---|---|---|
| SC-RPT-001 | School Information Sheet | P02 | A4 portrait (proposed) | None | School logo, Bangla/English names, applicable EIIN, board, established year, address, phone, email, effective version/time |
| SC-RPT-002 | Academic Year Report | P03 | A4 portrait | Search, record status | SL; Academic Year; Start Date; End Date; Duration; Status. Active year summary |
| SC-RPT-003 | Academic Calendar & Holiday Report | P06 | A4 landscape (proposed) | Year required; full year or date range; type/status/search list only | Total days, weekly closed, unique holiday dates, overlap, additional working day loss, total closed, working days; Holiday Name; Type; Start; End; Duration; Days within Report Scope; Status |
| SC-RPT-004 | Period & Break Structure Report | P07 | A4 portrait | Year; applicable shift | Sequence; Period / Break; Start; End; Duration; teaching, break and total duration |
| SC-RPT-005 | Grading Scale Report | P08/P09 | A4 portrait | Selected scale/version; class/status/search apply to inventory | Scale Name; Version; Applicable Classes; Version Status; Maximum GP; applicable Pass Percentage; GPA Precision; Grade; Minimum %; Displayed Range; Grade Point. Draft permitted only with permission and DRAFT — NOT EFFECTIVE label |
| SC-RPT-006 | Configuration Summary & History Report | P01/P15 | A4 landscape (proposed) | Category/status/date/actor/search history section only | A: Category; Setting; Effective Value. B: Version/Reference; Category; Change Summary; Changed By; Changed Date & Time; Status; Approved By; Applied At; applicable Review Remarks. Redact sensitive data |

All six reports preserve M04-05 exact columns, filters, formats, permission and version rules; no new output IDs. Samples are conceptual.

## 22 reusable logical components
| ID | Component | Responsibility |
|---|---|---|
| SC-UI-001 | Master Sidebar | Original Dashboard Navigation |
| SC-UI-002 | Master Topbar | Search, Notification, User |
| SC-UI-003 | School Identity | Original Logo and School Name |
| SC-UI-004 | Page Header & Breadcrumb | Page Context |
| SC-UI-005 | Configuration Navigation | Nine settings groups |
| SC-UI-006 | Summary Card | Configuration Indicators |
| SC-UI-007 | Readiness Indicator | Effective Setup Status |
| SC-UI-008 | Form Section | Common Form Layout |
| SC-UI-009 | Text & Numeric Field | Text/Number Inputs |
| SC-UI-010 | Select & Multi-select | Authorized Options |
| SC-UI-011 | Date & Time Field | Date/Time Inputs |
| SC-UI-012 | Checkbox, Radio & Switch | Conditional Settings |
| SC-UI-013 | File Upload & Preview | Media Upload |
| SC-UI-014 | Filter Bar | Applicable Filters |
| SC-UI-015 | Data Table & Pagination | Record Lists |
| SC-UI-016 | Calendar View | Effective Academic Calendar |
| SC-UI-017 | Repeating Grade Rows | Grading Editor |
| SC-UI-018 | Document Preview | Sample Branding Render |
| SC-UI-019 | Version History & Comparison | Configuration Review |
| SC-UI-020 | Dialog / Drawer | Shared Modal Behaviour |
| SC-UI-021 | Validation & Feedback | Errors, Loading, Success |
| SC-UI-022 | Report Preview & Export | Six approved reports |
Reuse M02/M03 components; not 22 mandatory new files. Common form styling: clear labels and required markers, text/number/date/time/select/multiselect/checkbox/switch, read-only and unavailable distinction, inline error and explanatory reason, protected upload with preview and allowed size/type; no invented options. Brand blue/red action styling with gold review, semantic green success, neutral secondary; distinct destructive confirmation and accessible focus. Actual CSS/component style verified during implementation.

## Responsive and workflow
1251+ full desktop, 1001–1250 adaptive cards, 721–1000 compact sidebar (200px at <=1000), <=720 drawer, <=360 narrow mobile actions wrap. Two columns desktop, one column narrow mobile, template and comparison panels stack, weekday vertical if needed, tables/grade rows scroll or authorized detail without dropping required columns, compact calendar. Retain original source responsive rules. 
Edit → validate/dependency/permission check → permitted direct apply or save draft/submit → authorized review/approve/apply → successful effective version/audit. Draft saved ≠ applied. Returned remarks required; stale base conflict/review. Show Loading, Empty, Not Configured, N/A, Validation Error, Restricted, Source Unavailable, Unsaved Changes, Draft Saved, Applied, Review Required, Version Conflict, Stale with timestamp, Processing Error. Text/icon plus color; no stale data for critical apply. Never show unauthorized sensitive assets.

## UX rules
| ID | Requirement |
|---|---|
| SC-UXR-001 | Reuse original dashboard shell |
| SC-UXR-002 | Use original SVG school logo |
| SC-UXR-003 | Preserve original red, blue, gold branding |
| SC-UXR-004 | Preserve original CSS typography and hierarchy |
| SC-UXR-005 | Keep 15 approved page IDs |
| SC-UXR-006 | Reuse nine navigation groups |
| SC-UXR-007 | P09/P12 contextual editors |
| SC-UXR-008 | Clear field labels |
| SC-UXR-009 | Distinguish required/optional/conditional |
| SC-UXR-010 | Inline field validation errors |
| SC-UXR-011 | Automatic read-only fields not editable |
| SC-UXR-012 | Hide inapplicable or show N/A |
| SC-UXR-013 | Show reason for unavailable source |
| SC-UXR-014 | Only applicable filters |
| SC-UXR-015 | Protect unsaved configuration on filter/context changes |
| SC-UXR-016 | Distinct draft save vs effective apply feedback |
| SC-UXR-017 | Impact and confirmation for important actions |
| SC-UXR-018 | Do not display unauthorized actions/private data |
| SC-UXR-019 | Sample/draft marker on preview |
| SC-UXR-020 | Grade-only mode excludes GP inputs |
| SC-UXR-021 | Clear signature validity and allowed document types |
| SC-UXR-022 | Responsive desktop/tablet/mobile |
| SC-UXR-023 | Keyboard focus, dialog focus trap, accessible labels |
| SC-UXR-024 | Reuse input/table/card/dialog patterns |
| SC-UXR-025 | No functionality beyond approved SRS |

## UI/UX acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-UT-001 | Dashboard Shell | Original layout |
| SC-UT-002 | Color Palette | Original brand colors |
| SC-UT-003 | Typography | Original font stack |
| SC-UT-004 | School Logo | Original SVG |
| SC-UT-005 | Navigation | Nine groups |
| SC-UT-006 | Page Coverage | 15 pages |
| SC-UT-007 | Overview | Effective configuration only |
| SC-UT-008 | Profile Form | All applicable fields |
| SC-UT-009 | Logo Upload | Preview and validation |
| SC-UT-010 | Academic Year Dialog | Separate activate/archive |
| SC-UT-011 | Medium Disable | Dependency warning |
| SC-UT-012 | Working Days | Seven correct states |
| SC-UT-013 | Calendar/List | Same source |
| SC-UT-014 | Holiday Filters | Calendar totals unchanged |
| SC-UT-015 | Optional Shift | Only when applicable |
| SC-UT-016 | Break Toggle | Conditional fields |
| SC-UT-017 | Period Preview | Correct generated times |
| SC-UT-018 | Grade Editor | Repeating rows |
| SC-UT-019 | Grade-only Mode | GP inapplicable |
| SC-UT-020 | Exam Profile Unavailable | Disabled with reason |
| SC-UT-021 | Template Preview | Sample indicator |
| SC-UT-022 | Signature Preview | Permission protection |
| SC-UT-023 | Signatory Dates/Types | Three added fields correct |
| SC-UT-024 | Localization Preview | Date/time/language correct |
| SC-UT-025 | Approval Comparison | Separate previous/proposed |
| SC-UT-026 | Validation Feedback | Inline error |
| SC-UT-027 | Unsaved Changes | Confirmation |
| SC-UT-028 | Responsive Layout | Desktop/tablet/mobile |
| SC-UT-029 | Keyboard Navigation | Focus and dialog accessibility |
| SC-UT-030 | Report Export | Version/filter/permission consistency |
Cumulative M04 207 planned test requirements (177+30); DP-TC 10 project-wide separate. Zero runtime/browser tests executed. Visual comparison, exact form styling, Bangla rendering and accessibility to be verified during approved implementation.

## File ownership (retained)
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
No application file created or changed. M04-10 compilation proposal authorized, not yet approved.
