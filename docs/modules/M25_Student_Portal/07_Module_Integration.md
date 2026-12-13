> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-07 — Student Portal: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M05 users/user_profiles/user_preferences; M06 students/student_enrollments/student_subjects; M14 routine_slots; M13 syllabuses; M20 exams/candidates/schedules; M21 results; M22 marksheets; M23 admit_cards; M24 seat_assignments; M02 cms_notices; M27 promotion history.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| STP-INT-01 | M21 | M25,M26,M27 | Published result projection | actor, candidate/class scope, requested revision | published result/version and allowed fields | Unpublished or unauthorized denied; no recalculation |
| STP-INT-02 | M24 | M25,M26 | Published seat projection | candidate/session, actor and purpose | own seat or permitted room list | Unpublished or unrelated candidate denied |
| STP-INT-03 | M22,M23 | M25 | Private issued document | own identity, document ID, current publication/eligibility | authorized ready artifact bytes or status | Missing, revoked, forbidden or not ready; no public URL |
| STP-INT-04 | M05,M06 | M25 | Student identity and enrollment | session, action, optional year | own student ID and authorized enrollment list | No student link, inactive session or other identity denied |
| STP-INT-05 | M14,M13,M02 | M25,M26 | Published academic projection | identity, year/date, granted class/subject scope | routine, syllabus, notices scoped to audience | No unpublished or unrelated records |
| STP-INT-06 | M27,M06 | M25 | Academic history | own student identity, authorized year | old/new enrollment lineage and valid current record | No unrelated or unapproved changes |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| STP-F-001 | login | M05 auth / M06 identity | Reuse M05, server-resolve linked student identity |
| STP-F-002 | read_profile | M06 student profile | Deny arbitrary student ID |
| STP-F-003 | read_history | M06 enrollment history | Own immutable enrollment records |
| STP-F-004 | read_subjects | M06 student subjects | Exact enrollment and subject list |
| STP-F-005 | read_routine | M14 published routine | Current approved version for own section |
| STP-F-006 | read_syllabus | M13 published syllabus | Applicable class/subject/medium only |
| STP-F-007 | read_notices | M02 notices | Published and audience-appropriate |
| STP-F-008 | read_exam | M20 examination | Own eligible candidate and published schedule |
| STP-F-009 | download_admit | M23 admit card | Own issue and current valid access |
| STP-F-010 | read_seat | M24 seat plan | Only own seat from published plan |
| STP-F-011 | read_result | M21 published result | Own result only after publication |
| STP-F-012 | download_marksheet | M22 marksheet | Own approved issue tied to published result |
| STP-F-013 | read_history_result | M21 historical result | Historical own published version according to access policy |
| STP-F-014 | change_password | M05 password | Current password and M05 policy |
| STP-F-015 | change_language | M05 preferences | Supported preference only |
| STP-F-016 | logout | M05 session | Invalidate current session per M05 policy |



## Canonical portal routing (overrides earlier page-group labels)
| Function | Owner |
| --- | --- |
| STP-F-001 | M05 auth / M06 identity |
| STP-F-002 | M06 student profile |
| STP-F-003 | M06 enrollment history |
| STP-F-004 | M06 student subjects |
| STP-F-005 | M14 published routine |
| STP-F-006 | M13 published syllabus |
| STP-F-007 | M02 notices |
| STP-F-008 | M20 examination |
| STP-F-009 | M23 admit card |
| STP-F-010 | M24 seat plan |
| STP-F-011 | M21 published result |
| STP-F-012 | M22 marksheet |
| STP-F-013 | M21 historical result |
| STP-F-014 | M05 password |
| STP-F-015 | M05 preferences |
| STP-F-016 | M05 session |

## R2 owner-service contract refinement

Bind student to M05 user_profiles.student_id; derive permitted enrollment from M06 server-side on every call. Year/exam filters restrict, never widen. Own routine and syllabus published, own exam roll/schedule, eligible current admit, own published seat, current published result, permitted historical versions only. Download rechecks owner, source state and artifact state; no public raw media URL. Password change and logout M05, language preference shared; no secrets in logs. No new portal-owned domain tables.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| STP-F-001 | login | M05 auth / M06 identity | STP-AO-001 |
| STP-F-002 | read_profile | M06 student profile | STP-AO-002 |
| STP-F-003 | read_history | M06 enrollment history | STP-AO-003 |
| STP-F-004 | read_subjects | M06 student subjects | STP-AO-004 |
| STP-F-005 | read_routine | M14 published routine | STP-AO-005 |
| STP-F-006 | read_syllabus | M13 published syllabus | STP-AO-006 |
| STP-F-007 | read_notices | M02 notices | STP-AO-007 |
| STP-F-008 | read_exam | M20 examination | STP-AO-008 |
| STP-F-009 | download_admit | M23 admit card | STP-AO-009 |
| STP-F-010 | read_seat | M24 seat plan | STP-AO-010 |
| STP-F-011 | read_result | M21 published result | STP-AO-011 |
| STP-F-012 | download_marksheet | M22 marksheet | STP-AO-012 |
| STP-F-013 | read_history_result | M21 historical result | STP-AO-013 |
| STP-F-014 | change_password | M05 password | STP-AO-014 |
| STP-F-015 | change_language | M05 preferences | STP-AO-015 |
| STP-F-016 | logout | M05 session | STP-AO-016 |
