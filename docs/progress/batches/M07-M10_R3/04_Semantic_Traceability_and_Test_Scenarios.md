**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified.

> Historical review evidence follows; candidate status statements refer to the pre-acceptance package.

# Source-to-function semantic traceability and high-risk scenarios

Draft review; no runtime execution. This supplementary review independently checks the Master SRS function categories against the actual authored function IDs. It does not resolve the 16 open policy decisions or substitute for full field-level implementation acceptance.


## M07 — Teacher Management

| Master category | Draft function IDs and names | Semantic coverage / limitation |
| --- | --- | --- |
| Registration/profile/search | TCF-001: View & Search Teachers, TCF-002: View Teacher Profile, TCF-003: Register Teacher, TCF-004: Edit Teacher Profile, TCF-005: Generate Unique Teacher ID, TCF-006: Review Duplicate Staff Identity, TCF-007: Manage Teacher Photo | Permanent common staff identity; authorized list and duplicate review |
| Qualification/experience | TCF-009: Add Educational Qualification, TCF-010: Manage Educational Qualifications, TCF-011: Add Previous Experience, TCF-012: Manage Experience Records | Repeating staff rows, no duplicate teacher tables |
| Employment information | TCF-008: Calculate Service Duration, TCF-013: View Employment Information, TCF-014: Coordinate Employment Changes, TCF-036: View Teacher Service History, TCF-037: Manage Teacher Status Context | M09 owns effective history and status |
| MPO/NTRCA where applicable | TCF-015: Manage MPO & NTRCA Information | Conditional identifiers; no invented statutory applicability |
| Subject expertise | TCF-016: Assign Subject Expertise, TCF-017: Update Subject Expertise, TCF-018: View Teacher Expertise | Separate subject expertise from actual assignment |
| Class-subject assignment | TCF-019: Assign Teacher to Class & Subject, TCF-020: Validate Teaching Assignment, TCF-021: View Assigned Classes & Subjects, TCF-022: Change or End Teaching Assignment | Effective combination, preserve historical intervals |
| Class teacher | TCF-023: Assign Class Teacher, TCF-024: Manage Class Teacher Assignment | Separate class responsibility; no implicit subject permission |
| Availability | TCF-025: Configure Teacher Availability, TCF-026: Manage Availability Schedule, TCF-027: Validate Availability Conflicts | Year/day/time validation and overlap |
| Workload | TCF-028: Configure Teacher Workload Limits, TCF-029: View Teacher Workload | Positive optional limits; published slots, not attendance |
| Substitute suggestion | TCF-030: Suggest Substitute Teachers | Candidate only; M14 owns approved change |
| Personal routine / exam duty / question contribution | TCF-031: View Personal Class Routine, TCF-032: View Examination Duties, TCF-033: View Question Contributions | M14/M15, M20, M17 own source |
| Documents / service history | TCF-034: Upload Teacher Documents, TCF-035: Manage Teacher Documents, TCF-036: View Teacher Service History | Private media, M09 effective history |
| Reports / integration | TCF-038: Print & Export Teacher Information, TCF-039: Integrate Teacher User Account, TCF-040: Provide Teacher Data & Change Events | Current M05 authorization and canonical data/events |



## M08 — Employee Management

| Master category | Draft function IDs and names | Semantic coverage / limitation |
| --- | --- | --- |
| Registration/profile/search | EMF-001: View & Search Employees, EMF-002: View Employee Profile, EMF-003: Register Employee, EMF-004: Edit Employee Profile, EMF-005: Resolve Unique Employee ID, EMF-006: Review Duplicate Staff Identity, EMF-007: Manage Employee Photo | Shared staff master and unique code |
| Designation / department / employment | EMF-008: Calculate Service Duration, EMF-009: View Designation & Department, EMF-010: Coordinate Designation/Department Change, EMF-011: View Employment Information | M09 effective context, shared staff |
| Qualification/experience | EMF-012: Add Qualification, EMF-013: Manage Qualifications, EMF-014: Add Prior Experience, EMF-015: Manage Prior Experience | Reuse shared staff tables |
| Duty assignment | EMF-016: Assign Employee Duty, EMF-017: Validate Duty Assignment, EMF-018: View Current and Historical Duties, EMF-019: Change/End Duty | Single employee_duties master, dates validated |
| Documents | EMF-020: Upload Employee Documents, EMF-021: Manage Employee Documents | Private staff documents |
| Service history / status | EMF-022: View Service History, EMF-023: Manage Status Context | M09 authoritative effective history and M05 eligibility |
| Search/export / account integration | EMF-001: View & Search Employees, EMF-024: Print & Export Employee Records, EMF-025: Integrate Staff Account, EMF-026: Provide Employee Data & Events | Authorized list/report/account outcomes |



## M09 — HR Management

| Master category | Draft function IDs and names | Semantic coverage / limitation |
| --- | --- | --- |
| Department / designation / employment types | HRF-003: Manage Departments, HRF-004: Manage Designations, HRF-005: Manage Employment Types, HRF-006: Review Master Dependencies | Master references and dependency guard |
| Appointment | HRF-007: View Staff Appointments, HRF-008: Create Initial Appointment, HRF-009: Change Appointment, HRF-010: Review Appointment Conflict, HRF-011: View Effective Employment | Shared registration, effective intervals |
| Leave types / entitlement | HRF-012: Manage Leave Types, HRF-013: Set Leave Entitlement, HRF-014: View Leave Entitlements | Explicit applicable type and day-count policy |
| Leave application / approval | HRF-015: Calculate Leave Days, HRF-016: Create Leave Application, HRF-017: View Leave Applications, HRF-018: Review Leave Eligibility, HRF-019: Approve Leave, HRF-020: Reject Leave, HRF-021: Review Leave Correction | Counted days, current review/decision, no overwrite |
| Balance / adjustment | HRF-022: View Leave Balance, HRF-023: Adjust Leave Balance, HRF-025: View Approved Leave | Approved use only, transactional adjustments |
| Routine warning | HRF-024: Review Routine Impact | M14/M15 impact review, not automatic publication |
| Promotion | HRF-026: Initiate Staff Promotion, HRF-027: Review & Apply Promotion | Authorized apply and history |
| Duty | HRF-028: Coordinate Staff Duty, HRF-029: View Duty Context | M08 canonical duty, M07 academic assignment |
| Salary information only | HRF-030: Record Salary Information, HRF-031: View Salary History, HRF-032: Correct Salary Information | Restricted effective history, no payroll |
| Retirement / resignation | HRF-033: Initiate Retirement, HRF-034: Initiate Resignation, HRF-035: Review & Apply Separation | Effective separation, preserve past record |
| Service history / duration / reports | HRF-001: View HR Overview, HRF-002: View Staff Directory, HRF-036: View Service History, HRF-037: Calculate Service Duration, HRF-038: Generate HR Reports | Distinct staff, effective data, authorized reporting |
| Eligibility and events | HRF-039: Provide Staff Eligibility, HRF-040: Provide HR Events & Audit | M05 current scope and shared outbox |



## M10 — Manual Admission

| Master category | Draft function IDs and names | Semantic coverage / limitation |
| --- | --- | --- |
| Admission session/capacity | ADF-003: Create Admission Session, ADF-004: Manage Admission Session, ADF-005: Configure Session Seat Limits, ADF-006: View Seat Availability, ADF-007: Validate Capacity Configuration | Separate M12 physical and session quota |
| Manual form | ADF-008: Create Manual Application, ADF-009: Edit Unconverted Application, ADF-010: Generate Application Reference, ADF-011: Capture Student Personal Data, ADF-012: Capture Guardian Data, ADF-013: Select Applied Academic Context, ADF-014: Upload Application Documents, ADF-015: View Application Profile, ADF-017: Review Application Completeness | Application snapshot, no permanent student at submission |
| Document verification | ADF-014: Upload Application Documents, ADF-015: View Application Profile, ADF-016: Verify Application Documents, ADF-017: Review Application Completeness | Evidence-bound current verification |
| Duplicate review | ADF-018: Review Duplicate Identity, ADF-019: Resolve Existing Student Match, ADF-020: Review Admission Eligibility | M06 verified reuse, policy gate |
| Approval/rejection | ADF-021: Approve Application, ADF-022: Reject Application, ADF-023: View Decision History | Separate approved and confirmed states |
| Seat/section/roll assignment | ADF-024: Assign Target Class-section, ADF-025: Validate Seat and Reserve, ADF-026: Assign Academic Roll, ADF-027: Validate Optional Subjects, ADF-028: Review Conversion Preview | Valid context, own reservation, durable M06 roll ownership |
| Profile conversion | ADF-029: Confirm Admission Conversion, ADF-030: Retry Conversion, ADF-031: View Confirmed Admission | Atomic M06 and admission confirmation, idempotent |
| Account activation | ADF-032: Coordinate Account Provisioning, ADF-033: View Account Outcome | M05 actual provisioning after committed conversion |
| Admission confirmation print | ADF-034: Print Admission Confirmation | Confirmed only, authorized renderer |
| Reports / search / integration | ADF-001: View Admission Overview, ADF-002: Search Admission Applications, ADF-035: Generate Admission Reports, ADF-036: Provide Admission Data & Events | Distinct source/status, shared M11 workflow |



## High-risk planned test scenarios
All 32 scenarios below are additional cross-module planned tests, not executed tests. Numbers are illustrative fixtures, not institutional data.

| ID | Modules | Scenario | Test fixture | Expected |
| --- | --- | --- | --- | --- |
| SEM-001 | M07/M08/M09 | Concurrent registration of same identity | Same school; same protected identity; two requests with separate roles | One verified canonical staff record; review conflict or return same authorized result; no second identity; exact type transition policy gate |
| SEM-002 | M07/M08/M09 | Initial appointment rollback | Staff write attempted; required appointment write fails | No new committed staff/teacher/employee or outbox success; separate safe failure diagnostic |
| SEM-003 | M07/M05 | Cartesian scope attack | Actual VI-A mathematics and IX-B physics; request VI-A physics | Deny despite both class and subject existing separately; current actual assignment plus complete grant required |
| SEM-004 | M07/M12 | Duplicate effective assignment | Same teacher/class-section/class-subject intervals overlap | Reject; adjacent nonoverlap allowed after explicit interval convention |
| SEM-005 | M07/M09/M14 | Substitute on approved leave | Candidate has expertise, free slot, valid numeric limits, approved overlapping leave | Exclude; no routine change; unavailable source means no confident recommendation |
| SEM-006 | M08/M09 | One-day employee duty | Start=10 Jan, end=10 Jan | Accept valid duty; no attendance implication; historical end correction reviewed |
| SEM-007 | M08/M05 | Separation with another valid role | Employee separates but has another approved independent role | Reevaluate affected eligibility; no blanket deletion of valid role/account |
| SEM-008 | M09/M04 | Working-day calculation | 7 inclusive calendar dates; two weekly closed dates; one distinct holiday on working day | Working policy counts 4; calendar policy counts 7; snapshot policy/version retained |
| SEM-009 | M09 | Concurrent balance use | Entitlement 10, approved used 4, remaining 6; two requests 4 days each | At most one approves under locks; remaining 2; pending not final debit |
| SEM-010 | M09 | Overlapping leave types | Same staff; two approved candidate intervals overlap even if type differs | Reject second overlapping approval; exact half-day exception not assumed |
| SEM-011 | M09 | Adjustment and approval race | Remaining 3, adjustment −2, request 2 | Only serial valid outcomes; no negative balance; second operation revalidates |
| SEM-012 | M09/M04 | Retroactive calendar change | Approved leave counted 4 days; calendar later changed | No silent rewrite of historical counted days; approved correction workflow required |
| SEM-013 | M09/M05 | Future separation date | Separation effective 1 Feb; check 31 Jan and 1 Feb | Before effective date current eligible if otherwise valid; at effective date recheck; no reliance solely on delayed event |
| SEM-014 | M09 | Salary info scope | Save authorized new salary information effective date | No payment, payroll, ledger, cash or attendance entry; old interval retained |
| SEM-015 | M10/M11 | Shared admission idempotency | Same canonical application submitted via authorized conversion retry | One admission_enrollments row; source not switched; no duplicate student/enrollment |
| SEM-016 | M10/M06 | Decision vs confirmed | Application approved but conversion not run | Approved-unconfirmed count increases; confirmed/student count unchanged; confirmed print denied |
| SEM-017 | M10/M06/M12 | Last seat race | Physical remaining1 and session remaining1; two unreserved approvals try conversion | At most one committed; remaining zero; no partial second record or roll reservation |
| SEM-018 | M10/M06/M12 | Own reservation consumed | C50 O35 R8; S20 A12 Rs3; valid applicant own hold | After commit O36 R7; A13 Rs2; physical7 and session5 remain; no double charge |
| SEM-019 | M10/M06 | Durable historical roll | Requested roll owned by transferred student in same class-section | Reject assignment to new student; use valid unused roll or authorized allocation |
| SEM-020 | M10/M06 | Confirmation failure after M06 write | New student/enrollment staged; admission confirmation fails | Rollback required M06 records and receipt/outbox; no confirmed link |
| SEM-021 | M10/M05 | Provisioning failure after commit | Confirmed student valid; M05 account creation fails | Admission remains confirmed; actual account failure/retry separately; no duplicate on retry |
| SEM-022 | M10/M06/M03 | Verified readmission | Existing student confirmed in target valid context | Same permanent ID, original admission date retained, new enrollment if valid, confirmed count separate from new identity KPI |
| SEM-023 | M10 | Changed reviewed payload | Approved snapshot changed after approval | Stale review/approval invalidated, conversion denied until review; confirmed history not edited |
| SEM-024 | M01/M02/M07/M08 | Private teacher/employee profile | New staff saved but not editorially published | Public directory unchanged; no NID/private phone/address or HR data |
| SEM-025 | M03/M07/M08/M09 | Join count duplication | One staff with multiple qualification/duty/assignment rows and one approved leave | Distinct profile count one; leave subset one; no sum as exclusive state |
| SEM-026 | All | Cross-tenant ID substitution | Valid user in school A submits entity ID from school B | Denied at service and tenant-safe FK; no unauthorized existence disclosure |
| SEM-027 | All | Permission revoked while preview open | Actor had export/approve access; revoked before apply | Current check denies; no export or commit from stale preview |
| SEM-028 | All | Audit/outbox failure | Required business update succeeds in transaction but audit/outbox write fails | Rollback all required business effects; no success UI |
| SEM-029 | All | Duplicate/out-of-order event | Same event delivered twice and older event arrives after newer | Idempotent effect; authoritative current state re-read; no permission from event |
| SEM-030 | All | Missing authoritative source | Required HR/academic/capacity/security source unavailable | Fail closed for protected write; read explicitly unavailable; not zero/unlimited |
| SEM-031 | All | Private report delivery | Preview allowed; print/export denied; raw file ID manipulated | Current report/file action checks; no raw URL or unauthorized content |
| SEM-032 | All | Original design responsive regression | Original assets and CSS; desktop/tablet/mobile compare after implementation | No unauthorized visual changes; actual browser tests pending |

## R2 decision-level cross-module scenarios (additional, not executed)
| Test ID | Decision | Expected scenario | Integrity/owner |
| --- | --- | --- | --- |
| B-XT-001 | B-01 | Concurrent teacher/employee create: distinct codes; same staff opposite type denied, no second master. | staff_code_sequences; staff.staff_type; unique school/code; unique staff_id on each extension, coordinated exclusivity guard. |
| B-XT-002 | B-02 | Bangla and ASCII digit variants collide; blank values do not; shared phone does not auto-link. | Shared staff_identity_reviews; protected normalized unique constraint after approved legacy cleanup; same school, actor current; no NID in default search/export/events. |
| B-XT-003 | B-03 | Fail appointment write => no staff; future appointment not current; prior designation readable. | staff_appointments.employment_type_id, department_id for employee context; staff_service_events old/new status and type/department; immutable event ordering and revision; shared staff operation receipt. |
| B-XT-004 | B-04 | Two authorized co-teachers allowed; duplicated pair blocked; VI-A maths + IX-B physics does not allow VI-A physics. | Existing teacher_assignments/class_teacher_assignments; exclusion by teacher/pair interval and section interval; M05 authorization revision when effective access changes. |
| B-XT-005 | B-05 | 09–11 overlaps 10–12 rejected; 09–10 adjacent OK; null policy yields UNKNOWN; 5/5 today blocks candidate. | teacher_availability effective dates/version; teachers limits current projection, proposed versioned workload policy table; retain old effective schedule; shared M04 period/calendar. |
| B-XT-006 | B-06 | Mismatch department rejected; same-day duty valid; two different duties permitted; history remains after change. | staff_appointments.department_id; employee_duties revision/supersedes/voided_at candidate; no duplicate HR duty table. |
| B-XT-007 | B-07 | Fri holiday and weekend counted once; calendar 3 vs working 1; cross-year rejected with split guidance; calendar edit after approval no retroactive debit. | leave_applications.entitlement_id required on approval; calendar version and protected counted-date snapshot; leave_types day_count_policy. |
| B-XT-008 | B-08 | Repeat cancellation restores once; concurrent approval vs adjustment serialized; historical approval preserved; failed reversal no credit. | leave_decisions append-only with operation reference, prior/new state, frozen counts/reversal evidence; current application status projection. |
| B-XT-009 | B-09 | Before midnight local date teacher eligible; after effective date stale token denied; past routine/exam intact. | staff_service_events effective date, operation ref, approval/apply status/version; appointment successor and effective intervals; current projection refresh coordinated M05. |
| B-XT-010 | B-10 | Close blocks new but approved existing can convert; finalize with live hold rejected; finalized session no new writes. | admission_sessions revision/closed_at/finalized_at; status check, append audit; no silent reopen. |
| B-XT-011 | B-11 | C50 O35 R8=7; own hold converts O36 R7 =>7; concurrent last seat only one succeeds. Expired hold cannot guarantee seat. | admission_seat_reservations owner/application/section/session/review revision, expiry/state, consumed_at/released_at; unique live hold per app; expiry determined by DB clock. |
| B-XT-012 | B-12 | Replace verified document => review invalid; stale approved conversion rejected; explicit primary + phone required. | admission_applications revision/admission_date/preference refs; admission_application_guardians emergency_phone; admission_reviews, admission_placement_plans, document verification rows; source snapshot immutable after confirm. |
| B-XT-013 | B-13 | Force confirmation failure => no partial student; retry one link; downstream exam blocks reversal; successful reversal audit preserved, no roll reuse. | admission_enrollments confirmed_at, reversed_at, reversal_reference, reviewed_revision, confirmation_snapshot; append admission_decisions or dedicated reversal history; M06 history and M05 UP-DB-018 student-only. |
| B-XT-014 | B-14 | C50 O35 R8: KPI018=15, reservation-aware=7, S10 A4 R_s2=>4, effective=4. | No new counter master; M12 capacity, M06 effective occupancy, M10 holds/quota; explicit as-of/context. |
| B-XT-015 | B-15 | New staff remains private; public endpoint cannot retrieve NID; revoked publication hidden. | Reuse staff_public_profiles, no duplicate publication table. Private photo access separate from public published derivative. |
| B-XT-016 | B-16 | Revoked grant while modal open denies; rollback has no event; duplicate dispatch no duplicate action; missing security source fails closed. | Reuse approved shared objects; explicit draft constraint/index registers; permission action labels candidate only. |

Existing 32 cross-module planned scenarios retained; 16 additional decision-level scenarios are distinct IDs, may cover overlapping risk. Not a runtime pass report. Module-specific additional scenarios are in each 06 document.
