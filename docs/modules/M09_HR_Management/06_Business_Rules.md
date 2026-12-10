# M09-06 — Business Rules

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Rule register and acceptance scenarios
| Rule ID | Topic | Requirement / proposed policy | Acceptance scenario (planned) |
| --- | --- | --- | --- |
| HR-BR-001 | Master identity | Department unique school/name; designation unique school/type/name; employment type unique school/name | Duplicate normalized name subject to normalization policy; reject exact duplicate |
| HR-BR-002 | Referenced master | Referenced master cannot hard delete; disabled/archived history readable; designation/type archive storage gap pending | Disable referenced designation; prior appointment remains readable |
| HR-BR-003 | Staff type | Designation compatible with staff type; department consistency reviewed | Teacher designation for employee; reject |
| HR-BR-004 | Initial appointment | Register staff and applicable initial appointment atomically through shared M07/M08/M09 service; no circular requirement | Appointment failure rolls back new staff |
| HR-BR-005 | Appointment intervals | No overlapping primary effective appointments; preserve predecessor; exclusive end proposed | Overlapping appointment dates; reject |
| HR-BR-006 | Historical employment type | Current staff employment_type cache not historical authority; proposed appointment type FK | Old appointment queried after type change; correct historical type required |
| HR-BR-007 | Effective state | Future promotion/separation not treated current before effective date; current resolver required | Future resignation; current eligibility unchanged until effective date |
| HR-BR-008 | Leave applicability | Explicit staff/type policy and entitlement; missing source not zero or unlimited | No entitlement; block approval pending policy |
| HR-BR-009 | Calendar counting | Inclusive dates; calendar policy all days; working policy unique M04 working dates minus holidays; snapshot version | Fri+Sat closed example; count actual configured workdays only |
| HR-BR-010 | Cross-year leave | Allocation across entitlement years unresolved; do not approve across boundaries until explicit split policy | Dec–Jan application; block pending split rule |
| HR-BR-011 | Leave overlap | No overlapping approved leave for same staff; pending may overlap but revalidate on approval | Concurrent overlapping approvals; one rejected |
| HR-BR-012 | Balance | Remaining=entitled+approved adjustments−approved counted days; pending not debit | 10 entitlement+2 adjustment−4 used=8 remaining, pending3 separate |
| HR-BR-013 | Concurrent balance | Lock same entitlement and staff before approval/adjustment; re-read approved sums | Two requests for final 2 days; no negative balance |
| HR-BR-014 | Adjustment | Append-only nonzero signed amount with authorized actor and reason; resulting balance valid | Negative adjustment exceeding remaining; reject |
| HR-BR-015 | Leave decision | Approval/rejection separate from submission; M05 approve/self-approval rules; no unauthenticated decision | Applicant self-approves without policy; deny |
| HR-BR-016 | Leave correction | Reversal/cancellation policy unresolved; audit/ledger effect must be explicit; no overwrite approved counted days | Attempt direct edit approved request; reject |
| HR-BR-017 | Calendar changes | Do not silently recalculate approved past leave; version/snapshot gap before implementation | Holiday added after approval; original count remains |
| HR-BR-018 | Routine impact | Approved leave triggers applicable warning and M14/M15 review, not silent routine replacement | Teacher approved leave; existing published routine unchanged |
| HR-BR-019 | Promotion | Approved apply new appointment and service event, current cache and applicable revision atomic | Failure creating event; rollback promotion |
| HR-BR-020 | Duty | Employee duty master M08; teacher teaching/class duty M07; HR coordinates only | Same duty submitted via HR and employee screens; one canonical record |
| HR-BR-021 | Salary info | Amount nonnegative; effective intervals nonoverlap, field-specific view/edit/export; no payment, payroll, tax or ledger | Salary amount saved; no cash/payment/ledger entry |
| HR-BR-022 | Salary revision | Authorized effective change preserves prior interval; future amount not current | Future raise; current amount unchanged |
| HR-BR-023 | Separation | Retirement/resignation authorized effective event; old service/routine/exam records preserved | Separation update; no delete teacher/staff |
| HR-BR-024 | Eligibility | Synchronous M05 current grant-specific reevaluation when effective status changes; no blanket delete | Separated teacher with other valid role; evaluate applicable grants |
| HR-BR-025 | Service duration | Calendar elapsed versus credited service policy unresolved; display explicit basis | Prior break unknown; unavailable credited duration |
| HR-BR-026 | Reports | Restricted leave reason/file and salary not ordinary directory; current export authority | Unauthorized salary report; deny |
| HR-BR-027 | Tenant isolation | Trusted school context and same-school FK; never accept arbitrary tenant from form | Cross-school record reference rejected |
| HR-BR-028 | Current permission | M05 current action, object, scope and applicable security step before protected read/write/export; no grant by menu or staff type | Revoked grant blocks action even if old page open |
| HR-BR-029 | Source availability | Missing required source fail closed for writes, show unavailable for reads; no fabricated zero | Unavailable source returns not available, not successful empty set |
| HR-BR-030 | Revision | Validate current expected revision and dependency data under coordinated lock; no silent overwrite | Two editors use same revision; stale save conflicts |
| HR-BR-031 | Atomic persistence | Business records, required audit and outbox in one transaction; shared media staged outside DB and reconciled | Failed audit/outbox write rolls back business change |
| HR-BR-032 | Event delivery | Dispatch after commit, at-least-once with idempotent consumer; current authority independent of delay | Repeated event does not repeat business action |
| HR-BR-033 | Private data | Minimize fields, no public private URL, credentials or unnecessary PII in events/logs; current file access | Unauthorized document path or export blocked |
| HR-BR-034 | Historical integrity | No destructive removal of referenced records; effective/authorized historical views preserved | Current change does not rewrite old issued snapshot |
| HR-BR-035 | Original design | Original CSS cascade, logo, responsive shell and DP rules unchanged; conceptual wireframes not runtime | Visual regression to be run at implementation |

## Transaction and calculation details
### Leave approval and adjustment
1. Validate current M05 actor/approval and self-approval policy, staff/type eligibility, approved M04 calendar and entitlement year. Request pending is not debit.
2. Working days = unique dates in inclusive [start,end] meeting approved working-day calendar minus effective holidays; calendar days = inclusive date count. Proposed full-day requests only until partial-day policy approved. Cross-year approval blocked pending split policy.
3. Under shared security, staff and entitlement locks (global order pending), re-read staff, current request/revision, overlapping approved leave and balance. Validate nonnegative resulting balance. Freeze counted days and calendar version/reference on approval. Append decision/audit/outbox; rejection never debits. Repeated decided operation is idempotent or conflicts if changed.
4. Adjustment = signed nonzero approved days, append-only reason/actor, balance validation under same lock. No direct editing of approved leave counted_days; cancellation/reversal pending owner decision.
5. After commit, affected future published routine slots flagged for authorized M14/M15 review, not replaced automatically.

### Promotion/separation
M09 is authoritative. Validate applicable approval/apply/revision, staff type and new designation/effective date, dependencies and permitted reason/evidence. Close prior appointment if applicable, create successor/service event and coordinate current effective cache + M05 revision atomically. Future-dated changes must be resolved from authoritative effective date at access time, not solely an eventually delivered event. Exact scheduler/cache lifecycle pending. Preserve previous routine, exam, issued documents and staff ID. Salary information effective intervals only, no payment.

### Calculation examples
Entitlement 10 + adjustment 2 − approved use 4 = 8 remaining; pending 3 days shown separately. If two concurrent approvals each request 6 days with 8 remaining, at most one can commit; balance then 2. A holiday after past approval must not recalculate frozen counted_days.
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
| B-05 | Availability and workload | M04 SC-DC-010 zero-based Monday=0…Sunday=6 (not ISO; convert ISO 1–7 at boundary); year-scoped, explicit available/unavailable intervals, [start,end), no overlap, within configured teaching calendar. No row means UNKNOWN, not unavailable or unlimited; use institution-approved explicit schedule/limit only when recorded. Missing daily or weekly limit without approved default => cannot assert eligibility; explicit positive limits, daily<=weekly. Count distinct actual published teaching slots, include approved substitutions, leave separately. Candidate suggestion requires effective eligibility, expertise, actual assignment or authorized temporary assignment path, availability, no leave/conflict, both limits; M14 approves. | Institution default values and solver co-teaching/period constraints approved in M14/M15; no guessed default. |
| B-06 | Department and duties | M09 owns department/designation/type master and effective appointment. Employee department must match designation department when designation has one; otherwise explicitly selected compatible enabled department or NULL. Change through M09, update current employee projection atomically; historical appointment department preserved. M08 owns employee_duties service; HR calls same service, no duplicate. Duty dates inclusive start/end (end>=start), NULL open; different duties may overlap, exact duplicate active duty blocked; correction with reason and version. | Teacher duty remains academic in M07; new administrative teacher-duty category outside approved scope. |
| B-07 | Leave day calculation | Full-day leave only in V1; inclusive start/end. Explicit type working_days or calendar_days; working dates from approved M04 calendar and holidays deduplicated. Bind request to one academic-year entitlement; cross-year request must be split into separately approved requests (no implicit split). Count days >=1; zero-day working request rejected. NUMERIC(7,2) retained but new V1 entitlements/adjustments full integer days. Freeze counted days and calendar version/date digest on approval; pending not debit. | No statutory leave entitlement assumed; institution chooses amounts and applicable types. Partial-day later only explicit approval. |
| B-08 | Cancellation, reversal and adjustment | pending→approved/rejected/cancelled. Approved future/ongoing leave cancellation requires authorized reversal review: do not restore elapsed days automatically. V1 full cancellation before first leave date; after start, correction only separately authorized evidence-based correction with frozen counted dates and nonnegative balance. Append decision history; mark original approved outcome reversed only after correction commit. No direct edit of approved counted_days. Signed adjustment nonzero, balance cannot become negative; no automatic carryover. | Mid-leave partial reversal and exceptional negative balance not supported until separate policy. |
| B-09 | Future effective employment change | Approval and application separate. Future approved promotion/separation stored as effective schedule; no early loss of access or early designation. As-of reads and protected writes resolve current institution-local date, current appointment/event, authorization revision. At boundary current authority must deny affected grants even if scheduler/event delayed; synchronously refresh security state under shared guard when applicable, no relying on cache. Do not delete account; other valid grants evaluated. | Scheduler/locking/performance tested Phase 01; independent review and self-approval policy M05 unchanged. |
| B-15 | Public staff field whitelist | M02 staff_public_profiles publication only. For teacher, published name/designation/subject/approved photo per M01 P04; medium only approved filter/context; employee name/designation/approved photo per P05. Qualification summary only if already authorized CMS whitelist, otherwise omit. No NID, private contact, address, leave, salary, documents, auth IDs. Staff registration/edit does not auto-publish; publication review and current eligibility rules. | Exact optional public fields stay existing M01/M02 approved scope; no expanded whitelist. |
| B-16 | Security, event, retention, concurrency | Use M05 trusted school/action/object/scope and applicable MFA/independent review, authorization revision guarded for access-changing writes. Shared critical_events/outbox/deliveries; 14-field existing envelope, no sensitive raw data; after commit dispatch at least once, idempotent consumer, re-read current source. Design lock order security guard→canonical workflow/operation→staff/student identity→academic section/quota/entitlement (sorted IDs)→child records; all modules must use same order, verify exact lock graph later. Proposed 24h staging/report expiry, protected durable history retention per institutional policy; no destructive deletion. Staff account link via user_profiles.staff_id, NOT student-only account_provisioning_requests. | STEP 00.06 dictionary, 00.07 permission registry, Phase 01 lock/MFA/storage/retention testing; no runtime claims. |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| HR-WFLOW-001 | HR master | active → archived | Current action authority and dependent refs review | Disable for new selections, historical ref retained | No hard delete of referenced master |
| HR-WFLOW-002 | Appointment | draft → submitted → approved → applied | Current review/approve/apply rights, explicit self-approval policy, expected revision; valid date interval | New effective appointment, service event and current projection/guard when effective | Reject/stale => no business change; retry same operation returns result |
| HR-WFLOW-003 | Leave submission | draft UI → pending | Eligible staff/type, one entitlement year, inclusive dates; file authority | Pending app, provisional calculation; no debit | Cross-year and zero counted days blocked |
| HR-WFLOW-004 | Leave approval | pending → approved/rejected | M05 approval, independent review if required; staff/entitlement locked; current calendar and overlap/balance | Freeze count and calendar, append decision, update status/audit/outbox | Insufficient balance or overlapping approved leave denies; no debit on reject |
| HR-WFLOW-005 | Leave cancellation | pending → cancelled; approved → reversed | Before start full reversal; after start separate correction only; reason/evidence, current approval | Append reversal; restore exactly once, notify routine impact | No duplicate credit; elapsed leave not silently restored |
| HR-WFLOW-006 | Adjustment | proposed → approved/applied | Signed nonzero full integer days; locked entitlement; resulting balance>=0 | Append adjustment, canonical operation, audit/outbox | Concurrent approval cannot overspend |
| HR-WFLOW-007 | Promotion | draft → submitted → approved → applied | Compatible new designation/type/department, effective date, impact, distinct review when required | Close old appointment, create successor; append service event; M05 effective auth update | Future date no early promotion; rollback all on failure |
| HR-WFLOW-008 | Separation | draft → submitted → approved → applied | Retirement/resignation, evidence, current authority/date; review dependencies | Close appointment when effective, append status event; affected grants reevaluated | No account-wide deletion; prior records intact |
| HR-WFLOW-009 | Salary information | proposed → authorized applied | Restricted write, nonnegative amount and no overlap, approval policy | Close interval/create successor and audit; no ledger | Future amount not current; no payment operation |
| HR-WFLOW-010 | Duty coordination | staff selected → canonical handoff | Current type and appropriate M07/M08 action | Owner service applies once, no second HR duty record | Unavailable owner fails closed |

## R2 additional business rules
| Rule ID | Topic | Requirement | Test reference |
| --- | --- | --- | --- |
| HR-BRX-001 | Master archive | Department/designation/employment/leave type active flag disables new use; referenced history retained. | HR-BTX-001 |
| HR-BRX-002 | Appointment intervals | Primary appointment nonoverlap, [from,to), HR approved. | HR-BTX-002 |
| HR-BRX-003 | Approval gate | Review and apply are separate where M05 requires; independent review cannot be bypassed. | HR-BTX-003 |
| HR-BRX-004 | Leave working days | Inclusive dates, unique approved working dates minus effective holidays; no duplicate holiday deduction. | HR-BTX-004 |
| HR-BRX-005 | Leave year | One entitlement year per request; split across years manually. | HR-BTX-005 |
| HR-BRX-006 | Leave count | V1 full days only, nonzero counted dates. | HR-BTX-006 |
| HR-BRX-007 | Freeze calendar | Approval stores approved count, version and protected counted dates; calendar edits not retroactive. | HR-BTX-007 |
| HR-BRX-008 | Leave overlap | Only effective approved not reversed intervals block overlapping leave; pending shown separately. | HR-BTX-008 |
| HR-BRX-009 | Balance lock | Entitled+adjustments−approved debit, no negative balance. | HR-BTX-009 |
| HR-BRX-010 | Reversal | Before first date only full cancellation; after start controlled correction with evidence; no silent elapsed credit. | HR-BTX-010 |
| HR-BRX-011 | Adjustment | Signed nonzero whole days, authority and operation reference. | HR-BTX-011 |
| HR-BRX-012 | Future employment | Effective boundary current authorization re-evaluation independent of scheduler. | HR-BTX-012 |
| HR-BRX-013 | Promotion | New appointment and event atomically, no change to code. | HR-BTX-013 |
| HR-BRX-014 | Salary | Restricted info only; nonnegative amount, nonoverlap effective periods; no payroll. | HR-BTX-014 |
| HR-BRX-015 | Service duration | Calendar elapsed since joining labelled; credited duration unresolved. | HR-BTX-015 |
| HR-BRX-016 | Duty handoff | M08/M07 canonical owner service, no new duplicate master. | HR-BTX-016 |

## R2 planned business acceptance scenarios
| Test ID | Concrete setup/action | Expected requirement | Rule |
| --- | --- | --- | --- |
| HR-BTX-001 | Archived type still appears in prior appointment. | Department/designation/employment/leave type active flag disables new use; referenced history retained. | HR-BRX-001 |
| HR-BTX-002 | Two concurrent overlapping appointments -> one fails. | Primary appointment nonoverlap, [from,to), HR approved. | HR-BRX-002 |
| HR-BTX-003 | Submitter lacks self approval -> deny approve. | Review and apply are separate where M05 requires; independent review cannot be bypassed. | HR-BRX-003 |
| HR-BTX-004 | Three days with one weekend and one weekday holiday -> one working day. | Inclusive dates, unique approved working dates minus effective holidays; no duplicate holiday deduction. | HR-BRX-004 |
| HR-BTX-005 | 31 Dec–1 Jan cross year -> block and explain split. | One entitlement year per request; split across years manually. | HR-BRX-005 |
| HR-BTX-006 | Request all closed days with working policy -> reject. | V1 full days only, nonzero counted dates. | HR-BRX-006 |
| HR-BTX-007 | Holiday added after approval -> old debit unchanged. | Approval stores approved count, version and protected counted dates; calendar edits not retroactive. | HR-BRX-007 |
| HR-BTX-008 | Two pending requests overlap; second approval after first blocked. | Only effective approved not reversed intervals block overlapping leave; pending shown separately. | HR-BRX-008 |
| HR-BTX-009 | Balance8, concurrent requests6+6 -> at most one commits. | Entitled+adjustments−approved debit, no negative balance. | HR-BRX-009 |
| HR-BTX-010 | Retry reversal -> exactly one restore. | Before first date only full cancellation; after start controlled correction with evidence; no silent elapsed credit. | HR-BRX-010 |
| HR-BTX-011 | Same operation retry -> same balance, no second adjustment. | Signed nonzero whole days, authority and operation reference. | HR-BRX-011 |
| HR-BTX-012 | Date crosses boundary during stale session -> affected grant denied. | Effective boundary current authorization re-evaluation independent of scheduler. | HR-BRX-012 |
| HR-BTX-013 | Failure after predecessor close -> rollback original appointment intact. | New appointment and event atomically, no change to code. | HR-BRX-013 |
| HR-BTX-014 | Salary change produces zero ledger/payment rows. | Restricted info only; nonnegative amount, nonoverlap effective periods; no payroll. | HR-BRX-014 |
| HR-BTX-015 | Break exists; do not present elapsed as paid service. | Calendar elapsed since joining labelled; credited duration unresolved. | HR-BRX-015 |
| HR-BTX-016 | Same operation via two entry screens -> one duty record. | M08/M07 canonical owner service, no new duplicate master. | HR-BRX-016 |

No scenarios executed on a database. All proposed transitions require owner acceptance; exact M05 permission registry follows STEP 00.07.

## R2 leave correction boundary
After leave begins, normal cancellation is disabled. A verified administrative error may be submitted as a separate HR correction workflow with original decision, documented reason, original frozen dates and proposed corrected dates/count, independent review if required. No partial-day or mid-leave discretionary restoration is supported. At apply, recompute from the original frozen calendar dates for that request (not current calendar), validate overlap/balance under the entitlement lock, append correction decision with prior reference and corrected counted days, and keep both original and correction evidence. If a valid corrected full-day count cannot be established, block and require policy review. Corrected approved request remains approved with latest valid decision determining effective debit; full pre-start reversal state is reversed. Original counted_days column is not overwritten; effective debit resolver follows authorized decision chain.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
