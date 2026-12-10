# M07-06 — Business Rules

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Rule register and acceptance scenarios
| Rule ID | Topic | Requirement / proposed policy | Acceptance scenario (planned) |
| --- | --- | --- | --- |
| TC-BR-001 | One common staff master | M07/M08 may not create independent person masters; same-school verified reuse; type transition pending | Register same staff twice; no duplicate master |
| TC-BR-002 | Permanent identity | School-wide code unique across staff types, immutable; no COUNT+1 | Concurrent teacher and employee registration; distinct codes |
| TC-BR-003 | Duplicate review | NID/text identity protected; possible matches review; shared phone not identity | Same NID candidate; block unreviewed second record |
| TC-BR-004 | HR ownership | Designation/type/joining/status changes require applicable M09 authority; initial registration coordinated | Direct edit designation without HR authority; deny |
| TC-BR-005 | Qualification integrity | Degree/institution required in existing row, nullable subject/year/result per schema | Blank degree in row; reject |
| TC-BR-006 | Experience dates | End >= start if present; overlapping prior jobs not automatically false | End before start; reject |
| TC-BR-007 | Identifiers | MPO/NTRCA conditional; no assumption of statutory applicability | Non-applicable blank; accept |
| TC-BR-008 | Expertise separate | Expertise never grants student/marks/question action | Mathematics expertise with no assignment; deny roster |
| TC-BR-009 | Assignment scope | Pair class-section/class-subject must match year, class, medium/group; current M09 eligibility | VI-A maths plus IX-B physics must not grant VI-A physics |
| TC-BR-010 | Assignment intervals | No duplicate overlapping teacher/class-section/class-subject; preserve old records | Overlap duplicate; reject; adjacent periods allowed |
| TC-BR-011 | Multiple subject teachers | Master does not establish exclusive subject teacher; exact co-teaching policy unresolved | Do not impose invented exclusive teacher per subject |
| TC-BR-012 | Class teacher | At most one effective teacher per class-section unless approved policy; no automatic all-subject marks grant | Overlapping class teacher replacement; block |
| TC-BR-013 | Availability | Valid year/day/time; end>start; no contradictory overlapping intervals | 09–11 and 10–12 conflict; reject until review |
| TC-BR-014 | Optional limits | Positive if provided; missing policy blocks confident solver/substitute recommendation | Null weekly limit; show unresolved policy, not unlimited |
| TC-BR-015 | Workload | Count actual published effective teaching slots, not attendance or duplicated assignments | One slot joined to two views; count once |
| TC-BR-016 | Substitution | Only suggestions; required sources available, current assignment eligibility/leave/conflict/limits verified, M14 approval owns change | Busy expert or teacher on leave excluded; no routine mutation |
| TC-BR-017 | History | Assignment changes preserve issued/published routine/exam and contribution references | End old teaching assignment; historical exam unchanged |
| TC-BR-018 | Employment change | M09 approved effective date updates eligibility; no silent deletion or account-wide disable | Teacher separated with other role; affected grants re-evaluated only |
| TC-BR-019 | Public profile | M02 publishes whitelist, not raw staff; teacher registration never auto publishes | New private teacher; public directory unchanged |
| TC-BR-020 | Service duration | M09 effective service history; exact discontinuity/rounding pending | Unresolved service break; do not claim exact credited duration |
| TC-BR-021 | Private media | Current file-specific authorization; no raw URL or credentials; authorized archive/version | Unauthorized file ID; deny without existence leak |
| TC-BR-022 | Reports | Export/print separate current M05 right; same filters as preview; sanitize XLSX | Change filter then export; require new preview |
| TC-BR-023 | Tenant isolation | Trusted school context and same-school FK; never accept arbitrary tenant from form | Cross-school record reference rejected |
| TC-BR-024 | Current permission | M05 current action, object, scope and applicable security step before protected read/write/export; no grant by menu or staff type | Revoked grant blocks action even if old page open |
| TC-BR-025 | Source availability | Missing required source fail closed for writes, show unavailable for reads; no fabricated zero | Unavailable source returns not available, not successful empty set |
| TC-BR-026 | Revision | Validate current expected revision and dependency data under coordinated lock; no silent overwrite | Two editors use same revision; stale save conflicts |
| TC-BR-027 | Atomic persistence | Business records, required audit and outbox in one transaction; shared media staged outside DB and reconciled | Failed audit/outbox write rolls back business change |
| TC-BR-028 | Event delivery | Dispatch after commit, at-least-once with idempotent consumer; current authority independent of delay | Repeated event does not repeat business action |
| TC-BR-029 | Private data | Minimize fields, no public private URL, credentials or unnecessary PII in events/logs; current file access | Unauthorized document path or export blocked |
| TC-BR-030 | Historical integrity | No destructive removal of referenced records; effective/authorized historical views preserved | Current change does not rewrite old issued snapshot |
| TC-BR-031 | Original design | Original CSS cascade, logo, responsive shell and DP rules unchanged; conceptual wireframes not runtime | Visual regression to be run at implementation |

## Transaction and calculation details
### Registration and assignment
1. Validate trusted school/actor, M05 permission, compatible M09 designation and employment type, initial appointment authority, staff identity review and expected revision.
2. Acquire agreed shared staff identity/sequence lock and M05 guard in deterministic project-wide order. Create/reuse staff only if review permits; create teacher extension, initial HR appointment, qualifications/experience/expertise as applicable, validated file references. All required writes and audit/outbox atomic. Do not create user automatically.
3. For teaching assignment, lock affected teacher and academic context, re-read eligibility, year/class/medium/group/class-subject and existing intervals; apply only authorized effective change. Update applicable M05 authorization revision in same transaction. Dispatch canonical TeacherAssignmentChanged after commit.
4. M14/M15 consume fresh authorized constraint context and review affected future routine. Published historical routine/exam never automatically rewritten.

### Calculation examples
Five configured daily limits of 5, published slot counts 5+4+5+3+4=21, weekly limit 25 gives 4 remaining weekly; with 4 today, min(5−4,25−21)=1 additional slot within both numeric limits. This is not eligibility until availability, approved leave, actual assignment and collision checks pass. If a limit is missing, display unresolved policy rather than unlimited.
Subject expertise Mathematics + Physics does not confer VI-A Physics when actual assignments are VI-A Mathematics and IX-B Physics. Class teacher access is independently scoped.
## Decision status
Master and already accepted M01–M06 rules remain binding. Module-specific additions, exact enums, transitions, retention, approval workflow and schema changes remain proposed. See batch decision register; no unsupported business policy silently finalized.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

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

## R2 additional business rules
| Rule ID | Topic | Requirement | Test reference |
| --- | --- | --- | --- |
| TC-BRX-001 | Registration type | Teacher extension only if staff_type=teacher; existing opposite type rejected without new master. | TC-BTX-001 |
| TC-BRX-002 | Registration atomicity | Initial appointment included even if M09 UI not built; use shared HR core. | TC-BTX-002 |
| TC-BRX-003 | Effective context | Do not infer current designation from latest created row; evaluate institution-local as-of date. | TC-BTX-003 |
| TC-BRX-004 | Qualification row | Degree and institution required when row added; optional year not guessed. | TC-BTX-004 |
| TC-BRX-005 | Experience row | End date nullable; if provided >= start; same day valid. | TC-BTX-005 |
| TC-BRX-006 | Subject assignment | Reference class_subject_id and class_section_id, same year/class/medium/group combination. | TC-BTX-006 |
| TC-BRX-007 | Effective assignment history | Close exclusive end; successor effective from same boundary; no normal zero-length interval. | TC-BTX-007 |
| TC-BRX-008 | Class teacher | Lock selected section and enforce one effective responsible teacher. | TC-BTX-008 |
| TC-BRX-009 | Expertise removal | If existing routine references expertise removal, show dependency impact; not silently revoke assignment. | TC-BTX-009 |
| TC-BRX-010 | Availability | All weekday/time and effective date checks performed on server. | TC-BTX-010 |
| TC-BRX-011 | Workload | Missing limits explicit unknown unless approved default; daily<=weekly. | TC-BTX-011 |
| TC-BRX-012 | Routine provenance | Workload counts distinct published actual slot/version as of date; draft not included. | TC-BTX-012 |
| TC-BRX-013 | Substitution | No candidate if current leave or conflicting slot; complete sources required. | TC-BTX-013 |
| TC-BRX-014 | Question counts | M17 author contribution count uses authoritative distinct question refs and disclosed status filter. | TC-BTX-014 |
| TC-BRX-015 | Account | Staff link through M05; no use of student-only provisioning table. | TC-BTX-015 |
| TC-BRX-016 | MPO/NTRCA | Do not display in public profile or make universally required. | TC-BTX-016 |

## R2 planned business acceptance scenarios
| Test ID | Concrete setup/action | Expected requirement | Rule |
| --- | --- | --- | --- |
| TC-BTX-001 | Staff E001 is employee; teacher create with same staff ref -> no teacher extension. | Teacher extension only if staff_type=teacher; existing opposite type rejected without new master. | TC-BRX-001 |
| TC-BTX-002 | Simulate appointment failure after staff insert -> transaction rollback. | Initial appointment included even if M09 UI not built; use shared HR core. | TC-BRX-002 |
| TC-BTX-003 | Approved 1 Jan future appointment on 10 Dec -> old designation. | Do not infer current designation from latest created row; evaluate institution-local as-of date. | TC-BRX-003 |
| TC-BTX-004 | Blank degree row rejected; omitted entire row allowed. | Degree and institution required when row added; optional year not guessed. | TC-BRX-004 |
| TC-BTX-005 | Start=finish accepted; finish before start rejected. | End date nullable; if provided >= start; same day valid. | TC-BRX-005 |
| TC-BTX-006 | VI-A class subject from VII rejected. | Reference class_subject_id and class_section_id, same year/class/medium/group combination. | TC-BRX-006 |
| TC-BTX-007 | Old end 1 July and new start 1 July -> one effective record per same pair. | Close exclusive end; successor effective from same boundary; no normal zero-length interval. | TC-BRX-007 |
| TC-BTX-008 | Two concurrent different teachers for same section/date -> only one. | Lock selected section and enforce one effective responsible teacher. | TC-BRX-008 |
| TC-BTX-009 | Remove expertise while assigned -> review, old assignment not auto-deleted. | If existing routine references expertise removal, show dependency impact; not silently revoke assignment. | TC-BRX-009 |
| TC-BTX-010 | 09–10 adjacent 10–11 allowed; 09–11 with 10–12 blocked. | All weekday/time and effective date checks performed on server. | TC-BRX-010 |
| TC-BTX-011 | daily6 weekly5 rejected; null weekly -> candidate unknown. | Missing limits explicit unknown unless approved default; daily<=weekly. | TC-BRX-011 |
| TC-BTX-012 | Draft 4 and published 3 -> display 3. | Workload counts distinct published actual slot/version as of date; draft not included. | TC-BRX-012 |
| TC-BTX-013 | Teacher has approved leave -> exclude, no auto publication. | No candidate if current leave or conflicting slot; complete sources required. | TC-BRX-013 |
| TC-BTX-014 | Multiple review rows for same question -> count once. | M17 author contribution count uses authoritative distinct question refs and disclosed status filter. | TC-BRX-014 |
| TC-BTX-015 | Teacher registration retry -> no auto user and no student_id fabrication. | Staff link through M05; no use of student-only provisioning table. | TC-BRX-015 |
| TC-BTX-016 | Nonapplicable blank passes; restricted export denies. | Do not display in public profile or make universally required. | TC-BRX-016 |

No scenarios executed on a database. All proposed transitions require owner acceptance; exact M05 permission registry follows STEP 00.07.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
