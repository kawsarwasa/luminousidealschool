# M13-06 — Business Rules | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Lifecycle
Proposed curriculum: draft → review → approved → archived/superseded for new-use disable, historical read retained; review return/reject returns to editable draft with evidence. Proposed syllabus: draft → review → approved → published → superseded; return/reject has evidence and requires new fingerprint. Approved content is immutable; corrections create new version. Review/publish actions are separate; exact state vocabulary and current publication context are CS-D01/D04 proposals. Exam link lifecycle belongs to M20; absent service = unavailable, never assumed editable.

## Business rules and concrete acceptance fixtures
| Rule ID | Source/decision | Rule | Fixture | Expected |
| --- | --- | --- | --- | --- |
| CS-BR-001 | CS-D01 | Curriculum tuple school/name/version/medium unique | Duplicate label same medium | Reject; different approved medium distinct |
| CS-BR-002 | CS-D01 | Approved hierarchy immutable for content edits; create explicit new version | Edit approved chapter title | Reject direct edit; clone new draft |
| CS-BR-003 | CS-D01 | New version uses new hierarchy IDs and records provenance, old references unchanged | Clone curriculum with referenced question | Question still points to original IDs |
| CS-BR-004 | CS-D01 | No automatic national curriculum assumption or invented official mapping | School gives no curriculum content | Readiness incomplete; no fake syllabus |
| CS-BR-005 | CS-D02 | Curriculum subject belongs to exact curriculum and M12 compatible class/subject | Subject not applicable to curriculum medium | Reject new mapping |
| CS-BR-006 | CS-D02 | Curriculum subject unique per curriculum/class/subject | Duplicate mapping | Reject |
| CS-BR-007 | CS-D02 | Chapter number unique per curriculum subject, nonempty textual number | Same chapter_no twice | Reject |
| CS-BR-008 | CS-D02 | Topic title unique within chapter; parent chain exact | Topic belongs to different chapter/subject | Reject link/edit |
| CS-BR-009 | CS-D02 | Sort order nonnegative; deterministic tie; reorder locked exact list | Foreign child ID or stale list | Reject; no partial reorder |
| CS-BR-010 | CS-D02 | Referenced approved child cannot be deleted; only unreferenced draft under explicit delete policy | Published syllabus references topic | Reject deletion |
| CS-BR-011 | CS-D03 | Syllabus exact year/curriculum subject/title/version unique; version positive | Concurrent new version allocation | Distinct locked versions or conflict, no duplicates |
| CS-BR-012 | CS-D03 | Chapter link belongs to same curriculum subject | Chapter from another subject | Reject |
| CS-BR-013 | CS-D03 | Topic link ancestry matches exact curriculum subject | Topic under another version | Reject |
| CS-BR-014 | CS-D03 | Full chapter and partial topic modes explicitly distinguished; redundant topic links under full chapter normalized in preview before commit | Chapter full plus one topic under same chapter | Show redundant selection and require explicit normalized apply |
| CS-BR-015 | CS-D03 | At least one approved structured selection for structured syllabus; PDF-only not silently treated as equivalent | PDF uploaded with no selections | Block publish pending explicit approved PDF-only policy |
| CS-BR-016 | CS-D03 | PDF supplemental to structured coverage; conflict requires review, not inferred extraction | PDF contradicts selected topics | Reviewer returns for correction |
| CS-BR-017 | CS-D04 | Private PDF validated signature/type/size/scan and school ownership | File named PDF with executable content | Reject/quarantine |
| CS-BR-018 | CS-D04 | Upload does not approve or publish | New PDF attached to draft | Draft remains private |
| CS-BR-019 | CS-D04 | Material edits invalidate review fingerprint; exact reviewed PDF ref preserved | Replace file after review | Cannot publish with prior approval |
| CS-BR-020 | CS-D04 | Approval and publication separate, current authority and fingerprint required | Unauthorized or stale approval | Denied; no publication |
| CS-BR-021 | CS-D04 | Published syllabus content immutable; supersede via new reviewed version | Edit published content | Reject direct edit |
| CS-BR-022 | CS-D04 | Prior published version remains available to authorized historical consumers | New version published | Old exam link unchanged |
| CS-BR-023 | CS-D04 | Only one current publication for same explicitly defined context; ambiguous context blocked | Concurrent publish for same series/context | One current pointer or conflict; exact constraint later |
| CS-BR-024 | CS-D04 | Public projection only approved content and file derivative; private source remains restricted | Direct private PDF URL from public request | Denied |
| CS-BR-025 | CS-D05 | Exam syllabus exact year/class/medium/subject must match; group applicability resolved via M12 | Exam class differs | Reject |
| CS-BR-026 | CS-D05 | Exam link requires M20 service and editable state; M13 never creates exam rows | M20 unavailable | Show unavailable; no write |
| CS-BR-027 | CS-D05 | Link exact approved version, no 'latest' dynamic lookup | New syllabus published after exam link | Exam remains pinned |
| CS-BR-028 | CS-D05 | Published/locked exam link cannot silently change; explicit M20 correction only | Try replace link on locked exam | Reject; preserve historical reference |
| CS-BR-029 | CS-D06 | Curriculum/syllabus historical retention and audit protected; no hard deletion of approved content | Archive old version with question refs | Historical read still works |
| CS-BR-030 | B-16 | Same-school FK and object/class/subject scope on every read/write | Cross-tenant curriculum ID | Deny |
| CS-BR-031 | B-16 | Review and publish current grant rechecked under guard | Permission revoked after preview | Deny; no success event |
| CS-BR-032 | B-16 | Outbox event after committed publication/structure change, safe refs only | Rollback injected | No committed publish event |
| CS-BR-033 | B-16 | Export/download rechecks authorization and selected version | Grant revoked after report generation | Denied on download |
| CS-BR-034 | B-16 | Report status reflects actual source version, draft watermark | Print draft | Clearly not published/issued |

## Decision register — proposed only
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| CS-D01 | Version lifecycle and immutability | Draft editable; submit/review/approve; approved hierarchy content immutable; new version clone with new IDs and provenance; archive for new-use disable only | Master protects referenced approved curriculum; explicit lifecycle proposal | Approve statuses and clone provenance in STEP00.06 |
| CS-D02 | Academic applicability and hierarchy | M12 class/subject and curriculum medium validated; year-specific applicability at syllabus creation; immutable parent chains for approved hierarchy; deterministic sort | Curriculum baseline has no year on curriculum_subjects | Confirm applicable group/medium policy with AC-D03 |
| CS-D03 | Structured coverage and PDF | Full chapter OR explicit topic subset per chapter; normalize redundant links in preview; PDF supplemental and review against structured selection; block PDF-only publication until policy approved | Master supports selected chapters/topics and optional PDF; exact semantics not defined | Owner confirm coverage, PDF-only and source precedence policy |
| CS-D04 | Review/publication | Bind exact version fingerprint and PDF ref to review; separate approve/publish; propose one current published version per explicitly defined series/context; preserve old links; no automatic M02 publication unless approved | Master status and immutable published; approval/publication persistence gaps | Define publication context, reviewer roles and public whitelist STEP00.06/07 |
| CS-D05 | Exam link | Exact syllabus version matched to exam subject/year/class/medium; one intended current link per exam subject unless later explicit policy; M20 owns apply and historical corrections; unavailable before M20 | Master U(exam_subject_id,syllabus_id) permits multiple; tighter constraint proposal | Reconcile with M20 before migration; no exam implementation now |
| CS-D06 | Retention and media | Archive approved history; draft deletion only explicitly authorized and unreferenced; private source PDF, approved public derivative separate | Preserve question/paper/exam historical refs | Institution retention/size/scan settings and STEP00.06 physical design |

## Transaction and failure logic
Draft save: M05 guard → canonical version/operation lock → current revision and valid hierarchy → validate selected chapter/topic ancestry and private file reference → atomic parent and child writes, audit receipt. Review: bind exact normalized hierarchy/selection/PDF ID fingerprint and revision; material edit invalidates review, cannot approve stale content. Publish: current authorization + series/context lock → re-read approved fingerprint/version → update lifecycle/current projection atomically with protected audit and outbox; old content and references retained. New version clone: source immutable read, lock version series, allocate next unique version, copy children to new identities and provenance; no old question/exam mutation. Exam link: M20 authoritative context/lock/service; no write until available; verify exact year/class/subject/medium and approved version, reject locked exam unless separately approved correction. Shared audit and event envelope; exact physical lock/index designs and tests deferred.

## Rule test register
| Test ID | Rule ID | Fixture | Expected | Execution status |
| --- | --- | --- | --- | --- |
| CS-T-001 | CS-BR-001 | Duplicate label same medium | Reject; different approved medium distinct | Planned; not executed |
| CS-T-002 | CS-BR-002 | Edit approved chapter title | Reject direct edit; clone new draft | Planned; not executed |
| CS-T-003 | CS-BR-003 | Clone curriculum with referenced question | Question still points to original IDs | Planned; not executed |
| CS-T-004 | CS-BR-004 | School gives no curriculum content | Readiness incomplete; no fake syllabus | Planned; not executed |
| CS-T-005 | CS-BR-005 | Subject not applicable to curriculum medium | Reject new mapping | Planned; not executed |
| CS-T-006 | CS-BR-006 | Duplicate mapping | Reject | Planned; not executed |
| CS-T-007 | CS-BR-007 | Same chapter_no twice | Reject | Planned; not executed |
| CS-T-008 | CS-BR-008 | Topic belongs to different chapter/subject | Reject link/edit | Planned; not executed |
| CS-T-009 | CS-BR-009 | Foreign child ID or stale list | Reject; no partial reorder | Planned; not executed |
| CS-T-010 | CS-BR-010 | Published syllabus references topic | Reject deletion | Planned; not executed |
| CS-T-011 | CS-BR-011 | Concurrent new version allocation | Distinct locked versions or conflict, no duplicates | Planned; not executed |
| CS-T-012 | CS-BR-012 | Chapter from another subject | Reject | Planned; not executed |
| CS-T-013 | CS-BR-013 | Topic under another version | Reject | Planned; not executed |
| CS-T-014 | CS-BR-014 | Chapter full plus one topic under same chapter | Show redundant selection and require explicit normalized apply | Planned; not executed |
| CS-T-015 | CS-BR-015 | PDF uploaded with no selections | Block publish pending explicit approved PDF-only policy | Planned; not executed |
| CS-T-016 | CS-BR-016 | PDF contradicts selected topics | Reviewer returns for correction | Planned; not executed |
| CS-T-017 | CS-BR-017 | File named PDF with executable content | Reject/quarantine | Planned; not executed |
| CS-T-018 | CS-BR-018 | New PDF attached to draft | Draft remains private | Planned; not executed |
| CS-T-019 | CS-BR-019 | Replace file after review | Cannot publish with prior approval | Planned; not executed |
| CS-T-020 | CS-BR-020 | Unauthorized or stale approval | Denied; no publication | Planned; not executed |
| CS-T-021 | CS-BR-021 | Edit published content | Reject direct edit | Planned; not executed |
| CS-T-022 | CS-BR-022 | New version published | Old exam link unchanged | Planned; not executed |
| CS-T-023 | CS-BR-023 | Concurrent publish for same series/context | One current pointer or conflict; exact constraint later | Planned; not executed |
| CS-T-024 | CS-BR-024 | Direct private PDF URL from public request | Denied | Planned; not executed |
| CS-T-025 | CS-BR-025 | Exam class differs | Reject | Planned; not executed |
| CS-T-026 | CS-BR-026 | M20 unavailable | Show unavailable; no write | Planned; not executed |
| CS-T-027 | CS-BR-027 | New syllabus published after exam link | Exam remains pinned | Planned; not executed |
| CS-T-028 | CS-BR-028 | Try replace link on locked exam | Reject; preserve historical reference | Planned; not executed |
| CS-T-029 | CS-BR-029 | Archive old version with question refs | Historical read still works | Planned; not executed |
| CS-T-030 | CS-BR-030 | Cross-tenant curriculum ID | Deny | Planned; not executed |
| CS-T-031 | CS-BR-031 | Permission revoked after preview | Deny; no success event | Planned; not executed |
| CS-T-032 | CS-BR-032 | Rollback injected | No committed publish event | Planned; not executed |
| CS-T-033 | CS-BR-033 | Grant revoked after report generation | Denied on download | Planned; not executed |
| CS-T-034 | CS-BR-034 | Print draft | Clearly not published/issued | Planned; not executed |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 decision enforcement and edge-case fixtures (proposed)

| Decision | Topic | Controlling proposed enforcement | Function refs | Acceptance / pending policy |
| --- | --- | --- | --- | --- |
| CS-D01 | Curriculum immutability | Draft mutable; reviewed fingerprint frozen; approved version and child IDs immutable. Clone new version with fresh IDs, exact lineage; archive/supersede only disables new use; never changes old refs. | CS-F-001/002/003/005/025 | Edit approved chapter denied; clone preserves old question reference and new IDs. Reject/return records evidence and invalidates review. |
| CS-D02 | Applicability | Validate canonical M12 class/subject/medium without inventing year on curriculum_subjects; year-specific applicability at syllabus creation and publication. Reject mixed parent chain; stable sort by order then ID. | CS-F-006/007/009/013/017 | Topic under other curriculum subject rejected; unavailable exact academic context blocks approval. |
| CS-D03 | Coverage and attachment | Structured selection authoritative: full chapter OR explicit subset of its topics. Preview normalizes duplicate links only with explicit confirmation; cross-parent rejected. Optional PDF supplementary, reviewed exact file. No PDF-only publication unless future owner policy. | CS-F-019/020/021/022/023 | Full chapter + its subset flagged redundant; 0 chapters/topics blocks publish; mismatched PDF held for review, not silently accepted. |
| CS-D04 | Publication context | Separate approval from publish; current series key proposed school/year/curriculum_subject/title plus explicit audience context, to normalize in 00.06. Bind review fingerprint and exact PDF; one current publication per approved context, supersede atomically and preserve old version. | CS-F-024/025/026/027/028 | Two concurrent publications serialize; unapproved or stale review cannot publish. Missing audience policy prevents public projection. |
| CS-D05 | Exam linkage | M20 owns mutation; exact exam subject/year/class/medium/subject and applicability; link exact approved syllabus ID. No new exam rows or automatic relink; current-link uniqueness and correction history resolved at M20/00.06. | CS-F-029/030/031 | Wrong year or subject denied; absent M20 = SOURCE_UNAVAILABLE; old issued exam unchanged after new syllabus. |
| CS-D06 | Retention | Protected approved hierarchy and issued outputs; deletion only for unreferenced, unapproved owned drafts under explicit authority. Source PDF private; public derivative only approved projection; no raw media URL. | CS-F-012/016/021/032/033/034 | Referenced approved draft history cannot be deleted; unauthorized download denied. Retention/file limits still institutional. |
