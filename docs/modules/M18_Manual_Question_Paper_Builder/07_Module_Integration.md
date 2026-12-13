# M18-07 — Module Integration | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Logical contracts (not APIs or grants)
| Contract | Provider/consumer | Operation | Request | Response | Failure and ownership |
| --- | --- | --- | --- | --- | --- |
| MP-INT-001 | M20 | Exam subject authority (future) | exam_subject ID, actor | year, class, medium/group, subject, status, target marks/duration, syllabus IDs, revision | Until actual M20 available return DEPENDENCY_UNAVAILABLE; no fake row |
| MP-INT-002 | M13 | Pinned syllabus validation | M20 syllabus IDs, question curriculum subject/chapter/topic | exact compatible approved hierarchy and version | No implicit union or remap |
| MP-INT-003 | M17 | Eligible bank/version | scope, exact version IDs | approved eligible versions, marks/type, stable option IDs | Archive for new use blocks draft approval |
| MP-INT-004 | M04 | Template context | approved document template version, school context | immutable branding/layout revision | No latest template substitution |
| MP-INT-005 | M19 | Import validated sets | job, candidate hash, set rows, revisions, operation ID | all draft IDs or atomic failure | M18 owner service; no direct writes |
| MP-INT-006 | M20 | Paper correction/usage (future) | paper/version, exam subject, correction reason | authorized link, eligibility and usage status | No issued correction without M20 policy |
| MP-INT-007 | Shared media | Private artifact render | approved paper ID, artifact type, scope | private file/checksum or retryable failure | Separate key/scheme permission |

## Shared envelope
Reuse M05 actor, school_id, action, object scope, request/operation ID, expected revision, correlation ID and existing approved audit/outbox contract; no parallel event bus. New event names are candidate only, reconcile canonical registry before implementation. Read operations return source revision, freshness, status; writes include outcome, object ID, new revision, receipt, field errors. Authorization evaluated at service and object levels, not only UI.

## Transaction / retry
Resolve and authorize all refs, acquire owner locks in stable school→year→object order (plus existing M06/M10 ordering if applicable), recheck revision and dependencies, write owner records and shared audit/receipt in one transaction; external rendering/job execution after commit. Compare operation payload on retry; conflict if different. Outbox events omit private answers, PII, credentials and leave reasons. Revalidate source at apply/approval, do not use stale candidates.

## Carry-forward dependency
Approval content/template/exam fingerprint, correction lineage and operation receipts; exact M20 authority and shared document template version semantics; artifact render state.
