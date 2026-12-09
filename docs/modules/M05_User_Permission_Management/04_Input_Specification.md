# M05 — User & Permission Management: Input Specification
- M05-04 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ৭০টি Input/Control ID (১৮টি Baseline, ২২টি Additional, ১৬টি Filter/Context ও ১৪টি Automatic), Password Policy, Dynamic Role, Academic Scope, MFA Input Specification, ১৮টি Page ও ১২টি Dialog Input Mapping, ৩৬টি Validation Rule, ৩২টি Acceptance Test, ১০টি Dependency Finding, Preliminary Storage Mapping এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-04 Documentation Push করে যাচাই করো। এরপর M05-05 Output Specification-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Function List](01_Function_List.md), [Page Inventory](02_Page_Inventory.md), [Page Structure](03_Page_Structure.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md).
- 70 unique IDs = 18 baseline + 22 additional + 16 filter/context + 14 automatic. 18 page and 12 dialog mappings; 36 validation rules, 32 tests, 10 findings. Not 70 database columns. 38 functions, 18 pages, 73 sections, 12 dialogs and 20 prior filter rules retained. R required, O optional, C conditional, A automatic, RO read-only, T transient.

## Baseline inputs
| ID | Field | Type | Requirement | Validation/default | Placement |
|---|---|---|---|---|---|
| UP-001 | User Type | Select | R | Approved identity type; student/staff or authorized unlinked admin; exact enum/storage later | P08-S01 |
| UP-002 | Student/Staff Reference | Searchable FK | C | Eligible same-school existing profile; one profile type; prevent duplicate link | P08-S01; P09/MD-003 |
| UP-003 | Display Name | Text | A/C | 200 chars; authoritative linked name; required for unlinked account | P08-S01 |
| UP-004 | Username | Text | R/A | 150 chars; case-normalized school-wise unique; no control characters; generation policy pending | P08-S02 |
| UP-005 | Email | Email | O | 254 chars; valid format; contact is not automatically verified recovery channel | P08-S02 |
| UP-006 | Mobile | Text | O | 32 chars; valid format; preserve leading zero | P08-S02 |
| UP-007 | Initial Password/Activation | Secret/secure setup | C/T | Secure activation preferred; temporary password only if authorized; hash only | P08-S03 |
| UP-008 | Confirmation | Password | C/T | Empty default; exact match initial password when applicable; discard | P08-S03 |
| UP-009 | Assigned Roles | Multi-select FK | R | No automatic privileged role; authorized dynamic references only | P08-S04/P09-S03 |
| UP-010 | Account Status | Select | R | Authorized lifecycle decision; no bypass of lifecycle validation | P08-S05; P07/P09 |
| UP-011 | Class Scope | Multi-select reference | C | Valid class/section, year and assignment; no Cartesian product | P09-S04 |
| UP-012 | Subject Scope | Multi-select reference | C | Valid subject in applicable class/section and assignment | P09-S04 |
| UP-013 | Role Name | Text | C | Required on create/edit; max 100 chars; unique in school; stable ID on rename | P10/MD-004 |
| UP-014 | Role Description | Textarea | O | UI max 2000 chars | P10/MD-004 |
| UP-015 | Module | Registered reference | C | Approved registry only | P11-S03 |
| UP-016 | Action Permission | Checkbox set | C | Valid registered module-action, grant authority; no arbitrary code | P11-S03 |
| UP-017 | Force Password Change | Boolean | R | Default true; mandatory temporary password change | P08-S05 |
| UP-018 | Account MFA Requirement | Boolean/control | C | Additional account requirement; institution policy cannot be bypassed; enrollment distinct | P08-S05/P12-S02/P18-S01 context |
User type distinct from roles. Staff identity includes teacher/employee from authoritative staff master; unlinked administrative identity does not grant privilege. Exact enum and storage deferred. Linked profile names sourced; no duplicate person master. Dynamic role IDs unchanged by rename. Do not assign arbitrary module/action codes. Create/edit share template; never reveal existing password; lifecycle, role and MFA changes separately authorized. Secure activation preferred, temporary password with mandatory first password change. No public registration. Delivery, token purpose and generation policy deferred.

## Additional inputs
| ID | Field | Type | Requirement | Placement | Validation/handling |
|---|---|---|---|---|---|
| UP-X-001 | Login Username | Text | R/T | P01 | Valid username/context; no new password policy applied to login |
| UP-X-002 | Login Password | Password | R/T | P01 | Verify exact credential; no plaintext storage/log |
| UP-X-003 | Institution Identifier/Selector | Reference/text | C/T | P01/P02 | Only if deployment requires; server validates school context |
| UP-X-004 | Recovery Account Identifier | Text | R/T | P02 | Generic response; verified destination only |
| UP-X-005 | Recovery Method | Select | C/T | P02/MD-002 | Approved verified method only; exact channel deferred |
| UP-X-006 | New Password | Password | R/T | P03/P04/P17 | 15–128 chars; approved new password policy |
| UP-X-007 | Confirm New Password | Password | R/T | P03/P04/P17 | Exact match; discard |
| UP-X-008 | Current Password | Password | R/T | P17; authorized re-verification | Verify; discard |
| UP-X-009 | MFA Verification Response | Secret input | C/T | P05/P18 | Valid partial auth/enrollment context; method-specific |
| UP-X-010 | Authorized Portal Selection | Reference | C/T | P06 | Only authorized portal, no new grant |
| UP-X-011 | Recovery Target User | Authorized reference | C | P09/P12 | Server-side target authorization |
| UP-X-012 | Privileged MFA Policy | Policy control | C | P12 | Authorized policy; mandatory requirement not bypassable |
| UP-X-013 | Recovery Verification Proof | Secret/method-specific | C/T | P18/MD-011 | Secure method-specific verified context |
| UP-X-014 | MFA Credential Reference | Safe reference | C | P18/MD-012 | Own authorized record; not raw secret |
| UP-X-015 | Target Session Reference | Safe reference | C | P14/MD-010 | Authorized record ID, not session key/token |
| UP-X-016 | Session Revocation Mode | Select | C/T | P14/MD-010 | Selected/applicable sessions only |
| UP-X-017 | Personal UI Language | Select | O | P16 | Allowlisted language; official document settings unchanged |
| UP-X-018 | Personal Display Preferences | Allowlisted controls | O | P16 | No original color/font/logo or school-wide change |
| UP-X-019 | Administrative Action Reason | Textarea | C | Applicable security dialog | Max 1000 chars; required actions later; no secret |
| UP-X-020 | Action Confirmation | Boolean | C/T | Applicable confirmation dialog | Intent only, never authorization |
| UP-X-021 | Applicable Section Reference | Dependent select | C | P09/MD-008 | Child of UP-011; only applicable valid section; no automatic new column |
| UP-X-022 | Profile Lookup Keyword | Search text | C/T | P08/P09/MD-003 | Authorized profile search |
Institution selector only if needed by deployment, trusted resolution always required. Recovery target and session references are safe object IDs, not tokens. Reason requirement per critical action deferred Business Rules. Section selector is child of class scope. Preferences cannot change design or school document policy.

## Password and MFA policy
New password 15–128 characters, spaces/Unicode allowed, no mandatory uppercase/lowercase/numeric/symbol composition, reject common/easily guessed or obviously username-similar passwords, exact confirmation, no trim or silent truncation; framework Django hash only. Existing valid login credentials not rejected solely for new password policy. Safe request size limit separate. Login, current, initial, new and confirmation inputs distinct. No plaintext/password export or logs. Recovery/activation valid expiring single-use context, verified channel and generic response. Session handling on normal change versus reset finalized M05-06. No SMS gateway added.
UP-X-012 institution privileged MFA policy, UP-018 additional account requirement, UP-A-008 derived enrollment status distinct. Effective MFA requirement = applicable institution requirement OR account requirement. Mandatory requirement cannot be waived by account or credential removal. Enrollment and verification before protected access if required; partial authentication not full session. TOTP candidate, not final method; exact format, library, encryption, recovery deferred. Teacher scope is valid year/class/section/subject with actual teaching assignment, not Cartesian product. Student own-record restriction. No role-name based authorization.

## Filter/context controls
| ID | Name | Type | Default/validation | Pages |
|---|---|---|---|---|
| UP-FLT-001 | Search Keyword | Text | Empty; max 200 chars; authorized fields only | P07/P09/P10/P11 |
| UP-FLT-002 | User Type | Select | All authorized types | P07 |
| UP-FLT-003 | Assigned Role | Dynamic select | All authorized roles | P07 |
| UP-FLT-004 | Account Status | Select | All applicable states | P07 |
| UP-FLT-005 | Selected Role Context | Reference | Valid route/selected role | P11 |
| UP-FLT-006 | Module Filter | Select | All authorized modules | P09/P11 |
| UP-FLT-007 | Academic Year Context | Reference | Active year if applicable | P09 |
| UP-FLT-008 | Target User Context | Reference | Own fixed or authorized admin target | P13/P14 |
| UP-FLT-009 | Date Range | Date pair | Valid start/end; default recent 30 days on login/audit | P13/P15 |
| UP-FLT-010 | Login Outcome | Select | All applicable outcomes | P13 |
| UP-FLT-011 | Audit Category | Select | All authorized categories | P15 |
| UP-FLT-012 | Audit Action | Select | Registered actions | P15 |
| UP-FLT-013 | Actor Reference | Searchable reference | Authorized actors | P15 |
| UP-FLT-014 | Target Object Reference | Searchable reference | Authorized object type/reference | P15 |
| UP-FLT-015 | Pagination | Integer/page control | Page 1; default 25; options 10/25/50; max 50 | P07/P10/P13/P14/P15 |
| UP-FLT-016 | Authorized Sorting | Allowlisted select | Page-specific default; stable ID tie break | P07/P10/P13/P14/P15 |
Default sort P07 username asc, P10 role name asc, P13 event time desc, P14 created time desc, P15 event time desc; stable ID tie-break. Date start <= end; effective timezone; default recent 30 days for history, not retention policy. 25 default page size, 10/25/50 options, 50 max. Actual performance later. All 20 approved UP-FR rules retained.

## Automatic fields
| ID | Name | Type | Authoritative source |
|---|---|---|---|
| UP-A-001 | Institution Context | UUID | Trusted server/auth context |
| UP-A-002 | Acting User Reference | UUID | Authorized session |
| UP-A-003 | Validated Target Account | UUID | Authorized object resolution |
| UP-A-004 | User Account ID | UUID | User record |
| UP-A-005 | Last Successful Login | Timestamp | Authentication service |
| UP-A-006 | Password Changed At | Timestamp | Password service |
| UP-A-007 | Effective Account Status | Derived state | Account/lifecycle service |
| UP-A-008 | MFA Enrollment Status | Derived state | MFA credential service |
| UP-A-009 | Authentication Stage | Protected context | Authentication service |
| UP-A-010 | Reset/Activation Context | Protected context | Secure token validation |
| UP-A-011 | Current Session Context | Protected reference | Session service |
| UP-A-012 | Change Revision Guard | Version/validation token | Current authorized record |
| UP-A-013 | Created At | Timestamp | System metadata |
| UP-A-014 | Updated At | Timestamp | System metadata |
Read-only/derived or protected internal context; A-009/010/011 never ordinary displayed inputs. A-012 critical revision/conflict guard candidate; exact storage later. Never trust client-supplied automatic values. A-005 last successful login, A-006 password change timestamp, A-007 effective account state.

## Page input mapping
| Page | Inputs (UP prefixes implied for X/FLT/A) |
|---|---|
| UP-P01 | X-001/002/003 |
| UP-P02 | X-003/004/005 |
| UP-P03 | X-006/007; A-010 |
| UP-P04 | X-006/007; A-010 |
| UP-P05 | X-009; A-009 |
| UP-P06 | X-010 |
| UP-P07 | FLT-001/002/003/004/015/016 |
| UP-P08 | UP-001–010/017/018; X-022 |
| UP-P09 | UP-002/009/010/011/012; X-011/019/020/021/022; FLT-001/006/007 |
| UP-P10 | UP-013/014; X-019/020; FLT-001/015/016 |
| UP-P11 | UP-015/016; X-019/020; FLT-001/005/006 |
| UP-P12 | UP-018 context; X-011/012/019/020 |
| UP-P13 | FLT-008/009/010/015/016 |
| UP-P14 | X-015/016/020; FLT-008/015/016 |
| UP-P15 | FLT-009/011/012/013/014/015/016 |
| UP-P16 | X-017/018 |
| UP-P17 | X-006/007/008 |
| UP-P18 | X-009/013/014/020; A-008 context |
Trusted automatic context provided as applicable; shared input counted once. Dialog inputs inherited by parent. P01–06/P08/P12/P16–18 no list filters.

## Dialog input mapping
| Dialog | Inputs |
|---|---|
| UP-MD-001 | UP-010; X-019/020 |
| UP-MD-002 | X-005/011/019/020 |
| UP-MD-003 | UP-001/002; X-022 |
| UP-MD-004 | UP-013/014 |
| UP-MD-005 | X-019/020 |
| UP-MD-006 | UP-009; X-020 |
| UP-MD-007 | UP-009 selected reference; X-019/020 |
| UP-MD-008 | UP-011/012; X-021; FLT-007 |
| UP-MD-009 | UP-015/016; X-019/020; A-012 |
| UP-MD-010 | X-015/016/020 |
| UP-MD-011 | X-011/013/019/020 |
| UP-MD-012 | X-014/020; applicable X-008/009 |
Confirm is intent only; recheck actor/target/dependencies/current state. No changes before successful authorized validation.

## Preliminary storage mapping (not final schema)
UP-004/005/006 users.username/email/mobile; UP-007 users.password_hash or secure activation mechanism; UP-002/003 user_profiles; UP-009 user_roles; UP-010 users.is_active and derived lifecycle; UP-011 user_class_scopes; UP-012 user_subject_scopes; UP-013/014 roles.name/description; UP-015/016 permissions/role_permissions; UP-017 users.force_password_change; UP-X-017/018 user_preferences; UP-A-005/006 users.last_login/password_changed_at. user_sessions safe references; password_reset_tokens hash/expiry/single-use; mfa_credentials secure reference and state; login_events; shared critical_events. 13 baseline designs, no new table/column proposed. User type not directly in users; account/institution MFA storage unresolved. user_sessions missing explicit browser/device/last_activity; login_events missing explicit IP; no fabricated values. A-012 revision guard, audit reason/before-after, exact academic tuple/year and activation purpose later. Raw credentials/confirmation/token/MFA response/recovery proof transient and secret-safe; approved hashes/secure credential references only. Search/confirmation transient; portal selection validated context, not grant. No secret in GitHub/logs/audit/errors/export.

## Input validation rules
| ID | Requirement |
|---|---|
| UP-IV-001 | Validate all input server-side |
| UP-IV-002 | Validate required/optional/conditional separately |
| UP-IV-003 | Trusted institution context |
| UP-IV-004 | Reject cross-school reference |
| UP-IV-005 | Approved user identity type |
| UP-IV-006 | Real eligible student/staff profile |
| UP-IV-007 | Prevent duplicate profile account link |
| UP-IV-008 | Display name consistent with authoritative profile |
| UP-IV-009 | School-wise case-normalized unique username |
| UP-IV-010 | Reject invalid username control characters |
| UP-IV-011 | Validate email format/length |
| UP-IV-012 | Mobile stored as text |
| UP-IV-013 | New password follows approved length |
| UP-IV-014 | Reject common/easily guessed password |
| UP-IV-015 | Exact confirmation match |
| UP-IV-016 | No password trim/silent truncation |
| UP-IV-017 | Framework password hash only |
| UP-IV-018 | Never expose existing password on edit |
| UP-IV-019 | Temporary password forces change |
| UP-IV-020 | Valid expiring reset/activation context |
| UP-IV-021 | Generic non-enumerating recovery response |
| UP-IV-022 | Approved verified recovery destination |
| UP-IV-023 | Lifecycle validation on status change |
| UP-IV-024 | Unique role name |
| UP-IV-025 | Grant cannot exceed actor authority |
| UP-IV-026 | Preserve last effective administrator access |
| UP-IV-027 | Reject unregistered action |
| UP-IV-028 | Validate authorized class-subject combination |
| UP-IV-029 | No mandatory MFA bypass via account setting |
| UP-IV-030 | MFA input only valid auth/enrollment context |
| UP-IV-031 | Authorized session revocation target |
| UP-IV-032 | Allowlisted personal preference |
| UP-IV-033 | Automatic fields not arbitrarily client-editable |
| UP-IV-034 | Revalidate stale revision for critical edits |
| UP-IV-035 | No password/token/MFA secret in log/export |
| UP-IV-036 | Invalid input cannot cause partial security change |

## Input acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| UP-IT-001 | Baseline coverage | 18 IDs retained |
| UP-IT-002 | Conditional profile | Applicable type display |
| UP-IT-003 | Cross-school profile | Rejected |
| UP-IT-004 | Duplicate profile link | Rejected |
| UP-IT-005 | Linked profile name | Authoritative source |
| UP-IT-006 | Duplicate username | Rejected |
| UP-IT-007 | Username case | Uniqueness enforced |
| UP-IT-008 | Invalid email | Validation error |
| UP-IT-009 | Phone leading zero | Preserved |
| UP-IT-010 | Short new password | Rejected |
| UP-IT-011 | Common password | Rejected |
| UP-IT-012 | Confirmation mismatch | Rejected |
| UP-IT-013 | Password spaces/Unicode | Exact credential preserved |
| UP-IT-014 | Excessive password length | Rejected not truncated |
| UP-IT-015 | Existing password on edit | Never exposed |
| UP-IT-016 | Temporary password | Force change enforced |
| UP-IT-017 | Expired reset token | Rejected |
| UP-IT-018 | Reused reset token | Rejected |
| UP-IT-019 | Unknown recovery account | Generic safe response |
| UP-IT-020 | Unverified recovery destination | Rejected |
| UP-IT-021 | Unauthorized status change | Rejected |
| UP-IT-022 | Duplicate role name | Rejected |
| UP-IT-023 | Role rename | Stable assignment preserved |
| UP-IT-024 | Unauthorized role grant | Rejected |
| UP-IT-025 | Last admin removal | Blocked |
| UP-IT-026 | Invalid permission code | Rejected |
| UP-IT-027 | Invalid academic combination | Rejected |
| UP-IT-028 | MFA override | Blocked |
| UP-IT-029 | Unauthorized session reference | Rejected |
| UP-IT-030 | Invalid preference | Rejected |
| UP-IT-031 | Stale permission change | Conflict |
| UP-IT-032 | Failed security transaction | No partial change or secret leakage |
70 cumulative planned module tests (14+24+32); zero runtime tests executed; project-wide DP tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| UP-IF-001 | User type storage | M05-08 users/user_profiles |
| UP-IF-002 | Institution resolution | M05-06/Phase 01 deployment |
| UP-IF-003 | Username generation | Manual/automatic policy |
| UP-IF-004 | Initial activation | Secure delivery/token purpose |
| UP-IF-005 | Verified recovery channel | M05-06/07 |
| UP-IF-006 | Account/institution MFA storage | M05-06/08 |
| UP-IF-007 | Exact academic scope | M05-07/08 and M07/M12 |
| UP-IF-008 | Session metadata | M05-05/08 |
| UP-IF-009 | Permission revision guard | M05-06/08 |
| UP-IF-010 | Audit reason and before/after | M05-07/08 |
12 UP-DF + 8 UP-PSF + 10 UP-IF = 30 recorded findings, overlapping topics not 30 independent unresolved defects.

## Original design and status
DP-001–015, DP-TC-001–010; original index.html/dashboard.html/logo/branding/font and shared dashboard layout; #073479 #0753A8 #D70B26 #FFCF00 #EDF2F9 #FFFFFF #132344 #61718A admin palette; existing font stack and public site distinct style. Form/select/checkbox/password/validation/dialog reusable, responsive. Conceptual examples not browser renders. No new theme, source, database or migration. M05-05 Output Specification proposal authorized only.
