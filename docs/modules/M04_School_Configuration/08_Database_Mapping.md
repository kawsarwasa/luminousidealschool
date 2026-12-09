# M04 — School Configuration: Database Mapping
- Step M04-08 / Phase 00 — STEP 00.02; Revision 02; APPROVED by owner 2026-12-09.
- Approval: “M04-08 Database Mapping Revision 02 এবং Original Design Protection অনুমোদন করছি। আমার দেওয়া দুটি Reference Image এবং বিদ্যমান index.html ও dashboard.html-এর মূল Color, Font, Logo, Branding ও Layout বজায় রাখবে। অনুমোদিত SRS অনুযায়ী Functional Features তৈরি করবে। Architecture Specification ও Master Prompt আপডেট করে M04-08 Documentation, Progress Tracker এবং Change Log GitHub-এ Push করে যাচাই করো। কোনো Source Code পরিবর্তন করবে না। এরপর M04-09 UI/UX Wireframe-এর কাজ শুরু করো।”
- Sources: [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [Input](04_Input_Specification.md), [Output](05_Output_Specification.md), [Business Rules](06_Business_Rules.md), [Integration](07_Module_Integration.md).
- Approved design: 16 baseline tables + 4 M04 + 2 shared = 22; 7 new columns in existing tables; 2 conditional nullable modifications; 80 prior IDs + 4 additional = 84; 51 output coverage; 24 constraints; 16 index candidates; 30 DB rules; 32 tests; 15 DP rules and 10 DP tests. Design only; zero tables/migrations created. No theme storage.

## Common standard
UUID PK, school_id FK schools.id on school-owned tables, created_at/updated_at TIMESTAMPTZ, created_by/updated_by nullable user FK where applicable; global schools/education_boards no school_id. Append-only rows immutable. Tenant-safe composite references (school_id,id), historical RESTRICT/PROTECT; controlled draft deletion only where unreferenced and separately authorized. Common columns not repeated.

## Sixteen baseline tables with approved overlay
### SC-DB-001 — education_boards

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `code` | VARCHAR(20) | NOT NULL | — |
| `name_bn` | VARCHAR(160) | NOT NULL | — |
| `name_en` | VARCHAR(160) | NULL | — |

**Constraints:** U(code); reference data; verify list before seed

**Approved mapping overlay (supersedes baseline where stated):** Reuse baseline; tenant and integrity rules below apply.

### SC-DB-002 — schools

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

**Approved mapping overlay (supersedes baseline where stated):** Reuse baseline; tenant and integrity rules below apply.

### SC-DB-003 — school_settings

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

**Approved mapping overlay (supersedes baseline where stated):** Add default_pass_percentage NUMERIC(5,2) NULL and default_gpa_precision SMALLINT default 2. SC-031/032 school defaults distinct from version-specific values.

### SC-DB-004 — academic_years

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(40) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(school_id,name); partial U(school_id) WHERE status=active; end>=start; referenced years protected

**Approved mapping overlay (supersedes baseline where stated):** Status draft/active/inactive/archived; Upcoming is derived. Active status sole default source; previous active becomes inactive atomically, no automatic archive.

### SC-DB-005 — school_mediums

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(80) | NOT NULL | — |
| `code` | VARCHAR(20) | NOT NULL | — |
| `is_enabled` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(school_id,code)

**Approved mapping overlay (supersedes baseline where stated):** Proposed codes BN_VERSION, EN_VERSION, EN_MEDIUM; reuse existing approved seed codes if present. Default only in school_settings.

### SC-DB-006 — working_days

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `weekday` | SMALLINT | NOT NULL | — |
| `is_working` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(academic_year_id,weekday); weekday 0..6 (Mon=0)

**Approved mapping overlay (supersedes baseline where stated):** Seven rows per configured year, Mon=0 through Sun=6, >=1 working day; counts derived.

### SC-DB-007 — school_holidays

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `academic_year_id` | UUID | NOT NULL | academic_years.id |
| `title` | VARCHAR(200) | NOT NULL | — |
| `start_date` | DATE | NOT NULL | — |
| `end_date` | DATE | NOT NULL | — |
| `holiday_type` | VARCHAR(30) | NOT NULL; default institutional | — |

**Constraints:** end>=start; count distinct days; overlap warning

**Approved mapping overlay (supersedes baseline where stated):** Add status VARCHAR(20) active/cancelled. Cancellation retained in workflow/audit, excluded from effective calendar. Date range within year; overlapping dates count once.

### SC-DB-008 — period_settings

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

**Approved mapping overlay (supersedes baseline where stated):** Unique context includes NULL shift; positive count/duration; both break fields NULL or valid pair; end before midnight. Generated period rows are derived.

### SC-DB-009 — grading_scales

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `name` | VARCHAR(120) | NOT NULL | — |

**Constraints:** U(school_id,name)

**Approved mapping overlay (supersedes baseline where stated):** Reuse baseline; tenant and integrity rules below apply.

### SC-DB-010 — grading_scale_versions

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `scale_id` | UUID | NOT NULL | grading_scales.id |
| `version` | INTEGER | NOT NULL | — |
| `pass_percentage` | NUMERIC(5,2) | NULL | — |
| `gpa_precision` | SMALLINT | NOT NULL; default 2 | — |
| `maximum_gp` | NUMERIC(5,2) | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(scale_id,version); percentages 0..100; immutable approved version

**Approved mapping overlay (supersedes baseline where stated):** Add grading_mode VARCHAR(20) grade_point/grade_only; maximum_gp and gpa_precision conditional nullable, grade-only NULL, approved immutable.

### SC-DB-011 — grading_scale_classes

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `scale_version_id` | UUID | NOT NULL | grading_scale_versions.id |
| `class_id` | UUID | NOT NULL | classes.id |

**Constraints:** U(scale_version_id,class_id)

**Approved mapping overlay (supersedes baseline where stated):** Applicability only; effective class default resolved by grading_default_assignments.

### SC-DB-012 — grade_rules

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `scale_version_id` | UUID | NOT NULL | grading_scale_versions.id |
| `min_percentage` | NUMERIC(5,2) | NOT NULL | — |
| `grade` | VARCHAR(12) | NOT NULL | — |
| `grade_point` | NUMERIC(5,2) | NULL | — |

**Constraints:** U(scale_version_id,min_percentage); 0..100; min 0 row; GP range checked against scale

**Approved mapping overlay (supersedes baseline where stated):** Unique grade label per version as well as threshold; min 0 coverage, lower inclusive/next upper exclusive, top includes 100. Grade-only GP NULL.

### SC-DB-013 — document_templates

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

**Approved mapping overlay (supersedes baseline where stated):** Add family_id UUID FK document_template_families.id; unique family/version and type consistency. Preserve existing name/type/version constraint pending exact migration reconciliation. Layout JSON validated, never executable. Effective default pointer may change, issued version content immutable.

### SC-DB-014 — authorized_signatures

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `staff_id` | UUID | NOT NULL | staff.id |
| `designation_id` | UUID | NOT NULL | designations.id |
| `file_id` | UUID | NOT NULL | media_files.id |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `effective_from` | DATE | NULL | — |
| `effective_to` | DATE | NULL | — |

**Constraints:** private; authorized signatory verification; date range

**Approved mapping overlay (supersedes baseline where stated):** Add allowed_document_types JSONB validated code allowlist. Status draft/active/revoked; expiry and not-yet-effective derived. SC-X-009/010 dates; proposed default from apply date, optional end >= start; staff/designation eligibility, private media.

### SC-DB-015 — document_template_signatures

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `template_id` | UUID | NOT NULL | document_templates.id |
| `signature_id` | UUID | NOT NULL | authorized_signatures.id |
| `position` | VARCHAR(40) | NOT NULL | — |

**Constraints:** U(template_id,position)

**Approved mapping overlay (supersedes baseline where stated):** Unique template/position; revoked signature blocks new issuance, historical reference retained.

### SC-DB-016 — configuration_versions

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `version` | INTEGER | NOT NULL | — |
| `settings_snapshot` | JSONB | NOT NULL | — |
| `approved_by` | UUID | NOT NULL | users.id |
| `effective_at` | TIMESTAMPTZ | NOT NULL | — |

**Constraints:** U(school_id,version); append-only

**Approved mapping overlay (supersedes baseline where stated):** Add change_request_id UUID FK configuration_change_requests.id, unique per successful request. Effective snapshots only, append-only; retain approved_by and effective_at.

## Six new table designs
| ID | Table | Owner | Columns beyond common fields | Constraints/behavior |
|---|---|---|---|---|
| SC-DB-017 | grading_default_assignments | M04 | class_id UUID FK classes.id NOT NULL; scale_version_id UUID FK grading_scale_versions.id NOT NULL | Unique school/class; version approved and applicable to class. Class-based scope; medium/group-specific assignment pending separate approval. |
| SC-DB-018 | document_template_families | M04 | document_type VARCHAR(30) NOT NULL | Stable family UUID and type; version name resides in document_templates. One-to-many versions; type consistent. |
| SC-DB-019 | configuration_change_requests | M04 | category VARCHAR(40) required; target_entity_type VARCHAR(80) required; target_entity_id UUID nullable for create; base_version_id UUID FK configuration_versions.id nullable initial setup; proposed_changes JSONB required; payload_hash VARCHAR(64) required; revision_number INTEGER default 1; status VARCHAR(20) default draft; submitted_by UUID FK users.id nullable; submitted_at TIMESTAMPTZ nullable; approved_by UUID FK users.id nullable; approved_at TIMESTAMPTZ nullable; applied_at TIMESTAMPTZ nullable | Draft/pending_review/returned/approved/applied; allowlisted typed changes only, no arbitrary update commands; approved revision/hash bound; stale base blocks apply. |
| SC-DB-020 | configuration_change_actions | M04 | change_request_id UUID FK required; revision_number INTEGER required; action VARCHAR(30) required; from_status/to_status VARCHAR(20) nullable; actor_id UUID FK users.id required for human action; remarks TEXT conditional; action_at TIMESTAMPTZ required; payload_hash VARCHAR(64) required; revision_snapshot JSONB where applicable; outcome VARCHAR(20) required | Append-only workflow history, old revisions protected, return remarks required. critical_events separate system audit. |
| SC-DB-021 | event_outbox | Shared | event_type VARCHAR(100); schema_version INTEGER; source_module VARCHAR(12); entity_type VARCHAR(80); entity_id UUID; configuration_version INTEGER nullable; academic_scope JSONB nullable; changed_fields JSONB; actor_id UUID FK users.id nullable; occurred_at TIMESTAMPTZ; correlation_id UUID; change_reference UUID nullable; others required | id = event_id, school_id = institution_id; all 14 envelope fields; immutable payload; persist in same transaction; no secrets. |
| SC-DB-022 | event_deliveries | Shared | event_id UUID FK event_outbox.id required; consumer_code VARCHAR(100) required; status VARCHAR(20) required; attempt_count INTEGER default 0; next_retry_at TIMESTAMPTZ nullable; lease_token UUID nullable; lease_until TIMESTAMPTZ nullable; processed_at TIMESTAMPTZ nullable; last_error_code VARCHAR(100) nullable | Unique event/consumer; pending/processing/retry/processed/failed; lease guard, retry/reconcile, transactional idempotent effects. At-least-once delivery not exactly-once guarantee. |

## ERD and relationship contract
```mermaid
erDiagram
 education_boards ||--o{ schools : board
 schools ||--|| school_settings : settings
 schools ||--o{ academic_years : owns
 schools ||--o{ school_mediums : owns
 academic_years ||--o{ working_days : weekdays
 academic_years ||--o{ school_holidays : holidays
 academic_years ||--o{ period_settings : timing
 grading_scales ||--o{ grading_scale_versions : versions
 grading_scale_versions ||--o{ grade_rules : rules
 grading_scale_versions ||--o{ grading_scale_classes : applies
 classes ||--o{ grading_scale_classes : classes
 classes ||--o| grading_default_assignments : default
 grading_scale_versions ||--o{ grading_default_assignments : selected
 document_template_families ||--o{ document_templates : versions
 document_templates ||--o{ document_template_signatures : positions
 authorized_signatures ||--o{ document_template_signatures : signs
 configuration_versions o|--o{ configuration_change_requests : base
 configuration_change_requests ||--o{ configuration_change_actions : history
 configuration_change_requests o|--o| configuration_versions : applied
 event_outbox ||--o{ event_deliveries : dispatch
```
All tenant-owned rows reference schools. Further FK: school_settings.default_medium_id → school_mediums; default_shift_id and period_settings.shift_id → shifts; default_exam_rule_id → exam_rule_profiles (master FK retained; exact pinned version resolution in M20); staff/designations → authorized_signatures; media_files → school logo/seal, signature and template seal; users → actors/reviewers. exam_subjects retains pinned grading_scale_version_id and rule_profile_version_id. Shared media/users/staff/classes/audit not counted among 22. Bootstrap staged nullable references and migrations; unavailable dependencies never falsely clear.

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

## Output coverage
| ID | Authoritative source |
|---|---|
| SC-OUT-001 | schools + effective settings + configuration_versions |
| SC-OUT-002 | schools,education_boards,media_files |
| SC-OUT-003 | academic_years |
| SC-OUT-004 | school_mediums,school_settings |
| SC-OUT-005 | working_days |
| SC-OUT-006 | academic_years,working_days,school_holidays |
| SC-OUT-007 | period_settings |
| SC-OUT-008 | grading_scales,grading_scale_versions,grading_scale_classes,grading_default_assignments |
| SC-OUT-009 | grade_rules,selected version/draft |
| SC-OUT-010 | school_settings,exam_rule_profiles |
| SC-OUT-011 | document_templates,document_template_families |
| SC-OUT-012 | template/identity/authorized assets |
| SC-OUT-013 | authorized_signatures,staff,designations,media_files |
| SC-OUT-014 | school_settings |
| SC-OUT-015 | configuration_change_requests,configuration_change_actions,configuration_versions |
All remaining 36 outputs (12 SUM,10 TBL,8 AO,6 RPT) inherit respective page sources by approved M04-05 trace matrix and M04-07 contracts; shared calculations/preview/report service, no new counters/report tables. Calendar distinct dates; period derived; grade boundaries derived. Historical report/issued documents use stored version/snapshot/artifact.

## Constraint requirements
| ID | Requirement |
|---|---|
| SC-DC-001 | Education board code globally unique |
| SC-DC-002 | Non-null EIIN globally unique |
| SC-DC-003 | One school_settings row per school |
| SC-DC-004 | School-wise year name unique |
| SC-DC-005 | At most one active year per school (partial unique) |
| SC-DC-006 | Year end >= start |
| SC-DC-007 | School-wise medium code unique |
| SC-DC-008 | Default medium enabled and same-school |
| SC-DC-009 | Weekday unique per year |
| SC-DC-010 | Weekday 0–6 |
| SC-DC-011 | Holiday valid range within year |
| SC-DC-012 | Year/shift unique including NULL shift |
| SC-DC-013 | Positive period count/duration |
| SC-DC-014 | Valid break pair or both NULL |
| SC-DC-015 | Schedule ends within same local day |
| SC-DC-016 | School-wise scale name unique |
| SC-DC-017 | Scale/version unique |
| SC-DC-018 | Version threshold and label unique |
| SC-DC-019 | Mode-specific GP/max GP/precision validity |
| SC-DC-020 | Unique version/class applicability and one default per class |
| SC-DC-021 | Family/version unique; type consistent |
| SC-DC-022 | One effective default per document type; template position unique |
| SC-DC-023 | School/version unique; change request applied once |
| SC-DC-024 | Event/consumer unique and tenant-safe references |
Cross-table/row constraints need transactional validation and DB enforcement where possible; exact PostgreSQL/Django syntax later. Signatory date and type checks, grade 0 coverage, minimum enabled medium, complete seven weekdays verified transactionally.

## Candidate indexes
| ID | Candidate |
|---|---|
| SC-IDX-001 | academic_years: school_id,status |
| SC-IDX-002 | school_mediums: school_id,is_enabled |
| SC-IDX-003 | school_holidays: school_id,academic_year_id,status,start_date |
| SC-IDX-004 | school_holidays: school_id,academic_year_id,end_date |
| SC-IDX-005 | grading_scale_versions: school_id,status |
| SC-IDX-006 | grading_scale_classes: school_id,class_id |
| SC-IDX-007 | grading_default_assignments: scale_version_id |
| SC-IDX-008 | document_templates: school_id,document_type,status |
| SC-IDX-009 | document_templates: family_id,version |
| SC-IDX-010 | authorized_signatures: school_id,staff_id,status |
| SC-IDX-011 | authorized_signatures: school_id,effective_to |
| SC-IDX-012 | configuration_change_requests: school_id,status,category |
| SC-IDX-013 | configuration_change_requests: school_id,submitted_at |
| SC-IDX-014 | configuration_change_actions: change_request_id,action_at |
| SC-IDX-015 | event_outbox: school_id,occurred_at |
| SC-IDX-016 | event_deliveries: status,next_retry_at |
Deduplicate unique/FK indexes; confirm query plans at implementation.

## Transaction and history
Authenticate/authorize → lock school configuration and compare base version/hash → recheck dependencies → apply only validated effective targets → create immutable effective version → append workflow and critical audit → write outbox and deliveries → atomic commit → dispatch. Serialize version allocation per school; no unsafe concurrent MAX+1; coordinated locks with consumer operations such as enrollment vs medium disable. Duplicate request returns prior result/no second effect; stale base requires review; approval tied to revision/hash. Retry delivery safely with leases, idempotency and reconciliation; source never reapplied. Failed transaction no version/outbox commit. Existing shared event mechanism reviewed in Phase 01; no separate broker mandated. School config snapshot holds necessary values and immutable references, not copied student/staff masters. Original issued document reprint from artifact or snapshot (identity, assets, template, content), not latest settings. Published routines/results pinned; M22 marksheet and M23 admit card snapshot tables reused; M16 ID card schema separately reviewed, no RFID. Grade-only NULL not zero. Private media original hash/key/type/size/access in media_files, no binary in config DB, no private assets/secrets in Git.
 
## Database rules
| ID | Rule |
|---|---|
| SC-DBR-001 | UUID primary keys on school-owned records |
| SC-DBR-002 | Institution scope required |
| SC-DBR-003 | Separate global registry and tenant tables |
| SC-DBR-004 | Prevent cross-school FK at DB/service layer |
| SC-DBR-005 | No duplicate master data |
| SC-DBR-006 | EIIN and phone text |
| SC-DBR-007 | Missing distinct from zero |
| SC-DBR-008 | academic_years sole active-year source |
| SC-DBR-009 | school_settings sole default-medium source |
| SC-DBR-010 | No referenced year hard delete |
| SC-DBR-011 | Prevent last enabled medium disable |
| SC-DBR-012 | Seven weekdays stored transactionally |
| SC-DBR-013 | Canceled holidays excluded |
| SC-DBR-014 | Derived holiday/working day counts |
| SC-DBR-015 | Unique nullable shift context |
| SC-DBR-016 | No break means both NULL |
| SC-DBR-017 | Approved grading versions and rules immutable |
| SC-DBR-018 | Grade-only missing GP/GPA NULL |
| SC-DBR-019 | Default grading change never alters historic exam FK |
| SC-DBR-020 | Template family identity/type stable |
| SC-DBR-021 | No overwrite of used template version content |
| SC-DBR-022 | Private signature/seal originals never public |
| SC-DBR-023 | Replacement creates new asset reference |
| SC-DBR-024 | Draft and effective config separate |
| SC-DBR-025 | Approval bound to revision and payload hash |
| SC-DBR-026 | Workflow actions and versions append-only |
| SC-DBR-027 | Change request applies once |
| SC-DBR-028 | Effective change/version/audit/outbox same transaction |
| SC-DBR-029 | Prevent duplicate consumer effects |
| SC-DBR-030 | No unapproved migration/deletion/schema changes |

## Schema delta
7 existing-table columns: school_settings.default_pass_percentage/default_gpa_precision; school_holidays.status; grading_scale_versions.grading_mode; document_templates.family_id; authorized_signatures.allowed_document_types; configuration_versions.change_request_id. Conditional nullability for maximum_gp and gpa_precision. Exact constraint/default migrations in implementation; no live change.

## Dependency resolution and carry-forward
SC-IG-001 inactive lifecycle; 002 holiday status and snapshot; 003 school default columns; 004 grading mode/default assignment; 005 validity inputs/authorization types; 006 requests/actions; 007 outbox/deliveries; 008 M03 existing event mapping; 009 staged FK/trusted bootstrap; 010 template family/source snapshots. Prior findings retained. M05 permissions/independent review; M12 classes/shifts and grading scope; M07–09 staff eligibility; M14/15 published schedule; M20/21 rounding/exam precedence/pinned profile; M16/18/19/22–24 document layouts/snapshots; Phase 01 shared dispatcher/retry/locking; Phase 00.06 unified dictionary/ERD. 
Migration ownership schools app and shared event infrastructure (proposed backend/common/events/, final app ownership Phase 01); migration sequence school/global refs → user/media base → school settings/year/medium → calendar/period → grading → template families/versions → workflow/version → events → later source FK dependencies → constraints/seed/tests. No application files created.

## Database acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-DBT-001 | Duplicate board code | Reject |
| SC-DBT-002 | Duplicate EIIN | Reject |
| SC-DBT-003 | Second school settings | Reject |
| SC-DBT-004 | Cross-school FK | Reject |
| SC-DBT-005 | Two active years | Constraint failure |
| SC-DBT-006 | Concurrent activation | At most one active |
| SC-DBT-007 | Referenced year delete | Protected |
| SC-DBT-008 | Disabled medium as default | Reject |
| SC-DBT-009 | Disable last enabled medium | Block |
| SC-DBT-010 | Duplicate weekday | Reject |
| SC-DBT-011 | Incomplete weekly setup apply | Rollback |
| SC-DBT-012 | Canceled holiday | Excluded |
| SC-DBT-013 | Overlapping holidays | Unique date count |
| SC-DBT-014 | Duplicate NULL shift context | Reject |
| SC-DBT-015 | Break disabled but stale values | NULL/validation |
| SC-DBT-016 | Midnight crossing | Reject |
| SC-DBT-017 | Duplicate grade threshold | Reject |
| SC-DBT-018 | Duplicate grade label | Reject |
| SC-DBT-019 | Grade-only | GP/precision NULL as applicable |
| SC-DBT-020 | GP exceeds max | Reject |
| SC-DBT-021 | Two defaults for class | Reject |
| SC-DBT-022 | Modify approved grade rules | Reject |
| SC-DBT-023 | Duplicate family/version | Reject |
| SC-DBT-024 | Two effective document defaults | Reject |
| SC-DBT-025 | Expired/revoked signatory | Block issuance |
| SC-DBT-026 | Unauthorized document type | Block signature use |
| SC-DBT-027 | Draft save | Effective tables unchanged |
| SC-DBT-028 | Stale base version | Conflict |
| SC-DBT-029 | Approved payload change | Reapproval |
| SC-DBT-030 | Duplicate apply | One effect |
| SC-DBT-031 | Rollback | No version/outbox commit |
| SC-DBT-032 | Duplicate delivery/consumer failure | Idempotent retry |
Cumulative M04 planned tests 177 (145+32); none executed.

## Original design protection — owner approved 2026-12-09
The two owner-supplied reference images (home page and admin dashboard, attached in the review conversation) establish visual intent; the actual existing HTML/CSS and SVG logo are the implementation baseline. [index.html](https://github.com/kawsarwasa/luminousidealschool/blob/8b12ff7c92e67ad485c1449151fe52e7c7bb3fc1/index.html) blob 946ced8499c42c3c1997f8425d6eda00c6935c79; [dashboard.html](https://github.com/kawsarwasa/luminousidealschool/blob/8b12ff7c92e67ad485c1449151fe52e7c7bb3fc1/dashboard.html) blob 19da80880d74047c9958117703acfd209f2c9422. Images are referenced, not newly uploaded in this documentation commit. Preserve assets/school-logo.svg and existing asset paths. Original source takes precedence over earlier emerald replacement palette and semantic red-only instructions in M01–M04 historical specifications; other approved requirements unchanged. Red is an original brand/active-menu accent as well as appropriate error color; green for semantic success, not a replacement brand. New actions reuse original styling with distinct destructive confirmation. Public palette navy #082957, blue #06458C, red #CB0929, gold #F8CF10, ink #102449, muted #526176, border #E5E9EF, white #FFFFFF; Georgia/Times New Roman serif headings/nav, Arial/Helvetica body (15px base). Dashboard navy #073479, blue #0753A8, red #D70B26, gold #FFCF00, background #EDF2F9, white cards, ink #132344, muted #61718A, border #E1E6EF; original Arial/Helvetica 14px base and existing scoped Segoe UI stack; 236px sidebar, 69px topbar, 14px cards, original blue gradients, red/gold waves, logo, topbar and responsive behavior. Use actual CSS for exact component-level styling. No theme database fields, no unrelated redesign, no source change at Phase 00. Reference image attendance/fees data and sample names, contact, addresses, metrics are not requirements or real institution data. Functional content follows approved 27-module SRS; excluded attendance/fees/RFID etc remain excluded. Bengali font choice requires separate approval if needed. Exact browser visual comparison not yet executed.

| ID | Rule |
|---|---|
| DP-001 | Original index.html is public website master design reference. |
| DP-002 | Original dashboard.html is admin design reference. |
| DP-003 | Preserve both original palettes. |
| DP-004 | No unapproved font family change. |
| DP-005 | Preserve typography hierarchy, sizes and weights. |
| DP-006 | Protect original school logo and branding. |
| DP-007 | Preserve website header, hero, navigation and footer design. |
| DP-008 | Preserve dashboard sidebar, topbar and decorative waves. |
| DP-009 | New forms/buttons/tables/cards/modals use same design system. |
| DP-010 | No inconsistent module-specific theme. |
| DP-011 | Maintain distinct public/admin typography. |
| DP-012 | Reuse applicable components across modules. |
| DP-013 | Bangla font addition requires separate approval and design compatibility. |
| DP-014 | Responsive layout preserves visual identity. |
| DP-015 | Visual regression verification before/after approved design changes. |

| ID | Design acceptance criterion |
|---|---|
| DP-TC-001 | Original website palette preserved |
| DP-TC-002 | Original dashboard palette preserved |
| DP-TC-003 | Website font family/hierarchy correct |
| DP-TC-004 | Dashboard font family/hierarchy correct |
| DP-TC-005 | Original logo/branding intact |
| DP-TC-006 | Sidebar/topbar design consistent |
| DP-TC-007 | New form style consistent |
| DP-TC-008 | Button/card/table/modal consistent |
| DP-TC-009 | Bangla/English rendering correct |
| DP-TC-010 | Visual identity at desktop/tablet/mobile |
DP and DP-TC are project-wide; 10 additional design requirements separate from 32 DB tests. No actual visual/runtime tests. M04-09 proposal authorized, not approved.
