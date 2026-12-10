# M13-05 — Output Specification | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Output register
| Output ID | Page | Output | Authoritative source | Calculation / fields | Authority | Format |
| --- | --- | --- | --- | --- | --- | --- |
| CS-OUT-001 | P01 | Curriculum version list | curricula | Name/version/medium/status; exact version ID, current vs historical | Office | Table |
| CS-OUT-002 | P01 | Curriculum readiness | M12 + hierarchy + dependency review | Actual valid mappings and unresolved reference flags; no invented official required counts | Editor | Detail |
| CS-OUT-003 | P02 | Curriculum subject mappings | curriculum_subjects + M12 labels | Exact curriculum version/class/subject; medium inherited from curriculum | Office | Table |
| CS-OUT-004 | P02 | Dependency preview | M17/M20 references | Actual reference counts/status; unavailable marked blocked for unsafe mutation | Authorized editor | Detail |
| CS-OUT-005 | P03 | Chapter list | chapters | Chapter number/title/order; stable order by sort_order, chapter_no, ID | Office | Table |
| CS-OUT-006 | P04 | Topic list | topics | Parent chapter, title/order; stable sort | Office | Table |
| CS-OUT-007 | P05 | Syllabus version list | syllabuses | Year/title/curriculum subject/version/status; exact historical ID | Office | Table |
| CS-OUT-008 | P06 | Selected coverage preview | syllabus_chapters/syllabus_topics | Distinguish full chapter vs selected topics by approved CS-D03; no inferred hidden coverage | Editor | Detail |
| CS-OUT-009 | P06 | PDF metadata | syllabuses.file_id + private media | Safe name/status; authorized download only; no private URL leak | Editor | Detail |
| CS-OUT-010 | P06 | Draft save outcome | Syllabus and links committed | Actual revision/fingerprint and status; rollback yields error | Editor | Detail |
| CS-OUT-011 | P07 | Review queue | Canonical review records and source state | Version/status/review fingerprint/allowed actions, scoped actor | Reviewer | Table |
| CS-OUT-012 | P07 | Review decision history | Proposed review evidence/shared audit | Actor/time/decision/reason restricted, exact fingerprint | Authorized reviewer | Detail |
| CS-OUT-013 | P07 | Published syllabus view | Exact published syllabus + authorized public projection | Approved chapter/topic coverage, version/date; file only explicitly approved derivative | Public/authorized | HTML/PDF |
| CS-OUT-014 | P07 | Publication outcome | Source state and audit/outbox | Actual published version, superseded prior reference; no assumed public availability | Publisher | Detail |
| CS-OUT-015 | P08 | Compatible exam syllabus choices | M20 exam subject + M12 + syllabus | Exact year/class/subject/medium compatibility, editable state | Exam role | Table |
| CS-OUT-016 | P08 | Exam link result | exam_syllabuses / M20 service | Actual linked immutable version, status and safe error | Exam role | Detail |
| CS-OUT-017 | P08 | Exam syllabus history | M20 exact historical refs | Pinned version and prior effective link; no live latest pointer | Authorized office | Detail |
| CS-OUT-018 | P09 | Curriculum hierarchy report | Curriculum version and children | Class/subject/chapter/topic/order and status, exact version | Office | PDF/Excel |
| CS-OUT-019 | P09 | Syllabus report | Syllabus selections + template | Year/title/version, structured chapter/topic selection and approved PDF reference separately | Office | PDF |
| CS-OUT-020 | P09 | Version history report | Curriculum/syllabus versions + review evidence | Version/status/decision date, restricted reason if authorized | Office | PDF/Excel |

## Page output mapping
| Page | Outputs |
| --- | --- |
| CS-P01 | CS-OUT-001, CS-OUT-002 |
| CS-P02 | CS-OUT-003, CS-OUT-004 |
| CS-P03 | CS-OUT-005 |
| CS-P04 | CS-OUT-006 |
| CS-P05 | CS-OUT-007 |
| CS-P06 | CS-OUT-008, CS-OUT-009, CS-OUT-010 |
| CS-P07 | CS-OUT-011, CS-OUT-012, CS-OUT-013, CS-OUT-014 |
| CS-P08 | CS-OUT-015, CS-OUT-016, CS-OUT-017 |
| CS-P09 | CS-OUT-018, CS-OUT-019, CS-OUT-020 |

## Reports and exports
| Output | Source | Filters/fields/calculation | Permission | Format |
| --- | --- | --- | --- | --- |
| CS-OUT-013 | Exact published syllabus + authorized public projection | Approved chapter/topic coverage, version/date; file only explicitly approved derivative | Public/authorized | HTML/PDF |
| CS-OUT-018 | Curriculum version and children | Class/subject/chapter/topic/order and status, exact version | Office | PDF/Excel |
| CS-OUT-019 | Syllabus selections + template | Year/title/version, structured chapter/topic selection and approved PDF reference separately | Office | PDF |
| CS-OUT-020 | Curriculum/syllabus versions + review evidence | Version/status/decision date, restricted reason if authorized | Office | PDF/Excel |

Reports use explicit effective date/year/version and authorized dataset; recheck scope on download, apply approved M04 branding, preserve issued snapshots where applicable. No result counts may be invented on unavailable source.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 output version provenance
Every curriculum/syllabus report carries exact version ID, academic year where applicable, class/subject/medium, lifecycle status and as-of context. Draft preview watermarked and not an issued document. Approved public projection is a separate safe view of exact version only; private source PDF not public by default. Historical reports read pinned IDs/snapshots, not newest title match. Exam-link output shows unavailable when M20 source absent, not empty link history. Export/print/download permission checked independently.
