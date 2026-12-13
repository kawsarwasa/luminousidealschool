# Master Database Dictionary V2.0 — R3 review candidate

This is the effective R3 column inventory; R2 is archived verbatim. All newly proposed storage/physical rules require owner review. No DDL or migration is authorized. See R3 constraint, relationship, decision and open-gate registers.

## `education_boards`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| code | VARCHAR(20) | False | none specified | — |
| name_bn | VARCHAR(160) | False | none specified | — |
| name_en | VARCHAR(160) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |

Constraint source: U(code); reference data; verify list before seed

## `schools`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name_bn | VARCHAR(200) | False | none specified | — |
| name_en | VARCHAR(200) | True | none specified | — |
| eiin | VARCHAR(20) | True | none specified | — |
| board_id | UUID | True | none specified | education_boards.id |
| logo_id | UUID | True | none specified | media_files.id |
| established_year | SMALLINT | True | none specified | — |
| address | TEXT | False | none specified | — |
| phone | VARCHAR(32) | True | none specified | — |
| email | VARCHAR(254) | True | none specified | — |
| seal_id | UUID | True | none specified | media_files.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |

Constraint source: U(eiin) WHERE NOT NULL; established_year valid; school bootstrap before logo

## `media_files`
Owner: Shared infrastructure. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| storage_key | VARCHAR(500) | False | none specified | — |
| original_name | VARCHAR(255) | False | none specified | — |
| mime_type | VARCHAR(100) | False | none specified | — |
| file_size | BIGINT | False | none specified | — |
| sha256 | VARCHAR(64) | False | none specified | — |
| access_level | VARCHAR(20) | False | private | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(storage_key); size>=0; private by default; authorized signed URL

## `school_settings`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| default_language | VARCHAR(10) | False | bn | — |
| document_language | VARCHAR(10) | False | bn | — |
| timezone | VARCHAR(64) | False | Asia/Dhaka | — |
| date_format | VARCHAR(20) | False | DD-MM-YYYY | — |
| time_format | VARCHAR(10) | False | 12h | — |
| default_medium_id | UUID | True | none specified | school_mediums.id |
| default_shift_id | UUID | True | none specified | shifts.id |
| default_exam_rule_id | UUID | True | none specified | exam_rule_profiles.id |
| default_pass_percentage | NUMERIC(5,2) | True | none specified | — |
| default_gpa_precision | SMALLINT | False | 2 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id); FK optional until dependencies exist

## `academic_years`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(40) | False | none specified | — |
| start_date | DATE | False | none specified | — |
| end_date | DATE | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name); partial U(school_id) WHERE status=active; end>=start; referenced years protected

## `school_mediums`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(80) | False | none specified | — |
| code | VARCHAR(20) | False | none specified | — |
| is_enabled | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,code)

## `working_days`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| weekday | SMALLINT | False | none specified | — |
| is_working | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(academic_year_id,weekday); weekday 0..6 (Mon=0)

## `school_holidays`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| title | VARCHAR(200) | False | none specified | — |
| start_date | DATE | False | none specified | — |
| end_date | DATE | False | none specified | — |
| holiday_type | VARCHAR(30) | False | institutional | — |
| status | VARCHAR(20) | False | active for new creation; legacy state verified before migration (proposal) | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: end>=start within year; status active/cancelled; count distinct effective dates, overlap warning only.

## `period_settings`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| shift_id | UUID | True | none specified | shifts.id |
| period_count | SMALLINT | False | none specified | — |
| duration_minutes | SMALLINT | False | none specified | — |
| start_time | TIME | False | none specified | — |
| break_after | SMALLINT | True | none specified | — |
| break_duration | SMALLINT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(academic_year_id,shift_id) NULLS NOT DISTINCT; positive count/duration; valid break

## `grading_scales`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(120) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `grading_scale_versions`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| scale_id | UUID | False | none specified | grading_scales.id |
| version | INTEGER | False | none specified | — |
| pass_percentage | NUMERIC(5,2) | True | none specified | — |
| gpa_precision | SMALLINT | True | NULL when grade_only; explicit configured value otherwise | — |
| maximum_gp | NUMERIC(5,2) | True | NULL when grade_only; explicit configured value otherwise | — |
| status | VARCHAR(20) | False | draft | — |
| grading_mode | VARCHAR(20) | False | explicit grade_point/grade_only; no inferred migration value | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(scale_id,version); percentages 0..100; immutable approved version

## `grading_scale_classes`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| scale_version_id | UUID | False | none specified | grading_scale_versions.id |
| class_id | UUID | False | none specified | classes.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(scale_version_id,class_id)

## `grade_rules`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| scale_version_id | UUID | False | none specified | grading_scale_versions.id |
| min_percentage | NUMERIC(5,2) | False | none specified | — |
| grade | VARCHAR(12) | False | none specified | — |
| grade_point | NUMERIC(5,2) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(scale_version_id,min_percentage) and U(scale_version_id,grade); thresholds 0..100 incl 0; GP within max where GP mode; grade-only NULL GP.

## `document_templates`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| document_type | VARCHAR(30) | False | none specified | — |
| name | VARCHAR(100) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| paper_size | VARCHAR(12) | False | A4 | — |
| header | TEXT | True | none specified | — |
| footer | TEXT | True | none specified | — |
| show_logo | BOOLEAN | False | true | — |
| seal_file_id | UUID | True | none specified | media_files.id |
| layout_json | JSONB | True | none specified | — |
| is_default | BOOLEAN | False | false | — |
| status | VARCHAR(20) | False | draft | — |
| family_id | UUID | False | none specified | document_template_families.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,document_type,name,version) and U(family_id,version); approved content immutable, one active default per school/type; signature/template type consistent.

## `authorized_signatures`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| designation_id | UUID | False | none specified | designations.id |
| file_id | UUID | False | none specified | media_files.id |
| status | VARCHAR(20) | False | draft | — |
| effective_from | DATE | True | none specified | — |
| effective_to | DATE | True | none specified | — |
| allowed_document_types | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private; authorized signatory verification; date range

## `document_template_signatures`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| template_id | UUID | False | none specified | document_templates.id |
| signature_id | UUID | False | none specified | authorized_signatures.id |
| position | VARCHAR(40) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(template_id,position)

## `configuration_versions`
Owner: M04. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| version | INTEGER | False | none specified | — |
| settings_snapshot | JSONB | False | none specified | — |
| approved_by | UUID | False | none specified | users.id |
| effective_at | TIMESTAMPTZ | False | none specified | — |
| change_request_id | UUID | True | none specified | configuration_change_requests.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,version); U(change_request_id) when present; append-only effective snapshot; initial bootstrap exception explicit.

## `users`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| username | VARCHAR(150) | False | none specified | — |
| password_hash | VARCHAR(255) | False | none specified | — |
| email | VARCHAR(254) | True | none specified | — |
| mobile | VARCHAR(32) | True | none specified | — |
| is_active | BOOLEAN | False | false | — |
| last_login | TIMESTAMPTZ | True | none specified | — |
| force_password_change | BOOLEAN | False | true | — |
| password_changed_at | TIMESTAMPTZ | True | none specified | — |
| user_type | VARCHAR(20) | False | none specified | — |
| activated_at | TIMESTAMPTZ | True | none specified | — |
| email_verified_at | TIMESTAMPTZ | True | none specified | — |
| mfa_required | BOOLEAN | False | false | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,username) case-normalized; use Django auth; no plaintext

## `user_profiles`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| student_id | UUID | True | none specified | students.id |
| staff_id | UUID | True | none specified | staff.id |
| display_name | VARCHAR(200) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(user_id); max one linked profile type; partial U(student_id), U(staff_id); admin may be unlinked

## `roles`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(100) | False | none specified | — |
| description | TEXT | True | none specified | — |
| retired_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `permissions`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| module_code | VARCHAR(12) | False | none specified | — |
| action_code | VARCHAR(60) | False | none specified | — |
| description | TEXT | True | none specified | — |
| scope_kind | VARCHAR(24) | False | none specified | — |
| requires_privileged_mfa | BOOLEAN | False | false | — |
| is_enabled | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |

Constraint source: U(module_code,action_code); global registry

## `user_roles`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| role_id | UUID | False | none specified | roles.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(user_id,role_id)

## `role_permissions`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| role_id | UUID | False | none specified | roles.id |
| permission_id | UUID | False | none specified | permissions.id |
| can_delegate | BOOLEAN | False | false | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(role_id,permission_id)

## `login_events`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | True | none specified | users.id |
| event_type | VARCHAR(40) | False | none specified | — |
| occurred_at | TIMESTAMPTZ | False | none specified | — |
| outcome | VARCHAR(20) | False | none specified | — |
| ip_address | INET | True | none specified | — |
| reason_code | VARCHAR(60) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only; privacy retention; never password

## `user_sessions`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| session_key_hash | VARCHAR(128) | False | none specified | — |
| expires_at | TIMESTAMPTZ | False | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| authenticated_at | TIMESTAMPTZ | False | none specified | — |
| last_activity_at | TIMESTAMPTZ | False | none specified | — |
| mfa_verified_at | TIMESTAMPTZ | True | none specified | — |
| last_reverified_at | TIMESTAMPTZ | True | none specified | — |
| verified_security_revision | BIGINT | True | none specified | — |
| mfa_credential_id | UUID | True | none specified | mfa_credentials.id |
| device_label | VARCHAR(120) | True | none specified | — |
| browser_label | VARCHAR(120) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(session_key_hash); use framework session where possible

## `password_reset_tokens`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| token_hash | VARCHAR(128) | False | none specified | — |
| expires_at | TIMESTAMPTZ | False | none specified | — |
| used_at | TIMESTAMPTZ | True | none specified | — |
| purpose | VARCHAR(24) | False | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| destination_digest | VARCHAR(128) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(token_hash); single-use; expiry

## `mfa_credentials`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| credential_reference | VARCHAR(255) | False | none specified | — |
| status | VARCHAR(20) | False | pending | — |
| last_accepted_step | BIGINT | True | none specified | — |
| verified_at | TIMESTAMPTZ | True | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: encrypted secret reference, not plaintext; library-backed

## `user_preferences`
Owner: M05. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| language | VARCHAR(10) | True | NULL | — |
| display_preferences | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(user_id)

## `critical_events`
Owner: Shared infrastructure. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| actor_id | UUID | True | none specified | users.id |
| module_code | VARCHAR(12) | False | none specified | — |
| action | VARCHAR(60) | False | none specified | — |
| object_type | VARCHAR(80) | False | none specified | — |
| object_id | UUID | False | none specified | — |
| occurred_at | TIMESTAMPTZ | False | none specified | — |
| change_summary | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only; redact secrets; retention policy; no standalone audit module

## `cms_pages`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| title_bn | VARCHAR(200) | False | none specified | — |
| title_en | VARCHAR(200) | True | none specified | — |
| slug | VARCHAR(180) | False | none specified | — |
| content_bn | JSONB | False | none specified | — |
| content_en | JSONB | True | none specified | — |
| cover_id | UUID | True | none specified | media_files.id |
| seo_title | VARCHAR(160) | True | none specified | — |
| seo_description | VARCHAR(320) | True | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| publish_at | TIMESTAMPTZ | True | none specified | — |
| published_at | TIMESTAMPTZ | True | none specified | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,slug); sanitize rich text; published only public; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_banners`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| image_id | UUID | False | none specified | media_files.id |
| heading | VARCHAR(200) | True | none specified | — |
| subtitle | TEXT | True | none specified | — |
| button_text | VARCHAR(80) | True | none specified | — |
| button_url | VARCHAR(500) | True | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: safe URL; nonnegative order; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_categories`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(100) | False | none specified | — |
| category_type | VARCHAR(30) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,category_type,name)

## `cms_notices`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| title | VARCHAR(200) | False | none specified | — |
| content | JSONB | True | none specified | — |
| category_id | UUID | True | none specified | cms_categories.id |
| status | VARCHAR(20) | False | draft | — |
| publish_at | TIMESTAMPTZ | True | none specified | — |
| published_at | TIMESTAMPTZ | True | none specified | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: content or attachment required at publication; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `notice_attachments`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| notice_id | UUID | False | none specified | cms_notices.id |
| file_id | UUID | False | none specified | media_files.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(notice_id,file_id)

## `cms_albums`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(160) | False | none specified | — |
| description | TEXT | True | none specified | — |
| cover_file_id | UUID | True | none specified | media_files.id |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: publication controlled; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_gallery_items`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| album_id | UUID | False | none specified | cms_albums.id |
| file_id | UUID | False | none specified | media_files.id |
| caption | VARCHAR(255) | True | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(album_id,file_id)

## `cms_videos`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| title | VARCHAR(200) | False | none specified | — |
| video_url | VARCHAR(500) | False | none specified | — |
| thumbnail_id | UUID | True | none specified | media_files.id |
| description | TEXT | True | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: validated safe URL; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_menus`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| parent_id | UUID | True | none specified | cms_menus.id |
| label_bn | VARCHAR(100) | False | none specified | — |
| label_en | VARCHAR(100) | True | none specified | — |
| page_id | UUID | True | none specified | cms_pages.id |
| external_url | VARCHAR(500) | True | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| is_visible | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: exactly one target unless parent-only; no cycle

## `cms_messages`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| message_type | VARCHAR(30) | False | none specified | — |
| name | VARCHAR(200) | False | none specified | — |
| designation | VARCHAR(120) | False | none specified | — |
| photo_id | UUID | True | none specified | media_files.id |
| message | JSONB | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: message type head/chair; one published per type; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_committee_members`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(200) | False | none specified | — |
| designation | VARCHAR(120) | False | none specified | — |
| photo_id | UUID | True | none specified | media_files.id |
| sort_order | INTEGER | False | 0 | — |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: public identity only; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_downloads`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| title | VARCHAR(200) | False | none specified | — |
| category_id | UUID | True | none specified | cms_categories.id |
| file_id | UUID | False | none specified | media_files.id |
| description | TEXT | True | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: public files explicitly authorized; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_achievements`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| title | VARCHAR(200) | False | none specified | — |
| description | JSONB | False | none specified | — |
| achievement_date | DATE | True | none specified | — |
| image_id | UUID | True | none specified | media_files.id |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: publication controlled; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_facilities`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| title | VARCHAR(200) | False | none specified | — |
| description | JSONB | False | none specified | — |
| image_id | UUID | True | none specified | media_files.id |
| sort_order | INTEGER | False | 0 | — |
| status | VARCHAR(20) | False | draft | — |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: publication controlled; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_home_sections`
Owner: M02. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| section_key | VARCHAR(80) | False | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| is_visible | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,section_key)

## `staff_public_profiles`
Owner: M02 public projection / M07–M08 staff source. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| is_published | BOOLEAN | False | false | — |
| public_bio | TEXT | True | none specified | — |
| public_photo_id | UUID | True | none specified | media_files.id |
| content_item_id | UUID | False | none specified | cms_content_items.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(staff_id), U(content_item_id); public content through M02 central published snapshot, private staff source separate.

## `classes`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name_bn | VARCHAR(80) | False | none specified | — |
| name_en | VARCHAR(80) | True | none specified | — |
| class_code | VARCHAR(20) | True | none specified | — |
| level_order | SMALLINT | False | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,level_order); code unique when present

## `shifts`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(80) | False | none specified | — |
| start_time | TIME | False | none specified | — |
| end_time | TIME | False | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name); end>start

## `sections`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(40) | False | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `academic_groups`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(80) | False | none specified | — |
| code | VARCHAR(20) | True | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `subjects`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| subject_code | VARCHAR(30) | False | none specified | — |
| name_bn | VARCHAR(160) | False | none specified | — |
| name_en | VARCHAR(160) | True | none specified | — |
| short_name | VARCHAR(40) | True | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,subject_code)

## `class_sections`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| class_id | UUID | False | none specified | classes.id |
| section_id | UUID | True | none specified | sections.id |
| shift_id | UUID | True | none specified | shifts.id |
| medium_id | UUID | False | none specified | school_mediums.id |
| group_id | UUID | True | none specified | academic_groups.id |
| capacity | INTEGER | False | none specified | — |
| status | VARCHAR(20) | False | active | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(year,class,section,shift,medium,group) NULLS NOT DISTINCT; capacity>=0

## `class_subjects`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| class_id | UUID | False | none specified | classes.id |
| medium_id | UUID | False | none specified | school_mediums.id |
| group_id | UUID | True | none specified | academic_groups.id |
| subject_id | UUID | False | none specified | subjects.id |
| subject_type | VARCHAR(20) | False | none specified | — |
| weekly_periods | SMALLINT | True | none specified | — |
| status | VARCHAR(20) | False | active | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(academic_year_id,class_id,medium_id,group_id,subject_id) NULLS NOT DISTINCT; nonnegative weekly periods if configured; status archive blocks new use only; historical subject IDs immutable.

## `classrooms`
Owner: M12. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| room_code | VARCHAR(40) | False | none specified | — |
| room_name | VARCHAR(100) | False | none specified | — |
| capacity | INTEGER | False | none specified | — |
| room_type | VARCHAR(30) | True | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,room_code); capacity>=0

## `curricula`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(160) | False | none specified | — |
| version | VARCHAR(40) | False | none specified | — |
| medium_id | UUID | False | none specified | school_mediums.id |
| status | VARCHAR(20) | False | draft | — |
| revision | BIGINT | False | 1 | — |
| parent_version_id | UUID | True | none specified | curricula.id |
| review_fingerprint | VARCHAR(128) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name,version,medium_id)

## `curriculum_subjects`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| curriculum_id | UUID | False | none specified | curricula.id |
| class_id | UUID | False | none specified | classes.id |
| subject_id | UUID | False | none specified | subjects.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(curriculum_id,class_id,subject_id)

## `chapters`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| curriculum_subject_id | UUID | False | none specified | curriculum_subjects.id |
| chapter_no | VARCHAR(20) | False | none specified | — |
| title | VARCHAR(200) | False | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(curriculum_subject_id,chapter_no)

## `topics`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| chapter_id | UUID | False | none specified | chapters.id |
| title | VARCHAR(200) | False | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(chapter_id,title)

## `syllabuses`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| curriculum_subject_id | UUID | False | none specified | curriculum_subjects.id |
| title | VARCHAR(160) | False | none specified | — |
| file_id | UUID | True | none specified | media_files.id |
| version | INTEGER | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| revision | BIGINT | False | 1 | — |
| parent_version_id | UUID | True | none specified | syllabuses.id |
| review_fingerprint | VARCHAR(128) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(year,curriculum_subject,title,version); published immutable

## `syllabus_chapters`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| syllabus_id | UUID | False | none specified | syllabuses.id |
| chapter_id | UUID | False | none specified | chapters.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(syllabus_id,chapter_id); curriculum match

## `syllabus_topics`
Owner: M13. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| syllabus_id | UUID | False | none specified | syllabuses.id |
| topic_id | UUID | False | none specified | topics.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(syllabus_id,topic_id); curriculum match

## `exam_syllabuses`
Owner: M20 write / M13 content reference. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| syllabus_id | UUID | False | none specified | syllabuses.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_subject_id,syllabus_id); subject/year match

## `students`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| student_code | VARCHAR(40) | False | none specified | — |
| name_bn | VARCHAR(200) | False | none specified | — |
| name_en | VARCHAR(200) | False | none specified | — |
| date_of_birth | DATE | False | none specified | — |
| birth_registration_no | VARCHAR(32) | True | none specified | — |
| gender | VARCHAR(20) | False | none specified | — |
| blood_group | VARCHAR(8) | True | none specified | — |
| religion | VARCHAR(60) | True | none specified | — |
| photo_id | UUID | True | none specified | media_files.id |
| present_address | TEXT | False | none specified | — |
| permanent_address | TEXT | True | none specified | — |
| admission_date | DATE | False | none specified | — |
| previous_school | VARCHAR(200) | True | none specified | — |
| status | VARCHAR(20) | False | active | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,student_code); DOB<=today service rule; birth registration duplicate review

## `guardians`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(200) | False | none specified | — |
| occupation | VARCHAR(120) | True | none specified | — |
| phone | VARCHAR(32) | True | none specified | — |
| address | TEXT | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: phone validated; do not infer unique person from shared phone

## `student_guardians`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| student_id | UUID | False | none specified | students.id |
| guardian_id | UUID | False | none specified | guardians.id |
| relationship | VARCHAR(30) | False | none specified | — |
| is_primary | BOOLEAN | False | false | — |
| is_emergency_contact | BOOLEAN | False | false | — |
| emergency_phone | VARCHAR(32) | True | none specified | — |
| linked_at | TIMESTAMPTZ | False | none specified | — |
| unlinked_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Nonoverlapping effective link intervals by school/student/guardian/relationship; exactly one effective primary with valid contact on active profile; primary replacement atomic; no phone-based merge.

## `student_enrollments`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| student_id | UUID | False | none specified | students.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| academic_year_id | UUID | False | none specified | academic_years.id |
| roll_no | INTEGER | False | none specified | — |
| status | VARCHAR(20) | False | active | — |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| previous_enrollment_id | UUID | True | none specified | student_enrollments.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Exclude overlapping effective [from,to) placements by school/student/year; class section/year agree; positive roll; durable roll owner in student_roll_reservations; retain historical placement and prior reference; cancelled rows do not reserve effective interval, committed roll never reused for another student.

## `student_subjects`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| enrollment_id | UUID | False | none specified | student_enrollments.id |
| class_subject_id | UUID | False | none specified | class_subjects.id |
| subject_type | VARCHAR(20) | False | none specified | — |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| voided_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Exclude overlapping effective [from,to) nonvoid enrollment/class_subject assignments; applicable academic context; historical enrollment references protected.

## `student_documents`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| student_id | UUID | False | none specified | students.id |
| document_type | VARCHAR(40) | False | none specified | — |
| file_id | UUID | False | none specified | media_files.id |
| supersedes_document_id | UUID | True | none specified | student_documents.id |
| archived_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private; file type validation

## `student_status_history`
Owner: M06. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| student_id | UUID | False | none specified | students.id |
| old_status | VARCHAR(20) | True | none specified | — |
| new_status | VARCHAR(20) | False | none specified | — |
| effective_date | DATE | False | none specified | — |
| changed_by | UUID | False | none specified | users.id |
| enrollment_id | UUID | True | none specified | student_enrollments.id |
| reason | VARCHAR(1000) | True | none specified | — |
| change_revision | BIGINT | False | none specified | — |
| supersedes_history_id | UUID | True | none specified | student_status_history.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only

## `admission_sessions`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| title | VARCHAR(160) | False | none specified | — |
| start_date | DATE | False | none specified | — |
| end_date | DATE | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| revision | BIGINT | False | 1 | — |
| closed_at | TIMESTAMPTZ | True | none specified | — |
| finalized_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: end>=start; U(year,title)

## `admission_class_capacity`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| session_id | UUID | False | none specified | admission_sessions.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| seat_limit | INTEGER | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(session_id,class_section_id); >=0; seat lock; year match

## `admission_applications`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_no | VARCHAR(40) | False | none specified | — |
| session_id | UUID | False | none specified | admission_sessions.id |
| source | VARCHAR(12) | False | none specified | — |
| applied_class_id | UUID | False | none specified | classes.id |
| medium_id | UUID | True | none specified | school_mediums.id |
| shift_id | UUID | True | none specified | shifts.id |
| status | VARCHAR(30) | False | draft | — |
| submitted_at | TIMESTAMPTZ | True | none specified | — |
| declaration_accepted | BOOLEAN | False | false | — |
| existing_student_id | UUID | True | none specified | students.id |
| revision | BIGINT | False | 1 | — |
| admission_date | DATE | True | none specified | — |
| preferred_section_id | UUID | True | none specified | sections.id |
| preferred_group_id | UUID | True | none specified | academic_groups.id |
| preferred_optional_subject_id | UUID | True | none specified | class_subjects.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,application_no); immutable source MANUAL/ONLINE; draft submitted_at NULL, submitted requires timestamp; current reviewed revision and document checks; conversion only approved; no auto merge.

## `admission_application_profiles`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| name_bn | VARCHAR(200) | False | none specified | — |
| name_en | VARCHAR(200) | False | none specified | — |
| dob | DATE | False | none specified | — |
| birth_registration_no | VARCHAR(32) | True | none specified | — |
| gender | VARCHAR(20) | False | none specified | — |
| blood_group | VARCHAR(8) | True | none specified | — |
| religion | VARCHAR(60) | True | none specified | — |
| photo_id | UUID | True | none specified | media_files.id |
| present_address | TEXT | False | none specified | — |
| permanent_address | TEXT | True | none specified | — |
| previous_school | VARCHAR(200) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(application_id); reviewed snapshot before conversion

## `admission_application_guardians`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| name | VARCHAR(200) | False | none specified | — |
| relationship | VARCHAR(30) | False | none specified | — |
| phone | VARCHAR(32) | True | none specified | — |
| occupation | VARCHAR(120) | True | none specified | — |
| is_primary | BOOLEAN | False | false | — |
| is_emergency_contact | BOOLEAN | False | false | — |
| emergency_phone | VARCHAR(32) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: one primary; phone required for primary

## `admission_documents`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| file_id | UUID | False | none specified | media_files.id |
| document_type | VARCHAR(40) | False | none specified | — |
| supersedes_document_id | UUID | True | none specified | admission_documents.id |
| archived_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private

## `admission_decisions`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| decision | VARCHAR(30) | False | none specified | — |
| decided_by | UUID | False | none specified | users.id |
| decided_at | TIMESTAMPTZ | False | none specified | — |
| remarks | TEXT | True | none specified | — |
| reviewed_revision | BIGINT | False | none specified | — |
| operation_reference | UUID | False | none specified | — |
| prior_decision_id | UUID | True | none specified | admission_decisions.id |
| reason_code | VARCHAR(40) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only decisions; valid transition

## `admission_enrollments`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| student_id | UUID | False | none specified | students.id |
| enrollment_id | UUID | False | none specified | student_enrollments.id |
| confirmed_at | TIMESTAMPTZ | False | none specified | — |
| reviewed_revision | BIGINT | False | none specified | — |
| placement_plan_id | UUID | False | none specified | admission_placement_plans.id |
| request_fingerprint | VARCHAR(128) | False | none specified | — |
| reversed_at | TIMESTAMPTZ | True | none specified | — |
| reversal_reference | UUID | True | none specified | — |
| confirmation_snapshot | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(application_id), U(enrollment_id); immutable original confirmation link/snapshot; authorized reversal retains link and durable roll; no reconversion; transaction with M06.

## `admission_tracking_tokens`
Owner: M10/M11 (M10 canonical workflow). Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| token_hash | VARCHAR(128) | False | none specified | — |
| expires_at | TIMESTAMPTZ | False | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(token_hash); secure tracking

## `departments`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(100) | False | none specified | — |
| description | TEXT | True | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `designations`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(100) | False | none specified | — |
| staff_type | VARCHAR(20) | False | none specified | — |
| department_id | UUID | True | none specified | departments.id |
| rank | SMALLINT | True | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,staff_type,name)

## `employment_types`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(80) | False | none specified | — |
| description | TEXT | True | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `staff`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_code | VARCHAR(40) | False | none specified | — |
| staff_type | VARCHAR(20) | False | none specified | — |
| name_bn | VARCHAR(200) | False | none specified | — |
| name_en | VARCHAR(200) | False | none specified | — |
| dob | DATE | True | none specified | — |
| gender | VARCHAR(20) | True | none specified | — |
| photo_id | UUID | True | none specified | media_files.id |
| phone | VARCHAR(32) | False | none specified | — |
| email | VARCHAR(254) | True | none specified | — |
| address | TEXT | True | none specified | — |
| nid | VARCHAR(32) | True | none specified | — |
| designation_id | UUID | False | none specified | designations.id |
| employment_type_id | UUID | False | none specified | employment_types.id |
| joining_date | DATE | False | none specified | — |
| status | VARCHAR(20) | False | active | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,staff_code); immutable code; unique normalized nonblank NID after legacy cleanup; one exclusive teacher or employee extension; source appointment effective history governs current status.

## `teachers`
Owner: M07. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| mpo_index | VARCHAR(40) | True | none specified | — |
| ntrca_registration | VARCHAR(40) | True | none specified | — |
| max_daily_periods | SMALLINT | True | none specified | — |
| max_weekly_periods | SMALLINT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(staff_id); teacher type; positive limits when set

## `employees`
Owner: M08. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| department_id | UUID | True | none specified | departments.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(staff_id); employee type

## `staff_qualifications`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| degree | VARCHAR(160) | False | none specified | — |
| institution | VARCHAR(200) | False | none specified | — |
| subject | VARCHAR(160) | True | none specified | — |
| passing_year | SMALLINT | True | none specified | — |
| result | VARCHAR(80) | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| archived_at | TIMESTAMPTZ | True | none specified | — |
| supersedes_id | UUID | True | none specified | staff_qualifications.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: valid year

## `staff_experiences`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| institution | VARCHAR(200) | False | none specified | — |
| designation | VARCHAR(120) | False | none specified | — |
| start_date | DATE | False | none specified | — |
| end_date | DATE | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| archived_at | TIMESTAMPTZ | True | none specified | — |
| supersedes_id | UUID | True | none specified | staff_experiences.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: end>=start

## `teacher_expertise`
Owner: M07. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| teacher_id | UUID | False | none specified | teachers.id |
| subject_id | UUID | False | none specified | subjects.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(teacher_id,subject_id)

## `teacher_assignments`
Owner: M07. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| teacher_id | UUID | False | none specified | teachers.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| class_subject_id | UUID | False | none specified | class_subjects.id |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Exclude overlap for same school/teacher/class_section/class_subject effective [from,to); different co-teachers allowed; actual class_subject tuple and medium eligibility validate; M07 owns assignment.

## `class_teacher_assignments`
Owner: M07. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| teacher_id | UUID | False | none specified | teachers.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Exclude overlapping effective [from,to) same school/class_section primary class teacher; M07 writes, M12 validates context.

## `teacher_availability`
Owner: M07. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| teacher_id | UUID | False | none specified | teachers.id |
| academic_year_id | UUID | False | none specified | academic_years.id |
| weekday | SMALLINT | False | none specified | — |
| start_time | TIME | False | none specified | — |
| end_time | TIME | False | none specified | — |
| availability_type | VARCHAR(20) | False | none specified | — |
| revision | BIGINT | False | 1 | — |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Weekday 0..6 Mon=0; end>start; date and clock half-open overlap exclude for same teacher/year/weekday; unknown availability not eligible without approved default.

## `staff_documents`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| document_type | VARCHAR(40) | False | none specified | — |
| file_id | UUID | False | none specified | media_files.id |
| supersedes_document_id | UUID | True | none specified | staff_documents.id |
| archived_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private

## `employee_duties`
Owner: M08. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| employee_id | UUID | False | none specified | employees.id |
| duty_title | VARCHAR(160) | False | none specified | — |
| description | TEXT | True | none specified | — |
| start_date | DATE | False | none specified | — |
| end_date | DATE | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| supersedes_duty_id | UUID | True | none specified | employee_duties.id |
| voided_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: end>=start

## `staff_appointments`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| designation_id | UUID | False | none specified | designations.id |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| order_file_id | UUID | True | none specified | media_files.id |
| revision | BIGINT | False | 1 | — |
| employment_type_id | UUID | False | none specified | employment_types.id |
| department_id | UUID | True | none specified | departments.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Exclude overlapping primary appointment intervals [from,to) per school/staff; designation/type/department consistent; future change not prematurely effective; history protected.

## `leave_types`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(80) | False | none specified | — |
| applicable_staff_type | VARCHAR(20) | False | none specified | — |
| day_count_policy | VARCHAR(20) | False | none specified | — |
| is_active | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name,applicable_staff_type); working/calendar policy explicit

## `leave_entitlements`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| academic_year_id | UUID | False | none specified | academic_years.id |
| leave_type_id | UUID | False | none specified | leave_types.id |
| entitled_days | NUMERIC(7,2) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(staff_id,year,type); >=0

## `leave_applications`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| leave_type_id | UUID | False | none specified | leave_types.id |
| entitlement_id | UUID | True | none specified | leave_entitlements.id |
| start_date | DATE | False | none specified | — |
| end_date | DATE | False | none specified | — |
| counted_days | NUMERIC(7,2) | True | none specified | — |
| reason | TEXT | True | none specified | — |
| file_id | UUID | True | none specified | media_files.id |
| status | VARCHAR(20) | False | pending | — |
| approved_by | UUID | True | none specified | users.id |
| decided_at | TIMESTAMPTZ | True | none specified | — |
| decision_remarks | TEXT | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| calendar_version_reference | UUID | True | none specified | configuration_versions.id |
| counted_dates | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: end>=start; no overlapping approved leave; balance transactional

## `leave_adjustments`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| entitlement_id | UUID | False | none specified | leave_entitlements.id |
| adjusted_days | NUMERIC(7,2) | False | none specified | — |
| reason | TEXT | False | none specified | — |
| approved_by | UUID | False | none specified | users.id |
| operation_reference | UUID | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only; nonzero; valid balance

## `staff_salary_records`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| amount | NUMERIC(12,2) | False | none specified | — |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| remarks | TEXT | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| supersedes_record_id | UUID | True | none specified | staff_salary_records.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: >=0; nonoverlap; restricted; no payroll

## `staff_service_events`
Owner: M09/shared staff. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| event_type | VARCHAR(30) | False | none specified | — |
| effective_date | DATE | False | none specified | — |
| old_designation_id | UUID | True | none specified | designations.id |
| new_designation_id | UUID | True | none specified | designations.id |
| remarks | TEXT | True | none specified | — |
| order_file_id | UUID | True | none specified | media_files.id |
| old_status | VARCHAR(20) | True | none specified | — |
| new_status | VARCHAR(20) | True | none specified | — |
| old_employment_type_id | UUID | True | none specified | employment_types.id |
| new_employment_type_id | UUID | True | none specified | employment_types.id |
| old_department_id | UUID | True | none specified | departments.id |
| new_department_id | UUID | True | none specified | departments.id |
| operation_reference | UUID | False | none specified | — |
| change_revision | BIGINT | False | none specified | — |
| supersedes_event_id | UUID | True | none specified | staff_service_events.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only; authorized separation

## `routine_versions`
Owner: M14. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| name | VARCHAR(160) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| approved_by | UUID | True | none specified | users.id |
| previous_version_id | UUID | True | none specified | routine_versions.id |
| approval_hash | VARCHAR(64) | True | none specified | — |
| published_at | TIMESTAMPTZ | True | none specified | — |
| config_version_id | UUID | True | none specified | configuration_versions.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(year,name,version); published scope overlap validation

## `routine_periods`
Owner: M14. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| routine_version_id | UUID | False | none specified | routine_versions.id |
| shift_id | UUID | True | none specified | shifts.id |
| weekday | SMALLINT | False | none specified | — |
| period_no | SMALLINT | False | none specified | — |
| start_time | TIME | False | none specified | — |
| end_time | TIME | False | none specified | — |
| period_type | VARCHAR(20) | False | class | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,shift,weekday,period_no) NULLS NOT DISTINCT; end>start

## `routine_slots`
Owner: M14. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| routine_version_id | UUID | False | none specified | routine_versions.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| period_id | UUID | False | none specified | routine_periods.id |
| class_subject_id | UUID | False | none specified | class_subjects.id |
| teacher_id | UUID | False | none specified | teachers.id |
| classroom_id | UUID | False | none specified | classrooms.id |
| is_locked | BOOLEAN | False | false | — |
| remarks | TEXT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,class_section,period); teacher/room/class time overlap checked across all applicable slots

## `routine_exceptions`
Owner: M14. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| routine_slot_id | UUID | False | none specified | routine_slots.id |
| exception_date | DATE | False | none specified | — |
| replacement_teacher_id | UUID | True | none specified | teachers.id |
| status | VARCHAR(20) | False | draft | — |
| reason | TEXT | False | none specified | — |
| approved_by | UUID | True | none specified | users.id |
| approved_at | TIMESTAMPTZ | True | none specified | — |
| operation_reference | UUID | True | none specified | — |
| previous_exception_id | UUID | True | none specified | routine_exceptions.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: One effective approved exception per slot/date; retain superseded history, validate date and replacement assignment/availability/workload/time overlaps; no attendance inference.

## `routine_generation_jobs`
Owner: M15. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| source_routine_id | UUID | True | none specified | routine_versions.id |
| result_routine_id | UUID | True | none specified | routine_versions.id |
| status | VARCHAR(20) | False | queued | — |
| requested_by | UUID | False | none specified | users.id |
| started_at | TIMESTAMPTZ | True | none specified | — |
| completed_at | TIMESTAMPTZ | True | none specified | — |
| solver_status | VARCHAR(30) | True | none specified | — |
| algorithm_version | VARCHAR(40) | False | none specified | — |
| operation_reference | UUID | False | none specified | — |
| input_hash | VARCHAR(64) | False | none specified | — |
| candidate_snapshot | JSONB | True | none specified | — |
| candidate_hash | VARCHAR(64) | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| cancelled_at | TIMESTAMPTZ | True | none specified | — |
| cancel_requested_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: valid state transition; timeout != infeasible

## `routine_constraints`
Owner: M15. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| constraint_type | VARCHAR(60) | False | none specified | — |
| parameters | JSONB | False | none specified | — |
| is_hard_constraint | BOOLEAN | False | none specified | — |
| priority | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: schema-validated JSON; no invalid hard relaxation

## `routine_generation_inputs`
Owner: M15. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| job_id | UUID | False | none specified | routine_generation_jobs.id |
| input_snapshot | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(job_id); immutable

## `routine_generation_issues`
Owner: M15. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| job_id | UUID | False | none specified | routine_generation_jobs.id |
| issue_type | VARCHAR(60) | False | none specified | — |
| description | TEXT | False | none specified | — |
| details | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only job diagnostics

## `id_card_templates`
Owner: M16. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(120) | False | none specified | — |
| holder_type | VARCHAR(20) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| layout_json | JSONB | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| approved_by | UUID | True | none specified | users.id |
| approved_at | TIMESTAMPTZ | True | none specified | — |
| approval_hash | VARCHAR(64) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Printable ID branch approved; U(school_id,name,version); approved content immutable, valid holder type and layout; no RFID.

## `issued_id_cards`
Owner: M16. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| student_id | UUID | True | none specified | students.id |
| staff_id | UUID | True | none specified | staff.id |
| template_id | UUID | False | none specified | id_card_templates.id |
| document_no | VARCHAR(40) | False | none specified | — |
| issue_date | DATE | False | none specified | — |
| expiry_date | DATE | True | none specified | — |
| snapshot | JSONB | False | none specified | — |
| file_id | UUID | True | none specified | media_files.id |
| status | VARCHAR(20) | False | issued | — |
| supersedes_id | UUID | True | none specified | issued_id_cards.id |
| superseded_at | TIMESTAMPTZ | True | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| change_reason | TEXT | True | none specified | — |
| render_status | VARCHAR(20) | False | pending | — |
| artifact_checksum | VARCHAR(64) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Printable ID branch approved; exactly one holder; U(school_id,document_no); immutable issue snapshot; replacement new record and typed receipt; no RFID.

## `question_types`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(100) | False | none specified | — |
| code | VARCHAR(40) | False | none specified | — |
| configuration | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,code); define option/subpart policy

## `questions`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_code | VARCHAR(40) | False | none specified | — |
| lifecycle_status | VARCHAR(20) | False | active | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,question_code)

## `question_versions`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_id | UUID | False | none specified | questions.id |
| version | INTEGER | False | none specified | — |
| curriculum_subject_id | UUID | False | none specified | curriculum_subjects.id |
| chapter_id | UUID | False | none specified | chapters.id |
| topic_id | UUID | True | none specified | topics.id |
| question_type_id | UUID | False | none specified | question_types.id |
| content_json | JSONB | False | none specified | — |
| marks | NUMERIC(8,2) | False | none specified | — |
| difficulty | VARCHAR(12) | False | none specified | — |
| language | VARCHAR(10) | False | none specified | — |
| approval_status | VARCHAR(20) | False | draft | — |
| authored_by | UUID | False | none specified | users.id |
| type_policy_snapshot | JSONB | False | none specified | — |
| content_hash | VARCHAR(64) | False | none specified | — |
| archived_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(question_id,version); marks>0; chapter/topic scope; approved immutable

## `question_options`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| option_label | VARCHAR(12) | False | none specified | — |
| content_json | JSONB | False | none specified | — |
| is_correct | BOOLEAN | False | false | — |
| sort_order | INTEGER | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,sort_order); correct count per type

## `question_subparts`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| label | VARCHAR(12) | False | none specified | — |
| content_json | JSONB | False | none specified | — |
| marks | NUMERIC(8,2) | False | none specified | — |
| sort_order | INTEGER | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,label); sum marks equals question marks

## `question_answers`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| subpart_id | UUID | True | none specified | question_subparts.id |
| answer_json | JSONB | True | none specified | — |
| explanation_json | JSONB | True | none specified | — |
| marking_scheme_json | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,subpart) NULLS NOT DISTINCT; correct parent

## `question_stimuli`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| stimulus_key | UUID | False | none specified | — |
| version | INTEGER | False | none specified | — |
| content_json | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,stimulus_key,version); referenced versions immutable

## `question_stimulus_links`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| stimulus_id | UUID | False | none specified | question_stimuli.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,stimulus)

## `question_media`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| file_id | UUID | False | none specified | media_files.id |
| media_type | VARCHAR(30) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private; approved media immutable

## `question_sources`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| source_name | VARCHAR(200) | False | none specified | — |
| source_year | SMALLINT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: valid year

## `question_tags`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| tag_name | VARCHAR(80) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,tag_name)

## `question_tag_links`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| tag_id | UUID | False | none specified | question_tags.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(version,tag_id)

## `question_reviews`
Owner: M17. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| question_version_id | UUID | False | none specified | question_versions.id |
| reviewer_id | UUID | False | none specified | users.id |
| decision | VARCHAR(20) | False | none specified | — |
| comments | TEXT | True | none specified | — |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| reviewed_hash | VARCHAR(64) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only; authority; no self-approval default

## `exam_blueprints`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(160) | False | none specified | — |
| class_id | UUID | False | none specified | classes.id |
| subject_id | UUID | False | none specified | subjects.id |
| total_marks | NUMERIC(8,2) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| rules_snapshot | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name,class_id,subject_id,version); approved immutable

## `blueprint_sections`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| blueprint_id | UUID | False | none specified | exam_blueprints.id |
| title | VARCHAR(120) | False | none specified | — |
| question_type_id | UUID | False | none specified | question_types.id |
| printed_count | INTEGER | False | none specified | — |
| answer_count | INTEGER | False | none specified | — |
| marks_per_question | NUMERIC(8,2) | True | none specified | — |
| answer_rule | JSONB | True | none specified | — |
| sort_order | INTEGER | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: 0<=answer_count<=printed_count; answerable total validated

## `blueprint_chapter_rules`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| blueprint_section_id | UUID | False | none specified | blueprint_sections.id |
| chapter_id | UUID | False | none specified | chapters.id |
| target_count | INTEGER | True | none specified | — |
| target_marks | NUMERIC(8,2) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(section,chapter); at least one target; nonnegative

## `blueprint_difficulty_rules`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| blueprint_section_id | UUID | False | none specified | blueprint_sections.id |
| difficulty | VARCHAR(12) | False | none specified | — |
| target_percentage | NUMERIC(5,2) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(section,difficulty); sum 100 when used; rounding policy

## `question_generation_jobs`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| blueprint_id | UUID | False | none specified | exam_blueprints.id |
| set_count | SMALLINT | False | none specified | — |
| random_seed | BIGINT | False | none specified | — |
| status | VARCHAR(20) | False | queued | — |
| algorithm_version | VARCHAR(40) | False | none specified | — |
| shuffle_options | BOOLEAN | False | false | — |
| requested_by | UUID | False | none specified | users.id |
| operation_reference | UUID | False | none specified | — |
| input_hash | VARCHAR(64) | False | none specified | — |
| candidate_snapshot | JSONB | True | none specified | — |
| candidate_hash | VARCHAR(64) | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| cancelled_at | TIMESTAMPTZ | True | none specified | — |
| cancel_requested_at | TIMESTAMPTZ | True | none specified | — |
| solver_status | VARCHAR(30) | True | none specified | — |
| started_at | TIMESTAMPTZ | True | none specified | — |
| completed_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: set_count>0; immutable inputs

## `question_generation_inputs`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| job_id | UUID | False | none specified | question_generation_jobs.id |
| rules_snapshot | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(job_id); include locked versions/topic scope/selection rules

## `generation_excluded_exams`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| job_id | UUID | False | none specified | question_generation_jobs.id |
| exam_id | UUID | False | none specified | exams.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(job,exam)

## `question_generation_issues`
Owner: M19. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| job_id | UUID | False | none specified | question_generation_jobs.id |
| issue_type | VARCHAR(60) | False | none specified | — |
| required_count | INTEGER | True | none specified | — |
| available_count | INTEGER | True | none specified | — |
| details | TEXT | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: job diagnostic

## `question_papers`
Owner: M18. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| title | VARCHAR(200) | False | none specified | — |
| set_code | VARCHAR(20) | False | none specified | — |
| source_type | VARCHAR(20) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| duration_minutes | INTEGER | False | none specified | — |
| total_marks | NUMERIC(8,2) | False | none specified | — |
| template_version_id | UUID | False | none specified | document_templates.id |
| generation_job_id | UUID | True | none specified | question_generation_jobs.id |
| language | VARCHAR(10) | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| previous_paper_id | UUID | True | none specified | question_papers.id |
| approval_hash | VARCHAR(64) | True | none specified | — |
| render_status | VARCHAR(20) | False | pending | — |
| operation_reference | UUID | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_subject,set_code,version); approved immutable; duration>0

## `paper_sections`
Owner: M18. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| paper_id | UUID | False | none specified | question_papers.id |
| title | VARCHAR(120) | False | none specified | — |
| question_type_id | UUID | False | none specified | question_types.id |
| printed_count | INTEGER | False | none specified | — |
| answer_count | INTEGER | False | none specified | — |
| instructions | JSONB | True | none specified | — |
| answer_rule | JSONB | True | none specified | — |
| sort_order | INTEGER | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(paper,sort_order); counts valid

## `paper_questions`
Owner: M18. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| section_id | UUID | False | none specified | paper_sections.id |
| question_version_id | UUID | False | none specified | question_versions.id |
| question_number | VARCHAR(20) | False | none specified | — |
| marks | NUMERIC(8,2) | False | none specified | — |
| sort_order | INTEGER | False | none specified | — |
| is_locked | BOOLEAN | False | false | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(section,sort_order); approved version; duplicate policy checked across paper

## `paper_question_options`
Owner: M18. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| paper_question_id | UUID | False | none specified | paper_questions.id |
| question_option_id | UUID | False | none specified | question_options.id |
| display_order | INTEGER | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(paper_question,display_order); U(paper_question,question_option); same question version

## `paper_approvals`
Owner: M18. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| paper_id | UUID | False | none specified | question_papers.id |
| reviewer_id | UUID | False | none specified | users.id |
| decision | VARCHAR(20) | False | none specified | — |
| comments | TEXT | True | none specified | — |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| reviewed_hash | VARCHAR(64) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only

## `paper_artifacts`
Owner: M18. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| paper_id | UUID | False | none specified | question_papers.id |
| artifact_type | VARCHAR(30) | False | none specified | — |
| file_id | UUID | False | none specified | media_files.id |
| generated_at | TIMESTAMPTZ | False | none specified | — |
| checksum | VARCHAR(64) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private PDF/DOCX/answer key; pin approved version

## `exam_types`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(100) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name)

## `exams`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| academic_year_id | UUID | False | none specified | academic_years.id |
| exam_type_id | UUID | False | none specified | exam_types.id |
| name | VARCHAR(160) | False | none specified | — |
| start_date | DATE | False | none specified | — |
| end_date | DATE | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(year,name); end>=start

## `exam_classes`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_id | UUID | False | none specified | exams.id |
| class_id | UUID | False | none specified | classes.id |
| medium_id | UUID | False | none specified | school_mediums.id |
| group_id | UUID | True | none specified | academic_groups.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam,class,medium,group) NULLS NOT DISTINCT

## `exam_rule_profiles`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| name | VARCHAR(120) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| rules | JSONB | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,name,version); validated rules schema; approved immutable

## `exam_subjects`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_class_id | UUID | False | none specified | exam_classes.id |
| subject_id | UUID | False | none specified | subjects.id |
| full_marks | NUMERIC(8,2) | False | none specified | — |
| grading_scale_version_id | UUID | False | none specified | grading_scale_versions.id |
| rule_profile_version_id | UUID | False | none specified | exam_rule_profiles.id |
| blueprint_id | UUID | True | none specified | exam_blueprints.id |
| duration_minutes | INTEGER | False | none specified | — |
| instructions | TEXT | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_class,subject); full>0; version refs; duration>0

## `exam_components`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| component_type | VARCHAR(40) | False | none specified | — |
| full_marks | NUMERIC(8,2) | False | none specified | — |
| pass_marks | NUMERIC(8,2) | True | none specified | — |
| is_required | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_subject,component_type); 0<=pass<=full; sum full marks at approval

## `exam_schedules`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| exam_date | DATE | False | none specified | — |
| start_time | TIME | False | none specified | — |
| end_time | TIME | False | none specified | — |
| session_label | VARCHAR(40) | True | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| exam_session_id | UUID | False | none specified | exam_sessions.id |
| previous_schedule_id | UUID | True | none specified | exam_schedules.id |
| version | INTEGER | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: end>start; exam dates; candidate/room/teacher overlap checks

## `exam_candidates`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_class_id | UUID | False | none specified | exam_classes.id |
| enrollment_id | UUID | False | none specified | student_enrollments.id |
| exam_roll | VARCHAR(40) | False | none specified | — |
| eligibility_status | VARCHAR(20) | False | pending | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_class,enrollment); U(exam_class,exam_roll); validate year/class/medium/group

## `candidate_subjects`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| candidate_id | UUID | False | none specified | exam_candidates.id |
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| assessment_status | VARCHAR(20) | False | missing | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(candidate,exam_subject); same exam class; subject assigned

## `exam_duties`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_schedule_id | UUID | False | none specified | exam_schedules.id |
| teacher_id | UUID | False | none specified | teachers.id |
| classroom_id | UUID | True | none specified | classrooms.id |
| duty_type | VARCHAR(30) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(schedule,teacher,duty_type); no time clash

## `exam_paper_assignments`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| paper_id | UUID | False | none specified | question_papers.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_subject,paper); approved matching paper

## `marks`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| candidate_subject_id | UUID | False | none specified | candidate_subjects.id |
| exam_component_id | UUID | False | none specified | exam_components.id |
| obtained_marks | NUMERIC(8,2) | True | none specified | — |
| status | VARCHAR(20) | False | missing | — |
| entered_by | UUID | True | none specified | users.id |
| remarks | TEXT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(candidate_subject,component); nonnegative <= full; component match; status/value consistency

## `marks_import_batches`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_id | UUID | False | none specified | exams.id |
| file_id | UUID | False | none specified | media_files.id |
| imported_by | UUID | False | none specified | users.id |
| status | VARCHAR(20) | False | draft | — |
| error_summary | JSONB | True | none specified | — |
| operation_reference | UUID | False | none specified | — |
| preview_hash | VARCHAR(64) | True | none specified | — |
| reviewed_revision | BIGINT | True | none specified | — |
| committed_at | TIMESTAMPTZ | True | none specified | — |
| expires_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,operation_reference); preview/revalidation before atomic commit; no silent partial import; expiry policy applies to staging only.

## `marks_approvals`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| reviewer_id | UUID | False | none specified | users.id |
| decision | VARCHAR(20) | False | none specified | — |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| comments | TEXT | True | none specified | — |
| marks_snapshot_hash | VARCHAR(64) | False | none specified | — |
| reviewed_revision | BIGINT | False | none specified | — |
| marks_snapshot | JSONB | False | none specified | — |
| rule_version_snapshot | JSONB | False | none specified | — |
| hash_format_version | SMALLINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Append-only exact approved revision, immutable ordered marks snapshot, pinned rule versions and SHA-256; correction advances subject revision, invalidates pending consumers; approved history remains.

## `marks_change_history`
Owner: M20. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| mark_id | UUID | False | none specified | marks.id |
| old_value | NUMERIC(8,2) | True | none specified | — |
| new_value | NUMERIC(8,2) | True | none specified | — |
| old_status | VARCHAR(20) | False | none specified | — |
| new_status | VARCHAR(20) | False | none specified | — |
| reason | TEXT | False | none specified | — |
| changed_by | UUID | False | none specified | users.id |
| approved_by | UUID | True | none specified | users.id |
| operation_reference | UUID | False | none specified | — |
| prior_approval_id | UUID | True | none specified | marks_approvals.id |
| reviewed_revision | BIGINT | False | none specified | — |
| changed_at | TIMESTAMPTZ | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only; approved correction invalidates pending result batch

## `result_processing_batches`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_id | UUID | False | none specified | exams.id |
| exam_class_id | UUID | False | none specified | exam_classes.id |
| rule_snapshot | JSONB | False | none specified | — |
| marks_snapshot_hash | VARCHAR(64) | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| processed_by | UUID | False | none specified | users.id |
| processed_at | TIMESTAMPTZ | False | none specified | — |
| operation_reference | UUID | False | none specified | — |
| hash_format_version | SMALLINT | False | 1 | — |
| previous_batch_id | UUID | True | none specified | result_processing_batches.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: immutable approved batch; exact decimal rules

## `results`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| candidate_id | UUID | False | none specified | exam_candidates.id |
| batch_id | UUID | False | none specified | result_processing_batches.id |
| version | INTEGER | False | none specified | — |
| total_marks | NUMERIC(10,2) | True | none specified | — |
| gpa | NUMERIC(5,2) | True | none specified | — |
| result_status | VARCHAR(20) | False | none specified | — |
| rank | INTEGER | True | none specified | — |
| publication_status | VARCHAR(20) | False | draft | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(candidate_id,version); at most one current published version (publication_status=published); replace pointer/status atomically, no history rewrite; missing required marks block publication.

## `subject_results`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| result_id | UUID | False | none specified | results.id |
| candidate_subject_id | UUID | False | none specified | candidate_subjects.id |
| full_marks | NUMERIC(8,2) | False | none specified | — |
| obtained_marks | NUMERIC(8,2) | True | none specified | — |
| percentage | NUMERIC(8,4) | True | none specified | — |
| grade | VARCHAR(12) | True | none specified | — |
| grade_point | NUMERIC(5,2) | True | none specified | — |
| pass_status | VARCHAR(20) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(result,candidate_subject); same candidate; snapshot

## `result_component_snapshots`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| subject_result_id | UUID | False | none specified | subject_results.id |
| component_type | VARCHAR(40) | False | none specified | — |
| full_marks | NUMERIC(8,2) | False | none specified | — |
| obtained_marks | NUMERIC(8,2) | True | none specified | — |
| assessment_status | VARCHAR(20) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(subject_result,component_type); immutable

## `result_approvals`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | result_processing_batches.id |
| reviewer_id | UUID | False | none specified | users.id |
| decision | VARCHAR(20) | False | none specified | — |
| comments | TEXT | True | none specified | — |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: append-only

## `result_publications`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | result_processing_batches.id |
| published_by | UUID | False | none specified | users.id |
| published_at | TIMESTAMPTZ | False | none specified | — |
| status | VARCHAR(20) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: one effective publication per approved batch

## `result_revisions`
Owner: M21. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| previous_result_id | UUID | False | none specified | results.id |
| revised_result_id | UUID | False | none specified | results.id |
| reason | TEXT | False | none specified | — |
| approved_by | UUID | False | none specified | users.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(revised_result); same candidate; new version greater

## `marksheets`
Owner: M22. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| result_id | UUID | False | none specified | results.id |
| template_version_id | UUID | False | none specified | document_templates.id |
| document_no | VARCHAR(40) | False | none specified | — |
| issue_date | DATE | False | none specified | — |
| language | VARCHAR(10) | False | none specified | — |
| status | VARCHAR(20) | False | issued | — |
| generated_by | UUID | False | none specified | users.id |
| supersedes_id | UUID | True | none specified | marksheets.id |
| superseded_at | TIMESTAMPTZ | True | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| change_reason | TEXT | True | none specified | — |
| render_status | VARCHAR(20) | False | pending | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,document_no); approved result only

## `marksheet_snapshots`
Owner: M22. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| marksheet_id | UUID | False | none specified | marksheets.id |
| student_data | JSONB | False | none specified | — |
| school_data | JSONB | False | none specified | — |
| result_data | JSONB | False | none specified | — |
| template_data | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(marksheet_id); immutable

## `marksheet_artifacts`
Owner: M22. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| marksheet_id | UUID | False | none specified | marksheets.id |
| file_id | UUID | False | none specified | media_files.id |
| generated_at | TIMESTAMPTZ | False | none specified | — |
| checksum | VARCHAR(64) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private; checksum

## `admit_cards`
Owner: M23. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| candidate_id | UUID | False | none specified | exam_candidates.id |
| template_version_id | UUID | False | none specified | document_templates.id |
| document_no | VARCHAR(40) | False | none specified | — |
| issue_date | DATE | False | none specified | — |
| language | VARCHAR(10) | False | none specified | — |
| status | VARCHAR(20) | False | issued | — |
| supersedes_id | UUID | True | none specified | admit_cards.id |
| superseded_at | TIMESTAMPTZ | True | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| change_reason | TEXT | True | none specified | — |
| render_status | VARCHAR(20) | False | pending | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,document_no); eligible candidate; reissue new record

## `admit_card_snapshots`
Owner: M23. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| admit_card_id | UUID | False | none specified | admit_cards.id |
| candidate_data | JSONB | False | none specified | — |
| schedule_data | JSONB | False | none specified | — |
| school_data | JSONB | False | none specified | — |
| template_data | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(admit_card_id); immutable

## `admit_card_artifacts`
Owner: M23. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| admit_card_id | UUID | False | none specified | admit_cards.id |
| file_id | UUID | False | none specified | media_files.id |
| generated_at | TIMESTAMPTZ | False | none specified | — |
| checksum | VARCHAR(64) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private; checksum

## `room_layout_versions`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| classroom_id | UUID | False | none specified | classrooms.id |
| version | INTEGER | False | none specified | — |
| rows | SMALLINT | False | none specified | — |
| columns | SMALLINT | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(classroom,version); positive layout; approved immutable

## `room_seats`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| layout_version_id | UUID | False | none specified | room_layout_versions.id |
| row_no | SMALLINT | False | none specified | — |
| bench_no | SMALLINT | False | none specified | — |
| seat_position | SMALLINT | False | none specified | — |
| seat_label | VARCHAR(40) | False | none specified | — |
| is_available | BOOLEAN | False | true | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(layout,row,bench,position); U(layout,seat_label)

## `seat_plans`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_id | UUID | False | none specified | exams.id |
| session_reference | VARCHAR(60) | False | none specified | — |
| version | INTEGER | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| approved_by | UUID | True | none specified | users.id |
| exam_session_id | UUID | False | none specified | exam_sessions.id |
| previous_plan_id | UUID | True | none specified | seat_plans.id |
| approval_hash | VARCHAR(64) | True | none specified | — |
| published_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_id,session_reference,version) retained; U(exam_session_id,version) proposed; at most one current published plan per session revision; exact room booking, layout and candidate set; revision immutable.

## `seat_plan_schedules`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| seat_plan_id | UUID | False | none specified | seat_plans.id |
| exam_schedule_id | UUID | False | none specified | exam_schedules.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(plan,schedule); same exam; session overlap validated

## `seat_plan_rooms`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| seat_plan_id | UUID | False | none specified | seat_plans.id |
| classroom_id | UUID | False | none specified | classrooms.id |
| layout_version_id | UUID | False | none specified | room_layout_versions.id |
| room_booking_id | UUID | False | none specified | exam_room_bookings.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(plan,classroom); layout belongs to room

## `seat_assignments`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| seat_plan_id | UUID | False | none specified | seat_plans.id |
| seat_plan_room_id | UUID | False | none specified | seat_plan_rooms.id |
| candidate_id | UUID | False | none specified | exam_candidates.id |
| room_seat_id | UUID | False | none specified | room_seats.id |
| is_locked | BOOLEAN | False | false | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(plan,candidate); U(plan_room,room_seat); room/layout/session consistency

## `seat_plan_generation_jobs`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| seat_plan_id | UUID | False | none specified | seat_plans.id |
| rule_snapshot | JSONB | False | none specified | — |
| status | VARCHAR(20) | False | queued | — |
| error_summary | JSONB | True | none specified | — |
| operation_reference | UUID | False | none specified | — |
| input_hash | VARCHAR(64) | False | none specified | — |
| candidate_snapshot | JSONB | True | none specified | — |
| candidate_hash | VARCHAR(64) | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| cancelled_at | TIMESTAMPTZ | True | none specified | — |
| cancel_requested_at | TIMESTAMPTZ | True | none specified | — |
| solver_status | VARCHAR(30) | True | none specified | — |
| algorithm_version | VARCHAR(40) | False | none specified | — |
| started_at | TIMESTAMPTZ | True | none specified | — |
| completed_at | TIMESTAMPTZ | True | none specified | — |
| requested_by | UUID | False | none specified | users.id |
| input_snapshot | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: validated rules; job idempotent

## `seat_plan_artifacts`
Owner: M24. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| seat_plan_id | UUID | False | none specified | seat_plans.id |
| artifact_type | VARCHAR(30) | False | none specified | — |
| file_id | UUID | False | none specified | media_files.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: private or explicitly published minimal projection

## `promotion_batches`
Owner: M27. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| source_year_id | UUID | False | none specified | academic_years.id |
| target_year_id | UUID | False | none specified | academic_years.id |
| result_batch_id | UUID | True | none specified | result_processing_batches.id |
| status | VARCHAR(20) | False | draft | — |
| approved_by | UUID | True | none specified | users.id |
| effective_date | DATE | False | none specified | — |
| revision | BIGINT | False | 1 | — |
| operation_reference | UUID | False | none specified | — |
| plan_fingerprint | VARCHAR(128) | True | none specified | — |
| approved_at | TIMESTAMPTZ | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,operation_reference); source!=target and target later; exact preview hash, reviewed revision, capacity/roll/subjects under M06 locks; no automatic active year switch.

## `promotion_class_mappings`
Owner: M27. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | promotion_batches.id |
| source_class_id | UUID | False | none specified | classes.id |
| target_class_id | UUID | True | none specified | classes.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(batch,source_class); target nullable for graduation

## `promotion_records`
Owner: M27. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | promotion_batches.id |
| student_id | UUID | False | none specified | students.id |
| old_enrollment_id | UUID | False | none specified | student_enrollments.id |
| new_enrollment_id | UUID | True | none specified | student_enrollments.id |
| decision | VARCHAR(20) | False | none specified | — |
| reason | TEXT | True | none specified | — |
| target_class_section_id | UUID | True | none specified | class_sections.id |
| target_roll | INTEGER | True | none specified | — |
| operation_receipt_id | UUID | True | none specified | student_operation_receipts.id |
| target_optional_subject_id | UUID | True | none specified | class_subjects.id |
| supersedes_record_id | UUID | True | none specified | promotion_records.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(batch,student); partial U(new_enrollment) where not null; one effective target enrollment; graduation no enrollment

## `promotion_roll_rules`
Owner: M27. Table status: BASELINE_CANDIDATE_REVIEW_REQUIRED

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | promotion_batches.id |
| rule_type | VARCHAR(40) | False | none specified | — |
| configuration | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(batch); deterministic approved order

## `teacher_medium_eligibilities`
Owner: M07. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| teacher_id | UUID | False | none specified | teachers.id |
| medium_id | UUID | False | none specified | school_mediums.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school/teacher/medium; eligibility alone does not grant assignment or permission.

## `cms_testimonials`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| content_item_id | UUID | False | none specified | cms_content_items.id |
| name | VARCHAR(200) | False | none specified | — |
| public_identity | VARCHAR(150) | True | none specified | — |
| photo_id | UUID | True | none specified | media_files.id |
| testimonial | TEXT | False | none specified | — |
| consent_given | BOOLEAN | False | false | — |
| consent_recorded_at | TIMESTAMPTZ | True | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Consent evidence and withdrawal policy; stable item identity; exact constraints pending.; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_faqs`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| content_item_id | UUID | False | none specified | cms_content_items.id |
| question | VARCHAR(500) | False | none specified | — |
| answer | JSONB | False | none specified | — |
| sort_order | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Typed row linked to content identity.; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_events`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| content_item_id | UUID | False | none specified | cms_content_items.id |
| title | VARCHAR(200) | False | none specified | — |
| description | JSONB | False | none specified | — |
| event_date | DATE | True | none specified | — |
| cover_image_id | UUID | True | none specified | media_files.id |
| sort_order | INTEGER | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Typed row linked to content identity; not external scheduling.; U(content_item_id); type matches central item; typed status is derived/legacy projection, no independent publish authority.

## `cms_content_items`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| content_type | VARCHAR(40) | False | none specified | — |
| draft_version_id | UUID | True | none specified | cms_content_versions.id |
| published_version_id | UUID | True | none specified | cms_content_versions.id |
| publication_status | VARCHAR(20) | False | draft | — |
| created_by | UUID | False | none specified | users.id |
| published_expires_at | TIMESTAMPTZ | True | none specified | — |
| published_at | TIMESTAMPTZ | True | none specified | — |
| revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Single authoritative publication state; pointer belongs to same item/school. Common id, school, timestamps apply; source explicitly requires created_by.

## `cms_content_versions`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| content_item_id | UUID | False | none specified | cms_content_items.id |
| version_number | INTEGER | False | none specified | — |
| content_snapshot | JSONB | False | none specified | — |
| created_by | UUID | False | none specified | users.id |
| change_summary | TEXT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique item/version; published snapshots immutable; exact constraint migration pending.

## `cms_publication_schedules`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| content_item_id | UUID | False | none specified | cms_content_items.id |
| version_id | UUID | False | none specified | cms_content_versions.id |
| scheduled_at | TIMESTAMPTZ | False | none specified | — |
| expires_at | TIMESTAMPTZ | True | none specified | — |
| scheduled_by | UUID | False | none specified | users.id |
| execution_status | VARCHAR(20) | False | pending | — |
| executed_at | TIMESTAMPTZ | True | none specified | — |
| failure_reason | TEXT | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Same item/version/school; idempotent retry; stale schedule rejected.

## `cms_version_media_refs`
Owner: M02. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| version_id | UUID | False | none specified | cms_content_versions.id |
| media_file_id | UUID | False | none specified | media_files.id |
| reference_role | VARCHAR(50) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Usage link alone not authorization; preserve referenced media.

## `grading_default_assignments`
Owner: M04. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| class_id | UUID | False | none specified | classes.id |
| scale_version_id | UUID | False | none specified | grading_scale_versions.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school/class; approved applicable scale; medium/group-specific assignment not approved.

## `document_template_families`
Owner: M04. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| document_type | VARCHAR(30) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Stable family/type; one-to-many versions.

## `configuration_change_requests`
Owner: M04. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| category | VARCHAR(40) | False | none specified | — |
| target_entity_type | VARCHAR(80) | False | none specified | — |
| target_entity_id | UUID | True | none specified | — |
| base_version_id | UUID | True | none specified | configuration_versions.id |
| proposed_changes | JSONB | False | none specified | — |
| payload_hash | VARCHAR(64) | False | none specified | — |
| revision_number | INTEGER | False | 1 | — |
| status | VARCHAR(20) | False | draft | — |
| submitted_by | UUID | True | none specified | users.id |
| submitted_at | TIMESTAMPTZ | True | none specified | — |
| approved_by | UUID | True | none specified | users.id |
| approved_at | TIMESTAMPTZ | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Typed changes; exact approved revision/hash; stale base blocks apply.

## `configuration_change_actions`
Owner: M04. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| change_request_id | UUID | False | none specified | configuration_change_requests.id |
| revision_number | INTEGER | False | none specified | — |
| action | VARCHAR(30) | False | none specified | — |
| from_status | VARCHAR(20) | True | none specified | — |
| to_status | VARCHAR(20) | True | none specified | — |
| actor_id | UUID | True | none specified | users.id |
| remarks | TEXT | True | none specified | — |
| action_at | TIMESTAMPTZ | False | none specified | — |
| payload_hash | VARCHAR(64) | False | none specified | — |
| revision_snapshot | JSONB | True | none specified | — |
| outcome | VARCHAR(20) | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Append-only; prior revisions protected; separate critical_events.

## `event_outbox`
Owner: Shared infrastructure. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| event_type | VARCHAR(100) | False | none specified | — |
| schema_version | INTEGER | False | none specified | — |
| source_module | VARCHAR(12) | False | none specified | — |
| entity_type | VARCHAR(80) | False | none specified | — |
| entity_id | UUID | False | none specified | — |
| configuration_version | INTEGER | True | none specified | — |
| academic_scope | JSONB | True | none specified | — |
| changed_fields | JSONB | False | none specified | — |
| actor_id | UUID | True | none specified | users.id |
| occurred_at | TIMESTAMPTZ | False | none specified | — |
| correlation_id | UUID | False | none specified | — |
| change_reference | UUID | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: id=event_id; school_id=institution_id; immutable 14-field envelope; atomic source+audit+outbox; no secret payload.

## `event_deliveries`
Owner: Shared infrastructure. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| event_id | UUID | False | none specified | event_outbox.id |
| consumer_code | VARCHAR(100) | False | none specified | — |
| status | VARCHAR(20) | False | none specified | — |
| attempt_count | INTEGER | False | 0 | — |
| next_retry_at | TIMESTAMPTZ | True | none specified | — |
| lease_token | UUID | True | none specified | — |
| lease_until | TIMESTAMPTZ | True | none specified | — |
| processed_at | TIMESTAMPTZ | True | none specified | — |
| last_error_code | VARCHAR(100) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique event/consumer; retry/lease guard; at-least-once delivery, idempotent effects.

## `user_grant_scopes`
Owner: M05. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_role_id | UUID | False | none specified | user_roles.id |
| role_permission_id | UUID | False | none specified | role_permissions.id |
| role_id | UUID | False | none specified | roles.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| class_subject_id | UUID | True | none specified | class_subjects.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Same school/role composite integrity; exact tuple; NULL only for class-section action; derived views not grant authority.

## `school_security_policies`
Owner: M05. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| mfa_policy | JSONB | False | none specified | — |
| self_approval_policy | JSONB | False | deny | — |
| authorization_revision | BIGINT | False | 1 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school; revision increments atomically; no bypass of mandatory MFA/independent review.

## `authentication_challenges`
Owner: M05. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| user_id | UUID | False | none specified | users.id |
| context_hash | VARCHAR(128) | False | none specified | — |
| purpose | VARCHAR(32) | False | none specified | — |
| stage | VARCHAR(32) | False | none specified | — |
| authorization_revision | BIGINT | False | none specified | — |
| primary_verified_at | TIMESTAMPTZ | True | none specified | — |
| expires_at | TIMESTAMPTZ | False | none specified | — |
| mfa_expires_at | TIMESTAMPTZ | True | none specified | — |
| consumed_at | TIMESTAMPTZ | True | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Single-use guarded context; expiry and revision validation; no raw token.

## `mfa_recovery_codes`
Owner: M05. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| credential_id | UUID | False | none specified | mfa_credentials.id |
| code_hash | VARCHAR(255) | False | none specified | — |
| used_at | TIMESTAMPTZ | True | none specified | — |
| revoked_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Single-use; revoke with credential.

## `account_provisioning_requests`
Owner: M05. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| source_module | VARCHAR(12) | False | none specified | — |
| conversion_reference | UUID | False | none specified | — |
| student_id | UUID | False | none specified | students.id |
| user_id | UUID | True | none specified | users.id |
| status | VARCHAR(20) | False | pending | — |
| completed_at | TIMESTAMPTZ | True | none specified | — |
| last_error_code | VARCHAR(60) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school/canonical source/conversion; student-specific, not staff; actual outcome only.

## `student_code_sequences`
Owner: M06. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| last_allocated | NUMERIC(37,0) | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school; atomic monotonic allocation.

## `student_roll_reservations`
Owner: M06. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| class_section_id | UUID | False | none specified | class_sections.id |
| student_id | UUID | False | none specified | students.id |
| roll_no | INTEGER | False | none specified | — |
| reserved_at | TIMESTAMPTZ | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school/class-section/roll; durable roll ownership, not admission seat hold.

## `student_identity_reviews`
Owner: M06. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| operation_reference | UUID | False | none specified | — |
| source_module | VARCHAR(12) | False | none specified | — |
| candidate_student_id | UUID | True | none specified | students.id |
| resolved_student_id | UUID | True | none specified | students.id |
| match_type | VARCHAR(30) | False | none specified | — |
| decision | VARCHAR(30) | False | pending | — |
| review_reason | VARCHAR(1000) | True | none specified | — |
| evidence_file_id | UUID | True | none specified | media_files.id |
| input_fingerprint | VARCHAR(128) | False | none specified | — |
| reviewed_by | UUID | True | none specified | users.id |
| reviewed_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Identity reviewed before merge/reuse; protected fingerprint/evidence.

## `student_import_batches`
Owner: M06. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| source_file_id | UUID | True | none specified | media_files.id |
| template_version | VARCHAR(40) | False | none specified | — |
| status | VARCHAR(20) | False | uploaded | — |
| revision | BIGINT | False | 1 | — |
| total_rows | INTEGER | True | none specified | — |
| validation_fingerprint | VARCHAR(128) | True | none specified | — |
| expires_at | TIMESTAMPTZ | False | none specified | — |
| committed_at | TIMESTAMPTZ | True | none specified | — |
| confirmed_by | UUID | True | none specified | users.id |
| safe_result_summary | JSONB | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Preview/fingerprint and atomic commit; protected staging.

## `student_import_rows`
Owner: M06. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | student_import_batches.id |
| source_row_no | INTEGER | False | none specified | — |
| staged_data | JSONB | True | none specified | — |
| validation_state | VARCHAR(20) | False | none specified | — |
| validation_findings | JSONB | True | none specified | — |
| identity_review_id | UUID | True | none specified | student_identity_reviews.id |
| committed_student_id | UUID | True | none specified | students.id |
| committed_enrollment_id | UUID | True | none specified | student_enrollments.id |
| committed_outcome | VARCHAR(30) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique batch/row; no silent partial import.

## `student_operation_receipts`
Owner: M06. Table status: APPROVED_LOGICAL_ADDITION_DDL_PENDING

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| source_module | VARCHAR(12) | False | none specified | — |
| operation_type | VARCHAR(40) | False | none specified | — |
| operation_reference | UUID | False | none specified | — |
| request_fingerprint | VARCHAR(128) | False | none specified | — |
| student_id | UUID | True | none specified | students.id |
| enrollment_id | UUID | True | none specified | student_enrollments.id |
| committed_at | TIMESTAMPTZ | False | none specified | — |
| safe_result_summary | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Unique school/source/type/reference; exact replay returns recorded authorized outcome.

## `staff_code_sequences`
Owner: M09/shared staff. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| last_allocated | NUMERIC(36,0) | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id); >=0; prefix STF- leaves 36 digits; sequence overflow fails; legacy collision scan

## `staff_identity_reviews`
Owner: M09/shared staff. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| operation_reference | UUID | False | none specified | — |
| candidate_staff_id | UUID | True | none specified | staff.id |
| resolved_staff_id | UUID | True | none specified | staff.id |
| decision | VARCHAR(30) | False | pending | — |
| input_fingerprint | VARCHAR(128) | False | none specified | — |
| reason | VARCHAR(1000) | True | none specified | — |
| evidence_file_id | UUID | True | none specified | media_files.id |
| reviewed_by | UUID | True | none specified | users.id |
| reviewed_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Tenant-safe refs; unique operation/reference/candidate as applicable; decision and actor/time coherent; protected fingerprint/evidence; no NID copied

## `staff_operation_receipts`
Owner: M09/shared staff. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| operation_reference | UUID | False | none specified | — |
| operation_type | VARCHAR(40) | False | none specified | — |
| request_fingerprint | VARCHAR(128) | False | none specified | — |
| staff_id | UUID | False | none specified | staff.id |
| committed_at | TIMESTAMPTZ | False | none specified | — |
| safe_result_summary | JSONB | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,operation_type,operation_reference); committed success only; changed fingerprint conflict

## `teacher_workload_policies`
Owner: M07. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| teacher_id | UUID | False | none specified | teachers.id |
| academic_year_id | UUID | False | none specified | academic_years.id |
| max_daily_periods | SMALLINT | True | none specified | — |
| max_weekly_periods | SMALLINT | True | none specified | — |
| effective_from | DATE | False | none specified | — |
| effective_to | DATE | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Positive when set; daily<=weekly when both; nonoverlap teacher/year; teachers limits current projection, history resolver authoritative

## `hr_workflow_requests`
Owner: M09/shared staff. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| staff_id | UUID | False | none specified | staff.id |
| operation_reference | UUID | False | none specified | — |
| operation_type | VARCHAR(40) | False | none specified | — |
| request_payload | JSONB | False | none specified | — |
| request_fingerprint | VARCHAR(128) | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| revision | BIGINT | False | 1 | — |
| reviewed_by | UUID | True | none specified | users.id |
| approved_by | UUID | True | none specified | users.id |
| approved_at | TIMESTAMPTZ | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| effective_date | DATE | True | none specified | — |
| result_event_id | UUID | True | none specified | staff_service_events.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,operation_reference); approval/apply guards; typed allowlisted payload, no raw secret; apply idempotent; only actual committed service event

## `leave_decisions`
Owner: M09/shared staff. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | leave_applications.id |
| operation_reference | UUID | False | none specified | — |
| old_status | VARCHAR(20) | False | none specified | — |
| new_status | VARCHAR(20) | False | none specified | — |
| decided_by | UUID | False | none specified | users.id |
| decided_at | TIMESTAMPTZ | False | none specified | — |
| reason | TEXT | True | none specified | — |
| counted_days | NUMERIC(7,2) | True | none specified | — |
| prior_decision_id | UUID | True | none specified | leave_decisions.id |
| reviewed_revision | BIGINT | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Append-only, U(school_id,operation_reference); same app predecessor; cancellation/reversal restore at most once; entitlement locked

## `admission_code_sequences`
Owner: M10/M11 (M10 canonical workflow). Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| last_allocated | NUMERIC(36,0) | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id); ADM- minimum six digits, max40; atomic; no reuse

## `admission_reviews`
Owner: M10/M11 (M10 canonical workflow). Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| review_type | VARCHAR(30) | False | none specified | — |
| document_id | UUID | True | none specified | admission_documents.id |
| candidate_student_id | UUID | True | none specified | students.id |
| candidate_application_id | UUID | True | none specified | admission_applications.id |
| decision | VARCHAR(30) | False | none specified | — |
| reviewed_revision | BIGINT | False | none specified | — |
| input_fingerprint | VARCHAR(128) | False | none specified | — |
| reason | VARCHAR(1000) | True | none specified | — |
| evidence_file_id | UUID | True | none specified | media_files.id |
| reviewed_by | UUID | False | none specified | users.id |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Append-only per exact app revision; same-school refs; document same app; match not auto merge; current valid review required

## `admission_placement_plans`
Owner: M10/M11 (M10 canonical workflow). Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| reviewed_revision | BIGINT | False | none specified | — |
| class_section_id | UUID | False | none specified | class_sections.id |
| optional_class_subject_id | UUID | True | none specified | class_subjects.id |
| roll_mode | VARCHAR(12) | False | none specified | — |
| proposed_roll | INTEGER | True | none specified | — |
| effective_from | DATE | False | none specified | — |
| admission_date | DATE | False | none specified | — |
| fingerprint | VARCHAR(128) | False | none specified | — |
| reviewed_by | UUID | False | none specified | users.id |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(application_id,reviewed_revision,fingerprint); valid M12 context; approved exact revision; provisional only; no duplicate enrollment

## `admission_seat_reservations`
Owner: M10/M11 (M10 canonical workflow). Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| session_id | UUID | False | none specified | admission_sessions.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| placement_plan_id | UUID | False | none specified | admission_placement_plans.id |
| reviewed_revision | BIGINT | False | none specified | — |
| status | VARCHAR(20) | False | held | — |
| expires_at | TIMESTAMPTZ | False | none specified | — |
| consumed_at | TIMESTAMPTZ | True | none specified | — |
| released_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: At most one stored held row per application; expired row marked before replacement; live expiry DB clock; session/plan/year match; quota/capacity guard; consumed once

## `admission_public_submission_evidence`
Owner: M10/M11 (M10 canonical workflow). Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| application_id | UUID | False | none specified | admission_applications.id |
| application_revision | BIGINT | False | none specified | — |
| declaration_version_ref | VARCHAR(80) | False | none specified | — |
| accepted_at | TIMESTAMPTZ | False | none specified | — |
| request_fingerprint | VARCHAR(128) | False | none specified | — |
| operation_reference | UUID | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(app,revision); unique operation; append only; normalize against existing audit/receipt first

## `curriculum_syllabus_reviews`
Owner: M13. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| entity_kind | VARCHAR(20) | False | none specified | — |
| curriculum_id | UUID | True | none specified | curricula.id |
| syllabus_id | UUID | True | none specified | syllabuses.id |
| reviewed_revision | BIGINT | False | none specified | — |
| fingerprint | VARCHAR(128) | False | none specified | — |
| decision | VARCHAR(30) | False | none specified | — |
| reason | VARCHAR(1000) | True | none specified | — |
| reviewed_by | UUID | False | none specified | users.id |
| reviewed_at | TIMESTAMPTZ | False | none specified | — |
| operation_ref | UUID | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: Exactly one entity reference; append only; U(school_id,operation_ref); reuse shared approval if sufficient

## `routine_version_scopes`
Owner: M14. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| routine_version_id | UUID | False | none specified | routine_versions.id |
| class_section_id | UUID | False | none specified | class_sections.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(routine_version_id,class_section_id); same school/year; exact coverage; publish overlap validation across effective dates.

## `exam_sessions`
Owner: M20. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_id | UUID | False | none specified | exams.id |
| session_key | UUID | False | none specified | — |
| version | INTEGER | False | none specified | — |
| previous_session_id | UUID | True | none specified | exam_sessions.id |
| exam_date | DATE | False | none specified | — |
| start_time | TIME | False | none specified | — |
| end_time | TIME | False | none specified | — |
| status | VARCHAR(20) | False | draft | — |
| approved_by | UUID | True | none specified | users.id |
| published_at | TIMESTAMPTZ | True | none specified | — |
| approval_hash | VARCHAR(64) | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_id,session_key,version); one current published per series; end>start, date within exam; immutable published content, previous same exam/key.

## `exam_schedule_jobs`
Owner: M20. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_id | UUID | False | none specified | exams.id |
| requested_by | UUID | False | none specified | users.id |
| operation_reference | UUID | False | none specified | — |
| input_snapshot | JSONB | False | none specified | — |
| input_hash | VARCHAR(64) | False | none specified | — |
| algorithm_version | VARCHAR(40) | False | none specified | — |
| status | VARCHAR(20) | False | queued | — |
| solver_status | VARCHAR(30) | True | none specified | — |
| candidate_snapshot | JSONB | True | none specified | — |
| candidate_hash | VARCHAR(64) | True | none specified | — |
| issues | JSONB | True | none specified | — |
| started_at | TIMESTAMPTZ | True | none specified | — |
| completed_at | TIMESTAMPTZ | True | none specified | — |
| applied_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,operation_reference); immutable inputs; feasible/unknown/infeasible distinct; commit exact candidate once via M20 owner.

## `exam_room_bookings`
Owner: M20. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| exam_session_id | UUID | False | none specified | exam_sessions.id |
| classroom_id | UUID | False | none specified | classrooms.id |
| status | VARCHAR(20) | False | draft | — |
| released_at | TIMESTAMPTZ | True | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(exam_session_id,classroom_id); effective published reservation conflicts by actual local interval across all exams, not just session ID; M24 consumes same booking.

## `exam_eligibility_decisions`
Owner: M20. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| candidate_id | UUID | False | none specified | exam_candidates.id |
| reviewed_revision | BIGINT | False | none specified | — |
| decision | VARCHAR(20) | False | none specified | — |
| reason | TEXT | True | none specified | — |
| rule_snapshot | JSONB | False | none specified | — |
| decided_by | UUID | False | none specified | users.id |
| decided_at | TIMESTAMPTZ | False | none specified | — |
| operation_reference | UUID | False | none specified | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id,operation_reference); immutable decision; current candidate eligibility projection updated atomically; exact school/class/subject context.

## `result_batch_mark_approvals`
Owner: M21. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| batch_id | UUID | False | none specified | result_processing_batches.id |
| marks_approval_id | UUID | False | none specified | marks_approvals.id |
| exam_subject_id | UUID | False | none specified | exam_subjects.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(batch_id,exam_subject_id); approval belongs to subject, same exam/class; required complete exact approval set; immutable after approval.

## `document_number_sequences`
Owner: M04. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| last_allocated | NUMERIC(36,0) | False | 0 | — |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |

Constraint source: U(school_id); monotonic school-wide counter, positive new allocation; no reuse; prefix strategy subject to existing approved format and owner review; legacy collision scan.

## `document_issue_receipts`
Owner: M04 shared infrastructure; owner issue M16/M22/M23. Table status: R2_PROPOSAL_PENDING_OWNER

| Column | Type | Nullable candidate | Default candidate | FK target |
|---|---|---|---|---|
| operation_reference | UUID | False | none specified | — |
| item_key | UUID | False | none specified | — |
| request_fingerprint | VARCHAR(128) | False | none specified | — |
| id_card_id | UUID | True | none specified | issued_id_cards.id |
| marksheet_id | UUID | True | none specified | marksheets.id |
| admit_card_id | UUID | True | none specified | admit_cards.id |
| committed_at | TIMESTAMPTZ | False | none specified | — |
| issued_by | UUID | False | none specified | users.id |
| id | UUID | False | application UUID | — |
| created_at | TIMESTAMPTZ | False | now() | — |
| updated_at | TIMESTAMPTZ | False | now() | — |
| school_id | UUID | False | none specified | schools.id |
| document_no | VARCHAR(40) | False | none specified | — |

Constraint source: U(school_id,operation_reference,item_key); exactly one typed issue ref, same school; same request returns same record; different fingerprint conflict; no duplicate document on render retry.
