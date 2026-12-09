# M05 — User & Permission Management: UI/UX Wireframe
- M05-09 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ১৮টি UI/UX Wireframe, ৭৩টি Page Section, ৫টি Navigation Group, ১২টি Dialog, ৭১টি Input/Control Placement, ৫২টি Output Coverage, ২৪টি Reusable Component, ২৫টি UI/UX Rule, ৩২টি Acceptance Test, ৬টি Consistency Finding, Responsive Layout, Common States এবং Original Design Protection অনুমোদন করছি। বিদ্যমান index.html ও dashboard.html-এর কার্যকর CSS Cascade অনুযায়ী Architecture Specification ও Master Prompt-এর Design Reference সমন্বয় করো। নতুন GitHub Push Policy অনুযায়ী M05-09 Documentation, Progress Tracker, Change Log এবং অনুমোদিত Design Reference Documentation Push করে যাচাই করো। এরপর M05-10 Final Documentation তৈরি করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Page inventory](02_Page_Inventory.md), [Sections](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Business rules](06_Business_Rules.md), [Integration](07_Module_Integration.md), [Database](08_Database_Mapping.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [Master prompt](../../master/School_AI_Master_Prompt.txt), [M04 UI](../M04_School_Configuration/09_UI_UX_Wireframe.md).
- 18 wireframes, 73 sections, 5 navigation groups, 12 dialogs, 71 input/control IDs, 52 output IDs, 24 component mappings, 25 UX rules, 32 acceptance tests, 6 findings, 11 common states. Conceptual previews only; all sample names/counts/QRs/brand placeholders illustrative, not live records or screenshots. No new logical page/table/code.

## Original design protection
Owner-approved M05-09 design-reference reconciliation (2026-12-09): preserve the entire original CSS cascade, including later reference-aligned overrides, selector specificity and responsive media queries. Effective public root palette: navy #0A2256, blue #0B438A, red #CF0B2B, gold #FFD413, ink #14203D, muted #526176, border #E4E6EE, white #FFFFFF; soft background #FFFAF0; Georgia/Times New Roman serif headings/nav, Arial/Helvetica body clamp(12px,1.03vw,16px)/1.45. Effective dashboard root palette: navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, background #F4F6FA, ink #10192D, muted #566174, border #E0E4EC; white/near-white cards radius 16px; body Segoe UI, Arial, sans-serif clamp(12px,.91vw,15px). Original shell radius 20px, desktop sidebar clamp(212px,15.2vw,250px) with breakpoint overrides (210px at 1051–1350px), topbar clamp(61px,4.3vw,72px), original gradients, active menu #E10B23, red/gold waves, logo and responsive behavior. At <=720px preserve 235px mobile drawer/overlay; <=360px narrow layout. Public breakpoints 1000/800/480px and other original media rules retained. Earlier base CSS values remain in source and may apply to specific selectors; historical documentation values are not a new theme or instructions to override the effective original. Actual CSS is authoritative for component styling. No source change; browser-computed styles and visual regression pending implementation.
Source blobs unchanged: dashboard.html 19da80880d74047c9958117703acfd209f2c9422; index.html 946ced8499c42c3c1997f8425d6eda00c6935c79; assets/school-logo.svg c7887d0a71ad204cb695ed2b0d72828adaa94dd2. Base public #082957/#06458C/#CB0929/#F8CF10 and dashboard #073479/#0753A8/#D70B26/#EDF2F9, Arial base 14px, 236px/69px/14px dimensions remain historical descriptions of earlier CSS, not override instructions. Reconciliation only in master architecture/prompt; no redesign. DP-001–015 and DP-TC-001–010 binding. No new Bangla font without approval. No theme storage. Red/gold brand accents and semantic green preserved.

## Approved page routes and ownership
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

## Navigation and shell
| Group | Pages |
|---|---|
| User Accounts | P07/P08/P09 |
| Roles | P10 |
| Permissions | P11 |
| Security | P12/P13/P14 |
| Audit History | P15 |
Settings → User & Permission; no new top-level menu or logical landing page. P08/09 contextual, P11 selected-role context. Original complete sidebar/topbar, branding and waves retained; conceptual illustrations can show abbreviated navigation only. Topbar account menu includes own account, password, MFA, sessions, authorized switch portal, logout. Shared P14/P16–18 use current authorized portal shell; restricted auth mode has no protected navigation.

## Page wireframes (layout and behavior)
| ID | Page | Section count | Wireframe / behavior |
|---|---|---:|---|
| UP-WF-001 | UP-P01 | 4 | Shared M01 P23; original brand header/logo, centered username/password card, masked password/show-hide, sign in, forgot password, back to website; trusted school context hidden for single-school; no unnecessary selector. Generic errors and mandatory security gates. |
| UP-WF-002 | UP-P02 | 3 | Branded recovery card, account identifier and approved method when applicable, request/back; same generic response irrespective of account existence/delivery; throttling, no protected navigation. |
| UP-WF-003 | UP-P03 | 3 | Valid reset context, new/confirm password, 15–128 character guidance, reset and feedback; invalid/expired/consumed context blocks form; safe navigation to login. |
| UP-WF-004 | UP-P04 | 4 | Verified activation context and authorized identity, initial password/confirmation, activate/continue to remaining security step; no public registration. |
| UP-WF-005 | UP-P05 | 3 | Restricted authentication context, six-digit TOTP as one accessible input (visual boxes allowed), verify, recovery/cancel; paste/keyboard supported, no full portal until gates complete. |
| UP-WF-006 | UP-P06 | 3 | Authenticated identity, only authorized portal cards, continue/logout; one direct redirect, zero deny; sample selection not real access. |
| UP-WF-007 | UP-P07 | 5 | Header/Add User, three authorized summary cards total/active/inactive (pending included inactive), search/type/role/status filters, table ID/name/username/type/profile/roles/status/last login/actions, matching count/pagination, authorized PDF/Excel; summary independent of list filters. |
| UP-WF-008 | UP-P08 | 6 | Create/edit shared template: conditional linked profile or unlinked name, username/contact, secure activation preferred or authorized temporary password/confirmation, multiple dynamic roles, status/force-change/MFA, save/cancel. No old password shown; lifecycle guarded. |
| UP-WF-009 | UP-P09 | 6 | Header identity and security actions; four tabs Overview/Roles/Academic Scope/Effective Access. Scope includes UP-X-023 assigned role + scoped action, year, dependent class/section/subject and actual assignment validation. Effective access read-only, grant source and safe reason; authorized report. |
| UP-WF-010 | UP-P10 | 4 | Header/Create Role, search, role name/description/unique assigned users/actions, pagination; edit/permissions/remove after dependency/last-admin checks; stable ID and retired role protection. |
| UP-WF-011 | UP-P11 | 5 | Selected role, search/module filter, expandable registered action groups, current/proposed grants, applicable approve/apply/self-approval/publish/export/print; preserve hidden grants; added/removed and actual effective impact or unavailable; review/confirm/conflict. Delegation representation UP-016 group subject to STEP 00.07 exact registry. |
| UP-WF-012 | UP-P12 | 4 | Security header, mandatory capability-based MFA baseline read-only, authorized additional policy, reason/re-verification/save, authorized recovery target. Cannot disable mandatory MFA. |
| UP-WF-013 | UP-P13 | 4 | Own or authorized target, date range default last 30 days (not retention), outcome/sort, event time/user or unknown/outcome/safe summary/reliable authorized IP, matching count/pagination, authorized export. |
| UP-WF-014 | UP-P14 | 4 | Own or authorized target, active sessions count/list, safe reference, created/expiry/current indicator and reliable device/browser/activity, revoke selected/other/applicable; other-user reason and current-session impact; no raw session key/hash. |
| UP-WF-015 | UP-P15 | 4 | Read-only audit, category/action/actor/target/date filters, timestamp/actor/category/action/target/sanitized before-after, reason/detail/pagination and authorized export; no edit/delete. |
| UP-WF-016 | UP-P16 | 4 | Own identity and read-only linked account/roles, language follow school default (NULL) or approved bn/en, allowlisted personal display preference; save/cancel; no official configuration or theme change. |
| UP-WF-017 | UP-P17 | 3 | Own current/new/confirm password, masked/show-hide, password requirements, applicable re-verification, session effect warning, change/cancel; restricted mandatory-change mode reuses form, not full portal. |
| UP-WF-018 | UP-P18 | 4 | Requirement and enrollment distinct, protected QR/setup secret only in authorized enrollment, six-digit verification, approved recovery/replace/revoke; mandatory MFA cannot be bypassed; restricted P18 mode without protected navigation. |

## All 73 page sections (retained IDs)
| ID | Section | Content |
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

## Output coverage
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
52 unique outputs: 18 page, 8 summary, 9 tables, 12 automatic, 5 reports. Reports in existing pages, authorized PDF/Excel, print/download/generate separately checked; original branding, filtered dataset, no secrets or default private contact/IP.

## Dialogs
| ID | Dialog | Parent |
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
| ID | Input placement |
|---|---|
| UP-MD-001 | UP-010; X-019/020 |
| UP-MD-002 | X-005/011/019/020 |
| UP-MD-003 | UP-001/002; X-022; X-019/020 for relink |
| UP-MD-004 | UP-013/014 |
| UP-MD-005 | X-019/020 |
| UP-MD-006 | UP-009; X-020 |
| UP-MD-007 | UP-009 selected reference; X-019/020 |
| UP-MD-008 | UP-011/012; X-021/023; FLT-007 |
| UP-MD-009 | UP-015/016; X-019/020; A-012 |
| UP-MD-010 | X-015/016/020; X-019 for other-user revocation |
| UP-MD-011 | X-011/013/019/020 |
| UP-MD-012 | X-014/020; applicable X-008/009 |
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
Modal/drawer follows common header, target/context, applicable inputs, safe impact, reason/confirmation, re-verification and cancel/submit feedback. MD-001 deactivation example: revoke sessions and pending recovery, preserve history; last-admin check. MD-008 grant-specific year/class/section/subject dependent fields; no unrelated role/scope combinations. Confirmation never grants authority. Backend current actor/target/revision/dependency validation; no false success. MD-003 reason/confirmation for relink only, MD-010 reason other-user revocation, P12 reason for critical MFA policy.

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

## UI/UX rules
| ID | Requirement |
|---|---|
| UP-UX-001 | Original index.html/dashboard.html design reference |
| UP-UX-002 | Follow full effective CSS cascade |
| UP-UX-003 | Preserve original logo/branding/typography |
| UP-UX-004 | Preserve sidebar/topbar/waves |
| UP-UX-005 | Reuse M01 shared login |
| UP-UX-006 | No unauthorized navigation/action |
| UP-UX-007 | No unnecessary sidebar item for contextual editor |
| UP-UX-008 | Display user type and dynamic role separately |
| UP-UX-009 | Conditional inputs only when applicable |
| UP-UX-010 | Mask password with authorized show/hide |
| UP-UX-011 | Allow password manager and paste |
| UP-UX-012 | Generic auth/recovery feedback |
| UP-UX-013 | Partial auth no protected navigation |
| UP-UX-014 | Multiple roles from authorized registry |
| UP-UX-015 | Matrix filters preserve hidden grants |
| UP-UX-016 | Scoped assignment requires grant-specific selector |
| UP-UX-017 | Effective permission read-only |
| UP-UX-018 | Critical impact/reason/confirmation as applicable |
| UP-UX-019 | Mandatory MFA not editable toggle |
| UP-UX-020 | No credential secret in session/audit UI |
| UP-UX-021 | Summary and filtered count separate |
| UP-UX-022 | Distinct loading/conflict/restricted/missing source |
| UP-UX-023 | Responsive desktop/tablet/mobile |
| UP-UX-024 | Keyboard focus labels accessible dialog |
| UP-UX-025 | Reuse components and visual regression |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| UP-UT-001 | Page coverage | 18 wireframes |
| UP-UT-002 | Section coverage | 73 sections |
| UP-UT-003 | Navigation coverage | 5 groups |
| UP-UT-004 | Dialog coverage | 12 dialogs |
| UP-UT-005 | Input coverage | 71 IDs |
| UP-UT-006 | Output coverage | 52 outputs |
| UP-UT-007 | Login consistency | Reuse M01 |
| UP-UT-008 | Single-school login | No unnecessary selector |
| UP-UT-009 | Recovery feedback | No account disclosure |
| UP-UT-010 | Invalid reset | Block form |
| UP-UT-011 | Temporary credential | Required change UI |
| UP-UT-012 | Partial MFA | No protected navigation |
| UP-UT-013 | Portal resolution | Authorized only |
| UP-UT-014 | User filtering | Correct dataset |
| UP-UT-015 | Summary card | Authorized total correct |
| UP-UT-016 | Create/edit | Conditional fields |
| UP-UT-017 | Existing password | Never shown |
| UP-UT-018 | Multiple dynamic roles | Correct selection/display |
| UP-UT-019 | Scope selector | UP-X-023 |
| UP-UT-020 | Invalid academic pair | Blocked |
| UP-UT-021 | Effective access | Read-only |
| UP-UT-022 | Filtered matrix | Hidden grants preserved |
| UP-UT-023 | Permission impact | Actual or unavailable |
| UP-UT-024 | Critical dialog | Reason/confirmation/reverification |
| UP-UT-025 | Mandatory MFA | No bypass |
| UP-UT-026 | Session revocation | Correct target/confirmation |
| UP-UT-027 | Audit | Read-only sanitized |
| UP-UT-028 | Preferences | Original design unchanged |
| UP-UT-029 | Keyboard/accessibility | Label/focus/dialog navigation |
| UP-UT-030 | Tablet/mobile | No inaccessible form/action |
| UP-UT-031 | Original design | Effective CSS/logo/fonts/waves |
| UP-UT-032 | Conflict/error | No false success/stale change |
234 planned module tests (202+32); 271 module rule IDs (246+25). Zero runtime tests, 10 separate project-wide DP tests.

## Consistency findings
| ID | Topic | Resolution/carry-forward |
|---|---|---|
| UP-UF-001 | Base CSS vs override | Effective cascade documentation reconciliation |
| UP-UF-002 | Grant-specific scope | UP-X-023 P09/MD-008 |
| UP-UF-003 | Administrative reason | Reuse X-019 for relinking, session revocation and critical actions |
| UP-UF-004 | Restricted password/MFA | P17/P18 restricted mode, no new page |
| UP-UF-005 | Delegation/registry UI | STEP 00.07; no unapproved grants |
| UP-UF-006 | Visual regression/Bangla | Actual browser and rendering tests in implementation |
80 recorded findings including earlier 74, overlapping topics not distinct defects. Exact registry/delegation UI, email verification, MFA implementation, cross-module source readiness, actual browser verification remain later dependencies. M05-10 final documentation proposal authorized only.
