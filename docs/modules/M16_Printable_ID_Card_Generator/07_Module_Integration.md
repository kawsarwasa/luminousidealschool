# M16-07 — Module Integration | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Logical contracts (not APIs or grants)
| Contract | Provider/consumer | Operation | Request | Response | Failure and ownership |
| --- | --- | --- | --- | --- | --- |
| ID-INT-001 | M04 | School branding | school, effective date | approved school name/logo refs and revision | No replacement logo or missing required fields |
| ID-INT-002 | M06 | Student holder projection | student ID, school/year/date | name, code, class/section, allowed photo ref, eligibility/revision | No guardian private fields; deny wrong scope |
| ID-INT-003 | M07/M08/M09 | Staff holder projection | staff ID, school/date | name, code, designation, allowed photo ref, eligibility/revision | Canonical staff ID; no salary/NID |
| ID-INT-004 | M05 | Template and issue authorization | actor, action, holder/template scope | allow/deny, approval requirement | Default deny; current permissions at download |
| ID-INT-005 | Shared media | Render/store issued artifact | issued ID, pinned snapshot/template and renderer refs | private file ID/checksum or render error | Retry without new issuance |
| ID-INT-006 | M03 | Issue metrics | school, authorized scope, date | issued/replaced/failed render counts | No private data in dashboard |

## Shared envelope
Reuse M05 actor, school_id, action, object scope, request/operation ID, expected revision, correlation ID and existing approved audit/outbox contract; no parallel event bus. New event names are candidate only, reconcile canonical registry before implementation. Read operations return source revision, freshness, status; writes include outcome, object ID, new revision, receipt, field errors. Authorization evaluated at service and object levels, not only UI.

## Transaction / retry
Resolve and authorize all refs, acquire owner locks in stable school→year→object order (plus existing M06/M10 ordering if applicable), recheck revision and dependencies, write owner records and shared audit/receipt in one transaction; external rendering/job execution after commit. Compare operation payload on retry; conflict if different. Outbox events omit private answers, PII, credentials and leave reasons. Revalidate source at apply/approval, do not use stale candidates.

## Carry-forward dependency
Template approval revision, card-number allocation, replacement lineage and idempotent bulk receipt, artifact checksum/retry state; no RFID objects.
