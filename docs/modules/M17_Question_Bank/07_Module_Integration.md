# M17-07 — Module Integration | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Logical contracts (not APIs or grants)
| Contract | Provider/consumer | Operation | Request | Response | Failure and ownership |
| --- | --- | --- | --- | --- | --- |
| QB-INT-001 | M13 | Curriculum hierarchy | curriculum/class/subject, chapter/topic IDs | exact approved curriculum subject and parent refs | No latest remap or wrong parent |
| QB-INT-002 | M12 | Academic applicability | year/class/medium/group/subject context | authorized applicable academic tuple | No wildcard null group |
| QB-INT-003 | M07/M05 | Author/reviewer scope | actor, class, subject, action | allow/deny and teacher ref | No student access; no default self approval |
| QB-INT-004 | M18/M19 | Eligible approved versions | exact exam syllabus/section type, actor scope | version IDs, marks/type/difficulty, component metadata, eligibility | No draft or archive for new use; answer access separate |
| QB-INT-005 | M18 | Historical usage | question/version ID, actor scope | pinned paper/set references and permitted states | No confidential exam info to unscoped actor |
| QB-INT-006 | Shared media | Private question components | version ID, staged file, purpose | validated media ref/revision | Do not expose public URLs |
| QB-INT-007 | M03 | Bank metrics | authorized scope, status | distinct question/version counts, timestamp | Missing source not zero |

## Shared envelope
Reuse M05 actor, school_id, action, object scope, request/operation ID, expected revision, correlation ID and existing approved audit/outbox contract; no parallel event bus. New event names are candidate only, reconcile canonical registry before implementation. Read operations return source revision, freshness, status; writes include outcome, object ID, new revision, receipt, field errors. Authorization evaluated at service and object levels, not only UI.

## Transaction / retry
Resolve and authorize all refs, acquire owner locks in stable school→year→object order (plus existing M06/M10 ordering if applicable), recheck revision and dependencies, write owner records and shared audit/receipt in one transaction; external rendering/job execution after commit. Compare operation payload on retry; conflict if different. Outbox events omit private answers, PII, credentials and leave reasons. Revalidate source at apply/approval, do not use stale candidates.

## Carry-forward dependency
Question author/actor provenance from shared audit or explicit schema, per-version type policy, review fingerprint, version-specific archival and secure graph/math rendering limits.
