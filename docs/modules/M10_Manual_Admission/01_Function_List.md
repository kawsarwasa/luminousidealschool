# M10-01 — Function List

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Master scope
Admission session/capacity; office manual form; document verification; duplicate review; approve/reject; seat/section/roll; profile conversion; account activation; confirmation print. One approved application -> one conversion, capacity/roll transactional, no duplicate, no fees/payment, selection/approval distinct from enrollment.

Dependencies: M04, M05, M06, M12; M11 shared workflow. All entries below are review proposals derived from the pinned baseline; M07 retains its previously presented 40 function IDs. No source changes.

| Function ID | Function | Page / service | Responsibility |
| --- | --- | --- | --- |
| ADF-001 | View Admission Overview | P01 | Authorized application metrics by session/source; approved distinct from confirmed. |
| ADF-002 | Search Admission Applications | P01 | Authorized ID/name, session/class/medium/status/source filters. |
| ADF-003 | Create Admission Session | P02 | Year/title/start/end/draft; no automatic opening. |
| ADF-004 | Manage Admission Session | P02 | Authorized open/close/change lifecycle, dependencies and historical retention. |
| ADF-005 | Configure Session Seat Limits | P03 | Session/class-section seat limit, separate M12 physical capacity. |
| ADF-006 | View Seat Availability | P03 | Session quota and shared physical capacity, reservation-aware, source unavailable distinct. |
| ADF-007 | Validate Capacity Configuration | P03 | Year/context/seat limit and concurrent reservation/occupancy impact. |
| ADF-008 | Create Manual Application | P04 | Authorized office form; shared M10/M11 application schema with MANUAL source. |
| ADF-009 | Edit Unconverted Application | P04 | Revision-guarded permitted edits; invalidate outdated review/approval. |
| ADF-010 | Generate Application Reference | P04 | Unique school-wide immutable application number; no COUNT+1. |
| ADF-011 | Capture Student Personal Data | P04 | Reuse approved M06 fields in application snapshot, not permanent student yet. |
| ADF-012 | Capture Guardian Data | P04 | Primary contact, relationship, parent info and emergency context. |
| ADF-013 | Select Applied Academic Context | P04 | Session/class/medium and applicable shift/group/section/subject preferences. |
| ADF-014 | Upload Application Documents | P04,P05 | Private validated application-specific files. |
| ADF-015 | View Application Profile | P05 | Authorized snapshot, document and review status. |
| ADF-016 | Verify Application Documents | P05 | Record document verification and evidence with actor; no automatic admission. |
| ADF-017 | Review Application Completeness | P05 | Required fields and context checked; errors before approval. |
| ADF-018 | Review Duplicate Identity | P06 | Existing M06 student and other application matches; evidence-bound review. |
| ADF-019 | Resolve Existing Student Match | P06 | Verified reuse/correction/rejection; never auto merge or duplicate permanent identity. |
| ADF-020 | Review Admission Eligibility | P06 | Current school/session policy and academic context; exact selection rules pending. |
| ADF-021 | Approve Application | P07 | Authorized decision, current review/revision; not confirmed enrollment. |
| ADF-022 | Reject Application | P07 | Authorized decision/reason; preserve snapshot/history. |
| ADF-023 | View Decision History | P05,P07 | Append-only decision, actor/time/remarks and status context. |
| ADF-024 | Assign Target Class-section | P08 | Valid year/medium/class/optional dimensions and selected preference vs approved placement. |
| ADF-025 | Validate Seat and Reserve | P08 | Coordinated physical/session quota checks; reservation lifecycle proposal pending. |
| ADF-026 | Assign Academic Roll | P08 | Provisional manual/auto roll; M06 historical ownership final commit. |
| ADF-027 | Validate Optional Subjects | P08 | M12 valid combinations and M06 assignment rules. |
| ADF-028 | Review Conversion Preview | P08 | Show proposed student identity reuse/new, placement, roll, subjects and current dependencies. |
| ADF-029 | Confirm Admission Conversion | P08 | Approved application -> canonical M06 identity/enrollment and admission confirmation atomic. |
| ADF-030 | Retry Conversion | P08 | Same canonical application returns existing authorized result; changed request conflict. |
| ADF-031 | View Confirmed Admission | P09 | Actual persisted student/enrollment link, confirmation state and history. |
| ADF-032 | Coordinate Account Provisioning | P09 | M05 authorized request after committed conversion; same account on retry. |
| ADF-033 | View Account Outcome | P09 | Actual link/activation/provisioning result; failure separate from confirmed admission. |
| ADF-034 | Print Admission Confirmation | P09,P10 | Authorized confirmed admission document; template/snapshot and print authority. |
| ADF-035 | Generate Admission Reports | P10 | Register, class-wise admitted, availability, confirmed admission; filters and export. |
| ADF-036 | Provide Admission Data & Events | P01,svc | Shared M10/M11 application and conversion data, canonical outcome event, audit/outbox. |

## Dependency findings
| ID | Issue | Carry-forward |
| --- | --- | --- |
| AD-DF-001 | Shared M10/M11 application ownership | Single canonical service and source flag; M11 public tracking not built |
| AD-DF-002 | Session lifecycle | Open/close/approval-after-close and selection policy pending |
| AD-DF-003 | Application medium | Manual R vs baseline nullable and M11 conditional; enforce per source |
| AD-DF-004 | Application snapshot gaps | Admission/effective dates, group/section preference, optional subject and emergency_phone need reviewed mapping |
| AD-DF-005 | Verification and duplicate review | Baseline lacks reviewed revision/evidence/actor metadata; candidates proposed |
| AD-DF-006 | Session versus physical capacity | Distinct quota and occupancy; M03 KPI018 reconciliation needed |
| AD-DF-007 | Seat reservations | Persistence, expiry, release, reversal and own-reservation conversion policy pending |
| AD-DF-008 | Roll allocation | M06 durable historical owner, final atomic allocation not preview |
| AD-DF-009 | Canonical conversion | Unique application/enrollment link; input fingerprint/receipt reuse, no duplicate master |
| AD-DF-010 | Re-admission | Existing student reuse, original admission date, overlapping enrollment policy |
| AD-DF-011 | Account provisioning | Separate M05 outcome and idempotent verified activation |
| AD-DF-012 | Confirmation/reversal | Historical snapshot, authorized correction and quota release policy pending |

## Scope boundary
No attendance, RFID, fees/accounts, payroll/payment, guardian portal, online exams or unapproved new module. Salary information M09 only, restricted. No implementation.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 function scope, ownership and verification
| Function | Name | Page/service | Specific effect | Boundary |
| --- | --- | --- | --- | --- |
| ADF-001 | View Admission Overview | P01 | Authorized application metrics by session/source; approved distinct from confirmed. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-002 | Search Admission Applications | P01 | Authorized ID/name, session/class/medium/status/source filters. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-003 | Create Admission Session | P02 | Year/title/start/end/draft; no automatic opening. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-004 | Manage Admission Session | P02 | Authorized open/close/change lifecycle, dependencies and historical retention. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-005 | Configure Session Seat Limits | P03 | Session/class-section seat limit, separate M12 physical capacity. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-006 | View Seat Availability | P03 | Session quota and shared physical capacity, reservation-aware, source unavailable distinct. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-007 | Validate Capacity Configuration | P03 | Year/context/seat limit and concurrent reservation/occupancy impact. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-008 | Create Manual Application | P04 | Authorized office form; shared M10/M11 application schema with MANUAL source. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-009 | Edit Unconverted Application | P04 | Revision-guarded permitted edits; invalidate outdated review/approval. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-010 | Generate Application Reference | P04 | Unique school-wide immutable application number; no COUNT+1. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-011 | Capture Student Personal Data | P04 | Reuse approved M06 fields in application snapshot, not permanent student yet. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-012 | Capture Guardian Data | P04 | Primary contact, relationship, parent info and emergency context. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-013 | Select Applied Academic Context | P04 | Session/class/medium and applicable shift/group/section/subject preferences. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-014 | Upload Application Documents | P04,P05 | Private validated application-specific files. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-015 | View Application Profile | P05 | Authorized snapshot, document and review status. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-016 | Verify Application Documents | P05 | Record document verification and evidence with actor; no automatic admission. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-017 | Review Application Completeness | P05 | Required fields and context checked; errors before approval. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-018 | Review Duplicate Identity | P06 | Existing M06 student and other application matches; evidence-bound review. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-019 | Resolve Existing Student Match | P06 | Verified reuse/correction/rejection; never auto merge or duplicate permanent identity. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-020 | Review Admission Eligibility | P06 | Current school/session policy and academic context; exact selection rules pending. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-021 | Approve Application | P07 | Authorized decision, current review/revision; not confirmed enrollment. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-022 | Reject Application | P07 | Authorized decision/reason; preserve snapshot/history. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-023 | View Decision History | P05,P07 | Append-only decision, actor/time/remarks and status context. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-024 | Assign Target Class-section | P08 | Valid year/medium/class/optional dimensions and selected preference vs approved placement. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-025 | Validate Seat and Reserve | P08 | Coordinated physical/session quota checks; reservation lifecycle proposal pending. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-026 | Assign Academic Roll | P08 | Provisional manual/auto roll; M06 historical ownership final commit. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-027 | Validate Optional Subjects | P08 | M12 valid combinations and M06 assignment rules. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-028 | Review Conversion Preview | P08 | Show proposed student identity reuse/new, placement, roll, subjects and current dependencies. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-029 | Confirm Admission Conversion | P08 | Approved application -> canonical M06 identity/enrollment and admission confirmation atomic. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-030 | Retry Conversion | P08 | Same canonical application returns existing authorized result; changed request conflict. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-031 | View Confirmed Admission | P09 | Actual persisted student/enrollment link, confirmation state and history. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-032 | Coordinate Account Provisioning | P09 | M05 authorized request after committed conversion; same account on retry. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-033 | View Account Outcome | P09 | Actual link/activation/provisioning result; failure separate from confirmed admission. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-034 | Print Admission Confirmation | P09,P10 | Authorized confirmed admission document; template/snapshot and print authority. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-035 | Generate Admission Reports | P10 | Register, class-wise admitted, availability, confirmed admission; filters and export. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |
| ADF-036 | Provide Admission Data & Events | P01,svc | Shared M10/M11 application and conversion data, canonical outcome event, audit/outbox. | Read-only or protected operation as specified; see M10-06 transition and M05 current authority |

## R2 decision resolutions (proposed, owner acceptance required)
| Decision | Topic | Resolved proposal | Remaining gate |
| --- | --- | --- | --- |
| B-10 | Session lifecycle | draft→open→closed→finalized; cancelled only draft/open/closed with no confirmed admissions and authorized resolution of outstanding records/holds. Open plus local date within inclusive session start/end required for new submission. Closed blocks new submissions but existing verified applications may be decided/converted within valid year and quota until finalized. Finalize only after unresolved pending/approved applications and holds resolved; immutable historical session. Reopen closed only explicit authorized correction, valid date and no finalized state. M11 uses same canonical service later. | School chooses exact dates, eligibility and selection procedure; no lottery or policy invented. |
| B-11 | Seat holds and quota | One live hold per approved application, bound to target class_section and reviewed revision; proposed 24h expiry from creation (configurable only with explicit policy); held→consumed/released/expired; no automatic extension. Acquire locks in B-16 order: security guard where applicable → canonical operation/application → student identity if needed → physical section(s) sorted by ID → session quota(s) sorted by ID → reservation/child rows. Use this order for hold creation, release, expiry, conversion and reversal across M06/M10/M11/M12; no application lock after section lock. R includes all live holds across sessions; R_s same quota. Physical free=max(0,C−O−R); session free=max(0,S−A−R_s); effective=min. Own live hold removed from other-hold counts at conversion; check C−O−R_other>=1 and S−A−R_s_other>=1, consume once in same transaction; no double count. Expired hold no entitlement; final check can allocate if free. | Quota A counts unreversed confirmed admissions in session/section, not student current occupancy; policy B-13 release. Exact default 24h proposed. |
| B-12 | Application snapshot and verification | Manual form saves a structurally complete draft (required baseline DB columns and required profile/primary-contact fields validated; review/approval not yet required), then submitted snapshot; incomplete values remain unsaved UI state, no nullable baseline profile changes presumed; MANUAL server-assigned. Exact M06 personal/guardian validators retained, medium required manual, preference dimensions conditional. Material change increments revision and invalidates document/duplicate/approval/hold as appropriate; approved application returned for review before edit. Bind review to revision/fingerprint, evidence and actor; upload not verification. Exactly one valid primary contact before approval; emergency phone separate. Target/optional subject/roll mode/effective dates persist reviewed placement; target change after approval requires re-review if material. | M11 public declaration/tracking separate; no online publication or assumed admission eligibility. |
| B-13 | Reversal and account | One canonical conversion per application; retry same reviewed payload returns actual result; mismatch conflict. Confirm atomically M06 profile/enrollment/subjects/roll and admission link + audit/outbox. Confirmed reversal exceptional authorized review/apply only, original conversion link and issued snapshot retained, M06 enrollment correction/cancelled only if downstream dependencies permit; block if exam/published history or later dependency cannot be safely resolved. Original roll ownership retained. Successful reversal releases session quota for that original placement and physical occupancy only if effective record changes; no same application reconvert, new application with verified identity if needed. M05 student provisioning separately, actual pending/success/failed; retry no duplicate; reversal reevaluates eligibility, no blanket account deletion. | No automatic reversal of past results or credentials; explicit correction policy for complex downstream history. |
| B-14 | Capacity KPI consistency | Preserve DASH-KPI-018 approved physical vacancy max(0,C−O) (N/A if missing). Show M06 reservation-aware physical vacancy max(0,C−O−R) separately, plus session quota remaining and effective admission availability; never relabel as same KPI. Dashboard change only by separate amendment if owner wants new metrics; M10 provides all named measures. | M03 prior spec remains untouched; distinct fields, no silent KPI update. |
| B-16 | Security, event, retention, concurrency | Use M05 trusted school/action/object/scope and applicable MFA/independent review, authorization revision guarded for access-changing writes. Shared critical_events/outbox/deliveries; 14-field existing envelope, no sensitive raw data; after commit dispatch at least once, idempotent consumer, re-read current source. Design lock order security guard→canonical workflow/operation→staff/student identity→academic section/quota/entitlement (sorted IDs)→child records; all modules must use same order, verify exact lock graph later. Proposed 24h staging/report expiry, protected durable history retention per institutional policy; no destructive deletion. Staff account link via user_profiles.staff_id, NOT student-only account_provisioning_requests. | STEP 00.06 dictionary, 00.07 permission registry, Phase 01 lock/MFA/storage/retention testing; no runtime claims. |

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.
