# M11-01 — Function List | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Scope and ownership
Public admission form, private attachments, secure application tracking and office processing through the same M10 canonical workflow. No new student master, payments, SMS, guardian portal or public decision mutation.

M11 delegates admission state, identity, seat, placement and conversion to M10/M06, reads M12 academic context, M04 configuration and M01/M02 published projection. Because M12 is drafted in the same batch, use M12 contract as proposed, not approved. M25 student portal is downstream only. Public workflow is not permitted until security/media/recovery policy configured and tested.

## Function register
| Function ID | Page | Function | Owner / source | Workflow | Acceptance fixture |
| --- | --- | --- | --- | --- | --- |
| OA-F-001 | P01 | Read open public session | M04 year, M10 session, M02 publication | Return published allowlisted sessions within inclusive local dates; otherwise omit or display closed notice | No draft/finalized session appears as accepting applications |
| OA-F-002 | P01 | Resolve valid class choices | M12 class/medium/shift and M10 quota | Intersect published choices with active academic combinations; do not promise a seat | Archived class not selectable; missing dependency not unlimited |
| OA-F-003 | P01 | Show approved application instructions | M01/M02 publication | Render approved school-specific rules and document checklist; no invented selection procedure | Unpublished instructions never exposed |
| OA-F-004 | P02 | Validate applicant identity | M06 validators | Validate complete names, date, gender and conditional identifiers on server | Invalid DOB or missing required name rejected |
| OA-F-005 | P02 | Validate guardian and address | M06/M10 | Require explicit primary guardian relationship and phone, address; no assumed identity merge | Missing primary contact rejected |
| OA-F-006 | P02 | Stage photo privately | Shared private media | Validate MIME/signature, size policy, staging owner and expiry | Invalid or cross-session file denied |
| OA-F-007 | P02 | Stage supporting documents privately | Shared private media | Apply approved document types and per-type policy; bind file handles to submission session | Upload cannot mark a document verified |
| OA-F-008 | P02 | Review application and declaration | M10 snapshot validators | Review normalized payload, explicit declaration version, input fingerprint | Unchecked declaration rejects submission |
| OA-F-009 | P02 | Submit atomic online application | M10 canonical create service | Server assigns ONLINE, common ADM sequence, complete snapshot, token hash, receipt and outbox in one commit | Rollback leaves no committed application or usable credential |
| OA-F-010 | P02 | Prevent duplicate submission on retry | M10 operation receipt | Bind operation nonce to session and fingerprint; retry same request returns existing reference; conflicting payload rejected | Two requests with same key create one app |
| OA-F-011 | P02 | Flag potential duplicates for office | M10 admission_reviews, M06 identity | Flag private candidate references for authorized review only; public response generic | Matching phone never auto merges |
| OA-F-012 | P03 | Issue initial tracking credential | OA token service | Deliver high entropy secret only once through protected response; no plaintext stored | Database and logs contain no raw secret |
| OA-F-013 | P03 | Generate public receipt | M10 application source | Show reference and accepted timestamp; receipt is not admission confirmation | No student code or enrolled label before conversion |
| OA-F-014 | P04 | Verify tracking credential | OA token service | Check reference, hash, expiry, revoked state, school and rate policy | Wrong or expired credential fails with generic response |
| OA-F-015 | P04 | Render safe status | M10 canonical lifecycle | Read own application; map internal state to approved public vocabulary; omit internal reviews/other candidates | Applicant cannot enumerate other applications |
| OA-F-016 | P04 | End tracking session | OA auth context | Invalidate session; no-store response; require new verification | Back button does not expose confidential data |
| OA-F-017 | P05 | Display correction request | M10 revision review | Show only explicitly allowed current-revision fields and public instruction | Stale request is not editable |
| OA-F-018 | P05 | Submit correction snapshot | M10 edit service | Revalidate material changes; increment revision; invalidate affected review/approval/hold under B-12 | Verified replacement document is unverified |
| OA-F-019 | P05 | Resubmit for office review | M10 shared transition | Use allowed transition for returned application; no self-approval | Applicant cannot change decision or seat allocation |
| OA-F-020 | P06 | Find online applications | M10 shared list | Apply source ONLINE and authorized session/scope filters; stable sort | Manual records excluded from filtered queue |
| OA-F-021 | P06 | Review and verify application | M10 canonical review | Use shared office profile, identity and document review; bind current fingerprint | Upload alone never verifies |
| OA-F-022 | P06 | Record applicable selection result | M10 decision workflow | Authorized import/record with preview, row matching, reason, revision and idempotency; no lottery generator | Invalid reference causes safe row rejection or approved atomic batch policy |
| OA-F-023 | P06 | Manage waiting list and decisions | M10 decision service | Selected/waiting/approve/reject only under applicable school policy and M05 authorization | Selected is not enrolled |
| OA-F-024 | P06 | Convert approved application | M10/M06 shared conversion | Use B-11–B-14 lock, capacity and reversal contracts; no direct public conversion | Concurrent last seat: one commit |
| OA-F-025 | P07 | Revoke tracking credential | OA token service | Verify authority and application; revoke current token and active tracking sessions; append audit | Revoked token cannot track |
| OA-F-026 | P07 | Reissue tracking credential | OA token service | Require documented verified identity and permitted action; atomically revoke old and issue one new token | Old token fails; no plaintext credential logs |
| OA-F-027 | P08 | Generate online admission status report | M10 report service | Use canonical applications source ONLINE and approved status definitions | Count distinct applications, not joins to documents |
| OA-F-028 | P08 | Export authorized report | M04 branding, M05 permissions | Recheck export authority, scope and private columns; protected artifact | Unauthorized export and direct URL denied |

## Proposed decisions and dependencies
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| OA-D01 | Tracking credential and safe status | Use opaque >=128-bit CSPRNG secret, hash unique; one-time display; reference+secret via POST, no URL; verified short session with no-store | Token column exists in Master; TTL and session mechanism are proposed not statutory | Approve design; cryptographic implementation, brute-force controls in Phase01/05 |
| OA-D02 | Expiry and recovery | Propose expiry no later than session finalization plus explicitly approved recovery window; if no configured expiry policy, do not enable public tracking. Reissue only after verified office identity and audit; old sessions invalidated | Avoid inventing institutional retention or fixed credential duration | Institution determines duration and verification evidence before public release |
| OA-D03 | Public form resource controls | Server-side rate policy for submit/track/upload per trusted request context; private quarantined files, allowed types and explicit size limits; reuse approved shared staging policy | No arbitrary file size, no public document URL | Confirm size/rate/retention values before implementation |
| OA-D04 | Tracking status and correction | Whitelist public status vocabulary mapped to canonical M10 states; only approved current-revision correction fields; no public decision mutation | M10 lifecycle authoritative; public copy school-approved | Copy and exact recovery/correction permission in STEP00.07 |
| OA-D05 | Declaration evidence | Persist M02 publication/version reference, accepted time and application revision in proposed shared evidence object; require new declaration when material changes | Master requires boolean, evidence extension proposed | STEP00.06 normalize against shared audit before adding table |
| OA-D06 | Selection handling | Record/import only authorized school-supplied results, preview errors and require authorized apply; no automated selection procedure invented | Selection procedure school-specific; M10 canonical transitions | Owner/school specifies policy and atomicity before Phase05 |

## Common guard
All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 scope acceptance boundary

The 10-step register preserves every R1 function ID. The candidate action matrix in 02 is normative for this R2 review. No new business function is introduced by the added guard, test or contract detail. Shared owner mutation stays with the approved owner; no duplicate write service.
