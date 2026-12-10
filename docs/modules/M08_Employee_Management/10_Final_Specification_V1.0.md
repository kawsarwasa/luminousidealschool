# M08-10 — Final Specification V1.0

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Normative draft register
All nine draft files are linked; final acceptance applies only after owner review and resolution of blockers. No new accepted requirement or repository mutation.

| Step | Draft file |
| --- | --- |
| M08-01 | [01_Function_List.md](01_Function_List.md) |
| M08-02 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| M08-03 | [03_Page_Structure.md](03_Page_Structure.md) |
| M08-04 | [04_Input_Specification.md](04_Input_Specification.md) |
| M08-05 | [05_Output_Specification.md](05_Output_Specification.md) |
| M08-06 | [06_Business_Rules.md](06_Business_Rules.md) |
| M08-07 | [07_Module_Integration.md](07_Module_Integration.md) |
| M08-08 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| M08-09 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Scope and dependency
Registration/profile/designation/department/employment; qualifications/experience; duty assignment; documents; service history; status; search/export. Common staff record, unique employee ID, status affects access, no attendance/payroll, duty end >= start.

M05, M09; shared M07 staff service

## Coverage
| Register | Count |
| --- | --- |
| functions | 26 |
| pages | 8 |
| sections | 38 |
| dialogs | 8 |
| baseline_inputs | 28 |
| additional_inputs | 10 |
| filters | 10 |
| automatic | 8 |
| input_total | 56 |
| outputs_excluding_reports | 15 |
| reports | 5 |
| output_total | 20 |
| business_rules_including_common | 24 |
| integration_contracts | 7 |
| other_module_mappings | 26 |
| baseline_db_register | 6 |
| db_candidates | 3 |
| findings | 8 |
| planned_test_scenarios | 106 |

## Function register
| ID | Function | Page/service |
| --- | --- | --- |
| EMF-001 | View & Search Employees | P01 |
| EMF-002 | View Employee Profile | P03 |
| EMF-003 | Register Employee | P02 |
| EMF-004 | Edit Employee Profile | P02 |
| EMF-005 | Resolve Unique Employee ID | P02 |
| EMF-006 | Review Duplicate Staff Identity | P02 |
| EMF-007 | Manage Employee Photo | P02,P03 |
| EMF-008 | Calculate Service Duration | P03,P07 |
| EMF-009 | View Designation & Department | P03,P07 |
| EMF-010 | Coordinate Designation/Department Change | P07 |
| EMF-011 | View Employment Information | P03,P07 |
| EMF-012 | Add Qualification | P04 |
| EMF-013 | Manage Qualifications | P04 |
| EMF-014 | Add Prior Experience | P04 |
| EMF-015 | Manage Prior Experience | P04 |
| EMF-016 | Assign Employee Duty | P05 |
| EMF-017 | Validate Duty Assignment | P05 |
| EMF-018 | View Current and Historical Duties | P05 |
| EMF-019 | Change/End Duty | P05 |
| EMF-020 | Upload Employee Documents | P06 |
| EMF-021 | Manage Employee Documents | P06 |
| EMF-022 | View Service History | P07 |
| EMF-023 | Manage Status Context | P07 |
| EMF-024 | Print & Export Employee Records | P08,P03 |
| EMF-025 | Integrate Staff Account | P03 |
| EMF-026 | Provide Employee Data & Events | P03,svc |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | EMF-001 | — | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-010 | EM-A-001, EM-A-008 | EM-OUT-001, EM-OUT-009, EM-OUT-010, EM-OUT-011, EM-OUT-012 | — | — |
| P02 | EMF-003, EMF-004, EMF-005, EMF-006, EMF-007 | EM-IN-001, EM-IN-002, EM-IN-003, EM-IN-004, EM-IN-005, EM-IN-006, EM-IN-007, EM-IN-008, EM-IN-009, EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-013, EM-IN-027, EM-IN-028, EM-X-001, EM-X-002, EM-X-003, EM-X-010 | — | EM-A-001, EM-A-002, EM-A-007, EM-A-008 | EM-OUT-002 | — | EM-MD-001, EM-MD-002, EM-MD-003, EM-MD-004, EM-MD-007 |
| P03 | EMF-002, EMF-007, EMF-008, EMF-009, EMF-011, EMF-024, EMF-025, EMF-026 | EM-IN-003 | EM-FLT-006, EM-FLT-007 | EM-A-001, EM-A-002, EM-A-003, EM-A-004, EM-A-006, EM-A-008 | EM-OUT-003, EM-OUT-013, EM-OUT-014, EM-OUT-015 | EM-RPT-004 | EM-MD-002, EM-MD-008 |
| P04 | EMF-012, EMF-013, EMF-014, EMF-015 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-004, EM-X-005 | EM-FLT-007, EM-FLT-010 | EM-A-001, EM-A-007, EM-A-008 | EM-OUT-004 | — | EM-MD-003, EM-MD-004 |
| P05 | EMF-016, EMF-017, EMF-018, EMF-019 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006, EM-X-010 | EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-010 | EM-A-001, EM-A-005, EM-A-007, EM-A-008 | EM-OUT-005, EM-OUT-015 | EM-RPT-003 | EM-MD-005, EM-MD-006 |
| P06 | EMF-020, EMF-021 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008, EM-X-010 | EM-FLT-007, EM-FLT-010 | EM-A-001, EM-A-007, EM-A-008 | EM-OUT-006 | — | EM-MD-007 |
| P07 | EMF-008, EMF-009, EMF-010, EMF-011, EMF-022, EMF-023 | EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-028, EM-X-003 | EM-FLT-006, EM-FLT-007, EM-FLT-010 | EM-A-001, EM-A-003, EM-A-004, EM-A-007, EM-A-008 | EM-OUT-007, EM-OUT-013 | EM-RPT-005 | — |
| P08 | EMF-024 | EM-X-009, EM-X-010 | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-009, EM-FLT-010 | EM-A-001, EM-A-008 | EM-OUT-008 | EM-RPT-001, EM-RPT-002, EM-RPT-003, EM-RPT-004, EM-RPT-005 | EM-MD-008 |

## Rules / transaction summary
### Registration and duty
1. Resolve compatible department/designation/type from M09, authorized school/actor, identity and expected revision. Reuse same shared sequence and identity review as M07.
2. Commit staff, employee extension, applicable initial appointment, repeating rows, private file references, audit/outbox together; failed appointment rolls back new staff.
3. Duty: verify target employee, authorized operation and start/end; lock target and current duty revision; record effective change, preserve history, commit audit/outbox. HR screen calls this same duty service.
4. Account provisioning and eligibility handled by M05; M09 effective employment state, not duty presence, drives employment eligibility.

### Calculation examples
A duty from 10 Jan to 10 Jan is valid under master end>=start. A duty with no end is open; historical view on an earlier date must not use a later duty as current. A list joined to three qualifications and two duties still has one distinct employee, not six. Approved leave is an overlapping subset of active employment, not an additional exclusive employee status.
## Decision and finding register
| ID | Topic | Carry-forward |
| --- | --- | --- |
| EM-DF-001 | Cross-type identity | Same staff master/sequence as M07; dual-type/transition policy pending |
| EM-DF-002 | Department consistency | Resolve employee department vs designation department with M09 |
| EM-DF-003 | Effective employment type | Baseline lacks type history in appointments; M09 proposal |
| EM-DF-004 | Duty period/history | Inclusive dates per master end>=start; correction/overlap policy pending |
| EM-DF-005 | Qualification/experience | Shared M07 tables; optional rows, audit retention |
| EM-DF-006 | Employee status and access | M09 effective state plus M05 grant-specific eligibility |
| EM-DF-007 | Private documents | Same staff media lifecycle, proposed extensions once |
| EM-DF-008 | Public whitelist | M02 publication, no raw profile |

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

## R2 page-level traceability
| Page | Name | Function IDs | Control IDs | Output/report IDs | Dialog IDs |
| --- | --- | --- | --- | --- | --- |
| P01 | Employee List | EMF-001 | EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-010 | EM-OUT-001, EM-OUT-009, EM-OUT-010, EM-OUT-011, EM-OUT-012 |  |
| P02 | Employee Editor | EMF-003, EMF-004, EMF-005, EMF-006, EMF-007 | EM-IN-001, EM-IN-002, EM-IN-003, EM-IN-004, EM-IN-005, EM-IN-006, EM-IN-007, EM-IN-008, EM-IN-009, EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-013, EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-IN-027, EM-IN-028, EM-X-001, EM-X-002, EM-X-003, EM-X-010, EM-NX-001, EM-NX-002, EM-A-002, EM-A-007 | EM-OUT-002 | EM-MD-001, EM-MD-002, EM-MD-003, EM-MD-004, EM-MD-007 |
| P03 | Employee Profile | EMF-002, EMF-007, EMF-008, EMF-009, EMF-011, EMF-024, EMF-025, EMF-026 | EM-IN-003, EM-FLT-006, EM-FLT-007, EM-A-002, EM-A-003, EM-A-004, EM-A-006 | EM-OUT-003, EM-OUT-013, EM-OUT-014, EM-OUT-015, EM-RPT-004 | EM-MD-002, EM-MD-008 |
| P04 | Qualification & Experience | EMF-012, EMF-013, EMF-014, EMF-015 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-004, EM-X-005, EM-FLT-007, EM-FLT-010, EM-A-007 | EM-OUT-004 | EM-MD-003, EM-MD-004 |
| P05 | Employee Duties | EMF-016, EMF-017, EMF-018, EMF-019 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006, EM-X-010, EM-NX-003, EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-010, EM-A-005, EM-A-007 | EM-OUT-005, EM-OUT-015, EM-RPT-003 | EM-MD-005, EM-MD-006 |
| P06 | Employee Documents | EMF-020, EMF-021 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008, EM-X-010, EM-FLT-007, EM-FLT-010, EM-A-007 | EM-OUT-006 | EM-MD-007 |
| P07 | Employment & Service History | EMF-008, EMF-009, EMF-010, EMF-011, EMF-022, EMF-023 | EM-IN-010, EM-IN-011, EM-IN-012, EM-IN-028, EM-X-003, EM-FLT-006, EM-FLT-007, EM-FLT-010, EM-A-003, EM-A-004, EM-A-007 | EM-OUT-007, EM-OUT-013, EM-RPT-005 |  |
| P08 | Employee Reports | EMF-024 | EM-X-009, EM-X-010, EM-FLT-001, EM-FLT-002, EM-FLT-003, EM-FLT-004, EM-FLT-005, EM-FLT-006, EM-FLT-007, EM-FLT-008, EM-FLT-009, EM-FLT-010 | EM-OUT-008, EM-RPT-001, EM-RPT-002, EM-RPT-003, EM-RPT-004, EM-RPT-005 | EM-MD-008 |

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| EM-SC-001 | staff and shared staff tables | REUSE M07 staff core | Exact proposed schema in M07-08; no repeated physical objects | Same identity/qualification/experience/document, sequences/review/receipt; M09 effective appointment | B-01–03 |
| EM-SC-002 | employees | RETAIN M08 | Existing staff_id/department_id; department current projection | U(staff_id), type employee; same school; department compatible with effective appointment | B-06 |
| EM-SC-003 | employee_duties | EXTEND M08 | revision BIGINT R default 1; supersedes_duty_id UUID NULL self-FK; voided_at TIMESTAMPTZ NULL | End>=start inclusive; no cross-employee successor; exact duplicate current duty blocked; distinct overlapping duties allowed | B-06 |

## R2 register reconciliation
| Register | R1 | R2 |
| --- | --- | --- |
| Functions | 26 | 26 |
| Pages | 8 | 8 |
| Sections | 38 | 38 |
| Dialogs | 8 | 8 |
| Input/control IDs | 56 | 59 |
| Output/report IDs | 20 | 20 |
| Business rule IDs | 24 | 34 |
| Planned module scenarios | 106 | 116 |

First nine R2 documents are the detailed proposed normative set after acceptance, not current approved specifications. R2 schema groups contain candidate constraints, not executable DDL. Further permission, calendar/default, media and concurrency verification gates remain. No runtime or visual tests; no GitHub push.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
