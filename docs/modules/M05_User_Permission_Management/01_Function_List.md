# M05 — User & Permission Management: Function List
- M05-01 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ৩৮টি Function, ১২টি Dependency Findings, Role ও Object-level Permission Architecture, Single Administrator ও Multi-user Approval, Account Security, Module Integration এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-01 Documentation Push করে যাচাই করো। এরপর M05-02 Page Inventory-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- Normative sources: [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M01](../M01_Public_Website_Final_Specification_V1.0.md), [M02](../M02_Content_Management_System_Final_Specification_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04](../M04_School_Configuration/10_Final_Specification_V1.0.md).
- One Basic package, 27 modules, shared Django authentication/authorization. No implementation or schema change.

## Approved 38 functions
| ID | Function | Responsibility |
|---|---|---|
| UPF-001 | User Login | Verify credentials, active account, applicable MFA and security restrictions; generic failure response. |
| UPF-002 | User Logout | Securely terminate current session. |
| UPF-003 | Change Own Password | Verify current password; change securely. |
| UPF-004 | Request Password Reset | Initiate via authorized verified recovery method. |
| UPF-005 | Complete Password Reset | Validate expiring single-use token; reset securely. |
| UPF-006 | Initial Account Activation & Password Change | Secure activation and required initial password change. |
| UPF-007 | View & Search Users | Authorized list, search and filters. |
| UPF-008 | View User Details | Account status, linked profile, roles and authorized details. |
| UPF-009 | Create User Account | Create authorized user type; no public self-registration. |
| UPF-010 | Edit User Account | Authorized username, email, mobile and account information. |
| UPF-011 | Link User Profile | Reference existing student or staff; no duplicate person master. |
| UPF-012 | Activate User Account | Restore authorized account access. |
| UPF-013 | Deactivate User Account | Block future login and effective sessions; retain historical records. |
| UPF-014 | Administrative Password Reset | Initiate authorized secure recovery, no disclosure of passwords. |
| UPF-015 | View & Search Roles | List roles and assignments. |
| UPF-016 | Create Role | Dynamic institution-defined roles. |
| UPF-017 | Edit Role | Edit role name and description subject to protected administration. |
| UPF-018 | Remove Role | Dependency validation before safe removal of unused role. |
| UPF-019 | Assign Multiple Roles | Assign multiple authorized roles to one account. |
| UPF-020 | Revoke Assigned Role | Remove assignment and re-evaluate authorization. |
| UPF-021 | View Module & Action Registry | Read approved 27-module and valid action registry; no arbitrary module/action creation. |
| UPF-022 | Configure Role Permissions | Assign applicable module/action permissions. |
| UPF-023 | Assign Class Scope | Authorize academic class/section scope. |
| UPF-024 | Assign Subject Scope | Authorize subject scope. |
| UPF-025 | View Effective User Permissions | Resolve role union and valid scopes/restrictions. |
| UPF-026 | Enforce Institution Scope | Backend cross-school isolation. |
| UPF-027 | Enforce Object-level Permission | Backend record-level authorization. |
| UPF-028 | Configure Approval & Apply Permissions | Review/approve/apply and explicit self-approval authority. |
| UPF-029 | Configure Export & Print Permissions | Separate report export/download/official print rights. |
| UPF-030 | Configure Privileged MFA Requirement | Manage applicable privileged MFA requirement. |
| UPF-031 | Enroll & Verify MFA | Secure credential enrollment and authentication verification. |
| UPF-032 | Secure MFA Recovery | Authorized recovery/reset/revocation. |
| UPF-033 | View Login History | Authorized login success/failure and related security history. |
| UPF-034 | View Active Sessions | Authorized session metadata. |
| UPF-035 | Revoke User Sessions | Revoke selected or all applicable sessions. |
| UPF-036 | View User & Permission Audit History | Authorized account/role/permission/security audit. |
| UPF-037 | Manage Personal Preferences | Personal UI language/display preferences; not official document policy. |
| UPF-038 | Resolve Authorized Portal Access | Resolve Admin/Teacher/Student access and applicable portal context. |

Groups: Authentication 001–006 (6); Account 007–014 (8); Role 015–020 (6); Permission & Scope 021–029 (9); MFA & Recovery 030–032 (3); Session/Audit/Preferences 033–038 (6). Backend enforcement UPF-026/027 does not require standalone pages.

## Dynamic roles and authorization
Owner's preceding clarification: roles are dynamic, editable names and institution-defined roles, multiple roles per account; Admin/Teacher/Student may be initial defaults, not fixed display-name checks. User type/profile identity distinct from role. User type storage and exact seed/protected role rules deferred; preserve stable role identity and protected administrative access, no last-admin lockout or privilege escalation. Examples Principal, Teacher, Exam Controller, Admission Officer, Content Editor/Publisher, Office Staff, Student, School Administrator are illustrative, not final seed matrix. Authorization uses stable registered permissions, account status, institution and applicable object/academic scope, workflow constraints; default deny, valid role union within scope. Do not combine independent class and subject lists into unauthorized Cartesian product: teacher assigned VI Mathematics and VII English cannot enter VI English or VII Mathematics. M07/M12 teaching assignment and M20 exam context govern. Student own linked record and published status only; no other student/private/unpublished data. UI visibility not backend enforcement. No duplication of person masters. Unlinked authorized administrator supported.

## Approval
Single administrator can prepare, approve and apply only with explicit authority AND permitted self-approval policy; independent review requirement cannot be bypassed. Multi-user operator/reviewer/apply roles supported. Edit ≠ approve ≠ apply; exact policy and codes in later steps and Phase 00.07. Export/download/print distinct as applicable. M04 SC-INT-012 and SC-EVT-015; M03 DASH-EVT-003 compatibility. Dynamic roles do not allow arbitrary action registry creation.

## Security and lifecycle
Django password hash, never plaintext/exported; secure expiring single-use reset; verified recovery channel pending; no SMS gateway or paid service added. TOTP illustrative candidate, actual MFA method/recovery/library deferred. Privileged MFA requirement, secure enrollment and recovery; session expiry/revoke and cache invalidation. Deactivation blocks login and effective sessions, preserves student/staff/history. Role/scope changes re-evaluate effective access; password reset revokes applicable old sessions; MFA policy change requires applicable authentication revalidation (precise session policy later); personal locale changes personal UI only. Common auth for all three portals, authorized context selection considered in inventory. No duplicate auth systems.

## Cross-module authorization coverage
| Module | Concern |
|---|---|
| M01 | Public Website: public/protected information |
| M02 | CMS: edit/publish/unpublish |
| M03 | Admin Dashboard: KPI/menu/report scope |
| M04 | School Configuration: edit/approve/apply |
| M05 | User & Permission: account/role/privilege |
| M06 | Student Management: student record |
| M07 | Teacher Management: profile/assignment |
| M08 | Employee Management: employee record |
| M09 | HR: sensitive HR data |
| M10 | Manual Admission: create/process |
| M11 | Online Admission: applicant identity/review |
| M12 | Class & Subject: academic structure |
| M13 | Curriculum & Syllabus: edit/approval |
| M14 | Manual Class Routine: edit/publication |
| M15 | Automatic Class Routine: generate/approve/publish |
| M16 | Printable ID Card: generate/print |
| M17 | Question Bank: question access/approval |
| M18 | Manual Question Paper: restricted access |
| M19 | Automatic Question Generator: generate/review/export |
| M20 | Examination: setup/marks entry |
| M21 | Automatic Result: calculate/approve/publish |
| M22 | Marksheet: authorized result document |
| M23 | Admit Card: candidate access |
| M24 | Automatic Seat Plan: generate/review/print |
| M25 | Student Portal: own records |
| M26 | Teacher Portal: assigned academic access |
| M27 | Student Promotion: authorized promotion |
No actual permission codes approved beyond existing contracts; applicable action registry reviewed per module.

## Baseline storage and inputs
13 master-design tables: users, user_profiles, roles, permissions, user_roles, role_permissions, user_class_scopes, user_subject_scopes, login_events, user_sessions, password_reset_tokens, mfa_credentials, user_preferences. Reuse shared critical_events, event_outbox, event_deliveries where applicable. No new table proposal here. UP-001–018 remain unchanged; user type, student/staff, display name, username, email, mobile, initial password/activation, confirmation, roles, status, class scope, subject scope, role name, description, module, action permission, force password change, MFA. Exact fields and storage later.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| UP-DF-001 | User type | UP-001 exists but no direct users column; determine role/profile derivation or storage later. |
| UP-DF-002 | Username uniqueness | School-wise uniqueness; institution-specific login resolution/deployment model pending. |
| UP-DF-003 | First administrator | Secure bootstrap and last effective administrator protection. |
| UP-DF-004 | Profile linking | M06–M08 authoritative student/staff references. |
| UP-DF-005 | Class/subject scopes | Separate scope tables do not imply Cartesian product; verify actual teaching assignments. |
| UP-DF-006 | Multiple roles | Valid role union, scope restrictions, no escalation. |
| UP-DF-007 | Approval and self-approval | M04 workflow and M02 publication policy; exact authority later. |
| UP-DF-008 | Password recovery | Verified recovery channel, expiry and secure reset. |
| UP-DF-009 | Privileged MFA | Applicable categories, secure credential storage and recovery. |
| UP-DF-010 | Session revocation | Django session integration and cache invalidation. |
| UP-DF-011 | Protected result access | M01/M21/M25 identity verification contract. |
| UP-DF-012 | Permission registry | M01–M27 full action matrix and Phase 00.07 fixtures. |
12 findings retained, not claimed resolved.

## Design and architecture
Original index.html/dashboard.html and SVG logo, DP-001–015 and DP-TC-001–010, red/blue/gold, original typography and shared dashboard shell. Proposed frontend/admin_dashboard pages/components/css/js, public website and separate student/teacher portal presentation, backend/apps/accounts (authentication, not financial accounts), forms/views/urls/services/permissions/migrations/tests; actual files deferred. Conceptual login/dashboard samples are not final page/KPI decisions. Scope excludes public self-registration, guardian portal, accounting, biometric/RFID, SMS gateway, separate audit module, new theme. M05-02 Page Inventory proposal authorized, not approved. No source change.
