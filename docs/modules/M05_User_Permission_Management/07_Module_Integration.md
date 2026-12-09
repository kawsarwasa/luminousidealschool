# M05 — User & Permission Management: Module Integration
- M05-07 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-09.
- Owner approval: “M05-এর প্রস্তাবিত ২৬টি Module Integration Mapping, ১৬টি Integration Contract, ১৬টি Event Family, ১৪টি Event Payload Field, ১২টি Request ও ১২টি Response Field, ১০টি Integration Status, ৫২টি Output Integration Mapping, ৩০টি Integration Rule, ৩০টি Acceptance Test, ১২টি Dependency Finding, Existing Contract Compatibility, Atomic Integration, Shared Event Infrastructure এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M05-07 Documentation Push করে যাচাই করো। এরপর M05-08 Database Mapping-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Pages](02_Page_Inventory.md), [Structure](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Business Rules](06_Business_Rules.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M04 Integration](../M04_School_Configuration/07_Module_Integration.md), [M04 DB](../M04_School_Configuration/08_Database_Mapping.md).
- 26 module mappings, 16 contracts, 16 event families (12 outbound/4 inbound), 14 existing envelope fields, 12 request/12 response fields, 10 statuses, 52 output mappings, 30 rules, 30 tests, 12 findings. No new module/page/table or implementation.

## Architecture and ownership
Django modular monolith, shared PostgreSQL; internal service contracts, not mandatory public REST APIs or 27 microservices. M05 owns users/roles/grants/delegation/auth/MFA/session; M04 institution/year/defaults; M06 student/enrollment; M07 teacher/assignment; M08 employee; M07–09 employment eligibility per owning responsibility; M12 academic structure; M20 exam state; M21 publication; shared audit/outbox. Each module enforces its own business state in addition to M05 authorization. No copied master.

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

## Output traceability (52 IDs)
| Output ID | Principal contract IDs (UP-INT prefix implied) |
|---|---|
| UP-OUT-001 | 001/002/013/014 |
| UP-OUT-002 | 001/014 |
| UP-OUT-003 | 001/014 |
| UP-OUT-004 | 001/003/014 |
| UP-OUT-005 | 001/014 |
| UP-OUT-006 | 013 |
| UP-OUT-007 | 003/004/005 |
| UP-OUT-008 | 003/004/009/014 |
| UP-OUT-009 | 003/005/006/007/008/009/015 |
| UP-OUT-010 | 004/015 |
| UP-OUT-011 | 004/005/015 |
| UP-OUT-012 | 014 |
| UP-OUT-013 | 001/004/016 |
| UP-OUT-014 | 001/004/014 |
| UP-OUT-015 | 004/016 |
| UP-OUT-016 | 003/016 |
| UP-OUT-017 | 001/014 |
| UP-OUT-018 | 014 |
| UP-SUM-001 | 003/005 |
| UP-SUM-002 | 003/005 |
| UP-SUM-003 | 003/005 |
| UP-SUM-004 | 004/005 |
| UP-SUM-005 | 004/015 |
| UP-SUM-006 | 004 |
| UP-SUM-007 | 001 |
| UP-SUM-008 | 013 |
| UP-TBL-001 | 003/005 |
| UP-TBL-002 | 004/005 |
| UP-TBL-003 | 005/006/007/008 |
| UP-TBL-004 | 005/015 |
| UP-TBL-005 | 004 |
| UP-TBL-006 | 004/015 |
| UP-TBL-007 | 001/016 |
| UP-TBL-008 | 001 |
| UP-TBL-009 | 016 |
| UP-AO-001 | 003/012 |
| UP-AO-002 | 001 |
| UP-AO-003 | 014 |
| UP-AO-004 | 003/005 |
| UP-AO-005 | 014 |
| UP-AO-006 | 013 |
| UP-AO-007 | 004/005 |
| UP-AO-008 | 015 |
| UP-AO-009 | 005/015 |
| UP-AO-010 | 001/014 |
| UP-AO-011 | 003/005/009/015 |
| UP-AO-012 | 002/016 |
| UP-RPT-001 | 003/005/011 |
| UP-RPT-002 | 004/005/011/015 |
| UP-RPT-003 | 005/006/007/008/011 |
| UP-RPT-004 | 001/011/016 |
| UP-RPT-005 | 011/016 |
All require applicable institution/auth context, public recovery limited exception. Reports additionally use M04 branding and current export/download/print authorization.

## Readiness
Phase 01 foundation; 02 unlinked admin/auth/role/registry; 03 academic structure; 04 student/staff profile link; 05 admission provisioning; 06 website/CMS; 07–13 academic/question/exam/result/documents; 14 portals/dashboard; 15 promotion; 16 full testing. Missing student master disables link; missing teacher assignment denies scoped action; invalid institution blocks protected access; missing year restricts year-dependent action; missing result publication blocks private result; stale revision conflict; delivery failure retry without stale access. Restrict dependent feature, not unrelated operations. No invented source records.
Proposed backend/apps/accounts services authentication, authorization, user_management, role_management, academic_scope, account_provisioning, recovery, mfa, sessions; models/forms/views/urls/permissions/selectors/validators/migrations/tests; shared infrastructure reused, no source files created.

## Integration rules
| ID | Requirement |
|---|---|
| UP-IR-001 | M05 central authentication/authorization |
| UP-IR-002 | Reuse authoritative master data |
| UP-IR-003 | Shared login for three portals |
| UP-IR-004 | Do not trust client actor/institution |
| UP-IR-005 | Only registered actions |
| UP-IR-006 | Current authorization on protected read/write/document action |
| UP-IR-007 | No role-name access |
| UP-IR-008 | Validate grant-specific scope/object |
| UP-IR-009 | Teacher assignment from M07/M12 |
| UP-IR-010 | Student own linked identity |
| UP-IR-011 | No duplicate account on admission conversion |
| UP-IR-012 | Safe provisioning retry |
| UP-IR-013 | Promotion retains account |
| UP-IR-014 | Recheck affected staff eligibility |
| UP-IR-015 | Leave/duty change not blanket revoke |
| UP-IR-016 | Approval/apply follows owning workflow |
| UP-IR-017 | No bypass of independent review |
| UP-IR-018 | Reauthorize scheduled execution |
| UP-IR-019 | Separate report generate/download/print authority |
| UP-IR-020 | Update security revision with permission change |
| UP-IR-021 | Security change/audit/outbox atomic |
| UP-IR-022 | Dispatch only after commit |
| UP-IR-023 | Reuse shared event infrastructure |
| UP-IR-024 | Duplicate delivery no duplicate effect |
| UP-IR-025 | Out-of-order events cannot restore stale privilege |
| UP-IR-026 | Event delay/cache cannot preserve revoked access |
| UP-IR-027 | No secret/unauthorized personal data in contract/event |
| UP-IR-028 | Missing required source fails closed |
| UP-IR-029 | Historical records preserved |
| UP-IR-030 | Retain roadmap/architecture/design protection |

## Integration acceptance tests
| ID | Scenario | Expected |
|---|---|
| UP-ITG-001 | Shared M01 login | One auth service |
| UP-ITG-002 | Cross-school actor | Denied |
| UP-ITG-003 | Unregistered action | Denied |
| UP-ITG-004 | Role rename | Existing access retained |
| UP-ITG-005 | CMS publish without authority | Blocked |
| UP-ITG-006 | Scheduled CMS publish after revocation | Blocked |
| UP-ITG-007 | Dashboard permission change | Authorized visibility refreshed |
| UP-ITG-008 | M04 approval without authority | Denied |
| UP-ITG-009 | Independent review | Self-approval blocked |
| UP-ITG-010 | Duplicate student provisioning | No duplicate |
| UP-ITG-011 | Failed provisioning retry | Reuse existing valid reference |
| UP-ITG-012 | Teacher assignment change | Re-evaluate scope |
| UP-ITG-013 | Invalid class-subject pair | Denied |
| UP-ITG-014 | Marks grant revoked | New unauthorized write blocked |
| UP-ITG-015 | Exam locked | Marks edit blocked |
| UP-ITG-016 | Teacher leave approved | Applicable duty restriction only |
| UP-ITG-017 | Staff eligibility change | Affected capability rechecked |
| UP-ITG-018 | Other student record | Denied |
| UP-ITG-019 | Unpublished result | Denied |
| UP-ITG-020 | Student promotion | Stable account |
| UP-ITG-021 | Download after revocation | Denied |
| UP-ITG-022 | MFA policy increased | Enforce security step |
| UP-ITG-023 | Account deactivated | Session invalid |
| UP-ITG-024 | Rollback | No effective change/event |
| UP-ITG-025 | Delivery failure | Retry/reconcile |
| UP-ITG-026 | Duplicate delivery | Idempotent |
| UP-ITG-027 | Older event after newer | No stale restoration |
| UP-ITG-028 | Missing assignment | Restricted |
| UP-ITG-029 | Concurrent write/revocation | Current authority at coordinated transaction boundary |
| UP-ITG-030 | Event/response secret exposure | Sensitive data excluded |
168 planned module tests (138+30), 216 rule IDs (186+30). Zero runtime tests.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| UP-IG-001 | Stable user type/profile link | M05-08 |
| UP-IG-002 | School-wise username/trusted institution | M05-08/Phase 01 |
| UP-IG-003 | Grant-specific academic scope storage | M05-08/M07/M12 |
| UP-IG-004 | Provisioning idempotency | M05-08/M06/M10/M11 |
| UP-IG-005 | Employment/student eligibility | M06–M09 |
| UP-IG-006 | Authorization revision/concurrent write guard | M05-08 |
| UP-IG-007 | Shared outbox compatibility | M05-08/Phase 01 |
| UP-IG-008 | Registered permission/delegation matrix | STEP 00.07 |
| UP-IG-009 | MFA policy/credential/session storage | M05-08 |
| UP-IG-010 | Verified email/recovery integration | M05-08/Phase 01 |
| UP-IG-011 | Protected result identity/publication | M21/M25 |
| UP-IG-012 | Structured audit/report authority/retention | M05-08/STEP 00.07 |
62 recorded findings including earlier 50, overlapping topics not distinct defects. M05-08 reviews all 13 existing M05 table designs and shared critical_events/event_outbox/event_deliveries; exact grant-specific tuple representation, revision and idempotency unresolved. No schema changes approved here. Original index.html/dashboard.html/logo/typography/color/layout and DP-001–015, DP-TC-001–010 retained. Permission visibility may change without redesign. M05-08 proposal authorized only.
