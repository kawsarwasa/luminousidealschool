# M11-10 — Final Specification V1.0 | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Final review status and counts
| Register | Count |
| --- | --- |
| functions | 28 |
| pages | 8 |
| sections | 36 |
| dialogs | 9 |
| inputs | 41 |
| outputs | 18 |
| rules | 34 |
| contracts | 9 |
| db_objects | 15 |
| event_rows | 4 |
| decisions | 6 |
| planned_tests | 62 |

## Scope / ownership
Public admission form, private attachments, secure application tracking and office processing through the same M10 canonical workflow. No new student master, payments, SMS, guardian portal or public decision mutation.

M11 delegates admission state, identity, seat, placement and conversion to M10/M06, reads M12 academic context, M04 configuration and M01/M02 published projection. Because M12 is drafted in the same batch, use M12 contract as proposed, not approved. M25 student portal is downstream only. Public workflow is not permitted until security/media/recovery policy configured and tested.

## Normative component documents
| Step | File |
| --- | --- |
| 1 | [01_Function_List.md](01_Function_List.md) |
| 2 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| 3 | [03_Page_Structure.md](03_Page_Structure.md) |
| 4 | [04_Input_Specification.md](04_Input_Specification.md) |
| 5 | [05_Output_Specification.md](05_Output_Specification.md) |
| 6 | [06_Business_Rules.md](06_Business_Rules.md) |
| 7 | [07_Module_Integration.md](07_Module_Integration.md) |
| 8 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| 9 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Function-to-page and field/output map
| Page ID | Title | Proposed route | Actor | Purpose | Functions | Inputs | Outputs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OA-P01 | Admission landing | /admission/ | Public | Read approved public session and class choices only | OA-F-001, OA-F-002, OA-F-003 | OA-IN-001 | OA-OUT-001, OA-OUT-002 |
| OA-P02 | Online application | /admission/apply/ | Public | Submit a complete application snapshot to M10 | OA-F-004, OA-F-005, OA-F-006, OA-F-007, OA-F-008, OA-F-009, OA-F-010, OA-F-011 | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-040 | OA-OUT-003, OA-OUT-004 |
| OA-P03 | Submission receipt | /admission/receipt/ | Applicant session | One-time receipt and tracking credential delivery | OA-F-012, OA-F-013 | OA-IN-025, OA-IN-026, OA-IN-040, OA-IN-041 | OA-OUT-005, OA-OUT-006 |
| OA-P04 | Secure tracking | /admission/track/ | Public / verified applicant | Authenticate with reference plus secret; display only own allowlisted status | OA-F-014, OA-F-015, OA-F-016 | OA-IN-025, OA-IN-026 | OA-OUT-007 |
| OA-P05 | Correction submission | /admission/correct/ | Verified applicant | Submit replacement data only when authorized for current revision | OA-F-017, OA-F-018, OA-F-019 | OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-028, OA-IN-029 | OA-OUT-008 |
| OA-P06 | Online application queue | /admin/admission/applications/?source=ONLINE | M05 authorized office | Reuse M10 list, review and decision routes; no parallel workflow | OA-F-020, OA-F-021, OA-F-022, OA-F-023, OA-F-024 | OA-IN-028, OA-IN-030, OA-IN-031, OA-IN-032, OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-040, OA-IN-041 | OA-OUT-009, OA-OUT-010, OA-OUT-011, OA-OUT-012 |
| OA-P07 | Tracking administration | /admin/admission/tracking/ | M05 authorized office | Manage credential revocation/reissue after identity verification | OA-F-025, OA-F-026 | OA-IN-025, OA-IN-027, OA-IN-032 | OA-OUT-013, OA-OUT-014 |
| OA-P08 | Online admission reports | /admin/admission/reports/?source=ONLINE | Authorized reporting role | Reuse M10 reporting service with explicit online scope | OA-F-027, OA-F-028 | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-039 | OA-OUT-015, OA-OUT-016, OA-OUT-017, OA-OUT-018 |

## Lifecycle and transaction
Session: reuse B-10 draft→open→closed→finalized; cancelled only by B-10 explicit conditions. Public submit requires open + valid date. Application: reuse M10 canonical states and allowed transitions; public view is a projection, not a second lifecycle. Correction is allowed only from an explicit office return/current-revision context. Submitted/selected/approved are not admitted; confirmed link alone (unless reversed) supplies admitted outcome. Tracking credential: issued/valid (derived from expiry and revoke timestamps) → expired or revoked; replacement new token, not un-revoke. No separate student portal access.

Submit: trusted school/session context → public request/resource validation → stage private media → canonical operation lock and session validation → M10 application sequence + snapshot + declaration evidence + token hash + safe audit/outbox in a single DB transaction. Media promotion must be idempotent and protected; orphan cleanup does not delete committed media. Public secret is returned once after commit; lost response requires verified recovery, not automatic plaintext replay. Correction: verified session → application lock/current revision → check permitted fields → atomically replace snapshot references, increment revision and invalidate affected reviews/hold; follow B-11 order before section/quota/reservation locks. Tracking: validate hash, expiration and revocation, issue scoped protected session; no app data before authentication. Reissue: office security guard → application → token rows; revoke old credential and sessions atomically before issuing new secret. Office conversion/reversal delegate B-10–B-14; M06 owns enrollment and roll; M05 provisioning separate. No applicant can call approval or conversion endpoint.

## Business decisions awaiting owner review
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| OA-D01 | Tracking credential and safe status | Use opaque >=128-bit CSPRNG secret, hash unique; one-time display; reference+secret via POST, no URL; verified short session with no-store | Token column exists in Master; TTL and session mechanism are proposed not statutory | Approve design; cryptographic implementation, brute-force controls in Phase01/05 |
| OA-D02 | Expiry and recovery | Propose expiry no later than session finalization plus explicitly approved recovery window; if no configured expiry policy, do not enable public tracking. Reissue only after verified office identity and audit; old sessions invalidated | Avoid inventing institutional retention or fixed credential duration | Institution determines duration and verification evidence before public release |
| OA-D03 | Public form resource controls | Server-side rate policy for submit/track/upload per trusted request context; private quarantined files, allowed types and explicit size limits; reuse approved shared staging policy | No arbitrary file size, no public document URL | Confirm size/rate/retention values before implementation |
| OA-D04 | Tracking status and correction | Whitelist public status vocabulary mapped to canonical M10 states; only approved current-revision correction fields; no public decision mutation | M10 lifecycle authoritative; public copy school-approved | Copy and exact recovery/correction permission in STEP00.07 |
| OA-D05 | Declaration evidence | Persist M02 publication/version reference, accepted time and application revision in proposed shared evidence object; require new declaration when material changes | Master requires boolean, evidence extension proposed | STEP00.06 normalize against shared audit before adding table |
| OA-D06 | Selection handling | Record/import only authorized school-supplied results, preview errors and require authorized apply; no automated selection procedure invented | Selection procedure school-specific; M10 canonical transitions | Owner/school specifies policy and atomicity before Phase05 |

## Integration summary
| Contract ID | Source/consumer | Existing contract or proposal | Minimum payload | Enforcement | Output context | Failure/ownership |
| --- | --- | --- | --- | --- | --- | --- |
| OA-INT-001 | M01/M02 | Read published admission projection | Only approved publication revision, session link, class/medium labels | Public whitelist and effective window; no private source data | OA public availability, published instruction | No write to CMS outside approved service |
| OA-INT-002 | M04 | SC-INT-002/003/008/010 | Year/medium/context/template/timezone | Validate local date with school timezone; historical labels retained | Form and receipts | Missing config => unavailable |
| OA-INT-003 | M05 | Current grant/approval/security context | Actor, school, action, object, scope, auth revision | Current permission on each office action/export; security guard before workflow locks | Office queue, tracking admin | No duplicate role store |
| OA-INT-004 | M10 | AD-INT-005, canonical application/decision/placement/hold workflow | Session, ONLINE source, normalized snapshot, revision, operation key/fingerprint | Same ADM sequence, tables, B-10–B-14 lock order; M11 delegates shared writes | All office workflow outcomes | Idempotent retry, changed payload conflict |
| OA-INT-005 | M06 | ST-INT-003/004/005/006/007/009/010/016/018 | Reviewed identity/guardian, approved placement, canonical conversion ref | Only M06 creates permanent student/enrollment/roll; M05 account separate | Actual conversion outcome | Rollback shared conversion |
| OA-INT-006 | M12 | ST-INT-005 via canonical academic service | Year/class/section/medium/group/shift/subject/capacity | Reject invalid or archived new placement; capacity rechecked under shared locks | Class choices and capacity | Missing source not unlimited |
| OA-INT-007 | M03 | DASH-INT-010 / DASH-INT-009; DASH-KPI-018 | Application/session/source/date/status/confirmation safe references | Same shared data, source-filter only; no double count; KPI018 physical vacancy unchanged | Status report, dashboard refresh | No new KPI without amendment |
| OA-INT-008 | M25 | M06/M05 own profile context | Confirmed student and actual authorized account link | Applicant token never authorizes portal; no student access prior to confirmation/eligibility | Conversion follow-up | Deny unauthorized access |
| OA-INT-009 | Shared media / outbox | ST-INT-016/018, B-16 | Opaque file refs, audit/event/operation ref | Private storage, no sensitive payload, after-commit delivery | Upload, token and workflow outcomes | Rollback no committed event |

## Database objects / schema decisions
| DB ID | Table or logical object | Status / owner | Columns (R required/O nullable/C conditional) | Constraints / enforcement | Source / decision |
| --- | --- | --- | --- | --- | --- |
| OA-DB-001 | admission_sessions | M10 shared, reuse | academic_year_id UUID FK R; title VARCHAR160 R; start_date DATE R; end_date DATE R; status VARCHAR20 R default draft; R3 revision/closed_at/finalized_at | Master U(year,title), end>=start; B-10 | M10-08 AD-SC-001, R3 |
| OA-DB-002 | admission_class_capacity | M10 shared, reuse | session_id UUID FK R; class_section_id UUID FK R; seat_limit INTEGER R | U(session,class_section); >=0; same year; canonical quota lock | M10-08 / B-11 |
| OA-DB-003 | admission_applications | M10 shared, reuse | application_no VARCHAR40 R; session_id UUID FK R; source VARCHAR12 R; applied_class_id UUID FK R; medium_id UUID FK C; shift_id UUID FK C; status VARCHAR30 R; submitted_at TIMESTAMPTZ; declaration_accepted BOOL R default false; existing_student_id UUID FK C; R3 revision/placement preferences/admission_date | U(school,application_no); ONLINE immutable; R3 draft/submitted definitions; shared revision | AD-SC-003 / B-12 |
| OA-DB-004 | admission_application_profiles | M10 shared, reuse | application_id UUID FK R; name_bn/name_en VARCHAR200 R; dob DATE R; birth_registration_no VARCHAR32 O; gender VARCHAR20 R; blood_group VARCHAR8 O; religion VARCHAR60 O; photo_id UUID FK O; present_address TEXT R; permanent_address TEXT O; previous_school VARCHAR200 O | U(application_id); complete reviewed snapshot, private | M10-08 B-12 |
| OA-DB-005 | admission_application_guardians | M10 shared, reuse | application_id UUID FK R; name VARCHAR200 R; relationship VARCHAR30 R; phone VARCHAR32 C; occupation VARCHAR120 O; is_primary BOOL R false; is_emergency_contact BOOL R false; R3 emergency_phone | One explicit primary; primary phone required; private | AD-SC-004 |
| OA-DB-006 | admission_documents | M10 shared, reuse | application_id UUID FK R; file_id UUID FK R; document_type VARCHAR40 R; R3 supersedes_document_id/archived_at | Private, current-revision evidence; no cycles | AD-SC-005 |
| OA-DB-007 | admission_decisions | M10 shared, reuse | application_id UUID FK R; decision VARCHAR30 R; decided_by UUID FK R; decided_at TIMESTAMPTZ R; remarks TEXT O; R3 reviewed_revision,operation_reference,prior_decision_id,reason_code | Append-only valid transitions and unique operation | AD-SC-009 |
| OA-DB-008 | admission_enrollments | M10/M06 shared, reuse | application_id/student_id/enrollment_id UUID FK R; R3 confirmed_at,reviewed_revision,placement_plan_id,request_fingerprint,reversed_at,reversal_reference,confirmation_snapshot | U(application_id), U(enrollment_id); original link retained; reversal B-13 | AD-SC-010 |
| OA-DB-009 | admission_code_sequences | M10 R3 shared, reuse | last_allocated NUMERIC(36,0) R default 0 | U(school_id); ADM sequence; atomic | AD-SC-002 |
| OA-DB-010 | admission_reviews | M10 R3 shared, reuse | application_id UUID FK R; review_type VARCHAR30 R; document_id/candidate_student_id/candidate_application_id UUID FK O; decision VARCHAR30 R; reviewed_revision BIGINT R; input_fingerprint VARCHAR128 R; reason VARCHAR1000 C; evidence_file_id UUID FK O; reviewed_by UUID FK R; reviewed_at TIMESTAMPTZ R | Append only; exact reviewed revision | AD-SC-006 |
| OA-DB-011 | admission_placement_plans | M10 R3 shared, reuse | application_id UUID FK R; reviewed_revision BIGINT R; class_section_id UUID FK R; optional_class_subject_id UUID FK O; roll_mode VARCHAR12 R; proposed_roll INTEGER O; effective_from/admission_date DATE R; fingerprint VARCHAR128 R; reviewed_by UUID FK R; reviewed_at TIMESTAMPTZ R | U(app,revision,fingerprint); exact target context | AD-SC-007 |
| OA-DB-012 | admission_seat_reservations | M10 R3 shared, reuse | application_id/session_id/class_section_id/placement_plan_id UUID FK R; reviewed_revision BIGINT R; status VARCHAR20 R default held; expires_at TIMESTAMPTZ R; consumed_at/released_at TIMESTAMPTZ O | At most one held row/app; expiry DB clock, consume once | AD-SC-008 |
| OA-DB-013 | admission_tracking_tokens | M11 baseline master, new in Phase05 only | application_id UUID FK R; token_hash VARCHAR128 R; expires_at TIMESTAMPTZ R; revoked_at TIMESTAMPTZ O | U(token_hash); same school/app; revoke/expire under application lock | Master lines1601–1612; OA-D01/D02 |
| OA-DB-014 | admission_public_submission_evidence | Proposed shared extension, not approved | application_id UUID FK R; application_revision BIGINT R; declaration_version_ref VARCHAR80 R; accepted_at TIMESTAMPTZ R; request_fingerprint VARCHAR128 R; operation_reference UUID R | U(app,revision); unique operation; append only; normalize against existing audit/receipt first | OA-D05, STEP00.06 |
| OA-DB-015 | media_files / approved shared audit/outbox/receipts | Existing shared service references, no new table | Use exact approved private file/operation/audit/event contracts; token session store/revision is implementation design pending | No raw token, private URL or sensitive data in events; no source duplication | M05/M06/B-16 |

## Planned function acceptance fixtures
| Test ID | Function ID | Scenario | Expected | Execution status |
| --- | --- | --- | --- | --- |
| OA-FT-001 | OA-F-001 | Read open public session | No draft/finalized session appears as accepting applications | Planned; not executed |
| OA-FT-002 | OA-F-002 | Resolve valid class choices | Archived class not selectable; missing dependency not unlimited | Planned; not executed |
| OA-FT-003 | OA-F-003 | Show approved application instructions | Unpublished instructions never exposed | Planned; not executed |
| OA-FT-004 | OA-F-004 | Validate applicant identity | Invalid DOB or missing required name rejected | Planned; not executed |
| OA-FT-005 | OA-F-005 | Validate guardian and address | Missing primary contact rejected | Planned; not executed |
| OA-FT-006 | OA-F-006 | Stage photo privately | Invalid or cross-session file denied | Planned; not executed |
| OA-FT-007 | OA-F-007 | Stage supporting documents privately | Upload cannot mark a document verified | Planned; not executed |
| OA-FT-008 | OA-F-008 | Review application and declaration | Unchecked declaration rejects submission | Planned; not executed |
| OA-FT-009 | OA-F-009 | Submit atomic online application | Rollback leaves no committed application or usable credential | Planned; not executed |
| OA-FT-010 | OA-F-010 | Prevent duplicate submission on retry | Two requests with same key create one app | Planned; not executed |
| OA-FT-011 | OA-F-011 | Flag potential duplicates for office | Matching phone never auto merges | Planned; not executed |
| OA-FT-012 | OA-F-012 | Issue initial tracking credential | Database and logs contain no raw secret | Planned; not executed |
| OA-FT-013 | OA-F-013 | Generate public receipt | No student code or enrolled label before conversion | Planned; not executed |
| OA-FT-014 | OA-F-014 | Verify tracking credential | Wrong or expired credential fails with generic response | Planned; not executed |
| OA-FT-015 | OA-F-015 | Render safe status | Applicant cannot enumerate other applications | Planned; not executed |
| OA-FT-016 | OA-F-016 | End tracking session | Back button does not expose confidential data | Planned; not executed |
| OA-FT-017 | OA-F-017 | Display correction request | Stale request is not editable | Planned; not executed |
| OA-FT-018 | OA-F-018 | Submit correction snapshot | Verified replacement document is unverified | Planned; not executed |
| OA-FT-019 | OA-F-019 | Resubmit for office review | Applicant cannot change decision or seat allocation | Planned; not executed |
| OA-FT-020 | OA-F-020 | Find online applications | Manual records excluded from filtered queue | Planned; not executed |
| OA-FT-021 | OA-F-021 | Review and verify application | Upload alone never verifies | Planned; not executed |
| OA-FT-022 | OA-F-022 | Record applicable selection result | Invalid reference causes safe row rejection or approved atomic batch policy | Planned; not executed |
| OA-FT-023 | OA-F-023 | Manage waiting list and decisions | Selected is not enrolled | Planned; not executed |
| OA-FT-024 | OA-F-024 | Convert approved application | Concurrent last seat: one commit | Planned; not executed |
| OA-FT-025 | OA-F-025 | Revoke tracking credential | Revoked token cannot track | Planned; not executed |
| OA-FT-026 | OA-F-026 | Reissue tracking credential | Old token fails; no plaintext credential logs | Planned; not executed |
| OA-FT-027 | OA-F-027 | Generate online admission status report | Count distinct applications, not joins to documents | Planned; not executed |
| OA-FT-028 | OA-F-028 | Export authorized report | Unauthorized export and direct URL denied | Planned; not executed |

## Planned rule acceptance fixtures
| Test ID | Rule ID | Scenario | Expected | Execution status |
| --- | --- | --- | --- | --- |
| OA-T-001 | OA-BR-001 | Closed or expired session with browser form open | Reject submission; no app created | Planned; not executed |
| OA-T-002 | OA-BR-002 | Closed but valid approved existing app | Delegate M10 conversion; no new public app | Planned; not executed |
| OA-T-003 | OA-BR-003 | Finalized session request | Reject; preserve history | Planned; not executed |
| OA-T-004 | OA-BR-004 | Client sends MANUAL or another school | Ignore/reject tampered source/context; no wrong school writes | Planned; not executed |
| OA-T-005 | OA-BR-005 | Missing primary guardian or required document | Reject; no partial committed snapshot | Planned; not executed |
| OA-T-006 | OA-BR-006 | Two primary flags | Reject before approval; no silent preference | Planned; not executed |
| OA-T-007 | OA-BR-007 | Uploaded file exists, no office review | Unverified status remains | Planned; not executed |
| OA-T-008 | OA-BR-008 | Replace file after review | Prior review cannot authorize conversion | Planned; not executed |
| OA-T-009 | OA-BR-009 | Same birth number or shared phone | Flag as allowed, public response generic | Planned; not executed |
| OA-T-010 | OA-BR-010 | Open session and application submitted | Receipt says application only | Planned; not executed |
| OA-T-011 | OA-BR-011 | Expired own hold at confirmation | No entitlement; recheck live free seats | Planned; not executed |
| OA-T-012 | OA-BR-012 | Same operation and fingerprint twice | One admission_enrollments link | Planned; not executed |
| OA-T-013 | OA-BR-013 | Confirmed app reversed then retry | Reject new conversion; retain original roll/history | Planned; not executed |
| OA-T-014 | OA-BR-014 | C=50,O=35,R=8,S=20,A=12,Rs=3 | Physical15, aware7, quota5, effective5 | Planned; not executed |
| OA-T-015 | OA-BR-015 | Expiry and conversion concurrent | No reversed order; correct one outcome; runtime test pending | Planned; not executed |
| OA-T-016 | OA-BR-016 | Inspect issued receipt and token storage | One-time protected secret; no plaintext in durable DB/log | Planned; not executed |
| OA-T-017 | OA-BR-017 | Request with valid ADM reference but no secret | Generic denied response | Planned; not executed |
| OA-T-018 | OA-BR-018 | Unknown app vs expired token | Same safe response class, no existence leak | Planned; not executed |
| OA-T-019 | OA-BR-019 | Use another school token or expired token | Denied, no status payload | Planned; not executed |
| OA-T-020 | OA-BR-020 | Old token after reissue | Cannot authenticate; one replacement secret | Planned; not executed |
| OA-T-021 | OA-BR-021 | Caller supplies shared phone | No automatic reissue | Planned; not executed |
| OA-T-022 | OA-BR-022 | Burst requests / oversized payload | Controlled throttling; no unlimited upload | Planned; not executed |
| OA-T-023 | OA-BR-023 | Reuse another applicant staged object | Denied; no private URL leak | Planned; not executed |
| OA-T-024 | OA-BR-024 | Cleanup after commit | Committed attachment retained; orphan staging only cleaned | Planned; not executed |
| OA-T-025 | OA-BR-025 | Office review contains private duplicate candidate | Public response omits candidate/evidence | Planned; not executed |
| OA-T-026 | OA-BR-026 | Applicant submits decision=approved | Reject; no direct state escalation | Planned; not executed |
| OA-T-027 | OA-BR-027 | Declaration updated after form opened | Reject stale declaration; redisplay approved revision | Planned; not executed |
| OA-T-028 | OA-BR-028 | Network loss after commit | Return authorized safe receipt recovery; office reissue if credential lost | Planned; not executed |
| OA-T-029 | OA-BR-029 | Duplicate reference in import | Reject duplicate preview; no silent overwrite | Planned; not executed |
| OA-T-030 | OA-BR-030 | Review permission revoked after preview | Deny; no decision or audit success event | Planned; not executed |
| OA-T-031 | OA-BR-031 | Token used at portal | Denied by M05 | Planned; not executed |
| OA-T-032 | OA-BR-032 | Grant revoked after generation | Download denied | Planned; not executed |
| OA-T-033 | OA-BR-033 | Inspect event payload | Only safe reference/context; sensitive data absent | Planned; not executed |
| OA-T-034 | OA-BR-034 | Injected failure during submission | No committed app/credential/event; orphan staged file cleaned later | Planned; not executed |

## Carry-forward findings
- Explicit section and dialog mapping is present below; its semantic completeness, permission action matrix, endpoint schemas, database column and constraint normalization, and independent parity with M06 remain to be verified. Page-level mappings and explicit functional registers are included; no claim that they reach full M06 depth.
- Reconcile proposed decisions with institution-specific policy and STEP00.06/00.07 before implementation. No automatic approval of proposed new schema or status vocabulary.
- Original CSS and browser-computed style verification deferred to approved implementation. Runtime/concurrency/security/load tests are planned, not executed.
- GitHub checkpoint for owner-accepted M07–M10 remains blocked; M11–M13 prepared locally under later owner request, not canonical accepted repo baseline. Do not mark STEP00.03 complete until owner acceptance and verified docs-only push.

## Controlling P05 correction field mapping
OA-P05 additionally reuses OA-IN-005–021 only where explicitly authorized by the exact current-revision correction request; all other existing values remain server-controlled. The section and dialog mappings in the following supplemental register control older page-only maps.

## R1 supplemental explicit section/dialog placement — controlling mapping
| Section ID | Section | Input/control IDs | Output IDs |
| --- | --- | --- | --- |
| OA-P01-S01 | Announcement | — | OA-OUT-002 |
| OA-P01-S02 | session window | OA-IN-001 | OA-OUT-001 |
| OA-P01-S03 | eligibility notice | — | OA-OUT-002 |
| OA-P01-S04 | available application actions | — | OA-OUT-001 |
| OA-P02-S01 | Session & requested class | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-040 | — |
| OA-P02-S02 | student identity | OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-013 | — |
| OA-P02-S03 | primary guardian | OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019 | — |
| OA-P02-S04 | address | OA-IN-011, OA-IN-012 | — |
| OA-P02-S05 | documents | OA-IN-020, OA-IN-021 | OA-OUT-004 |
| OA-P02-S06 | declaration | OA-IN-022, OA-IN-023 | — |
| OA-P02-S07 | submit review | OA-IN-024 | OA-OUT-003 |
| OA-P03-S01 | Reference | OA-IN-025 | OA-OUT-005 |
| OA-P03-S02 | submitted time | OA-IN-040, OA-IN-041 | OA-OUT-005 |
| OA-P03-S03 | credential display | OA-IN-026 | OA-OUT-006 |
| OA-P03-S04 | save/print guidance | — | OA-OUT-005 |
| OA-P04-S01 | Tracking form | OA-IN-025, OA-IN-026 | — |
| OA-P04-S02 | verified status | — | OA-OUT-007 |
| OA-P04-S03 | correction instruction | — | OA-OUT-007 |
| OA-P04-S04 | safe error | — | OA-OUT-007 |
| OA-P05-S01 | Requested changes | OA-IN-028, OA-IN-029 | OA-OUT-008 |
| OA-P05-S02 | allowed fields | OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019 | OA-OUT-008 |
| OA-P05-S03 | replacement files | OA-IN-010, OA-IN-020, OA-IN-021 | OA-OUT-008 |
| OA-P05-S04 | declaration | OA-IN-022, OA-IN-023 | — |
| OA-P05-S05 | preview | OA-IN-024 | OA-OUT-008 |
| OA-P06-S01 | Source filter | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-040 | OA-OUT-009 |
| OA-P06-S02 | queue | OA-IN-041 | OA-OUT-009 |
| OA-P06-S03 | review links | OA-IN-028, OA-IN-032 | OA-OUT-010, OA-OUT-012 |
| OA-P06-S04 | selection result controls | OA-IN-030, OA-IN-031 | OA-OUT-011 |
| OA-P07-S01 | Application lookup | OA-IN-025 | OA-OUT-013 |
| OA-P07-S02 | token metadata | OA-IN-027 | OA-OUT-013 |
| OA-P07-S03 | identity review | OA-IN-032 | OA-OUT-014 |
| OA-P07-S04 | revoke/reissue | — | OA-OUT-014 |
| OA-P08-S01 | Filters | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038 | — |
| OA-P08-S02 | status summaries | — | OA-OUT-015, OA-OUT-018 |
| OA-P08-S03 | rows | — | OA-OUT-016, OA-OUT-017 |
| OA-P08-S04 | authorized exports | OA-IN-039 | OA-OUT-016, OA-OUT-017 |

| Dialog ID | Page | Dialog | Applicable input IDs | Applicable output IDs |
| --- | --- | --- | --- | --- |
| OA-DLG-01 | OA-P02 | Review submission | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-040 | OA-OUT-003 |
| OA-DLG-02 | OA-P02 | Upload failure | OA-IN-010, OA-IN-020, OA-IN-021 | OA-OUT-004 |
| OA-DLG-03 | OA-P03 | Confirm saved credential | OA-IN-025, OA-IN-026 | OA-OUT-005, OA-OUT-006 |
| OA-DLG-04 | OA-P04 | End tracking session | — | OA-OUT-007 |
| OA-DLG-05 | OA-P05 | Confirm correction | OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-028, OA-IN-029 | OA-OUT-008 |
| OA-DLG-06 | OA-P06 | Selection import preview | OA-IN-028, OA-IN-030, OA-IN-031, OA-IN-032 | OA-OUT-011 |
| OA-DLG-07 | OA-P07 | Reissue | OA-IN-025, OA-IN-027, OA-IN-032 | OA-OUT-014 |
| OA-DLG-08 | OA-P07 | Revoke | OA-IN-025, OA-IN-032 | OA-OUT-014 |
| OA-DLG-09 | OA-P08 | Export confirmation | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-039 | OA-OUT-016, OA-OUT-017 |

Server-owned inputs shown here are display/context or request guards, not editable form fields. Empty mappings are navigation/text/actions only. Dialog cancellation never commits. Conditional subset and permission rules in Step04/06 apply. Exact physical screen/DOM layout and browser visual verification remain pending.


## R2 consolidation and acceptance gate

Verified predecessor: [M07–M10 checkpoint](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). The 19 decisions across this batch remain owner-review candidates, including explicitly deferred institutional parameters. Read 02 candidate action matrix, 06 R2 decision enforcement, 07 typed operation contracts, 08 database clarification, and 09 state/regression acceptance as the controlling R2 supplements. No physical schema, API or implementation approval implied.

| Decision | Topic | Controlling proposed enforcement | Function refs | Acceptance / pending policy |
| --- | --- | --- | --- | --- |
| OA-D01 | Credential proof | Reference+secret POST; compare stored hash in constant time; generic failure; no credential in URL, analytics, receipt export or audit. Session scoped to application and credential generation; revoke invalidates session immediately. | OA-F-012/014/015/016 | Wrong reference, wrong token, expired and revoked each return indistinguishable public denial; no PII in response. |
| OA-D02 | Expiry / reissue | No configured recovery/expiry policy = disable public tracking. Reissue by an authorized office user after recorded identity evidence; new secret once, invalidate old credential/session atomically. Lost submission response recovers reference only; no replay of secret. | OA-F-010/025/026 | Two concurrent reissues serialize; only most recent valid token works. Exact durations and verification evidence remain school policy. |
| OA-D03 | Resource guard | Require configured per-context submit/track/upload limits, document type/size whitelist, scan and quarantine. Never trust forwarded IP from untrusted proxy. Staged media scoped to session+purpose; cleanup checks durable references. | OA-F-006/007/009/014 | Oversize/wrong MIME/staging from another session denied; scan unavailable does not mark file safe. Thresholds and retention at implementation gate. |
| OA-D04 | Public status and revision | Public projection is allowlisted state, application reference and permitted correction instructions only; no other applicant, internal decision notes, marks or identity match. Correction requires unexpired scoped tracking session, current review+revision, explicit field mask and allowed M10 state. | OA-F-015/017/018/019 | Send extra placement or decision field: reject entire mutation. Stale correction after office review: conflict. Public copy separately approved. |
| OA-D05 | Declaration evidence | Bind exact M02 published declaration/version, normalized application fingerprint and revision; accept true explicitly. Reuse existing immutable operation/audit evidence if sufficient, otherwise proposed evidence object. Reaccept if material content changes. | OA-F-008/009/018 | Declaration changes between preview and submit: require fresh acknowledgement. No new physical table approved until dictionary review. |
| OA-D06 | Selection input | Import only school-provided decision evidence under M05 permission; validate source, unique canonical reference, state, revision and decision mapping; preview before apply, proposed atomic batch, no automated lottery. | OA-F-022/023 | Duplicate/conflicting rows or stale revision reject apply and report row errors. Institutional selection method remains outside design assumptions. |
