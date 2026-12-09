# M05 — User & Permission Management: Page Structure & Filter Applicability
- M05-03 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ১৮টি Page Structure, ৭৩টি Page Section, ১৬টি Filter/Context Control, ১৮টি Baseline Input Placement, ১২টি Dialog Structure, ২০টি Filter Rule, ২৪টি Page Structure Acceptance Test, ৮টি Dependency Findings, Common Page States, Security ও Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-03 Documentation Push করে যাচাই করো। এরপর M05-04 Input Specification-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Function List](01_Function_List.md), [Page Inventory](02_Page_Inventory.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md).
- 18 pages, 73 sections (20+17+9+16+11), 38 function mappings, 16 filter/context/navigation controls, 18 baseline input placements, 12 dialogs, 20 rules, 24 tests, 8 findings. No new page/table or implementation. All examples conceptual.

## Common structure and protected design
Reuse original admin sidebar/topbar, logo, typography and blue/red/gold palette, 236px sidebar, 69px topbar, white cards radius 14px, #EDF2F9 background, DP-001–015 and DP-TC-001–010. Public index.html keeps separate original palette/typography. Administrative content: header/actions, applicable summary/context, applicable filters, main form/table, pagination/feedback. Auth/personal pages use shared layout suited to context. Responsive desktop/tablet/mobile, accessible labels and controls; no new theme.

## 73 approved page sections
| Section ID | Section | Content |
|---|---|---|
| UP-P01-S01 | School Branding | Original logo, school name |
| UP-P01-S02 | Login Form | Username, password |
| UP-P01-S03 | Authentication Actions | Login, forgot password |
| UP-P01-S04 | Feedback & Navigation | Validation, security feedback, back to website |
| UP-P02-S01 | Recovery Introduction | School branding and instructions |
| UP-P02-S02 | Recovery Request | Authorized account identifier |
| UP-P02-S03 | Feedback & Actions | Submit, generic response, back to login |
| UP-P03-S01 | Reset Context | Token validity and recovery context |
| UP-P03-S02 | Password Form | New password, confirmation |
| UP-P03-S03 | Completion & Feedback | Reset, error, login navigation |
| UP-P04-S01 | Activation Context | Valid initial activation |
| UP-P04-S02 | Account Information | Authorized identity |
| UP-P04-S03 | Initial Password Setup | New password, confirmation |
| UP-P04-S04 | Activation Actions | Validate, activate, continue |
| UP-P05-S01 | Verification Context | Partial authentication |
| UP-P05-S02 | MFA Verification Form | Approved method control |
| UP-P05-S03 | Actions & Feedback | Verify, secure recovery, cancel |
| UP-P06-S01 | Authenticated Identity | Name and school context |
| UP-P06-S02 | Authorized Portal List | Authorized cards |
| UP-P06-S03 | Selection & Account Actions | Continue, logout, access feedback |
| UP-P07-S01 | Page Header | User management, add user |
| UP-P07-S02 | Account Summary | Total, active, inactive users |
| UP-P07-S03 | Search & Filter | Search, user type, role, status |
| UP-P07-S04 | User Data Table | Authorized account information/actions |
| UP-P07-S05 | Pagination & Feedback | Count, pagination, empty/error |
| UP-P08-S01 | Account Identity | User type, linked profile, display name |
| UP-P08-S02 | Login & Contact | Username, email, mobile |
| UP-P08-S03 | Initial Credential Setup | Initial password/activation, confirmation |
| UP-P08-S04 | Role Assignment | Multiple dynamic roles |
| UP-P08-S05 | Security & Status | Status, force password change, MFA |
| UP-P08-S06 | Form Actions | Save, cancel, validation, feedback |
| UP-P09-S01 | User Identity & Header | User information/status/actions |
| UP-P09-S02 | Overview | Linked profile, contact, account metadata |
| UP-P09-S03 | Assigned Roles | Multiple roles, assign/revoke |
| UP-P09-S04 | Academic Scope | Class, section, subject assignment |
| UP-P09-S05 | Effective Access | Calculated permission and source |
| UP-P09-S06 | Security Actions | Lifecycle, password reset, MFA recovery |
| UP-P10-S01 | Header & Actions | Role management, create role |
| UP-P10-S02 | Role Search | Name/description |
| UP-P10-S03 | Role Data Table | Role info, assigned users, actions |
| UP-P10-S04 | Pagination & Feedback | Count, loading, error, empty |
| UP-P11-S01 | Role Context | Selected role, description |
| UP-P11-S02 | Registry Search | Search, module filter |
| UP-P11-S03 | Permission Matrix | Expandable registered module/action groups |
| UP-P11-S04 | Change Summary | Added/removed permissions, impact |
| UP-P11-S05 | Actions & Feedback | Save, cancel, confirmation, conflict/error |
| UP-P12-S01 | Security Header | Authorized security context |
| UP-P12-S02 | MFA Requirement | Applicable privileged user policy |
| UP-P12-S03 | Recovery Administration | Authorized target account recovery |
| UP-P12-S04 | Actions & Feedback | Confirm, save, warning |
| UP-P13-S01 | Header & Access Context | Own or authorized admin |
| UP-P13-S02 | Filter Bar | Target user, date range, login outcome |
| UP-P13-S03 | Login History Table | Authorized authentication metadata |
| UP-P13-S04 | Pagination & Feedback | Count, loading, empty, error |
| UP-P14-S01 | Header & Session Context | Own/authorized target |
| UP-P14-S02 | Active Session List | Authorized metadata |
| UP-P14-S03 | Session Actions | Revoke selected/applicable sessions |
| UP-P14-S04 | Confirmation & Feedback | Impact and current session behavior |
| UP-P15-S01 | Header | Authorized audit context |
| UP-P15-S02 | Filter Bar | Category, action, actor, target, date range |
| UP-P15-S03 | Audit Data Table | Authorized change history |
| UP-P15-S04 | Change Detail & Pagination | Before/after summary, page controls |
| UP-P16-S01 | Personal Identity | Own account, linked profile |
| UP-P16-S02 | Account Details | Authorized read-only details |
| UP-P16-S03 | Personal Preferences | Personal language/display |
| UP-P16-S04 | Save & Feedback | Save preferences, cancel |
| UP-P17-S01 | Security Context | Own account and instructions |
| UP-P17-S02 | Password Change Form | Current/new/confirm password |
| UP-P17-S03 | Actions & Feedback | Validate, change, result |
| UP-P18-S01 | MFA Status | Enrollment and applicable requirement |
| UP-P18-S02 | Enrollment & Verification | Approved secure setup |
| UP-P18-S03 | Recovery & Revocation | Authorized recovery/credential action |
| UP-P18-S04 | Actions & Feedback | Verify, confirm, warning |

## Page-specific behavior
P01 reuses M01 P23 /login/; required activation/password change/MFA before protected access. Institution resolution pending UP-DF-002. P02 rate-limited generic response, no existence disclosure; verified recovery method pending. P03 invalid/expired/used token blocks reset. P04 not public registration; authorized initial activation only. P05 partial authentication never full access; method/code length deferred. P06 zero portals deny protected access, one direct redirect, multiple only authorized cards; selection is navigation not filter.
P07 full table: user ID, display name, username, user type, linked profile, assigned roles, status, last login (Never if absent), authorized actions. Summary unique authorized institution accounts; filtered matching count separate; active/inactive partition conditional on later approved lifecycle. Search/type/role/status; count/pagination.
P08 same create/edit template; profile lookup not list filter. User type/profile protected, username required/generated per policy, initial credential/confirmation only applicable setup; never show old password; roles/status/force-change/MFA permission-gated, lifecycle action validation not bypassed by dropdown. 
P09 four tabs Overview/Roles/Academic Scope/Effective Access; security actions header/action area. Academic year context; verify actual class-section-subject combinations and teaching assignments, never Cartesian product. Effective table module, action, applicable role source, academic/object scope, decision Allowed/Denied/Source Unavailable, safe reason. Read-only calculation; not manually editable.
P10 table role name, description, unique assigned user count, edit/permissions/remove actions. Stable identity on rename, dependency and last-admin checks.
P11 selected role, searchable expandable module groups, valid registered actions only, separate applicable approve/apply/self-approval/publish/export/print, before/after and affected users; filtered/hidden grants preserved, backend validation of full change, no implicit sensitive grant. 
P12 privileged MFA requirement and authorized recovery target lookup, not preference or list filter. Cannot bypass mandatory MFA.
P13 own or authorized admin context; table time, reliable user reference (unknown allowed), outcome, safe event summary, authorized reliable IP. No account fabrication or secrets.
P14 own or authorized admin target; safe session reference, created/expiry, current indicator; browser/device/last activity only if reliable. Revoke selected/applicable; current session impact. Own mode cannot target other users. 
P15 read-only shared critical_events; timestamp, actor, category, action, target, sanitized previous/new summaries; schema adequacy deferred M05-08. No new table/column now.
P16 own read-only account details, editable personal preferences only; no role/type/scope changes, official M04 settings unchanged. P17 current/new/confirm password, session policy M05-06. P18 enrollment/recovery/credential revocation under mandatory MFA policy; exact method/storage/recovery deferred.

## 38 retained function mappings
| Function | Name | Page/shared responsibility |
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
Five navigation groups and route/template ownership retained M05-02; UPF-002 shared logout, UPF-026/027 backend enforcement.

## Filter/context/navigation inventory
| ID | Control | Pages |
|---|---|---|
| UP-FLT-001 | Search Keyword | P07/P09/P10/P11 |
| UP-FLT-002 | User Type | P07 |
| UP-FLT-003 | Assigned Role Filter | P07 |
| UP-FLT-004 | Account Status | P07 |
| UP-FLT-005 | Selected Role Context | P11 |
| UP-FLT-006 | Module Filter | P09/P11 |
| UP-FLT-007 | Academic Year Context | P09 |
| UP-FLT-008 | Target User Context | P13/P14 |
| UP-FLT-009 | Date Range | P13/P15 |
| UP-FLT-010 | Login Outcome | P13 |
| UP-FLT-011 | Audit Category | P15 |
| UP-FLT-012 | Audit Action | P15 |
| UP-FLT-013 | Actor Reference | P15 |
| UP-FLT-014 | Target Object Reference | P15 |
| UP-FLT-015 | Pagination | P07/P10/P13/P14/P15 |
| UP-FLT-016 | Authorized Sorting | P07/P10/P13/P14/P15 |
005,007,008 context; 015 pagination,016 sorting; remaining 11 actual filters. Only P07/09/10/11/13/14/15 use these controls. P01–06/P08/P12/P16–18 have no list filter. P09 search/module applies to effective access, year to applicable scope; P11 role context validated; P13/14 own target fixed, admin only authorized target. Form lookups (profile, roles, portal, MFA recovery target) not list filters; M05-04 input IDs later.

## Baseline input placement
| ID | Field | Page/section |
|---|---|---|
| UP-001 | User Type | P08-S01 |
| UP-002 | Student/Staff Reference | P08-S01 |
| UP-003 | Display Name | P08-S01 |
| UP-004 | Username | P08-S02 |
| UP-005 | Email | P08-S02 |
| UP-006 | Mobile | P08-S02 |
| UP-007 | Initial Password/Activation | P08-S03 |
| UP-008 | Confirmation | P08-S03 |
| UP-009 | Roles | P08-S04/P09-S03 |
| UP-010 | Account Status | P08-S05; lifecycle P07/P09 |
| UP-011 | Class Scope | P09-S04 |
| UP-012 | Subject Scope | P09-S04 |
| UP-013 | Role Name | P10/MD-004 |
| UP-014 | Role Description | P10/MD-004 |
| UP-015 | Module | P11-S03 |
| UP-016 | Action Permission | P11-S03 |
| UP-017 | Force Password Change | P08-S05 |
| UP-018 | MFA | P08-S05/P12-S02/P18-S01 context |
UP-018 account requirement, institutional policy and personal enrollment are distinct; detailed mapping later. New auth/password/recovery/preferences control IDs deferred M05-04. No new field ID here.

## Dialog structures
| ID | Dialog | Parent | Content | Action |
|---|---|---|---|---|
| UP-MD-001 | Activate/Deactivate Account | P07/P09 | User, current/proposed status, impact | Confirm |
| UP-MD-002 | Admin Password Reset | P09 | Target account, recovery context, impact | Initiate reset |
| UP-MD-003 | Link Profile | P08/P09 | Profile type, authorized search, selected reference | Link |
| UP-MD-004 | Create/Edit Role | P10 | Role name, description | Save |
| UP-MD-005 | Remove Role | P10 | Role, assigned users, dependency | Confirm removal |
| UP-MD-006 | Assign Roles | P09 | User, current/proposed roles | Assign |
| UP-MD-007 | Revoke Role | P09 | User, selected role, access impact | Revoke |
| UP-MD-008 | Academic Scope | P09 | Applicable year, class/section, subject references | Save scope |
| UP-MD-009 | Permission Change | P11 | Previous/proposed permissions, affected users, restrictions | Confirm change |
| UP-MD-010 | Session Revocation | P14 | Target sessions, current session impact | Revoke |
| UP-MD-011 | Admin MFA Recovery | P09/P12 | Target user, eligibility, recovery verification | Initiate recovery |
| UP-MD-012 | MFA Reset/Revocation | P18 | Own credential context, policy restriction, verification | Confirm |
Confirmation does not authorize; recheck actor, target, current state, dependencies and last-admin protection on apply. Deactivation blocks login/session access, preserves history.

## Common states and security
Loading, Empty, No Match, Validation Error, Restricted, Source Unavailable, Invalid/Expired Context, Conflict, Unsaved Changes, Success, Processing Error. Safe generic authentication/recovery errors, inline applicable validation, no false success, no partial MFA as full authentication. Authorized account data only; backend school/object/action scope before data delivery, no privilege escalation, verify valid class-subject combinations, own-record student restriction, verified recovery, authorized session targets, registered permissions, sanitized read-only audit, no admin edits via preferences. No credential secrets in search/history/export; sample layout/counts not real institution data.

## Filter/context rules
| ID | Requirement |
|---|---|
| UP-FR-001 | Only applicable page filters |
| UP-FR-002 | Authorize scope before filtering |
| UP-FR-003 | Never trust client institution scope |
| UP-FR-004 | Search authorized fields only |
| UP-FR-005 | Role filter uses dynamic role registry |
| UP-FR-006 | User type and role filters separate |
| UP-FR-007 | Combine applicable filters |
| UP-FR-008 | Deduplicate multi-role users |
| UP-FR-009 | List filters do not change summary scope |
| UP-FR-010 | Filter changes reset pagination to first page |
| UP-FR-011 | Pagination/sort only authorized records |
| UP-FR-012 | Reject invalid date range |
| UP-FR-013 | Date filters follow effective timezone |
| UP-FR-014 | Revalidate scope on academic year context change |
| UP-FR-015 | Reauthorize target user context changes |
| UP-FR-016 | Filtered matrix preserves hidden permissions |
| UP-FR-017 | Warn about unsaved changes before context changes |
| UP-FR-018 | Clear filters restores authorized default context |
| UP-FR-019 | Distinguish empty/restricted/source unavailable |
| UP-FR-020 | No password/token/MFA secret search or filtering |

## Page structure acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| UP-PST-001 | Page coverage | 18 pages |
| UP-PST-002 | Section coverage | 73 unique sections |
| UP-PST-003 | Function coverage | 38 functions retained |
| UP-PST-004 | Login layout | Reuse M01 shared login |
| UP-PST-005 | Password recovery | No account existence disclosure |
| UP-PST-006 | Invalid reset | Blocked |
| UP-PST-007 | Partial MFA | No protected access |
| UP-PST-008 | Single portal | Direct authorized redirect |
| UP-PST-009 | Multiple portals | Only authorized portals |
| UP-PST-010 | User filters | Correct authorized records |
| UP-PST-011 | Multiple role count | No duplicate user |
| UP-PST-012 | Create/edit | Conditional placement |
| UP-PST-013 | Existing password | Never shown in edit |
| UP-PST-014 | Academic scope | Wrong class-subject combination denied |
| UP-PST-015 | Effective permission | Read-only calculated output |
| UP-PST-016 | Role rename | Valid access retained |
| UP-PST-017 | Matrix filter | Hidden permissions preserved |
| UP-PST-018 | Last administrator | Prevent lockout |
| UP-PST-019 | Login history | Correct date and outcome |
| UP-PST-020 | Session target | Unauthorized target denied |
| UP-PST-021 | Audit | Read-only, no credential secrets |
| UP-PST-022 | Preferences | School-wide setting unchanged |
| UP-PST-023 | Dialogs | 12 correct placements |
| UP-PST-024 | Responsive design | Original theme and accessible layout |
38 cumulative test requirements (14+24), zero runtime tests executed.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| UP-PSF-001 | Login institution resolution | M05-04/06 |
| UP-PSF-002 | Recovery identifier/channel | M05-04/06 |
| UP-PSF-003 | User type vs role storage | M05-08 |
| UP-PSF-004 | Academic year and valid class-subject scope | M05-06/07/08 |
| UP-PSF-005 | MFA policy vs personal enrollment | M05-04/06/08 |
| UP-PSF-006 | Device/session metadata availability | M05-05/08 |
| UP-PSF-007 | Audit before/after storage | M05-07/08 |
| UP-PSF-008 | M01 shared login template ownership | M05-07/Phase 01 |
12 earlier UP-DF retained. Eight new observations not resolved. M05-04 Input Specification proposal authorized only; no code, migration or source change.
