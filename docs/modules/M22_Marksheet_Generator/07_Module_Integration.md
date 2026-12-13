> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-07 — Marksheet Generator: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M04 document_templates, signatory and branding; M05 users/media_files; M06 student/enrollment; M21 results and approved batch.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| MS-INT-01 | M21 | M22 | Approved result document source | result_id, document issue grant, expected version | approved result and subject/component snapshot, candidate identity | Draft or stale request denied |
| MS-INT-02 | M04 | M22,M23 | Document template and signatory | template_version, document_type, issue_date, actor | approved effective template, branding and signature refs | Wrong type, missing date eligibility blocks issue |
| MS-INT-03 | M22,M23 | M25 | Private issued document | own identity, document ID, current publication/eligibility | authorized ready artifact bytes or status | Missing, revoked, forbidden or not ready; no public URL |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| MS-F-001 | read_eligible | M22 issue service | No draft result; office eligibility differs from portal publication |
| MS-F-002 | select_student | M22 issue service | Exact candidate and approved result revision |
| MS-F-003 | select_bulk | M22 issue service | Authorized scope and explicit selection |
| MS-F-004 | select_template | M22 preview with M04 | Pinned template family/version and allowed document type |
| MS-F-005 | select_signature | M22 preview with M04 | Effective dates and permitted document type |
| MS-F-006 | preview | M22 preview with M04 | Show exact approved result and document data, no recalculation |
| MS-F-007 | validate | M22 preview with M04 | Missing fields or signatory blocks issue |
| MS-F-008 | issue | M22 issue service | Unique document number and immutable snapshot |
| MS-F-009 | bulk_issue | M22 issue service | Validate all selected records and idempotent operation |
| MS-F-010 | render | M22 issue service | Use pinned snapshot and template |
| MS-F-011 | retry_render | M22 issue service | Do not allocate another issue number |
| MS-F-012 | download | M22 issue service | Private per-request permission |
| MS-F-013 | read_history | M22 revision service | Filter approved access |
| MS-F-014 | request_revision | M22 revision service | Reason and original version required |
| MS-F-015 | revise | M22 revision service | Supersede old without overwrite |
| MS-F-016 | portal_download | M22 revision service | Published result, own record and current access |

## R2 owner-service contract refinement

Office issue from exact approved result may precede publication; student access requires source published and artifact permitted. Pin student enrollment at result date, school branding, authorized signatory effective date, template version and result fields. Preview never allocates numbers. Atomic issue uses canonical school document-number service, stable operation key and payload fingerprint; retry same request returns same issue. Render after commit; checksum and private file required for READY. Failed rendering cannot imply ready. Reprint same bytes; reissue new record and supersession reason, retain historical snapshot. No silent mutation when branding/result changes.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| MS-F-001 | read_eligible | M22 issue service | MS-AO-001 |
| MS-F-002 | select_student | M22 issue service | MS-AO-002 |
| MS-F-003 | select_bulk | M22 issue service | MS-AO-003 |
| MS-F-004 | select_template | M22 preview with M04 | MS-AO-004 |
| MS-F-005 | select_signature | M22 preview with M04 | MS-AO-005 |
| MS-F-006 | preview | M22 preview with M04 | MS-AO-006 |
| MS-F-007 | validate | M22 preview with M04 | MS-AO-007 |
| MS-F-008 | issue | M22 issue service | MS-AO-008 |
| MS-F-009 | bulk_issue | M22 issue service | MS-AO-009 |
| MS-F-010 | render | M22 issue service | MS-AO-010 |
| MS-F-011 | retry_render | M22 issue service | MS-AO-011 |
| MS-F-012 | download | M22 issue service | MS-AO-012 |
| MS-F-013 | read_history | M22 revision service | MS-AO-013 |
| MS-F-014 | request_revision | M22 revision service | MS-AO-014 |
| MS-F-015 | revise | M22 revision service | MS-AO-015 |
| MS-F-016 | portal_download | M22 revision service | MS-AO-016 |
