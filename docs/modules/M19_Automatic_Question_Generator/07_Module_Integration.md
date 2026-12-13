# M19-07 — Module Integration | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Logical contracts (not APIs or grants)
| Contract | Provider/consumer | Operation | Request | Response | Failure and ownership |
| --- | --- | --- | --- | --- | --- |
| AG-INT-001 | M20 | Exam and exclusion context (future) | exam_subject, excluded exam IDs | exact authorized context/usage history, marks/duration, syllabus refs/revision | Unknown not empty; no dummy context |
| AG-INT-002 | M13 | Syllabus and chapter applicability | pinned M20 link and chapter/topic IDs | eligible exact hierarchy | Out-of-syllabus excluded |
| AG-INT-003 | M12 | Blueprint applicability | class/subject/medium/group context | authorized combination and revisions | Reject wrong tuple |
| AG-INT-004 | M17 | Candidate pool | type/syllabus/scope, exclusion policy | approved eligible version IDs, marks, difficulty, stable option IDs | No synthetic content; no raw answers in diagnostics |
| AG-INT-005 | M18 | Source fixed questions | source paper IDs/revisions, lock selection | exact pinned rows and option map | Preserve locked items; no stale source |
| AG-INT-006 | M18 | Atomic draft import | candidate sets, hashes, current revisions, operation ID | all draft IDs or issue | M18 owner only; all sets atomic |
| AG-INT-007 | M18 | Review/export handoff | draft, revision, permission | review reference, authorized artifact | M19 no direct approval/publication |

## Shared envelope
Reuse M05 actor, school_id, action, object scope, request/operation ID, expected revision, correlation ID and existing approved audit/outbox contract; no parallel event bus. New event names are candidate only, reconcile canonical registry before implementation. Read operations return source revision, freshness, status; writes include outcome, object ID, new revision, receipt, field errors. Authorization evaluated at service and object levels, not only UI.

## Transaction / retry
Resolve and authorize all refs, acquire owner locks in stable school→year→object order (plus existing M06/M10 ordering if applicable), recheck revision and dependencies, write owner records and shared audit/receipt in one transaction; external rendering/job execution after commit. Compare operation payload on retry; conflict if different. Outbox events omit private answers, PII, credentials and leave reasons. Revalidate source at apply/approval, do not use stale candidates.

## Carry-forward dependency
Blueprint topic/cross-set policy persistence, candidate and solver status/time/cancellation metadata, exact seed/replay receipt; M20 authority and exclusion source.
