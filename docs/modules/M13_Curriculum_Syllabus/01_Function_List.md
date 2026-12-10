# M13-01 — Function List | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Scope and ownership
Curriculum version, curriculum subject, chapter/topic, syllabus builder, review/publication, PDF and later M20 exam-specific link. Immutable approved versions and exact historical references. No AI content generation, question creation, exam engine or invented national curriculum rules.

M13 consumes M04 year/medium and M12 academic applicability; M17 question bank and M18/M19 papers use exact curriculum refs; M20 owns exam subject and apply link; M01/M02 and M25/M26 read authorized published projection only. No assumption that a future M20 service exists now. Proposed lifecycle and PDF/coverage policy require owner acceptance.

## Function register
| Function ID | Page | Function | Owner / source | Workflow | Acceptance fixture |
| --- | --- | --- | --- | --- | --- |
| CS-F-001 | P01 | Create curriculum version | curricula | Validate unique school/name/version/medium, draft state | Duplicate version tuple rejected |
| CS-F-002 | P01 | Edit draft curriculum metadata | curricula | Current revision and active medium; preserve historical identity | Approved version not directly editable |
| CS-F-003 | P01 | Clone curriculum to new version | curricula + children | Explicit new version, copy content as new draft identifiers with provenance; old refs unchanged | Referenced questions retain old IDs |
| CS-F-004 | P01 | Review curriculum version readiness | M12 mapping and chapter/topic completeness | List invalid mappings and missing configuration; no arbitrary required chapter count | Unknown dependency not ready |
| CS-F-005 | P01 | Archive/supersede curriculum | Dependency guard | Preserve historical content; new use blocked according to state | Existing question still resolves original version |
| CS-F-006 | P02 | Add curriculum subject mapping | curriculum_subjects | Validate exact curriculum medium, class and subject against M12 applicability context | Invalid subject/medium rejected |
| CS-F-007 | P02 | Edit unapproved mapping | curriculum_subjects | Allowed draft only; check child records; no move of referenced hierarchy | Mapping with approved descendants immutable |
| CS-F-008 | P02 | View curriculum subject dependency | M17/M20 reference guard | Show historical/current references, protected status | Missing dependency fails closed for unsafe edit |
| CS-F-009 | P03 | Add chapter | chapters | Unique chapter_no within curriculum subject; nonblank title; explicit order | Duplicate chapter number rejected |
| CS-F-010 | P03 | Edit draft chapter | chapters | Same parent and mutable curriculum; expected revision | Approved chapter not overwritten |
| CS-F-011 | P03 | Reorder chapters | chapters.sort_order | Authorized ordered set, deterministic order, update atomically | Invalid foreign chapter ID denied |
| CS-F-012 | P03 | Remove unused draft chapter | chapters | Only unreferenced draft under allowed delete policy; review topics first | Referenced or approved chapter retained |
| CS-F-013 | P04 | Add topic | topics | Unique normalized title within chapter; explicit parent and order | Duplicate title under same chapter rejected |
| CS-F-014 | P04 | Edit draft topic | topics | Same chapter; approved ancestor immutable | Topic cannot be moved to unrelated chapter silently |
| CS-F-015 | P04 | Reorder topics | topics.sort_order | Validate exact current chapter set and expected revision | Concurrent reorder conflict |
| CS-F-016 | P04 | Remove unused draft topic | topics | Only allowed unreferenced draft child; preserve published/approved references | Selected published topic cannot be deleted |
| CS-F-017 | P05 | Create syllabus draft | syllabuses | Explicit academic year, curriculum subject, title and version; draft only | Duplicate year/subject/title/version rejected |
| CS-F-018 | P05 | Create new syllabus version | syllabuses + links | Clone selected chapter/topic refs from prior version into new draft; preserve original | Old PDF and links remain |
| CS-F-019 | P06 | Select chapters | syllabus_chapters | Only exact curriculum subject ancestry; no duplicate links | Other subject chapter rejected |
| CS-F-020 | P06 | Select topics | syllabus_topics | Only topics under same curriculum subject; enforce explicit chapter/topic semantics | Cross-subject topic rejected |
| CS-F-021 | P06 | Attach optional syllabus PDF | Private media service | Validate PDF signature/size/scan, private staging, source precedence | Upload does not approve or publish |
| CS-F-022 | P06 | Preview syllabus | Structured selections + file metadata | Display exact selected chapter/topic coverage and optional PDF status | No hidden inferred topics |
| CS-F-023 | P06 | Save syllabus draft | syllabuses + child refs | Atomic save with expected revision and fingerprint; no public exposure | Failed child write rolls back |
| CS-F-024 | P07 | Submit exact version for review | Curriculum/syllabus workflow | Validate references and coverage; freeze review fingerprint | Changed content invalidates prior review |
| CS-F-025 | P07 | Review/approve/reject curriculum version | M05 authorized review | Approve exact curriculum hierarchy, record decision; no self-approval absent approved policy | Stale or unauthorized review denied |
| CS-F-026 | P07 | Review/approve/reject syllabus version | M05 authorized review | Review exact syllabus and attached PDF, record decision/reason | PDF replacement invalidates review |
| CS-F-027 | P07 | Publish approved syllabus | M05 + M01/M02 projection policy | Apply exact approved version; approved public scope and effective context; immutable published snapshot | Unapproved syllabus not visible publicly |
| CS-F-028 | P07 | Supersede published syllabus | Version lifecycle | Publish new reviewed version as current for approved context; preserve old refs and artifacts | Existing exam link unchanged |
| CS-F-029 | P08 | Resolve compatible exam syllabus | M20 exam subject read | Match exam year/class/medium/subject; group applicability via M12 | Different subject/year rejected |
| CS-F-030 | P08 | Link exact approved syllabus to exam subject | M20-owned apply contract | Require M20 editable state and authorized apply; exact syllabus version | Published exam not silently remapped |
| CS-F-031 | P08 | View exam link history | exam_syllabuses / M20 | Return current and historical exact references, no auto rewrite | Old link remains readable |
| CS-F-032 | P09 | Curriculum hierarchy report | curricula/curriculum_subjects/chapters/topics | Version-specific hierarchy and deterministic ordering | Report matches version |
| CS-F-033 | P09 | Syllabus preview/print | syllabuses + selected refs + approved template | Structured approved coverage and optional PDF clearly labeled; source status | Draft watermarked; issued approved history preserved |
| CS-F-034 | P09 | Version history and exports | Versioned records and audit, M05 | Authorized filter/export; exact approved source IDs and status | Unauthorized private download denied |

## Proposed decisions and dependencies
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| CS-D01 | Version lifecycle and immutability | Draft editable; submit/review/approve; approved hierarchy content immutable; new version clone with new IDs and provenance; archive for new-use disable only | Master protects referenced approved curriculum; explicit lifecycle proposal | Approve statuses and clone provenance in STEP00.06 |
| CS-D02 | Academic applicability and hierarchy | M12 class/subject and curriculum medium validated; year-specific applicability at syllabus creation; immutable parent chains for approved hierarchy; deterministic sort | Curriculum baseline has no year on curriculum_subjects | Confirm applicable group/medium policy with AC-D03 |
| CS-D03 | Structured coverage and PDF | Full chapter OR explicit topic subset per chapter; normalize redundant links in preview; PDF supplemental and review against structured selection; block PDF-only publication until policy approved | Master supports selected chapters/topics and optional PDF; exact semantics not defined | Owner confirm coverage, PDF-only and source precedence policy |
| CS-D04 | Review/publication | Bind exact version fingerprint and PDF ref to review; separate approve/publish; propose one current published version per explicitly defined series/context; preserve old links; no automatic M02 publication unless approved | Master status and immutable published; approval/publication persistence gaps | Define publication context, reviewer roles and public whitelist STEP00.06/07 |
| CS-D05 | Exam link | Exact syllabus version matched to exam subject/year/class/medium; one intended current link per exam subject unless later explicit policy; M20 owns apply and historical corrections; unavailable before M20 | Master U(exam_subject_id,syllabus_id) permits multiple; tighter constraint proposal | Reconcile with M20 before migration; no exam implementation now |
| CS-D06 | Retention and media | Archive approved history; draft deletion only explicitly authorized and unreferenced; private source PDF, approved public derivative separate | Preserve question/paper/exam historical refs | Institution retention/size/scan settings and STEP00.06 physical design |

## Common guard
All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 scope acceptance boundary

The 10-step register preserves every R1 function ID. The candidate action matrix in 02 is normative for this R2 review. No new business function is introduced by the added guard, test or contract detail. Shared owner mutation stays with the approved owner; no duplicate write service.
