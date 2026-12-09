# M04 — School Configuration Final Specification V1.0

- Phase 00 / STEP 00.02; M04-10; ACCEPTED by project owner, 2026-12-09.
- Luminous Ideal School, one Basic package, 27 modules. PostgreSQL / Django modular monolith. Documentation milestone only, implementation and runtime tests pending.
- Owner acceptance: “M04 — School Configuration Final Documentation V1.0 গ্রহণ করছি। সকল অনুমোদিত Specification, Consistency Reconciliation, Original Design Protection এবং Carry-forward Dependency Decisions বহাল রেখে M04-10 Final Documentation, Progress Tracker ও Change Log GitHub-এ Push করে যাচাই করো। M04-এর Documentation সম্পন্ন হিসেবে চিহ্নিত করো। এরপর M05 — User & Permission Management-এর Function List দিয়ে কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”

## Normative source register
The following nine accepted specifications at commit 3016fb48d2eba0264d28b0f47e11cd04719dcf87 remain binding in full; this consolidated register does not replace or omit their detailed requirements. Latest explicitly approved revisions control conflicts. No unapproved assumptions override them.
| Step | Specification | Git blob |
|---|---|---|
| M04-01 | [01_Function_List.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/01_Function_List.md) | a3000c50ca33acee1dc4b8d6016ad80546046b42 |
| M04-02 | [02_Page_Inventory.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/02_Page_Inventory.md) | e24dbc1a6017a1d5ccf86073512a5e012d368a87 |
| M04-03 | [03_Page_Structure.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/03_Page_Structure.md) | 1759ebfec0354aa116cabb1e3f3164ef1e81307d |
| M04-04 | [04_Input_Specification.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/04_Input_Specification.md) | 5eed8ee86279a45edadb01821a27083c8e2c0d38 |
| M04-05 | [05_Output_Specification.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/05_Output_Specification.md) | e4bfe3a33bf188872500b97ab9f6dd84d35a1ff8 |
| M04-06 | [06_Business_Rules.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/06_Business_Rules.md) | 5f1ea1b2e360a100db532418436674367d1687b2 |
| M04-07 | [07_Module_Integration.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/07_Module_Integration.md) | 37e09cd434ddd4b9eca75be887bd951296959be1 |
| M04-08 | [08_Database_Mapping.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/08_Database_Mapping.md) | b4d404da27976de1cd957a12d50e38656fbd8cad |
| M04-09 | [09_UI_UX_Wireframe.md](https://github.com/kawsarwasa/luminousidealschool/blob/3016fb48d2eba0264d28b0f47e11cd04719dcf87/docs/modules/M04_School_Configuration/09_UI_UX_Wireframe.md) | 09871eb0c10cb1f86c1e88f2fa74719fe56da230 |
Also binding: [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [Master Prompt](../../master/School_AI_Master_Prompt.txt), [Roadmap](../../roadmap/README.md). Original design policy DP-001–015 overrides obsolete emerald palette.

## Objective and boundary
Central authoritative institution identity, year, medium, calendar, period/break defaults, grading, examination defaults, common document branding, localization, approval and history. Reuse shared configuration, never duplicate master data. M02 owns editorial content; M27 promotion; M12 academic structure; M09 HR policy; M14/15 actual routines; M20 examination; M21 calculations; M07/08 staff master; M05 permissions; source modules document content. Excluded attendance, fees, accounts, RFID and other unapproved modules remain excluded.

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
70 unique sections in M04-03/09, 15 pages and 9 navigation groups; P09/P12 contextual editors. Full section IDs and layout order retained in M04-09.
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

## Final input inventory (84)
47 baseline, 12 additional, 13 filter/context, 12 automatic. SC-X-009–012 approved R02 additions; SC-040 shared P12/P13 counts once. Exact types, validation, defaults and placement per M04-04/08/09; storage mappings R02 supersede earlier candidates.
## 84 field/control mappings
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

## Final output inventory (51)
## Page outputs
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
### Reports
| ID | Report | Page | Paper | Filters | Columns |
|---|---|---|---|---|---|
| SC-RPT-001 | School Information Sheet | P02 | A4 portrait (proposed) | None | School logo, Bangla/English names, applicable EIIN, board, established year, address, phone, email, effective version/time |
| SC-RPT-002 | Academic Year Report | P03 | A4 portrait | Search, record status | SL; Academic Year; Start Date; End Date; Duration; Status. Active year summary |
| SC-RPT-003 | Academic Calendar & Holiday Report | P06 | A4 landscape (proposed) | Year required; full year or date range; type/status/search list only | Total days, weekly closed, unique holiday dates, overlap, additional working day loss, total closed, working days; Holiday Name; Type; Start; End; Duration; Days within Report Scope; Status |
| SC-RPT-004 | Period & Break Structure Report | P07 | A4 portrait | Year; applicable shift | Sequence; Period / Break; Start; End; Duration; teaching, break and total duration |
| SC-RPT-005 | Grading Scale Report | P08/P09 | A4 portrait | Selected scale/version; class/status/search apply to inventory | Scale Name; Version; Applicable Classes; Version Status; Maximum GP; applicable Pass Percentage; GPA Precision; Grade; Minimum %; Displayed Range; Grade Point. Draft permitted only with permission and DRAFT — NOT EFFECTIVE label |
| SC-RPT-006 | Configuration Summary & History Report | P01/P15 | A4 landscape (proposed) | Category/status/date/actor/search history section only | A: Category; Setting; Effective Value. B: Version/Reference; Category; Change Summary; Changed By; Changed Date & Time; Status; Approved By; Applied At; applicable Review Remarks. Redact sensitive data |
Full report design/filter/export rules in M04-05; typed Excel data, authorized scope/version, timestamp, applicable logo/name/header/footer, draft markers. M04-07 output traceability and M04-08 authoritative sources retained. No separate counter tables.

## Rules and decisions
| Category | ID range | Count |
|---|---|---:|
| Filters | SC-FR-001–018 | 18 |
| Input | SC-IV-001–030 | 30 |
| Output | SC-OR-001–024 | 24 |
| Business | SC-BR-001–110 | 110 |
| Integration | SC-IR-001–030 | 30 |
| Database | SC-DBR-001–030 | 30 |
| UI/UX | SC-UXR-001–025 | 25 |
| Total module rule IDs | | 267 |
| Project design | DP-001–015 | 15 |
All rule texts binding in respective source files; 282 combined IDs, not independent features.
| Decision ID | Topic | Approved decision |
|---|---|---|
| SC-DEC-001 | Active Academic Year | One default active year |
| SC-DEC-002 | Year Transition | Previous non-default; no automatic archive |
| SC-DEC-003 | Year Overlap | Warning and review; multiple years may be prepared |
| SC-DEC-004 | Medium Disable | Block operational dependencies; preserve history |
| SC-DEC-005 | Holiday Calculation | Unique dates |
| SC-DEC-006 | Published Schedule | No automatic rewrite |
| SC-DEC-007 | Grade-only Scale | Support; GP/GPA NULL/N/A where inapplicable |
| SC-DEC-008 | Historical Grading | Approved version immutable |
| SC-DEC-009 | Historical Documents | Issued snapshot unchanged |
| SC-DEC-010 | Approval Model | Risk-based direct apply/review |
| SC-DEC-011 | Small School Workflow | Explicit permission-based single administrator |
| SC-DEC-012 | Event Management | After commit; duplicate/failure protection |

## Approval applicability
| Change | Direct apply | Review / approval |
|---|---|---|
| UI Language | Yes | No |
| Date & Time Format | Yes | No |
| Document Language | Yes | No |
| Official Phone / Email | Yes | Where applicable |
| School Name / EIIN / Board | No | Yes |
| School Logo Replacement | No | Yes |
| Academic Year Draft Creation | Draft save | Not effective |
| Academic Year Activation | No | Yes |
| Academic Year Archive | No | Yes |
| Medium Enable / Disable | No | Yes |
| Default Medium Change | Yes | If dependency exists |
| Initial Weekly Working Days | Yes | If published dependency exists |
| Holiday Add / Edit / Cancel | Conditional | If published conflict |
| Initial Period Configuration | Yes | If published dependency exists |
| Grading Scale Apply | No | Yes |
| Examination Defaults Change | No | Yes |
| Template Draft / Preview | Draft save | Not effective |
| New Default Template | No | Yes |
| Signature / Seal Authorization | No | Yes |
| Signature / Seal Replacement | No | Yes |
Conditional changes depend on actual verified impact; unavailable dependency cannot be assumed absent. Direct apply still validates, authorizes, confirms where applicable and records version/audit.
Single Administrator Mode: one authorized administrator may review/apply only with explicit M05 permissions and policy permitting self-approval. Independent reviewer required where institutional policy requires; no bypass of actual signature authorization or mandatory independent review. Multi-user mode uses separate approver/operator according to policy. Neither is a new package.
Draft → Pending Review → Returned (remarks, revise/resubmit) or Approved → Authorized Apply → Applied. Direct apply only where authorized and validated; always audit/version. No draft or approval alone changes effective configuration.

## Integration register
26 other modules mapped in M04-07. 15 logical contracts, 16 event families, 14 event fields, 12 request and 12 response fields, 9 statuses, 30 rules, 24 tests. No separate microservice requirement.
| ID | Contract | Direction | Trace | Logical fields | Behavior |
|---|---|---|---|---|---|
| SC-INT-001 | Institution Identity & Branding | Outbound M04 → M01/M02/M03/documents | SC-001–009; OUT-002 | institution_id UUID; name_bn text; name_en nullable text; eiin nullable text; education_board reference; logo_reference media reference; established_year nullable integer; official_address text; official_phone/email nullable text; configuration_version integer | Live read or issued snapshot; public projection only approved fields |
| SC-INT-002 | Academic Year Context | Outbound → M03,M06,M10–M12,M14/M15,M20,M25–M27 | SC-010–012; OUT-003,SUM-001,TBL-001 | academic_year_id UUID; academic_year_name text; start_date/end_date date; lifecycle_status enum; is_default_active derived bool | Default context + explicit year reference; existing records/drafts and selected URL context unchanged |
| SC-INT-003 | Academic Medium Registry | Outbound → M01/M02/M03,M06/M07,M10–M13 | SC-013/014; OUT-004,SUM-002/006 | medium_id UUID; medium_code/name text; is_enabled bool; is_default derived bool | Validated enabled options intersect M12 applicability; history can resolve disabled mediums |
| SC-INT-004 | Academic Calendar | Outbound → M01,M03,M09,M14/M15,M20 | SC-015–019,FLT-002; OUT-005/006,SUM-003/007–010,AO-002/003 | academic_year_id; scope_start_date/end_date; weekly_working_days; effective_holidays; weekly_closed_dates; unique_holiday_dates; effective_working_days; calendar_version_reference | Shared date-scoped calculation; HR leave policy stays M09; public policy applies |
| SC-INT-005 | Period & Break Defaults | Outbound → M14/M15 | SC-021–025,X-007,FLT-002/007; OUT-007,TBL-005,AO-004 | academic_year_id; shift_id nullable; period_count; duration_minutes; start_time; break_after; break_duration; generated_periods; total_teaching_minutes; ending_time | New draft/generation defaults; not teacher/subject/room assignment |
| SC-INT-006 | Grading Scale Version | Outbound → M20/M21/M22 | SC-026–030,X-003; OUT-008/009,TBL-006/007 | grading_scale_id; grading_scale_version_id; version_number; applicable_class_ids; grade_rules; maximum_gp if applicable; pass_percentage version-specific; gpa_precision version-specific; status | Immutable approved reference pinned by exam; no retroactive result changes |
| SC-INT-007 | Examination Defaults | M04/M20 → M20/M21 | SC-031–033; OUT-010 | default_pass_percentage; default_gpa_precision; default_exam_rule_profile_id; configuration_version | New defaults only; approved exam-specific rules > selected approved rule version > school defaults; no invalid overrides; M20 owns profiles |
| SC-INT-008 | Document Template Version | Outbound → M16,M18/M19,M22–M24,reports | SC-034–040,043,X-004/008; OUT-011/012,AO-007 | template_id; template_version_reference; document_type; template_name; paper_size; header_text; footer_text; show_logo; signatory_assignments; seal_reference restricted; is_effective_default | Approved version + issued snapshot; source owns actual content/layout |
| SC-INT-009 | Authorized Signature & Seal | Restricted outbound → authorized document services | SC-040–042,X-001/002/004/008; OUT-013 | authorized_signatory_id; staff_id; designation_id; authorization_status; effective_from/to; asset_reference internal; document_type; position | Protected renderer only; no original file/private URL in normal response; reprint original snapshot |
| SC-INT-010 | Localization Settings | Outbound → applicable modules | SC-044–047,A-005; OUT-014 | default_ui_language; document_language; date_format; time_format; timezone | School defaults; permitted M05 user preference may override personal UI only; official doc policy source |
| SC-INT-011 | Configuration Readiness, Version & History | Restricted outbound → M03/M05/operational services | OUT-001/015,SUM-004/005,TBL-010,AO-008 | configuration_version; effective_at; configuration_category; readiness_status; change_reference; workflow_status; actor_reference; authorized_actions | Permission scoped; only actual submitted reviews count as pending; no new dashboard KPI |
| SC-INT-012 | User & Permission Context | Inbound M05 → M04 | Authorization | Current user; institution scope; effective permissions; approval policy | Server derived; no duplicate roles |
| SC-INT-013 | Academic Structure References | Inbound M12 → M04 | Class/shift scope | Class ID; shift ID; medium applicability; effective status | No duplicate academic master |
| SC-INT-014 | Staff & Designation References | Inbound M07/M08/M09 → M04 | Signatory eligibility | Staff ID; designation; employment status; effective appointment | No duplicate staff |
| SC-INT-015 | Operational Dependency Validation | Inbound source modules → M04 | Blocking actions | Operational dependency; blocking records; published conflicts | Clear/Warning/Blocked/Unavailable; unavailable never clear |

| ID | Event | Owner | Effect |
|---|---|---|---|
| SC-EVT-001 | InstitutionIdentityChanged | M04 | Website/CMS/dashboard/new docs |
| SC-EVT-002 | AcademicYearLifecycleChanged | M04 | Academic context refresh |
| SC-EVT-003 | AcademicMediumAvailabilityChanged | M04 | Enabled medium options |
| SC-EVT-004 | DefaultMediumChanged | M04 | New default medium |
| SC-EVT-005 | WorkingDaysChanged | M04 | Calendar/routine/HR context |
| SC-EVT-006 | HolidayConfigurationChanged | M04 | Calendar refresh/schedule conflict |
| SC-EVT-007 | PeriodDefaultsChanged | M04 | New routine defaults |
| SC-EVT-008 | GradingConfigurationChanged | M04 | New exam grading options |
| SC-EVT-009 | ExaminationDefaultsChanged | M04 | New exam defaults |
| SC-EVT-010 | DocumentTemplateChanged | M04 | New template resolution |
| SC-EVT-011 | SignatoryAuthorizationChanged | M04 | New issuance validation |
| SC-EVT-012 | SealReferenceChanged | M04 | New applicable docs |
| SC-EVT-013 | LocalizationSettingsChanged | M04 | Display/doc defaults |
| SC-EVT-014 | ConfigurationWorkflowChanged | M04 | Authorized approval/activity only; not effective settings |
| SC-EVT-015 | UserAuthorizationChanged | M05 | M04 permission refresh |
| SC-EVT-016 | StaffEligibilityChanged | Staff/HR source | Signatory eligibility recheck |
M04-07 common envelope, request/response, dependency validation, M03 event mapping and security remain binding. New defaults affect new work only; explicit references and old issued records protected. No automatic promotion, historical result recalculation, or published schedule rewriting. Unavailable dependency never clear.

## Database inventory
| ID | Table | Classification |
|---|---|---|
| SC-DB-001 | education_boards | Baseline/approved overlay |
| SC-DB-002 | schools | Baseline/approved overlay |
| SC-DB-003 | school_settings | Baseline/approved overlay |
| SC-DB-004 | academic_years | Baseline/approved overlay |
| SC-DB-005 | school_mediums | Baseline/approved overlay |
| SC-DB-006 | working_days | Baseline/approved overlay |
| SC-DB-007 | school_holidays | Baseline/approved overlay |
| SC-DB-008 | period_settings | Baseline/approved overlay |
| SC-DB-009 | grading_scales | Baseline/approved overlay |
| SC-DB-010 | grading_scale_versions | Baseline/approved overlay |
| SC-DB-011 | grading_scale_classes | Baseline/approved overlay |
| SC-DB-012 | grade_rules | Baseline/approved overlay |
| SC-DB-013 | document_templates | Baseline/approved overlay |
| SC-DB-014 | authorized_signatures | Baseline/approved overlay |
| SC-DB-015 | document_template_signatures | Baseline/approved overlay |
| SC-DB-016 | configuration_versions | Baseline/approved overlay |
|  SC-DB-017 | grading_default_assignments | M04  |
|  SC-DB-018 | document_template_families | M04  |
|  SC-DB-019 | configuration_change_requests | M04  |
|  SC-DB-020 | configuration_change_actions | M04  |
|  SC-DB-021 | event_outbox | Shared  |
|  SC-DB-022 | event_deliveries | Shared  |
16 baseline design tables (not deployed), 4 new M04 and 2 shared event tables. Reuse media/users/staff/classes/critical_events, not counted again. 7 new existing-table columns: school_settings.default_pass_percentage/default_gpa_precision; school_holidays.status; grading_scale_versions.grading_mode; document_templates.family_id; authorized_signatures.allowed_document_types; configuration_versions.change_request_id. maximum_gp and gpa_precision conditional nullable. 24 constraints SC-DC-001–024, 16 index candidates SC-IDX-001–016, 30 DB rules, 32 DB tests. Full schema, ERD, tenant-safe FK, staged migration and constraints in M04-08 R02. No actual database/migration.
Atomic transaction: authenticate/authorize, lock current configuration, compare base and payload, recheck dependencies, apply validated changes, effective version, workflow/audit, outbox/deliveries, commit, dispatch. Rollback no partial change. At-least-once delivery, idempotent consumer effect and retry/reconciliation; never repeat source apply.

## Protected design and UI
Original index.html and dashboard.html and assets/school-logo.svg retained. Owner reference images are visual intent, actual source CSS controls implementation. Public navy #082957 blue #06458C red #CB0929 gold #F8CF10; Georgia headings/nav, Arial/Helvetica body. Dashboard navy #073479 blue #0753A8 red #D70B26 gold #FFCF00 background #EDF2F9 white cards ink #132344 muted #61718A border #E1E6EF; Arial/Helvetica 14px/1.45 and original scoped font stack, 236px sidebar, 69px topbar, 14px cards, red active menu and red/gold waves. Green semantic success only, no emerald replacement. Bangla font addition separately approved. 15 wireframes, 70 sections, 10 dialogs, 84 input placements, 51 output coverage, responsive behavior and 25 UX rules from M04-09; DP-001–015 and DP-TC-001–010 binding project-wide.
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
Reuse M02/M03 shared components; no unnecessary new files. Desktop/tablet/mobile, accessibility, conditional fields, validation, draft/effective states, private preview, unsaved confirmation. No browser-rendered tests yet.

## Security and ownership
M05 trusted user/context, default deny, backend object/institution scope, separate view/edit/approve/apply/export/print, validated uploads, private signature/seal, immutable histories, concurrent version conflict, no secret/private asset payload or Git content, protected reports. Planned frontend/admin_dashboard/pages/configuration (15 templates), common layout and components, configuration CSS/JS; backend/apps/schools models/forms/views/urls/selectors/validators/permissions/services/migrations/tests. Exact approved file ownership in M04-02/09. Services profile, academic_year, medium, calendar, period, grading, documents, configuration. Shared event app ownership Phase 01. Phase 02 M04/M05, Phase 03 class/shift, Phase 04 staff, Phase 05–07 admission/website/routine, Phase 08–13 questions/exam/result/documents, Phase 14–16 dashboard/portals/promotion/end-to-end. No implementation or source change at this checkpoint.

## Consistency audit and accepted reconciliation
ID comparisons: 30 function IDs vs mapping; 15 pages and 70 sections; 84 R02 input IDs vs UI (47+12+13+12); 51 output IDs vs UI (15+12+10+8+6); 22 table IDs and 22 component IDs; 207 tests. ID-level checks not runtime validation. Earlier 67 section summary corrected to 70 actual stable IDs; 80 inputs superseded by 84; original red/blue/gold supersedes emerald; SC-031/032 school_settings instead of version candidate; grade-only conditional nullability; holiday status; workflow requests/actions; template family; durable outbox/delivery design; compact wireframe examples do not omit approved output columns. January 2027 illustrative calendar: Fridays/Saturdays closed (10 dates) plus Jan 18 holiday (1), hence 20 working/11 closed/1 holiday, not 22/9. Actual institution calendar calculated from source, no hardcoded sample. Preserve original files; accepted final controlling decisions above.

## Findings and carry-forward
44 recorded finding IDs, overlapping topics not 44 unresolved problems. Preserve exact original findings in normative sources:
### SC-DF (10)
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

### SC-IF (8)
| SC-IF-001 | School-level pass percentage/GPA precision columns absent | Separate school defaults from effective version values; storage M04-08 |
| SC-IF-002 | Maximum GP missing from original input inventory | SC-X-003 reuse maximum_gp |
| SC-IF-003 | Staff/designation not separate in baseline | SC-X-001/002 reuse existing references |
| SC-IF-004 | Holiday cancellation status absent | Evaluate version/history reuse or extension |
| SC-IF-005 | Draft/pending workflow storage unclear | Evaluate configuration_versions/shared audit; current snapshot is approved append-only |
| SC-IF-006 | Default shift vs context shift | SC-020 vs SC-FLT-007 separate meanings |
| SC-IF-007 | A4 not valid for all document types | Document-specific size registry/layout |
| SC-IF-008 | Grade-only scale vs maximum_gp NOT NULL | Resolve with M20/M21 and schema |

### SC-OF (8)
| SC-OF-001 | Configuration readiness status | Define configured/review-required per category |
| SC-OF-002 | Holiday cancellation | Schema/version strategy excludes canceled dates |
| SC-OF-003 | Calendar scope | Same calculation service year/month/date range |
| SC-OF-004 | Historical period configuration | Published routine snapshot unaffected by default changes |
| SC-OF-005 | Grading boundary precision | M20/M21 rounding and grade-only policy |
| SC-OF-006 | School-level exam defaults | Resolve SC-031/032 central storage |
| SC-OF-007 | Configuration approval history | Draft/pending/remarks/actor/applied persistence |
| SC-OF-008 | Document output requirements | M16,M18/M19,M22–M24 size/signatory/version contracts |

### SC-BF (8)
| SC-BF-001 | Academic year non-default status/archive protection | M04-08 |
| SC-BF-002 | Holiday cancellation storage | M04-08 |
| SC-BF-003 | Grade-only vs maximum_gp NOT NULL | M04-08, M21 |
| SC-BF-004 | School-level exam default storage | M04-08 |
| SC-BF-005 | Grading scope conflict, decimal precision, exam precedence | M04-08, M20/M21 |
| SC-BF-006 | Draft/pending/returned/approved storage | M04-08 |
| SC-BF-007 | Signatory validity/revocation/effective-date inputs | M04-08 and applicable input revision |
| SC-BF-008 | Direct apply, independent approval, event/audit contract | M04-07/08, M05 |

### SC-IG (10)
| SC-IG-001 | Academic year lifecycle/non-default mapping | M04-08 |
| SC-IG-002 | Holiday cancellation/calendar version history | M04-08 |
| SC-IG-003 | School-level pass/GPA defaults | M04-08 |
| SC-IG-004 | Grade-only, applicability and pinned versions | M04-08,M20/M21 |
| SC-IG-005 | Signatory dates/revocation/document scope | M04-08,M05,input revision |
| SC-IG-006 | Workflow draft/pending/returned/approved persistence | M04-08 |
| SC-IG-007 | Durable delivery/idempotency/retry storage | M04-08,Phase 01 |
| SC-IG-008 | M03 two event families compatibility | M03/M04 integration verification |
| SC-IG-009 | Safe bootstrap with missing modules | M04-08,Phase 02 |
| SC-IG-010 | Template identity/version/historical snapshot | M04-08,document modules |
| Dependency | Remaining responsibility |
|---|---|
| Central identity | M01–04 use shared source |
| Year lifecycle | M04 implementation/constraints |
| Medium registry | M04/M12 seed and applicability |
| Calendar versions | M04/M14/M15/M20 shared calculation and conflicts |
| Grading scope | M12/M20/M21 class default and applicability |
| GPA/marks precision | M20/M21 rounding |
| Exam profile | M20 approved pinned reference |
| Approval permissions | M05 exact codes, self-approval/independent review |
| Staff eligibility | M07–09 source references |
| Signatory validity | M04/M05/M07–09 integration |
| Documents | M16/M18/M19/M22–24 sizes and snapshots |
| Events | Phase 01 dispatcher, retry, locking |
| Bootstrap/concurrency | Phase 01/02 staged migration and coordinated validation |
| Bangla typography | Separate approval, visual rendering |
| Unified dictionary | Phase 00.06 complete schema/ERD |
No dependency marked implemented by documentation acceptance.

## Test register
| Group | ID range | Count |
|---|---|---:|
| SC-PT | SC-PT-001–012 | 12 |
| SC-PST | SC-PST-001–020 | 20 |
| SC-IT | SC-IT-001–025 | 25 |
| SC-OT | SC-OT-001–024 | 24 |
| SC-BT | SC-BT-001–040 | 40 |
| SC-ITG | SC-ITG-001–024 | 24 |
| SC-DBT | SC-DBT-001–032 | 32 |
| SC-UT | SC-UT-001–030 | 30 |
| Module-specific total | | 207 |
| Project-wide design | DP-TC-001–010 | 10 |
Runtime/browser tests executed: 0. All test texts in normative source files. Definition of Done for future implementation: 30 functions, 15 pages/10 dialogs, 84 inputs, 51 outputs, approved schema/constraints, integrations and event processing, tenant/permission controls, historical protection, original design, applicable passing tests, source review and verified commit, owner implementation acceptance. Documentation acceptance is not software acceptance.

## Status
M04 requirements 10/10 accepted; project requirements 4/27 (14.81%), 23 remaining. M05-01 Function List proposal authorized, not approved. No source code, database, asset or migration change.
