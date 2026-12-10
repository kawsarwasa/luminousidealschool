# M11-06 — Business Rules | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Lifecycle
Session: reuse B-10 draft→open→closed→finalized; cancelled only by B-10 explicit conditions. Public submit requires open + valid date. Application: reuse M10 canonical states and allowed transitions; public view is a projection, not a second lifecycle. Correction is allowed only from an explicit office return/current-revision context. Submitted/selected/approved are not admitted; confirmed link alone (unless reversed) supplies admitted outcome. Tracking credential: issued/valid (derived from expiry and revoke timestamps) → expired or revoked; replacement new token, not un-revoke. No separate student portal access.

## Business rules and concrete acceptance fixtures
| Rule ID | Source/decision | Rule | Fixture | Expected |
| --- | --- | --- | --- | --- |
| OA-BR-001 | B-10 | New application only open session and inclusive configured local dates | Closed or expired session with browser form open | Reject submission; no app created |
| OA-BR-002 | B-10 | Existing verified applications may be processed after close before finalize under valid year/quota | Closed but valid approved existing app | Delegate M10 conversion; no new public app |
| OA-BR-003 | B-10 | Finalized or cancelled session cannot mutate application workflow except approved explicit correction policy | Finalized session request | Reject; preserve history |
| OA-BR-004 | B-12 | Same school-wide ADM sequence and immutable ONLINE flag | Client sends MANUAL or another school | Ignore/reject tampered source/context; no wrong school writes |
| OA-BR-005 | B-12 | Application required fields complete before durable submission | Missing primary guardian or required document | Reject; no partial committed snapshot |
| OA-BR-006 | B-12 | Exactly one primary guardian with valid phone | Two primary flags | Reject before approval; no silent preference |
| OA-BR-007 | B-12 | Document upload does not verify document | Uploaded file exists, no office review | Unverified status remains |
| OA-BR-008 | B-12 | Material correction increments revision and invalidates affected evidence/approval/hold | Replace file after review | Prior review cannot authorize conversion |
| OA-BR-009 | B-12 | Duplicate candidate is office-only, no automatic merge | Same birth number or shared phone | Flag as allowed, public response generic |
| OA-BR-010 | B-11 | No seat promised by application or selection | Open session and application submitted | Receipt says application only |
| OA-BR-011 | B-11 | One live hold tied to reviewed placement, 24h policy | Expired own hold at confirmation | No entitlement; recheck live free seats |
| OA-BR-012 | B-13 | One canonical conversion per application, retry returns existing result | Same operation and fingerprint twice | One admission_enrollments link |
| OA-BR-013 | B-13 | No same-app reconversion after reversal; downstream unsafe history blocks reversal | Confirmed app reversed then retry | Reject new conversion; retain original roll/history |
| OA-BR-014 | B-14 | Keep physical vacancy and reservation-aware/quota metrics separate | C=50,O=35,R=8,S=20,A=12,Rs=3 | Physical15, aware7, quota5, effective5 |
| OA-BR-015 | B-16 | Shared lock order guard→operation/application→identity→sections sorted→quotas sorted→reservation/children/roll | Expiry and conversion concurrent | No reversed order; correct one outcome; runtime test pending |
| OA-BR-016 | OA-D01 | Tracking secret high entropy, hash only, never URL/log or public analytics | Inspect issued receipt and token storage | One-time protected secret; no plaintext in durable DB/log |
| OA-BR-017 | OA-D01 | Reference alone never authenticates | Request with valid ADM reference but no secret | Generic denied response |
| OA-BR-018 | OA-D01 | All invalid tracking cases indistinguishable to unauthenticated caller | Unknown app vs expired token | Same safe response class, no existence leak |
| OA-BR-019 | OA-D02 | Token valid only for exact school/application and unrevoked unexpired state | Use another school token or expired token | Denied, no status payload |
| OA-BR-020 | OA-D02 | Reissue revokes old credential and sessions atomically | Old token after reissue | Cannot authenticate; one replacement secret |
| OA-BR-021 | OA-D02 | Lost token recovery requires verified office identity, not matching phone alone | Caller supplies shared phone | No automatic reissue |
| OA-BR-022 | OA-D03 | Public apply/upload/track rate and resource limits configured and verified, no guessed threshold | Burst requests / oversized payload | Controlled throttling; no unlimited upload |
| OA-BR-023 | OA-D03 | Private file handles bound to staging context and intended application | Reuse another applicant staged object | Denied; no private URL leak |
| OA-BR-024 | OA-D03 | Abandoned staging expires under approved policy; committed files not removed by staging cleanup | Cleanup after commit | Committed attachment retained; orphan staging only cleaned |
| OA-BR-025 | OA-D04 | Public view shows only approved status and correction-safe fields | Office review contains private duplicate candidate | Public response omits candidate/evidence |
| OA-BR-026 | OA-D04 | No applicant status changes except correction explicitly permitted | Applicant submits decision=approved | Reject; no direct state escalation |
| OA-BR-027 | OA-D05 | Public declaration version captured at submission | Declaration updated after form opened | Reject stale declaration; redisplay approved revision |
| OA-BR-028 | OA-D05 | Idempotent submit does not issue a fresh raw token on retry | Network loss after commit | Return authorized safe receipt recovery; office reissue if credential lost |
| OA-BR-029 | OA-D06 | Selection import uses canonical existing decisions and row validation; no algorithm/lottery invented | Duplicate reference in import | Reject duplicate preview; no silent overwrite |
| OA-BR-030 | OA-D06 | Approval authority and revision rechecked at apply time | Review permission revoked after preview | Deny; no decision or audit success event |
| OA-BR-031 | OA-D06 | Public applicant credential does not grant student portal access | Token used at portal | Denied by M05 |
| OA-BR-032 | B-16 | Report permission rechecked at export and download; correct data scope | Grant revoked after generation | Download denied |
| OA-BR-033 | B-16 | Events contain no raw guardian phone, secret, private URL or birth number | Inspect event payload | Only safe reference/context; sensitive data absent |
| OA-BR-034 | B-16 | Rollback required shared writes removes any successful status and event | Injected failure during submission | No committed app/credential/event; orphan staged file cleaned later |

## Decision register — proposed only
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| OA-D01 | Tracking credential and safe status | Use opaque >=128-bit CSPRNG secret, hash unique; one-time display; reference+secret via POST, no URL; verified short session with no-store | Token column exists in Master; TTL and session mechanism are proposed not statutory | Approve design; cryptographic implementation, brute-force controls in Phase01/05 |
| OA-D02 | Expiry and recovery | Propose expiry no later than session finalization plus explicitly approved recovery window; if no configured expiry policy, do not enable public tracking. Reissue only after verified office identity and audit; old sessions invalidated | Avoid inventing institutional retention or fixed credential duration | Institution determines duration and verification evidence before public release |
| OA-D03 | Public form resource controls | Server-side rate policy for submit/track/upload per trusted request context; private quarantined files, allowed types and explicit size limits; reuse approved shared staging policy | No arbitrary file size, no public document URL | Confirm size/rate/retention values before implementation |
| OA-D04 | Tracking status and correction | Whitelist public status vocabulary mapped to canonical M10 states; only approved current-revision correction fields; no public decision mutation | M10 lifecycle authoritative; public copy school-approved | Copy and exact recovery/correction permission in STEP00.07 |
| OA-D05 | Declaration evidence | Persist M02 publication/version reference, accepted time and application revision in proposed shared evidence object; require new declaration when material changes | Master requires boolean, evidence extension proposed | STEP00.06 normalize against shared audit before adding table |
| OA-D06 | Selection handling | Record/import only authorized school-supplied results, preview errors and require authorized apply; no automated selection procedure invented | Selection procedure school-specific; M10 canonical transitions | Owner/school specifies policy and atomicity before Phase05 |

## Transaction and failure logic
Submit: trusted school/session context → public request/resource validation → stage private media → canonical operation lock and session validation → M10 application sequence + snapshot + declaration evidence + token hash + safe audit/outbox in a single DB transaction. Media promotion must be idempotent and protected; orphan cleanup does not delete committed media. Public secret is returned once after commit; lost response requires verified recovery, not automatic plaintext replay. Correction: verified session → application lock/current revision → check permitted fields → atomically replace snapshot references, increment revision and invalidate affected reviews/hold; follow B-11 order before section/quota/reservation locks. Tracking: validate hash, expiration and revocation, issue scoped protected session; no app data before authentication. Reissue: office security guard → application → token rows; revoke old credential and sessions atomically before issuing new secret. Office conversion/reversal delegate B-10–B-14; M06 owns enrollment and roll; M05 provisioning separate. No applicant can call approval or conversion endpoint.

## Rule test register
| Test ID | Rule ID | Fixture | Expected | Execution status |
| --- | --- | --- | --- | --- |
| OA-T-001 | OA-BR-001 | Closed or expired session with browser form open | Reject submission; no app created | Planned; not executed |
| OA-T-002 | OA-BR-002 | Closed but valid approved existing app | Delegate M10 conversion; no new public app | Planned; not executed |
| OA-T-003 | OA-BR-003 | Finalized session request | Reject; preserve history | Planned; not executed |
| OA-T-004 | OA-BR-004 | Client sends MANUAL or another school | Ignore/reject tampered source/context; no wrong school writes | Planned; not executed |
| OA-T-005 | OA-BR-005 | Missing primary guardian or required document | Reject; no partial committed snapshot | Planned; not executed |
| OA-T-006 | OA-BR-006 | Two primary flags | Reject before approval; no silent preference | Planned; not executed |
| OA-T-007 | OA-BR-007 | Uploaded file exists, no office review | Unverified status remains | Planned; not executed |
| OA-T-008 | OA-BR-008 | Replace file after review | Prior review cannot authorize conversion | Planned; not executed |
| OA-T-009 | OA-BR-009 | Same birth number or shared phone | Flag as allowed, public response generic | Planned; not executed |
| OA-T-010 | OA-BR-010 | Open session and application submitted | Receipt says application only | Planned; not executed |
| OA-T-011 | OA-BR-011 | Expired own hold at confirmation | No entitlement; recheck live free seats | Planned; not executed |
| OA-T-012 | OA-BR-012 | Same operation and fingerprint twice | One admission_enrollments link | Planned; not executed |
| OA-T-013 | OA-BR-013 | Confirmed app reversed then retry | Reject new conversion; retain original roll/history | Planned; not executed |
| OA-T-014 | OA-BR-014 | C=50,O=35,R=8,S=20,A=12,Rs=3 | Physical15, aware7, quota5, effective5 | Planned; not executed |
| OA-T-015 | OA-BR-015 | Expiry and conversion concurrent | No reversed order; correct one outcome; runtime test pending | Planned; not executed |
| OA-T-016 | OA-BR-016 | Inspect issued receipt and token storage | One-time protected secret; no plaintext in durable DB/log | Planned; not executed |
| OA-T-017 | OA-BR-017 | Request with valid ADM reference but no secret | Generic denied response | Planned; not executed |
| OA-T-018 | OA-BR-018 | Unknown app vs expired token | Same safe response class, no existence leak | Planned; not executed |
| OA-T-019 | OA-BR-019 | Use another school token or expired token | Denied, no status payload | Planned; not executed |
| OA-T-020 | OA-BR-020 | Old token after reissue | Cannot authenticate; one replacement secret | Planned; not executed |
| OA-T-021 | OA-BR-021 | Caller supplies shared phone | No automatic reissue | Planned; not executed |
| OA-T-022 | OA-BR-022 | Burst requests / oversized payload | Controlled throttling; no unlimited upload | Planned; not executed |
| OA-T-023 | OA-BR-023 | Reuse another applicant staged object | Denied; no private URL leak | Planned; not executed |
| OA-T-024 | OA-BR-024 | Cleanup after commit | Committed attachment retained; orphan staging only cleaned | Planned; not executed |
| OA-T-025 | OA-BR-025 | Office review contains private duplicate candidate | Public response omits candidate/evidence | Planned; not executed |
| OA-T-026 | OA-BR-026 | Applicant submits decision=approved | Reject; no direct state escalation | Planned; not executed |
| OA-T-027 | OA-BR-027 | Declaration updated after form opened | Reject stale declaration; redisplay approved revision | Planned; not executed |
| OA-T-028 | OA-BR-028 | Network loss after commit | Return authorized safe receipt recovery; office reissue if credential lost | Planned; not executed |
| OA-T-029 | OA-BR-029 | Duplicate reference in import | Reject duplicate preview; no silent overwrite | Planned; not executed |
| OA-T-030 | OA-BR-030 | Review permission revoked after preview | Deny; no decision or audit success event | Planned; not executed |
| OA-T-031 | OA-BR-031 | Token used at portal | Denied by M05 | Planned; not executed |
| OA-T-032 | OA-BR-032 | Grant revoked after generation | Download denied | Planned; not executed |
| OA-T-033 | OA-BR-033 | Inspect event payload | Only safe reference/context; sensitive data absent | Planned; not executed |
| OA-T-034 | OA-BR-034 | Injected failure during submission | No committed app/credential/event; orphan staged file cleaned later | Planned; not executed |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 decision enforcement and edge-case fixtures (proposed)

| Decision | Topic | Controlling proposed enforcement | Function refs | Acceptance / pending policy |
| --- | --- | --- | --- | --- |
| OA-D01 | Credential proof | Reference+secret POST; compare stored hash in constant time; generic failure; no credential in URL, analytics, receipt export or audit. Session scoped to application and credential generation; revoke invalidates session immediately. | OA-F-012/014/015/016 | Wrong reference, wrong token, expired and revoked each return indistinguishable public denial; no PII in response. |
| OA-D02 | Expiry / reissue | No configured recovery/expiry policy = disable public tracking. Reissue by an authorized office user after recorded identity evidence; new secret once, invalidate old credential/session atomically. Lost submission response recovers reference only; no replay of secret. | OA-F-010/025/026 | Two concurrent reissues serialize; only most recent valid token works. Exact durations and verification evidence remain school policy. |
| OA-D03 | Resource guard | Require configured per-context submit/track/upload limits, document type/size whitelist, scan and quarantine. Never trust forwarded IP from untrusted proxy. Staged media scoped to session+purpose; cleanup checks durable references. | OA-F-006/007/009/014 | Oversize/wrong MIME/staging from another session denied; scan unavailable does not mark file safe. Thresholds and retention at implementation gate. |
| OA-D04 | Public status and revision | Public projection is allowlisted state, application reference and permitted correction instructions only; no other applicant, internal decision notes, marks or identity match. Correction requires unexpired scoped tracking session, current review+revision, explicit field mask and allowed M10 state. | OA-F-015/017/018/019 | Send extra placement or decision field: reject entire mutation. Stale correction after office review: conflict. Public copy separately approved. |
| OA-D05 | Declaration evidence | Bind exact M02 published declaration/version, normalized application fingerprint and revision; accept true explicitly. Reuse existing immutable operation/audit evidence if sufficient, otherwise proposed evidence object. Reaccept if material content changes. | OA-F-008/009/018 | Declaration changes between preview and submit: require fresh acknowledgement. No new physical table approved until dictionary review. |
| OA-D06 | Selection input | Import only school-provided decision evidence under M05 permission; validate source, unique canonical reference, state, revision and decision mapping; preview before apply, proposed atomic batch, no automated lottery. | OA-F-022/023 | Duplicate/conflicting rows or stale revision reject apply and report row errors. Institutional selection method remains outside design assumptions. |
