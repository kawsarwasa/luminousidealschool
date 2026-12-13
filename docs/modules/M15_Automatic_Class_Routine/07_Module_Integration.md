# M15-07 — Module Integration | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Logical contracts (not APIs or grants)
| Contract | Provider/consumer | Operation | Request | Response | Failure and ownership |
| --- | --- | --- | --- | --- | --- |
| AR-INT-001 | M04 | Calendar input | year, shifts | working days, configured periods, holidays, revision | No configured calendar -> blocked |
| AR-INT-002 | M12 | Requirement input | year, sections, rooms | frequency, scope tuples, room capacity, revisions | Reject invalid tuple; null unknown |
| AR-INT-003 | M07/M09 | Teacher context | teacher IDs, dates | assignment, availability, workload policy, leave impact and revisions | Do not guess limits |
| AR-INT-004 | M14 | Source/fixed slots | source draft/version, revision | exact immutable slot list and lock flags | Preserve locked and out-of-scope slots |
| AR-INT-005 | M14 | Import complete candidate | job, candidate hash, current revisions, operation ID | draft ID/revision or blocking issue | Owner service validates current hard constraints |
| AR-INT-006 | M14 | Manual edit/review handoff | result draft, change or submit, revision | owner receipt/review ID | M15 cannot publish |
| AR-INT-007 | M03 | Authorized job metrics | scope, state, date range | job counts, status, issue count | No unauthorized totals |

## Shared envelope
Reuse M05 actor, school_id, action, object scope, request/operation ID, expected revision, correlation ID and existing approved audit/outbox contract; no parallel event bus. New event names are candidate only, reconcile canonical registry before implementation. Read operations return source revision, freshness, status; writes include outcome, object ID, new revision, receipt, field errors. Authorization evaluated at service and object levels, not only UI.

## Transaction / retry
Resolve and authorize all refs, acquire owner locks in stable school→year→object order (plus existing M06/M10 ordering if applicable), recheck revision and dependencies, write owner records and shared audit/receipt in one transaction; external rendering/job execution after commit. Compare operation payload on retry; conflict if different. Outbox events omit private answers, PII, credentials and leave reasons. Revalidate source at apply/approval, do not use stale candidates.

## Carry-forward dependency
Candidate storage/immutable hash and cancellation receipt, validated constraint schema, solver version and job limits; no new physical columns assumed.
