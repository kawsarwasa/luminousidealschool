# M07-07 — Module Integration

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Cross-module matrix (26 other modules)
| Module | Name | Relationship | Contract reference |
| --- | --- | --- | --- |
| M01 | Public Website | Applicable contract | TC-INT-001 |
| M02 | CMS | Applicable contract | TC-INT-001 |
| M03 | Admin Dashboard | Applicable contract | TC-INT-002 |
| M04 | School Configuration | Applicable contract | TC-INT-003 |
| M05 | User & Permission | Applicable contract | TC-INT-004 |
| M06 | Student Management | Applicable contract | TC-INT-005 |
| M08 | Employee Management | Applicable contract | TC-INT-006 |
| M09 | HR Management | Applicable contract | TC-INT-007 |
| M10 | Manual Admission | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M11 | Online Admission | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M12 | Class & Subject | Applicable contract | TC-INT-008 |
| M13 | Curriculum & Syllabus | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M14 | Manual Class Routine | Applicable contract | TC-INT-009 |
| M15 | Automatic Class Routine | Applicable contract | TC-INT-009 |
| M16 | Printable ID Card | Applicable contract | TC-INT-010 |
| M17 | Question Bank | Applicable contract | TC-INT-011 |
| M18 | Manual Question Paper | Applicable contract | TC-INT-011 |
| M19 | Automatic Question Generator | Applicable contract | TC-INT-011 |
| M20 | Examination Management | Applicable contract | TC-INT-012 |
| M21 | Automatic Result | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M22 | Marksheet | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M23 | Admit Card | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M24 | Automatic Seat Plan | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M25 | Student Portal | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M26 | Teacher Portal | Applicable contract | TC-INT-013 |
| M27 | Student Promotion | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |

## Contract register
| ID | Source/consumer | Existing reference or proposed family | Minimum payload/data | Required behavior |
| --- | --- | --- | --- | --- |
| TC-INT-001 | M01/M02 | Published directory whitelist | M02 staff_public_profiles ownership; M07 supplies safe master projection | Teacher registration alone no public publication |
| TC-INT-002 | M03 | DASH-INT-006; KPI007/009; HR KPI011 | Teacher/staff ID, designation, effective employment, assignments, limits | Distinct teacher, leave separate; DASH-EVT-006/008 |
| TC-INT-003 | M04 | SC-INT-002/003/014; SC-EVT-016 | Year, medium, authorized staff/designation/signatory context | Disabled medium history readable, no new invalid assignment |
| TC-INT-004 | M05 | UP-INT-003/004/007/009/010/011/015; UP-EVT-014/015 | Actual pair assignment, staff eligibility, linked account | TeacherAssignmentChanged, StaffEligibilityChanged canonical; synchronous security guard |
| TC-INT-005 | M06 | ST-INT-015 | Authorized roster projection through M05+actual pair | No unrelated student or guardian data |
| TC-INT-006 | M08 | Shared staff service | Common identity, qualifications, experiences, private docs | No duplicate sequences/master |
| TC-INT-007 | M09 | Employment/calendar leave context | Approved appointments, status, type, leave, service events | Authoritative employment, no circular duplicate apply |
| TC-INT-008 | M12 | Academic master and assignment service | Valid year/class-section/class-subject and effective assignment | Shared teacher_assignments/class_teacher_assignments once |
| TC-INT-009 | M14/M15 | Routine context | Expertise, eligible assignments, time/limits, approved leave; published slot data | Substitute suggestion only; no silent publish |
| TC-INT-010 | M16 | Printable ID | Authorized identity/photo and historical issuance | No RFID |
| TC-INT-011 | M17/M18/M19 | Question author/reviewer context | M17 count and current applicable permission | No duplicate question content |
| TC-INT-012 | M20 | Exam duty and eligibility | Current scoped assignment + M20 exam state | Exam duty not inferred from expertise |
| TC-INT-013 | M26 | Teacher portal | Own profile, actual grant-specific classes/subjects | No duplicate account or role engine |

## Events
TeacherAssignmentChanged (existing UP-EVT-014); StaffEligibilityChanged (existing UP-EVT-015/SC-EVT-016); proposed TeacherProfileChanged, TeacherExpertiseChanged, TeacherAvailabilityChanged, TeacherWorkloadLimitsChanged, ClassTeacherAssignmentChanged, StaffDocumentChanged. Assignment event includes safe affected reference; reconcile previous/current scope from authority.

Reuse event_outbox/event_deliveries, critical_events and M05 school_security_policies. M05 UP-DB-018 account_provisioning_requests is student-only; M07–M09 use M05 user_profiles.staff_id and authorized staff account workflow. Existing 14-field envelope: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. No raw NID, leave reason, salary amount, guardian phone, credential or private URL. Canonical event ID registry pending STEP 00.07.

Request contract uses current trusted institution/actor/action/target/academic context, expected revision, approved operation and correlation/idempotency reference, not client claims. Response uses contract ID, status, authorization decision, safe data, applied scope, current revision, reference date, safe dependency/error code and message. Reuse M05 statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. Empty authorized set SUCCESS; missing required source not success.

## Planned integration tests
| Test ID | Contract | Expected |
| --- | --- | --- |
| TC-INT-T-001 | TC-INT-001 | Teacher registration alone no public publication |
| TC-INT-T-002 | TC-INT-002 | Distinct teacher, leave separate; DASH-EVT-006/008 |
| TC-INT-T-003 | TC-INT-003 | Disabled medium history readable, no new invalid assignment |
| TC-INT-T-004 | TC-INT-004 | TeacherAssignmentChanged, StaffEligibilityChanged canonical; synchronous security guard |
| TC-INT-T-005 | TC-INT-005 | No unrelated student or guardian data |
| TC-INT-T-006 | TC-INT-006 | No duplicate sequences/master |
| TC-INT-T-007 | TC-INT-007 | Authoritative employment, no circular duplicate apply |
| TC-INT-T-008 | TC-INT-008 | Shared teacher_assignments/class_teacher_assignments once |
| TC-INT-T-009 | TC-INT-009 | Substitute suggestion only; no silent publish |
| TC-INT-T-010 | TC-INT-010 | No RFID |
| TC-INT-T-011 | TC-INT-011 | No duplicate question content |
| TC-INT-T-012 | TC-INT-012 | Exam duty not inferred from expertise |
| TC-INT-T-013 | TC-INT-013 | No duplicate account or role engine |


### Registration and assignment
1. Validate trusted school/actor, M05 permission, compatible M09 designation and employment type, initial appointment authority, staff identity review and expected revision.
2. Acquire agreed shared staff identity/sequence lock and M05 guard in deterministic project-wide order. Create/reuse staff only if review permits; create teacher extension, initial HR appointment, qualifications/experience/expertise as applicable, validated file references. All required writes and audit/outbox atomic. Do not create user automatically.
3. For teaching assignment, lock affected teacher and academic context, re-read eligibility, year/class/medium/group/class-subject and existing intervals; apply only authorized effective change. Update applicable M05 authorization revision in same transaction. Dispatch canonical TeacherAssignmentChanged after commit.
4. M14/M15 consume fresh authorized constraint context and review affected future routine. Published historical routine/exam never automatically rewritten.

### Calculation examples
Five configured daily limits of 5, published slot counts 5+4+5+3+4=21, weekly limit 25 gives 4 remaining weekly; with 4 today, min(5−4,25−21)=1 additional slot within both numeric limits. This is not eligibility until availability, approved leave, actual assignment and collision checks pass. If a limit is missing, display unresolved policy rather than unlimited.
Subject expertise Mathematics + Physics does not confer VI-A Physics when actual assignments are VI-A Mathematics and IX-B Physics. Class teacher access is independently scoped.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 explicit canonical event mapping
| ID | Canonical/candidate event | Owner | Prior reference | Trigger after commit | Consumer effect |
| --- | --- | --- | --- | --- | --- |
| TC-EV-001 | TeacherAssignmentChanged | M07 | UP-EVT-014; DASH-EVT-008 | After effective assignment commit | M05 current authority, M12/M14/M15/M26 affected scope |
| TC-EV-002 | StaffEligibilityChanged | M09/source owner | UP-EVT-015; SC-EVT-016 | Effective staff status/appointment | M05/M04 and M07 context |
| TC-EV-003 | TeacherProfileChanged | M07 | Candidate aligns DASH-EVT-006 | Profile/extension change | M03 and M02 review; no auto-publication |
| TC-EV-004 | TeacherAvailabilityChanged | M07 | Candidate | Availability or workload policy effective change | M14/M15 impact, no routine write |

## R2 output-to-integration ownership
| Output | Title | Authoritative source | Owner/consumer context | Guard |
| --- | --- | --- | --- | --- |
| TC-OUT-001 | Teacher list | staff,teachers, M09, M12 | M07/M08 shared staff, M07, M09, M12 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-002 | Teacher editor outcome | staff,teachers,qualification/experience | M07/M08 shared staff, M07 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-003 | Teacher profile | staff,teachers,M09,M05 | M07/M08 shared staff, M07, M09, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-004 | Qualifications/experience | staff_qualifications,staff_experiences | M07/M08 shared staff | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-005 | Expertise list | teacher_expertise,subjects | M07/M12 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-006 | Assignment roster | teacher_assignments,class_teacher_assignments,M12 | M07/M12, M12 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-007 | Availability/workload | teacher_availability,teachers,M14/M15,M09 | M07, M07/M12, M09, M14/M15 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-008 | Academic activity | M14/M15,M20,M17 | M14/M15, M20, M17 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-009 | Document list | staff_documents,media_files | M07/M08 shared staff, Shared media | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-010 | Service history | M09 staff_appointments/staff_service_events; M07 assignments | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-011 | Report preview | Applicable dataset,M04 | M04 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-012 | Total teachers | teachers + staff | M07/M08 shared staff, M07 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-013 | Active teachers | staff + effective HR | M07/M08 shared staff | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-014 | Non-active teachers | staff + effective HR | M07/M08 shared staff | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-015 | Teachers on leave | M09 approved leave | M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-016 | Assigned classes/subjects | teacher_assignments | M07/M12 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-017 | Service duration | staff.joining_date,M09 | M07/M08 shared staff, M09 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-018 | Daily/weekly scheduled periods | M14/M15 published version | M14/M15 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-019 | Substitute candidates | M07,M09,M14/M15,M12 | M09, M12, M14/M15 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-020 | Question contribution count | M17 | M17 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-OUT-021 | Account status | M05 | M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-RPT-001 | Teacher Directory | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-RPT-002 | Qualification Report | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-RPT-003 | Service History Report | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| TC-RPT-004 | Subject-wise Teacher List | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |

## R2 cross-module transaction/decision contracts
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

Use existing M05/M06 request/response/status/envelope contracts, not a parallel schema. Authorization revision only M05; M04 config version distinct. Event refresh never grants authority; consumers idempotent and current source checked. Outbox and audit same source transaction. No new API or microservice requirement.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
