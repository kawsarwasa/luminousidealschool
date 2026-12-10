# M13-02 — Page Inventory | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Page inventory and complete function/input/output mapping
| Page ID | Title | Proposed route | Actor | Purpose | Functions | Inputs | Outputs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CS-P01 | Curriculum list | /admin/curriculum/ | Authorized curriculum role | Manage versioned curriculum records | CS-F-001, CS-F-002, CS-F-003, CS-F-004, CS-F-005 | CS-IN-001, CS-IN-002, CS-IN-003, CS-IN-004, CS-IN-022, CS-IN-030, CS-IN-033, CS-IN-035, CS-IN-036 | CS-OUT-001, CS-OUT-002 |
| CS-P02 | Curriculum subject mapping | /admin/curriculum/subjects/ | Authorized curriculum role | Map curriculum to valid class/subject/medium | CS-F-006, CS-F-007, CS-F-008 | CS-IN-003, CS-IN-005, CS-IN-006, CS-IN-007, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-003, CS-OUT-004 |
| CS-P03 | Chapter manager | /admin/curriculum/chapters/ | Authorized curriculum role | Manage chapter identifiers and sequence | CS-F-009, CS-F-010, CS-F-011, CS-F-012 | CS-IN-005, CS-IN-008, CS-IN-009, CS-IN-010, CS-IN-011, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-005 |
| CS-P04 | Topic manager | /admin/curriculum/topics/ | Authorized curriculum role | Manage topic title/order under chapter | CS-F-013, CS-F-014, CS-F-015, CS-F-016 | CS-IN-005, CS-IN-012, CS-IN-013, CS-IN-014, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-006 |
| CS-P05 | Syllabus list | /admin/syllabuses/ | Authorized curriculum role | Find and create year-specific syllabus versions | CS-F-017, CS-F-018 | CS-IN-008, CS-IN-015, CS-IN-016, CS-IN-017, CS-IN-021, CS-IN-022, CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 | CS-OUT-007 |
| CS-P06 | Syllabus builder | /admin/syllabuses/build/ | Authorized editor | Select chapters/topics and optional private PDF | CS-F-019, CS-F-020, CS-F-021, CS-F-022, CS-F-023 | CS-IN-005, CS-IN-008, CS-IN-015, CS-IN-018, CS-IN-019, CS-IN-020, CS-IN-022 | CS-OUT-008, CS-OUT-009, CS-OUT-010 |
| CS-P07 | Review and publish | /admin/syllabuses/review/ | Authorized reviewer/publisher | Review exact version; approve and publish allowed version | CS-F-024, CS-F-025, CS-F-026, CS-F-027, CS-F-028 | CS-IN-004, CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025, CS-IN-030, CS-IN-036 | CS-OUT-011, CS-OUT-012, CS-OUT-013, CS-OUT-014 |
| CS-P08 | Exam syllabus link | /admin/syllabuses/exam-links/ | Authorized curriculum/exam role | Propose/link syllabus to M20 exam subject when service available | CS-F-029, CS-F-030, CS-F-031 | CS-IN-026, CS-IN-027, CS-IN-028, CS-IN-029 | CS-OUT-015, CS-OUT-016, CS-OUT-017 |
| CS-P09 | Curriculum and syllabus reports | /admin/curriculum/reports/ | Authorized reporting role | Generate structure and approved syllabus outputs | CS-F-032, CS-F-033, CS-F-034 | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036, CS-IN-037 | CS-OUT-018, CS-OUT-019, CS-OUT-020 |

Routes are candidate requirements, not existing implemented URLs. Query filter variants reuse existing service/routes where applicable. Menu access follows M05; public routes do not expose office actions.

## Dialog inventory
| Dialog ID | Page | Purpose | Guard and behavior |
| --- | --- | --- | --- |
| CS-DLG-01 | CS-P01 | Curriculum editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-02 | CS-P02 | Subject mapping | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-03 | CS-P03 | Chapter editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-04 | CS-P04 | Topic editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-05 | CS-P05 | New syllabus version | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-06 | CS-P06 | Remove selection | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-07 | CS-P06 | Upload/replace PDF | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-08 | CS-P07 | Review decision | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-09 | CS-P07 | Publish | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-10 | CS-P07 | Supersede | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-11 | CS-P08 | Link confirmation | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-12 | CS-P09 | Export | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 — Candidate action/permission matrix

Names below are logical action families, not approved M05 registry keys or new role grants. Each mutating action needs explicit M05 action-level permission and current scope; UI visibility is not authorization. Public or tracking-only contexts cannot inherit office authority.

| Function | Page | Action | Candidate family | Context | Owner | Guard |
| --- | --- | --- | --- | --- | --- | --- |
| CS-F-001 | CS-P01 | Create curriculum version | curriculum.edit | M05 | curricula | Draft only; clone new lineage |
| CS-F-002 | CS-P01 | Edit draft curriculum metadata | curriculum.edit | M05 | curricula | Draft only; clone new lineage |
| CS-F-003 | CS-P01 | Clone curriculum to new version | curriculum.edit | M05 | curricula + children | Draft only; clone new lineage |
| CS-F-004 | CS-P01 | Review curriculum version readiness | curriculum.readiness | M05 | M12 mapping and chapter/topic completeness | Read dependencies |
| CS-F-005 | CS-P01 | Archive/supersede curriculum | curriculum.archive | M05 | Dependency guard | New-use disable; history intact |
| CS-F-006 | CS-P02 | Add curriculum subject mapping | curriculum_subject.edit | M05 | curriculum_subjects | Draft exact context |
| CS-F-007 | CS-P02 | Edit unapproved mapping | curriculum_subject.edit | M05 | curriculum_subjects | Draft exact context |
| CS-F-008 | CS-P02 | View curriculum subject dependency | dependency.read | M05 | M17/M20 reference guard | Authorized usage only |
| CS-F-009 | CS-P03 | Add chapter | chapter.manage | M05 | chapters | Draft only; delete separate permission |
| CS-F-010 | CS-P03 | Edit draft chapter | chapter.manage | M05 | chapters | Draft only; delete separate permission |
| CS-F-011 | CS-P03 | Reorder chapters | chapter.manage | M05 | chapters.sort_order | Draft only; delete separate permission |
| CS-F-012 | CS-P03 | Remove unused draft chapter | chapter.manage | M05 | chapters | Draft only; delete separate permission |
| CS-F-013 | CS-P04 | Add topic | topic.manage | M05 | topics | Draft only; delete separate permission |
| CS-F-014 | CS-P04 | Edit draft topic | topic.manage | M05 | topics | Draft only; delete separate permission |
| CS-F-015 | CS-P04 | Reorder topics | topic.manage | M05 | topics.sort_order | Draft only; delete separate permission |
| CS-F-016 | CS-P04 | Remove unused draft topic | topic.manage | M05 | topics | Draft only; delete separate permission |
| CS-F-017 | CS-P05 | Create syllabus draft | syllabus.edit | M05 | syllabuses | Draft version; preview/read vs write scoped |
| CS-F-018 | CS-P05 | Create new syllabus version | syllabus.edit | M05 | syllabuses + links | Draft version; preview/read vs write scoped |
| CS-F-019 | CS-P06 | Select chapters | syllabus.edit | M05 | syllabus_chapters | Draft version; preview/read vs write scoped |
| CS-F-020 | CS-P06 | Select topics | syllabus.edit | M05 | syllabus_topics | Draft version; preview/read vs write scoped |
| CS-F-021 | CS-P06 | Attach optional syllabus PDF | syllabus.edit | M05 | Private media service | Draft version; preview/read vs write scoped |
| CS-F-022 | CS-P06 | Preview syllabus | syllabus.edit | M05 | Structured selections + file metadata | Draft version; preview/read vs write scoped |
| CS-F-023 | CS-P06 | Save syllabus draft | syllabus.edit | M05 | syllabuses + child refs | Draft version; preview/read vs write scoped |
| CS-F-024 | CS-P07 | Submit exact version for review | review.submit | M05 | Curriculum/syllabus workflow | Exact content fingerprint |
| CS-F-025 | CS-P07 | Review/approve/reject curriculum version | review.decide | M05 | M05 authorized review | Independent approval where applicable |
| CS-F-026 | CS-P07 | Review/approve/reject syllabus version | review.decide | M05 | M05 authorized review | Independent approval where applicable |
| CS-F-027 | CS-P07 | Publish approved syllabus | publication.apply | M05 | M05 + M01/M02 projection policy | Separate publish/supersede authority |
| CS-F-028 | CS-P07 | Supersede published syllabus | publication.apply | M05 | Version lifecycle | Separate publish/supersede authority |
| CS-F-029 | CS-P08 | Resolve compatible exam syllabus | exam_link.resolve | M05 | M20 exam subject read | Read M20 compatibility |
| CS-F-030 | CS-P08 | Link exact approved syllabus to exam subject | exam_link.delegate | M05 | M20-owned apply contract | M20 apply only |
| CS-F-031 | CS-P08 | View exam link history | report.read | M05 | exam_syllabuses / M20 | Historical exact source; print separate action |
| CS-F-032 | CS-P09 | Curriculum hierarchy report | report.read | M05 | curricula/curriculum_subjects/chapters/topics | Historical exact source; print separate action |
| CS-F-033 | CS-P09 | Syllabus preview/print | report.read | M05 | syllabuses + selected refs + approved template | Historical exact source; print separate action |
| CS-F-034 | CS-P09 | Version history and exports | history.read/export | M05 | Versioned records and audit, M05 | Export independent permission |
