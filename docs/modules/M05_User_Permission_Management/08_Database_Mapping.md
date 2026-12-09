# M05 — User & Permission Management: Database Mapping
- M05-08 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ২১টি Database Object Design (১৯টি Physical Table Design ও ২টি Derived View), নতুন ৫টি Table, ২৫টি Additional Column, ৩টি Column Definition Change, Grant-specific Academic Scope ও Legacy Scope Views, ৭১টি Input/Control Mapping, ৫২টি Output Mapping, ২৮টি Database Constraint, ১৮টি Index Candidate, ৩০টি Database Rule, ৩৪টি Acceptance Test, ১২টি Dependency Decision, ERD, Atomic Transaction, Authorization Revision, Shared Audit/Event Infrastructure, Migration Sequence এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-08 Documentation Push করে যাচাই করো। এরপর M05-09 UI/UX Wireframe-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Business rules](06_Business_Rules.md), [Integration](07_Module_Integration.md), [M04 DB](../M04_School_Configuration/08_Database_Mapping.md).
- Approved overlay: 13 baseline designs reviewed; 11 physical retained, 2 converted to derived read-only views; 5 new physical designs and 3 reused shared tables = 19 physical + 2 views = 21 objects. 25 added columns on existing tables, 3 definition changes, 71 inputs (18+23+16+14), 52 outputs, 28 constraints, 18 index candidates, 30 DB rules, 34 tests, 12 dependency decisions. No live database or migration. Where explicitly approved this design supersedes earlier master draft; retain historical documents.

## Common standards
Physical tables UUID PK; school_id UUID FK schools except global permissions. created_at/updated_at TIMESTAMPTZ; nullable created_by/updated_by where applicable; append-only history immutable. Tenant-safe (school_id,id) composite targets/FK or equivalent DB-enforced isolation; no inappropriate cascade delete of historical references. Views do not have independent PK/storage. Shared source masters not counted as new objects.

## Database object register and column designs
| ID | Object | Decision | Columns beyond common metadata |
|---|---|---|---|
| UP-DB-001 | users | Retain + extend | username VARCHAR(150) required; password_hash VARCHAR(255) required; email VARCHAR(254) NULL; mobile VARCHAR(32) NULL; is_active BOOLEAN default false; last_login TIMESTAMPTZ NULL; force_password_change BOOLEAN default true; password_changed_at TIMESTAMPTZ NULL; new user_type VARCHAR(20) required, activated_at TIMESTAMPTZ NULL, email_verified_at TIMESTAMPTZ NULL, mfa_required BOOLEAN default false |
| UP-DB-002 | user_profiles | Retain | user_id UUID FK users unique; student_id UUID FK students NULL; staff_id UUID FK staff NULL; display_name VARCHAR(200) conditional; source name for linked profile, required unlinked; exclusive profile type, partial unique student/staff |
| UP-DB-003 | roles | Retain + extend | name VARCHAR(100) required; description TEXT NULL; new retired_at TIMESTAMPTZ NULL; stable ID, unique school/name; retire only after dependency checks |
| UP-DB-004 | permissions | Global + extend | module_code VARCHAR(12), action_code VARCHAR(60) required; description TEXT NULL; new scope_kind VARCHAR(24) required, requires_privileged_mfa BOOLEAN default false, is_enabled BOOLEAN default true; unique module/action, no school_id; seeded registry |
| UP-DB-005 | user_roles | Retain | user_id UUID FK users; role_id UUID FK roles; unique school/user/role |
| UP-DB-006 | role_permissions | Retain + extend | role_id UUID FK roles; permission_id UUID FK permissions; new can_delegate BOOLEAN default false; unique school/role/permission |
| UP-DB-007 | user_class_scopes | Derived view | Distinct user and class_section references from user_grant_scopes joined to user_roles; no independent permission grant |
| UP-DB-008 | user_subject_scopes | Derived view | Distinct user and subject references from user_grant_scopes joined to user_roles and class_subjects; no independent permission grant |
| UP-DB-009 | login_events | Retain + extend | user_id UUID FK users NULL; event_type VARCHAR(40), occurred_at TIMESTAMPTZ, outcome VARCHAR(20) required; new ip_address INET NULL, reason_code VARCHAR(60) NULL; append-only |
| UP-DB-010 | user_sessions | Retain + extend | user_id UUID FK users; session_key_hash VARCHAR(128) unique; expires_at TIMESTAMPTZ required; revoked_at TIMESTAMPTZ NULL; new authenticated_at TIMESTAMPTZ required, last_activity_at TIMESTAMPTZ required, mfa_verified_at TIMESTAMPTZ NULL, last_reverified_at TIMESTAMPTZ NULL, verified_security_revision BIGINT NULL, mfa_credential_id UUID FK mfa_credentials NULL, device_label VARCHAR(120) NULL, browser_label VARCHAR(120) NULL |
| UP-DB-011 | password_reset_tokens | Retain + extend | user_id UUID FK users; token_hash VARCHAR(128) unique; expires_at TIMESTAMPTZ required; used_at TIMESTAMPTZ NULL; new purpose VARCHAR(24) required, revoked_at TIMESTAMPTZ NULL, destination_digest VARCHAR(128) NULL |
| UP-DB-012 | mfa_credentials | Retain + extend | user_id UUID FK users; credential_reference VARCHAR(255) protected reference; status VARCHAR(20) default pending; new last_accepted_step BIGINT NULL, verified_at TIMESTAMPTZ NULL, revoked_at TIMESTAMPTZ NULL |
| UP-DB-013 | user_preferences | Retain | user_id UUID FK users unique; language VARCHAR(10) NULL default NULL; display_preferences JSONB NULL |
| UP-DB-014 | user_grant_scopes | New | user_role_id UUID FK user_roles; role_permission_id UUID FK role_permissions; role_id UUID same-role integrity reference; class_section_id UUID FK class_sections; class_subject_id UUID conditional FK class_subjects |
| UP-DB-015 | school_security_policies | New | mfa_policy JSONB required validated; self_approval_policy JSONB required default deny; authorization_revision BIGINT required default 1; unique school |
| UP-DB-016 | authentication_challenges | New | user_id UUID FK users; context_hash VARCHAR(128) unique required; purpose VARCHAR(32), stage VARCHAR(32), authorization_revision BIGINT required; primary_verified_at TIMESTAMPTZ NULL; expires_at TIMESTAMPTZ required; mfa_expires_at, consumed_at, revoked_at TIMESTAMPTZ NULL |
| UP-DB-017 | mfa_recovery_codes | New | credential_id UUID FK mfa_credentials; code_hash VARCHAR(255) required protected hash; used_at TIMESTAMPTZ NULL; revoked_at TIMESTAMPTZ NULL |
| UP-DB-018 | account_provisioning_requests | New | source_module VARCHAR(12) registered; conversion_reference UUID canonical; student_id UUID FK students; user_id UUID FK users NULL; status VARCHAR(20) default pending; completed_at TIMESTAMPTZ NULL; last_error_code VARCHAR(60) NULL; unique school/canonical source/conversion |
| UP-DB-019 | critical_events | Shared existing | actor_id UUID FK users NULL; module_code VARCHAR(12), action VARCHAR(60), object_type VARCHAR(80), object_id UUID, occurred_at TIMESTAMPTZ required; change_summary JSONB NULL; append-only, structured safe summary |
| UP-DB-020 | event_outbox | Shared SC-DB-021 | Reuse approved M04-08 schema and 14-field envelope; no new column |
| UP-DB-021 | event_deliveries | Shared SC-DB-022 | Reuse approved M04-08 schema, event/consumer unique, retry/lease/idempotency; no new column |

## Account, role, grant and scope semantics
user_type student/staff/unlinked_admin is identity only, no privilege. is_active false + activated_at NULL = pending activation counted inactive; false + timestamp = deactivated; true + timestamp = administratively active; true + NULL invalid. Django unusable password before secure activation; authorized temporary password sets activation and force-change. Email verification invalidated on email change; no raw credential. One user profile per account, same-school exclusive matching student/staff link, authoritative names; unlinked display_name required. Role retirement after dependency check, no new assignment or effective grant; rename stable UUID.
permissions.scope_kind = school/class_section/class_subject/own_profile/owner_object; registered action classification and privileged MFA baseline from approved registry, not editable arbitrary action. can_delegate not sufficient alone: explicit grant-management authority, same complete scope, no self-escalation. Exact registry/delegation matrix STEP 00.07.
user_grant_scopes pairs user_roles and role_permissions using same school/role composite FK targets; class_section required for scoped grant; class_subject NULL only for class_section action, required for class_subject action. Unique tuple including NULL handling. class_sections already contains year/class/section/shift/medium/group; class_subjects contains year/class/medium/group/subject. Match applicable context; actual effective teacher_assignments validated when required. No independent class and subject Cartesian product or unrelated role grant composition. school/own_profile/owner_object do not need academic scope row; owning module object validation. Views UP-DB-007/008 derived summary only, never authorization source. No physical table drop now. Example VI-A Mathematics and VII-B English, not crossed pairs. UP-X-023 scoped role grant reference (user_role_id + role_permission_id) in P09-S04 / MD-008; required for scoped assignment, same-role and school validation. No new page/dialog.

## Security storage and policy
login_events unknown user NULL, trusted proxy IP only if reliable, safe reason code, privacy retention pending. Framework sessions integrated with safe UUID management record, not raw key. 30 min idle, 12h absolute from authenticated_at; meaningful activity only; rotation does not extend original absolute lifetime improperly. Revocation/current account/current authorization always enforced. verified_security_revision is not grant; re-verification current revision, same user MFA reference. Device/browser metadata only reliable, otherwise N/A. Password reset/activation/email_verification token purposes distinct, expiry/single-use/target-bound, token hashes only; destination_digest keyed binding where applicable. Reset 30 min, activation 24h; email verification expiry/delivery pending. Invalidate old email verification and same-purpose obsolete tokens. TOTP 6 digits/30s, at most one adjacent step tolerance; pending/active/revoked credential, active only after verified; atomic monotonic last_accepted_step replay guard; protected encrypted reference and key management Phase 01. Recovery codes single-use, revoke on credential replace/revoke; count/generation/delivery later. No raw secrets in ordinary UI, audit/log/report. Personal language NULL inherits M04; allowlisted preferences only, no theme changes.
school_security_policies one per school; validated MFA and self-approval policy, mandatory capability baseline cannot be disabled; independent review cannot be bypassed. Monotonic positive school-level authorization_revision; distinct from M04 configuration version. Every effective authorization-affecting change updates it atomically; initial 1. authentication_challenges restricted context only, max 10 min, MFA window max 5 min within context; hashed unique context, stage/purpose/expiry/revision validation, atomic consume/revoke; no full session until mandatory steps complete. No challenge lifetime extension to bypass limit. Rate limit shared atomic counter/cache mechanism Phase 01, fail securely when unavailable. Preserve approved 5 failures/15 min throttle, 5 min critical re-verification, verified email or identity-verified authorized admin recovery; no master password.
account_provisioning_requests pending/succeeded/failed; canonical source+conversion identity shared M10/M11, unique student profile link protects even different requests. Success and account creation atomic as applicable, revalidate current profile/authority on retry, reuse valid prior result; no false success. Final conversion boundary M06/M10/M11. Promotion retains account.

## Shared audit/events
critical_events.change_summary validated JSONB e.g. schema_version, category, reason, before, after; sanitized safe values and registered action/object identity, append-only. UP-X-019 reason reused for approved critical actions, no secret. Report/audit permissions and retention remain pending as previously specified. Reuse SC-DB-021/022 unchanged, 14 fields, institution_id=school_id, event_id=id; M05 revision not configuration_version. Persist authorized changes/audit/outbox atomically, dispatch only after successful commit; at-least-once idempotent delivery, retry/reconcile; no secret payload or event authority.

## Relationship matrix (ERD specification)
| Parent | Child | Cardinality |
|---|---|---|
| schools | All tenant-owned tables | 1:N except single-row policy |
| schools | school_security_policies | 1:1 |
| users | user_profiles | 1:1 |
| students / staff | user_profiles | 0:1 each |
| users / roles | user_roles | 1:N each |
| roles / permissions | role_permissions | 1:N each |
| user_roles / role_permissions | user_grant_scopes | 1:N each, same role/school |
| class_sections | user_grant_scopes | 1:N |
| class_subjects | user_grant_scopes | optional parent |
| users | login_events | optional parent, unknown actor permitted |
| users | user_sessions/password_reset_tokens/authentication_challenges/mfa_credentials | 1:N each |
| mfa_credentials | mfa_recovery_codes | 1:N |
| mfa_credentials | user_sessions | optional parent |
| users | user_preferences | 0:1 |
| students | account_provisioning_requests | 1:N |
| users | account_provisioning_requests | optional result |
| users | critical_events | optional actor |
| event_outbox | event_deliveries | 1:N |
Global permissions has no school FK. Views derive from grant relationships, no extra storage.

## Existing-column additions (25)
| Table | Columns | Count |
|---|---|---|
| users | user_type, activated_at, email_verified_at, mfa_required | 4 |
| roles | retired_at | 1 |
| permissions | scope_kind, requires_privileged_mfa, is_enabled | 3 |
| role_permissions | can_delegate | 1 |
| login_events | ip_address, reason_code | 2 |
| user_sessions | authenticated_at, last_activity_at, mfa_verified_at, last_reverified_at, verified_security_revision, mfa_credential_id, device_label, browser_label | 8 |
| password_reset_tokens | purpose, revoked_at, destination_digest | 3 |
| mfa_credentials | last_accepted_step, verified_at, revoked_at | 3 |
Three definition changes: users.is_active default true → false; mfa_credentials.status default active → pending; user_preferences.language NOT NULL default bn → nullable default NULL. Five new table designs separate. No live alteration.

## Input mappings (71 unique)
| ID | Source/handling |
|---|---|
| UP-001 | users.user_type |
| UP-002 | user_profiles.student_id/staff_id |
| UP-003 | Authoritative profile name or user_profiles.display_name |
| UP-004 | users.username |
| UP-005 | users.email |
| UP-006 | users.mobile |
| UP-007 | users.password_hash / secure activation token |
| UP-008 | Transient confirmation |
| UP-009 | user_roles |
| UP-010 | users.is_active + activation context |
| UP-011 | user_grant_scopes.class_section_id |
| UP-012 | user_grant_scopes.class_subject_id |
| UP-013 | roles.name |
| UP-014 | roles.description |
| UP-015 | permissions.module_code |
| UP-016 | permissions.id / role_permissions |
| UP-017 | users.force_password_change |
| UP-018 | users.mfa_required |
| UP-X-001 | users.username lookup |
| UP-X-002 | Transient password verification |
| UP-X-003 | Trusted schools.id resolution |
| UP-X-004 | Authorized recovery lookup |
| UP-X-005 | Verified method; transient selection |
| UP-X-006 | users.password_hash after validation |
| UP-X-007 | Transient confirmation |
| UP-X-008 | Current password verification; discard |
| UP-X-009 | mfa_credentials + authentication_challenges |
| UP-X-010 | Validated framework session context |
| UP-X-011 | Authorized users.id |
| UP-X-012 | school_security_policies.mfa_policy |
| UP-X-013 | Verified recovery service/context |
| UP-X-014 | mfa_credentials.id |
| UP-X-015 | user_sessions.id |
| UP-X-016 | Transient revocation mode |
| UP-X-017 | user_preferences.language |
| UP-X-018 | user_preferences.display_preferences |
| UP-X-019 | critical_events.change_summary.reason |
| UP-X-020 | Transient confirmation |
| UP-X-021 | Resolved class_sections reference |
| UP-X-022 | Transient profile lookup |
| UP-X-023 | user_role_id + role_permission_id (new P09-S04/MD-008 scoped grant reference) |
| UP-FLT-001 | Authorized searchable fields |
| UP-FLT-002 | users.user_type |
| UP-FLT-003 | user_roles + roles |
| UP-FLT-004 | users.is_active + derived lifecycle |
| UP-FLT-005 | roles.id |
| UP-FLT-006 | permissions.module_code |
| UP-FLT-007 | academic_years.id via valid context |
| UP-FLT-008 | Authorized users.id |
| UP-FLT-009 | Event timestamp range |
| UP-FLT-010 | login_events.outcome |
| UP-FLT-011 | critical_events.change_summary.category |
| UP-FLT-012 | critical_events.action |
| UP-FLT-013 | critical_events.actor_id |
| UP-FLT-014 | critical_events.object_type/object_id |
| UP-FLT-015 | Transient pagination |
| UP-FLT-016 | Allowlisted transient ordering |
| UP-A-001 | Trusted schools.id |
| UP-A-002 | Authenticated users.id |
| UP-A-003 | Validated target users.id |
| UP-A-004 | users.id |
| UP-A-005 | users.last_login |
| UP-A-006 | users.password_changed_at |
| UP-A-007 | Derived administrative status |
| UP-A-008 | Derived verified MFA credential state |
| UP-A-009 | authentication_challenges / auth service |
| UP-A-010 | Validated password_reset_tokens context |
| UP-A-011 | Framework session + user_sessions |
| UP-A-012 | authorization_revision + current record validation |
| UP-A-013 | created_at |
| UP-A-014 | updated_at |
All prior 70 IDs retained; UP-X-023 additional; automatic and transient controls not separate columns. P09/MD-008 scope selector; UP-X-019 reused for profile relink, other-user session revocation and privileged MFA policy change in addition to prior required actions. No extra reason ID.

## Output mappings (52 unique)
| ID | Source/handling |
|---|---|
| UP-OUT-001 | users/login_events/authentication_challenges/session service |
| UP-OUT-002 | users/recovery token service |
| UP-OUT-003 | password_reset_tokens/users/user_sessions |
| UP-OUT-004 | users/password_reset_tokens/restricted context |
| UP-OUT-005 | mfa_credentials/authentication_challenges |
| UP-OUT-006 | user_roles/role_permissions/identity/authorization service |
| UP-OUT-007 | users/user_profiles/user_roles/roles |
| UP-OUT-008 | users/user_profiles/user_roles/security policy |
| UP-OUT-009 | users/user_profiles/roles/user_grant_scopes/eligibility sources |
| UP-OUT-010 | roles/user_roles |
| UP-OUT-011 | permissions/role_permissions/impact service |
| UP-OUT-012 | school_security_policies/users/mfa_credentials |
| UP-OUT-013 | login_events |
| UP-OUT-014 | user_sessions/framework session |
| UP-OUT-015 | critical_events |
| UP-OUT-016 | users/user_profiles/user_preferences/M04 defaults |
| UP-OUT-017 | users/user_sessions/credential service |
| UP-OUT-018 | mfa_credentials/mfa_recovery_codes/authentication_challenges |
| UP-SUM-001 | Distinct authorized users |
| UP-SUM-002 | Active administrative status |
| UP-SUM-003 | Inactive including pending activation |
| UP-SUM-004 | Authorized filtered count |
| UP-SUM-005 | Distinct users per role |
| UP-SUM-006 | Distinct registered grants |
| UP-SUM-007 | Valid user_sessions |
| UP-SUM-008 | Authorized portal calculation |
| UP-TBL-001 | users/user_profiles/user_roles/roles |
| UP-TBL-002 | user_roles/roles |
| UP-TBL-003 | user_grant_scopes/class_sections/class_subjects/actual assignment |
| UP-TBL-004 | Authorization resolver/validated object |
| UP-TBL-005 | roles/user_roles |
| UP-TBL-006 | permissions/role_permissions |
| UP-TBL-007 | login_events |
| UP-TBL-008 | user_sessions |
| UP-TBL-009 | critical_events |
| UP-AO-001 | users.id |
| UP-AO-002 | users.last_login |
| UP-AO-003 | users.password_changed_at |
| UP-AO-004 | Derived lifecycle |
| UP-AO-005 | Policy/permission registry/users/MFA credentials |
| UP-AO-006 | Authorization resolver |
| UP-AO-007 | Authorization resolver |
| UP-AO-008 | Validated grant difference |
| UP-AO-009 | Effective impact calculation |
| UP-AO-010 | Session revocation service |
| UP-AO-011 | Lifecycle and dependency service |
| UP-AO-012 | user_preferences + school_settings |
| UP-RPT-001 | Authorized account dataset |
| UP-RPT-002 | Authorized role/permission dataset |
| UP-RPT-003 | Effective access and validated scope |
| UP-RPT-004 | Authorized login_events |
| UP-RPT-005 | Authorized critical_events |
No duplicate stored counters, effective access master or report tables. Authorized current datasets and M04 branding; missing source distinct from zero. Five reports and security retained.

## Database constraint requirements
| ID | Requirement |
|---|---|
| UP-DC-001 | UUID PK on physical tables |
| UP-DC-002 | Tenant-safe composite FK |
| UP-DC-003 | School-wise case-normalized unique username |
| UP-DC-004 | Valid user type/profile consistency |
| UP-DC-005 | One profile per user |
| UP-DC-006 | Unique linked student/staff account |
| UP-DC-007 | Active requires valid activation timestamp |
| UP-DC-008 | Unique role name per school |
| UP-DC-009 | Unique module/action registry |
| UP-DC-010 | Valid registered scope kind |
| UP-DC-011 | Unique user-role |
| UP-DC-012 | Unique role-permission |
| UP-DC-013 | Same role in scoped assignment and permission |
| UP-DC-014 | Unique grant-specific scope including NULL semantics |
| UP-DC-015 | Scope kind determines subject nullability |
| UP-DC-016 | Class-section/class-subject context compatibility |
| UP-DC-017 | One security policy per school |
| UP-DC-018 | Positive monotonic revision |
| UP-DC-019 | Unique session key hash |
| UP-DC-020 | Valid expiry/authentication timestamps |
| UP-DC-021 | Unique token hash and valid purpose |
| UP-DC-022 | Consumed/revoked token cannot be reused |
| UP-DC-023 | Valid MFA state and verification |
| UP-DC-024 | Atomic TOTP replay guard |
| UP-DC-025 | Unique challenge hash/valid expiry |
| UP-DC-026 | Single-use recovery code/valid credential |
| UP-DC-027 | One preference per user |
| UP-DC-028 | Unique canonical provisioning operation |
Cross-row checks via composite FK, unique constraint, transaction/lock or equivalent; not unsupported cross-row CHECK. Historical protection, tenant isolation and same-user MFA credential validation apply.

## Index candidates
| ID | Table | Columns |
|---|---|---|
| UP-IDX-001 | users | school_id,is_active |
| UP-IDX-002 | users | school_id,user_type |
| UP-IDX-003 | users | school_id,normalized username |
| UP-IDX-004 | roles | school_id,retired_at |
| UP-IDX-005 | user_roles | school_id,role_id |
| UP-IDX-006 | role_permissions | permission_id,role_id |
| UP-IDX-007 | user_grant_scopes | school_id,user_role_id |
| UP-IDX-008 | user_grant_scopes | school_id,class_section_id,class_subject_id |
| UP-IDX-009 | login_events | school_id,occurred_at |
| UP-IDX-010 | login_events | school_id,user_id,occurred_at |
| UP-IDX-011 | user_sessions | school_id,user_id,revoked_at,expires_at |
| UP-IDX-012 | password_reset_tokens | user_id,purpose,expires_at |
| UP-IDX-013 | mfa_credentials | school_id,user_id,status |
| UP-IDX-014 | authentication_challenges | user_id,expires_at |
| UP-IDX-015 | mfa_recovery_codes | credential_id,used_at,revoked_at |
| UP-IDX-016 | account_provisioning_requests | school_id,student_id,status |
| UP-IDX-017 | critical_events | school_id,module_code,occurred_at |
| UP-IDX-018 | critical_events | school_id,object_type,object_id,occurred_at |
Deduplicate existing/unique indexes, shared audit indexes coordinated; validate query plans later.

## Atomic transaction and concurrency
Authenticate/authorize → coordinated school_security_policies lock → reread current actor authority and expected revision → validate grant/scope/delegation and impact → last effective administrator guard → apply → increment revision → sanitized critical audit/outbox in same transaction → commit → dispatch/reconcile. Protected writes and source authorization changes (including M07 assignment, other eligibility sources) must use coordinated protocol and reread current sources after lock. Define consistent lock acquisition order with M04 and owning modules; exact granularity, isolation and deadlock tests Phase 01. Last admin eligibility/capability/security readiness, not role label count. Concurrent removals serialize, second rechecks; secure first-admin bootstrap later. No stale access while event delivery pending. History preserved.

## Database rules
| ID | Requirement |
|---|---|
| UP-DBR-001 | UUID PK and stable identity |
| UP-DBR-002 | Tenant-owned tables require school_id |
| UP-DBR-003 | Global registry separate from tenant roles |
| UP-DBR-004 | Prevent cross-school FK in DB and service |
| UP-DBR-005 | No duplicate student/staff masters |
| UP-DBR-006 | Case-normalized unique username |
| UP-DBR-007 | Activation and administrative status consistent |
| UP-DBR-008 | Contact email not automatically verified |
| UP-DBR-009 | No plaintext credential; protected password hash |
| UP-DBR-010 | Role rename retains ID |
| UP-DBR-011 | Retired role no new grant |
| UP-DBR-012 | Registered permission and delegation distinct |
| UP-DBR-013 | Scoped grant from same user role and role permission |
| UP-DBR-014 | Legacy views never direct authority |
| UP-DBR-015 | Valid section-subject relationship |
| UP-DBR-016 | Actual teaching assignment and object eligibility |
| UP-DBR-017 | Missing required scope default deny |
| UP-DBR-018 | Mandatory MFA cannot be disabled by account setting |
| UP-DBR-019 | Atomic security revision |
| UP-DBR-020 | Enforce session expiry/revocation/current authority server-side |
| UP-DBR-021 | Token purpose/target/expiry/single-use |
| UP-DBR-022 | MFA active only after verification |
| UP-DBR-023 | Atomic replay/recovery consumption |
| UP-DBR-024 | Restricted context not full session |
| UP-DBR-025 | Idempotent provisioning |
| UP-DBR-026 | Security change/audit/outbox atomic |
| UP-DBR-027 | Append-only secret-free historical audit |
| UP-DBR-028 | No revoked access through cache/event delay |
| UP-DBR-029 | Preferences preserve design/school settings |
| UP-DBR-030 | No unapproved migration/drop/source change |

## Database acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| UP-DBT-001 | Duplicate username | Reject |
| UP-DBT-002 | Username case variation | Unique |
| UP-DBT-003 | Cross-school profile | Reject |
| UP-DBT-004 | Duplicate student link | Reject |
| UP-DBT-005 | Duplicate staff link | Reject |
| UP-DBT-006 | Invalid type/profile | Reject |
| UP-DBT-007 | Active without activation | Reject |
| UP-DBT-008 | Email changed | Invalidate verification |
| UP-DBT-009 | Duplicate role name | Reject |
| UP-DBT-010 | Role rename | Stable ID |
| UP-DBT-011 | Retired role assignment | Block |
| UP-DBT-012 | Duplicate registry | Reject |
| UP-DBT-013 | Duplicate user-role | Reject |
| UP-DBT-014 | Duplicate role-permission | Reject |
| UP-DBT-015 | Mismatched scope role | Reject |
| UP-DBT-016 | Invalid class-subject | Reject |
| UP-DBT-017 | Missing scoped grant | Deny |
| UP-DBT-018 | View as authority | Deny |
| UP-DBT-019 | Duplicate security policy | Reject |
| UP-DBT-020 | Concurrent revision | Serialize/conflict |
| UP-DBT-021 | Concurrent last-admin removal | Protect |
| UP-DBT-022 | Expired/revoked session | Invalid |
| UP-DBT-023 | Session rotation | No improper absolute lifetime extension |
| UP-DBT-024 | Token purpose mismatch | Reject |
| UP-DBT-025 | Concurrent token consumption | At most one success |
| UP-DBT-026 | Unverified MFA | Not active |
| UP-DBT-027 | Concurrent TOTP replay | Reject |
| UP-DBT-028 | Recovery code reuse | Reject |
| UP-DBT-029 | Expired/consumed challenge | Reject |
| UP-DBT-030 | Concurrent provisioning | One linked account |
| UP-DBT-031 | Failed security transaction | No partial change/audit/outbox |
| UP-DBT-032 | Event retry after revocation | No duplicate or stale privilege |
| UP-DBT-033 | Audit secret exposure | Exclude |
| UP-DBT-034 | Unset preference language | M04 fallback |
202 cumulative planned module tests (168+34), 246 rule IDs (216+30). Zero runtime tests; 10 project-wide DP tests separate.

## Dependency decisions
| ID | Resolution | Remaining dependency |
|---|---|---|
| UP-DGF-001 | User type/profile mapping | M06–08 profile lifecycle |
| UP-DGF-002 | Tenant-safe username | Phase 01 normalization |
| UP-DGF-003 | Grant-specific scope | M07/M12 validation |
| UP-DGF-004 | Provisioning identity | M06/M10/M11 conversion |
| UP-DGF-005 | Account vs source eligibility | M06–09 rules |
| UP-DGF-006 | School-level revision | Phase 01 concurrency |
| UP-DGF-007 | Shared event tables | Dispatcher implementation |
| UP-DGF-008 | Registry/delegation fields | STEP 00.07 exact matrix |
| UP-DGF-009 | MFA/challenge/recovery storage | Library/key management |
| UP-DGF-010 | Verified email/purpose token | Secure email delivery |
| UP-DGF-011 | Own-record result | M21/M25 publication |
| UP-DGF-012 | Structured shared audit | Retention/report authority |
74 recorded findings (62+12), overlapping topics not distinct defects. No claims of completed runtime resolution.

## Migration preparation and design
Dependency groups: schools/global registry; users/security policy/roles/bootstrap; auth sessions/tokens/challenges/MFA/preferences; role relationships; M12 academic structure + grant scope/views; M06–08 profile integration; M06/M10/11 canonical provisioning; shared audit/events (must exist before first security-changing operation, reuse earlier stages); staged constraints and tests. Custom Django user model established in initial application migration; circular and later source FK staged, no fabricated data. Not new roadmap or executed migration.
Retain 38 functions, 18 pages, 73 sections, 5 navigation groups, 12 dialogs, 52 outputs and 71 inputs; original reference images/index.html/dashboard.html/logo/colors/font/branding/layout, DP-001–015 and DP-TC-001–010. No theme table. Exact registry, framework security, encryption, delivery, cross-module dependencies and consolidated ERD pending later phases. M05-09 UI/UX proposal authorized only; no source changes.
