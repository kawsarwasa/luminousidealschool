# R2 transaction and concurrency contract

## Global ordering — existing B-16 precedence

Security guard / current authorization revision → canonical workflow or operation/batch lock → affected student/staff identities sorted by UUID → academic section(s), rooms or other canonical resources sorted by resource class and UUID → quota/entitlement rows sorted → child records and canonical roll/number allocation. For M10 the exact sequence is application → student → sections → quotas → reservation/child/roll, including expiry and reversal. For promotion lock all selected students before all affected target sections; do not lock row-by-row in opposite order. M05 revocation/revision lock precedes protected workflow. For routine/exam scheduling use the same owner resource locks across manual/automatic and seat-plan operations; exact global cross-domain resource order must be established and tested before coding. Do not hold database transaction open while solver, file renderer or external request runs. Use retry with bounded conflict handling, not blind reapply.

## Transaction units

| Owner operation | Atomic writes | Reject / retry contract |
|---|---|---|
| M04 config apply | exact reviewed revision, effective version, status, audit/outbox | stale base/invalid dependency rejects; same operation returns prior result |
| M05 grant/revoke | grant tuple, revision, last-admin guard, audit/outbox | concurrent stale protected write denied; refresh cannot restore revoked grant |
| M06 registration/transfer | identity, guardian/placement/subjects, durable roll, receipt, audit/outbox | overlap/roll/capacity conflict rolls back selected operation |
| M09 staff/HR | exclusive subtype/appointment, approved leave/entitlement decision, event, receipt, audit/outbox | future-effective change not applied early; repeated reversal no double debit/credit |
| M10/11 admission | application/plan/hold validation, M06 enrollment, confirmation, consume own hold, audit/outbox | own hold counted once; reversal cannot delete historical enrollment/roll |
| M14/15 routine import/publish | canonical draft and exact coverage, slot constraints, published revision, audit/outbox | immutable candidate hash must match; any hard conflict blocks publication |
| M18/19 paper import | pinned question versions/options/order, approved exam context, exact candidate hash, draft sets, audit/outbox | all selected set drafts atomic, no silently relaxed constraint; no public bank/answer leak |
| M20 exam publish | exact session/schedule/room/candidate/duty versions, resources, status, audit/outbox | actual time overlaps across resource scope fail; old source snapshots remain |
| M20 marks apply | current revision, valid component/status, marks history, approval snapshot invalidation for pending consumer, audit/outbox | preview before commit, all selected import atomic; exact operation replay safe |
| M21 publish/revise | approved batch exact approval set/rule snapshot, result versions, publication state, audit/outbox | pending stale batch denied; old published revision retained |
| M16/22/23 issue | current source authorization, number allocation, immutable issue/snapshot and typed receipt, audit/outbox | retry rendering outside transaction with same receipt; do not issue second number; file checksum verified before delivery |
| M24 plan publish | exact M20 session/room booking, eligible candidates and layout snapshot, assignments, current plan, audit/outbox | no duplicate seat/candidate, shortage visible; lock preserved; no independent booking |
| M27 promotion | approved exact preview, M06 target enrollment/subjects/roll/receipt per student, M27 links, audit/outbox | selected batch all-or-nothing; no active-year switch; no unsafe history reversal |

## Canonical mark snapshot / hashing proposal (version 1)

Use UTF-8 canonical JSON with sorted object keys, arrays explicitly ordered by stable UUID string (candidate_subject_id, exam_component_id, mark_id), UUID lowercase, decimal marks encoded as fixed-scale strings (NUMERIC(8,2)), null explicitly distinct from "0.00", assessment status exact allowlist, no NaN or binary float. Include school/exam/exam_subject IDs, approved revision, exact grading/rule profile IDs and component definition snapshot; hash SHA-256 of canonical bytes. Do not include transient actor display strings or mutable school profile data. `marks_approvals` stores approved exact payload and digest; M21 ordered manifest includes exact subject/approval/hash references plus pinned batch rule snapshot. Verification repeats current source and approval check before publish; correction creates new revision and pending batches become stale. Existing published results remain historical, not recalculated. Exact schema and hash test vectors require owner review and implementation tests; this is not a cryptographic attestation of an implemented system.

## Events / receipts

Reuse M04 SC-DB-021/022 exact existing envelope (event_id, institution_id, event_type, schema_version, source_module, entity_type, entity_id, configuration_version, academic_scope, changed_fields, actor_id, occurred_at, correlation_id, change_reference). Never embed private fields, raw secrets, signed URLs or marks/answers in events. Persist in same transaction, dispatch after commit, at-least-once delivery with idempotent consumer effects. Authorization is not granted by event. Out-of-order consumers re-read authorized current source. Idempotency key stable owner operation and item identity; same key and request fingerprint returns the same authorized outcome, mismatch conflict; do not create receipt for failed transaction. External artifact status pending/ready/failed separately; rollback reconciles orphaned staged file. Cache revocation guard synchronous, not delayed.

## Migration approach (documentation only)

`16_Migration_Dependency_Plan.csv` derives parent-component topological order from all registered FK edges. Cyclic strongly connected components must be broken by staged table creation and later FK installation/backfill. Special school → logo/media, school → users, CMS central item ↔ versions, M04 ↔ M12/M20 and exam/paper relationships are not resolved by fake rows or silent null weakening. Resolve required fields on legacy records by authorized backfill; constraint validation and rollback rehearsal on empty and representative data after Phase 01 approval. Exact Django app ownership and supported PostgreSQL version, btree_gist/exclusion support, query plans and migrations remain implementation gates. No SQL executed.
