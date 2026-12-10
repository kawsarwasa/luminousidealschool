# M08-01 — Function List

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Master scope
Registration/profile/designation/department/employment; qualifications/experience; duty assignment; documents; service history; status; search/export. Common staff record, unique employee ID, status affects access, no attendance/payroll, duty end >= start.

Dependencies: M05, M09; shared M07 staff service. All entries below are review proposals derived from the pinned baseline; M07 retains its previously presented 40 function IDs. No source changes.

| Function ID | Function | Page / service | Responsibility |
| --- | --- | --- | --- |
| EMF-001 | View & Search Employees | P01 | Authorized distinct employee list, filters and pagination. |
| EMF-002 | View Employee Profile | P03 | Resolve employee extension and shared staff master. |
| EMF-003 | Register Employee | P02 | Create common staff + employee extension with M09 initial appointment; verified reuse only. |
| EMF-004 | Edit Employee Profile | P02 | Edit personal data under current authorization, not independent employment changes. |
| EMF-005 | Resolve Unique Employee ID | P02 | Immutable shared staff code, no duplicate sequence. |
| EMF-006 | Review Duplicate Staff Identity | P02 | Same protected cross-type review as M07; no auto merge. |
| EMF-007 | Manage Employee Photo | P02,P03 | Private photo attach/replace, public publication separate. |
| EMF-008 | Calculate Service Duration | P03,P07 | M09 effective service context, as-of date. |
| EMF-009 | View Designation & Department | P03,P07 | M09 designation and employee department reference. |
| EMF-010 | Coordinate Designation/Department Change | P07 | Approved M09 workflow; do not directly alter HR history. |
| EMF-011 | View Employment Information | P03,P07 | Effective employment type, joining date, appointment history. |
| EMF-012 | Add Qualification | P04 | Common repeating staff qualification rows. |
| EMF-013 | Manage Qualifications | P04 | Authorized review/edit/archive with history protection. |
| EMF-014 | Add Prior Experience | P04 | Common experience row, dates and institution. |
| EMF-015 | Manage Prior Experience | P04 | Validate and correct with audit. |
| EMF-016 | Assign Employee Duty | P05 | Record duty title, description, effective start/end under M09-approved context. |
| EMF-017 | Validate Duty Assignment | P05 | Check dates, staff eligibility, dependency scope. |
| EMF-018 | View Current and Historical Duties | P05 | As-of duties, date filter and history. |
| EMF-019 | Change/End Duty | P05 | Authorized change/end, no destructive history or duplicate HR duty master. |
| EMF-020 | Upload Employee Documents | P06 | Attach validated private staff media. |
| EMF-021 | Manage Employee Documents | P06 | View/download/replace/archive authorized file. |
| EMF-022 | View Service History | P07 | Read M09 effective appointments, changes and separation. |
| EMF-023 | Manage Status Context | P07 | M09 approved state; M05 eligibility review. |
| EMF-024 | Print & Export Employee Records | P08,P03 | Authorized directory, department/designation, duty/profile/service reports. |
| EMF-025 | Integrate Staff Account | P03 | M05 one verified staff link and actual account state. |
| EMF-026 | Provide Employee Data & Events | P03,svc | M03/M04/M09/M01/M02 safe authoritative projection. |

## Dependency findings
| ID | Issue | Carry-forward |
| --- | --- | --- |
| EM-DF-001 | Cross-type identity | Same staff master/sequence as M07; dual-type/transition policy pending |
| EM-DF-002 | Department consistency | Resolve employee department vs designation department with M09 |
| EM-DF-003 | Effective employment type | Baseline lacks type history in appointments; M09 proposal |
| EM-DF-004 | Duty period/history | Inclusive dates per master end>=start; correction/overlap policy pending |
| EM-DF-005 | Qualification/experience | Shared M07 tables; optional rows, audit retention |
| EM-DF-006 | Employee status and access | M09 effective state plus M05 grant-specific eligibility |
| EM-DF-007 | Private documents | Same staff media lifecycle, proposed extensions once |
| EM-DF-008 | Public whitelist | M02 publication, no raw profile |

## Scope boundary
No attendance, RFID, fees/accounts, payroll/payment, guardian portal, online exams or unapproved new module. Salary information M09 only, restricted. No implementation.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 function scope, ownership and verification
| Function | Name | Page/service | Specific effect | Boundary |
| --- | --- | --- | --- | --- |
| EMF-001 | View & Search Employees | P01 | Authorized distinct employee list, filters and pagination. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-002 | View Employee Profile | P03 | Resolve employee extension and shared staff master. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-003 | Register Employee | P02 | Create common staff + employee extension with M09 initial appointment; verified reuse only. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-004 | Edit Employee Profile | P02 | Edit personal data under current authorization, not independent employment changes. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-005 | Resolve Unique Employee ID | P02 | Immutable shared staff code, no duplicate sequence. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-006 | Review Duplicate Staff Identity | P02 | Same protected cross-type review as M07; no auto merge. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-007 | Manage Employee Photo | P02,P03 | Private photo attach/replace, public publication separate. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-008 | Calculate Service Duration | P03,P07 | M09 effective service context, as-of date. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-009 | View Designation & Department | P03,P07 | M09 designation and employee department reference. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-010 | Coordinate Designation/Department Change | P07 | Approved M09 workflow; do not directly alter HR history. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-011 | View Employment Information | P03,P07 | Effective employment type, joining date, appointment history. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-012 | Add Qualification | P04 | Common repeating staff qualification rows. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-013 | Manage Qualifications | P04 | Authorized review/edit/archive with history protection. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-014 | Add Prior Experience | P04 | Common experience row, dates and institution. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-015 | Manage Prior Experience | P04 | Validate and correct with audit. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-016 | Assign Employee Duty | P05 | Record duty title, description, effective start/end under M09-approved context. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-017 | Validate Duty Assignment | P05 | Check dates, staff eligibility, dependency scope. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-018 | View Current and Historical Duties | P05 | As-of duties, date filter and history. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-019 | Change/End Duty | P05 | Authorized change/end, no destructive history or duplicate HR duty master. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-020 | Upload Employee Documents | P06 | Attach validated private staff media. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-021 | Manage Employee Documents | P06 | View/download/replace/archive authorized file. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-022 | View Service History | P07 | Read M09 effective appointments, changes and separation. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-023 | Manage Status Context | P07 | M09 approved state; M05 eligibility review. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-024 | Print & Export Employee Records | P08,P03 | Authorized directory, department/designation, duty/profile/service reports. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-025 | Integrate Staff Account | P03 | M05 one verified staff link and actual account state. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |
| EMF-026 | Provide Employee Data & Events | P03,svc | M03/M04/M09/M01/M02 safe authoritative projection. | Read-only or protected operation as specified; see M08-06 transition and M05 current authority |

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
