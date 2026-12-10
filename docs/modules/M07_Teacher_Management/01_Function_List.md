# M07-01 — Function List

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Master scope
Registration/profile; qualifications/experience; employment; conditional MPO/NTRCA; expertise; class-subject assignment; class teacher; availability; workload; substitute suggestion; routine; exam duty; question contribution; documents/service history; search/export. Master: common staff; expertise ≠ actual assignment; academic combination; availability overlap; public whitelist; separation review.

Dependencies: M04, M05, M09, M12. All entries below are review proposals derived from the pinned baseline; M07 retains its previously presented 40 function IDs. No source changes.

| Function ID | Function | Page / service | Responsibility |
| --- | --- | --- | --- |
| TCF-001 | View & Search Teachers | P01 | Search authorized teacher IDs/names; designation, employment, expertise and actual assignment filters distinct. |
| TCF-002 | View Teacher Profile | P03 | Resolve common staff and teacher extension with permitted metadata. |
| TCF-003 | Register Teacher | P02 | Create common staff and teacher extension or link verified eligible staff; coordinate initial appointment with M09. |
| TCF-004 | Edit Teacher Profile | P02 | Edit permitted personal/teacher fields; employment changes via M09. |
| TCF-005 | Generate Unique Teacher ID | P02 | Resolve immutable common staff code, atomic school-wide allocation. |
| TCF-006 | Review Duplicate Staff Identity | P02 | Review possible staff/NID match across M07/M08, no auto merge. |
| TCF-007 | Manage Teacher Photo | P02,P03 | Private photo attach/replace; public publication controlled by M02. |
| TCF-008 | Calculate Service Duration | P03,P10 | Resolve joining date and HR history as of reference date; no guessed breaks. |
| TCF-009 | Add Educational Qualification | P04 | Add validated repeating qualification row. |
| TCF-010 | Manage Educational Qualifications | P04 | View/edit/archive with audit; no destructive referenced history. |
| TCF-011 | Add Previous Experience | P04 | Record previous employer, designation and dates. |
| TCF-012 | Manage Experience Records | P04 | Validate date ordering and update with audit. |
| TCF-013 | View Employment Information | P03,P10 | Read M09 effective designation/type/appointment. |
| TCF-014 | Coordinate Employment Changes | P10 | Navigate authorized M09 workflow; never duplicate HR decision. |
| TCF-015 | Manage MPO & NTRCA Information | P02,P03 | Conditional protected teacher identifiers. |
| TCF-016 | Assign Subject Expertise | P05 | Link applicable subject master to teacher. |
| TCF-017 | Update Subject Expertise | P05 | Review removal impact; do not revoke unrelated grant automatically. |
| TCF-018 | View Teacher Expertise | P05,P01 | Show expertise separately from actual assignments. |
| TCF-019 | Assign Teacher to Class & Subject | P06 | Link teacher and valid class-section/class-subject with effective dates. |
| TCF-020 | Validate Teaching Assignment | P06 | Check eligibility, year, medium/group, interval and duplicates. |
| TCF-021 | View Assigned Classes & Subjects | P03,P06 | Resolve effective teaching assignments at explicit date/year. |
| TCF-022 | Change or End Teaching Assignment | P06 | Close prior interval; preserve routine/exam history. |
| TCF-023 | Assign Class Teacher | P06 | Create authorized class-section responsibility, separate subject grant. |
| TCF-024 | Manage Class Teacher Assignment | P06 | Review replacement and effective history. |
| TCF-025 | Configure Teacher Availability | P07 | Record year, weekday, start/end and availability type. |
| TCF-026 | Manage Availability Schedule | P07 | Change future constraints with impact review. |
| TCF-027 | Validate Availability Conflicts | P07 | Reject invalid overlapping or contradictory intervals. |
| TCF-028 | Configure Teacher Workload Limits | P07 | Optional positive daily/weekly period limits; explicit missing policy. |
| TCF-029 | View Teacher Workload | P07,P08 | Derive scheduled periods from effective published routine, not attendance. |
| TCF-030 | Suggest Substitute Teachers | P07,P08 | Screen expertise, assignment eligibility, leave, availability, conflicts and limits; no automatic assignment. |
| TCF-031 | View Personal Class Routine | P08 | Read M14/M15 authorized published effective routine. |
| TCF-032 | View Examination Duties | P08 | Read M20 authorized examination duties. |
| TCF-033 | View Question Contributions | P08 | Read M17 contribution counts/review context without exposing question content. |
| TCF-034 | Upload Teacher Documents | P09 | Attach validated private staff document. |
| TCF-035 | Manage Teacher Documents | P09 | Authorized metadata, download, replacement/archive. |
| TCF-036 | View Teacher Service History | P10 | Resolve M09 service events and M07 assignment history separately. |
| TCF-037 | Manage Teacher Status Context | P10 | M09 status workflow and M05 eligibility review; no blanket disable. |
| TCF-038 | Print & Export Teacher Information | P11,P03 | Authorized directory, qualification, history, subject-wise reports. |
| TCF-039 | Integrate Teacher User Account | P03 | M05 verified staff link/provisioning; actual account outcome separate. |
| TCF-040 | Provide Teacher Data & Change Events | P03,svc | Authoritative staff/teacher projections and shared audit/outbox. |

## Dependency findings
| ID | Issue | Carry-forward |
| --- | --- | --- |
| TC-DF-001 | Common staff code and cross-type reuse | M07/M08/M09 shared service; exact format/type transition open |
| TC-DF-002 | Duplicate identity and NID | Normalization, evidence and storage decisions open |
| TC-DF-003 | Qualification/experience repeating rows | Retain baseline tables; audit correction/retention |
| TC-DF-004 | Designation/employment/appointment | M09 owns history; baseline lacks historical employment type |
| TC-DF-005 | MPO/NTRCA applicability | Institution policy; no external statutory claim |
| TC-DF-006 | Expertise/actual assignment | Effective assignment intervals; expertise history strategy unresolved |
| TC-DF-007 | Class teacher scope | Exclusive unless approved exception; no all-subject grant |
| TC-DF-008 | Availability/default/leave | Default and type semantics; time mapping unresolved |
| TC-DF-009 | Workload/substitute | Distinct slots, exact limit fallback and M14 approval |
| TC-DF-010 | M05 link/eligibility | Shared staff link, coordinated revision and lock protocol |
| TC-DF-011 | Historical routine/exam/question context | Owning module snapshots and dependency checks |
| TC-DF-012 | Private/public/report security | M02 whitelist, media lifecycle and retention |

## Scope boundary
No attendance, RFID, fees/accounts, payroll/payment, guardian portal, online exams or unapproved new module. Salary information M09 only, restricted. No implementation.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 function scope, ownership and verification
| Function | Name | Page/service | Specific effect | Boundary |
| --- | --- | --- | --- | --- |
| TCF-001 | View & Search Teachers | P01 | Search authorized teacher IDs/names; designation, employment, expertise and actual assignment filters distinct. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-002 | View Teacher Profile | P03 | Resolve common staff and teacher extension with permitted metadata. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-003 | Register Teacher | P02 | Create common staff and teacher extension or link verified eligible staff; coordinate initial appointment with M09. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-004 | Edit Teacher Profile | P02 | Edit permitted personal/teacher fields; employment changes via M09. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-005 | Generate Unique Teacher ID | P02 | Resolve immutable common staff code, atomic school-wide allocation. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-006 | Review Duplicate Staff Identity | P02 | Review possible staff/NID match across M07/M08, no auto merge. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-007 | Manage Teacher Photo | P02,P03 | Private photo attach/replace; public publication controlled by M02. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-008 | Calculate Service Duration | P03,P10 | Resolve joining date and HR history as of reference date; no guessed breaks. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-009 | Add Educational Qualification | P04 | Add validated repeating qualification row. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-010 | Manage Educational Qualifications | P04 | View/edit/archive with audit; no destructive referenced history. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-011 | Add Previous Experience | P04 | Record previous employer, designation and dates. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-012 | Manage Experience Records | P04 | Validate date ordering and update with audit. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-013 | View Employment Information | P03,P10 | Read M09 effective designation/type/appointment. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-014 | Coordinate Employment Changes | P10 | Navigate authorized M09 workflow; never duplicate HR decision. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-015 | Manage MPO & NTRCA Information | P02,P03 | Conditional protected teacher identifiers. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-016 | Assign Subject Expertise | P05 | Link applicable subject master to teacher. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-017 | Update Subject Expertise | P05 | Review removal impact; do not revoke unrelated grant automatically. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-018 | View Teacher Expertise | P05,P01 | Show expertise separately from actual assignments. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-019 | Assign Teacher to Class & Subject | P06 | Link teacher and valid class-section/class-subject with effective dates. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-020 | Validate Teaching Assignment | P06 | Check eligibility, year, medium/group, interval and duplicates. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-021 | View Assigned Classes & Subjects | P03,P06 | Resolve effective teaching assignments at explicit date/year. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-022 | Change or End Teaching Assignment | P06 | Close prior interval; preserve routine/exam history. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-023 | Assign Class Teacher | P06 | Create authorized class-section responsibility, separate subject grant. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-024 | Manage Class Teacher Assignment | P06 | Review replacement and effective history. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-025 | Configure Teacher Availability | P07 | Record year, weekday, start/end and availability type. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-026 | Manage Availability Schedule | P07 | Change future constraints with impact review. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-027 | Validate Availability Conflicts | P07 | Reject invalid overlapping or contradictory intervals. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-028 | Configure Teacher Workload Limits | P07 | Optional positive daily/weekly period limits; explicit missing policy. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-029 | View Teacher Workload | P07,P08 | Derive scheduled periods from effective published routine, not attendance. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-030 | Suggest Substitute Teachers | P07,P08 | Screen expertise, assignment eligibility, leave, availability, conflicts and limits; no automatic assignment. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-031 | View Personal Class Routine | P08 | Read M14/M15 authorized published effective routine. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-032 | View Examination Duties | P08 | Read M20 authorized examination duties. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-033 | View Question Contributions | P08 | Read M17 contribution counts/review context without exposing question content. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-034 | Upload Teacher Documents | P09 | Attach validated private staff document. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-035 | Manage Teacher Documents | P09 | Authorized metadata, download, replacement/archive. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-036 | View Teacher Service History | P10 | Resolve M09 service events and M07 assignment history separately. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-037 | Manage Teacher Status Context | P10 | M09 status workflow and M05 eligibility review; no blanket disable. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-038 | Print & Export Teacher Information | P11,P03 | Authorized directory, qualification, history, subject-wise reports. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-039 | Integrate Teacher User Account | P03 | M05 verified staff link/provisioning; actual account outcome separate. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |
| TCF-040 | Provide Teacher Data & Change Events | P03,svc | Authoritative staff/teacher projections and shared audit/outbox. | Read-only or protected operation as specified; see M07-06 transition and M05 current authority |

## R2 decision resolutions (proposed, owner acceptance required)
| Decision | Topic | Resolved proposal | Remaining gate |
| --- | --- | --- | --- |
| B-01 | Common staff identity | Use immutable school-wide STF- + minimum six decimal digits (max40), one atomic shared sequence. teacher/employee mutually exclusive in V1; verified same-type reuse only. Existing staff of opposite type must be reviewed and blocked from automatic conversion, not duplicated. Retain existing valid legacy code; no COUNT+1. Dual roles via M05 permissions only, not dual staff extensions. | Future dual employment/type transition requires explicit new policy; no migration now. |
| B-02 | NID and duplicate review | Store protected textual NID (max32); normalize outer whitespace and Bangla decimal digits to ASCII for comparison; reject embedded separators/non-digits for new supplied NID rather than silently deleting characters. Do not infer official validity or mandatory length. Missing remains NULL. Compare within school; exact normalized nonblank duplicate blocks new identity pending verified reuse/correction; name/phone match review only. Evidence-bound review decision, reason, actor/time and fingerprint; no auto merge. | Institution decides required NID applicability/official validation and retention; encryption/index tradeoff Phase 01. |
| B-03 | Appointment and employment history | One initial staff+extension+M09 primary appointment transaction for new staff. Existing compatible staff links only after review; no new overlapping appointment. M09 owns effective designation/type/status. Appointment interval [from,to), open end NULL; current staff designation/type/status is projection, not historical authority. Staff status as-of: active, inactive, resigned, retired (proposed); approved reactivation/correction explicit; no backdated silent rewrite. Service duration label calendar elapsed since joining, not credited service; optional credited calculation deferred. | M09 HR masters must be ready before staff create; Phase 04 staged FK/service dependency. No payroll. |
| B-04 | Teaching assignment ownership | M07 owns canonical write service and eligibility; M12 owns academic combinations and may call same service. Distinct pair teacher/class-section/class-subject with nonoverlap [from,to). Multiple teachers for same class-subject allowed where authorized; duplicate same teacher pair blocked; one effective class teacher per section. Expertise separate; class teacher does not imply subject mark entry. Actual pair + current complete grant + M20 editable context required. | M14/M15 allocation of periods among co-teachers remains later solver policy. |
| B-05 | Availability and workload | M04 SC-DC-010 zero-based Monday=0…Sunday=6 (not ISO; convert ISO 1–7 at boundary); year-scoped, explicit available/unavailable intervals, [start,end), no overlap, within configured teaching calendar. No row means UNKNOWN, not unavailable or unlimited; use institution-approved explicit schedule/limit only when recorded. Missing daily or weekly limit without approved default => cannot assert eligibility; explicit positive limits, daily<=weekly. Count distinct actual published teaching slots, include approved substitutions, leave separately. Candidate suggestion requires effective eligibility, expertise, actual assignment or authorized temporary assignment path, availability, no leave/conflict, both limits; M14 approves. | Institution default values and solver co-teaching/period constraints approved in M14/M15; no guessed default. |
| B-09 | Future effective employment change | Approval and application separate. Future approved promotion/separation stored as effective schedule; no early loss of access or early designation. As-of reads and protected writes resolve current institution-local date, current appointment/event, authorization revision. At boundary current authority must deny affected grants even if scheduler/event delayed; synchronously refresh security state under shared guard when applicable, no relying on cache. Do not delete account; other valid grants evaluated. | Scheduler/locking/performance tested Phase 01; independent review and self-approval policy M05 unchanged. |
| B-15 | Public staff field whitelist | M02 staff_public_profiles publication only. For teacher, published name/designation/subject/approved photo per M01 P04; medium only approved filter/context; employee name/designation/approved photo per P05. Qualification summary only if already authorized CMS whitelist, otherwise omit. No NID, private contact, address, leave, salary, documents, auth IDs. Staff registration/edit does not auto-publish; publication review and current eligibility rules. | Exact optional public fields stay existing M01/M02 approved scope; no expanded whitelist. |
| B-16 | Security, event, retention, concurrency | Use M05 trusted school/action/object/scope and applicable MFA/independent review, authorization revision guarded for access-changing writes. Shared critical_events/outbox/deliveries; 14-field existing envelope, no sensitive raw data; after commit dispatch at least once, idempotent consumer, re-read current source. Design lock order security guard→canonical workflow/operation→staff/student identity→academic section/quota/entitlement (sorted IDs)→child records; all modules must use same order, verify exact lock graph later. Proposed 24h staging/report expiry, protected durable history retention per institutional policy; no destructive deletion. Staff account link via user_profiles.staff_id, NOT student-only account_provisioning_requests. | STEP 00.06 dictionary, 00.07 permission registry, Phase 01 lock/MFA/storage/retention testing; no runtime claims. |
