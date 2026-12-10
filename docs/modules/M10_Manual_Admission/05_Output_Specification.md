# M10-05 — Output Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Output register
| ID | Output | Pages | Authoritative source | Projection / calculation |
| --- | --- | --- | --- | --- |
| AD-OUT-001 | Admission list | P01 | admission_applications,admission_sessions | Application ID/source/session/class/status; no raw guardian/doc content |
| AD-OUT-002 | Session list/editor | P02 | admission_sessions | Year/title/dates/lifecycle and dependency result |
| AD-OUT-003 | Seat capacity view | P03 | admission_class_capacity,class_sections,student_enrollments,proposed reservations | Session quota, physical occupancy, reservation counts, available/N/A |
| AD-OUT-004 | Application editor outcome | P04 | admission_applications,profiles,guardians,documents | Actual saved application/reference; no student created |
| AD-OUT-005 | Application profile | P05 | application snapshot,documents,decisions | Authorized personal/guardian fields, verification and history |
| AD-OUT-006 | Identity/eligibility review | P06 | M06 identity context,review evidence | Safe authorized match and reviewed decision; no auto merge |
| AD-OUT-007 | Admission decision | P07 | admission_decisions,application status | Approved/rejected actual decision, not confirmation |
| AD-OUT-008 | Conversion preview/outcome | P08 | M06,M12,capacity,admission_enrollments | Provisional vs actual result; rollback clearly distinct |
| AD-OUT-009 | Confirmed admission | P09 | admission_enrollments,students,student_enrollments,M05 | Actual canonical link and account state separately |
| AD-OUT-010 | Reports | P10 | Applicable shared admission dataset,M04 | Filter/version-bound preview |
| AD-OUT-011 | Total applications | P01 | admission_applications | Distinct manual+online when available; source filter explicit |
| AD-OUT-012 | Pending applications | P01 | application current review/decision state | Distinct awaiting review/decision; exact states aligned M03 |
| AD-OUT-013 | Approved not confirmed | P01 | admission_applications minus confirmed link | Distinct effective approved unconverted |
| AD-OUT-014 | Rejected applications | P01 | admission_applications,decisions | Distinct effective rejected |
| AD-OUT-015 | Confirmed admissions | P01,P09 | admission_enrollments | Distinct canonical committed applications; no double count |
| AD-OUT-016 | Reservation-aware physical available | P03,P08 | M12 capacity, M06 occupancy, reservations | max(0,C−O−R), not unlimited if missing |
| AD-OUT-017 | Session remaining | P03,P08 | seat_limit,confirmed conversion count, active reservations | max(0,S−A−R_s); exact quota policy pending |
| AD-OUT-018 | Effective available | P03,P08 | Both remaining figures | min(physical,session remaining) provisional; own reservation treatment in conversion |
| AD-OUT-019 | New student KPI context | P09 | M06 new identity and original admission date | M03 new admissions distinct from re-admission/promotion |
| AD-OUT-020 | Account state | P09 | M05 provisioning record | Actual state, not assumed success |

## Report register
| ID | Report | Pages | Columns / purpose | A4 PDF layout candidate |
| --- | --- | --- | --- | --- |
| AD-RPT-001 | Admission Register | P10 | Application ID, source, session/class, status, submission/decision/confirmation dates | Landscape |
| AD-RPT-002 | Class-wise Admitted List | P10 | Confirmed application/student/enrollment, approved class-section/roll; new vs reused context | Landscape |
| AD-RPT-003 | Available Seat Report | P03,P10 | Physical capacity, effective occupancy, reservation, session quota, as-of availability/N/A | Landscape |
| AD-RPT-004 | Admission Confirmation | P09,P10 | Confirmed application ID, student code, enrollment, approved context and M04 branding | Portrait |

Report preview, PDF/XLSX/print are separate actions under UP-INT-011; use M04 branding, selected filters and safe dataset. XLSX text fields remain text; no formula injection, raw private media URLs or credentials. Temporary artifact 24h proposed by reuse of M06 convention. Filename safe, no sensitive identifier by default.

## Output acceptance tests
| Test ID | Output | Expected |
| --- | --- | --- |
| AD-OT-001 | AD-OUT-001 | Application ID/source/session/class/status; no raw guardian/doc content; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-002 | AD-OUT-002 | Year/title/dates/lifecycle and dependency result; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-003 | AD-OUT-003 | Session quota, physical occupancy, reservation counts, available/N/A; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-004 | AD-OUT-004 | Actual saved application/reference; no student created; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-005 | AD-OUT-005 | Authorized personal/guardian fields, verification and history; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-006 | AD-OUT-006 | Safe authorized match and reviewed decision; no auto merge; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-007 | AD-OUT-007 | Approved/rejected actual decision, not confirmation; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-008 | AD-OUT-008 | Provisional vs actual result; rollback clearly distinct; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-009 | AD-OUT-009 | Actual canonical link and account state separately; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-010 | AD-OUT-010 | Filter/version-bound preview; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-011 | AD-OUT-011 | Distinct manual+online when available; source filter explicit; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-012 | AD-OUT-012 | Distinct awaiting review/decision; exact states aligned M03; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-013 | AD-OUT-013 | Distinct effective approved unconverted; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-014 | AD-OUT-014 | Distinct effective rejected; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-015 | AD-OUT-015 | Distinct canonical committed applications; no double count; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-016 | AD-OUT-016 | max(0,C−O−R), not unlimited if missing; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-017 | AD-OUT-017 | max(0,S−A−R_s); exact quota policy pending; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-018 | AD-OUT-018 | min(physical,session remaining) provisional; own reservation treatment in conversion; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-019 | AD-OUT-019 | M03 new admissions distinct from re-admission/promotion; unauthorized fields omitted, unavailable distinct from zero |
| AD-OT-020 | AD-OUT-020 | Actual state, not assumed success; unauthorized fields omitted, unavailable distinct from zero |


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

## R2 output projection and delivery register
| Output/report ID | Name | Page | Source | Exact projection / column intent | Delivery/context |
| --- | --- | --- | --- | --- | --- |
| AD-OUT-001 | Admission list | P01 | admission_applications,admission_sessions | Application ID/source/session/class/status; no raw guardian/doc content | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-002 | Session list/editor | P02 | admission_sessions | Year/title/dates/lifecycle and dependency result | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-003 | Seat capacity view | P03 | admission_class_capacity,class_sections,student_enrollments,proposed reservations | Session quota, physical occupancy, reservation counts, available/N/A | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-004 | Application editor outcome | P04 | admission_applications,profiles,guardians,documents | Actual saved application/reference; no student created | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-005 | Application profile | P05 | application snapshot,documents,decisions | Authorized personal/guardian fields, verification and history | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-006 | Identity/eligibility review | P06 | M06 identity context,review evidence | Safe authorized match and reviewed decision; no auto merge | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-007 | Admission decision | P07 | admission_decisions,application status | Approved/rejected actual decision, not confirmation | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-008 | Conversion preview/outcome | P08 | M06,M12,capacity,admission_enrollments | Provisional vs actual result; rollback clearly distinct | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-009 | Confirmed admission | P09 | admission_enrollments,students,student_enrollments,M05 | Actual canonical link and account state separately | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-010 | Reports | P10 | Applicable shared admission dataset,M04 | Filter/version-bound preview | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-011 | Total applications | P01 | admission_applications | Distinct manual+online when available; source filter explicit | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-012 | Pending applications | P01 | application current review/decision state | Distinct awaiting review/decision; exact states aligned M03 | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-013 | Approved not confirmed | P01 | admission_applications minus confirmed link | Distinct effective approved unconverted | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-014 | Rejected applications | P01 | admission_applications,decisions | Distinct effective rejected | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-015 | Confirmed admissions | P01,P09 | admission_enrollments | Distinct canonical committed applications; no double count | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-016 | Reservation-aware physical available | P03,P08 | M12 capacity, M06 occupancy, reservations | max(0,C−O−R), not unlimited if missing | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-017 | Session remaining | P03,P08 | seat_limit,confirmed conversion count, active reservations | max(0,S−A−R_s); exact quota policy pending | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-018 | Effective available | P03,P08 | Both remaining figures | min(physical,session remaining) provisional; own reservation treatment in conversion | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-019 | New student KPI context | P09 | M06 new identity and original admission date | M03 new admissions distinct from re-admission/promotion | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-OUT-020 | Account state | P09 | M05 provisioning record | Actual state, not assumed success | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| AD-RPT-001 | Admission Register | P10 | Applicable source and M04/M05 | Application ID, source, session/class, status, submission/decision/confirmation dates | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| AD-RPT-002 | Class-wise Admitted List | P10 | Applicable source and M04/M05 | Confirmed application/student/enrollment, approved class-section/roll; new vs reused context | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| AD-RPT-003 | Available Seat Report | P03,P10 | Applicable source and M04/M05 | Physical capacity, effective occupancy, reservation, session quota, as-of availability/N/A | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| AD-RPT-004 | Admission Confirmation | P09,P10 | Applicable source and M04/M05 | Confirmed application ID, student code, enrollment, approved context and M04 branding | A4 Portrait; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |

## R2 calculation and historical semantics
| Output/metric | Definition |
| --- | --- |
| AD-OUT-011–015 | distinct application IDs, source manual+online only as available; pending submitted/under_review/verified/returned; approved without conversion; rejected effective; confirmed unreversed canonical conversion; draft and reversed separate, do not imply partition |
| AD-OUT-016–018 | physical net=max(0,C−O−R), session=max(0,S−A−R_s), effective=min; missing source N/A, 0 no seats |
| DASH-KPI-018 | existing physical vacancy=max(0,C−O), keep separate; no amendment |
| AD-OUT-019 | new permanent student count only confirmed new identity; re-admission/promotion not new |
| AD-OUT-020 | M05 actual pending/succeeded/failed; not inferred from approval/confirmation |

Report preview bound to filter/actor/authority/data version and approved M04 branding. Export/print current authorization rechecked. No raw private URL, NID, salary or leave reason unless purpose-specific authorized. Preview is not a committed operation.

## R2 admission reversal function traceability and draft persistence clarification
- ADF-031 retains its View Confirmed Admission function and adds the **proposed** reversal review handoff through AD-MD-013. ADF-029 is the existing canonical conversion service boundary; R2 proposes its separately authorized correction/reversal operation under B-13, with M06 authoritative enrollment correction. No new standalone Function ID is counted. The reversal is not an ordinary edit or another conversion. ADF-023 shows the original and reversal decisions; ADF-034 uses original confirmation snapshot with a clearly visible reversal annotation if applicable.
- P04 saved draft requires existing non-null application fields and required snapshot fields; no approval yet. Incomplete UI data does not create an invalid persisted draft. Candidate schema change only submitted_at nullable for draft, and default status draft for manual creation if adopted; ONLINE workflow remains M11-specific. Explicit status list: draft, submitted, under_review, returned, verified, approved, rejected, confirmed, reversed, cancelled. Pending in reports = submitted, under_review, returned, verified; cancelled and draft separate. Unconverted draft/submitted/under_review/returned/verified/approved may be cancelled only by authorized action, release holds, append decision; rejected/cancelled/reversed terminal; no same-app reconversion. Session finalize blocks outstanding draft/submitted/under_review/returned/verified/approved and live holds, requires authorized resolution/cancellation; no automatic decisions.
- Confirmed link remains after reversal; confirmed-effective KPI excludes reversed, historical event report includes original confirmation/reversal dates. For original confirmed snapshot, do not reissue as currently admitted after reversal.


## R3 controlling semantic clarification — B-10/B-11/B-12/B-13/B-14/B-16

Canonical lock order: security guard as applicable → operation/application → student identity as needed → section(s) sorted → quota(s) sorted → reservation/child rows and canonical M06 roll allocation. All mutation paths use the same shared-resource ordering, including expiry. Re-read approved revision, eligibility, occupancy, quota and expiry under locks; own hold excluded from other-hold counts and consumed atomically. KPI018=max(0,C−O), reservation-aware=max(0,C−O−R), session=max(0,S−A−R_s), effective=min of last two. A counts unreversed confirmed conversions. Reversal retains link and roll; same application cannot reconvert; dependent published history blocks unsafe reversal. M06/M05 approved contracts are not amended; exact lock graph tested at implementation.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
