> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-07 — Student Promotion: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M04 academic_years; M06 students/student_enrollments/student_subjects; M12 class_sections/class_subjects; M10 active seat reservations; M21 result_processing_batches/results; M05 approval/audit.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| PR-INT-01 | M21 | M25,M26,M27 | Published result projection | actor, candidate/class scope, requested revision | published result/version and allowed fields | Unpublished or unauthorized denied; no recalculation |
| PR-INT-02 | M21 | M27 | Promotion recommendation source | published result batch and source class/year | candidate status and exact version | Unpublished or mismatched result blocks auto recommendation |
| PR-INT-03 | M27 | M06,M12,M10 | Promotion execution | approved plan, source enrollment, target year/class section/roll/subjects, operation key | canonical new enrollment or graduation receipt | Capacity/roll conflict or stale source -> rollback |
| PR-INT-04 | M27,M06 | M25 | Academic history | own student identity, authorized year | old/new enrollment lineage and valid current record | No unrelated or unapproved changes |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| PR-F-001 | create | M27 planning | Target year later, source/target distinct |
| PR-F-002 | map_class | M27 planning | Authorized M12 target combinations |
| PR-F-003 | configure_roll | M27 planning | Explicit approved sequence, no implicit active-year switch |
| PR-F-004 | select_result | M27 planning | M21 published source revision only where required |
| PR-F-005 | recommend | M27 candidate service | Apply approved failed/repeat/graduation policy |
| PR-F-006 | select_candidates | M27 candidate service | Stable source enrollment identity |
| PR-F-007 | override | M27 candidate service | Authorized reason required |
| PR-F-008 | set_outcome | M27 candidate service | Graduation creates no target enrollment |
| PR-F-009 | read_issues | M27 candidate service | Explain missing result, mapping or eligibility |
| PR-F-010 | select_placement | M27/M06/M12 | Valid academic combination and capacity |
| PR-F-011 | select_subjects | M27/M06/M12 | M12 applicability and M06 service |
| PR-F-012 | preview_roll | M27/M06/M12 | No duplicate within approved roll scope |
| PR-F-013 | validate | M27/M06/M12 | All selected records, target capacity and version preconditions |
| PR-F-014 | submit | M27 approval with M06 | Immutable preview fingerprint |
| PR-F-015 | review | M27 approval with M06 | M05 scoped approval |
| PR-F-016 | execute | M27 approval with M06 | Transactional M06 enrollment creation under canonical locks |
| PR-F-017 | retry | M27 approval with M06 | Idempotent, no duplicate target enrollment |
| PR-F-018 | read_failure | M27 approval with M06 | Record explicit rollback/exception, no silent partial data |
| PR-F-019 | read_history | M27 history with M06 | Preserve old roll and exam history |
| PR-F-020 | request_correction | M27 history with M06 | Reason and source revision required |
| PR-F-021 | apply_correction | M27 history with M06 | Use canonical M06 historical correction service |
| PR-F-022 | read_reports | M27 history with M06 | Counts by recorded outcome |
| PR-F-023 | export | M27 history with M06 | Permission and filter scope enforced |

## R2 owner-service contract refinement

Use exact source enrollment, approved later target year and published applicable result version; manual override only if policy allows, with reason and independent review. Repeat maps to same class later year, graduation target null, no automatic active-year switch. Preview includes stable deterministic roll order, selected IDs, target sections/subjects and expected source/result/capacity revisions. Revalidate under common lock order: security guard as applicable → operation/batch → student identities sorted → target sections sorted → relevant quota/entitlement sorted → children/roll allocation. Physical vacancy=max(0,C−O−R) across M10 holds; unknown blocked; do not consume admission holds or apply admission session quota to promotion. M06 creates target enrollment/subjects/roll; M27 linkage, audit/outbox in same transaction; selected batch all-or-nothing. Same operation key+fingerprint returns prior receipt; mismatch conflict. Correction uses M06 authorized historical workflow, no unsafe reversal when downstream records exist.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| PR-F-001 | create | M27 planning | PR-AO-001 |
| PR-F-002 | map_class | M27 planning | PR-AO-002 |
| PR-F-003 | configure_roll | M27 planning | PR-AO-003 |
| PR-F-004 | select_result | M27 planning | PR-AO-004 |
| PR-F-005 | recommend | M27 candidate service | PR-AO-005 |
| PR-F-006 | select_candidates | M27 candidate service | PR-AO-006 |
| PR-F-007 | override | M27 candidate service | PR-AO-007 |
| PR-F-008 | set_outcome | M27 candidate service | PR-AO-008 |
| PR-F-009 | read_issues | M27 candidate service | PR-AO-009 |
| PR-F-010 | select_placement | M27/M06/M12 | PR-AO-010 |
| PR-F-011 | select_subjects | M27/M06/M12 | PR-AO-011 |
| PR-F-012 | preview_roll | M27/M06/M12 | PR-AO-012 |
| PR-F-013 | validate | M27/M06/M12 | PR-AO-013 |
| PR-F-014 | submit | M27 approval with M06 | PR-AO-014 |
| PR-F-015 | review | M27 approval with M06 | PR-AO-015 |
| PR-F-016 | execute | M27 approval with M06 | PR-AO-016 |
| PR-F-017 | retry | M27 approval with M06 | PR-AO-017 |
| PR-F-018 | read_failure | M27 approval with M06 | PR-AO-018 |
| PR-F-019 | read_history | M27 history with M06 | PR-AO-019 |
| PR-F-020 | request_correction | M27 history with M06 | PR-AO-020 |
| PR-F-021 | apply_correction | M27 history with M06 | PR-AO-021 |
| PR-F-022 | read_reports | M27 history with M06 | PR-AO-022 |
| PR-F-023 | export | M27 history with M06 | PR-AO-023 |
