# M14-07 — Module Integration | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Logical contracts (not APIs or grants)
| Contract | Provider/consumer | Operation | Request | Response | Failure and ownership |
| --- | --- | --- | --- | --- | --- |
| MR-INT-001 | M04 | Calendar/period snapshot | year, shift, effective range | working day, period no, start/end/type, holiday date, source revision | Block unknown period/day; no inferred defaults |
| MR-INT-002 | M12 | Academic scope | year, section IDs | class/medium/group/shift, subject combinations, weekly periods, room capacity, revisions | NULL frequency unknown; explicit zero distinct |
| MR-INT-003 | M07 | Teacher eligibility | teacher, section, subject, effective date | assigned, availability, daily/weekly limits, assignment revision | Unknown or ineligible blocks |
| MR-INT-004 | M09 | Leave impact | teacher/date interval | approved leave dates and eligibility, revision; no private reason | Flag future affected slots; never rewrite published grid |
| MR-INT-005 | M15 | Apply candidate | candidate hash, source revision, scope, operation ID | routine draft ID/revision or issues | Atomic owner import; no direct publication |
| MR-INT-006 | M01/M25/M26 | Published routine projection | school, date, authorized dimension | effective published version, times, subject/teacher, allowed exception | No draft or private reasons |
| MR-INT-007 | M03 | Routine metrics | year, actor scope, date | scheduled class count, workload, source timestamp | No unavailable as zero |

## Shared envelope
Reuse M05 actor, school_id, action, object scope, request/operation ID, expected revision, correlation ID and existing approved audit/outbox contract; no parallel event bus. New event names are candidate only, reconcile canonical registry before implementation. Read operations return source revision, freshness, status; writes include outcome, object ID, new revision, receipt, field errors. Authorization evaluated at service and object levels, not only UI.

## Transaction / retry
Resolve and authorize all refs, acquire owner locks in stable school→year→object order (plus existing M06/M10 ordering if applicable), recheck revision and dependencies, write owner records and shared audit/receipt in one transaction; external rendering/job execution after commit. Compare operation payload on retry; conflict if different. Outbox events omit private answers, PII, credentials and leave reasons. Revalidate source at apply/approval, do not use stale candidates.

## Carry-forward dependency
Explicit version coverage/series lineage, review fingerprint and dated publication/supersession, lock order and exclusion design; M04 exact period policy binding; M14 exception approval/apply metadata.
