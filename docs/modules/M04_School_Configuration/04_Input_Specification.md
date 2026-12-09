# M04 — School Configuration: Input Specification
- Step M04-04 / Phase 00 — STEP 00.02; Revision 01
- APPROVED by owner 2026-12-09
- Approval: “M04-এর ৪৭টি Baseline Field, ১৩টি Filter ও Context Control, ৮টি Additional Input Control, ১২টি Automatic Fieldসহ মোট ৮০টি Field ID, ৩০টি Input Validation Rules, ২৫টি Input Acceptance Test, ৮টি Dependency Findings এবং Conditional Field ও Security Specification অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-04 Documentation Push করে যাচাই করো। এরপর M04-05 Output Specification-এর কাজ শুরু করো।”
- Sources: [M04-01](01_Function_List.md), [M04-02](02_Page_Inventory.md), [M04-03](03_Page_Structure.md), [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md).
- 80 unique logical IDs = 47 baseline + 13 filter/context + 8 additional + 12 automatic. Not 80 database columns. R required, O optional, C conditional, A automatic. Baseline O may be mandatory within enabled configuration. Types and column mappings reference proposed master schema, not actual deployed schema. No migrations.

## Baseline field inventory
| ID | Page | Name | Type | Req | Default | Existing mapping candidate | Validation |
|---|---|---|---|---|---|---|---|
| SC-001 | P02 | School Name — Bangla | VARCHAR(200) | R | None | schools.name_bn | Nonblank Unicode; max 200 |
| SC-002 | P02 | School Name — English | VARCHAR(200) | C | None | schools.name_en | Required when English publication/document requires it |
| SC-003 | P02 | EIIN | VARCHAR(20) | C | NULL | schools.eiin | Applicable institutions only; preserve leading zero; unique; exact official format pending |
| SC-004 | P02 | Education Board | UUID/FK | C | NULL | schools.board_id | Applicable verified education_boards reference |
| SC-005 | P02 | School Logo | Image/Media FK | O | Existing logo | schools.logo_id | Secure upload; preserve original and historical references |
| SC-006 | P02 | Established Year | SMALLINT | O | NULL | schools.established_year | Valid year, not future |
| SC-007 | P02 | Official Address | TEXT | R | None | schools.address | Nonblank; proposed UI max 1000 |
| SC-008 | P02 | Phone Number | VARCHAR(32) | O | NULL | schools.phone | Valid local/international format |
| SC-009 | P02 | Email Address | VARCHAR(254) | O | NULL | schools.email | Valid email syntax |
| SC-010 | P03 | Academic Year Name | VARCHAR(40) | R | None | academic_years.name | School-wise unique; session names allowed |
| SC-011 | P03 | Start Date | DATE | R | None | academic_years.start_date | Valid date |
| SC-012 | P03 | End Date | DATE | R | None | academic_years.end_date | End >= start; overlap policy M04-06 |
| SC-013 | P04 | Enabled Mediums | Multi-select | R | Bangla Version (proposed) | school_mediums.is_enabled | At least one; dependency check before disable |
| SC-014 | P04 | Default Medium | UUID/FK | C | Enabled medium | school_settings.default_medium_id | Enabled only; auto-select sole option |
| SC-015 | P05 | Weekly Working Days | Multi-select/Boolean rows | R | Sun–Thu (proposed) | working_days.academic_year_id,weekday,is_working | Seven rows per year; Mon=0 Sun=6; at least one regular working day |
| SC-016 | P06 | Holiday Name | VARCHAR(200) | C | None | school_holidays.title | Required when creating holiday |
| SC-017 | P06 | Holiday Start Date | DATE | C | None | school_holidays.start_date | Required for holiday; year scope |
| SC-018 | P06 | Holiday End Date | DATE | C | Start date | school_holidays.end_date | Required for holiday; end >= start |
| SC-019 | P06 | Holiday Type | VARCHAR(30)/Select | O | Institutional | school_holidays.holiday_type | Proposed Public/Institutional/Other; final allowlist later |
| SC-020 | P07 | Default Shift | UUID/FK | O | NULL | school_settings.default_shift_id | Existing authorized shift; separate from context SC-FLT-007 |
| SC-021 | P07 | Daily Period Count | SMALLINT | O | None | period_settings.period_count | Positive integer when period configuration created |
| SC-022 | P07 | Period Duration | SMALLINT minutes | O | None | period_settings.duration_minutes | Positive integer when configured |
| SC-023 | P07 | First Period Start Time | TIME | O | None | period_settings.start_time | Valid local time; required with count/duration |
| SC-024 | P07 | Break After Period | SMALLINT | C | NULL | period_settings.break_after | If break, 1 through period_count-1 |
| SC-025 | P07 | Break Duration | SMALLINT minutes | C | NULL | period_settings.break_duration | Positive if break; NULL otherwise |
| SC-026 | P09 | Grading Scale Name | VARCHAR(120) | R | None | grading_scales.name | School-wise unique |
| SC-027 | P09 | Applicable Classes | Multi-select FK | C | None | grading_scale_classes.class_id | Authorized M12 class scope required for application |
| SC-028 | P09 | Grade Name | VARCHAR(12) | R | None | grade_rules.grade | Nonblank; proposed unique per version |
| SC-029 | P09 | Minimum Percentage | NUMERIC(5,2) | R | None | grade_rules.min_percentage | 0–100, two decimals, distinct thresholds, 0 coverage |
| SC-030 | P09 | Grade Point | NUMERIC(5,2) | C | NULL | grade_rules.grade_point | Required for GP scale; 0 to maximum GP |
| SC-031 | P10 | Default Pass Percentage | NUMERIC(5,2) | O | NULL | grading_scale_versions.pass_percentage (version-specific only) | 0–100 or NULL; school default storage unresolved |
| SC-032 | P10 | GPA Decimal Precision | SMALLINT | O | 2 | grading_scale_versions.gpa_precision (version-specific only) | Proposed 0–2; align M21 rounding/storage; school default storage unresolved |
| SC-033 | P10 | Default Exam Rule Profile | UUID/FK | O | NULL | school_settings.default_exam_rule_id | Approved same-school M20 profile; unavailable source disables |
| SC-034 | P12 | Document Type | VARCHAR(30)/Select | R | None | document_templates.document_type | Approved registry |
| SC-035 | P12 | Template Name | VARCHAR(100) | R | None | document_templates.name | Nonblank max 100 |
| SC-036 | P12 | Paper Size | VARCHAR(12)/Select | R | A4 where applicable | document_templates.paper_size | Document-specific size; M16 card dimensions |
| SC-037 | P12 | Header Text | TEXT | O | NULL | document_templates.header | Safe text; proposed max 2000 |
| SC-038 | P12 | Footer Text | TEXT | O | NULL | document_templates.footer | Safe text; proposed max 2000 |
| SC-039 | P12 | Show School Logo | BOOLEAN | O | True | document_templates.show_logo | Boolean |
| SC-040 | P12/P13 | Authorized Signatory Reference | UUID/FK | C | NULL | document_template_signatures.signature_id / authorized_signatures.id | Authorized effective reference; create staff identity via X-001/002, not duplicate |
| SC-041 | P13 | Signature Image | Image/Media FK | O | Existing asset | authorized_signatures.file_id | Required for new effective signature; protected |
| SC-042 | P13 | Institution Seal | Image/Media FK | O | Existing asset | schools.seal_id | Protected; historical reference preserved |
| SC-043 | P12 | Set as Default | BOOLEAN | O | False | document_templates.is_default | One effective default per document type |
| SC-044 | P14 | Default UI Language | VARCHAR(10)/Select | R | bn | school_settings.default_language | bn/en; independent of academic medium |
| SC-045 | P14 | Document Language | VARCHAR(10)/Select | O | bn | school_settings.document_language | bn/en; blank uses schema default bn |
| SC-046 | P14 | Date Format | VARCHAR(20)/Select | R | DD-MM-YYYY | school_settings.date_format | DD-MM-YYYY, DD/MM/YYYY, YYYY-MM-DD |
| SC-047 | P14 | Time Format | VARCHAR(10)/Select | R | 12h | school_settings.time_format | 12h/24h |

## Filter/context controls
| ID | Name | Type | Default | Source | Validation |
|---|---|---|---|---|---|
| SC-FLT-001 | Search Keyword | Text | Empty | User input | Trim; max 100; authorized search columns |
| SC-FLT-002 | Academic Year | UUID | Active year | M04 | Authorized same-school year |
| SC-FLT-003 | Record Status | Select | All | Source workflow | Workflow allowlist |
| SC-FLT-004 | Calendar Month | Year-Month | Applicable month | Calendar | Within selected year |
| SC-FLT-005 | Holiday Type | Select | All | M04 | Approved types |
| SC-FLT-006 | Date Range | Date pair | Unrestricted | User input | From <= To; holiday interval overlap |
| SC-FLT-007 | Shift | Nullable UUID | Applicable default | M12 | Authorized valid reference; no shift nullable |
| SC-FLT-008 | Applicable Class | UUID | All | M12 | Authorized valid reference |
| SC-FLT-009 | Document Type | Select | All | Document registry | Allowlist |
| SC-FLT-010 | Default Template | Tri-state | All | M04 | All/default/non-default |
| SC-FLT-011 | Designation | UUID | All | HR master data | Authorized valid reference |
| SC-FLT-012 | Configuration Category | Select | All | Configuration registry | Allowlist |
| SC-FLT-013 | Changed / Submitted By | UUID | All authorized | M05 | Authorized institution user |
Use approved M04-03 applicability matrix and 18 filter rules. Request/query controls not persistent master settings. SC-FLT-006 date pair is one logical ID. Year context on P05–P07. Shift context maps to period_settings.shift_id; not the default shift setting. No fabricated references.

## Additional input controls
| ID | Page | Name | Type | Req | Default | Mapping | Validation |
|---|---|---|---|---|---|---|---|
| SC-X-001 | P13 | Staff Reference | UUID/FK | C | NULL | authorized_signatures.staff_id | Eligible active same-school staff |
| SC-X-002 | P13 | Signatory Designation | UUID/FK | A/C | Derived | authorized_signatures.designation_id | Verified effective designation; no unauthorized selection |
| SC-X-003 | P09 | Maximum Grade Point | NUMERIC(5,2) | C | 5.00 example | grading_scale_versions.maximum_gp | Positive for GP scale; grade-only NOT NULL conflict pending |
| SC-X-004 | P12 | Signature Position | VARCHAR(40)/Select | C | None | document_template_signatures.position | Approved positions, unique per template |
| SC-X-005 | P09 | Sample Grade Percentage | Decimal | O | 75 sample | Temporary only | 0–100 |
| SC-X-006 | P15 | Review Remarks | TEXT | C | None | Workflow storage pending | Proposed required for return; max 1000 |
| SC-X-007 | P07 | Include Break | BOOLEAN | O | Derived from current config | Derived UI only | False clears effective break values |
| SC-X-008 | P12 | Template Seal Reference | UUID/FK | O | NULL | document_templates.seal_file_id | Authorized private seal or NULL |

## Automatic fields
| ID | Name | Type | Source |
|---|---|---|---|
| SC-A-001 | Institution ID | UUID | Authenticated school context |
| SC-A-002 | Selected Academic Year ID | UUID | Validated context, not duplicate SC-FLT-002 storage |
| SC-A-003 | Academic Year Status | Choice | Year lifecycle |
| SC-A-004 | Default Active Year Reference | UUID | Effective active year |
| SC-A-005 | System Timezone | VARCHAR(64) | Asia/Dhaka |
| SC-A-006 | Record Created At | TIMESTAMPTZ | System |
| SC-A-007 | Record Updated At | TIMESTAMPTZ | System |
| SC-A-008 | Responsible User | UUID | Authenticated actor |
| SC-A-009 | Configuration / Record Version | Integer | Version service |
| SC-A-010 | Total Working Days | Integer | Calendar calculation |
| SC-A-011 | Total Holiday Dates | Integer | Distinct holiday dates |
| SC-A-012 | Grade Upper Boundary | Decimal/range | Next threshold |
Derived outputs (not new manual inputs): validation result, holiday duration, period end time, weekly counts, change comparison. Grade upper bound determined by next threshold; display two-decimal examples do not settle raw percentage rounding. No manual entry of automatic IDs, totals or version.

## Conditional behavior
- EIIN/board only applicable institutions; English name required for applicable English publications; optional logo replacement keeps original unless authorized.
- Sole enabled medium may auto-select; multiple require default selection; dependency check and confirmation before disable.
- No selected year -> P05–P07 save disabled; no shift -> SC-020/FLT-007 inapplicable; unavailable source -> disabled with reason.
- Break false -> SC-024/025 NULL; true -> both required. Period configuration optional as a whole, but count/duration/start all required when configured. Demo limits not institutional policy. Same-day schedule preview flags end >= 24:00; final rule M04-06.
- GP scale -> SC-030/X-003 required; grade-only support unresolved; class scope unavailable if M12 missing. Used grading version read-only; revise new version. Exam profile disabled until M20 approved source exists.
- ID card uses M16 dimensions; other document-specific layouts owned by sources; no content inputs from other modules. Signature required -> SC-040/X-004; P13 X-001/002 verified staff/designation; unavailable staff disallows selection. New effective signature requires image. Inactive signatory cannot be selected for new template. Used template read-only; new revision. Preview-only signature/seal placeholder toggles not separate persisted fields; actual seal reference X-008. Return-for-revision remarks proposed required. Edit denied -> read-only/hidden.
- SC-031/032 school defaults distinct from version values; exact storage pending. Old results and issued snapshots unchanged. Academic year status starts draft; activate/archive via authorized actions, no promotion.
- Calendar unique date arithmetic: inclusive holiday duration; working-day loss counts only otherwise working days; overlapping holidays/weekend counted once. Seven weekday rows using existing Mon=0..Sun=6 mapping.
- School profile identity central; M02 editorial content separate. Localization independent of academic medium; timezone read-only Asia/Dhaka.

## Upload and security
| Field | Formats | Max size | Storage | Preview |
|---|---|---|---|---|
| SC-005 logo | PNG/JPEG/WebP | 5 MB | Approved public media | Authorized preview |
| SC-041 signature | PNG/JPEG | 2 MB | Private | Restricted |
| SC-042 seal | PNG/JPEG | 2 MB | Private | Restricted |
Approved proposed limits; verify real MIME/content, dimensions, safety and size; use generated storage key; preserve historical references; existing assets/school-logo.svg supported unchanged, no new unsanitized SVG upload. Shared media service; no original private asset URLs exposed publicly. No credentials in Git.
Field permission categories: profile edit; year create/edit vs activate/archive; medium manage; calendar manage; period configure; grading manage; exam configuration edit; template manage; restricted asset manage; settings edit; configuration review; approve/apply distinct. Final permission codes M05. Backend revalidates institution, references, permission, conditions and client data; never trust disabled/automatic input values.
Use approved 15 templates, shared forms, frontend/admin_dashboard separation from backend/apps/schools; JS for preview/conditional behavior, backend owns validation/transaction. Same six palette tokens, labels, required indicators, inline errors, read-only/disabled states. No source changes.

## Input validation rules
| ID | Rule |
|---|---|
| SC-IV-001 | Required fields nonblank. |
| SC-IV-002 | Trim leading/trailing whitespace. |
| SC-IV-003 | Support Bangla/English Unicode. |
| SC-IV-004 | Enforce approved length. |
| SC-IV-005 | FK valid same-school reference (shared master registries validated separately). |
| SC-IV-006 | EIIN/board required only where applicable. |
| SC-IV-007 | Prevent duplicate EIIN. |
| SC-IV-008 | Established year valid and not future. |
| SC-IV-009 | Validate phone/email format. |
| SC-IV-010 | Year name unique per school. |
| SC-IV-011 | Year end not before start. |
| SC-IV-012 | No arbitrary year status input. |
| SC-IV-013 | At least one enabled medium. |
| SC-IV-014 | Default medium enabled. |
| SC-IV-015 | Working days require year context. |
| SC-IV-016 | At least one normal weekly working day. |
| SC-IV-017 | Holiday end not before start. |
| SC-IV-018 | Holiday dates compatible with selected academic year. |
| SC-IV-019 | Positive period count/duration. |
| SC-IV-020 | Break requires position/duration. |
| SC-IV-021 | No effective old break values if disabled. |
| SC-IV-022 | Grade threshold 0–100. |
| SC-IV-023 | Distinct thresholds and 0% coverage. |
| SC-IV-024 | GP <= approved maximum. |
| SC-IV-025 | Validate document type/size. |
| SC-IV-026 | Effective default template uniqueness. |
| SC-IV-027 | Verify upload type/size/content. |
| SC-IV-028 | Signature/seal private. |
| SC-IV-029 | Protect automatic fields from tampering. |
| SC-IV-030 | Repeat client validation on backend. |
Clarification: shared global reference data (e.g. education_boards) must be verified against applicable registry; school-owned FK remains same-school. No change in scope.

## Input acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-IT-001 | Blank Bangla name | Reject save |
| SC-IT-002 | EIIN inapplicable | Valid profile save possible |
| SC-IT-003 | Duplicate EIIN | Reject |
| SC-IT-004 | Invalid email | Validation error |
| SC-IT-005 | Invalid established year | Reject |
| SC-IT-006 | Duplicate academic year | Reject |
| SC-IT-007 | Invalid year date range | Reject |
| SC-IT-008 | Status tampering | Prevent unauthorized change |
| SC-IT-009 | Disable last enabled medium | Prevent |
| SC-IT-010 | Disabled default medium | Reject |
| SC-IT-011 | Working days without year | Reject |
| SC-IT-012 | Duplicate holiday dates | Count once |
| SC-IT-013 | Invalid holiday end | Reject |
| SC-IT-014 | No shift | Nullable context accepted |
| SC-IT-015 | Zero period duration | Reject |
| SC-IT-016 | Invalid break position | Reject |
| SC-IT-017 | Break disabled | Break values not effective |
| SC-IT-018 | Duplicate grade threshold | Reject |
| SC-IT-019 | Missing 0% threshold | Validation error |
| SC-IT-020 | GP above max | Reject |
| SC-IT-021 | Unauthorized exam profile | Reject reference |
| SC-IT-022 | Wrong document size | Validation error |
| SC-IT-023 | Invalid image | Reject upload |
| SC-IT-024 | Unauthorized signature access | Access denied |
| SC-IT-025 | Automatic school ID tampering | Backend prevents |

## Dependency findings
| ID | Finding | Proposed resolution |
|---|---|---|
| SC-IF-001 | School-level pass percentage/GPA precision columns absent | Separate school defaults from effective version values; storage M04-08 |
| SC-IF-002 | Maximum GP missing from original input inventory | SC-X-003 reuse maximum_gp |
| SC-IF-003 | Staff/designation not separate in baseline | SC-X-001/002 reuse existing references |
| SC-IF-004 | Holiday cancellation status absent | Evaluate version/history reuse or extension |
| SC-IF-005 | Draft/pending workflow storage unclear | Evaluate configuration_versions/shared audit; current snapshot is approved append-only |
| SC-IF-006 | Default shift vs context shift | SC-020 vs SC-FLT-007 separate meanings |
| SC-IF-007 | A4 not valid for all document types | Document-specific size registry/layout |
| SC-IF-008 | Grade-only scale vs maximum_gp NOT NULL | Resolve with M20/M21 and schema |
No actual runtime tests. All eight findings remain for relevant later steps; no new table/column authorized by mapping candidates. M04-05 output proposal authorized but not yet approved.
