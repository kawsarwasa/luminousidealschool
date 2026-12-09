# M05 — User & Permission Management Final Specification V1.0
- ACCEPTED by owner 2026-12-09; Phase 00 STEP 00.02, M05-10. One Basic package; implementation Phase 02 and staged integrations later. Requirements acceptance only.
- Owner acceptance: “M05 — User & Permission Management Final Documentation V1.0 গ্রহণ করছি। সকল অনুমোদিত Specification, ১৪টি Consistency Reconciliation, Original Design Protection এবং Carry-forward Dependency Decisions বহাল রেখে M05-10 Final Documentation, Progress Tracker ও Change Log GitHub-এ Push করে যাচাই করো। M05-এর Documentation সম্পন্ন হিসেবে চিহ্নিত করো। এরপর M06 — Student Management-এর Function List দিয়ে কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- 38 functions, 18 pages, 73 sections, five navigation groups, 12 dialogs, 71 inputs (18+23+16+14), 52 outputs (18+8+9+12+5), 271 rules, 12 business decisions, 26 module mappings, 16 contracts, 16 event families, 21 DB objects (19 physical designs + 2 views), 28 constraints, 18 indexes, 18 wireframes, 24 component mappings, 234 planned tests, 80 findings and 14 reconciliation entries. All prior approved details remain normative; no new functionality.

## Normative source register
All nine checkpoints read at commit 72250b9a377f2ae7d7897c4f72f247cd0c94ad73; detailed requirements, validation, placements, rules, tests and mappings remain binding. Latest expressly approved overlay takes precedence only on affected provisions; do not silently change older approved IDs. Architecture and master prompt effective CSS reconciliation approved M05-09.
| Step | Source | Lines (split by newline) |
|---|---|---:|
| M05-01 | [01_Function_List.md](01_Function_List.md) | 114 |
| M05-02 | [02_Page_Inventory.md](02_Page_Inventory.md) | 126 |
| M05-03 | [03_Page_Structure.md](03_Page_Structure.md) | 272 |
| M05-04 | [04_Input_Specification.md](04_Input_Specification.md) | 238 |
| M05-05 | [05_Output_Specification.md](05_Output_Specification.md) | 211 |
| M05-06 | [06_Business_Rules.md](06_Business_Rules.md) | 266 |
| M05-07 | [07_Module_Integration.md](07_Module_Integration.md) | 302 |
| M05-08 | [08_Database_Mapping.md](08_Database_Mapping.md) | 369 |
| M05-09 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) | 341 |
Total source lines: 2239 (including final empty lines where present). [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [Master Prompt](../../master/School_AI_Master_Prompt.txt), [Roadmap](../../roadmap/README.md), [M04 Final](../M04_School_Configuration/10_Final_Specification_V1.0.md).

## Objective and scope
Central identity, authentication, authorization, dynamic roles, delegation, scoped permissions, approval, MFA, recovery, sessions, audit and personal preferences. Single shared login across portals; all protected modules enforce current M05 decision AND own business state. No duplicate masters, public account registration, hardcoded role-name grants, bypass or master password. M06 student, M07 teacher, M08 employee, M09 employment, M12 academic context authoritative; M04 institution, M20 exam, M21 publication state. Preserve single Basic package and 27 modules.

## Function register and page mapping
| Function ID | Function | Page/shared responsibility |
|---|---|---|
| UPF-001 | User Login | P01/P05 |
| UPF-002 | User Logout | Shared Account Menu |
| UPF-003 | Change Own Password | P17 |
| UPF-004 | Request Password Reset | P02 |
| UPF-005 | Complete Password Reset | P03 |
| UPF-006 | Initial Account Activation & Password Change | P04 |
| UPF-007 | View & Search Users | P07 |
| UPF-008 | View User Details | P09 |
| UPF-009 | Create User Account | P08 |
| UPF-010 | Edit User Account | P08 |
| UPF-011 | Link User Profile | P08/P09 |
| UPF-012 | Activate User Account | P07/P09 |
| UPF-013 | Deactivate User Account | P07/P09 |
| UPF-014 | Administrative Password Reset | P09 |
| UPF-015 | View & Search Roles | P10 |
| UPF-016 | Create Role | P10 |
| UPF-017 | Edit Role | P10 |
| UPF-018 | Remove Role | P10 |
| UPF-019 | Assign Multiple Roles | P08/P09 |
| UPF-020 | Revoke Assigned Role | P09 |
| UPF-021 | View Module & Action Registry | P11 |
| UPF-022 | Configure Role Permissions | P11 |
| UPF-023 | Assign Class Scope | P09 |
| UPF-024 | Assign Subject Scope | P09 |
| UPF-025 | View Effective User Permissions | P09 |
| UPF-026 | Enforce Institution Scope | Shared Backend |
| UPF-027 | Enforce Object-level Permission | Shared Backend |
| UPF-028 | Configure Approval & Apply Permissions | P11 |
| UPF-029 | Configure Export & Print Permissions | P11 |
| UPF-030 | Configure Privileged MFA Requirement | P12 |
| UPF-031 | Enroll & Verify MFA | P05/P18 |
| UPF-032 | Secure MFA Recovery | P18; authorized admin action P09/P12 |
| UPF-033 | View Login History | P13 |
| UPF-034 | View Active Sessions | P14 |
| UPF-035 | Revoke User Sessions | P14 |
| UPF-036 | View User & Permission Audit History | P15 |
| UPF-037 | Manage Personal Preferences | P16 |
| UPF-038 | Resolve Authorized Portal Access | P01/P06 |
Detailed function descriptions in 01_Function_List.md. UPF-026/027 backend enforcement, no separate page. 

## Page register, routes and ownership
| Page | Name | Group | Route | Template relative to frontend | Purpose |
|---|---|---|---|---|---|
| UP-P01 | Login | Authentication | /login/ | shared/auth/login.html | M01 P23 shared login, generic failure, username/password, applicable MFA |
| UP-P02 | Forgot Password | Authentication | /auth/forgot-password/ | shared/auth/forgot_password.html | Rate-limited recovery request, verified method pending |
| UP-P03 | Reset Password | Authentication | /auth/reset-password/ | shared/auth/reset_password.html | Valid expiring single-use reset token context |
| UP-P04 | Account Activation | Authentication | /auth/activate/ | shared/auth/activate_account.html | Secure initial activation and password change |
| UP-P05 | MFA Verification | Authentication | /auth/mfa/verify/ | shared/auth/mfa_verify.html | Valid partial authentication context |
| UP-P06 | Portal Selection | Authentication | /auth/select-portal/ | shared/auth/portal_selection.html | Only authorized portals, single portal direct redirect |
| UP-P07 | User Account Management | User | /admin/settings/users/ | admin_dashboard/pages/user_permissions/users.html | List/search/type/role/status, create/view/edit/activate/deactivate; sample total/active/inactive counts |
| UP-P08 | User Account Editor | User | /admin/settings/users/new/ or /admin/settings/users/<id>/edit/ | admin_dashboard/pages/user_permissions/user_editor.html | Identity, linked profile, credentials/contact, initial setup, roles, security/status; shared create/edit |
| UP-P09 | User Details & Access Management | User | /admin/settings/users/<id>/ | admin_dashboard/pages/user_permissions/user_details.html | Overview, roles, academic scope, read-only effective access, admin reset/recovery |
| UP-P10 | Role Management | Role | /admin/settings/roles/ | admin_dashboard/pages/user_permissions/roles.html | Search, dynamic create/edit/remove, assigned user counts, permission navigation |
| UP-P11 | Role Permission Matrix | Role | /admin/settings/roles/<id>/permissions/ | admin_dashboard/pages/user_permissions/permission_matrix.html | Role selector, module/action search, expandable registered module groups, approval/apply/export/print rights, impact review |
| UP-P12 | Security Settings | Security | /admin/settings/security/ | admin_dashboard/pages/user_permissions/security_settings.html | Privileged MFA requirement, authorized recovery |
| UP-P13 | Login History | Security | /admin/settings/security/login-history/ | admin_dashboard/pages/user_permissions/login_history.html | Authorized own/admin successful/failed login history |
| UP-P14 | Session Management | Security | /account/sessions/ | shared/account/sessions.html | Own or explicitly authorized target user context; revoke selected or applicable sessions |
| UP-P15 | User & Permission Audit History | Security | /admin/settings/security/audit/ | admin_dashboard/pages/user_permissions/audit_history.html | Read-only actor/time/target/previous/new summary, shared critical_events |
| UP-P16 | My Account & Preferences | Personal | /account/profile/ | shared/account/profile.html | Own account and personal preferences only |
| UP-P17 | Change Password | Personal | /account/change-password/ | shared/account/change_password.html | Own credential verification and change |
| UP-P18 | My MFA & Recovery | Personal | /account/mfa/ | shared/account/mfa_settings.html | Enroll/verify/recover/revoke credentials securely |
## Admin navigation
| Group | Pages |
|---|---|
| User Accounts | P07/P08/P09 |
| Roles | P10 |
| Permissions | P11 |
| Security | P12/P13/P14 |
| Audit History | P15 |
Settings → User & Permission Management; preserve existing dashboard shell and School Configuration sibling. Authentication pages outside sidebar. P08/P09 contextual, P11 selected role context. Topbar user menu: account/preferences, password change, MFA, my sessions, switch portal where applicable, logout. Personal pages and P14 shared across authorized portals. No unauthorized navigation.
## Approved dialogs
| Dialog ID | Dialog | Parent |
|---|---|---|
| UP-MD-001 | Activate/Deactivate Account Confirmation | P07/P09 |
| UP-MD-002 | Administrative Password Reset | P09 |
| UP-MD-003 | Select/Link Existing Profile | P08/P09 |
| UP-MD-004 | Create/Edit Role | P10 |
| UP-MD-005 | Remove Role Confirmation | P10 |
| UP-MD-006 | Assign Multiple Roles | P09 |
| UP-MD-007 | Revoke Role Confirmation | P09 |
| UP-MD-008 | Academic Scope Assignment | P09 |
| UP-MD-009 | Permission Change Impact & Confirmation | P11 |
| UP-MD-010 | Session Revocation Confirmation | P14 |
| UP-MD-011 | Administrative MFA Recovery | P09/P12 |
| UP-MD-012 | MFA Credential Reset/Revocation | P18 |
Create role name/description, default deny until valid permissions assigned. Permission impact preview shows actual affected user count and added/removed permissions; no sample counts as real. Dialogs are contextual, not extra logical pages.
73 section IDs from M05-03 and M05-09 remain unchanged. All 18 wireframes and 24 component mappings in M05-09; P01 M01 P23 shared, P06 only for multiple authorized portals, P08/09 contextual, P14/P16–18 shared, P17/18 restricted when applicable. No additional top-level sidebar/page.

## Final input inventory and storage
18 baseline, 23 additional, 16 filter/context, 14 automatic. M05-04 specifies the original 70 names, type, required/conditional status, validation and placement; M05-08/09 specify final overlay UP-X-023 and reused reason/revision context. UP-X-023 Scoped Role Grant Reference, P09-S04/MD-008, authorized reference to same-role user_role_id + role_permission_id; required for scoped grant, validate school/role/permission and applicable context. All source field definitions retained, no new IDs.
| ID | Final storage or handling |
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
UP-001 user type; UP-002 student/staff; UP-003 display name; UP-004 username; UP-005 email; UP-006 mobile; UP-007 initial credential/activation; UP-008 confirmation; UP-009 roles; UP-010 status; UP-011 class; UP-012 subject; UP-013 role name; UP-014 description; UP-015 module; UP-016 action permission; UP-017 force change; UP-018 MFA requirement. Full field names and limits remain in M05-04. Default pagination 25, choices 10/25/50, stable sort; history recent 30-day filter not retention. Automatic fields trusted backend context, secrets transient only.
## Input placement
| Page | Applicable controls (UP prefix implied) |
|---|---|
| UP-P01 | X-001/002/003 |
| UP-P02 | X-003/004/005 |
| UP-P03 | X-006/007; A-010 |
| UP-P04 | X-006/007; A-010 |
| UP-P05 | X-009; A-009 |
| UP-P06 | X-010 |
| UP-P07 | FLT-001/002/003/004/015/016 |
| UP-P08 | UP-001–010/017/018; X-022 |
| UP-P09 | UP-002/009/010/011/012; X-011/019/020/021/022/023; FLT-001/006/007 |
| UP-P10 | UP-013/014; X-019/020; FLT-001/015/016 |
| UP-P11 | UP-015/016; X-019/020; FLT-001/005/006; A-012 |
| UP-P12 | UP-018 context; X-011/012/019/020 |
| UP-P13 | FLT-008/009/010/015/016 |
| UP-P14 | X-015/016/019/020; FLT-008/015/016 |
| UP-P15 | FLT-009/011/012/013/014/015/016 |
| UP-P16 | X-017/018 |
| UP-P17 | X-006/007/008 |
| UP-P18 | X-009/013/014/020; A-008 context |
All 71 unique IDs per M05-08: UP-001–018, UP-X-001–023, UP-FLT-001–016, UP-A-001–014. Automatic controls are trusted context/derived metadata, not editable fields. A-001/002/003/004/005/006/007/008/009/010/011/012/013/014 retain M05-08 source mapping. No new ID. P09/MD-008 UP-X-023 same-role granted action reference; X-019 reused in approved critical contexts. P17/P18 restricted reuse not new page.

## Final output inventory
18 page outputs, 8 summaries, 9 tables, 12 automatic and 5 reports. Full approved labels, sources, columns, filter rules and formats retained:
## Page outputs
| ID | Page | Output |
|---|---|---|
| UP-OUT-001 | P01 Login | Login result, required security step, authorized redirect |
| UP-OUT-002 | P02 Forgot Password | Generic recovery request response |
| UP-OUT-003 | P03 Reset Password | Reset result or safe validation error |
| UP-OUT-004 | P04 Account Activation | Activation result, next required security step |
| UP-OUT-005 | P05 MFA Verification | Verification result and authorized next step |
| UP-OUT-006 | P06 Portal Selection | Authorized portals and selected redirect |
| UP-OUT-007 | P07 User Management | Summary, authorized user list, matching count |
| UP-OUT-008 | P08 User Editor | Validated form data, create/edit result |
| UP-OUT-009 | P09 User Details | Profile, roles, academic scope, effective permissions, security action result |
| UP-OUT-010 | P10 Role Management | Dynamic role list, assigned user count, action result |
| UP-OUT-011 | P11 Permission Matrix | Registered actions, current grants, proposed change impact |
| UP-OUT-012 | P12 Security Settings | Effective MFA policy, recovery eligibility, change result |
| UP-OUT-013 | P13 Login History | Authorized login event list |
| UP-OUT-014 | P14 Session Management | Active sessions, current indicator, revocation result |
| UP-OUT-015 | P15 Audit History | Sanitized change history, before/after summary |
| UP-OUT-016 | P16 My Account | Own account details, effective personal preferences |
| UP-OUT-017 | P17 Change Password | Password change result, applicable session instruction |
| UP-OUT-018 | P18 My MFA | Requirement, enrollment, verification/recovery result |
P01–06: generic invalid authentication/recovery responses; mandatory activation/password change/MFA before protected access; zero portals deny, one direct redirect, multiple authorized cards. Recovery acknowledgement is not confirmation of account existence or message delivery. P07 summary scope independent of list filters. P08 no existing password; P09 authorized profile, roles, valid academic tuples and computed access. P10 dynamic name stable identity. P11 current/proposed grants and assigned vs actually affected users. P12 policy/enrollment separate. P13 unknown account allowed, authorized IP only if reliable. P14 safe references, metadata not fabricated. P15 read-only sanitized before/after. P16 preferences personal only. P17 session handling pending business rules. P18 restricted enrollment/recovery context; no credential secret as ordinary output.

## Summary indicators
| ID | Indicator | Page |
|---|---|---|
| UP-SUM-001 | Total Authorized User Accounts | P07 |
| UP-SUM-002 | Active User Accounts | P07 |
| UP-SUM-003 | Inactive User Accounts | P07 |
| UP-SUM-004 | Filtered Matching Record Count | P07/P10/P13/P14/P15 |
| UP-SUM-005 | Assigned User Count per Role | P10 |
| UP-SUM-006 | Selected Registered Permission Count | P11 |
| UP-SUM-007 | Active Session Count | P14 |
| UP-SUM-008 | Authorized Portal Count | P06 |
Counts from authorized scope before presentation. Unique accounts by ID; active account is not online user. Example total 120, active 112, inactive 8, active proportion 93.33% illustrative only, not a ninth indicator. Additional lifecycle states and partition definition M05-06. Matching count before pagination; role count unique per role, sum across roles may duplicate. Example 24 teachers + 8 exam controllers − 5 overlap = 27 unique accounts in union, 32 assignments, not total school users. Selected registered grants counted once per role/action, active sessions exclude revoked/expired/invalid sessions; exact policy M05-06. Authorized portals counted only after required security steps.

## UI data tables
| ID | Table | Page | Columns |
|---|---|---|---|
| UP-TBL-001 | User Account List | P07 | User ID, display name, username, user type, linked profile, assigned roles, status, last login, actions |
| UP-TBL-002 | Assigned Roles | P09 | Role name, stable role reference, authorized actions |
| UP-TBL-003 | Academic Scope | P09 | Academic year, class, applicable section, subject, scope source |
| UP-TBL-004 | Effective Permission | P09 | Module, action, applicable role source, object/academic scope, decision, safe reason |
| UP-TBL-005 | Dynamic Role List | P10 | Role name, description, unique assigned user count, actions |
| UP-TBL-006 | Role Permission Matrix | P11 | Module, registered action, current grant, proposed grant |
| UP-TBL-007 | Login History | P13 | Event time, user reference, outcome, safe event summary, authorized IP if available |
| UP-TBL-008 | Active Session List | P14 | Safe session reference, created time, expiry time, current indicator, device/browser and last activity if available, actions |
| UP-TBL-009 | User & Permission Audit History | P15 | Timestamp, actor, category, action, target, sanitized previous value, sanitized new value |
No raw passwords/hashes, session keys/hashes, reset tokens, MFA or recovery secrets in tables. Backend role union constrained by account/auth status, institution, grant-specific academic/object scope, actual assignments/own record, workflow/security; Allowed/Denied/Source Unavailable. Unavailable is not authorization.

## Automatic outputs
| ID | Output | Source/calculation |
|---|---|---|
| UP-AO-001 | Automatic User ID | Trusted account creation |
| UP-AO-002 | Last Successful Login | users.last_login |
| UP-AO-003 | Password Changed At | users.password_changed_at |
| UP-AO-004 | Effective Account Status | Account lifecycle |
| UP-AO-005 | Effective MFA Requirement & Enrollment | Policy, account requirement, credential state |
| UP-AO-006 | Authorized Portal Resolution | Effective authorization service |
| UP-AO-007 | Effective Access Decision | Role, scope, object and workflow validation |
| UP-AO-008 | Permission Change Difference | Current and proposed permission sets |
| UP-AO-009 | Permission Change User Impact | Role assignments and effective access recalculation |
| UP-AO-010 | Session Revocation Result | Session service |
| UP-AO-011 | Account Lifecycle Impact | Account, session and dependency validation |
| UP-AO-012 | Effective Personal Preferences | Personal preference and applicable school defaults |
Permission diff: proposed minus current (added), current minus proposed (removed). Assigned users distinct from users whose effective access changes. Example 5 assigned, 2 retain equivalent authorized export through other role at same scope, 3 lose access. If impact cannot be completely resolved, display Impact Not Fully Available; no guessed count. Revision and authorization rechecked on apply. No duplicated counters/master data.

## Reports and exports
| ID | Report | Page | Layout | Columns | Filters |
|---|---|---|---|---|---|
| UP-RPT-001 | User Account Register | P07 | A4 Landscape | User ID, name, username, type, roles, status, last login | Search, type, role, status |
| UP-RPT-002 | Role & Permission Matrix Report | P10/P11 | A4 Landscape | Role, module, action, grant status, assigned user count | Role, module, search |
| UP-RPT-003 | Individual Effective Access Report | P09 | A4 Landscape | User, role source, module, action, academic/object scope, decision | User context, year, module, search |
| UP-RPT-004 | Login History Report | P13 | A4 Portrait | Event time, authorized user reference, event, outcome | Target user, date range, outcome |
| UP-RPT-005 | User & Permission Audit Report | P15 | A4 Landscape | Timestamp, actor, category, action, target, safe change summary | Date, category, action, actor, target |
All five PDF/Excel; authorized generation/download/print separately checked, exact permission codes and limits later. Export matches authorized filtered dataset before pagination; size/processing/retention policy deferred. Header school name/original logo/title/applied filters/context; footer generated time, authorized generator, page number (PDF); confidential authorized use. No automatic signature/seal. Email/mobile and IP excluded from default exports; sanitized audit values only. No passwords/hashes/session keys/reset/activation tokens/MFA/recovery secrets. Typed Excel dates/numbers/text; formula injection protection. No extra report history table proposed. Report source data must be current authorized view, not stale unauthorized cache.
## Page output traceability
| Page | Main output | Associated outputs (UP prefix implied) |
|---|---|---|
| UP-P01 | UP-OUT-001 | AO-004/005/006 |
| UP-P02 | UP-OUT-002 | Generic recovery feedback |
| UP-P03 | UP-OUT-003 | AO-003; applicable session result |
| UP-P04 | UP-OUT-004 | AO-003/004/005/006 |
| UP-P05 | UP-OUT-005 | AO-005/006 |
| UP-P06 | UP-OUT-006 | SUM-008, AO-006 |
| UP-P07 | UP-OUT-007 | SUM-001–004, TBL-001, AO-001/002/004/011, RPT-001 |
| UP-P08 | UP-OUT-008 | AO-001/004/005 |
| UP-P09 | UP-OUT-009 | TBL-002–004, AO-001–005/007/011, RPT-003 |
| UP-P10 | UP-OUT-010 | SUM-004/005, TBL-005, RPT-002 |
| UP-P11 | UP-OUT-011 | SUM-006, TBL-006, AO-008/009, RPT-002 |
| UP-P12 | UP-OUT-012 | AO-005 |
| UP-P13 | UP-OUT-013 | SUM-004, TBL-007, RPT-004 |
| UP-P14 | UP-OUT-014 | SUM-004/007, TBL-008, AO-010 |
| UP-P15 | UP-OUT-015 | SUM-004, TBL-009, RPT-005 |
| UP-P16 | UP-OUT-016 | AO-001/002/003/004/012 |
| UP-P17 | UP-OUT-017 | AO-003; applicable session result |
| UP-P18 | UP-OUT-018 | AO-005 |

## Dialog output mapping
| ID | Output |
|---|---|
| UP-MD-001 | Current/proposed status, lifecycle impact, result |
| UP-MD-002 | Authorized recovery initiation result |
| UP-MD-003 | Validated linked profile and linking result |
| UP-MD-004 | Created/updated role information |
| UP-MD-005 | Assigned user/dependency check and removal result |
| UP-MD-006 | Previous/updated role assignment |
| UP-MD-007 | Role revocation and applicable access impact |
| UP-MD-008 | Validated academic scope |
| UP-MD-009 | Permission difference, user impact, change result |
| UP-MD-010 | Applicable session revocation result |
| UP-MD-011 | Authorized MFA recovery result |
| UP-MD-012 | Updated credential state and effective requirement |
Dialogs inherit parent output; no separate output IDs. Confirmation is not authorization.
52 DB and contract mappings in M05-07/08. Counts distinct and authorized; not fabricated or stored duplicate counters. Separate generate/export/download/print authority, recheck current scope at delivery, safe sanitized data and M04 branding. No credential secrets or default private email/mobile/IP; Excel formula injection prevention.

## Final security, approval, and scope
## Account and authentication lifecycle
Student/staff master link one account per profile; eligible unlinked administrative identity supported, no privilege by type. Active = administratively enabled; Inactive = blocked; pending activation included in inactive summary until activation. Password-change required, MFA enrollment/verification required, temporary throttling and expired session are derived security conditions, not additional administrative states. Secure activation preferred, valid token establishes password and activation; authorized temporary credential uses limited first login then mandatory change. Full session only after applicable security gates. Single-school trusted deployment context without dropdown by default; UP-X-003 conditional if future deployment needs it, not multi-school feature. Zero authorized portals deny protected entry, one direct, multiple selection. Role labels dynamic. No public registration.

## Security defaults
| Parameter | Approved design default |
|---|---|
| New password | 15–128 characters; spaces/Unicode, exact match, no trim/truncate, no mandatory composition, reject common/easily guessed and username-similar; Django hash |
| Reset token | 30 minutes |
| Initial activation token | 24 hours |
| Partial authentication | 10 minutes |
| MFA challenge | max 5 minutes within remaining partial context |
| Failed verification | throttle after 5 consecutive failures |
| Initial throttle | 15 minutes |
| Critical action recent re-verification | within 5 minutes, applicable credential |
| Idle session | 30 minutes |
| Absolute session lifetime | 12 hours |
Defaults subject to abuse/performance validation at implementation and separately approved revision. Account and request-source throttling; no permanent disable by failures; bounded protected contexts. Existing valid login credential not rejected for new password length policy. Verified email self-service recovery; if unavailable, authorized identity-verified admin-assisted secure credential delivery and mandatory change. No SMS gateway/paid recovery service. Exact email verification/delivery infrastructure and identity evidence pending. Reset/activation purpose-bound, expiring, single-use, old credentials of same purpose invalidated as applicable. No admin disclosure of old password; no MFA removal by password reset.

## Session effects
| Event | Effect |
|---|---|
| Own password change | Verify current password and applicable MFA; rotate current session if retained, revoke other sessions |
| Forgot password or admin reset | Revoke all old sessions; no automatic privileged login |
| Deactivate/compromised credential | Revoke all sessions; deactivation also invalidates pending recovery/activation |
| Reactivate | No restoration of previous session |
| Role/scope change | Immediate current authorization recheck; not blanket logout |
| Increased MFA requirement | Applicable re-verification |
| MFA credential recovery/revocation | Revoke old sessions |
| Logout | Revoke current session |
Multiple devices allowed subject to policy. HttpOnly, SameSite, Secure in production HTTPS; rotate identity on authentication/applicable security change. Idle based on meaningful authorized activity, not background polling. Session expiry and revocation enforced server-side. Safe session reference only. Exact framework integration and metadata storage pending.

## Scoped grants, approval and last-admin protection
Use stable role IDs, registered actions, distinct grant authority; default deny. At least one complete grant path satisfying scope; cannot combine unrelated role action and scope. Actual M07/M12 year/class/section/subject assignment and M20 state; example VI-A Mathematics and VII-B English do not authorize crossed combinations. Student own published authorized record; published does not mean public. Missing source fails closed; safe output status distinct. Grant use is not delegation; actor cannot increase own privileges directly or indirectly. Last effective administrator based on eligible account, security readiness and necessary administrative capabilities, not display name; concurrency protection. First-admin secure deployment bootstrap and emergency recovery pending Phase 01, no backdoor/master password.
Single administrator may prepare/approve/apply only with explicit applicable permissions and policy allowing self-approval. Mandatory independent review cannot be bypassed. Separate multi-user operator/reviewer/apply authority. Create/edit draft, submit, return, approve, apply, self-approval, publish, export, print rights separated. M04 workflow unchanged including Returned and draft revision; approved not effective; current revision/authority/dependencies revalidated. M02 explicit publish rights, no new mandatory two-person layer; deferred actions reauthorized at execution.
Reason UP-X-019 required for deactivation, admin password reset, profile relinking, role removal/revocation, critical permission change, other-user session revocation, admin MFA recovery, privileged MFA policy change. Not required for initial profile linking, own ordinary password change or preference change. Max 1000 chars retained, no secrets. Profile relinking and other applicable dialog placements reconcile in M05-08/09; reuse existing ID. Critical action confirmation and recent applicable re-verification.

## MFA
TOTP selected design: 6 digits, 30-second step, at most one adjacent step clock tolerance; reject reuse of accepted step; time-bound and rate-limited. Encrypted secret/protected reference; library selection Phase 01. Recovery code single-use or verified recovery process; no raw code storage. Own setup secret only in secure enrollment context, never admin/list/audit/export. Effective requirement = mandatory privileged baseline OR applicable institution policy OR account requirement. Mandatory baseline for account/role administration, grant/revocation, privileged security settings, administrative recovery, critical configuration approve/apply, sensitive result publication; general teacher/student per applicable policy. Capability-based, not role names. Required unenrolled account uses restricted P18 context after primary authentication, no full portal access; verify setup first. Cannot bypass requirement by removing last credential; secure replacement/recovery. Admin recovery needs identity verification, explicit authority, reason, session revocation. Exact storage, recovery and library pending.

## Audit, outputs and integration
Append-only critical audit with actor/target/action/time/reason and sanitized before/after; shared critical_events. Login history safe, 30-day default display filter is not retention. Retention/disposal pending separate approval. Five approved reports retained; view, generate/export, download and print authority checked as applicable; download rechecks current authorization. Downloaded local files cannot be recalled; minimize and audit sensitive export. No secrets; default email/mobile/IP excluded; typed Excel and formula injection protection.
Assigned users vs actual effective impact separated, no guessed counts; critical safety checks must complete. Example mark-entry revocation immediately denies unauthorized future M20 writes, M26/M03 refresh, shared audit; historical valid marks preserved. Authorize actor, validate target/revision/delegation, calculate impact, check last-admin, apply change, audit/outbox in transaction, commit then dispatch/reconcile. Shared event_outbox/event_deliveries; no duplicate infrastructure. Event is notification not authorization source; current access enforced even if consumer refresh delayed. Coordinate concurrent protected writes and revocation. Cross-module: M01 shared login/protected result, M02 publication, DASH-INT-004/DASH-EVT-003, SC-INT-012/SC-EVT-015; M05-07 details. No copied masters.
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
Exact scope grant path, no Cartesian product, actual teaching assignment and own student identity checked; role union does not combine unrelated scope/action. Grant use is not delegation. No indirect self-escalation. Mandatory independent review cannot be bypassed even by one admin; explicit self-approval only where policy permits. Last effective administrator based on actual capability and security readiness; safe bootstrap/recovery pending.
## Atomic transaction and concurrency
Authenticate/authorize → coordinated school_security_policies lock → reread current actor authority and expected revision → validate grant/scope/delegation and impact → last effective administrator guard → apply → increment revision → sanitized critical audit/outbox in same transaction → commit → dispatch/reconcile. Protected writes and source authorization changes (including M07 assignment, other eligibility sources) must use coordinated protocol and reread current sources after lock. Define consistent lock acquisition order with M04 and owning modules; exact granularity, isolation and deadlock tests Phase 01. Last admin eligibility/capability/security readiness, not role label count. Concurrent removals serialize, second rechecks; secure first-admin bootstrap later. No stale access while event delivery pending. History preserved.

## Database register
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
28 constraint requirements and 18 index candidates remain normative in M05-08. 11 retained physical designs + 5 new + 3 shared, 2 derived views. No executed migration/table drop. Shared audit/outbox exist before first security-changing operation. Custom user model first application migration, staged future FK, no fabricated data.

## Integration register
## Module integration matrix
| Module | Name | M05 supplies | Owning module responsibility |
|---|---|---|---|
| M01 | Public Website | Shared login, verified identity | Public vs protected content |
| M02 | CMS | Edit/publish/unpublish authority | Content lifecycle/publication |
| M03 | Admin Dashboard | Effective permission and authorized menu | Scoped KPI/report/navigation |
| M04 | School Configuration | Edit/approve/apply | Configuration and workflow |
| M06 | Student Management | Account and record access | Profile/enrollment/eligibility |
| M07 | Teacher Management | Account link and scoped access | Profile and teaching assignment |
| M08 | Employee Management | Account and access | Profile/employment status |
| M09 | HR | Action/approval authority | Employment/leave/service history |
| M10 | Manual Admission | Admission authority/account creation | Approved admission/conversion |
| M11 | Online Admission | Staff authorization | Applicant tracking/verification/selection |
| M12 | Class & Subject | Academic CRUD/archive | Valid academic structure |
| M13 | Curriculum & Syllabus | Edit/review/publish | Curriculum/syllabus version |
| M14 | Manual Routine | Create/edit/approve/publish | Routine/clash/version validation |
| M15 | Automatic Routine | Generate/adjust/approve | Solver and validation |
| M16 | Printable ID Card | Generate/issue/print | ID document |
| M17 | Question Bank | Scoped access/approval | Question/version/status |
| M18 | Manual Question Paper | Build/review/export | Approved selection/paper |
| M19 | Automatic Question Generator | Generate/review/export | Rule-based generation |
| M20 | Examination | Exam/marks/review authority | Exam/marks/lock state |
| M21 | Automatic Result | Calculate/approve/publish | Calculation/publication |
| M22 | Marksheet | Generate/issue/download/print | Authorized result document |
| M23 | Admit Card | Generate/issue/download/print | Eligibility/document |
| M24 | Automatic Seat Plan | Generate/adjust/approve/print | Room/seat/publication |
| M25 | Student Portal | Own-record authentication | Authorized student data |
| M26 | Teacher Portal | Assignment-based access | Authorized teacher functions |
| M27 | Student Promotion | Preview/approve/apply | Academic transition |
M06–27 detailed contracts remain subject to later module approval. M16 printable ID only, no RFID. 

## Integration contracts
| ID | Contract | Direction | Data/result |
|---|---|---|---|
| UP-INT-001 | Authentication & Session Context | M05 → protected modules | Validated actor, school, session validity, auth stage |
| UP-INT-002 | Institution Context | M04 → M05 | Institution, effective settings/timezone/year |
| UP-INT-003 | Account Identity & Profile Link | M05 ↔ M06/M07/M08 | User ID/type/validated student or staff reference |
| UP-INT-004 | Registered Action Authorization | M05 → all modules | Module/action/grant/decision |
| UP-INT-005 | Effective Permission & Scope | M05 → protected modules | Action/object scope/applicable role source |
| UP-INT-006 | Academic Structure Context | M12/M04 → M05 | Year/medium/class/section/shift/group/subject |
| UP-INT-007 | Teacher Assignment Context | M07 → M05 | Actual year-specific assignment and eligibility |
| UP-INT-008 | Student Identity & Eligibility | M06 → M05 | Identity/enrollment/applicable status |
| UP-INT-009 | Staff Employment Eligibility | M07/M08/M09 → M05 | Employment state/effective date |
| UP-INT-010 | Approval & Apply Authorization | M05 → applicable modules | Review/approve/apply/self-approval policy |
| UP-INT-011 | Export, Download & Print Authorization | M05 → applicable modules | Report/document-specific decision |
| UP-INT-012 | Admission Account Provisioning | M10/M11 ↔ M05/M06 | Approved conversion/existing or new account/result |
| UP-INT-013 | Portal & Private Result Authorization | M05 ↔ M01/M21/M25/M26 | Portal/linked identity/own-record/publication |
| UP-INT-014 | Security Policy, MFA & Re-verification | M05 → protected actions | Effective requirement/stage/re-verification |
| UP-INT-015 | Authorization Revision & Impact | M05 → affected consumers | Current revision/safe diff/impact |
| UP-INT-016 | Audit, Personal Preferences & History | M05 ↔ shared services/M04 | Authorized audit/preferences/defaults |
No raw password/session key/reset token/MFA secret in cross-module contract. Trusted context validated at backend. At least one complete grant path; no unrelated action/scope combination.

## Workflows and eligibility
Admission approved (M10/11) → M06 valid student conversion → M05 authorized idempotent account provisioning → activation/password/applicable MFA → M25 own-record portal. No automatic privileged role. If account provisioning fails after valid student creation, reuse existing reference on retry, surface failure; final conversion transaction boundary M06/M10/M11. Teaching assignment M07/M12 + current scoped grant M05 + editable exam/valid candidate/subject M20 required for marks; M03/M26 menus refresh but backend independently checks. Revocation does not delete historical marks. Other valid grant at same scope may retain access. Student enrollment/withdrawal, teacher assignment, staff department/employment, year changes and promotion trigger applicable eligibility recheck; leave not automatic blanket login block; retirement may retain unrelated authorized duty. Source status is distinct from account status. M27 promotion retains user ID and credentials, new enrollment context; exact eligibility per owning module later.

## Events and consumers
| ID | Event family | Source | Consumer | Effect |
|---|---|---|---|---|
| UP-EVT-001 | UserAccountCreated | M05 | M03/M25/M26 | Account availability |
| UP-EVT-002 | UserProfileLinkChanged | M05 | M06–M08/M25/M26 | Profile context |
| UP-EVT-003 | UserAccountLifecycleChanged | M05 | Shared auth/protected modules | Eligibility |
| UP-EVT-004 | RoleDefinitionChanged | M05 | M05/M03 | Role label/registry |
| UP-EVT-005 | UserRoleAssignmentChanged | M05 | Authorization resolver | Effective access |
| UP-EVT-006 | RolePermissionChanged | M05 | Authorization resolver | Role grants |
| UP-EVT-007 | UserAcademicScopeChanged | M05 | M05/M20/M26 | Scope refresh |
| UP-EVT-008 | UserAuthorizationChanged | M05 | Affected consumers | Menu/output/context |
| UP-EVT-009 | AuthenticationSecurityPolicyChanged | M05 | Shared auth | MFA/re-verification |
| UP-EVT-010 | UserCredentialSecurityChanged | M05 | Shared auth/session | Credential-related invalidation |
| UP-EVT-011 | UserSessionRevoked | M05 | Shared session | Cleanup/refresh |
| UP-EVT-012 | UserPreferenceChanged | M05 | Admin/student/teacher UI | Personal UI |
| UP-EVT-013 | StudentEligibilityChanged | M06 | M05 | Student eligibility |
| UP-EVT-014 | TeacherAssignmentChanged | M07 | M05 | Assignment scope |
| UP-EVT-015 | StaffEligibilityChanged | M07/M08/M09 | M05/M04 | Staff access/signatory eligibility |
| UP-EVT-016 | AcademicContextChanged | M04/M12 | M05 | Academic context |
001–012 outbound, 013–016 inbound. EVT-015 reuses StaffEligibilityChanged (SC-EVT-016); EVT-016 consumes applicable M04 year/configuration events rather than duplicate event; M12 contract later. EVT-008 canonical UserAuthorizationChanged maps DASH-EVT-003 and SC-EVT-015. Emit where effective authority changes, no duplicated business effect or cyclic propagation. Consumer fetches current authorized state, not full permission dump. Events are notifications, never authority.

## Shared envelope (M04-08 unchanged)
| Field | Type | Purpose |
|---|---|---|
| event_id | UUID | Unique event |
| event_type | Text | Registered name |
| schema_version | Integer | Contract version |
| source_module | Text | Producer |
| institution_id | UUID | School scope |
| entity_type | Text | Entity category |
| entity_id | UUID | Entity reference |
| configuration_version | Nullable integer | Applicable M04 configuration version |
| academic_scope | Nullable object | Academic reference |
| changed_fields | Structured list/object | Safe changed field identifiers |
| actor_id | Nullable UUID | Trusted actor |
| occurred_at | Timestamp | Occurrence |
| correlation_id | UUID | Related operation |
| change_reference | Nullable UUID | Authorized change reference |
configuration_version is M04 only, not M05 auth revision. event_id maps event_outbox.id; institution_id maps school_id. No secrets or private data. Authorize/revalidate/lock/revision/impact/last-admin → apply + security state + audit + outbox in transaction → commit → dispatch/retry/reconcile. Reuse SC-DB-021/022 event_outbox/event_deliveries; at-least-once with idempotent effect. Rollback no effective event. Out-of-order event fetches current state. Revocation enforced immediately independent of event/cache; concurrent protected write coordinated with source revocation. Exact lock/revision storage M05-08.
## Request fields
| ID | Field | Type |
|---|---|---|
| UP-REQ-001 | Institution Context | Trusted UUID |
| UP-REQ-002 | Acting User/Service Identity | Trusted reference |
| UP-REQ-003 | Consumer Module | Registered code |
| UP-REQ-004 | Integration Contract ID | Registered code |
| UP-REQ-005 | Requested Action | Registered action |
| UP-REQ-006 | Target Entity Type | Allowlisted type |
| UP-REQ-007 | Target Entity Reference | Nullable UUID/reference |
| UP-REQ-008 | Academic Context | Nullable structured reference |
| UP-REQ-009 | Trusted Authentication Context | Protected context |
| UP-REQ-010 | Workflow State/Version Reference | Nullable reference |
| UP-REQ-011 | Expected Change Revision | Nullable revision |
| UP-REQ-012 | Correlation & Operation Reference | Structured reference |
Internal, applicable fields only; no client authority. Validate actor/target/current workflow at execution.

## Response fields
| ID | Field | Type |
|---|---|---|
| UP-RES-001 | Contract ID | Text |
| UP-RES-002 | Response Status | Registered status |
| UP-RES-003 | Authorization Decision | Allowed/Denied/Unavailable where applicable |
| UP-RES-004 | Authorized Data | Object/collection |
| UP-RES-005 | Validated Institution Context | Authorized reference |
| UP-RES-006 | Applied Object/Academic Scope | Structured object |
| UP-RES-007 | Current Authorization Revision | Version reference |
| UP-RES-008 | Effective Authentication State | Safe state |
| UP-RES-009 | Data As Of | Timestamp |
| UP-RES-010 | Authorized Dependency Findings | Collection |
| UP-RES-011 | Safe Reason/Error Code | Nullable code |
| UP-RES-012 | Display Message | Safe text |
Authorization decision separate from service execution result; success is not blanket access. Safe public errors no existence/security state disclosure.

## Statuses
| Status | Meaning |
|---|---|
| SUCCESS | Applicable operation successful |
| DENIED | Insufficient authority |
| INVALID_CONTEXT | Invalid account/institution/target |
| AUTH_REQUIRED | Authentication required |
| SECURITY_STEP_REQUIRED | Password/MFA/re-verification required |
| VALIDATION_FAILED | Input/business validation failed |
| CONFLICT | Record/revision changed |
| SOURCE_UNAVAILABLE | Authoritative dependency unavailable |
| NOT_APPLICABLE | Not applicable |
| PROCESSING_ERROR | Operation failed |

## Existing contract compatibility
M01 INT-003 → INT-001/013; CMS-INT-004 → INT-004/010; CMS-IR-004 → INT-004; DASH-INT-004 and DASH-REQ-014 → INT-005; DASH-EVT-003 → EVT-008; SC-INT-012 → INT-005/010; SC-EVT-015 → EVT-008; SC-EVT-016 → EVT-015; SC-DB-021/022 shared. Preserve prior IDs. M02-T10 scheduled publish rechecks current actor's authority at execution; revoke blocks publication, records safe failure. No new mandatory two-person CMS approval.
M05-07 complete 52 output mappings and readiness requirements retained. Source eligibility independent of account status; admission retry idempotent, promotion retains student account; protected action requires valid current source. Canonical events reused; no revoked permission despite stale cache. 12 outbound/4 inbound, 14 shared envelope fields; authorization revision not M04 configuration_version.

## Original design and reusable UI
## Original design protection
Owner-approved M05-09 design-reference reconciliation (2026-12-09): preserve the entire original CSS cascade, including later reference-aligned overrides, selector specificity and responsive media queries. Effective public root palette: navy #0A2256, blue #0B438A, red #CF0B2B, gold #FFD413, ink #14203D, muted #526176, border #E4E6EE, white #FFFFFF; soft background #FFFAF0; Georgia/Times New Roman serif headings/nav, Arial/Helvetica body clamp(12px,1.03vw,16px)/1.45. Effective dashboard root palette: navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, background #F4F6FA, ink #10192D, muted #566174, border #E0E4EC; white/near-white cards radius 16px; body Segoe UI, Arial, sans-serif clamp(12px,.91vw,15px). Original shell radius 20px, desktop sidebar clamp(212px,15.2vw,250px) with breakpoint overrides (210px at 1051–1350px), topbar clamp(61px,4.3vw,72px), original gradients, active menu #E10B23, red/gold waves, logo and responsive behavior. At <=720px preserve 235px mobile drawer/overlay; <=360px narrow layout. Public breakpoints 1000/800/480px and other original media rules retained. Earlier base CSS values remain in source and may apply to specific selectors; historical documentation values are not a new theme or instructions to override the effective original. Actual CSS is authoritative for component styling. No source change; browser-computed styles and visual regression pending implementation.
Source blobs unchanged: dashboard.html 19da80880d74047c9958117703acfd209f2c9422; index.html 946ced8499c42c3c1997f8425d6eda00c6935c79; assets/school-logo.svg c7887d0a71ad204cb695ed2b0d72828adaa94dd2. Base public #082957/#06458C/#CB0929/#F8CF10 and dashboard #073479/#0753A8/#D70B26/#EDF2F9, Arial base 14px, 236px/69px/14px dimensions remain historical descriptions of earlier CSS, not override instructions. Reconciliation only in master architecture/prompt; no redesign. DP-001–015 and DP-TC-001–010 binding. No new Bangla font without approval. No theme storage. Red/gold brand accents and semantic green preserved.
## Components (logical mappings, not 24 new files)
| ID | Component | Reuse |
|---|---|---|
| UP-UI-001 | Master Sidebar | SC-UI-001 / original |
| UP-UI-002 | Master Topbar | SC-UI-002 |
| UP-UI-003 | School Identity | SC-UI-003 |
| UP-UI-004 | Shared Authentication Layout | M01 shared login |
| UP-UI-005 | Page Header & Breadcrumb | SC-UI-004 |
| UP-UI-006 | User Permission Navigation | Shared settings navigation |
| UP-UI-007 | Summary Card | SC-UI-006 |
| UP-UI-008 | Form Section | SC-UI-008 |
| UP-UI-009 | Text, Email & Mobile Field | SC-UI-009 |
| UP-UI-010 | Password Field | Shared secure input |
| UP-UI-011 | Select & Multi-select | SC-UI-010 |
| UP-UI-012 | Checkbox, Radio & Switch | SC-UI-012 |
| UP-UI-013 | Filter Bar & Date Range | SC-UI-011/014 |
| UP-UI-014 | Data Table & Pagination | SC-UI-015 |
| UP-UI-015 | Profile Lookup | Authorized master search |
| UP-UI-016 | Account Identity & Status | Lifecycle header |
| UP-UI-017 | Role Selector & Permission Matrix | Dynamic registered grants |
| UP-UI-018 | Grant-specific Scope Editor | UP-X-023 dependent selectors |
| UP-UI-019 | Effective Access & Impact | Read-only result/diff |
| UP-UI-020 | Secure MFA/Verification Panel | Enrollment/recovery |
| UP-UI-021 | Session & Audit Detail | Safe records/comparisons |
| UP-UI-022 | Dialog / Drawer | SC-UI-020 |
| UP-UI-023 | Validation & Feedback | SC-UI-021 |
| UP-UI-024 | Report Preview & Export | SC-UI-022 |

## Responsive and common states
Desktop full original shell, horizontal filter bar, multi-column form, complete table; <=1050px wrap and reduce grid density; <=720px original drawer/overlay, stacked forms and accessible scrollable table/action; <=360px narrow single column as needed. Public original breakpoints retained. Keyboard focus return, dialog focus management, descriptive labels, accessible single MFA input and safe feedback; reduced motion respected. Preserve applicable original typography and layout, no arbitrary font change.
States: Loading, Empty, No Match, Validation Error, Restricted, Source Unavailable, Invalid/Expired Context, Conflict, Unsaved Changes, Success (only after commit), Processing Error. Authentication/recovery public feedback generic. No real credential, QR or data in wireframe. No hidden authorization source or false counts.
Original HTML and assets unchanged. Conceptual previews only; full source cascade authoritative, no theme redesign or new database theme fields. Preserve DP-001–015 and DP-TC-001–010.

## Rule register
| Group | ID range | Count |
|---|---|---:|
| Filter | UP-FR-001–020 | 20 |
| Input validation | UP-IV-001–036 | 36 |
| Output | UP-OR-001–030 | 30 |
| Business | UP-BR-001–100 | 100 |
| Integration | UP-IR-001–030 | 30 |
| Database | UP-DBR-001–030 | 30 |
| UI/UX | UP-UX-001–025 | 25 |
| Total | | 271 |
| Business decisions | UP-DEC-001–012 | 12 |
| Constraints | UP-DC-001–028 | 28 |
| Index candidates | UP-IDX-001–018 | 18 |
All individual requirements and acceptance criteria in pinned source register.

## Accepted consistency reconciliation
| ID | Topic | Final interpretation |
|---|---|---|
| UP-REC-001 | Input count 70 to 71 | UP-X-023 added, all former IDs retained |
| UP-REC-002 | Scope storage | user_grant_scopes authoritative; two older views derived |
| UP-REC-003 | User type | users.user_type distinct from role |
| UP-REC-004 | Account lifecycle | Active/inactive plus activation timestamp; security conditions derived |
| UP-REC-005 | Role removal | Dependency-safe retirement; stable identity/history |
| UP-REC-006 | MFA method | TOTP selected, superseding candidate |
| UP-REC-007 | Effective MFA | Mandatory baseline OR applicable institution policy OR account requirement |
| UP-REC-008 | Portal selection | UP-X-010 transient authorized navigation, not grant |
| UP-REC-009 | Personal language | NULL inherits M04 defaults, official settings unchanged |
| UP-REC-010 | Administrative reason | Reuse UP-X-019 in applicable critical actions |
| UP-REC-011 | Security revision | M05 authorization_revision distinct from M04 configuration_version |
| UP-REC-012 | Original design | Complete original CSS cascade authoritative, not base-only values |
| UP-REC-013 | Restricted security pages | P17/P18 reused in restricted mode; no additional page |
| UP-REC-014 | Delegation | Storage approved; exact grant-management UI and registry deferred |
These entries reconcile approved decisions, not new feature approval.

## Findings and carry-forward
| Group | Range | Count |
|---|---|---:|
| Function | UP-DF-001–012 | 12 |
| Structure | UP-PSF-001–008 | 8 |
| Input | UP-IF-001–010 | 10 |
| Output | UP-OF-001–010 | 10 |
| Business | UP-BF-001–010 | 10 |
| Integration | UP-IG-001–012 | 12 |
| Database | UP-DGF-001–012 | 12 |
| UI/UX | UP-UF-001–006 | 6 |
| Total | | 80 |
Recorded overlapping findings, not 80 distinct open defects. Full findings in respective normative docs; no runtime resolution claimed.
| Dependency | Carry-forward |
|---|---|
| Exact registered permissions/delegation/self-approval UI | STEP 00.07 |
| Secure first-admin bootstrap and emergency recovery | Phase 01/02 |
| Django authentication/session framework | Phase 01/02 |
| Verified email, delivery and verification expiry | Phase 01/02 |
| TOTP library, encrypted references, keys, recovery code handling | Phase 01/02 |
| Rate limiting and protected challenge/session-operation binding | Phase 01/02 |
| Coordinated lock order, deadlock and concurrency tests | Phase 01/02 |
| Student identity/portal eligibility | M06 |
| Teacher assignments and exact scope relationships | M07/M12 |
| Employee/employment eligibility | M08/M09 |
| Admission canonical conversion and transaction boundary | M06/M10/M11 |
| Private result identity/publication | M21/M25 |
| Audit retention and report-specific permissions | Later approved security/permission specification |
| Unified DB dictionary/ERD | STEP 00.06 |
| Browser visual regression and Bangla rendering | Implementation verification |
M06–27 detailed contracts subject to later owner approval. No fake source data.

## Proposed implementation ownership
Retain approved M05-02 routes/templates under frontend/shared/auth, frontend/shared/account and frontend/admin_dashboard/pages/user_permissions, shared components. backend/apps/accounts owns models/forms/views/urls/permissions/selectors/validators; services authentication, authorization, user_management, role_management, academic_scope, account_provisioning, recovery, mfa, sessions; migrations/tests. Reuse shared infrastructure. No source files created during Phase 00.

## Test register and future definition of done
| Group | ID range | Count |
|---|---|---:|
| Page inventory | UP-PT-001–014 | 14 |
| Page structure | UP-PST-001–024 | 24 |
| Input | UP-IT-001–032 | 32 |
| Output | UP-OT-001–028 | 28 |
| Business | UP-BT-001–040 | 40 |
| Integration | UP-ITG-001–030 | 30 |
| Database | UP-DBT-001–034 | 34 |
| UI/UX | UP-UT-001–032 | 32 |
| Module total | | 234 |
| Project-wide design | DP-TC-001–010 | 10 |
Runtime tests executed: 0. Future acceptance requires all 38 functions, 18 pages, 12 dialogs, 71 inputs, 52 outputs, current authorization/scopes, security/lifecycle, approved constraints, transactions and cross-module integrations, applicable tests passing, visual regression, reviewed source, verified GitHub commit and owner implementation acceptance. Documentation acceptance is not software acceptance.

## Status
M05 requirements 10/10 accepted; overall 5/27 (18.52%), 22 remaining. M06-01 Function List proposal authorized only. All implementation, migration and runtime verification pending. No source/asset changes.
