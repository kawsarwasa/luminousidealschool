# M05 — User & Permission Management: Page Inventory
- M05-02 / Phase 00 STEP 00.02 / Revision 01; APPROVED by owner 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ১৮টি Page Inventory, ৩৮টি Function-to-Page Mapping, ৫টি Admin Navigation Group, ১২টি Modal/Drawer/Dialog, ১৪টি Page Acceptance Criteria, Proposed Routes, File Ownership, Security ও Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-02 Documentation Push করে যাচাই করো। এরপর M05-03 Page Structure ও Filter Applicability-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Function List](01_Function_List.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M01](../M01_Public_Website_Final_Specification_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04](../M04_School_Configuration/10_Final_Specification_V1.0.md).
- One Basic package; 18 logical pages (6 authentication, 3 user, 2 role/permission, 4 security/audit, 3 personal), 38 function mappings, 5 admin navigation groups, 12 dialogs, 14 acceptance criteria. No implementation or DB changes.

## Approved logical page inventory and proposed routes
Template paths relative to frontend/. Proposed URLs, not live routes. Angle bracket id is a route placeholder.
| Page ID | Page | Group | Route | Template | Purpose |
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

M01 P23 /login/ is reused as UP-P01, not a duplicate. Coordinate earlier M01 login template ownership: one effective template and service; shared path finalization Phase 01. P08 create/edit share template; P09 contextual detail. P14 own and authorized admin target context; exact parameter/object policy later. P06 only for multiple authorized portals; zero authorized portals cannot enter any portal. Shared authentication/personal templates reused across admin/student/teacher, no separate credential systems. Role names dynamic; stable registered permissions determine access, not labels.

## Approved function-to-page mapping
| Function ID | Function | Assigned page/shared responsibility |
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
UPF-002 shared account menu action; UPF-026/027 backend enforcement everywhere, no standalone page.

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

## Page access and security
P01 unauthenticated or applicable auth context; P02 public rate-limited recovery request with non-enumerating response; P03/P04 valid expiring single-use reset/activation context; P05 partial authentication; P06 authenticated multiple authorized portals. P07–09 explicit user management permission; P10 role management; P11 explicit permission management; P12 privileged security; P13 own or authorized admin history; P14 own or explicit target scope; P15 audit view; P16–18 own account/credential/recovery context as applicable. Admin recovery explicit authorization and target validation. No raw password, reset/session/MFA secret shown in admin UI, list, audit or export; own enrollment secret only through authorized secure setup as applicable. Effective permission read-only, no user self-escalation; backend institution and object scope apply to each action and direct URL. Role CRUD and assignment guard last-admin access. Role names not hardcoded; only registered applicable actions (no arbitrary permission codes). Role permissions group by module, searchable, include separate review/approve/apply/self-approval/publish/export/download/print where valid. Exact action registry and policy later. Audit history read-only, reuse critical_events. Source dependency unavailable distinct from empty. User count samples and role count samples illustrative only; multi-role counts may overlap.

## File ownership and design
Shared auth/account templates and admin templates per page inventory; backend/apps/accounts/ models.py, forms.py, views.py, urls.py, permissions.py, selectors.py, validators.py, services/, migrations/, tests/ proposed. Authentication, user/role, permission resolution, session/security recovery services; exact implementation later. No app files created. Original index.html/dashboard.html and assets/school-logo.svg protected under DP-001–015 and DP-TC-001–010. Original blue gradients, red active menu, red/gold waves, 236px sidebar, 69px topbar, 14px card radius, Arial/Helvetica and scoped font stack; public site retains original distinct style. No new theme. Conceptual previews not browser screenshots; sample data/permission codes not approved actual policy. Exact login institution resolution, recovery channel, MFA method, protected role policy and permission codes deferred.

## Page acceptance criteria
| ID | Requirement |
|---|---|
| UP-PT-001 | 18 logical page coverage |
| UP-PT-002 | 38 function mapping coverage |
| UP-PT-003 | No duplicate M01 login/authentication page or service |
| UP-PT-004 | Correct authorized portal redirect |
| UP-PT-005 | Same editor for create/edit |
| UP-PT-006 | Dynamic role create/edit/remove |
| UP-PT-007 | Multiple role assignment/revocation |
| UP-PT-008 | Show only valid module-specific permissions |
| UP-PT-009 | Academic scope and effective permissions separate |
| UP-PT-010 | Prevent unauthorized page/direct URL access |
| UP-PT-011 | Protect recovery and session actions |
| UP-PT-012 | 12 dialogs correctly mapped |
| UP-PT-013 | Preserve original design/navigation |
| UP-PT-014 | Desktop/tablet/mobile compatibility |
14 planned tests, not executed. M05-03 Page Structure & Filter Applicability proposal authorized only.
