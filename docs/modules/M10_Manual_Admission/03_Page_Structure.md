# M10-03 — Page Structure & Filter Applicability

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Section register
| Section ID | Page | Section | Layout intent | Guard |
| --- | --- | --- | --- | --- |
| AD-P01-S01 | P01 | Header/actions | Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters. | Current scope and valid context; exact placement in page traceability below |
| AD-P01-S02 | P01 | Status summary | Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters. | Current scope and valid context; exact placement in page traceability below |
| AD-P01-S03 | P01 | Session/source/context filters | Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters. | Current scope and valid context; exact placement in page traceability below |
| AD-P01-S04 | P01 | Application table | Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters. | Current scope and valid context; exact placement in page traceability below |
| AD-P01-S05 | P01 | Row actions | Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters. | Current scope and valid context; exact placement in page traceability below |
| AD-P01-S06 | P01 | Pagination | Total/pending/approved-unconfirmed/rejected/confirmed distinct counts, session/source filters. | Current scope and valid context; exact placement in page traceability below |
| AD-P02-S01 | P02 | Year context | Session timeline and lifecycle actions with year/date context. | Current scope and valid context; exact placement in page traceability below |
| AD-P02-S02 | P02 | Session list | Session timeline and lifecycle actions with year/date context. | Current scope and valid context; exact placement in page traceability below |
| AD-P02-S03 | P02 | Session editor | Session timeline and lifecycle actions with year/date context. | Current scope and valid context; exact placement in page traceability below |
| AD-P02-S04 | P02 | Lifecycle/impact | Session timeline and lifecycle actions with year/date context. | Current scope and valid context; exact placement in page traceability below |
| AD-P02-S05 | P02 | Actions | Session timeline and lifecycle actions with year/date context. | Current scope and valid context; exact placement in page traceability below |
| AD-P03-S01 | P03 | Session context | Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero. | Current scope and valid context; exact placement in page traceability below |
| AD-P03-S02 | P03 | Academic combination | Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero. | Current scope and valid context; exact placement in page traceability below |
| AD-P03-S03 | P03 | Session quota | Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero. | Current scope and valid context; exact placement in page traceability below |
| AD-P03-S04 | P03 | Physical occupancy/reservations | Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero. | Current scope and valid context; exact placement in page traceability below |
| AD-P03-S05 | P03 | Availability/impact | Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero. | Current scope and valid context; exact placement in page traceability below |
| AD-P03-S06 | P03 | Actions | Physical capacity, occupied, all reservations and session limit/confirmed/session reservations shown separately; N/A not zero. | Current scope and valid context; exact placement in page traceability below |
| AD-P04-S01 | P04 | Session/reference | Personal and guardian snapshot, conditional academic preferences, private upload, save application not student. | Current scope and valid context; exact placement in page traceability below |
| AD-P04-S02 | P04 | Personal information | Personal and guardian snapshot, conditional academic preferences, private upload, save application not student. | Current scope and valid context; exact placement in page traceability below |
| AD-P04-S03 | P04 | Guardian/parents | Personal and guardian snapshot, conditional academic preferences, private upload, save application not student. | Current scope and valid context; exact placement in page traceability below |
| AD-P04-S04 | P04 | Applied academic context | Personal and guardian snapshot, conditional academic preferences, private upload, save application not student. | Current scope and valid context; exact placement in page traceability below |
| AD-P04-S05 | P04 | Documents | Personal and guardian snapshot, conditional academic preferences, private upload, save application not student. | Current scope and valid context; exact placement in page traceability below |
| AD-P04-S06 | P04 | Validation/save | Personal and guardian snapshot, conditional academic preferences, private upload, save application not student. | Current scope and valid context; exact placement in page traceability below |
| AD-P05-S01 | P05 | Application identity/status | Application ID/status, review checklist and document verification state, no raw URLs. | Current scope and valid context; exact placement in page traceability below |
| AD-P05-S02 | P05 | Snapshot | Application ID/status, review checklist and document verification state, no raw URLs. | Current scope and valid context; exact placement in page traceability below |
| AD-P05-S03 | P05 | Documents and verification | Application ID/status, review checklist and document verification state, no raw URLs. | Current scope and valid context; exact placement in page traceability below |
| AD-P05-S04 | P05 | Completeness | Application ID/status, review checklist and document verification state, no raw URLs. | Current scope and valid context; exact placement in page traceability below |
| AD-P05-S05 | P05 | Decision history/actions | Application ID/status, review checklist and document verification state, no raw URLs. | Current scope and valid context; exact placement in page traceability below |
| AD-P06-S01 | P06 | Application context | Protected comparison of proposed identity and authorized matches; reuse/correction/rejection only, no auto merge. | Current scope and valid context; exact placement in page traceability below |
| AD-P06-S02 | P06 | Candidate matches | Protected comparison of proposed identity and authorized matches; reuse/correction/rejection only, no auto merge. | Current scope and valid context; exact placement in page traceability below |
| AD-P06-S03 | P06 | Evidence/review | Protected comparison of proposed identity and authorized matches; reuse/correction/rejection only, no auto merge. | Current scope and valid context; exact placement in page traceability below |
| AD-P06-S04 | P06 | Eligibility | Protected comparison of proposed identity and authorized matches; reuse/correction/rejection only, no auto merge. | Current scope and valid context; exact placement in page traceability below |
| AD-P06-S05 | P06 | Authorized review outcome | Protected comparison of proposed identity and authorized matches; reuse/correction/rejection only, no auto merge. | Current scope and valid context; exact placement in page traceability below |
| AD-P07-S01 | P07 | Reviewed context | Approved vs enrolled labels distinct; reviewed revision and decision history. | Current scope and valid context; exact placement in page traceability below |
| AD-P07-S02 | P07 | Current status and dependencies | Approved vs enrolled labels distinct; reviewed revision and decision history. | Current scope and valid context; exact placement in page traceability below |
| AD-P07-S03 | P07 | Approval/rejection | Approved vs enrolled labels distinct; reviewed revision and decision history. | Current scope and valid context; exact placement in page traceability below |
| AD-P07-S04 | P07 | Decision history | Approved vs enrolled labels distinct; reviewed revision and decision history. | Current scope and valid context; exact placement in page traceability below |
| AD-P07-S05 | P07 | Feedback | Approved vs enrolled labels distinct; reviewed revision and decision history. | Current scope and valid context; exact placement in page traceability below |
| AD-P08-S01 | P08 | Approved application | Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result. | Current scope and valid context; exact placement in page traceability below |
| AD-P08-S02 | P08 | Target context | Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result. | Current scope and valid context; exact placement in page traceability below |
| AD-P08-S03 | P08 | Capacity/reservation | Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result. | Current scope and valid context; exact placement in page traceability below |
| AD-P08-S04 | P08 | Roll/subjects | Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result. | Current scope and valid context; exact placement in page traceability below |
| AD-P08-S05 | P08 | Conversion preview | Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result. | Current scope and valid context; exact placement in page traceability below |
| AD-P08-S06 | P08 | Confirm/retry and actual result | Target placement, physical/session quota, provisional roll/subject, preview and confirmation; rollback/actual result. | Current scope and valid context; exact placement in page traceability below |
| AD-P09-S01 | P09 | Confirmed application | Actual student/enrollment ID, account outcome separate; print only after confirmed. | Current scope and valid context; exact placement in page traceability below |
| AD-P09-S02 | P09 | Student/enrollment link | Actual student/enrollment ID, account outcome separate; print only after confirmed. | Current scope and valid context; exact placement in page traceability below |
| AD-P09-S03 | P09 | Account outcome | Actual student/enrollment ID, account outcome separate; print only after confirmed. | Current scope and valid context; exact placement in page traceability below |
| AD-P09-S04 | P09 | Confirmation preview | Actual student/enrollment ID, account outcome separate; print only after confirmed. | Current scope and valid context; exact placement in page traceability below |
| AD-P09-S05 | P09 | Authorized print/actions | Actual student/enrollment ID, account outcome separate; print only after confirmed. | Current scope and valid context; exact placement in page traceability below |
| AD-P10-S01 | P10 | Report type | Report type and version/filter-bound preview; separate confirmed and new-student counts. | Current scope and valid context; exact placement in page traceability below |
| AD-P10-S02 | P10 | Filters | Report type and version/filter-bound preview; separate confirmed and new-student counts. | Current scope and valid context; exact placement in page traceability below |
| AD-P10-S03 | P10 | Preview | Report type and version/filter-bound preview; separate confirmed and new-student counts. | Current scope and valid context; exact placement in page traceability below |
| AD-P10-S04 | P10 | Export/print | Report type and version/filter-bound preview; separate confirmed and new-student counts. | Current scope and valid context; exact placement in page traceability below |
| AD-P10-S05 | P10 | Feedback | Report type and version/filter-bound preview; separate confirmed and new-student counts. | Current scope and valid context; exact placement in page traceability below |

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

## Filter applicability
| ID | Control | Applicable page(s) | Source / behavior |
| --- | --- | --- | --- |
| AD-FLT-001 | Search | P01,P10 | Application ID/name; scoped, max200 |
| AD-FLT-002 | Session | P01,P03,P10 | Authorized session |
| AD-FLT-003 | Academic year | P01,P02,P10 | M04 explicit year |
| AD-FLT-004 | Source | P01,P10 | MANUAL/ONLINE shared; M11 readiness distinct |
| AD-FLT-005 | Applied class | P01,P10 | M12 class |
| AD-FLT-006 | Medium | P01,P03,P10 | M04/M12 |
| AD-FLT-007 | Shift/section/group | P03,P08,P10 | Applicable academic context, reset dependent fields |
| AD-FLT-008 | Application status | P01,P10 | Distinct submitted/review/approved/rejected/confirmed; exact enum pending |
| AD-FLT-009 | Date range | P01,P10 | Submitted/decision/confirmation date explicitly distinguished |
| AD-FLT-010 | Application reference | P05,P06,P07,P08,P09 | Trusted authorized application |
| AD-FLT-011 | Report type | P10 | Approved registry |
| AD-FLT-012 | Pagination/sort | P01,P02,P03,P10 | Default25, stable sort |

## Context rules
Parent change resets invalid child, not unrelated data. Historical explicit year/as-of remains selected; default active year only when absent. Optional section/shift/group only if configured. Effective status labels separate; no hidden unauthorized count. List counts and pagination use same authorized filters. Search/sort allowlisted. Common states:
- Loading / duplicate submission blocked
- Authorized empty
- No search match
- Validation error with field text
- Restricted without existence disclosure
- Required source unavailable
- Invalid or expired context
- Stale revision conflict
- Unsaved change warning
- Actual committed success
- Processing error / safe retry

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 exact section placement register
| Section ID | Title | Specific content / action | Input/control IDs |
| --- | --- | --- | --- |
| AD-P01-S01 | Header/actions | Admission title/new manual/session/report actions | — (display/actions only) |
| AD-P01-S02 | Status summary | Total/pending/approved-unconfirmed/rejected/confirmed distinct | — (display/actions only) |
| AD-P01-S03 | Session/source/context filters | Session/year/source/class/medium/status/date filters | AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-008, AD-FLT-009 |
| AD-P01-S04 | Application table | Application no/source/class/submitted date/current status; no sensitive contact | — (display/actions only) |
| AD-P01-S05 | Row actions | View/verify/review/decision/conversion by current state and authority | — (display/actions only) |
| AD-P01-S06 | Pagination | Filtered total and stable sort | AD-FLT-012 |
| AD-P02-S01 | Year context | Academic year selected explicitly | AD-FLT-003 |
| AD-P02-S02 | Session list | Session title/year/start/end/state | — (display/actions only) |
| AD-P02-S03 | Session editor | Draft/open/close/finalize fields, date policy | AD-X-001, AD-X-002, AD-X-003, AD-X-004, AD-X-005 |
| AD-P02-S04 | Lifecycle/impact | Outstanding applications/holds/confirmed counts, lifecycle impact | — (display/actions only) |
| AD-P02-S05 | Actions | Create/edit/open/close/finalize/cancel guarded | AD-FLT-012 |
| AD-P03-S01 | Session context | Session and year context | AD-X-007, AD-FLT-002, AD-FLT-006, AD-FLT-007, AD-A-006 |
| AD-P03-S02 | Academic combination | Valid M12 class-section/medium/optional dimensions | — (display/actions only) |
| AD-P03-S03 | Session quota | Session seat limit S and confirmed usage A | AD-X-006 |
| AD-P03-S04 | Physical occupancy/reservations | Physical capacity C, occupancy O, live holds R and R_s | — (display/actions only) |
| AD-P03-S05 | Availability/impact | Distinct KPI018, physical net, session free, effective free; N/A missing | AD-A-007, AD-A-008, AD-A-009 |
| AD-P03-S06 | Actions | Save quota/impact under shared lock | AD-FLT-012 |
| AD-P04-S01 | Session/reference | Session, source MANUAL, application no after save | AD-IN-001 |
| AD-P04-S02 | Personal information | BN/EN names, DOB/registration/gender/blood/religion/photo/addresses/previous school | AD-IN-003, AD-IN-004, AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-016, AD-IN-017, AD-IN-028 |
| AD-P04-S03 | Guardian/parents | Father/mother/guardian rows, primary/contact/emergency | AD-IN-011, AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-018, AD-IN-019, AD-IN-020, AD-X-008, AD-X-009 |
| AD-P04-S04 | Applied academic context | Applied class/medium/conditional shift/section/group/optional subject and admission date | AD-IN-002, AD-IN-021, AD-IN-022, AD-IN-023, AD-IN-024, AD-IN-025, AD-IN-026, AD-X-010, AD-NX-001, AD-A-002, AD-A-003, AD-A-006 |
| AD-P04-S05 | Documents | Private document type/file/upload reference | AD-IN-029, AD-X-011 |
| AD-P04-S06 | Validation/save | Save draft/submit, field errors and duplicate warnings | — (display/actions only) |
| AD-P05-S01 | Application identity/status | Application no/source/status/revision | AD-FLT-010, AD-A-002, AD-A-004, AD-A-005, AD-A-013 |
| AD-P05-S02 | Snapshot | Authorized immutable reviewed snapshot | — (display/actions only) |
| AD-P05-S03 | Documents and verification | Document rows, file version, verification result/actor/date | AD-IN-029, AD-X-011, AD-X-012, AD-NX-002 |
| AD-P05-S04 | Completeness | Missing mandatory fields/reviews, current revision | — (display/actions only) |
| AD-P05-S05 | Decision history/actions | Decision history and authorized review/edit handoff | AD-X-015, AD-NX-001 |
| AD-P06-S01 | Application context | Application no and reviewed revision | AD-NX-001, AD-FLT-010, AD-A-005 |
| AD-P06-S02 | Candidate matches | Authorized candidates, exact/possible match safe projection | — (display/actions only) |
| AD-P06-S03 | Evidence/review | Evidence/reason/reuse/correct/reject review | AD-X-013, AD-X-014, AD-X-015, AD-NX-002 |
| AD-P06-S04 | Eligibility | Current identity and admission eligibility; no second master | — (display/actions only) |
| AD-P06-S05 | Authorized review outcome | Record review against exact fingerprint | — (display/actions only) |
| AD-P07-S01 | Reviewed context | Reviewed snapshot/revision/context | AD-NX-001, AD-FLT-010, AD-A-005, AD-A-013 |
| AD-P07-S02 | Current status and dependencies | Current state, verification/identity/eligibility gates | — (display/actions only) |
| AD-P07-S03 | Approval/rejection | Approve/reject/return/cancel based on state and M05 | AD-IN-030, AD-IN-031 |
| AD-P07-S04 | Decision history | Append decision/actor/time/reason history | AD-X-015, AD-NX-006 |
| AD-P07-S05 | Feedback | Actual decision vs confirmed state distinct | — (display/actions only) |
| AD-P08-S01 | Approved application | Approved app/revision only | — (display/actions only) |
| AD-P08-S02 | Target context | Target year/class-section/medium/optional context and effective dates | AD-IN-002, AD-IN-024, AD-IN-025, AD-X-016, AD-NX-001, AD-NX-003, AD-FLT-007, AD-FLT-010, AD-A-005, AD-A-006, AD-A-010 |
| AD-P08-S03 | Capacity/reservation | C/O/R/S/A/R_s; hold state/expiry; own hold exception | AD-X-019, AD-NX-004, AD-A-007, AD-A-008, AD-A-009 |
| AD-P08-S04 | Roll/subjects | Manual/auto roll provisional, valid compulsory/optional subjects | AD-IN-026, AD-IN-027, AD-X-017, AD-X-018 |
| AD-P08-S05 | Conversion preview | Reviewed placement and final validation summary | AD-X-015, AD-X-020 |
| AD-P08-S06 | Confirm/retry and actual result | Confirm/retry actual outcome; no partial result | — (display/actions only) |
| AD-P09-S01 | Confirmed application | Confirmed application and original snapshot | — (display/actions only) |
| AD-P09-S02 | Student/enrollment link | Student/enrollment IDs, actual class/roll/date, new vs reused | — (display/actions only) |
| AD-P09-S03 | Account outcome | M05 actual account state separately | AD-A-011, AD-A-012 |
| AD-P09-S04 | Confirmation preview | Original confirmation preview and template version | — (display/actions only) |
| AD-P09-S05 | Authorized print/actions | Authorized print/retry/reversal review link; historical original retained | AD-X-020, AD-NX-005, AD-NX-006, AD-FLT-010 |
| AD-P10-S01 | Report type | Register/class-wise admitted/available seats/confirmation report | AD-FLT-011 |
| AD-P10-S02 | Filters | Session/year/source/status/date/context filters | AD-FLT-001, AD-FLT-002, AD-FLT-003, AD-FLT-004, AD-FLT-005, AD-FLT-006, AD-FLT-007, AD-FLT-008, AD-FLT-009 |
| AD-P10-S03 | Preview | Authorized snapshot and explicit calculation/date | — (display/actions only) |
| AD-P10-S04 | Export/print | PDF/XLSX/print separate rights | AD-X-021 |
| AD-P10-S05 | Feedback | Processing/empty/unavailable/conflict/actual result | AD-FLT-012 |

## R2 context behavior
| ID | Control | Pages | Source/default | Server and UI behavior |
| --- | --- | --- | --- | --- |
| AD-FLT-001 | Search | P01,P10 | Application ID/name; scoped, max200 | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-002 | Session | P01,P03,P10 | Authorized session | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-003 | Academic year | P01,P02,P10 | M04 explicit year | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-004 | Source | P01,P10 | MANUAL/ONLINE shared; M11 readiness distinct | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-005 | Applied class | P01,P10 | M12 class | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-006 | Medium | P01,P03,P10 | M04/M12 | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-007 | Shift/section/group | P03,P08,P10 | Applicable academic context, reset dependent fields | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-008 | Application status | P01,P10 | Distinct submitted/review/approved/rejected/confirmed; exact enum pending | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-009 | Date range | P01,P10 | Submitted/decision/confirmation date explicitly distinguished | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-010 | Application reference | P05,P06,P07,P08,P09 | Trusted authorized application | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-011 | Report type | P10 | Approved registry | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| AD-FLT-012 | Pagination/sort | P01,P02,P03,P10 | Default25, stable sort | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.
