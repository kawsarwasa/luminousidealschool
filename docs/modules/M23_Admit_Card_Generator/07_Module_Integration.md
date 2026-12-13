> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-07 — Admit Card Generator: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M04 document_templates/signatory; M05 media_files; M06 enrollment/photo; M20 exam_candidates/exam_schedules; M24 published seat (not automatic card field).

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| AD-INT-01 | M04 | M22,M23 | Document template and signatory | template_version, document_type, issue_date, actor | approved effective template, branding and signature refs | Wrong type, missing date eligibility blocks issue |
| AD-INT-02 | M20 | M23 | Admit candidate context | candidate_id, expected schedule revision | eligible roster, roll, historical enrollment, exact published schedule | Ineligible or stale schedule blocks issue |
| AD-INT-03 | M22,M23 | M25 | Private issued document | own identity, document ID, current publication/eligibility | authorized ready artifact bytes or status | Missing, revoked, forbidden or not ready; no public URL |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| AD-F-001 | read_eligible | M23 issue service | M20 eligibility and published schedule only |
| AD-F-002 | select_candidate | M23 issue service | Exact candidate and exam roll |
| AD-F-003 | select_bulk | M23 issue service | Authorized roster and explicit selection |
| AD-F-004 | select_template | M23 preview with M04 | Pin version and document type |
| AD-F-005 | select_signatory | M23 preview with M04 | Effective date and permission |
| AD-F-006 | configure | M23 preview with M04 | Authorized instructions and pinned schedule, no fabricated timing |
| AD-F-007 | preview | M23 preview with M04 | Name/photo/exam roll and schedule match source |
| AD-F-008 | validate | M23 preview with M04 | Ineligible or stale schedule blocks issue |
| AD-F-009 | issue | M23 issue service | Unique document number and immutable candidate/schedule snapshot |
| AD-F-010 | bulk_issue | M23 issue service | Validate entire selected set, idempotent issuance |
| AD-F-011 | render | M23 issue service | Retry same pinned issue, no duplicate |
| AD-F-012 | download | M23 issue service | Private file authorization |
| AD-F-013 | read_history | M23 revision service | Authorized candidate list only |
| AD-F-014 | inspect_impact | M23 revision service | Old artifact remains unchanged and affected cards flagged |
| AD-F-015 | request_revision | M23 revision service | Original issue and reason required |
| AD-F-016 | revise | M23 revision service | Explicit new issue and old status history |
| AD-F-017 | portal_download | M23 revision service | Own eligible card and published schedule policy |

## R2 owner-service contract refinement

Candidate must be eligible in M20 and exact applicable published schedule known. Schedule display toggle hides print detail only; schedule snapshot still required. Validate photo per approved template; no dummy. Correction flags affected issue stale; do not silently serve a stale card as current, authorized office may inspect history; new issue pins corrected schedule and old record superseded/revoked without overwrite. Canonical document numbering and private artifact retry follow M22 shared pattern.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| AD-F-001 | read_eligible | M23 issue service | AD-AO-001 |
| AD-F-002 | select_candidate | M23 issue service | AD-AO-002 |
| AD-F-003 | select_bulk | M23 issue service | AD-AO-003 |
| AD-F-004 | select_template | M23 preview with M04 | AD-AO-004 |
| AD-F-005 | select_signatory | M23 preview with M04 | AD-AO-005 |
| AD-F-006 | configure | M23 preview with M04 | AD-AO-006 |
| AD-F-007 | preview | M23 preview with M04 | AD-AO-007 |
| AD-F-008 | validate | M23 preview with M04 | AD-AO-008 |
| AD-F-009 | issue | M23 issue service | AD-AO-009 |
| AD-F-010 | bulk_issue | M23 issue service | AD-AO-010 |
| AD-F-011 | render | M23 issue service | AD-AO-011 |
| AD-F-012 | download | M23 issue service | AD-AO-012 |
| AD-F-013 | read_history | M23 revision service | AD-AO-013 |
| AD-F-014 | inspect_impact | M23 revision service | AD-AO-014 |
| AD-F-015 | request_revision | M23 revision service | AD-AO-015 |
| AD-F-016 | revise | M23 revision service | AD-AO-016 |
| AD-F-017 | portal_download | M23 revision service | AD-AO-017 |
