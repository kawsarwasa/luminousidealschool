> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-07 — Automatic Result Processing: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M04 grading_scale_versions; M05 users/approval; M20 exams/exam_classes/exam_candidates/candidate_subjects/marks_approvals; M06 historical enrollment.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| RP-INT-01 | M20 | M21 | Approved marks snapshot | exam class, approval IDs, expected hash | canonical immutable component records, rule references, status and hash | Missing, stale or unapproved snapshot blocks result |
| RP-INT-02 | M04 | M21 | Approved grading and result profile | grading_scale_version, rule_profile, exam context | approved rule values, thresholds, precision, optional/weight policy | Unspecified policy blocks calculation |
| RP-INT-03 | M21 | M22 | Approved result document source | result_id, document issue grant, expected version | approved result and subject/component snapshot, candidate identity | Draft or stale request denied |
| RP-INT-04 | M21 | M25,M26,M27 | Published result projection | actor, candidate/class scope, requested revision | published result/version and allowed fields | Unpublished or unauthorized denied; no recalculation |
| RP-INT-05 | M21 | M27 | Promotion recommendation source | published result batch and source class/year | candidate status and exact version | Unpublished or mismatched result blocks auto recommendation |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| RP-F-001 | select_snapshot | M21 result processing | Exact approved M20 hash, reject stale or incomplete required input |
| RP-F-002 | select_rules | M21 result processing | Use approved M04 rule revision and M20 components, no hardcoded GPA |
| RP-F-003 | validate | M21 result processing | Required assessment state and optional/weighted policy explicitly configured |
| RP-F-004 | preview | M21 result processing | Show candidate scope and validation issues |
| RP-F-005 | calculate_subject | M21 calculation | Decimal total, percent, grade and GP from pinned rules |
| RP-F-006 | calculate_pass | M21 calculation | Respect each approved component threshold |
| RP-F-007 | apply_optional | M21 calculation | Only configured optional treatment, no inferred bonus |
| RP-F-008 | apply_weights | M21 calculation | Use exact approved weights, reject invalid profile |
| RP-F-009 | calculate_overall | M21 calculation | Use pinned rule version and explicit rounding |
| RP-F-010 | classify_status | M21 calculation | Do not map missing or withheld to zero |
| RP-F-011 | read_issues | M21 calculation | Explain affected candidate and missing prerequisite |
| RP-F-012 | read_individual | M21 reporting | Authorized subject/component details |
| RP-F-013 | read_tabulation | M21 reporting | Match batch snapshot |
| RP-F-014 | read_distribution | M21 reporting | Consistent denominator and result states |
| RP-F-015 | calculate_merit | M21 reporting | Only explicitly authorized tie and ranking policy |
| RP-F-016 | export | M21 reporting | Permission and pinned version enforced |
| RP-F-017 | submit | M21 approval and publication | Pin marks and rule fingerprints |
| RP-F-018 | review | M21 approval and publication | Reviewer policy and immutable approved result |
| RP-F-019 | publish | M21 approval and publication | Explicit permission and publication revision |
| RP-F-020 | read_status | M21 approval and publication | Public/portal service sees published only |
| RP-F-021 | inspect_impact | M21 revision service | New approved M20 marks do not overwrite old result |
| RP-F-022 | request_revision | M21 revision service | Reason and source version required |
| RP-F-023 | reprocess | M21 revision service | Recalculate with explicitly selected approved inputs |
| RP-F-024 | supersede | M21 revision service | Retain old issued artifacts and audit history |
| RP-F-025 | read_result | M21 revision service | M22 approved issue vs portal published scope enforced |

## R2 owner-service contract refinement

Freeze candidate set, approved mark snapshot identifiers/hashes and approved rule version. Reject any required missing component for final publication; absent/withheld handled only by approved profile, not treated as assessed zero. Exact Decimal; percentage = 100*obtained/full only when denominator positive and policy permits; compare pass threshold before presentation rounding unless approved policy explicitly differs. Optional subject inclusion, weights, GPA, tie policy and rank scope are configured, not guessed. Approval binds entire result batch fingerprint; publish atomically supersedes prior current version per candidate and stores lineage. Stale marks correction invalidates pending batch; already published result remains historical until authorized revision.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| RP-F-001 | select_snapshot | M21 result processing | RP-AO-001 |
| RP-F-002 | select_rules | M21 result processing | RP-AO-002 |
| RP-F-003 | validate | M21 result processing | RP-AO-003 |
| RP-F-004 | preview | M21 result processing | RP-AO-004 |
| RP-F-005 | calculate_subject | M21 calculation | RP-AO-005 |
| RP-F-006 | calculate_pass | M21 calculation | RP-AO-006 |
| RP-F-007 | apply_optional | M21 calculation | RP-AO-007 |
| RP-F-008 | apply_weights | M21 calculation | RP-AO-008 |
| RP-F-009 | calculate_overall | M21 calculation | RP-AO-009 |
| RP-F-010 | classify_status | M21 calculation | RP-AO-010 |
| RP-F-011 | read_issues | M21 calculation | RP-AO-011 |
| RP-F-012 | read_individual | M21 reporting | RP-AO-012 |
| RP-F-013 | read_tabulation | M21 reporting | RP-AO-013 |
| RP-F-014 | read_distribution | M21 reporting | RP-AO-014 |
| RP-F-015 | calculate_merit | M21 reporting | RP-AO-015 |
| RP-F-016 | export | M21 reporting | RP-AO-016 |
| RP-F-017 | submit | M21 approval and publication | RP-AO-017 |
| RP-F-018 | review | M21 approval and publication | RP-AO-018 |
| RP-F-019 | publish | M21 approval and publication | RP-AO-019 |
| RP-F-020 | read_status | M21 approval and publication | RP-AO-020 |
| RP-F-021 | inspect_impact | M21 revision service | RP-AO-021 |
| RP-F-022 | request_revision | M21 revision service | RP-AO-022 |
| RP-F-023 | reprocess | M21 revision service | RP-AO-023 |
| RP-F-024 | supersede | M21 revision service | RP-AO-024 |
| RP-F-025 | read_result | M21 revision service | RP-AO-025 |
