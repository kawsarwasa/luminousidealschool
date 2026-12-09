# M05 — User & Permission Management: Output Specification
- M05-05 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ৫২টি Output ID (১৮টি Page Output, ৮টি Summary Indicator, ৯টি Data Table, ১২টি Automatic Output ও ৫টি Report), Calculation Rules, Output Security, Page ও Dialog Output Mapping, ৩০টি Output Rule, ২৮টি Output Acceptance Test, ১০টি Dependency Finding, Data Source Mapping, Cross-module Consistency এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-05 Documentation Push করে যাচাই করো। এরপর M05-06 Business Rules-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Function List](01_Function_List.md), [Page Inventory](02_Page_Inventory.md), [Page Structure](03_Page_Structure.md), [Input Specification](04_Input_Specification.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md).
- 52 unique output IDs = 18 page + 8 summary + 9 UI data tables + 12 automatic + 5 reports. 18 pages, 73 sections, 38 functions, 70 inputs and 12 dialogs unchanged. No new logical page or database table. Illustrations are conceptual.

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

## Authoritative sources and gaps
Authentication users + auth service; recovery/activation password_reset_tokens + secure context; account list users/user_profiles; role list roles/user_roles; grants permissions/role_permissions; assigned roles user_roles/roles; academic scope user_class_scopes/user_subject_scopes + M07/M12 actual assignments; effective access authorization service; MFA mfa_credentials + applicable policy; login history login_events; sessions user_sessions + framework; audit shared critical_events; preferences user_preferences + M04 defaults; report branding M04 identity. 13 existing master designs plus shared audit; no deployed schema claimed. Missing direct user type column, account/institution MFA storage, login IP, session device/browser/last activity, structured before/after in critical_events.change_summary, exact academic scope combination. Resolve M05-08; missing source distinct from zero, never and N/A.
Cross-module: M01 shared login/protected result access; M02 edit/publish rights; M03 DASH-INT-004 effective scope and DASH-EVT-003 visibility refresh; M04 SC-INT-012 actor/institution/approval authority and SC-EVT-015 authorization change; integration specifics M05-07.

## Output states and security
Loading, Empty, No Match, Restricted, Source Unavailable, Invalid/Expired Context, Conflict, Success, Processing Error; prior Validation Error and Unsaved Changes retained. No success before authorized transaction commits. Safe authentication errors, no partial auth access, no untrusted actor/target context, no leakage through count or output cache. Original index.html/dashboard.html/logo protected; original navy/blue/red/gold, white cards and semantic green; original typography and shared layouts DP-001–015, DP-TC-001–010. No new theme. Report preview/sample counts not actual output.

## Output rules
| ID | Requirement |
|---|---|
| UP-OR-001 | Backend authorization before output |
| UP-OR-002 | No data outside institution scope |
| UP-OR-003 | Student own authorized record only |
| UP-OR-004 | Teacher scope follows actual assignment |
| UP-OR-005 | Authentication error does not disclose existence |
| UP-OR-006 | Generic recovery response |
| UP-OR-007 | No protected output during partial authentication |
| UP-OR-008 | Authorized portals only |
| UP-OR-009 | Unique account counts |
| UP-OR-010 | No duplicate user count from multiple roles |
| UP-OR-011 | Account status distinct from online/session state |
| UP-OR-012 | Summary scope distinct from filtered count |
| UP-OR-013 | Dynamic role name source |
| UP-OR-014 | Only registered applicable actions |
| UP-OR-015 | Effective permissions calculated read-only |
| UP-OR-016 | Role grants distinct from effective access impact |
| UP-OR-017 | Source unavailable is not grant |
| UP-OR-018 | Last login follows successful authentication definition |
| UP-OR-019 | Password change timestamp from actual successful change |
| UP-OR-020 | No password/token/secret/hash in ordinary output |
| UP-OR-021 | Reliable session metadata only |
| UP-OR-022 | Sanitized read-only audit |
| UP-OR-023 | Distinguish missing, zero, never, N/A |
| UP-OR-024 | No success before transaction succeeds |
| UP-OR-025 | No stale unauthorized output after permission change |
| UP-OR-026 | Report includes filter and generation context |
| UP-OR-027 | Separate export/download/print authorization |
| UP-OR-028 | Typed Excel data and formula injection protection |
| UP-OR-029 | Personal preferences do not change institution settings |
| UP-OR-030 | Original design/shared components retained |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| UP-OT-001 | Page coverage | 18 pages |
| UP-OT-002 | Invalid login | Generic safe error |
| UP-OT-003 | Unknown recovery account | No disclosure |
| UP-OT-004 | Partial MFA | No protected output |
| UP-OT-005 | Portal resolution | Authorized only |
| UP-OT-006 | Unauthorized user list | Denied |
| UP-OT-007 | Cross-school record | Not exposed |
| UP-OT-008 | Multi-role count | Count once |
| UP-OT-009 | Matching count | Accurate |
| UP-OT-010 | Summary independence | Authorized total unchanged |
| UP-OT-011 | Role rename | New label stable assignment |
| UP-OT-012 | Role user count | Unique per role |
| UP-OT-013 | Invalid action | Not grantable |
| UP-OT-014 | Academic scope | Valid combinations only |
| UP-OT-015 | Own student record | Other student denied |
| UP-OT-016 | Permission impact | Role/effective impact distinguished |
| UP-OT-017 | Last login | Accurate successful time |
| UP-OT-018 | Password change time | Actual successful change |
| UP-OT-019 | MFA | Requirement and enrollment separate |
| UP-OT-020 | Missing session metadata | Not available |
| UP-OT-021 | Revoked session | Excluded from active count |
| UP-OT-022 | Audit summary | Sanitized previous/new |
| UP-OT-023 | Credential | No exposure |
| UP-OT-024 | Unauthorized report | Blocked |
| UP-OT-025 | Report filters | Correct authorized dataset |
| UP-OT-026 | Excel | Typed safe text |
| UP-OT-027 | Failed transaction | No false success |
| UP-OT-028 | Design | Original branding |
98 cumulative planned module tests (14+24+32+28), 0 runtime tests executed. Project-wide design tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| UP-OF-001 | Active/inactive vs additional lifecycle state | M05-06 |
| UP-OF-002 | Last successful login update point | M05-06 |
| UP-OF-003 | Exact permission impact calculation | M05-06/07 |
| UP-OF-004 | Effective academic scope source | M05-07/08, M07/M12 |
| UP-OF-005 | Account/institution MFA source | M05-06/08 |
| UP-OF-006 | Device/IP/last activity metadata | M05-08 |
| UP-OF-007 | Audit before/after structure | M05-07/08 |
| UP-OF-008 | Report-specific export/print permission and retention | M05-06/07 |
| UP-OF-009 | Permission invalidation and dashboard refresh | M05-07 |
| UP-OF-010 | Secure initial MFA enrollment and recovery output | M05-06/08 |
40 recorded findings including previous 30, overlapping topics not 40 distinct unresolved defects. Initial MFA enrollment restricted context required, exact workflow later. M05-06 Business Rules proposal authorized only. No source, migration or database change.
