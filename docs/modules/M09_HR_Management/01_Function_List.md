# M09-01 — Function List

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Master scope
Department/designation/employment type; appointment; leave types/entitlement/application/approval/balance/adjustment; promotion; duty; salary information only; retirement/resignation; service history. Explicit calendar/working-day policy, no overlapping approved leave, transactional balance, routine warning not silent publication, historical appointment dates, no payroll ledger.

Dependencies: M04, M05, M07, M08; M14/M15 leave integration. All entries below are review proposals derived from the pinned baseline; M07 retains its previously presented 40 function IDs. No source changes.

| Function ID | Function | Page / service | Responsibility |
| --- | --- | --- | --- |
| HRF-001 | View HR Overview | P01 | Authorized staff/leave summaries; salary excluded from ordinary overview. |
| HRF-002 | View Staff Directory | P01 | Distinct linked teacher/employee staff; no duplicate master. |
| HRF-003 | Manage Departments | P02 | Create/edit/disable departments with dependency checks. |
| HRF-004 | Manage Designations | P02 | Create/edit compatible designation, staff type, optional department/rank. |
| HRF-005 | Manage Employment Types | P02 | Maintain allowed types; preserve historical references. |
| HRF-006 | Review Master Dependencies | P02 | Block destructive deletion of referenced HR master records. |
| HRF-007 | View Staff Appointments | P03 | Resolve effective and historical appointments. |
| HRF-008 | Create Initial Appointment | P03 | Authorized initial staff appointment coordinated with M07/M08 registration. |
| HRF-009 | Change Appointment | P03 | Effective dated authorized new appointment and history. |
| HRF-010 | Review Appointment Conflict | P03 | Reject overlapping primary appointment; verify staff type and dates. |
| HRF-011 | View Effective Employment | P03 | Resolve designation/type/status as of date; missing history distinct. |
| HRF-012 | Manage Leave Types | P04 | Explicit applicable staff type and day-count policy. |
| HRF-013 | Set Leave Entitlement | P04 | Staff/year/type annual entitlement; nonnegative days. |
| HRF-014 | View Leave Entitlements | P04 | Authorized entitlement records and effective policies. |
| HRF-015 | Calculate Leave Days | P05,P06 | Inclusive requested dates; explicit working/calendar-day count using M04 version. |
| HRF-016 | Create Leave Application | P05 | Authorized staff/type/dates/reason/private evidence, pending only. |
| HRF-017 | View Leave Applications | P05,P06 | Scoped pending/decided applications, safe details. |
| HRF-018 | Review Leave Eligibility | P06 | Check staff/type, entitlement, dates, overlap, calendar and permissions. |
| HRF-019 | Approve Leave | P06 | Transactional revalidation and authorized decision; no direct routine edit. |
| HRF-020 | Reject Leave | P06 | Authorized reason and recorded decision; no balance debit. |
| HRF-021 | Review Leave Correction | P06 | Proposed authorized cancellation/correction preserving audit; B-13: count unreversed confirmed conversions; release only on successful reversal. |
| HRF-022 | View Leave Balance | P07 | Entitlement plus approved adjustments minus approved leave; pending separate. |
| HRF-023 | Adjust Leave Balance | P07 | Authorized append-only positive/negative nonzero adjustment with reason. |
| HRF-024 | Review Routine Impact | P06,P07 | Identify affected published teacher slots; warn M14/M15, not publish changes. |
| HRF-025 | View Approved Leave | P07 | Distinct effective leave records and date-scoped staff list. |
| HRF-026 | Initiate Staff Promotion | P08 | Authorized new designation and effective date, review impact. |
| HRF-027 | Review & Apply Promotion | P08 | Separate applicable review/apply, new appointment and service event atomic. |
| HRF-028 | Coordinate Staff Duty | P09 | Use M08 employee_duties; teacher class responsibilities remain M07. |
| HRF-029 | View Duty Context | P09 | Authorized current/historical duty references, no independent duplicate table. |
| HRF-030 | Record Salary Information | P10 | Restricted amount/effective date/remarks, informational only. |
| HRF-031 | View Salary History | P10 | Restricted effective amounts and historical intervals. |
| HRF-032 | Correct Salary Information | P10 | Authorized versioned correction, no payroll/payment/ledger. |
| HRF-033 | Initiate Retirement | P11 | Staff/type/date/reason/private order file, authorized review. |
| HRF-034 | Initiate Resignation | P11 | Same effective separation workflow with distinct type. |
| HRF-035 | Review & Apply Separation | P11 | Authorized employment transition, service event, dependency and M05 eligibility coordination. |
| HRF-036 | View Service History | P12 | Appointments, promotion, separation and other authorized service events. |
| HRF-037 | Calculate Service Duration | P12 | Reference-date service calculation; gaps policy unresolved. |
| HRF-038 | Generate HR Reports | P13 | Directory, leave balance, applications/approved list, designation/service history and restricted salary. |
| HRF-039 | Provide Staff Eligibility | P03,P11,svc | Current effective employment state for M04/M05/M07/M08. |
| HRF-040 | Provide HR Events & Audit | P01,svc | Committed leave/appointment/eligibility events and safe outbox. |

## Dependency findings
| ID | Issue | Carry-forward |
| --- | --- | --- |
| HR-DF-001 | Staff master and initial appointment | Coordinate atomic registration, avoid circular dependencies |
| HR-DF-002 | Historical employment type | Proposed appointment type FK; current cache consistency pending |
| HR-DF-003 | Department/designation lifecycle | Department active available; designation/type archive columns proposed below |
| HR-DF-004 | Leave counting policy | Working/calendar explicit, full-day default proposal; partial leave and weekday mapping pending |
| HR-DF-005 | Cross-year entitlement | Block until split and balance policy approved |
| HR-DF-006 | Leave balance concurrency | Staff+entitlement lock, nonnegative balance, adjustments append-only |
| HR-DF-007 | Approved leave calendar snapshot | Baseline counted_days lacks version; propose snapshot/reference |
| HR-DF-008 | Leave correction/decision history | Baseline mutable status only; propose append-only decisions, reversal policy pending |
| HR-DF-009 | Future effective status | Resolver and revision at effective time; service status cache gap |
| HR-DF-010 | Promotion/separation approval | Proposed shared approved operation reference, no unapproved write |
| HR-DF-011 | Salary access/retention | Restricted exact permission registry, no payment; retention pending |
| HR-DF-012 | Routine warning | M14/M15 review, M20 future duty dependency; no automatic publish |

## Scope boundary
No attendance, RFID, fees/accounts, payroll/payment, guardian portal, online exams or unapproved new module. Salary information M09 only, restricted. No implementation.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 function scope, ownership and verification
| Function | Name | Page/service | Specific effect | Boundary |
| --- | --- | --- | --- | --- |
| HRF-001 | View HR Overview | P01 | Authorized staff/leave summaries; salary excluded from ordinary overview. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-002 | View Staff Directory | P01 | Distinct linked teacher/employee staff; no duplicate master. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-003 | Manage Departments | P02 | Create/edit/disable departments with dependency checks. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-004 | Manage Designations | P02 | Create/edit compatible designation, staff type, optional department/rank. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-005 | Manage Employment Types | P02 | Maintain allowed types; preserve historical references. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-006 | Review Master Dependencies | P02 | Block destructive deletion of referenced HR master records. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-007 | View Staff Appointments | P03 | Resolve effective and historical appointments. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-008 | Create Initial Appointment | P03 | Authorized initial staff appointment coordinated with M07/M08 registration. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-009 | Change Appointment | P03 | Effective dated authorized new appointment and history. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-010 | Review Appointment Conflict | P03 | Reject overlapping primary appointment; verify staff type and dates. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-011 | View Effective Employment | P03 | Resolve designation/type/status as of date; missing history distinct. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-012 | Manage Leave Types | P04 | Explicit applicable staff type and day-count policy. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-013 | Set Leave Entitlement | P04 | Staff/year/type annual entitlement; nonnegative days. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-014 | View Leave Entitlements | P04 | Authorized entitlement records and effective policies. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-015 | Calculate Leave Days | P05,P06 | Inclusive requested dates; explicit working/calendar-day count using M04 version. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-016 | Create Leave Application | P05 | Authorized staff/type/dates/reason/private evidence, pending only. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-017 | View Leave Applications | P05,P06 | Scoped pending/decided applications, safe details. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-018 | Review Leave Eligibility | P06 | Check staff/type, entitlement, dates, overlap, calendar and permissions. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-019 | Approve Leave | P06 | Transactional revalidation and authorized decision; no direct routine edit. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-020 | Reject Leave | P06 | Authorized reason and recorded decision; no balance debit. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-021 | Review Leave Correction | P06 | Proposed authorized cancellation/correction preserving audit; B-13: count unreversed confirmed conversions; release only on successful reversal. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-022 | View Leave Balance | P07 | Entitlement plus approved adjustments minus approved leave; pending separate. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-023 | Adjust Leave Balance | P07 | Authorized append-only positive/negative nonzero adjustment with reason. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-024 | Review Routine Impact | P06,P07 | Identify affected published teacher slots; warn M14/M15, not publish changes. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-025 | View Approved Leave | P07 | Distinct effective leave records and date-scoped staff list. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-026 | Initiate Staff Promotion | P08 | Authorized new designation and effective date, review impact. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-027 | Review & Apply Promotion | P08 | Separate applicable review/apply, new appointment and service event atomic. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-028 | Coordinate Staff Duty | P09 | Use M08 employee_duties; teacher class responsibilities remain M07. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-029 | View Duty Context | P09 | Authorized current/historical duty references, no independent duplicate table. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-030 | Record Salary Information | P10 | Restricted amount/effective date/remarks, informational only. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-031 | View Salary History | P10 | Restricted effective amounts and historical intervals. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-032 | Correct Salary Information | P10 | Authorized versioned correction, no payroll/payment/ledger. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-033 | Initiate Retirement | P11 | Staff/type/date/reason/private order file, authorized review. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-034 | Initiate Resignation | P11 | Same effective separation workflow with distinct type. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-035 | Review & Apply Separation | P11 | Authorized employment transition, service event, dependency and M05 eligibility coordination. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-036 | View Service History | P12 | Appointments, promotion, separation and other authorized service events. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-037 | Calculate Service Duration | P12 | Reference-date service calculation; gaps policy unresolved. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-038 | Generate HR Reports | P13 | Directory, leave balance, applications/approved list, designation/service history and restricted salary. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-039 | Provide Staff Eligibility | P03,P11,svc | Current effective employment state for M04/M05/M07/M08. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |
| HRF-040 | Provide HR Events & Audit | P01,svc | Committed leave/appointment/eligibility events and safe outbox. | Read-only or protected operation as specified; see M09-06 transition and M05 current authority |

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
