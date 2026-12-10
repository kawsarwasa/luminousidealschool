# M07-10 — Final Specification V1.0

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Normative draft register
All nine draft files are linked; final acceptance applies only after owner review and resolution of blockers. No new accepted requirement or repository mutation.

| Step | Draft file |
| --- | --- |
| M07-01 | [01_Function_List.md](01_Function_List.md) |
| M07-02 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| M07-03 | [03_Page_Structure.md](03_Page_Structure.md) |
| M07-04 | [04_Input_Specification.md](04_Input_Specification.md) |
| M07-05 | [05_Output_Specification.md](05_Output_Specification.md) |
| M07-06 | [06_Business_Rules.md](06_Business_Rules.md) |
| M07-07 | [07_Module_Integration.md](07_Module_Integration.md) |
| M07-08 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| M07-09 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Scope and dependency
Registration/profile; qualifications/experience; employment; conditional MPO/NTRCA; expertise; class-subject assignment; class teacher; availability; workload; substitute suggestion; routine; exam duty; question contribution; documents/service history; search/export. Master: common staff; expertise ≠ actual assignment; academic combination; availability overlap; public whitelist; separation review.

M04, M05, M09, M12

## Coverage
| Register | Count |
| --- | --- |
| functions | 40 |
| pages | 11 |
| sections | 56 |
| dialogs | 12 |
| baseline_inputs | 36 |
| additional_inputs | 13 |
| filters | 13 |
| automatic | 9 |
| input_total | 71 |
| outputs_excluding_reports | 21 |
| reports | 4 |
| output_total | 25 |
| business_rules_including_common | 31 |
| integration_contracts | 13 |
| other_module_mappings | 26 |
| baseline_db_register | 9 |
| db_candidates | 5 |
| findings | 12 |
| planned_test_scenarios | 145 |

## Function register
| ID | Function | Page/service |
| --- | --- | --- |
| TCF-001 | View & Search Teachers | P01 |
| TCF-002 | View Teacher Profile | P03 |
| TCF-003 | Register Teacher | P02 |
| TCF-004 | Edit Teacher Profile | P02 |
| TCF-005 | Generate Unique Teacher ID | P02 |
| TCF-006 | Review Duplicate Staff Identity | P02 |
| TCF-007 | Manage Teacher Photo | P02,P03 |
| TCF-008 | Calculate Service Duration | P03,P10 |
| TCF-009 | Add Educational Qualification | P04 |
| TCF-010 | Manage Educational Qualifications | P04 |
| TCF-011 | Add Previous Experience | P04 |
| TCF-012 | Manage Experience Records | P04 |
| TCF-013 | View Employment Information | P03,P10 |
| TCF-014 | Coordinate Employment Changes | P10 |
| TCF-015 | Manage MPO & NTRCA Information | P02,P03 |
| TCF-016 | Assign Subject Expertise | P05 |
| TCF-017 | Update Subject Expertise | P05 |
| TCF-018 | View Teacher Expertise | P05,P01 |
| TCF-019 | Assign Teacher to Class & Subject | P06 |
| TCF-020 | Validate Teaching Assignment | P06 |
| TCF-021 | View Assigned Classes & Subjects | P03,P06 |
| TCF-022 | Change or End Teaching Assignment | P06 |
| TCF-023 | Assign Class Teacher | P06 |
| TCF-024 | Manage Class Teacher Assignment | P06 |
| TCF-025 | Configure Teacher Availability | P07 |
| TCF-026 | Manage Availability Schedule | P07 |
| TCF-027 | Validate Availability Conflicts | P07 |
| TCF-028 | Configure Teacher Workload Limits | P07 |
| TCF-029 | View Teacher Workload | P07,P08 |
| TCF-030 | Suggest Substitute Teachers | P07,P08 |
| TCF-031 | View Personal Class Routine | P08 |
| TCF-032 | View Examination Duties | P08 |
| TCF-033 | View Question Contributions | P08 |
| TCF-034 | Upload Teacher Documents | P09 |
| TCF-035 | Manage Teacher Documents | P09 |
| TCF-036 | View Teacher Service History | P10 |
| TCF-037 | Manage Teacher Status Context | P10 |
| TCF-038 | Print & Export Teacher Information | P11,P03 |
| TCF-039 | Integrate Teacher User Account | P03 |
| TCF-040 | Provide Teacher Data & Change Events | P03,svc |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | TCF-001, TCF-018 | — | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-013 | TC-A-001, TC-A-009 | TC-OUT-001, TC-OUT-012, TC-OUT-013, TC-OUT-014, TC-OUT-015 | — | — |
| P02 | TCF-003, TCF-004, TCF-005, TCF-006, TCF-007, TCF-015 | TC-IN-001, TC-IN-002, TC-IN-003, TC-IN-004, TC-IN-005, TC-IN-006, TC-IN-007, TC-IN-008, TC-IN-009, TC-IN-010, TC-IN-011, TC-IN-012, TC-IN-013, TC-IN-014, TC-IN-015, TC-IN-016, TC-IN-024, TC-IN-035, TC-IN-036, TC-X-001, TC-X-002, TC-X-003, TC-X-013 | — | TC-A-001, TC-A-002, TC-A-008, TC-A-009 | TC-OUT-002 | — | TC-MD-001, TC-MD-002, TC-MD-003, TC-MD-004, TC-MD-011 |
| P03 | TCF-002, TCF-007, TCF-008, TCF-013, TCF-015, TCF-021, TCF-038, TCF-039, TCF-040 | TC-IN-005 | TC-FLT-010, TC-FLT-011 | TC-A-001, TC-A-002, TC-A-003, TC-A-005, TC-A-009 | TC-OUT-003, TC-OUT-016, TC-OUT-017, TC-OUT-021 | — | TC-MD-002, TC-MD-012 |
| P04 | TCF-009, TCF-010, TCF-011, TCF-012 | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-006, TC-X-007 | TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-008, TC-A-009 | TC-OUT-004 | — | TC-MD-003, TC-MD-004 |
| P05 | TCF-016, TCF-017, TCF-018 | TC-IN-024 | TC-FLT-008, TC-FLT-011 | TC-A-001, TC-A-008, TC-A-009 | TC-OUT-005 | — | TC-MD-005 |
| P06 | TCF-019, TCF-020, TCF-021, TCF-022, TCF-023, TCF-024 | TC-IN-025, TC-IN-026, TC-IN-027, TC-IN-028, TC-X-003, TC-X-004, TC-X-005, TC-X-013 | TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-004, TC-A-008, TC-A-009 | TC-OUT-006, TC-OUT-016 | — | TC-MD-006, TC-MD-007 |
| P07 | TCF-025, TCF-026, TCF-027, TCF-028, TCF-029, TCF-030 | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-IN-033, TC-IN-034, TC-X-003, TC-X-008, TC-X-011, TC-X-013 | TC-FLT-005, TC-FLT-010, TC-FLT-011 | TC-A-001, TC-A-006, TC-A-007, TC-A-008, TC-A-009 | TC-OUT-007, TC-OUT-018, TC-OUT-019 | — | TC-MD-008, TC-MD-009, TC-MD-010 |
| P08 | TCF-029, TCF-030, TCF-031, TCF-032, TCF-033 | TC-X-011 | TC-FLT-005, TC-FLT-011 | TC-A-001, TC-A-004, TC-A-006, TC-A-007, TC-A-009 | TC-OUT-008, TC-OUT-018, TC-OUT-019, TC-OUT-020 | — | TC-MD-010 |
| P09 | TCF-034, TCF-035 | TC-IN-035, TC-X-003, TC-X-009, TC-X-010, TC-X-013 | TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-008, TC-A-009 | TC-OUT-009 | — | TC-MD-011 |
| P10 | TCF-008, TCF-013, TCF-014, TCF-036, TCF-037 | TC-IN-009, TC-IN-010, TC-IN-036, TC-X-003 | TC-FLT-010, TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-003, TC-A-008, TC-A-009 | TC-OUT-010, TC-OUT-017 | TC-RPT-003 | — |
| P11 | TCF-038 | TC-X-012, TC-X-013 | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-012, TC-FLT-013 | TC-A-001, TC-A-009 | TC-OUT-011 | TC-RPT-001, TC-RPT-002, TC-RPT-003, TC-RPT-004 | TC-MD-012 |

## Rules / transaction summary
### Registration and assignment
1. Validate trusted school/actor, M05 permission, compatible M09 designation and employment type, initial appointment authority, staff identity review and expected revision.
2. Acquire agreed shared staff identity/sequence lock and M05 guard in deterministic project-wide order. Create/reuse staff only if review permits; create teacher extension, initial HR appointment, qualifications/experience/expertise as applicable, validated file references. All required writes and audit/outbox atomic. Do not create user automatically.
3. For teaching assignment, lock affected teacher and academic context, re-read eligibility, year/class/medium/group/class-subject and existing intervals; apply only authorized effective change. Update applicable M05 authorization revision in same transaction. Dispatch canonical TeacherAssignmentChanged after commit.
4. M14/M15 consume fresh authorized constraint context and review affected future routine. Published historical routine/exam never automatically rewritten.

### Calculation examples
Five configured daily limits of 5, published slot counts 5+4+5+3+4=21, weekly limit 25 gives 4 remaining weekly; with 4 today, min(5−4,25−21)=1 additional slot within both numeric limits. This is not eligibility until availability, approved leave, actual assignment and collision checks pass. If a limit is missing, display unresolved policy rather than unlimited.
Subject expertise Mathematics + Physics does not confer VI-A Physics when actual assignments are VI-A Mathematics and IX-B Physics. Class teacher access is independently scoped.
## Decision and finding register
| ID | Topic | Carry-forward |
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
| B-04 | Teaching assignment ownership | M07 owns canonical write service and eligibility; M12 owns academic combinations and may call same service. Distinct pair teacher/class-section/class-subject with nonoverlap [from,to). Multiple teachers for same class-subject allowed where authorized; duplicate same teacher pair blocked; one effective class teacher per section. Expertise separate; class teacher does not imply subject mark entry. Actual pair + current complete grant + M20 editable context required. | M14/M15 allocation of periods among co-teachers remains later solver policy. |
| B-05 | Availability and workload | M04 SC-DC-010 zero-based Monday=0…Sunday=6 (not ISO; convert ISO 1–7 at boundary); year-scoped, explicit available/unavailable intervals, [start,end), no overlap, within configured teaching calendar. No row means UNKNOWN, not unavailable or unlimited; use institution-approved explicit schedule/limit only when recorded. Missing daily or weekly limit without approved default => cannot assert eligibility; explicit positive limits, daily<=weekly. Count distinct actual published teaching slots, include approved substitutions, leave separately. Candidate suggestion requires effective eligibility, expertise, actual assignment or authorized temporary assignment path, availability, no leave/conflict, both limits; M14 approves. | Institution default values and solver co-teaching/period constraints approved in M14/M15; no guessed default. |
| B-09 | Future effective employment change | Approval and application separate. Future approved promotion/separation stored as effective schedule; no early loss of access or early designation. As-of reads and protected writes resolve current institution-local date, current appointment/event, authorization revision. At boundary current authority must deny affected grants even if scheduler/event delayed; synchronously refresh security state under shared guard when applicable, no relying on cache. Do not delete account; other valid grants evaluated. | Scheduler/locking/performance tested Phase 01; independent review and self-approval policy M05 unchanged. |
| B-15 | Public staff field whitelist | M02 staff_public_profiles publication only. For teacher, published name/designation/subject/approved photo per M01 P04; medium only approved filter/context; employee name/designation/approved photo per P05. Qualification summary only if already authorized CMS whitelist, otherwise omit. No NID, private contact, address, leave, salary, documents, auth IDs. Staff registration/edit does not auto-publish; publication review and current eligibility rules. | Exact optional public fields stay existing M01/M02 approved scope; no expanded whitelist. |
| B-16 | Security, event, retention, concurrency | Use M05 trusted school/action/object/scope and applicable MFA/independent review, authorization revision guarded for access-changing writes. Shared critical_events/outbox/deliveries; 14-field existing envelope, no sensitive raw data; after commit dispatch at least once, idempotent consumer, re-read current source. Design lock order security guard→canonical workflow/operation→staff/student identity→academic section/quota/entitlement (sorted IDs)→child records; all modules must use same order, verify exact lock graph later. Proposed 24h staging/report expiry, protected durable history retention per institutional policy; no destructive deletion. Staff account link via user_profiles.staff_id, NOT student-only account_provisioning_requests. | STEP 00.06 dictionary, 00.07 permission registry, Phase 01 lock/MFA/storage/retention testing; no runtime claims. |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| TC-WFLOW-001 | Staff registration | new → committed | M05 registration and initial HR appointment authority; compatible type, evidence-reviewed identity, required expertise | staff/teachers/shared records + appointment + receipt/audit/outbox | Any write failure rolls back; no account auto-create |
| TC-WFLOW-002 | Existing staff reuse | review pending → reuse/correct/cancel | Same school, verified same-type identity, current fingerprint; no new overlapping appointment | Use existing UUID/code; attach missing valid extension or return prior outcome | Opposite type or stale fingerprint blocks |
| TC-WFLOW-003 | Teaching assignment | proposed → effective → ended | Actual valid pair, approved effective appointment, no duplicate overlapping interval, M05 scope | Create/close interval; coordinate auth revision; publish canonical event after commit | No past routine/exam rewrite |
| TC-WFLOW-004 | Class teacher replacement | effective A → ended A + effective B | One effective class teacher per section; B eligible; review impact, same boundary date | Close A and create B atomically; retain history | Concurrent competing replacement blocked |
| TC-WFLOW-005 | Availability update | proposed → validated → effective | Academic year, date and time ranges, no overlap; impact review | Close old effective interval; create successor; event to routine | Missing policy unknown, no solver write |
| TC-WFLOW-006 | Substitute screening | target selected → candidates / unavailable | M14 effective slot, required subject, M09 approved leave, exact pair or authorized temporary assignment path, availability, workload | Read-only candidate reasons; M14 handoff | Busy/unavailable/unknown candidate not called eligible |
| TC-WFLOW-007 | Account link | unlinked → authorized M05 link | Verified staff identity, current authority, unique staff link | M05 owns link; no student-only provisioning record | Failure retains staff, no false active account |
| TC-WFLOW-008 | Employment change | HR proposed → approved → applied effective | M09 owns approval/application; effective dates | M07 reads current HR source and impacts, M05 guard | No direct status bypass; historical records preserved |

## R2 page-level traceability
| Page | Name | Function IDs | Control IDs | Output/report IDs | Dialog IDs |
| --- | --- | --- | --- | --- | --- |
| P01 | Teacher List | TCF-001, TCF-018 | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-013 | TC-OUT-001, TC-OUT-012, TC-OUT-013, TC-OUT-014, TC-OUT-015 |  |
| P02 | Teacher Editor | TCF-003, TCF-004, TCF-005, TCF-006, TCF-007, TCF-015 | TC-IN-001, TC-IN-002, TC-IN-003, TC-IN-004, TC-IN-005, TC-IN-006, TC-IN-007, TC-IN-008, TC-IN-009, TC-IN-010, TC-IN-011, TC-IN-012, TC-IN-013, TC-IN-014, TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-IN-024, TC-IN-035, TC-IN-036, TC-X-001, TC-X-002, TC-X-003, TC-X-013, TC-NX-003, TC-NX-004, TC-A-002, TC-A-008 | TC-OUT-002 | TC-MD-001, TC-MD-002, TC-MD-003, TC-MD-004, TC-MD-011 |
| P03 | Teacher Profile | TCF-002, TCF-007, TCF-008, TCF-013, TCF-015, TCF-021, TCF-038, TCF-039, TCF-040 | TC-IN-005, TC-FLT-010, TC-FLT-011, TC-A-002, TC-A-003, TC-A-005 | TC-OUT-003, TC-OUT-016, TC-OUT-017, TC-OUT-021 | TC-MD-002, TC-MD-012 |
| P04 | Qualifications & Experience | TCF-009, TCF-010, TCF-011, TCF-012 | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-006, TC-X-007, TC-FLT-011, TC-FLT-013, TC-A-008 | TC-OUT-004 | TC-MD-003, TC-MD-004 |
| P05 | Subject Expertise | TCF-016, TCF-017, TCF-018 | TC-IN-024, TC-FLT-008, TC-FLT-011, TC-A-008 | TC-OUT-005 | TC-MD-005 |
| P06 | Academic Assignments | TCF-019, TCF-020, TCF-021, TCF-022, TCF-023, TCF-024 | TC-IN-025, TC-IN-026, TC-IN-027, TC-IN-028, TC-X-003, TC-X-004, TC-X-005, TC-X-013, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-013, TC-A-004, TC-A-008 | TC-OUT-006, TC-OUT-016 | TC-MD-006, TC-MD-007 |
| P07 | Availability & Workload | TCF-025, TCF-026, TCF-027, TCF-028, TCF-029, TCF-030 | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-IN-033, TC-IN-034, TC-X-003, TC-X-008, TC-X-011, TC-X-013, TC-NX-001, TC-NX-002, TC-FLT-005, TC-FLT-010, TC-FLT-011, TC-A-006, TC-A-007, TC-A-008 | TC-OUT-007, TC-OUT-018, TC-OUT-019 | TC-MD-008, TC-MD-009, TC-MD-010 |
| P08 | Routine & Contributions | TCF-029, TCF-030, TCF-031, TCF-032, TCF-033 | TC-X-011, TC-FLT-005, TC-FLT-011, TC-A-004, TC-A-006, TC-A-007 | TC-OUT-008, TC-OUT-018, TC-OUT-019, TC-OUT-020 | TC-MD-010 |
| P09 | Documents | TCF-034, TCF-035 | TC-IN-035, TC-X-003, TC-X-009, TC-X-010, TC-X-013, TC-FLT-011, TC-FLT-013, TC-A-008 | TC-OUT-009 | TC-MD-011 |
| P10 | Employment & Service History | TCF-008, TCF-013, TCF-014, TCF-036, TCF-037 | TC-IN-009, TC-IN-010, TC-IN-036, TC-X-003, TC-FLT-010, TC-FLT-011, TC-FLT-013, TC-A-003, TC-A-008 | TC-OUT-010, TC-OUT-017, TC-RPT-003 |  |
| P11 | Teacher Reports | TCF-038 | TC-X-012, TC-X-013, TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-012, TC-FLT-013 | TC-OUT-011, TC-RPT-001, TC-RPT-002, TC-RPT-003, TC-RPT-004 | TC-MD-012 |

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| TC-SC-001 | staff_code_sequences | NEW shared M07/M08; single owner staff core | last_allocated NUMERIC(36,0) NOT NULL DEFAULT 0 | U(school_id); >=0; prefix STF- leaves 36 digits; sequence overflow fails; legacy collision scan | B-01 |
| TC-SC-002 | staff_identity_reviews | NEW shared staff core | operation_reference UUID R; candidate_staff_id UUID NULL; resolved_staff_id UUID NULL; decision VARCHAR(30) R default pending; input_fingerprint VARCHAR(128) R; reason VARCHAR(1000) C; evidence_file_id UUID NULL; reviewed_by UUID NULL; reviewed_at TIMESTAMPTZ NULL | Tenant-safe refs; unique operation/reference/candidate as applicable; decision and actor/time coherent; protected fingerprint/evidence; no NID copied | B-02 |
| TC-SC-003 | staff_operation_receipts | NEW shared staff core | operation_reference UUID R; operation_type VARCHAR(40) R; request_fingerprint VARCHAR(128) R; staff_id UUID R; committed_at TIMESTAMPTZ R; safe_result_summary JSONB R | U(school_id,operation_type,operation_reference); committed success only; changed fingerprint conflict | B-03/B-16 |
| TC-SC-004 | staff | EXTEND shared | revision BIGINT R default 1 | Positive; staff_code immutable; same-school references; verified staff_type mutually exclusive with extension; normalized NID unique nonblank after legacy cleanup | B-01/B-02/B-03 |
| TC-SC-005 | staff_qualifications / staff_experiences | EXTEND shared | revision BIGINT R default 1; archived_at TIMESTAMPTZ NULL; supersedes_id UUID NULL self-FK per table | No cross-staff predecessor/cycle; prior referenced rows preserved; valid qualification/year and experience end>=start | B-03 |
| TC-SC-006 | staff_documents | EXTEND shared | supersedes_document_id UUID NULL; archived_at TIMESTAMPTZ NULL | Same staff replacement; no cycle; private refs | B-15/B-16 |
| TC-SC-007 | teacher_availability | EXTEND M07 | effective_from DATE R; effective_to DATE NULL; revision BIGINT R default 1 | Year bounds; date interval [from,to), time [start,end); exclude overlap in same teacher/year/weekday/effective dates, DB range or equivalent | B-05 |
| TC-SC-008 | teacher_workload_policies | NEW M07 | teacher_id UUID R; academic_year_id UUID R; max_daily_periods SMALLINT NULL; max_weekly_periods SMALLINT NULL; effective_from DATE R; effective_to DATE NULL | Positive when set; daily<=weekly when both; nonoverlap teacher/year; teachers limits current projection, history resolver authoritative | B-05 |
| TC-SC-009 | teacher_assignments / class_teacher_assignments | RETAIN M07/M12 shared | Existing effective_from/to; no new duplicate assignment master | Same-year/medium/class/group subject match; exclude overlapping same teacher/pair; at most one class teacher per section | B-04 |

## R2 register reconciliation
| Register | R1 | R2 |
| --- | --- | --- |
| Functions | 40 | 40 |
| Pages | 11 | 11 |
| Sections | 56 | 56 |
| Dialogs | 12 | 12 |
| Input/control IDs | 71 | 75 |
| Output/report IDs | 25 | 25 |
| Business rule IDs | 31 | 47 |
| Planned module scenarios | 145 | 161 |

First nine R2 documents are the detailed proposed normative set after acceptance, not current approved specifications. R2 schema groups contain candidate constraints, not executable DDL. Further permission, calendar/default, media and concurrency verification gates remain. No runtime or visual tests; no GitHub push.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
