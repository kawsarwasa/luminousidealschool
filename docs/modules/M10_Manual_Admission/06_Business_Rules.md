# M10-06 — Business Rules

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Rule register and acceptance scenarios
| Rule ID | Topic | Requirement / proposed policy | Acceptance scenario (planned) |
| --- | --- | --- | --- |
| AD-BR-001 | Canonical workflow | M10/M11 share application/decision/conversion tables and source flag; no duplicate student or online workflow | Manual and online same application service, source differs |
| AD-BR-002 | Session state | New applications only valid open session/date; existing approval after close policy unresolved | Closed session new application denied; existing conversion policy gate |
| AD-BR-003 | Application identity | Immutable school-wide unique application_no; atomic allocator candidate, no COUNT+1 | Concurrent applications unique IDs |
| AD-BR-004 | Manual medium | M10 requires valid medium despite nullable shared column; M11 conditional behavior remains its own specification | Missing required manual medium rejected |
| AD-BR-005 | Application snapshot | Personal/guardian/doc data stays application record until approved conversion; no permanent student on submission | Submitted application; M06 student count unchanged |
| AD-BR-006 | Primary guardian | Exactly one valid primary contact before approval/conversion; emergency phone separate | Two primary rows; reject |
| AD-BR-007 | Private verification | Upload is not verification; reviewer actor/time/evidence bound to exact revision | Replace verified document; invalidate review |
| AD-BR-008 | Duplicate identity | Compare authorized M06 and application matches; reuse only verified same student, no auto merge | Existing registration number; review required |
| AD-BR-009 | Eligibility | Institution-specific admission criteria not invented; use approved policy or block decision requiring it | Unknown selection criterion; flag pending |
| AD-BR-010 | Approval vs enrollment | Approve/reject separate from confirmed conversion; decision history append-only | Approved unconverted; no admitted count |
| AD-BR-011 | Review revision | Material changes invalidate previous review/approval, no direct edit of confirmed snapshot | Changed DOB after approval; require re-review |
| AD-BR-012 | Approval authority | M05 action-specific approval/apply/self-approval policy, no role-name shortcut | Unauthorized approval denied |
| AD-BR-013 | Physical capacity | C from M12, O from M06, R valid unconsumed reservation across all sessions same section/date; max(0,C−O−R) | 50−35−8=7 physical seats |
| AD-BR-014 | Session quota | S separate from physical capacity; proposed max(0,S−A−R_s), A canonical session confirmations under approved reversal policy | S20 A12 R3 =>5 remaining |
| AD-BR-015 | Effective availability | min physical and session remaining; source unavailable distinct from zero | Physical7, session5 =>5; missing capacity N/A |
| AD-BR-016 | Own reservation conversion | Valid own reservation consumed with occupancy/confirmation atomically; do not count it against itself; other holds remain | Before O35 R8, after O36 R7 same physical availability |
| AD-BR-017 | Reservation lifecycle | Proposed persisted owner/expiry/state; policy unresolved; no invented holds or expiry; final operation must lock capacity even without reservation | Expired reservation invalid; no silent conversion |
| AD-BR-018 | Roll | M06 historical ownership unique; auto highest committed+1, preview not final | Previously used other student's roll rejected |
| AD-BR-019 | Subject assignment | M12 valid combinations, M06 final effective assignment; no fabricated optional subject | Inapplicable optional subject blocked |
| AD-BR-020 | Atomic conversion | Approved application + M06 student/guardian/enrollment/roll/subject/history + canonical admission link/confirmation/audit/outbox same transaction | Failure in confirmation rolls back new M06 records |
| AD-BR-021 | Idempotency | Unique application and enrollment link; same canonical request same authorized result; changed payload conflict | Retry after commit creates zero additional students |
| AD-BR-022 | Existing student | Verified reuse original student UUID/code/admission_date; no overlapping target enrollment; M03 new identity KPI excludes reuse | Re-admission same student ID and historical records retained |
| AD-BR-023 | Account | M05 provisioning/activation separate authorized result after commit; no plaintext credentials or blanket auto-enable | Provisioning fails; admission retained, retry safe |
| AD-BR-024 | Confirmation document | Only actual confirmed record; M04 template/authorized print; historical snapshot policy pending | Approved only cannot print confirmed admission |
| AD-BR-025 | Reversal | Confirmed admission correction/reversal requires explicit M06 historical and M10 policy; never delete referenced enrollment or release roll owner | Attempt direct delete confirmed application denied |
| AD-BR-026 | Report security | Current action/field scope, no unnecessary guardian/NID/file URLs; preview bound to filters | Unauthorized export denied; filter change invalidates |
| AD-BR-027 | No fee/payment | No admission fee, online payment, SMS or guardian portal | Payment field requested: not applicable |
| AD-BR-028 | Tenant isolation | Trusted school context and same-school FK; never accept arbitrary tenant from form | Cross-school record reference rejected |
| AD-BR-029 | Current permission | M05 current action, object, scope and applicable security step before protected read/write/export; no grant by menu or staff type | Revoked grant blocks action even if old page open |
| AD-BR-030 | Source availability | Missing required source fail closed for writes, show unavailable for reads; no fabricated zero | Unavailable source returns not available, not successful empty set |
| AD-BR-031 | Revision | Validate current expected revision and dependency data under coordinated lock; no silent overwrite | Two editors use same revision; stale save conflicts |
| AD-BR-032 | Atomic persistence | Business records, required audit and outbox in one transaction; shared media staged outside DB and reconciled | Failed audit/outbox write rolls back business change |
| AD-BR-033 | Event delivery | Dispatch after commit, at-least-once with idempotent consumer; current authority independent of delay | Repeated event does not repeat business action |
| AD-BR-034 | Private data | Minimize fields, no public private URL, credentials or unnecessary PII in events/logs; current file access | Unauthorized document path or export blocked |
| AD-BR-035 | Historical integrity | No destructive removal of referenced records; effective/authorized historical views preserved | Current change does not rewrite old issued snapshot |
| AD-BR-036 | Original design | Original CSS cascade, logo, responsive shell and DP rules unchanged; conceptual wireframes not runtime | Visual regression to be run at implementation |

## Transaction and calculation details
### Admission decision and canonical conversion
1. Office saves MANUAL application snapshot only. Verify document state and identity review against exact application revision. Approval requires current M05 authority and applicable session/selection policy. Append decision and approved status, not enrollment. If material input changes, invalidate approval/review; confirmed record not directly editable.
2. Resolve target class-section, M04 year/M12 medium and optional dimensions, M06 verified existing identity or new permanent record. Determine subject combination, effective date and provisional roll.
3. Under project-wide deterministic locks (M05 guard, canonical application/operation, staff/student identity as applicable, class-section capacity, session quota, reservation and final M06 roll allocation; exact order Phase 01), re-read approval/revision, identity, current occupancy and valid reservations. Canonical application unique; reject changed payload for same operation, return existing authorized outcome on retry.
4. Commit M06 profile/guardian/enrollment/roll/subjects/status/audit/receipt and M10 admission_enrollments + confirmed application + shared outbox together. For verified re-admission reuse ID, preserve original admission_date and existing history. Consume applicable valid reservation atomically. Fail any required write -> rollback, no partial confirmed/student record.
5. After commit, authorized M05 provisioning/activation, separately reported result. Retry same linked account, no plaintext credentials. Print actual confirmed admission only; M04 branding and approved snapshot policy.

### Capacity formula and examples
Reservation-aware physical available = max(0,C−O−R_all), C M12 physical capacity, O M06 effective occupancy, R_all valid unconsumed reservations across sessions for same section/date. Proposed session remaining=max(0,S−A−R_s), S session seat_limit, A applicable canonical confirmed conversions (unreversed canonical confirmed conversions under B-13), R_s valid session reservations. Display both; proposed effective available=min(physical,session remaining). Unknown source=N/A, not unlimited. For C50 O35 R8 physical=7; S20 A12 R_s3 session=5; effective=5. On conversion of one valid own reservation, O36 R7 and A13 R_s2, figures unchanged. If zero general availability but valid own hold, validate that hold and actual quota/physical consistency; do not subtract it twice. An unreserved applicant competes for remaining capacity and cannot consume someone else's hold. All sums rechecked under locks. M03 KPI018 earlier definition distinguishes physical capacity and session limit; reservation-aware display is proposed extension, not silent replacement.
## Decision status
Master and already accepted M01–M06 rules remain binding. Module-specific additions, exact enums, transitions, retention, approval workflow and schema changes remain proposed. See batch decision register; no unsupported business policy silently finalized.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 decision resolutions (proposed, owner acceptance required)
| Decision | Topic | Resolved proposal | Remaining gate |
| --- | --- | --- | --- |
| B-10 | Session lifecycle | draft→open→closed→finalized; cancelled only draft/open/closed with no confirmed admissions and authorized resolution of outstanding records/holds. Open plus local date within inclusive session start/end required for new submission. Closed blocks new submissions but existing verified applications may be decided/converted within valid year and quota until finalized. Finalize only after unresolved pending/approved applications and holds resolved; immutable historical session. Reopen closed only explicit authorized correction, valid date and no finalized state. M11 uses same canonical service later. | School chooses exact dates, eligibility and selection procedure; no lottery or policy invented. |
| B-11 | Seat holds and quota | One live hold per approved application, bound to target class_section and reviewed revision; proposed 24h expiry from creation (configurable only with explicit policy); held→consumed/released/expired; no automatic extension. Acquire locks in B-16 order: security guard where applicable → canonical operation/application → student identity if needed → physical section(s) sorted by ID → session quota(s) sorted by ID → reservation/child rows. Use this order for hold creation, release, expiry, conversion and reversal across M06/M10/M11/M12; no application lock after section lock. R includes all live holds across sessions; R_s same quota. Physical free=max(0,C−O−R); session free=max(0,S−A−R_s); effective=min. Own live hold removed from other-hold counts at conversion; check C−O−R_other>=1 and S−A−R_s_other>=1, consume once in same transaction; no double count. Expired hold no entitlement; final check can allocate if free. | Quota A counts unreversed confirmed admissions in session/section, not student current occupancy; policy B-13 release. Exact default 24h proposed. |
| B-12 | Application snapshot and verification | Manual form saves a structurally complete draft (required baseline DB columns and required profile/primary-contact fields validated; review/approval not yet required), then submitted snapshot; incomplete values remain unsaved UI state, no nullable baseline profile changes presumed; MANUAL server-assigned. Exact M06 personal/guardian validators retained, medium required manual, preference dimensions conditional. Material change increments revision and invalidates document/duplicate/approval/hold as appropriate; approved application returned for review before edit. Bind review to revision/fingerprint, evidence and actor; upload not verification. Exactly one valid primary contact before approval; emergency phone separate. Target/optional subject/roll mode/effective dates persist reviewed placement; target change after approval requires re-review if material. | M11 public declaration/tracking separate; no online publication or assumed admission eligibility. |
| B-13 | Reversal and account | One canonical conversion per application; retry same reviewed payload returns actual result; mismatch conflict. Confirm atomically M06 profile/enrollment/subjects/roll and admission link + audit/outbox. Confirmed reversal exceptional authorized review/apply only, original conversion link and issued snapshot retained, M06 enrollment correction/cancelled only if downstream dependencies permit; block if exam/published history or later dependency cannot be safely resolved. Original roll ownership retained. Successful reversal releases session quota for that original placement and physical occupancy only if effective record changes; no same application reconvert, new application with verified identity if needed. M05 student provisioning separately, actual pending/success/failed; retry no duplicate; reversal reevaluates eligibility, no blanket account deletion. | No automatic reversal of past results or credentials; explicit correction policy for complex downstream history. |
| B-14 | Capacity KPI consistency | Preserve DASH-KPI-018 approved physical vacancy max(0,C−O) (N/A if missing). Show M06 reservation-aware physical vacancy max(0,C−O−R) separately, plus session quota remaining and effective admission availability; never relabel as same KPI. Dashboard change only by separate amendment if owner wants new metrics; M10 provides all named measures. | M03 prior spec remains untouched; distinct fields, no silent KPI update. |
| B-16 | Security, event, retention, concurrency | Use M05 trusted school/action/object/scope and applicable MFA/independent review, authorization revision guarded for access-changing writes. Shared critical_events/outbox/deliveries; 14-field existing envelope, no sensitive raw data; after commit dispatch at least once, idempotent consumer, re-read current source. Design lock order security guard→canonical workflow/operation→staff/student identity→academic section/quota/entitlement (sorted IDs)→child records; all modules must use same order, verify exact lock graph later. Proposed 24h staging/report expiry, protected durable history retention per institutional policy; no destructive deletion. Staff account link via user_profiles.staff_id, NOT student-only account_provisioning_requests. | STEP 00.06 dictionary, 00.07 permission registry, Phase 01 lock/MFA/storage/retention testing; no runtime claims. |

## R2 state transitions / atomic operation contract
| ID | Operation | From → to | Precondition and authority | Atomic effects / owner | Failure and boundary |
| --- | --- | --- | --- | --- | --- |
| AD-WFLOW-001 | Session | draft → open → closed → finalized | Valid year/dates; close date policy; finalize only no unresolved applications or live holds | Session status/revision/audit; no implicit reopen | New after close denied; finalized immutable |
| AD-WFLOW-002 | Session cancellation | draft/open/closed → cancelled | No confirmed admissions; resolve all pending/approved and live holds; authority | Append audit and release eligible holds | Confirmed session cannot be cancelled |
| AD-WFLOW-003 | Application | draft → submitted → under_review | MANUAL source server-assigned; open session/date and M06 required fields | Snapshot, immutable app no, submitted_at only on submit | No M06 student created; invalid data stays unsaved or leaves last valid draft unchanged |
| AD-WFLOW-004 | Review | under_review → verified / returned | Valid doc, identity, eligibility reviews bound to exact revision; primary contact | Append review evidence refs and current state | Changed file/revision invalidates review; return for correction |
| AD-WFLOW-005 | Decision | verified → approved/rejected | Current M05 action/revision and applicable independent review | Append decision; approved unconfirmed only | No enrollment or permanent account created at approval |
| AD-WFLOW-006 | Material correction | returned → under_review | Returned only; rejected terminal, new application via explicit authorized workflow. Approved material edit must first return and release hold | New revision + invalidate stale reviews/placement | No silent approved snapshot edit |
| AD-WFLOW-007 | Seat hold | approved → held → consumed/released/expired | Valid plan, physical and quota free, lock, DB clock; one live hold | Persist expiry and owner; consume only in conversion transaction | No preview guarantee; expiry no entitlement |
| AD-WFLOW-008 | Conversion | approved → confirmed | Current approval/review/plan, eligible M06 identity, M12 context, capacity/roll/subjects, no existing conversion | Atomic M06 records + admission link/snapshot + audit/outbox; M05 later | Rollback leaves no confirmed student; retry same fingerprint returns link; changed payload conflict |
| AD-WFLOW-009 | Account provisioning | confirmed → pending/succeeded/failed (separate account state) | M05 authority and canonical student conversion; current link | UP-DB-018 actual result, retry only same canonical reference | Failure no undo valid admission, no duplicate account |
| AD-WFLOW-010 | Reversal | confirmed → reversed | Independent review if required; M06 downstream dependency resolution; preserve old link | Atomic authorized correction/cancelled enrollment + reversal evidence; quota released if successful; eligibility reevaluation | Exam/published dependency blocks unresolved reversal; original roll stays owned; no reconvert |

## R2 additional business rules
| Rule ID | Topic | Requirement | Test reference |
| --- | --- | --- | --- |
| AD-BRX-001 | Draft and submission | Persisted draft requires baseline structural and required form fields; incomplete form is unsaved. Draft not submitted; submitted_at server only on successful submission; no M06 record. | AD-BTX-001 |
| AD-BRX-002 | Session open | New submissions require open state and local date within inclusive range. | AD-BTX-002 |
| AD-BRX-003 | Closed session | Existing verified applications can be decided/converted only before finalization, valid year/quota. | AD-BTX-003 |
| AD-BRX-004 | Finalization | No unresolved applications or holds; finalized immutable. | AD-BTX-004 |
| AD-BRX-005 | Manual source | MANUAL server assigned; cannot switch via form. | AD-BTX-005 |
| AD-BRX-006 | Manual medium | Required valid M04/M12 medium at submission; M11 conditional remains separate. | AD-BTX-006 |
| AD-BRX-007 | Snapshot review | Material update invalidates exact review/revision; old evidence stays historical. | AD-BTX-007 |
| AD-BRX-008 | Guardian | Exactly one primary and valid contact before approval; separate emergency phone. | AD-BTX-008 |
| AD-BRX-009 | Duplicate review | Confirmed existing student reuse authorized; possible match no auto-merge. | AD-BTX-009 |
| AD-BRX-010 | Decision | Approve does not create student/enrollment/account. | AD-BTX-010 |
| AD-BRX-011 | Target plan | Resolved target matches reviewed revision and M12 year/class/medium/group/subjects. | AD-BTX-011 |
| AD-BRX-012 | Seat hold | Live hold server DB expiry; one per approved app and valid plan; no extension without new authorized operation. | AD-BTX-012 |
| AD-BRX-013 | Quota/capacity | Physical C−O−R across sessions and session S−A−R_s independent. | AD-BTX-013 |
| AD-BRX-014 | Own hold | Exclude own live hold from other reservations on final check; consume once. | AD-BTX-014 |
| AD-BRX-015 | Concurrency | Shared class section and quota locks plus final M06 roll guard. | AD-BTX-015 |
| AD-BRX-016 | Rollback | M06 records + link + audit/outbox atomic. | AD-BTX-016 |
| AD-BRX-017 | Replay | Same application/revision/fingerprint returns original authorized link; changed payload conflict. | AD-BTX-017 |
| AD-BRX-018 | Reversal | Authorized correction only if downstream safe; preserve canonical link/roll, no reconversion. | AD-BTX-018 |
| AD-BRX-019 | KPI separation | Confirmed application distinct from new student; reversed counted historically not current effective. | AD-BTX-019 |
| AD-BRX-020 | M05 provisioning | Account actual state separate; no auto deletion after reversal. | AD-BTX-020 |
| AD-BRX-021 | Confirmation snapshot | Print original committed snapshot with approved template; current authorization for delivery. | AD-BTX-021 |

## R2 planned business acceptance scenarios
| Test ID | Concrete setup/action | Expected requirement | Rule |
| --- | --- | --- | --- |
| AD-BTX-001 | Save draft -> no submitted timestamp/student. | Persisted draft requires baseline structural and required form fields; incomplete form is unsaved. Draft not submitted; submitted_at server only on successful submission; no M06 record. | AD-BRX-001 |
| AD-BTX-002 | End date passed while status open -> deny. | New submissions require open state and local date within inclusive range. | AD-BRX-002 |
| AD-BTX-003 | Close then convert eligible existing application; new submit denied. | Existing verified applications can be decided/converted only before finalization, valid year/quota. | AD-BRX-003 |
| AD-BTX-004 | Live hold present -> block finalize. | No unresolved applications or holds; finalized immutable. | AD-BRX-004 |
| AD-BTX-005 | Client sends ONLINE -> ignore/reject according to endpoint validation. | MANUAL server assigned; cannot switch via form. | AD-BRX-005 |
| AD-BTX-006 | Missing medium -> submission rejected. | Required valid M04/M12 medium at submission; M11 conditional remains separate. | AD-BRX-006 |
| AD-BTX-007 | Change DOB or verified file -> cannot use old approval. | Material update invalidates exact review/revision; old evidence stays historical. | AD-BRX-007 |
| AD-BTX-008 | Two primary rows -> block. | Exactly one primary and valid contact before approval; separate emergency phone. | AD-BRX-008 |
| AD-BTX-009 | Same registration review pending -> block conversion. | Confirmed existing student reuse authorized; possible match no auto-merge. | AD-BRX-009 |
| AD-BTX-010 | Approve -> approved not confirmed count +1, student count unchanged. | Approve does not create student/enrollment/account. | AD-BRX-010 |
| AD-BTX-011 | Target subject wrong group -> reject. | Resolved target matches reviewed revision and M12 year/class/medium/group/subjects. | AD-BRX-011 |
| AD-BTX-012 | Expired hold cannot guarantee seat. | Live hold server DB expiry; one per approved app and valid plan; no extension without new authorized operation. | AD-BRX-012 |
| AD-BTX-013 | Physical7 and quota4 -> effective4. | Physical C−O−R across sessions and session S−A−R_s independent. | AD-BRX-013 |
| AD-BTX-014 | C50 O35 R8 -> O36 R7 after conversion, free7. | Exclude own live hold from other reservations on final check; consume once. | AD-BRX-014 |
| AD-BTX-015 | Two last seat conversions -> one success. | Shared class section and quota locks plus final M06 roll guard. | AD-BRX-015 |
| AD-BTX-016 | Inject confirmation write failure -> no new student/enrollment/roll. | M06 records + link + audit/outbox atomic. | AD-BRX-016 |
| AD-BTX-017 | Two requests same app -> one conversion. | Same application/revision/fingerprint returns original authorized link; changed payload conflict. | AD-BRX-017 |
| AD-BTX-018 | Published exam dependency unresolved -> block reversal. | Authorized correction only if downstream safe; preserve canonical link/roll, no reconversion. | AD-BRX-018 |
| AD-BTX-019 | Verified existing student re-admission -> no new student KPI increment. | Confirmed application distinct from new student; reversed counted historically not current effective. | AD-BRX-019 |
| AD-BTX-020 | Provisioning fails -> admission retained; retry same link. | Account actual state separate; no auto deletion after reversal. | AD-BRX-020 |
| AD-BTX-021 | Later profile edits -> original confirmation unchanged. | Print original committed snapshot with approved template; current authorization for delivery. | AD-BRX-021 |

No scenarios executed on a database. All proposed transitions require owner acceptance; exact M05 permission registry follows STEP 00.07.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
