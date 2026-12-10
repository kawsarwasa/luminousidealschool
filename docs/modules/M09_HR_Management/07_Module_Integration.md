# M09-07 — Module Integration

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Cross-module matrix (26 other modules)
| Module | Name | Relationship | Contract reference |
| --- | --- | --- | --- |
| M01 | Public Website | Applicable contract | HR-INT-006 |
| M02 | CMS | Applicable contract | HR-INT-006 |
| M03 | Admin Dashboard | Applicable contract | HR-INT-004 |
| M04 | School Configuration | Applicable contract | HR-INT-001 |
| M05 | User & Permission | Applicable contract | HR-INT-002 |
| M06 | Student Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M07 | Teacher Management | Applicable contract | HR-INT-003 |
| M08 | Employee Management | Applicable contract | HR-INT-003 |
| M10 | Manual Admission | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M11 | Online Admission | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M12 | Class & Subject | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M13 | Curriculum & Syllabus | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M14 | Manual Class Routine | Applicable contract | HR-INT-005 |
| M15 | Automatic Class Routine | Applicable contract | HR-INT-005 |
| M16 | Printable ID Card | Applicable contract | HR-INT-007 |
| M17 | Question Bank | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M18 | Manual Question Paper | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M19 | Automatic Question Generator | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M20 | Examination Management | Applicable contract | HR-INT-008 |
| M21 | Automatic Result | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M22 | Marksheet | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M23 | Admit Card | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M24 | Automatic Seat Plan | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M25 | Student Portal | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M26 | Teacher Portal | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M27 | Student Promotion | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |

## Contract register
| ID | Source/consumer | Existing reference or proposed family | Minimum payload/data | Required behavior |
| --- | --- | --- | --- | --- |
| HR-INT-001 | M04 | SC-INT-004/014; SC-EVT-016 | Calendar version, working days, holidays; staff/designation context | Explicit policy; historical approval snapshot, signatory eligibility |
| HR-INT-002 | M05 | UP-INT-003/004/009/010/011/015; UP-EVT-015 | Current staff state, authorization and applicable approval/apply grants | Coordinated revision; StaffEligibilityChanged canonical |
| HR-INT-003 | M07/M08 | Shared staff master and initial appointment | Staff identity/type; effective appointment/status, leave, duties | One common record and one authoritative workflow; no duplicate duties |
| HR-INT-004 | M03 | DASH-INT-008, KPI011/012 | Staff ID/type, approved effective leave/date, effective employment | Distinct staff count; no pending leave in approved counts |
| HR-INT-005 | M14/M15 | Approved leave impact | Date range, staff/teacher reference, approved state, impacted slots | Warn/review only, no silent publication |
| HR-INT-006 | M01/M02 | Public directory context via M07/M08 | Approved designation and safe eligibility | No private HR/leave/salary in public profile |
| HR-INT-007 | M16 | Authorized staff identity context via M07/M08 | Applicable effective designation for new ID issuance | Historical issued snapshot remains |
| HR-INT-008 | M20 | Examination duty dependency | Effective employment/approved leave reference for authorized review | M20 final exam duty policy; no automatic rewrite |

## Events
StaffEligibilityChanged (existing UP-EVT-015/SC-EVT-016); proposed StaffAppointmentChanged, StaffPromotionApplied, StaffSeparationApplied, LeaveDecisionChanged, LeaveEntitlementChanged, LeaveAdjustmentRecorded, StaffSalaryInformationChanged (restricted safe reference only). Shared canonical event registry pending; salary amount never event payload.

Reuse event_outbox/event_deliveries, critical_events and M05 school_security_policies. M05 UP-DB-018 account_provisioning_requests is student-only; M07–M09 use M05 user_profiles.staff_id and authorized staff account workflow. Existing 14-field envelope: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. No raw NID, leave reason, salary amount, guardian phone, credential or private URL. Canonical event ID registry pending STEP 00.07.

Request contract uses current trusted institution/actor/action/target/academic context, expected revision, approved operation and correlation/idempotency reference, not client claims. Response uses contract ID, status, authorization decision, safe data, applied scope, current revision, reference date, safe dependency/error code and message. Reuse M05 statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. Empty authorized set SUCCESS; missing required source not success.

## Planned integration tests
| Test ID | Contract | Expected |
| --- | --- | --- |
| HR-INT-T-001 | HR-INT-001 | Explicit policy; historical approval snapshot, signatory eligibility |
| HR-INT-T-002 | HR-INT-002 | Coordinated revision; StaffEligibilityChanged canonical |
| HR-INT-T-003 | HR-INT-003 | One common record and one authoritative workflow; no duplicate duties |
| HR-INT-T-004 | HR-INT-004 | Distinct staff count; no pending leave in approved counts |
| HR-INT-T-005 | HR-INT-005 | Warn/review only, no silent publication |
| HR-INT-T-006 | HR-INT-006 | No private HR/leave/salary in public profile |
| HR-INT-T-007 | HR-INT-007 | Historical issued snapshot remains |
| HR-INT-T-008 | HR-INT-008 | M20 final exam duty policy; no automatic rewrite |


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

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 explicit canonical event mapping
| ID | Canonical/candidate event | Owner | Prior reference | Trigger after commit | Consumer effect |
| --- | --- | --- | --- | --- | --- |
| HR-EV-001 | StaffEligibilityChanged | M09 | UP-EVT-015; SC-EVT-016 | Effective eligible state changed | M05/M04 and staff consumers |
| HR-EV-002 | StaffAppointmentChanged | M09 | Candidate | Appointment applied | M07/M08/M03 |
| HR-EV-003 | LeaveDecisionChanged | M09 | Candidate | Approval/reversal committed | M03/M14/M15/M20 authorized impact |
| HR-EV-004 | LeaveEntitlementChanged | M09 | Candidate | Entitlement/adjustment committed | M09 balance refresh |
| HR-EV-005 | StaffSalaryInformationChanged | M09 | Restricted candidate | Effective salary info change | Only safe ref, no amount |

## R2 output-to-integration ownership
| Output | Title | Authoritative source | Owner/consumer context | Guard |
| --- | --- | --- | --- | --- |
| HR-OUT-001 | HR overview and staff directory | staff,teachers,employees, M09 | M07/M08 shared staff, M07, M08, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-002 | Master registry | departments,designations,employment_types | Applicable authorized owner service per source register | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-003 | Appointment view | staff_appointments,staff,designations | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-004 | Leave settings | leave_types,leave_entitlements | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-005 | Leave application list | leave_applications | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-006 | Leave decision review | leave_applications,leave_entitlements,leave_adjustments,M04,M14 | M09, M04, M14/M15 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-007 | Balance and adjustment view | leave_entitlements,leave_applications,leave_adjustments | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-008 | Promotion outcome | staff_appointments,staff_service_events | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-009 | Duty context | M08 employee_duties,M07 assignments | M08 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-010 | Salary info | staff_salary_records | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-011 | Separation outcome | staff_service_events,staff_appointments,M05 | M07/M08 shared staff, M09, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-012 | Service history | staff_appointments,staff_service_events | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-013 | Report preview | Applicable dataset,M04 | M04 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-014 | Teachers on approved leave | leave_applications,staff,teachers | M07/M08 shared staff, M07, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-015 | Employees on approved leave | leave_applications,staff,employees | M07/M08 shared staff, M08, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-016 | Leave days | M04 calendar,leave_types | M09, M04 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-017 | Leave balance | Entitlement,adjustment,approved requests | Applicable authorized owner service per source register | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-018 | Pending days | leave_applications | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-019 | Affected routine slots | M14/M15 | M14/M15 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-OUT-020 | Service duration | staff.joining_date and HR history | M07/M08 shared staff | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-001 | Staff Directory | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-002 | Leave Balance Report | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-003 | Leave Application Register | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-004 | Approved Leave List | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-005 | Designation History | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-006 | Salary Information | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| HR-RPT-007 | Service History | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |

## R2 cross-module transaction/decision contracts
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

Use existing M05/M06 request/response/status/envelope contracts, not a parallel schema. Authorization revision only M05; M04 config version distinct. Event refresh never grants authority; consumers idempotent and current source checked. Outbox and audit same source transaction. No new API or microservice requirement.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
