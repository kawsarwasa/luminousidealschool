# STEP 00.06 R2 — 18 reconciliation decisions

These are logical design proposals for owner review, not approval of new requirements or migrations. Retain every earlier approved decision.

## D006-01 — Module-qualified identifiers

All 1295 rows canonical key module:local ID. 20 AD-BR bare collisions preserved; prohibit unqualified use in consolidated registry.

**Remaining gate:** All original local IDs retained; STEP 00.07 audits all other identifier families.

**Planned acceptance fixture:** Check same bare AD-BR-001 maps to two distinct keys.

## D006-02 — CMS authoritative publication

Typed top-level records reference cms_content_items; same-item draft/published pointer, immutable snapshot contains localized fields/attachments; menu/home layout one central aggregate per type, child rows captured in snapshot. Effective expiry in central item; typed status read-only projection.

**Remaining gate:** Exact bilingual/alt-text and route slug reservation backfill, consent revocation schema & type enum require review; no fabricated legacy state.

**Planned acceptance fixture:** Publish V2; V1 and media remain; draft not publicly visible; wrong-item pointer blocked.

## D006-03 — Staff core / effective appointment

Adopt 3 shared staff core proposals, workload history and HR workflow/leave decisions; later overlays in dictionary. M07/M08 invoke shared core; M09 owns effective HR appointment and event; mutually exclusive teacher/employee.

**Remaining gate:** Normalize NID outer whitespace/Bangla digits only per B-02; inspect legacy collisions before DB unique predicate, no automatic merge.

**Planned acceptance fixture:** Concurrent registrations distinct STF codes; opposite type reuse blocked; future separation effective only on date.

## D006-04 — Capacity / durable roll / promotion

M10 seat hold and M06 durable roll distinct. Preserve KPI018 max(0,C-O); admission available=min(max(0,C-O-R_all),max(0,S-A-R_s)); promotion uses physical available only. M27 delegates atomic M06 enrollment and receipt.

**Remaining gate:** Physical lock graph and database tests remain Phase 01; exact institution rules must be configured.

**Planned acceptance fixture:** C50 O35 R8 S20 A12 Rs3 -> KPI15, physical7, quota5, admission5. Own hold conversion keeps counts coherent.

## D006-05 — Grant-specific scope

Same-school, same-role composite FK pairs to user_roles and role_permissions; class_section/class_subject pair matches actual assignment. Derived views never authorization; revocation guard before commit.

**Remaining gate:** Complete canonical action registry/permission fixture in STEP 00.07.

**Planned acceptance fixture:** VI-A Mathematics and VII-B English do not authorize VI-A English.

## D006-06 — Date intervals and leave

Half-open enrollment/subject/appointment/availability ranges where approved. Leave/duty inclusive date inputs; no overlapping approved leave, counted dates frozen. Calendar version points to effective M04 configuration snapshot (proposed).

**Remaining gate:** PostgreSQL range/exclusion and inclusive end+1 boundary implementation verification; exact source calendar applicability.

**Planned acceptance fixture:** Adjacent half-open dates valid; same-day duty allowed; repeat leave reversal restores zero.

## D006-07 — Exam context and session

Propose exam_sessions, exam_schedule_jobs, exam_room_bookings, exam_eligibility_decisions. Session revision pins schedules; actual time conflict across rooms/candidates/teachers; M24 books no independent room. Supersede session and effective seat plan under owner locks; old documents retained, new issuance current revision only.

**Remaining gate:** Exact session merge/split correction and approved roster/schedule workflow; permission/test in 00.07; solver time/capacity testing later.

**Planned acceptance fixture:** Two overlapping room bookings fail; corrected published session invalidates current issue readiness but not old snapshot.

## D006-08 — Mark approval hash

Store immutable exact marks_snapshot + rule_version_snapshot + reviewed_revision + hash version on marks_approvals; M21 link table stores approved subject refs; recheck before process/approve/publish.

**Remaining gate:** Canonical serialization fixture documented; exact status allowlist and implementation checksum/security tests pending.

**Planned acceptance fixture:** Zero is a recorded mark, missing is NULL; correction advances revision and prevents stale result publication.

## D006-09 — Result rules and publication

Use exact decimal and versioned M04/M20 rule profiles; pin complete approval set and rule snapshot; current published result one per candidate, historical immutable. No invented GPA or merit formula.

**Remaining gate:** Actual school grade bands, optional subject/pass/weight/tie policies and rounding must be approved; STEP 00.07 hand-calculated fixtures.

**Planned acceptance fixture:** Grade-only GPA NULL; missing required marks block publication; historical result unchanged after new rule.

## D006-10 — Issued document snapshot

Propose M04 shared school-wide sequence and typed issue receipt; preserve M16 distinct approved ID layout and M04 shared template/signature authorization for other docs. Immutable source/template/signature/media snapshot; retry same issue; supersession/revocation status; no overwriting artifacts.

**Remaining gate:** Document prefix/number policy and print calibration require owner review; artifact access and retention later.

**Planned acceptance fixture:** Reprint after branding change returns original checksum; same operation produces one document number.

## D006-11 — Routine/question/seat solver

Propose routine_version_scopes and job input/candidate hashes, revision metadata. Keep M14/M18 canonical owner import; M24 owns seat assignment. Exact hard constraints; timeout/unknown differs infeasible; locks retained; no silent relax.

**Remaining gate:** Solver limits, soft scoring, blueprint rule schema and deterministic replay fixtures; implementation benchmark pending.

**Planned acceptance fixture:** Locked slot/question/seat remains; no insufficient pool output silently approved.

## D006-12 — Events and receipts

Reuse 14-field event envelope and M04 outbox/delivery; atomically source+audit+event; M06 student receipt, M09 shared staff receipt, M10 conversion receipt, explicit job and document receipts. No duplicate audit table.

**Remaining gate:** Exact canonical event/action registry and infrastructure retention/dispatch implementation later.

**Planned acceptance fixture:** Rollback no effective event; same key same hash returns prior authorized result; different hash conflict.

## D006-13 — Tenant FKs / bootstrap

220 table candidate dictionary includes explicit same-school composite targets and global exemption for education_boards,permissions,schools; special schools logo/seal points to same-school media; SCC migration order register.

**Remaining gate:** Exact DDL and Django migration cycle rehearsal; optional bootstrap refs may be temporarily NULL only by approved migration.

**Planned acceptance fixture:** Cross-school parent fails; school bootstrap valid without fake references.

## D006-14 — Constraint / index design

PK, composite tenant target and FK rows for all candidate objects; exact high-risk unique/interval/check candidates plus normalized explicit keys and source-rule rows; index register removes exact duplicates and marks covered-index review.

**Remaining gate:** Full translation of remaining prose constraints, exact predicates/status enums, supported PostgreSQL version, query plans and exclusion extension tests.

**Planned acceptance fixture:** No duplicate unique index; null-section combinations reject duplicates; range boundaries correct.

## D006-15 — Master rule catalogue

All 1295 original BR/BRX bodies from 27 modules present; early 556 source rows verified, module-qualified IDs preserved; source precedence and accepted decisions retained.

**Remaining gate:** Remaining DB/integration rule reconciliation before STEP 00.06 acceptance; action permission and per-action acceptance mapping at STEP 00.07. BR register is not all possible rules.

**Planned acceptance fixture:** Every BR key resolves exact source row; preserve 20 collisions as distinct module-qualified keys.

## D006-16 — Security/retention

Private files by default; source owner authorizes downloads, no URL or raw credential in event; 24h staging only where already accepted; history/issue evidence protected.

**Remaining gate:** Institution-approved durable retention and legal requirements not verified; no destructive disposal until policy approved.

**Planned acceptance fixture:** Staging expiry does not remove committed snapshot or historical reference.

## D006-17 — Academic/curriculum lifecycle

Class subject status/revision guard, parent version + fingerprint for curricula/syllabuses, named review table proposed; M13 owns syllabus content, M20 owns exam binding; no rewriting historical approved combination.

**Remaining gate:** Confirm precise group/medium applicability, archive dependencies, review states, old version mapping and backfill.

**Planned acceptance fixture:** Old syllabus/question versions pinned; archive blocks new use but historical reference resolves.

## D006-18 — Scope exclusions

M16 printable only; five RFID tables excluded; M03/M25/M26 no independent domain tables; 2 M05 derived views not grant authority. No payment/SMS/attendance/online exam/AI generation or payroll features.

**Remaining gate:** Scope approved; implementation must preserve original design, assets and no excluded functionality.

**Planned acceptance fixture:** No physical RFID table in candidate set; portal writes delegate owner services.
