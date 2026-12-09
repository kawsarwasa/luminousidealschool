# M05 — User & Permission Management: Business Rules
- M05-06 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ১০০টি Business Rule, ১২টি Business Decision, ৪০টি Acceptance Test, ১০টি Dependency Finding, Account Lifecycle, Dynamic Role, Scoped Permission, Single Administrator ও Multi-user Approval, Last Administrator Protection, Password Recovery, TOTP-based MFA, Session Policy, Audit ও Report Security, Atomic Integration এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-06 Documentation Push করে যাচাই করো। এরপর M05-07 Module Integration-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Pages](02_Page_Inventory.md), [Structure](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M02](../M02_Content_Management_System_Final_Specification_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04](../M04_School_Configuration/10_Final_Specification_V1.0.md).
- 100 business rules across ten groups, 12 decisions, 40 tests, 10 findings. Retain 38 functions, 18 pages, 73 sections, 70 inputs, 52 outputs, 12 dialogs; 20 FR + 36 IV + 30 OR + 100 BR = 186 module rule IDs. No new page/table or code.

## Business rules
### Account Identity & Lifecycle
| ID | Requirement |
|---|---|
| UP-BR-001 | Every account has an immutable unique ID |
| UP-BR-002 | User type, linked profile and role are distinct |
| UP-BR-003 | Student/staff identity comes from authoritative masters; no duplicate person data |
| UP-BR-004 | At most one account linked to each student/staff profile |
| UP-BR-005 | School-wise case-normalized unique username |
| UP-BR-006 | Manual username supported; automatic generation checks collisions |
| UP-BR-007 | No unauthorized privileged role on account creation |
| UP-BR-008 | Incomplete activation blocks protected access |
| UP-BR-009 | Deactivation invalidates effective sessions and pending recovery/activation contexts; retain history |
| UP-BR-010 | Reactivation rechecks profile eligibility, roles, scope and security; no old session restoration |

### Authentication & Portal Access
| ID | Requirement |
|---|---|
| UP-BR-011 | One authentication service for all three portals |
| UP-BR-012 | Backend resolves and validates institution context |
| UP-BR-013 | Generic safe errors for invalid username/password/account status |
| UP-BR-014 | Disabled or ineligible accounts cannot obtain full session |
| UP-BR-015 | Rate limit by account and request source |
| UP-BR-016 | Failed login does not permanently disable account automatically |
| UP-BR-017 | Partial auth permits only required security steps |
| UP-BR-018 | Full session only after mandatory authentication steps; rotate session identity |
| UP-BR-019 | Last successful login updated only on completed authentication, not page loads |
| UP-BR-020 | Portal access from backend permission and identity eligibility, not role name |

### Password & Recovery
| ID | Requirement |
|---|---|
| UP-BR-021 | Retain approved 15–128 character password policy |
| UP-BR-022 | No plaintext credential storage; approved password hash |
| UP-BR-023 | Admin cannot view existing user password |
| UP-BR-024 | Temporary password requires first password change |
| UP-BR-025 | Reset and activation tokens purpose-specific, expiring, single-use and target-bound |
| UP-BR-026 | New recovery/activation credential invalidates unnecessary older credentials of same purpose |
| UP-BR-027 | Public recovery response reveals neither account existence nor delivery success |
| UP-BR-028 | Recovery only via verified channel or identity-verified authorized administrative process |
| UP-BR-029 | Successful reset reliably consumes token, changes password and revokes sessions; cannot remove MFA |
| UP-BR-030 | Password change timestamp only on successful change |

### Dynamic Role & Delegation
| ID | Requirement |
|---|---|
| UP-BR-031 | Stable role ID, editable display name |
| UP-BR-032 | Reject duplicate role name within school |
| UP-BR-033 | New role default deny |
| UP-BR-034 | Grants only from approved module/action registry |
| UP-BR-035 | Support multiple role assignments |
| UP-BR-036 | No duplicate user-role or role-permission assignment |
| UP-BR-037 | Resolve dependencies before removing used role |
| UP-BR-038 | Grant authority and scope cannot exceed actor delegation limit |
| UP-BR-039 | No direct or indirect self-escalation via shared roles |
| UP-BR-040 | Role/permission changes cannot eliminate last effective administrator access |

### Permission & Object Scope
| ID | Requirement |
|---|---|
| UP-BR-041 | Default deny |
| UP-BR-042 | Backend checks every protected read/write/export/action |
| UP-BR-043 | No cross-school records, references or queries |
| UP-BR-044 | Role union stays within applicable scopes |
| UP-BR-045 | Unrelated grants cannot bypass grant-specific restrictions |
| UP-BR-046 | Required scope missing means deny |
| UP-BR-047 | Teacher scope verifies real year/class/section/subject assignment |
| UP-BR-048 | Student portal personal records restricted to own linked student |
| UP-BR-049 | Published/locked record restrictions remain despite permission |
| UP-BR-050 | Missing required authorization source fails closed; effective permission read-only |

### Approval & Administration
| ID | Requirement |
|---|---|
| UP-BR-051 | Edit, review, approve, apply, publish, export and print separate authorities |
| UP-BR-052 | Self-approval needs explicit permission and applicable policy |
| UP-BR-053 | Mandatory independent review cannot be bypassed in single-admin mode |
| UP-BR-054 | Approval validates actor, target, current version and workflow state |
| UP-BR-055 | Apply revalidates authority and dependencies; approved not effective |
| UP-BR-056 | No unauthorized increase of own self-approval/delegation authority |
| UP-BR-057 | Reauthorize scheduled/deferred protected action at execution |
| UP-BR-058 | Secure deployment bootstrap; no default password/public registration |
| UP-BR-059 | Last-admin guard survives concurrency |
| UP-BR-060 | Critical administrative action requires applicable reason, confirmation and recent re-verification |

### MFA Security
| ID | Requirement |
|---|---|
| UP-BR-061 | Institution policy, account requirement and credential enrollment separate |
| UP-BR-062 | Mandatory privileged MFA determined by sensitive capabilities, not role name |
| UP-BR-063 | Account setting cannot bypass mandatory institution/security baseline |
| UP-BR-064 | Required but unenrolled MFA gives restricted enrollment context only |
| UP-BR-065 | Credential not active before successful verification |
| UP-BR-066 | MFA response time-bound, throttled and replay-protected |
| UP-BR-067 | Protect MFA secret; no ordinary UI/log/audit/export exposure |
| UP-BR-068 | Recovery codes if used are single-use and hashed/secure, no raw storage |
| UP-BR-069 | Administrative MFA recovery requires identity verification, explicit authority, reason and session revocation |
| UP-BR-070 | No mandatory MFA bypass by deleting last credential; secure replacement/recovery |

### Session Management
| ID | Requirement |
|---|---|
| UP-BR-071 | Effective session bound to valid account and institution |
| UP-BR-072 | Partial auth not full authorized session |
| UP-BR-073 | Backend enforces idle and absolute expiry |
| UP-BR-074 | Logout/revocation invalidates target session |
| UP-BR-075 | Own sessions do not grant access to others |
| UP-BR-076 | Admin session revocation needs explicit target permission |
| UP-BR-077 | Apply specified session policy to password change/reset and MFA recovery |
| UP-BR-078 | No session secret/raw key/hash in ordinary output |
| UP-BR-079 | No stale session permission after role/scope/account change |
| UP-BR-080 | Active count excludes expired, revoked, invalid and inactive-account sessions |

### Audit & Report Security
| ID | Requirement |
|---|---|
| UP-BR-081 | Safe success/failure login history |
| UP-BR-082 | Audit account, role, permission, MFA and critical session changes |
| UP-BR-083 | Actor, target, action, time and applicable reason |
| UP-BR-084 | Sanitized authorized before/after summary |
| UP-BR-085 | Ordinary users/admins cannot edit/delete audit |
| UP-BR-086 | No password/token/session/MFA/recovery secrets in logs/reports |
| UP-BR-087 | Separate applicable report generate/download/print authority |
| UP-BR-088 | Reports use current authorized filtered dataset |
| UP-BR-089 | Exclude email/mobile/IP from default reports; prevent Excel formula injection |
| UP-BR-090 | Retention and safe disposal policy separately approved; no unauthorized history deletion |

### Integration & Integrity
| ID | Requirement |
|---|---|
| UP-BR-091 | M05 authoritative authentication and authorization source |
| UP-BR-092 | No duplicate user/role/permission masters in other modules |
| UP-BR-093 | Revalidate revision conflict for critical security changes |
| UP-BR-094 | Distinguish assigned users and actual effective access changes |
| UP-BR-095 | No guessed impact; block apply when critical safety check incomplete |
| UP-BR-096 | Security change, audit and necessary outbox atomic |
| UP-BR-097 | Effective events only after successful commit; retry failed delivery |
| UP-BR-098 | Cache/event delay cannot preserve revoked access; concurrent protected writes check current authority |
| UP-BR-099 | Preferences affect own UI only, not M04 official settings |
| UP-BR-100 | Retain approved architecture, original design/logo/typography, scope and GitHub policy |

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

## Business decisions
| ID | Decision | Rules |
|---|---|---|
| UP-DEC-001 | Identity/account/dynamic role distinct | 001–007 |
| UP-DEC-002 | Active/inactive administrative status; other security conditions derived | 008–010 |
| UP-DEC-003 | Single-school trusted context and common authentication | 011–020 |
| UP-DEC-004 | Secure activation preferred; temporary credential conditional | 021–026 |
| UP-DEC-005 | Verified email and administrator-assisted recovery | 027–030 |
| UP-DEC-006 | Dynamic roles and limited delegation authority | 031–040 |
| UP-DEC-007 | Scoped role union and object-level default deny | 041–050 |
| UP-DEC-008 | Explicit self-approval and last administrator protection | 051–060 |
| UP-DEC-009 | TOTP MFA and mandatory privileged baseline | 061–070 |
| UP-DEC-010 | Session timeout, revocation and re-verification | 071–080 |
| UP-DEC-011 | Append-only audit and distinct report authority | 081–090 |
| UP-DEC-012 | Atomic changes, shared events and immediate authorization enforcement | 091–100 |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| UP-BT-001 | Duplicate linked profile | Reject link |
| UP-BT-002 | Duplicate username | Case-normalized conflict |
| UP-BT-003 | Unlinked account | No automatic admin privilege |
| UP-BT-004 | Pending activation | Protected access denied |
| UP-BT-005 | Deactivate | Revoke all applicable sessions |
| UP-BT-006 | Reactivate | Do not restore old session |
| UP-BT-007 | Cross-school login | Reject |
| UP-BT-008 | Failed attempts | Throttle |
| UP-BT-009 | Temporary password | Change required |
| UP-BT-010 | Partial auth | Protected portal blocked |
| UP-BT-011 | Completed authentication | Update last login |
| UP-BT-012 | Unauthorized redirect | Reject |
| UP-BT-013 | Expired activation | Reject |
| UP-BT-014 | Reset token for activation | Purpose mismatch rejected |
| UP-BT-015 | Reused reset | Reject |
| UP-BT-016 | Reset password | Old sessions invalid |
| UP-BT-017 | Unknown recovery account | Generic response |
| UP-BT-018 | Role rename | Stable grants retained |
| UP-BT-019 | Multiple role union | Valid combined grants |
| UP-BT-020 | Revoke overlapping grant | Other valid grant retained |
| UP-BT-021 | Unauthorized delegation | Reject |
| UP-BT-022 | Indirect self-escalation | Block |
| UP-BT-023 | Concurrent last-admin removal | Preserve capability |
| UP-BT-024 | Cross-school record | Deny |
| UP-BT-025 | Invalid class-subject combination | Deny |
| UP-BT-026 | Other student record | Deny |
| UP-BT-027 | Required scope missing | Deny |
| UP-BT-028 | Locked exam marks edit | Deny |
| UP-BT-029 | Authorized self-approval | Allowed under policy |
| UP-BT-030 | Independent review | Block self-approval |
| UP-BT-031 | Scheduled publish after revocation | Block |
| UP-BT-032 | Mandatory MFA not enrolled | Restricted setup only |
| UP-BT-033 | Replay MFA response | Reject |
| UP-BT-034 | MFA recovery | Revoke old sessions |
| UP-BT-035 | Idle/absolute expiry | Reauthenticate |
| UP-BT-036 | Stale cache after revocation | Deny protected action |
| UP-BT-037 | Audit secret | Exclude |
| UP-BT-038 | Download after permission revocation | Deny |
| UP-BT-039 | Rollback | No partial change/effective event |
| UP-BT-040 | Duplicate event | Idempotent consumer effect |
138 cumulative planned tests (14+24+32+28+40), zero runtime tests; 10 project-wide DP tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| UP-BF-001 | Account status and pending activation storage | M05-08 |
| UP-BF-002 | Email verification, delivery and token purpose | M05-07/08 |
| UP-BF-003 | TOTP secret, replay guard and recovery code storage | M05-08/Phase 01 |
| UP-BF-004 | Last-admin concurrency and secure bootstrap | M05-08/Phase 01 |
| UP-BF-005 | Exact permission and delegation codes | M05-07/STEP 00.07 |
| UP-BF-006 | Year/class/section/subject scope mapping | M05-07/08, M07/M12 |
| UP-BF-007 | Session activity, revision guard and cache invalidation | M05-07/08 |
| UP-BF-008 | Institution MFA and self-approval policy storage | M05-08 |
| UP-BF-009 | Audit reason, change summary and retention | M05-07/08 |
| UP-BF-010 | Restricted enrollment and recovery access | M05-07/08/09 |
50 recorded findings (40 prior + 10), overlapping topics not 50 distinct defects. Exact permission codes, recovery verification infrastructure, schema and concurrency implementation deferred. Original index.html/dashboard.html/logo, original navy/blue/red/gold typography/layout and DP-001–015, DP-TC-001–010 preserved. Examples conceptual. M05-07 proposal authorized only; no source, database, migration or runtime test.
