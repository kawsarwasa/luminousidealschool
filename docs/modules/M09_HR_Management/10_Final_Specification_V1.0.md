# M09-10 — Final Specification V1.0

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Normative draft register
All nine draft files are linked; final acceptance applies only after owner review and resolution of blockers. No new accepted requirement or repository mutation.

| Step | Draft file |
| --- | --- |
| M09-01 | [01_Function_List.md](01_Function_List.md) |
| M09-02 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| M09-03 | [03_Page_Structure.md](03_Page_Structure.md) |
| M09-04 | [04_Input_Specification.md](04_Input_Specification.md) |
| M09-05 | [05_Output_Specification.md](05_Output_Specification.md) |
| M09-06 | [06_Business_Rules.md](06_Business_Rules.md) |
| M09-07 | [07_Module_Integration.md](07_Module_Integration.md) |
| M09-08 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| M09-09 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Scope and dependency
Department/designation/employment type; appointment; leave types/entitlement/application/approval/balance/adjustment; promotion; duty; salary information only; retirement/resignation; service history. Explicit calendar/working-day policy, no overlapping approved leave, transactional balance, routine warning not silent publication, historical appointment dates, no payroll ledger.

M04, M05, M07, M08; M14/M15 leave integration

## Coverage
| Register | Count |
| --- | --- |
| functions | 40 |
| pages | 13 |
| sections | 63 |
| dialogs | 14 |
| baseline_inputs | 36 |
| additional_inputs | 13 |
| filters | 14 |
| automatic | 11 |
| input_total | 74 |
| outputs_excluding_reports | 20 |
| reports | 7 |
| output_total | 27 |
| business_rules_including_common | 35 |
| integration_contracts | 8 |
| other_module_mappings | 26 |
| baseline_db_register | 14 |
| db_candidates | 6 |
| findings | 12 |
| planned_test_scenarios | 152 |

## Function register
| ID | Function | Page/service |
| --- | --- | --- |
| HRF-001 | View HR Overview | P01 |
| HRF-002 | View Staff Directory | P01 |
| HRF-003 | Manage Departments | P02 |
| HRF-004 | Manage Designations | P02 |
| HRF-005 | Manage Employment Types | P02 |
| HRF-006 | Review Master Dependencies | P02 |
| HRF-007 | View Staff Appointments | P03 |
| HRF-008 | Create Initial Appointment | P03 |
| HRF-009 | Change Appointment | P03 |
| HRF-010 | Review Appointment Conflict | P03 |
| HRF-011 | View Effective Employment | P03 |
| HRF-012 | Manage Leave Types | P04 |
| HRF-013 | Set Leave Entitlement | P04 |
| HRF-014 | View Leave Entitlements | P04 |
| HRF-015 | Calculate Leave Days | P05,P06 |
| HRF-016 | Create Leave Application | P05 |
| HRF-017 | View Leave Applications | P05,P06 |
| HRF-018 | Review Leave Eligibility | P06 |
| HRF-019 | Approve Leave | P06 |
| HRF-020 | Reject Leave | P06 |
| HRF-021 | Review Leave Correction | P06 |
| HRF-022 | View Leave Balance | P07 |
| HRF-023 | Adjust Leave Balance | P07 |
| HRF-024 | Review Routine Impact | P06,P07 |
| HRF-025 | View Approved Leave | P07 |
| HRF-026 | Initiate Staff Promotion | P08 |
| HRF-027 | Review & Apply Promotion | P08 |
| HRF-028 | Coordinate Staff Duty | P09 |
| HRF-029 | View Duty Context | P09 |
| HRF-030 | Record Salary Information | P10 |
| HRF-031 | View Salary History | P10 |
| HRF-032 | Correct Salary Information | P10 |
| HRF-033 | Initiate Retirement | P11 |
| HRF-034 | Initiate Resignation | P11 |
| HRF-035 | Review & Apply Separation | P11 |
| HRF-036 | View Service History | P12 |
| HRF-037 | Calculate Service Duration | P12 |
| HRF-038 | Generate HR Reports | P13 |
| HRF-039 | Provide Staff Eligibility | P03,P11,svc |
| HRF-040 | Provide HR Events & Audit | P01,svc |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | HRF-001, HRF-002, HRF-040 | — | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-014 | HR-A-001, HR-A-002, HR-A-011 | HR-OUT-001, HR-OUT-014, HR-OUT-015 | — | — |
| P02 | HRF-003, HRF-004, HRF-005, HRF-006 | HR-IN-001, HR-IN-002, HR-IN-003, HR-IN-004, HR-IN-005, HR-IN-006, HR-IN-007, HR-X-001, HR-X-002 | HR-FLT-002 | HR-A-001, HR-A-011 | HR-OUT-002 | — | HR-MD-001, HR-MD-002, HR-MD-003 |
| P03 | HRF-007, HRF-008, HRF-009, HRF-010, HRF-011, HRF-039 | HR-IN-008, HR-IN-009, HR-IN-010, HR-IN-011, HR-IN-012, HR-X-003, HR-X-011 | HR-FLT-001, HR-FLT-004, HR-FLT-005, HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-002, HR-A-010, HR-A-011 | HR-OUT-003 | — | HR-MD-004 |
| P04 | HRF-012, HRF-013, HRF-014 | HR-IN-013, HR-IN-014, HR-IN-015, HR-IN-016, HR-IN-017, HR-IN-018, HR-X-004 | HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-011 | HR-A-001, HR-A-011 | HR-OUT-004 | — | HR-MD-005, HR-MD-006 |
| P05 | HRF-015, HRF-016, HRF-017 | HR-IN-019, HR-IN-020, HR-IN-021, HR-IN-022, HR-IN-023, HR-IN-024 | HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014 | HR-A-001, HR-A-003, HR-A-005, HR-A-011 | HR-OUT-005, HR-OUT-016 | HR-RPT-003 | HR-MD-007 |
| P06 | HRF-015, HRF-017, HRF-018, HRF-019, HRF-020, HRF-021, HRF-024 | HR-IN-025, HR-IN-026, HR-X-005, HR-X-011, HR-X-012 | HR-FLT-012 | HR-A-001, HR-A-003, HR-A-004, HR-A-005, HR-A-006, HR-A-007, HR-A-011 | HR-OUT-006, HR-OUT-016, HR-OUT-017, HR-OUT-019 | — | HR-MD-008, HR-MD-009 |
| P07 | HRF-022, HRF-023, HRF-024, HRF-025 | HR-X-005, HR-X-006, HR-X-007 | HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014 | HR-A-001, HR-A-004, HR-A-005, HR-A-007, HR-A-011 | HR-OUT-007, HR-OUT-014, HR-OUT-015, HR-OUT-017, HR-OUT-018, HR-OUT-019 | HR-RPT-002, HR-RPT-004 | HR-MD-006, HR-MD-010 |
| P08 | HRF-026, HRF-027 | HR-IN-027, HR-IN-028, HR-IN-029, HR-X-011, HR-X-012 | HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-002, HR-A-006, HR-A-011 | HR-OUT-008 | — | HR-MD-011 |
| P09 | HRF-028, HRF-029 | HR-X-010 | HR-FLT-011 | HR-A-001, HR-A-011 | HR-OUT-009 | — | — |
| P10 | HRF-030, HRF-031, HRF-032 | HR-IN-030, HR-IN-031, HR-X-008, HR-X-009, HR-X-011, HR-X-012 | HR-FLT-001, HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-008, HR-A-011 | HR-OUT-010 | HR-RPT-006 | HR-MD-012 |
| P11 | HRF-033, HRF-034, HRF-035, HRF-039 | HR-IN-032, HR-IN-033, HR-IN-034, HR-IN-035, HR-IN-036, HR-X-011, HR-X-012 | HR-FLT-010, HR-FLT-011 | HR-A-001, HR-A-002, HR-A-006, HR-A-007, HR-A-010, HR-A-011 | HR-OUT-011 | — | HR-MD-013 |
| P12 | HRF-036, HRF-037 | — | HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-FLT-014 | HR-A-001, HR-A-002, HR-A-009, HR-A-011 | HR-OUT-012, HR-OUT-020 | HR-RPT-005, HR-RPT-007 | HR-MD-014 |
| P13 | HRF-038 | HR-X-013 | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-013, HR-FLT-014 | HR-A-001, HR-A-011 | HR-OUT-013 | HR-RPT-001, HR-RPT-002, HR-RPT-003, HR-RPT-004, HR-RPT-005, HR-RPT-006, HR-RPT-007 | HR-MD-014 |

## Rules / transaction summary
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
## Decision and finding register
| ID | Topic | Carry-forward |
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

## Acceptance limitations
Draft structural coverage and identified semantic conflicts checked. Exact decisions, executable constraints, full source-to-ID semantic audit, security/concurrency/runtime/visual tests not complete; no claim of parity with fully reviewed M06. Review the separate batch audit and decision register.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 final review overlay — proposed only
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

## R2 page-level traceability
| Page | Name | Function IDs | Control IDs | Output/report IDs | Dialog IDs |
| --- | --- | --- | --- | --- | --- |
| P01 | HR Overview & Directory | HRF-001, HRF-002, HRF-040 | HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-014, HR-A-002 | HR-OUT-001, HR-OUT-014, HR-OUT-015 |  |
| P02 | HR Master Data | HRF-003, HRF-004, HRF-005, HRF-006 | HR-IN-001, HR-IN-002, HR-IN-003, HR-IN-004, HR-IN-005, HR-IN-006, HR-IN-007, HR-X-001, HR-X-002, HR-FLT-002 | HR-OUT-002 | HR-MD-001, HR-MD-002, HR-MD-003 |
| P03 | Appointments | HRF-007, HRF-008, HRF-009, HRF-010, HRF-011, HRF-039 | HR-IN-008, HR-IN-009, HR-IN-010, HR-IN-011, HR-IN-012, HR-X-003, HR-X-011, HR-NX-001, HR-NX-002, HR-NX-005, HR-FLT-001, HR-FLT-004, HR-FLT-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-010 | HR-OUT-003 | HR-MD-004 |
| P04 | Leave Types & Entitlements | HRF-012, HRF-013, HRF-014 | HR-IN-013, HR-IN-014, HR-IN-015, HR-IN-016, HR-IN-017, HR-IN-018, HR-X-004, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-011 | HR-OUT-004 | HR-MD-005, HR-MD-006 |
| P05 | Leave Applications | HRF-015, HRF-016, HRF-017 | HR-IN-019, HR-IN-020, HR-IN-021, HR-IN-022, HR-IN-023, HR-IN-024, HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-003, HR-A-005 | HR-OUT-005, HR-OUT-016, HR-RPT-003 | HR-MD-007 |
| P06 | Leave Review | HRF-015, HRF-017, HRF-018, HRF-019, HRF-020, HRF-021, HRF-024 | HR-IN-025, HR-IN-026, HR-X-005, HR-X-011, HR-X-012, HR-NX-003, HR-NX-004, HR-FLT-012, HR-A-003, HR-A-004, HR-A-005, HR-A-006, HR-A-007 | HR-OUT-006, HR-OUT-016, HR-OUT-017, HR-OUT-019 | HR-MD-008, HR-MD-009 |
| P07 | Leave Balance & Adjustments | HRF-022, HRF-023, HRF-024, HRF-025 | HR-X-005, HR-X-006, HR-X-007, HR-FLT-001, HR-FLT-002, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-004, HR-A-005, HR-A-007 | HR-OUT-007, HR-OUT-014, HR-OUT-015, HR-OUT-017, HR-OUT-018, HR-OUT-019, HR-RPT-002, HR-RPT-004 | HR-MD-006, HR-MD-010 |
| P08 | Promotion | HRF-026, HRF-027 | HR-IN-027, HR-IN-028, HR-IN-029, HR-X-011, HR-X-012, HR-NX-002, HR-NX-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-006 | HR-OUT-008 | HR-MD-011 |
| P09 | Duty Coordination | HRF-028, HRF-029 | HR-X-010, HR-FLT-011 | HR-OUT-009 |  |
| P10 | Salary Information | HRF-030, HRF-031, HRF-032 | HR-IN-030, HR-IN-031, HR-X-008, HR-X-009, HR-X-011, HR-X-012, HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-A-008 | HR-OUT-010, HR-RPT-006 | HR-MD-012 |
| P11 | Separation | HRF-033, HRF-034, HRF-035, HRF-039 | HR-IN-032, HR-IN-033, HR-IN-034, HR-IN-035, HR-IN-036, HR-X-011, HR-X-012, HR-NX-002, HR-NX-005, HR-FLT-010, HR-FLT-011, HR-A-002, HR-A-006, HR-A-007, HR-A-010 | HR-OUT-011 | HR-MD-013 |
| P12 | Service History | HRF-036, HRF-037 | HR-FLT-001, HR-FLT-010, HR-FLT-011, HR-FLT-014, HR-A-002, HR-A-009 | HR-OUT-012, HR-OUT-020, HR-RPT-005, HR-RPT-007 | HR-MD-014 |
| P13 | HR Reports | HRF-038 | HR-X-013, HR-FLT-001, HR-FLT-002, HR-FLT-003, HR-FLT-004, HR-FLT-005, HR-FLT-006, HR-FLT-007, HR-FLT-008, HR-FLT-009, HR-FLT-010, HR-FLT-013, HR-FLT-014 | HR-OUT-013, HR-RPT-001, HR-RPT-002, HR-RPT-003, HR-RPT-004, HR-RPT-005, HR-RPT-006, HR-RPT-007 | HR-MD-014 |

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| HR-SC-001 | departments / designations / employment_types | RETAIN/EXTEND HR | departments existing is_active; designations and employment_types add is_active BOOLEAN R default true | Existing U keys; referenced archive not delete; disabled not selectable for new work | B-03/B-06 |
| HR-SC-002 | staff_appointments | EXTEND HR | employment_type_id UUID R FK employment_types; department_id UUID NULL FK departments; revision BIGINT R default 1 | Nonoverlap primary staff appointment [from,to); same school; teacher department not invented; compatible designation/type/department | B-03/B-06 |
| HR-SC-003 | staff_service_events | EXTEND HR | old_status VARCHAR(20) NULL; new_status VARCHAR(20) NULL; old_employment_type_id/new_employment_type_id UUID NULL; old_department_id/new_department_id UUID NULL; operation_reference UUID R; change_revision BIGINT R; supersedes_event_id UUID NULL | Append-only; unique school/operation/event type as applicable; same staff predecessor; approved effective event only; correct via successor | B-03/B-09 |
| HR-SC-004 | hr_workflow_requests | NEW HR | staff_id UUID R; operation_reference UUID R; operation_type VARCHAR(40) R; request_payload JSONB R protected; request_fingerprint VARCHAR(128) R; status VARCHAR(20) R default draft; revision BIGINT R default 1; reviewed_by UUID NULL; approved_by UUID NULL; approved_at TIMESTAMPTZ NULL; applied_at TIMESTAMPTZ NULL; effective_date DATE C; result_event_id UUID NULL | U(school_id,operation_reference); approval/apply guards; typed allowlisted payload, no raw secret; apply idempotent; only actual committed service event | B-03/B-09 |
| HR-SC-005 | leave_applications | EXTEND HR | revision BIGINT R default 1; calendar_version_reference UUID NULL (M04 compatible reference exact type pending); counted_dates JSONB NULL protected | Required entitlement/count/snapshot on approved; frozen count; no overlap approved intervals; current status projection | B-07/B-08 |
| HR-SC-006 | leave_decisions | NEW HR | application_id UUID R; operation_reference UUID R; old_status VARCHAR(20) R; new_status VARCHAR(20) R; decided_by UUID R; decided_at TIMESTAMPTZ R; reason TEXT C; counted_days NUMERIC(7,2) NULL; prior_decision_id UUID NULL; reviewed_revision BIGINT R | Append-only, U(school_id,operation_reference); same app predecessor; cancellation/reversal restore at most once; entitlement locked | B-08 |
| HR-SC-007 | leave_entitlements / leave_adjustments | RETAIN HR | Existing numeric types, signed adjustment; candidate integer V1 policy | Entitlement U(staff,year,type), >=0; approved signed nonzero adjustment append-only, no negative balance; prevent duplicate operation via HR workflow reference (add adjustment operation_reference UUID R) | B-07/B-08 |
| HR-SC-008 | staff_salary_records | RETAIN/EXTEND HR | revision BIGINT R default 1; supersedes_record_id UUID NULL | Nonnegative; [from,to) nonoverlap; restricted, no ledger or payment; authorized correction only | B-09/B-16 |
| HR-SC-009 | leave_types | EXTEND HR | is_active BOOLEAN R default true | Existing unique key, explicit day count; disabled types cannot receive new applications, historical entitlements remain readable | B-07 |

## R2 register reconciliation
| Register | R1 | R2 |
| --- | --- | --- |
| Functions | 40 | 40 |
| Pages | 13 | 13 |
| Sections | 63 | 63 |
| Dialogs | 14 | 14 |
| Input/control IDs | 74 | 79 |
| Output/report IDs | 27 | 27 |
| Business rule IDs | 35 | 51 |
| Planned module scenarios | 152 | 168 |

First nine R2 documents are the detailed proposed normative set after acceptance, not current approved specifications. R2 schema groups contain candidate constraints, not executable DDL. Further permission, calendar/default, media and concurrency verification gates remain. No runtime or visual tests; no GitHub push.

## R2 leave correction boundary
After leave begins, normal cancellation is disabled. A verified administrative error may be submitted as a separate HR correction workflow with original decision, documented reason, original frozen dates and proposed corrected dates/count, independent review if required. No partial-day or mid-leave discretionary restoration is supported. At apply, recompute from the original frozen calendar dates for that request (not current calendar), validate overlap/balance under the entitlement lock, append correction decision with prior reference and corrected counted days, and keep both original and correction evidence. If a valid corrected full-day count cannot be established, block and require policy review. Corrected approved request remains approved with latest valid decision determining effective debit; full pre-start reversal state is reversed. Original counted_days column is not overwritten; effective debit resolver follows authorized decision chain.


## R3 controlling semantic clarification — B-07/B-08/B-09

Approval requires staff/year/type entitlement and frozen M04 counted dates. Pending leave does not debit. Full pre-start cancellation restores the original debit once; after start, authorized evidence-based correction only, no auto credit for elapsed dates. Future employment approval does not alter eligibility early; after effective boundary M05 current authority must deny affected grants even if asynchronous projection is stale.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
