# M10-10 — Final Specification V1.0

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

[Master SRS](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md) · [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md) · [M06 Final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md)

## Normative draft register
All nine draft files are linked; final acceptance applies only after owner review and resolution of blockers. No new accepted requirement or repository mutation.

| Step | Draft file |
| --- | --- |
| M10-01 | [01_Function_List.md](01_Function_List.md) |
| M10-02 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| M10-03 | [03_Page_Structure.md](03_Page_Structure.md) |
| M10-04 | [04_Input_Specification.md](04_Input_Specification.md) |
| M10-05 | [05_Output_Specification.md](05_Output_Specification.md) |
| M10-06 | [06_Business_Rules.md](06_Business_Rules.md) |
| M10-07 | [07_Module_Integration.md](07_Module_Integration.md) |
| M10-08 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| M10-09 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Scope and dependency
Admission session/capacity; office manual form; document verification; duplicate review; approve/reject; seat/section/roll; profile conversion; account activation; confirmation print. One approved application -> one conversion, capacity/roll transactional, no duplicate, no fees/payment, selection/approval distinct from enrollment.

M04, M05, M06, M12; M11 shared workflow

## Coverage
| Register | Count |
| --- | --- |
| functions | 36 |
| pages | 10 |
| sections | 54 |
| dialogs | 12 |
| baseline_inputs | 31 |
| additional_inputs | 21 |
| filters | 12 |
| automatic | 13 |
| input_total | 77 |
| outputs_excluding_reports | 20 |
| reports | 4 |
| output_total | 24 |
| business_rules_including_common | 36 |
| integration_contracts | 8 |
| other_module_mappings | 26 |
| baseline_db_register | 14 |
| db_candidates | 8 |
| findings | 12 |
| planned_test_scenarios | 150 |

## Function register
| ID | Function | Page/service |
| --- | --- | --- |
| ADF-001 | View Admission Overview | P01 |
| ADF-002 | Search Admission Applications | P01 |
| ADF-003 | Create Admission Session | P02 |
| ADF-004 | Manage Admission Session | P02 |
| ADF-005 | Configure Session Seat Limits | P03 |
| ADF-006 | View Seat Availability | P03 |
| ADF-007 | Validate Capacity Configuration | P03 |
| ADF-008 | Create Manual Application | P04 |
| ADF-009 | Edit Unconverted Application | P04 |
| ADF-010 | Generate Application Reference | P04 |
| ADF-011 | Capture Student Personal Data | P04 |
| ADF-012 | Capture Guardian Data | P04 |
| ADF-013 | Select Applied Academic Context | P04 |
| ADF-014 | Upload Application Documents | P04,P05 |
| ADF-015 | View Application Profile | P05 |
| ADF-016 | Verify Application Documents | P05 |
| ADF-017 | Review Application Completeness | P05 |
| ADF-018 | Review Duplicate Identity | P06 |
| ADF-019 | Resolve Existing Student Match | P06 |
| ADF-020 | Review Admission Eligibility | P06 |
| ADF-021 | Approve Application | P07 |
| ADF-022 | Reject Application | P07 |
| ADF-023 | View Decision History | P05,P07 |
| ADF-024 | Assign Target Class-section | P08 |
| ADF-025 | Validate Seat and Reserve | P08 |
| ADF-026 | Assign Academic Roll | P08 |
| ADF-027 | Validate Optional Subjects | P08 |
| ADF-028 | Review Conversion Preview | P08 |
| ADF-029 | Confirm Admission Conversion | P08 |
| ADF-030 | Retry Conversion | P08 |
| ADF-031 | View Confirmed Admission | P09 |
| ADF-032 | Coordinate Account Provisioning | P09 |
| ADF-033 | View Account Outcome | P09 |
| ADF-034 | Print Admission Confirmation | P09,P10 |
| ADF-035 | Generate Admission Reports | P10 |
| ADF-036 | Provide Admission Data & Events | P01,svc |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | ADF-001, ADF-002, ADF-036 | — | AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-008, AD-FLT-009, AD-FLT-012 | AD-A-001 | AD-OUT-001, AD-OUT-011, AD-OUT-012, AD-OUT-013, AD-OUT-014, AD-OUT-015 | — | — |
| P02 | ADF-003, ADF-004 | AD-X-001, AD-X-002, AD-X-003, AD-X-004, AD-X-005 | AD-FLT-003, AD-FLT-012 | AD-A-001 | AD-OUT-002 | — | AD-MD-001 |
| P03 | ADF-005, ADF-006, ADF-007 | AD-X-006, AD-X-007 | AD-FLT-002, AD-FLT-006, AD-FLT-007, AD-FLT-012 | AD-A-001, AD-A-006, AD-A-007, AD-A-008, AD-A-009 | AD-OUT-003, AD-OUT-016, AD-OUT-017, AD-OUT-018 | AD-RPT-003 | AD-MD-002 |
| P04 | ADF-008, ADF-009, ADF-010, ADF-011, ADF-012, ADF-013, ADF-014 | AD-IN-001, AD-IN-002, AD-IN-003, AD-IN-004, AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011, AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016, AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021, AD-IN-022, AD-IN-023, AD-IN-024, AD-IN-025, AD-IN-026, AD-IN-028, AD-IN-029, AD-X-008, AD-X-009, AD-X-010, AD-X-011 | — | AD-A-001, AD-A-002, AD-A-003, AD-A-006 | AD-OUT-004 | — | AD-MD-003 |
| P05 | ADF-014, ADF-015, ADF-016, ADF-017, ADF-023 | AD-IN-029, AD-X-011, AD-X-012, AD-X-015 | AD-FLT-010 | AD-A-001, AD-A-002, AD-A-004, AD-A-005, AD-A-013 | AD-OUT-005 | — | AD-MD-003, AD-MD-004 |
| P06 | ADF-018, ADF-019, ADF-020 | AD-X-013, AD-X-014, AD-X-015 | AD-FLT-010 | AD-A-001, AD-A-005 | AD-OUT-006 | — | AD-MD-005 |
| P07 | ADF-021, ADF-022, ADF-023 | AD-IN-030, AD-IN-031, AD-X-015 | AD-FLT-010 | AD-A-001, AD-A-005, AD-A-013 | AD-OUT-007 | — | AD-MD-006 |
| P08 | ADF-024, ADF-025, ADF-026, ADF-027, ADF-028, ADF-029, ADF-030 | AD-IN-002, AD-IN-024, AD-IN-025, AD-IN-026, AD-IN-027, AD-X-015, AD-X-016, AD-X-017, AD-X-018, AD-X-019, AD-X-020 | AD-FLT-007, AD-FLT-010 | AD-A-001, AD-A-005, AD-A-006, AD-A-007, AD-A-008, AD-A-009, AD-A-010 | AD-OUT-008, AD-OUT-016, AD-OUT-017, AD-OUT-018 | — | AD-MD-007, AD-MD-008, AD-MD-009, AD-MD-010 |
| P09 | ADF-031, ADF-032, ADF-033, ADF-034 | AD-X-020 | AD-FLT-010 | AD-A-001, AD-A-011, AD-A-012 | AD-OUT-009, AD-OUT-015, AD-OUT-019, AD-OUT-020 | AD-RPT-004 | AD-MD-011, AD-MD-012 |
| P10 | ADF-034, ADF-035 | AD-X-021 | AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-007, AD-FLT-008, AD-FLT-009, AD-FLT-011, AD-FLT-012 | AD-A-001 | AD-OUT-010 | AD-RPT-001, AD-RPT-002, AD-RPT-003, AD-RPT-004 | AD-MD-012 |

## Rules / transaction summary
### Admission decision and canonical conversion
1. Office saves MANUAL application snapshot only. Verify document state and identity review against exact application revision. Approval requires current M05 authority and applicable session/selection policy. Append decision and approved status, not enrollment. If material input changes, invalidate approval/review; confirmed record not directly editable.
2. Resolve target class-section, M04 year/M12 medium and optional dimensions, M06 verified existing identity or new permanent record. Determine subject combination, effective date and provisional roll.
3. Under project-wide deterministic locks (M05 guard, canonical application/operation, staff/student identity as applicable, class-section capacity, session quota, reservation and final M06 roll allocation; exact order Phase 01), re-read approval/revision, identity, current occupancy and valid reservations. Canonical application unique; reject changed payload for same operation, return existing authorized outcome on retry.
4. Commit M06 profile/guardian/enrollment/roll/subjects/status/audit/receipt and M10 admission_enrollments + confirmed application + shared outbox together. For verified re-admission reuse ID, preserve original admission_date and existing history. Consume applicable valid reservation atomically. Fail any required write -> rollback, no partial confirmed/student record.
5. After commit, authorized M05 provisioning/activation, separately reported result. Retry same linked account, no plaintext credentials. Print actual confirmed admission only; M04 branding and approved snapshot policy.

### Capacity formula and examples
Reservation-aware physical available = max(0,C−O−R_all), C M12 physical capacity, O M06 effective occupancy, R_all valid unconsumed reservations across sessions for same section/date. Proposed session remaining=max(0,S−A−R_s), S session seat_limit, A applicable canonical confirmed conversions (unreversed canonical confirmed conversions under B-13), R_s valid session reservations. Display both; proposed effective available=min(physical,session remaining). Unknown source=N/A, not unlimited. For C50 O35 R8 physical=7; S20 A12 R_s3 session=5; effective=5. On conversion of one valid own reservation, O36 R7 and A13 R_s2, figures unchanged. If zero general availability but valid own hold, validate that hold and actual quota/physical consistency; do not subtract it twice. An unreserved applicant competes for remaining capacity and cannot consume someone else's hold. All sums rechecked under locks. M03 KPI018 earlier definition distinguishes physical capacity and session limit; reservation-aware display is proposed extension, not silent replacement.
## Decision and finding register
| ID | Topic | Carry-forward |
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

## Acceptance limitations
Draft structural coverage and identified semantic conflicts checked. Exact decisions, executable constraints, full source-to-ID semantic audit, security/concurrency/runtime/visual tests not complete; no claim of parity with fully reviewed M06. Review the separate batch audit and decision register.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 final review overlay — proposed only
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

## R2 page-level traceability
| Page | Name | Function IDs | Control IDs | Output/report IDs | Dialog IDs |
| --- | --- | --- | --- | --- | --- |
| P01 | Admission Applications | ADF-001, ADF-002, ADF-036 | AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-008, AD-FLT-009, AD-FLT-012 | AD-OUT-001, AD-OUT-011, AD-OUT-012, AD-OUT-013, AD-OUT-014, AD-OUT-015 |  |
| P02 | Admission Sessions | ADF-003, ADF-004 | AD-X-001, AD-X-002, AD-X-003, AD-X-004, AD-X-005, AD-FLT-003, AD-FLT-012 | AD-OUT-002 | AD-MD-001 |
| P03 | Session Seat Capacity | ADF-005, ADF-006, ADF-007 | AD-X-006, AD-X-007, AD-FLT-002, AD-FLT-006, AD-FLT-007, AD-FLT-012, AD-A-006, AD-A-007, AD-A-008, AD-A-009 | AD-OUT-003, AD-OUT-016, AD-OUT-017, AD-OUT-018, AD-RPT-003 | AD-MD-002 |
| P04 | Manual Application Editor | ADF-008, ADF-009, ADF-010, ADF-011, ADF-012, ADF-013, ADF-014 | AD-IN-001, AD-IN-002, AD-IN-003, AD-IN-004, AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011, AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016, AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021, AD-IN-022, AD-IN-023, AD-IN-024, AD-IN-025, AD-IN-026, AD-IN-028, AD-IN-029, AD-X-008, AD-X-009, AD-X-010, AD-X-011, AD-NX-001, AD-A-002, AD-A-003, AD-A-006 | AD-OUT-004 | AD-MD-003 |
| P05 | Application Profile & Verification | ADF-014, ADF-015, ADF-016, ADF-017, ADF-023 | AD-IN-029, AD-X-011, AD-X-012, AD-X-015, AD-NX-001, AD-NX-002, AD-FLT-010, AD-A-002, AD-A-004, AD-A-005, AD-A-013 | AD-OUT-005 | AD-MD-003, AD-MD-004 |
| P06 | Identity & Eligibility Review | ADF-018, ADF-019, ADF-020 | AD-X-013, AD-X-014, AD-X-015, AD-NX-001, AD-NX-002, AD-FLT-010, AD-A-005 | AD-OUT-006 | AD-MD-005 |
| P07 | Admission Decision | ADF-021, ADF-022, ADF-023 | AD-IN-030, AD-IN-031, AD-X-015, AD-NX-001, AD-NX-006, AD-FLT-010, AD-A-005, AD-A-013 | AD-OUT-007 | AD-MD-006 |
| P08 | Placement & Conversion | ADF-024, ADF-025, ADF-026, ADF-027, ADF-028, ADF-029, ADF-030 | AD-IN-002, AD-IN-024, AD-IN-025, AD-IN-026, AD-IN-027, AD-X-015, AD-X-016, AD-X-017, AD-X-018, AD-X-019, AD-X-020, AD-NX-001, AD-NX-003, AD-NX-004, AD-FLT-007, AD-FLT-010, AD-A-005, AD-A-006, AD-A-007, AD-A-008, AD-A-009, AD-A-010 | AD-OUT-008, AD-OUT-016, AD-OUT-017, AD-OUT-018 | AD-MD-007, AD-MD-008, AD-MD-009, AD-MD-010 |
| P09 | Confirmed Admission | ADF-031, ADF-032, ADF-033, ADF-034 | AD-X-020, AD-NX-005, AD-NX-006, AD-FLT-010, AD-A-011, AD-A-012 | AD-OUT-009, AD-OUT-015, AD-OUT-019, AD-OUT-020, AD-RPT-004 | AD-MD-011, AD-MD-012, AD-MD-013 |
| P10 | Admission Reports | ADF-034, ADF-035 | AD-X-021, AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-007, AD-FLT-008, AD-FLT-009, AD-FLT-011, AD-FLT-012 | AD-OUT-010, AD-RPT-001, AD-RPT-002, AD-RPT-003, AD-RPT-004 | AD-MD-012 |

## R2 schema extension register — proposed only
| ID | Object | Ownership | Column specification | Enforcement | Decision |
| --- | --- | --- | --- | --- | --- |
| AD-SC-001 | admission_sessions | EXTEND M10/M11 shared | revision BIGINT R default 1; closed_at/finalized_at TIMESTAMPTZ NULL | Status lifecycle, date bounds, same school/year; finalization blocks unresolved states/holds | B-10 |
| AD-SC-002 | admission_code_sequences | NEW shared M10/M11 | last_allocated NUMERIC(36,0) R default 0 | U(school_id); ADM- minimum six digits, max40; atomic; no reuse | B-12 |
| AD-SC-003 | admission_applications | EXTEND shared | revision BIGINT R default 1; admission_date DATE C (required reviewed conversion); preferred_section_id UUID NULL; preferred_group_id UUID NULL; preferred_optional_subject_id UUID NULL | MANUAL medium required at submission; conditional preferences; material edits invalidate review/hold; draft submitted_at NULL until submission (baseline definition change proposed); source immutable | B-12 |
| AD-SC-004 | admission_application_guardians | EXTEND shared | emergency_phone VARCHAR(32) NULL | At most one primary row; exactly one valid primary before approval; M06 student-specific contact mapping | B-12 |
| AD-SC-005 | admission_documents | EXTEND shared | supersedes_document_id UUID NULL; archived_at TIMESTAMPTZ NULL | Same app replacement, no cycle; private; review bound to revision/file | B-12 |
| AD-SC-006 | admission_reviews | NEW shared | application_id UUID R; review_type VARCHAR(30) R; document_id UUID NULL; candidate_student_id UUID NULL; candidate_application_id UUID NULL; decision VARCHAR(30) R; reviewed_revision BIGINT R; input_fingerprint VARCHAR(128) R; reason VARCHAR(1000) C; evidence_file_id UUID NULL; reviewed_by UUID R; reviewed_at TIMESTAMPTZ R | Append-only per exact app revision; same-school refs; document same app; match not auto merge; current valid review required | B-12 |
| AD-SC-007 | admission_placement_plans | NEW shared | application_id UUID R; reviewed_revision BIGINT R; class_section_id UUID R; optional_class_subject_id UUID NULL; roll_mode VARCHAR(12) R; proposed_roll INTEGER NULL; effective_from DATE R; admission_date DATE R; fingerprint VARCHAR(128) R; reviewed_by UUID R; reviewed_at TIMESTAMPTZ R | U(application_id,reviewed_revision,fingerprint); valid M12 context; approved exact revision; provisional only; no duplicate enrollment | B-11/B-12 |
| AD-SC-008 | admission_seat_reservations | NEW shared | application_id UUID R; session_id UUID R; class_section_id UUID R; placement_plan_id UUID R; reviewed_revision BIGINT R; status VARCHAR(20) R default held; expires_at TIMESTAMPTZ R; consumed_at/released_at TIMESTAMPTZ NULL | At most one stored held row per application; expired row marked before replacement; live expiry DB clock; session/plan/year match; quota/capacity guard; consumed once | B-11 |
| AD-SC-009 | admission_decisions | EXTEND shared | reviewed_revision BIGINT R; operation_reference UUID R; prior_decision_id UUID NULL; reason_code VARCHAR(40) NULL | Append-only; U(school_id,operation_reference); same app predecessor; actor/revision; reversal authorization; no raw sensitive payload | B-10/B-12/B-13 |
| AD-SC-010 | admission_enrollments | EXTEND shared | confirmed_at TIMESTAMPTZ R; reviewed_revision BIGINT R; placement_plan_id UUID R; request_fingerprint VARCHAR(128) R; reversed_at TIMESTAMPTZ NULL; reversal_reference UUID NULL; confirmation_snapshot JSONB R protected | U(application_id), U(enrollment_id); immutable original link, snapshot and fingerprint; valid reversal evidence; quota uses unreversed original placement; historical roll retained | B-13 |

## R2 register reconciliation
| Register | R1 | R2 |
| --- | --- | --- |
| Functions | 36 | 36 |
| Pages | 10 | 10 |
| Sections | 54 | 54 |
| Dialogs | 12 | 13 |
| Input/control IDs | 77 | 83 |
| Output/report IDs | 24 | 24 |
| Business rule IDs | 36 | 57 |
| Planned module scenarios | 150 | 171 |

First nine R2 documents are the detailed proposed normative set after acceptance, not current approved specifications. R2 schema groups contain candidate constraints, not executable DDL. Further permission, calendar/default, media and concurrency verification gates remain. No runtime or visual tests; no GitHub push.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
