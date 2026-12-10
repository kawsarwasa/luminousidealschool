# M08-07 — Module Integration

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Cross-module matrix (26 other modules)
| Module | Name | Relationship | Contract reference |
| --- | --- | --- | --- |
| M01 | Public Website | Applicable contract | EM-INT-001 |
| M02 | CMS | Applicable contract | EM-INT-001 |
| M03 | Admin Dashboard | Applicable contract | EM-INT-002 |
| M04 | School Configuration | Applicable contract | EM-INT-003 |
| M05 | User & Permission | Applicable contract | EM-INT-004 |
| M06 | Student Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M07 | Teacher Management | Applicable contract | EM-INT-005 |
| M09 | HR Management | Applicable contract | EM-INT-006 |
| M10 | Manual Admission | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M11 | Online Admission | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M12 | Class & Subject | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M13 | Curriculum & Syllabus | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M14 | Manual Class Routine | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M15 | Automatic Class Routine | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M16 | Printable ID Card | Applicable contract | EM-INT-007 |
| M17 | Question Bank | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M18 | Manual Question Paper | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M19 | Automatic Question Generator | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M20 | Examination Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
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
| EM-INT-001 | M01/M02 | Employee directory | Approved public projection from shared staff_public_profiles | No publication on registration |
| EM-INT-002 | M03 | DASH-INT-007 KPI008/010; HR KPI012 | Employee/staff ID, department, designation, effective status | Distinct employees; leave separately |
| EM-INT-003 | M04 | SC-INT-014, SC-EVT-016 | Staff/designation effective eligibility | Signatory review, no raw private data |
| EM-INT-004 | M05 | UP-INT-003/004/009/010/011/015; UP-EVT-015 | Verified staff link, applicable employment eligibility | Current permission revision, canonical StaffEligibilityChanged |
| EM-INT-005 | M07 | Common staff | Shared identity, qualification, experience, document service | Same sequence and duplicate review |
| EM-INT-006 | M09 | HR workflow | Department/designation/type, appointment, duty coordination, status/separation, leave and history | Single employee_duties master; no duplicate HR write |
| EM-INT-007 | M16 | Printable staff ID | Authorized staff identity and photo | No RFID |

## Events
StaffEligibilityChanged (existing UP-EVT-015/SC-EVT-016); proposed StaffProfileChanged, EmployeeDutyChanged, StaffDocumentChanged. Shared StaffProfileChanged family must be registered once across teacher/employee.

Reuse event_outbox/event_deliveries, critical_events and M05 school_security_policies. M05 UP-DB-018 account_provisioning_requests is student-only; M07–M09 use M05 user_profiles.staff_id and authorized staff account workflow. Existing 14-field envelope: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. No raw NID, leave reason, salary amount, guardian phone, credential or private URL. Canonical event ID registry pending STEP 00.07.

Request contract uses current trusted institution/actor/action/target/academic context, expected revision, approved operation and correlation/idempotency reference, not client claims. Response uses contract ID, status, authorization decision, safe data, applied scope, current revision, reference date, safe dependency/error code and message. Reuse M05 statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. Empty authorized set SUCCESS; missing required source not success.

## Planned integration tests
| Test ID | Contract | Expected |
| --- | --- | --- |
| EM-INT-T-001 | EM-INT-001 | No publication on registration |
| EM-INT-T-002 | EM-INT-002 | Distinct employees; leave separately |
| EM-INT-T-003 | EM-INT-003 | Signatory review, no raw private data |
| EM-INT-T-004 | EM-INT-004 | Current permission revision, canonical StaffEligibilityChanged |
| EM-INT-T-005 | EM-INT-005 | Same sequence and duplicate review |
| EM-INT-T-006 | EM-INT-006 | Single employee_duties master; no duplicate HR write |
| EM-INT-T-007 | EM-INT-007 | No RFID |


### Registration and duty
1. Resolve compatible department/designation/type from M09, authorized school/actor, identity and expected revision. Reuse same shared sequence and identity review as M07.
2. Commit staff, employee extension, applicable initial appointment, repeating rows, private file references, audit/outbox together; failed appointment rolls back new staff.
3. Duty: verify target employee, authorized operation and start/end; lock target and current duty revision; record effective change, preserve history, commit audit/outbox. HR screen calls this same duty service.
4. Account provisioning and eligibility handled by M05; M09 effective employment state, not duty presence, drives employment eligibility.

### Calculation examples
A duty from 10 Jan to 10 Jan is valid under master end>=start. A duty with no end is open; historical view on an earlier date must not use a later duty as current. A list joined to three qualifications and two duties still has one distinct employee, not six. Approved leave is an overlapping subset of active employment, not an additional exclusive employee status.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 explicit canonical event mapping
| ID | Canonical/candidate event | Owner | Prior reference | Trigger after commit | Consumer effect |
| --- | --- | --- | --- | --- | --- |
| EM-EV-001 | StaffEligibilityChanged | M09/source owner | UP-EVT-015; SC-EVT-016 | Effective staff state change | M05/M04/M08 |
| EM-EV-002 | EmployeeProfileChanged | M08 | Candidate aligns DASH-EVT-007 | Profile/department context | M03/M02 review |
| EM-EV-003 | EmployeeDutyChanged | M08 | Candidate | Duty committed change | M09 duty context |

## R2 output-to-integration ownership
| Output | Title | Authoritative source | Owner/consumer context | Guard |
| --- | --- | --- | --- | --- |
| EM-OUT-001 | Employee list | staff,employees,M09 | M07/M08 shared staff, M08, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-002 | Editor outcome | staff,employees | M07/M08 shared staff, M08 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-003 | Employee profile | staff,employees,M09,M05 | M07/M08 shared staff, M08, M09, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-004 | Qualification/experience list | staff_qualifications,staff_experiences | M07/M08 shared staff | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-005 | Duty list | employee_duties | M08 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-006 | Documents | staff_documents,media_files | M07/M08 shared staff, Shared media | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-007 | Service history | staff_appointments,staff_service_events | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-008 | Report preview | Applicable dataset,M04 | M04 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-009 | Total employees | employees,staff | M07/M08 shared staff, M08 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-010 | Active employees | staff,M09 | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-011 | Non-active employees | staff,M09 | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-012 | Employees on leave | M09 approved leave | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-013 | Service duration | M09 | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-014 | Account result | M05 | M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-OUT-015 | Current duty count | employee_duties | M08 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-RPT-001 | Employee Directory | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-RPT-002 | Department/Designation List | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-RPT-003 | Duty List | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-RPT-004 | Individual Employee Profile | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| EM-RPT-005 | Employment History | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |

## R2 cross-module transaction/decision contracts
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

Use existing M05/M06 request/response/status/envelope contracts, not a parallel schema. Authorization revision only M05; M04 config version distinct. Event refresh never grants authority; consumers idempotent and current source checked. Outbox and audit same source transaction. No new API or microservice requirement.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
