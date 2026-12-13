> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-07 — Teacher Portal: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M05 users/user_preferences; M07 staff/teachers/teacher_assignments; M09 leave_applications; M14 routine_slots; M17 questions/question_versions; M18 question_papers; M19 generator; M20 marks/exam_duties; M21 results; M02 cms_notices.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| TEP-INT-01 | M07,M05 | M20,M26 | Teacher scope | actor, action, exam subject/class, effective date | authorized assignment and action grant | Expired/inactive/other subject forbidden |
| TEP-INT-02 | M21 | M25,M26,M27 | Published result projection | actor, candidate/class scope, requested revision | published result/version and allowed fields | Unpublished or unauthorized denied; no recalculation |
| TEP-INT-03 | M24 | M25,M26 | Published seat projection | candidate/session, actor and purpose | own seat or permitted room list | Unpublished or unrelated candidate denied |
| TEP-INT-04 | M14,M13,M02 | M25,M26 | Published academic projection | identity, year/date, granted class/subject scope | routine, syllabus, notices scoped to audience | No unpublished or unrelated records |
| TEP-INT-05 | M17,M18,M19,M20,M09 | M26 | Owner-service commands | actor and owner form IDs, exact scope, expected revision, operation key | authoritative validation/result receipt | No duplicate write or bypass; error from owner |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| TEP-F-001 | login | M05 auth / M07 staff identity | Active staff and scoped grants required |
| TEP-F-002 | read_profile | M07 teacher profile | Private fields limited to authorized own access |
| TEP-F-003 | read_assignments | M07 assignment | Effective date and scope |
| TEP-F-004 | read_students | M06 scoped student list / M07 grant | Only assigned class/subject access |
| TEP-F-005 | read_routine | M14 routine | Published version and authorized overlays |
| TEP-F-006 | read_workload | M07/M14 workload | Actual assigned teaching slots |
| TEP-F-007 | read_notices | M02 notices | Published relevant audience |
| TEP-F-008 | create_question | M17 question authoring | Reuse M17 validation and assignment scope |
| TEP-F-009 | read_review | M17 review status | No unauthorized key or bank export |
| TEP-F-010 | build_paper | M18 paper builder | Reuse M18 and exact M20 context |
| TEP-F-011 | generate_paper | M19 generator | Reuse M19 policy and no AI |
| TEP-F-012 | read_paper | M18 artifact service | Action-specific question/key access, private export only |
| TEP-F-013 | read_duty | M20 exam duties | Own assigned duty |
| TEP-F-014 | enter_marks | M20 marks | Reuse M20 assigned teacher and component validation |
| TEP-F-015 | read_marks | M20 marks progress | Authorized class/subject only |
| TEP-F-016 | read_results | M21 scoped results | M21 publication and permission scope |
| TEP-F-017 | read_leave | M09 leave balance | Own M09 authoritative balance |
| TEP-F-018 | request_leave | M09 leave request | Reuse M09 approval and overlap policy |
| TEP-F-019 | read_leave_status | M09 leave status | Own request history |
| TEP-F-020 | change_preferences | M05 password/preferences | Reuse M05 validation |
| TEP-F-021 | logout | M05 session | Revoke session per M05 |



## Canonical portal routing (overrides earlier page-group labels)
| Function | Owner |
| --- | --- |
| TEP-F-001 | M05 auth / M07 staff identity |
| TEP-F-002 | M07 teacher profile |
| TEP-F-003 | M07 assignment |
| TEP-F-004 | M06 scoped student list / M07 grant |
| TEP-F-005 | M14 routine |
| TEP-F-006 | M07/M14 workload |
| TEP-F-007 | M02 notices |
| TEP-F-008 | M17 question authoring |
| TEP-F-009 | M17 review status |
| TEP-F-010 | M18 paper builder |
| TEP-F-011 | M19 generator |
| TEP-F-012 | M18 artifact service |
| TEP-F-013 | M20 exam duties |
| TEP-F-014 | M20 marks |
| TEP-F-015 | M20 marks progress |
| TEP-F-016 | M21 scoped results |
| TEP-F-017 | M09 leave balance |
| TEP-F-018 | M09 leave request |
| TEP-F-019 | M09 leave status |
| TEP-F-020 | M05 password/preferences |
| TEP-F-021 | M05 session |

## R2 owner-service contract refinement

Resolve active staff, teacher extension and effective assignment at relevant academic/date context. Verify action-specific grant and exact class-subject pair, not Cartesian product of independently granted sets; recheck before mutation, download and after session change. M17 questions, M18 paper, M19 generation, M20 marks and M09 leave use canonical forms and services; no copied portal storage. Question read or paper build never implies answer-key export. M05 revocation effective even if outbox delivery delayed.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| TEP-F-001 | login | M05 auth / M07 staff identity | TEP-AO-001 |
| TEP-F-002 | read_profile | M07 teacher profile | TEP-AO-002 |
| TEP-F-003 | read_assignments | M07 assignment | TEP-AO-003 |
| TEP-F-004 | read_students | M06 scoped student list / M07 grant | TEP-AO-004 |
| TEP-F-005 | read_routine | M14 routine | TEP-AO-005 |
| TEP-F-006 | read_workload | M07/M14 workload | TEP-AO-006 |
| TEP-F-007 | read_notices | M02 notices | TEP-AO-007 |
| TEP-F-008 | create_question | M17 question authoring | TEP-AO-008 |
| TEP-F-009 | read_review | M17 review status | TEP-AO-009 |
| TEP-F-010 | build_paper | M18 paper builder | TEP-AO-010 |
| TEP-F-011 | generate_paper | M19 generator | TEP-AO-011 |
| TEP-F-012 | read_paper | M18 artifact service | TEP-AO-012 |
| TEP-F-013 | read_duty | M20 exam duties | TEP-AO-013 |
| TEP-F-014 | enter_marks | M20 marks | TEP-AO-014 |
| TEP-F-015 | read_marks | M20 marks progress | TEP-AO-015 |
| TEP-F-016 | read_results | M21 scoped results | TEP-AO-016 |
| TEP-F-017 | read_leave | M09 leave balance | TEP-AO-017 |
| TEP-F-018 | request_leave | M09 leave request | TEP-AO-018 |
| TEP-F-019 | read_leave_status | M09 leave status | TEP-AO-019 |
| TEP-F-020 | change_preferences | M05 password/preferences | TEP-AO-020 |
| TEP-F-021 | logout | M05 session | TEP-AO-021 |
