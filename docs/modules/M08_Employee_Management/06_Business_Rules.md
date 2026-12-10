# M08-06 — Business Rules

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Rule register and acceptance scenarios
| Rule ID | Topic | Requirement / proposed policy | Acceptance scenario (planned) |
| --- | --- | --- | --- |
| EM-BR-001 | Shared staff identity | M07/M08 use same staff master, shared sequence and review; no duplicate person profile | Same NID in teacher and employee registration; review first |
| EM-BR-002 | Employee type | One employee extension per verified compatible staff; dual-type change unresolved | Link incompatible teacher as employee; block pending policy |
| EM-BR-003 | Designation/department | M09 authoritative active refs; conditional department and consistency reviewed | Invalid department/designation; reject |
| EM-BR-004 | HR ownership | Initial appointment and employment/status change under M09, not local independent writes | Direct status edit without HR authority; deny |
| EM-BR-005 | Qualifications | Degree/institution required within repeating row; no duplicate tables | Blank institution row; reject |
| EM-BR-006 | Experience | End >= start if present | End before start; reject |
| EM-BR-007 | Duty dates | Duty end >= start, nullable open end; inclusive date convention proposed | Same start/end valid one-day duty |
| EM-BR-008 | Duty ownership | M08 employee_duties single master; M09 can coordinate via shared service | HR duty assignment; no second duty record |
| EM-BR-009 | Duty history | Authorized end/correction preserves referenced history; overlap not forbidden without policy | Overlapping distinct duties; review policy, no invented exclusive rule |
| EM-BR-010 | Eligibility | Inactive/separated staff triggers M05 current review; other valid grants not blanket removed | Employee with separate authorized role; affected scope only |
| EM-BR-011 | Service history | M09 owns appointment and service events; no duplicate timeline master | Promotion changes current designation; prior record retained |
| EM-BR-012 | Private data | NID/contact/documents protected; no raw URLs or public salary data | Unauthorized NID export; deny |
| EM-BR-013 | Public directory | M02 staff_public_profiles publication separate; no registration auto publish | New employee not published; public list unchanged |
| EM-BR-014 | Report | Current action-specific authorization, filter binding, XLSX safe strings | Unauthorized print action; deny |
| EM-BR-015 | No attendance/payroll | Duty records not attendance, salary payments not supported | Request attendance/payroll mutation; not applicable |
| EM-BR-016 | Tenant isolation | Trusted school context and same-school FK; never accept arbitrary tenant from form | Cross-school record reference rejected |
| EM-BR-017 | Current permission | M05 current action, object, scope and applicable security step before protected read/write/export; no grant by menu or staff type | Revoked grant blocks action even if old page open |
| EM-BR-018 | Source availability | Missing required source fail closed for writes, show unavailable for reads; no fabricated zero | Unavailable source returns not available, not successful empty set |
| EM-BR-019 | Revision | Validate current expected revision and dependency data under coordinated lock; no silent overwrite | Two editors use same revision; stale save conflicts |
| EM-BR-020 | Atomic persistence | Business records, required audit and outbox in one transaction; shared media staged outside DB and reconciled | Failed audit/outbox write rolls back business change |
| EM-BR-021 | Event delivery | Dispatch after commit, at-least-once with idempotent consumer; current authority independent of delay | Repeated event does not repeat business action |
| EM-BR-022 | Private data | Minimize fields, no public private URL, credentials or unnecessary PII in events/logs; current file access | Unauthorized document path or export blocked |
| EM-BR-023 | Historical integrity | No destructive removal of referenced records; effective/authorized historical views preserved | Current change does not rewrite old issued snapshot |
| EM-BR-024 | Original design | Original CSS cascade, logo, responsive shell and DP rules unchanged; conceptual wireframes not runtime | Visual regression to be run at implementation |

## Transaction and calculation details
### Registration and duty
1. Resolve compatible department/designation/type from M09, authorized school/actor, identity and expected revision. Reuse same shared sequence and identity review as M07.
2. Commit staff, employee extension, applicable initial appointment, repeating rows, private file references, audit/outbox together; failed appointment rolls back new staff.
3. Duty: verify target employee, authorized operation and start/end; lock target and current duty revision; record effective change, preserve history, commit audit/outbox. HR screen calls this same duty service.
4. Account provisioning and eligibility handled by M05; M09 effective employment state, not duty presence, drives employment eligibility.

### Calculation examples
A duty from 10 Jan to 10 Jan is valid under master end>=start. A duty with no end is open; historical view on an earlier date must not use a later duty as current. A list joined to three qualifications and two duties still has one distinct employee, not six. Approved leave is an overlapping subset of active employment, not an additional exclusive employee status.
## Decision status
Master and already accepted M01–M06 rules remain binding. Module-specific additions, exact enums, transitions, retention, approval workflow and schema changes remain proposed. See batch decision register; no unsupported business policy silently finalized.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 decision resolutions (proposed, owner acceptance required)
| Decision | Topic | Resolved proposal | Remaining gate |
| --- | --- | --- | --- |
| B-01 | Common staff identity | Use immutable school-wide STF- + minimum six decimal digits (max40), one atomic shared sequence. teacher/employee mutually exclusive in V1; verified same-type reuse only. Existing staff of opposite type must be reviewed and blocked from automatic conversion, not duplicated. Retain existing valid legacy code; no COUNT+1. Dual roles via M05 permissions only, not dual staff extensions. | Future dual employment/type transition requires explicit new policy; no migration now. |
| B-02 | NID and duplicate review | Store protected textual NID (max32); normalize outer whitespace and Bangla decimal digits to ASCII for comparison; reject embedded separators/non-digits for new supplied NID rather than silently deleting characters. Do not infer official validity or mandatory length. Missing remains NULL. Compare within school; exact normalized nonblank duplicate blocks new identity pending verified reuse/correction; name/phone match review only. Evidence-bound review decision, reason, actor/time and fingerprint; no auto merge. | Institution decides required NID applicability/official validation and retention; encryption/index tradeoff Phase 01. |
| B-03 | Appointment and employment history | One initial staff+extension+M09 primary appointment transaction for new staff. Existing compatible staff links only after review; no new overlapping appointment. M09 owns effective designation/type/status. Appointment interval [from,to), open end NULL; current staff designation/type/status is projection, not historical authority. Staff status as-of: active, inactive, resigned, retired (proposed); approved reactivation/correction explicit; no backdated silent rewrite. Service duration label calendar elapsed since joining, not credited service; optional credited calculation deferred. | M09 HR masters must be ready before staff create; Phase 04 staged FK/service dependency. No payroll. |
| B-06 | Department and duties | M09 owns department/designation/type master and effective appointment. Employee department must match designation department when designation has one; otherwise explicitly selected compatible enabled department or NULL. Change through M09, update current employee projection atomically; historical appointment department preserved. M08 owns employee_duties service; HR calls same service, no duplicate. Duty dates inclusive start/end (end>=start), NULL open; different duties may overlap, exact duplicate active duty blocked; correction with reason and version. | Teacher duty remains academic in M07; new administrative teacher-duty category outside approved scope. |
| B-09 | Future effective employment change | Approval and application separate. Future approved promotion/separation stored as effective schedule; no early loss of access or early designation. As-of reads and protected writes resolve current institution-local date, current appointment/event, authorization revision. At boundary current authority must deny affected grants even if scheduler/event delayed; synchronously refresh security state under shared guard when applicable, no relying on cache. Do not delete account; other valid grants evaluated. | Scheduler/locking/performance tested Phase 01; independent review and self-approval policy M05 unchanged. |
| B-15 | Public staff field whitelist | M02 staff_public_profiles publication only. For teacher, published name/designation/subject/approved photo per M01 P04; medium only approved filter/context; employee name/designation/approved photo per P05. Qualification summary only if already authorized CMS whitelist, otherwise omit. No NID, private contact, address, leave, salary, documents, auth IDs. Staff registration/edit does not auto-publish; publication review and current eligibility rules. | Exact optional public fields stay existing M01/M02 approved scope; no expanded whitelist. |
| B-16 | Security, event, retention, concurrency | Use M05 trusted school/action/object/scope and applicable MFA/independent review, authorization revision guarded for access-changing writes. Shared critical_events/outbox/deliveries; 14-field existing envelope, no sensitive raw data; after commit dispatch at least once, idempotent consumer, re-read current source. Design lock order security guard→canonical workflow/operation→staff/student identity→academic section/quota/entitlement (sorted IDs)→child records; all modules must use same order, verify exact lock graph later. Proposed 24h staging/report expiry, protected durable history retention per institutional policy; no destructive deletion. Staff account link via user_profiles.staff_id, NOT student-only account_provisioning_requests. | STEP 00.06 dictionary, 00.07 permission registry, Phase 01 lock/MFA/storage/retention testing; no runtime claims. |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| EM-WFLOW-001 | Registration | new → committed | M05 + initial HR authority, verified same-type identity, valid department/designation | Shared staff+employees+appointment+receipt/audit | No duplicate or partial staff |
| EM-WFLOW-002 | Department transfer | proposed → HR approved/applied | M09 compatible department/designation/date | New appointment, update employee projection on effective date | No silent mismatch or old history rewrite |
| EM-WFLOW-003 | Duty assignment | proposed → effective / future | Employee eligible, nonblank title, inclusive date bounds, no exact duplicate | Canonical employee_duties record + audit | Invalid dates or stale revision blocked |
| EM-WFLOW-004 | End/correct duty | effective → ended / corrected | Reason and current revision; end>=start; referenced records reviewed | Close interval or successor correction, preserve original | No hard delete; same-day permitted |
| EM-WFLOW-005 | Account link/status | unlinked → linked; effective HR change | M05 owns unique link, M09 status effective | Reevaluate affected grants, preserve other grants | No blanket disable based solely on employee type |
| EM-WFLOW-006 | Document replacement | current → archived + successor | File-specific authority, same staff, valid private staged file | Attach successor, archive old reference atomically | No raw public URL, no cross-staff replacement |

## R2 additional business rules
| Rule ID | Topic | Requirement | Test reference |
| --- | --- | --- | --- |
| EM-BRX-001 | Shared create | Employee extension requires compatible staff_type and no duplicate. | EM-BTX-001 |
| EM-BRX-002 | Department | Effective designation with department mandates match; no department is not a fake department. | EM-BTX-002 |
| EM-BRX-003 | History | Department change via M09 appointment; old history unchanged. | EM-BTX-003 |
| EM-BRX-004 | Duty dates | Inclusive end>=start; no automatic attendance/payroll. | EM-BTX-004 |
| EM-BRX-005 | Duty duplicate | Different duties may overlap; exact duplicate of effective duty blocked. | EM-BTX-005 |
| EM-BRX-006 | Duty correction | Authorized successor/reason and revision; original preserved. | EM-BTX-006 |
| EM-BRX-007 | Shared files | File replacement cannot target another staff member. | EM-BTX-007 |
| EM-BRX-008 | Status | M09 effective state and M05 actual scope determine access. | EM-BTX-008 |
| EM-BRX-009 | Account | Use unique user_profiles.staff_id; student-only provisioning not applicable. | EM-BTX-009 |
| EM-BRX-010 | Directory | Department filter distinguishes explicit unassigned from unavailable. | EM-BTX-010 |

## R2 planned business acceptance scenarios
| Test ID | Concrete setup/action | Expected requirement | Rule |
| --- | --- | --- | --- |
| EM-BTX-001 | Existing teacher identity -> block auto conversion. | Employee extension requires compatible staff_type and no duplicate. | EM-BRX-001 |
| EM-BTX-002 | Designation department A and input B -> reject. | Effective designation with department mandates match; no department is not a fake department. | EM-BRX-002 |
| EM-BTX-003 | Transfer July 1; June report old department. | Department change via M09 appointment; old history unchanged. | EM-BRX-003 |
| EM-BTX-004 | Same-day duty valid; no attendance record. | Inclusive end>=start; no automatic attendance/payroll. | EM-BRX-004 |
| EM-BTX-005 | Two overlapping distinct titles accepted; exact duplicate denied. | Different duties may overlap; exact duplicate of effective duty blocked. | EM-BRX-005 |
| EM-BTX-006 | Stale edit rejected, previous duty still readable. | Authorized successor/reason and revision; original preserved. | EM-BRX-006 |
| EM-BTX-007 | Teacher file referenced from employee document action -> reject. | File replacement cannot target another staff member. | EM-BRX-007 |
| EM-BTX-008 | Employee separated but independent authorized admin grant -> evaluate, not blanket delete. | M09 effective state and M05 actual scope determine access. | EM-BRX-008 |
| EM-BTX-009 | Account link retry -> same valid link. | Use unique user_profiles.staff_id; student-only provisioning not applicable. | EM-BRX-009 |
| EM-BTX-010 | No source -> N/A, not unassigned. | Department filter distinguishes explicit unassigned from unavailable. | EM-BRX-010 |

No scenarios executed on a database. All proposed transitions require owner acceptance; exact M05 permission registry follows STEP 00.07.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
