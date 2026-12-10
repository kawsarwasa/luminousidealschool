# M10-07 — Module Integration

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Cross-module matrix (26 other modules)
| Module | Name | Relationship | Contract reference |
| --- | --- | --- | --- |
| M01 | Public Website | Applicable contract | AD-INT-007 |
| M02 | CMS | Applicable contract | AD-INT-007 |
| M03 | Admin Dashboard | Applicable contract | AD-INT-004 |
| M04 | School Configuration | Applicable contract | AD-INT-001 |
| M05 | User & Permission | Applicable contract | AD-INT-002 |
| M06 | Student Management | Applicable contract | AD-INT-003 |
| M07 | Teacher Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M08 | Employee Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M09 | HR Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M11 | Online Admission | Applicable contract | AD-INT-005 |
| M12 | Class & Subject | Applicable contract | AD-INT-006 |
| M13 | Curriculum & Syllabus | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M14 | Manual Class Routine | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M15 | Automatic Class Routine | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M16 | Printable ID Card | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M17 | Question Bank | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M18 | Manual Question Paper | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M19 | Automatic Question Generator | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M20 | Examination Management | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M21 | Automatic Result | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M22 | Marksheet | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M23 | Admit Card | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M24 | Automatic Seat Plan | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M25 | Student Portal | Applicable contract | AD-INT-008 |
| M26 | Teacher Portal | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |
| M27 | Student Promotion | No direct contract proposed | Indirect through authoritative owner if required; no private projection or new integration presumed |

## Contract register
| ID | Source/consumer | Existing reference or proposed family | Minimum payload/data | Required behavior |
| --- | --- | --- | --- | --- |
| AD-INT-001 | M04 | SC-INT-002/003/008/010/015 | Year/medium/lifecycle, templates/branding, current config | Historical context preserved, new valid session only |
| AD-INT-002 | M05 | UP-INT-003/004/010/011/012/015 | Current actor grants, approval/apply, account provisioning | Separate actual account outcome, coordinated security revision |
| AD-INT-003 | M06 | ST-INT-003/004/005/006/007/009/010/018; ST-EVT-005/017 | Verified identity, guardian mapping, capacity/roll/subject/enrollment and canonical conversion | Atomic source records and confirmation; M06 owns permanent identity |
| AD-INT-004 | M03 | DASH-INT-009/010; KPI013–018, KPI006 | Shared application/source/status and canonical confirmed link | Approved unconverted distinct; confirmed vs new student separate; KPI018 capacity semantics clarification pending |
| AD-INT-005 | M11 | Shared canonical admission workflow | Same application tables, source ONLINE, tracking token future M11 | No duplicated master; public verification/security M11 |
| AD-INT-006 | M12 | Class/subject/physical capacity | Valid year/class-section/subject combination and lock protocol | One capacity source; session quota distinct |
| AD-INT-007 | M01/M02 | Public admission session links via M11 | Approved public content and availability projection | No private records or public manual form by default |
| AD-INT-008 | M25 | Own student profile after confirmed conversion | M06/M05 authorized account/own profile context | No applicant-only access to student portal |

## Events
AdmissionConfirmedOrReversed (ST-EVT-017 proposed in accepted M06); StudentEnrollmentChanged / StudentStatusChanged / StudentEligibilityChanged emitted by M06 when applicable, not duplicate M10 emissions. Proposed AdmissionSessionChanged, AdmissionCapacityChanged, AdmissionApplicationChanged, AdmissionDecisionChanged, AdmissionReservationChanged. M05 own account events. Canonical names must reconcile M03 and M11.

Reuse event_outbox/event_deliveries, critical_events, M05 school_security_policies and student-only UP-DB-018 account_provisioning_requests for confirmed admission. Existing 14-field envelope: event_id, event_type, schema_version, source_module, institution_id, entity_type, entity_id, configuration_version (M04 only), academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference. No raw NID, leave reason, salary amount, guardian phone, credential or private URL. Canonical event ID registry pending STEP 00.07.

Request contract uses current trusted institution/actor/action/target/academic context, expected revision, approved operation and correlation/idempotency reference, not client claims. Response uses contract ID, status, authorization decision, safe data, applied scope, current revision, reference date, safe dependency/error code and message. Reuse M05 statuses SUCCESS, DENIED, INVALID_CONTEXT, AUTH_REQUIRED, SECURITY_STEP_REQUIRED, VALIDATION_FAILED, CONFLICT, SOURCE_UNAVAILABLE, NOT_APPLICABLE, PROCESSING_ERROR. Empty authorized set SUCCESS; missing required source not success.

## Planned integration tests
| Test ID | Contract | Expected |
| --- | --- | --- |
| AD-INT-T-001 | AD-INT-001 | Historical context preserved, new valid session only |
| AD-INT-T-002 | AD-INT-002 | Separate actual account outcome, coordinated security revision |
| AD-INT-T-003 | AD-INT-003 | Atomic source records and confirmation; M06 owns permanent identity |
| AD-INT-T-004 | AD-INT-004 | Approved unconverted distinct; confirmed vs new student separate; KPI018 capacity semantics clarification pending |
| AD-INT-T-005 | AD-INT-005 | No duplicated master; public verification/security M11 |
| AD-INT-T-006 | AD-INT-006 | One capacity source; session quota distinct |
| AD-INT-T-007 | AD-INT-007 | No private records or public manual form by default |
| AD-INT-T-008 | AD-INT-008 | No applicant-only access to student portal |


### Admission decision and canonical conversion
1. Office saves MANUAL application snapshot only. Verify document state and identity review against exact application revision. Approval requires current M05 authority and applicable session/selection policy. Append decision and approved status, not enrollment. If material input changes, invalidate approval/review; confirmed record not directly editable.
2. Resolve target class-section, M04 year/M12 medium and optional dimensions, M06 verified existing identity or new permanent record. Determine subject combination, effective date and provisional roll.
3. Under project-wide deterministic locks (M05 guard, canonical application/operation, staff/student identity as applicable, class-section capacity, session quota, reservation and final M06 roll allocation; exact order Phase 01), re-read approval/revision, identity, current occupancy and valid reservations. Canonical application unique; reject changed payload for same operation, return existing authorized outcome on retry.
4. Commit M06 profile/guardian/enrollment/roll/subjects/status/audit/receipt and M10 admission_enrollments + confirmed application + shared outbox together. For verified re-admission reuse ID, preserve original admission_date and existing history. Consume applicable valid reservation atomically. Fail any required write -> rollback, no partial confirmed/student record.
5. After commit, authorized M05 provisioning/activation, separately reported result. Retry same linked account, no plaintext credentials. Print actual confirmed admission only; M04 branding and approved snapshot policy.

### Capacity formula and examples
Reservation-aware physical available = max(0,C−O−R_all), C M12 physical capacity, O M06 effective occupancy, R_all valid unconsumed reservations across sessions for same section/date. Proposed session remaining=max(0,S−A−R_s), S session seat_limit, A applicable canonical confirmed conversions (unreversed canonical confirmed conversions under B-13), R_s valid session reservations. Display both; proposed effective available=min(physical,session remaining). Unknown source=N/A, not unlimited. For C50 O35 R8 physical=7; S20 A12 R_s3 session=5; effective=5. On conversion of one valid own reservation, O36 R7 and A13 R_s2, figures unchanged. If zero general availability but valid own hold, validate that hold and actual quota/physical consistency; do not subtract it twice. An unreserved applicant competes for remaining capacity and cannot consume someone else's hold. All sums rechecked under locks. M03 KPI018 earlier definition distinguishes physical capacity and session limit; reservation-aware display is proposed extension, not silent replacement.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 explicit canonical event mapping
| ID | Canonical/candidate event | Owner | Prior reference | Trigger after commit | Consumer effect |
| --- | --- | --- | --- | --- | --- |
| AD-EV-001 | AdmissionConfirmedOrReversed | M10/M11 | ST-EVT-017; DASH-EVT-012 | Canonical confirmation/reversal committed | M03/M06 re-read source |
| AD-EV-002 | StudentEnrollmentChanged | M06 | ST-EVT-005; DASH-EVT-004 | M06 enrollment committed | M03/M05/M20/M25/M26 |
| AD-EV-003 | AdmissionApplicationChanged | M10/M11 | Candidate | Application/review/decision committed | M03 counts |
| AD-EV-004 | AdmissionSeatReservationChanged | M10/M11 | Candidate | Hold/consume/release/expiry | Capacity source refresh; no additive double counts |

## R2 output-to-integration ownership
| Output | Title | Authoritative source | Owner/consumer context | Guard |
| --- | --- | --- | --- | --- |
| AD-OUT-001 | Admission list | admission_applications,admission_sessions | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-002 | Session list/editor | admission_sessions | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-003 | Seat capacity view | admission_class_capacity,class_sections,student_enrollments,proposed reservations | M06, M12, M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-004 | Application editor outcome | admission_applications,profiles,guardians,documents | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-005 | Application profile | application snapshot,documents,decisions | Applicable authorized owner service per source register | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-006 | Identity/eligibility review | M06 identity context,review evidence | M06 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-007 | Admission decision | admission_decisions,application status | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-008 | Conversion preview/outcome | M06,M12,capacity,admission_enrollments | M06, M12, M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-009 | Confirmed admission | admission_enrollments,students,student_enrollments,M05 | M05, M06, M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-010 | Reports | Applicable shared admission dataset,M04 | M04 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-011 | Total applications | admission_applications | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-012 | Pending applications | application current review/decision state | Applicable authorized owner service per source register | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-013 | Approved not confirmed | admission_applications minus confirmed link | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-014 | Rejected applications | admission_applications,decisions | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-015 | Confirmed admissions | admission_enrollments | M10/M11 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-016 | Reservation-aware physical available | M12 capacity, M06 occupancy, reservations | M06, M12 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-017 | Session remaining | seat_limit,confirmed conversion count, active reservations | Applicable authorized owner service per source register | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-018 | Effective available | Both remaining figures | Applicable authorized owner service per source register | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-019 | New student KPI context | M06 new identity and original admission date | M06 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-OUT-020 | Account state | M05 provisioning record | M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-RPT-001 | Admission Register | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-RPT-002 | Class-wise Admitted List | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-RPT-003 | Available Seat Report | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |
| AD-RPT-004 | Admission Confirmation | Applicable source and M04/M05 | M04, M05 | M05 current actor/action/object scope; safe unavailable on missing source |

## R2 cross-module transaction/decision contracts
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

Use existing M05/M06 request/response/status/envelope contracts, not a parallel schema. Authorization revision only M05; M04 config version distinct. Event refresh never grants authority; consumers idempotent and current source checked. Outbox and audit same source transaction. No new API or microservice requirement.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
